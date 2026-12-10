"""Shared paths and parsing helpers for the analysis scripts, notebook and dashboard.

Keeping these in one place stops the notebook, the batch scripts and the
dashboard from drifting apart when they read the same official source files.
"""
from __future__ import annotations

import csv
import re
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "official"
PROCESSED = ROOT / "data" / "processed"
TABLES = ROOT / "outputs" / "tables"
CHARTS = ROOT / "outputs" / "charts"
DOCS = ROOT / "documentation"

_BR_TAG = re.compile(r"<\s*br\s*/?\s*>", flags=re.IGNORECASE)
_WAVE = re.compile(r"^(\d{1,2} [A-Za-z]+ \d{4}) to (\d{1,2} [A-Za-z]+ \d{4})$")


def read_csv_rows(path: Path) -> list[list[str]]:
    """Read a CSV file as raw rows (ONS chart downloads have free-text headers)."""
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.reader(handle))


def to_number(value) -> float:
    """Parse a published numeric cell; non-numeric markers (c, n/a, blank) become NaN.

    Suppression markers are never converted to zero.
    """
    try:
        return float(str(value).replace("%", "").strip())
    except (TypeError, ValueError):
        return float("nan")


def clean_ons_period(label: str) -> str:
    """Remove the HTML line-break markup ONS embeds in chart-download period labels.

    ONS CSVs contain values such as ``"18 September 2023 <br>to 1 Oc<BR>tober 2023"``;
    the tag can appear mid-word, so it is deleted rather than replaced by a space.
    """
    text = _BR_TAG.sub("", str(label))
    return " ".join(text.split())


def ons_wave_start(label: str) -> date:
    """Return the fieldwork start date of a cleaned ONS wave label."""
    match = _WAVE.match(clean_ons_period(label))
    if not match:
        raise ValueError(f"Unrecognised ONS wave label: {label!r}")
    return datetime.strptime(match.group(1), "%d %B %Y").date()


def ons_wave_short_label(label: str) -> str:
    """Compact axis label for a two-week ONS wave, e.g. ``'Sep 2023'`` (fieldwork start)."""
    return ons_wave_start(label).strftime("%b %Y")
