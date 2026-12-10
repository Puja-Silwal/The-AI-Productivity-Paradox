"""Paths and fixed presentation constants for the COM7203 dashboard."""
from __future__ import annotations

import os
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
    # Full 12-wave ONS series extracted from the raw ONS Figure 1/2 downloads
    # by `python -m src.complete_analysis` (the validated ONS table keeps only
    # the first and last wave, which must not be drawn as a two-point trend).
    "ons_trend": TABLES / "ONS_adoption_trend.csv",
    "ons_intensity": TABLES / "ONS_technology_intensity.csv",
    "evidence_map": TABLES / "productivity_dividend_evidence_map.csv",
}

HOST = os.environ.get("COM7203_DASH_HOST", "127.0.0.1")
PORT = int(os.environ.get("COM7203_DASH_PORT", "8050"))

# Categorical slots in fixed order (validated reference palette). Colour follows
# the population an estimate describes, never its rank, so a filter never repaints.
CATEGORICAL = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
POPULATION_COLOURS = {
    "UK workers": CATEGORICAL[0],
    "UK workers using AI": CATEGORICAL[1],
    "UK senior executives": CATEGORICAL[2],
    "UK managers": CATEGORICAL[3],
    "UK non-managers": CATEGORICAL[4],
    "AI-using respondents": CATEGORICAL[0],
    "UK businesses using AI": CATEGORICAL[0],
    "AI-using small businesses with 10-49 employees": CATEGORICAL[1],
}
TEXT = "#172033"
MUTED = "#526071"
