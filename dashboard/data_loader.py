from __future__ import annotations

import pandas as pd
from .config import DATASETS

REQUIRED = {
    "bist": {"metric_id", "value", "population", "denominator", "status"},
    "ons": {"metric_id", "period", "value", "population", "denominator"},
    "pwc": {"metric_id", "measure", "value", "population", "denominator_status"},
    "ukbds": {"metric_id", "value", "population", "unweighted_base"},
    "evidence_map": {"domain", "sources", "evidence_strength", "limitation"},
}

def _read(name, path):
    if not path.exists():
        raise FileNotFoundError(f"Required dashboard dataset is missing: {path}")
    frame = pd.read_csv(path)
    missing = REQUIRED[name] - set(frame.columns)
    if missing:
        raise ValueError(f"{path.name} is missing columns: {sorted(missing)}")
    if "value" in frame:
        frame["value"] = pd.to_numeric(frame["value"], errors="raise")
        if ((frame["value"] < 0) | (frame["value"] > 100)).any():
            raise ValueError(f"Percentage value outside 0-100 in {path.name}")
    if frame.empty:
        raise ValueError(f"Dashboard dataset is empty: {path.name}")
    return frame

def load_data():
    return {name: _read(name, path) for name, path in DATASETS.items()}
