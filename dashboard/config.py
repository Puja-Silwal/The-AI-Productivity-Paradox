from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
TABLES = ROOT / "outputs" / "tables"
CHART_OUTPUT = ROOT / "outputs" / "charts" / "python_dashboard"

DATASETS = {
    "bist": DATA / "BIST_2026_Validated.csv",
    "ons": DATA / "ONS_2023_2026_Validated.csv",
    "pwc": DATA / "PwC_UK_2026_Validated_v2.csv",
    "ukbds": DATA / "UKBDS_2026_Validated.csv",
    "evidence_map": TABLES / "productivity_dividend_evidence_map.csv",
}
