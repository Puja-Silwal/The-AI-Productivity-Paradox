"""Load and validate the source-specific tables used by the dashboard.

Each survey stays in its own table: nothing here joins, pools or re-weights
independent survey populations.
"""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

import pandas as pd

from .config import DATASETS

REQUIRED = {
    "bist": {"metric_id", "question_or_measure", "value", "unit", "population", "denominator", "status"},
    "ons": {"metric_id", "period", "value", "unit", "population", "denominator", "status"},
    "pwc": {"metric_id", "measure", "value", "unit", "population", "denominator_status", "status"},
    "ukbds": {"metric_id", "breakdown", "value", "unit", "population", "unweighted_base", "status"},
    "ons_trend": {"period", "adoption_percent"},
    "ons_intensity": {"period", "average_ai_technologies"},
    "evidence_map": {"domain", "sources", "evidence_strength", "limitation"},
}
NUMERIC = {
    "bist": ["value"],
    "ons": ["value"],
    "pwc": ["value"],
    "ukbds": ["value", "unweighted_base"],
    "ons_trend": ["adoption_percent"],
    "ons_intensity": ["average_ai_technologies"],
}
# Columns that must hold percentages in 0-100 regardless of a unit column.
PERCENT_COLUMNS = {"ons_trend": "adoption_percent"}
UNIQUE_KEYS = {
    "bist": ["metric_id"],
    "ons": ["metric_id", "period"],
    "pwc": ["metric_id"],
    "ukbds": ["metric_id"],
    "ons_trend": ["period"],
    "ons_intensity": ["period"],
    "evidence_map": ["domain"],
}


class DashboardDataError(ValueError):
    """Raised when an input table fails validation; the message names the file."""


def validate(name: str, frame: pd.DataFrame, source: str = "<frame>") -> pd.DataFrame:
    """Validate one table and return a copy with numeric columns coerced."""
    if name not in REQUIRED:
        raise DashboardDataError(f"Unknown dataset {name!r}")
    if frame.empty:
        raise DashboardDataError(f"Dashboard dataset is empty: {source}")
    missing = REQUIRED[name] - set(frame.columns)
    if missing:
        raise DashboardDataError(f"{source} is missing columns: {sorted(missing)}")
    frame = frame.copy()

    for col in NUMERIC.get(name, ()):
        try:
            frame[col] = pd.to_numeric(frame[col], errors="raise")
        except (TypeError, ValueError) as exc:
            raise DashboardDataError(f"{source}: non-numeric value in column {col!r}") from exc
        if frame[col].isna().any():
            raise DashboardDataError(f"{source}: missing value in column {col!r}")

    if "unit" in frame:
        percent = frame["unit"].eq("percent")
        bad = percent & ~frame["value"].between(0, 100)
        if bad.any():
            raise DashboardDataError(f"{source}: percentage outside 0-100 for {frame.loc[bad, 'metric_id'].tolist()}")
    if name in PERCENT_COLUMNS and not frame[PERCENT_COLUMNS[name]].between(0, 100).all():
        raise DashboardDataError(f"{source}: percentage outside 0-100")

    if frame.duplicated(UNIQUE_KEYS[name]).any():
        raise DashboardDataError(f"{source}: duplicate rows for key {UNIQUE_KEYS[name]}")
    return frame


def load_data(datasets: Mapping[str, Path] | None = None) -> dict[str, pd.DataFrame]:
    """Read and validate every dashboard table; fail fast with a clear message."""
    datasets = DATASETS if datasets is None else datasets
    out = {}
    for name, path in datasets.items():
        path = Path(path)
        if not path.exists():
            raise FileNotFoundError(
                f"Required dashboard dataset is missing: {path}. "
                "Regenerate outputs with `python -m src.stage5_execute` and `python -m src.complete_analysis`."
            )
        out[name] = validate(name, pd.read_csv(path), path.name)
    return out
