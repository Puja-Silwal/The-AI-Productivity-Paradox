"""Shared parsing helpers, the analysis pipeline and generated-output integrity."""
from __future__ import annotations

import math

import pandas as pd
import pytest

from src import complete_analysis
from src.common import ROOT, clean_ons_period, ons_wave_short_label, ons_wave_start, to_number


@pytest.mark.parametrize("raw, expected", [
    ("18 September 2023 <br>to 1 Oc<BR>tober 2023", "18 September 2023 to 1 October 2023"),
    ("16 March 2026 <br/>to 29 March 2026", "16 March 2026 to 29 March 2026"),
    ("  plain   text ", "plain text"),
])
def test_clean_ons_period(raw, expected):
    assert clean_ons_period(raw) == expected


def test_wave_dates_and_labels():
    label = "15 June 2026 <br>to 28 June 2026"
    assert ons_wave_start(label).isoformat() == "2026-06-15"
    assert ons_wave_short_label(label) == "Jun 2026"
    with pytest.raises(ValueError):
        ons_wave_start("latest wave")


@pytest.mark.parametrize("raw, expected", [("12.5", 12.5), ("40%", 40.0), (" 3 ", 3.0)])
def test_to_number_parses_numbers(raw, expected):
    assert to_number(raw) == expected


@pytest.mark.parametrize("marker", ["c", "", "n/a", None, "[x]"])
def test_to_number_keeps_suppression_as_missing_not_zero(marker):
    assert math.isnan(to_number(marker))


def test_parse_ons_handles_missing_header(tmp_path):
    folder = tmp_path / "ONS_2023_2026"
    folder.mkdir()
    (folder / "figure1_adoption_trend.csv").write_text('"Title"\n"no header here"\n', encoding="utf-8")
    with pytest.raises(ValueError, match="header row"):
        complete_analysis.parse_ons(raw=tmp_path, write=False)


def test_parse_ons_keeps_suppressed_cells_missing(tmp_path):
    src = ROOT / "data" / "raw" / "official" / "ONS_2023_2026"
    folder = tmp_path / "ONS_2023_2026"
    folder.mkdir()
    for path in src.glob("*.csv"):
        (folder / path.name).write_bytes(path.read_bytes())
    frame = complete_analysis.parse_ons(raw=tmp_path, write=False)["headcount_by_size"]
    increased = frame.set_index("category").loc["Increased headcount"]
    assert increased.isna().sum() >= 1  # suppressed size bands stay missing
    assert not (increased.fillna(-1) == 0).any()


def test_sector_total_is_component_sum():
    sector = complete_analysis.parse_ons(write=False)["sector_adoption"]
    assert (sector.total_ai_use - (sector.single_use_case + sector.two_or_more_use_cases)).abs().max() < 1e-9


def test_evidence_map_is_single_source_of_truth():
    canonical = pd.read_csv(ROOT / "outputs/tables/productivity_dividend_evidence_map.csv")
    copy = pd.read_csv(ROOT / "outputs/tables/complete_productivity_dividend_evidence_map.csv")
    pd.testing.assert_frame_equal(canonical, copy)
    assert "Employee value sharing" in set(canonical.domain)
    assert not canonical.columns.str.contains("score", case=False).any()


def test_generated_tables_have_no_html_markup():
    for path in (ROOT / "outputs" / "tables").glob("ONS_*.csv"):
        assert "<br" not in path.read_text(encoding="utf-8").lower(), path.name


def test_processed_statuses_use_controlled_vocabulary():
    allowed = {"verified", "provisional", "contradictory", "excluded"}
    for name in ["BIST_2026_Validated", "ONS_2023_2026_Validated", "PwC_UK_2026_Validated_v2", "UKBDS_2026_Validated",
                 "BIST_2025_2026_Comparison", "BoE_January_2026_Context"]:
        frame = pd.read_csv(ROOT / "data" / "processed" / f"{name}.csv")
        assert set(frame.status) <= allowed, name
        assert frame.source_id.notna().all(), name


def test_malformed_pwc_v1_is_detected_and_not_used():
    """v1 has unquoted commas ('2,023 workers'); only v2 may feed analysis."""
    from src.stage5_execute import DATASETS, strict_read

    with pytest.raises(ValueError, match="inconsistent CSV field counts"):
        strict_read(ROOT / "data/processed/PwC_UK_2026_Validated.csv")
    assert all("PwC_UK_2026_Validated.csv" != p.name for p in DATASETS.values())
