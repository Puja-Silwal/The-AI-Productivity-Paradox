"""Documented, non-destructive transformations for Stage 3.

The authoritative raw files remain untouched. Future runs should import raw
values, attach provenance fields, preserve suppression markers, and export one
source-specific tidy table per survey. No cross-survey respondent-level merge
is permitted.
"""
from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True)
class Provenance:
    source_id: str
    source_file: str
    population: str
    denominator: str
    weighting: str
    transformation: str = "none"

def normalise_suppression(value: str) -> str:
    """Preserve official suppression markers as text; never convert to zero."""
    return value.strip() if value is not None else ""

def percentage(value: str):
    """Parse a percentage only when numeric; return None for c, n/a, blank."""
    try: return float(value.strip().replace("%", ""))
    except (AttributeError, ValueError): return None
