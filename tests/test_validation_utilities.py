"""The conservative validation and read-only inspection utilities."""
from __future__ import annotations

import zipfile

from src import data_inspection, data_validation
from src.common import PROCESSED, ROOT

HEADER = "metric_id,source_id,value,unit,status\n"


def _validate(tmp_path, body, name="t.csv"):
    path = tmp_path / name
    path.write_text(HEADER + body, encoding="utf-8")
    data_validation.ROOT = tmp_path  # report paths relative to the temp dir
    try:
        return data_validation.validate(path)
    finally:
        data_validation.ROOT = ROOT


def test_all_approved_processed_tables_pass_validation():
    for name in ["BIST_2026_Validated", "ONS_2023_2026_Validated", "PwC_UK_2026_Validated_v2",
                 "UKBDS_2026_Validated", "BIST_2025_2026_Comparison", "BoE_January_2026_Context"]:
        report = data_validation.validate(PROCESSED / f"{name}.csv")
        assert report["status"] == "pass", report


def test_validation_flags_each_problem(tmp_path):
    report = _validate(tmp_path, "A,S,150,percent,verified\nB,,5,percent,made-up\nA,S,1,percent,verified\n")
    issues = " ".join(report["issues"])
    assert report["status"] == "review"
    assert "outside 0..100" in issues
    assert "unknown status 'made-up'" in issues
    assert "missing source_id" in issues
    assert "duplicate metric ids" in issues


def test_validation_flags_missing_columns(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("metric_id,value\nA,1\n", encoding="utf-8")
    data_validation.ROOT = tmp_path
    try:
        report = data_validation.validate(path)
    finally:
        data_validation.ROOT = ROOT
    assert "missing required columns" in report["issues"][0]


def test_inspection_is_read_only_and_reports_structure(tmp_path, monkeypatch):
    monkeypatch.setattr(data_inspection, "ROOT", tmp_path)
    csv_path = tmp_path / "a.csv"
    csv_path.write_text("x,y\n1,2\n3,4\n", encoding="utf-8")
    ods_path = tmp_path / "b.ods"
    with zipfile.ZipFile(ods_path, "w") as z:
        z.writestr("content.xml", "<x/>")
    broken = tmp_path / "c.xlsx"
    broken.write_bytes(b"not a zip")
    before = {p: p.read_bytes() for p in (csv_path, ods_path, broken)}

    csv_report = data_inspection.inspect_file(csv_path)
    assert csv_report["rows"] == 2 and csv_report["columns"] == ["x", "y"] and len(csv_report["sha256"]) == 64
    assert data_inspection.inspect_file(ods_path)["has_content_or_workbook"] is True
    assert "invalid zip" in data_inspection.inspect_file(broken)["error"]
    assert all(p.read_bytes() == b for p, b in before.items())
