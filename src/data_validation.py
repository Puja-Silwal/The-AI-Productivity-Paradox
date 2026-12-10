"""Validation checks for Stage 3 processed analytical tables.

Checks are intentionally conservative. A warning is preferable to silently
repairing an official value. No statistical inference is performed.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
REQUIRED = {"metric_id", "source_id", "value", "unit", "status"}

def as_number(value):
    try: return float(value)
    except (TypeError, ValueError): return None

def validate(path: Path) -> dict:
    issues, rows = [], []
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        fields = set(reader.fieldnames or [])
        missing = REQUIRED - fields
        if missing: issues.append(f"missing required columns: {sorted(missing)}")
        rows = list(reader)
    ids = [r.get("metric_id", "") for r in rows]
    duplicates = sorted({x for x in ids if x and ids.count(x) > 1})
    if duplicates and "year" not in fields and "period" not in fields:
        issues.append(f"duplicate metric ids without an explicit time field: {duplicates}")
    for i, row in enumerate(rows, 2):
        n = as_number(row.get("value"))
        if row.get("unit") == "percent" and n is not None and not 0 <= n <= 100:
            issues.append(f"row {i}: percentage outside 0..100")
        if row.get("status") not in {"verified", "provisional", "contradictory", "excluded"}:
            issues.append(f"row {i}: unknown status {row.get('status')!r}")
        if row.get("source_id", "") == "": issues.append(f"row {i}: missing source_id")
    return {"file": str(path.relative_to(ROOT)), "rows": len(rows), "issues": issues,
            "status": "pass" if not issues else "review"}

def main() -> None:
    report = [validate(p) for p in sorted(PROCESSED.glob("*.csv"))]
    out = ROOT / "documentation" / "validation_results.json"
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))

if __name__ == "__main__": main()
