"""Stage 3 source inspection utilities.

Standard-library first. Optional pandas/odfpy support is deliberately not required.
The script is read-only: it inventories source files and reports structure; it does
not alter raw data or infer missing observations.
"""
from __future__ import annotations

import csv
import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "official"

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def archive_members(path: Path):
    with zipfile.ZipFile(path) as z:
        return z.namelist()

def inspect_file(path: Path) -> dict:
    result = {"file": str(path.relative_to(ROOT)), "bytes": path.stat().st_size,
              "sha256": sha256(path), "suffix": path.suffix.lower()}
    if path.suffix.lower() in {".ods", ".xlsx", ".pptx", ".docx"}:
        try:
            members = archive_members(path)
            result["archive_member_count"] = len(members)
            result["has_content_or_workbook"] = any(x in members for x in ("content.xml", "xl/workbook.xml"))
        except zipfile.BadZipFile as exc:
            result["error"] = f"invalid zip container: {exc}"
    elif path.suffix.lower() == ".csv":
        with path.open(newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f)
            rows = list(reader)
        result["rows"] = max(0, len(rows) - 1)
        result["columns"] = rows[0] if rows else []
    return result

def main() -> None:
    files = sorted(RAW.rglob("*"))
    report = [inspect_file(p) for p in files if p.is_file()]
    out = ROOT / "documentation" / "source_inspection.json"
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
