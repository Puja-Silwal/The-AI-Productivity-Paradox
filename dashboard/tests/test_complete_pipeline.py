from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]

def test_approved_processed_datasets_are_source_specific_and_numeric_valid():
    files = [
        ROOT / "data/processed/BIST_2026_Validated.csv",
        ROOT / "data/processed/ONS_2023_2026_Validated.csv",
        ROOT / "data/processed/PwC_UK_2026_Validated_v2.csv",
        ROOT / "data/processed/UKBDS_2026_Validated.csv",
    ]
    for path in files:
        frame = pd.read_csv(path)
        assert len(frame) > 0
        assert {"metric_id", "source_id", "value", "status"}.issubset(frame.columns)
        values = pd.to_numeric(frame["value"], errors="coerce")
        assert values.notna().all()
        assert values.between(0, 100).all()

def test_complete_extraction_and_visualisation_registers_exist():
    extraction = pd.read_csv(ROOT / "documentation/DATA_EXTRACTION_REGISTER.csv")
    catalogue = pd.read_csv(ROOT / "documentation/COMPLETE_VISUALISATION_CATALOGUE.csv")
    assert len(extraction) >= 10
    assert len(catalogue) == 12
    assert catalogue.chart_id.is_unique
    for path in catalogue.output_path:
        assert (ROOT / path).exists(), path

def test_ons_extractions_preserve_expected_dimensions():
    sector = pd.read_csv(ROOT / "outputs/tables/ONS_sector_adoption.csv")
    intensity = pd.read_csv(ROOT / "outputs/tables/ONS_technology_intensity.csv")
    headcount = pd.read_csv(ROOT / "outputs/tables/ONS_headcount_by_operations.csv")
    assert {"industry", "single_use_case", "two_or_more_use_cases", "total_ai_use"}.issubset(sector.columns)
    assert len(intensity) >= 8
    assert {"headcount_outcome", "uses_ai_to_improve_operations", "other_purposes_only"}.issubset(headcount.columns)

def test_static_exports_are_nonempty():
    charts = list((ROOT / "outputs/charts/python_analysis").glob("*.png"))
    svgs = list((ROOT / "outputs/charts/python_analysis").glob("*.svg"))
    assert len(charts) == 12
    assert len(svgs) == 12
    assert all(path.stat().st_size > 1000 for path in charts + svgs)
