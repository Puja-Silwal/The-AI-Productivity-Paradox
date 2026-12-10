"""Extract the additional source-table evidence used in the final paper and
compute descriptive robustness statistics.

Everything here is read from the preserved official files in ``data/raw``:

* BIST 2026 data tables (ODS), Tables 60, 65, 67, 68 and 78 - all response
  options with their published weighted shares and bases, so items asked of the
  same respondents can be compared on one denominator.
* UKBDS 2026 Table 49 with its published 95% confidence limits (``49_lcl`` and
  ``49_ucl`` sheets), by business size.
* ONS adoption trend and sector estimates (via ``parse_ons``).

No uncertainty is estimated where the publisher gives none: ONS and BIST
intervals are not published in the acquired files, so the ONS trend summaries
are descriptive statistics of published point estimates only.

Usage: ``python -m src.paper_evidence`` (writes processed CSVs and tables).
"""
from __future__ import annotations

import logging
import math

import numpy as np
import pandas as pd

from src.common import PROCESSED, RAW, ROOT, ons_wave_start
from src.complete_analysis import parse_ons

log = logging.getLogger(__name__)

TABLES = ROOT / "outputs" / "tables"
BIST_FILE = RAW / "BIST_2026" / "ai-adoption-survey-2026-data-tables.ods"
UKBDS_CI_FILE = RAW / "UKBDS_2026" / "DSIT_UK_Business_Data_Survey_2026_tables_with_confidence_limits.ods"
BIST_TABLES = (60, 65, 67, 68, 78)
UKBDS_ROWS = {
    "Total": "All AI-using businesses",
    "Size: Sole trader": "Sole traders",
    "Size: Micro (up to 9 employees)": "Micro (1-9)",
    "Size: Small (10 to 49 employees)": "Small (10-49)",
    "Size: Medium (50 to 249 employees)": "Medium (50-249)",
    "Size: Large (250 plus employees)": "Large (250+)",
}
UKBDS_COLS = {
    "Yes, a formal written policy": "formal",
    "Yes, an informal policy or guidance": "informal",
    "No": "none",
    "Don't know": "dont_know",
}


def _cells(sheet: pd.DataFrame) -> list[str]:
    return [v.strip() if isinstance(v, str) else "" for v in sheet.iloc[:, 0]]


def bist_table(sheet: pd.DataFrame, table: int) -> pd.DataFrame:
    """All response rows of a BIST 'Table N' block with Total share and bases."""
    col0 = _cells(sheet)
    starts = [i for i, v in enumerate(col0) if v.lower().startswith("table ")]
    start = col0.index(f"Table {table}")
    end = next((s for s in starts if s > start), len(col0))
    question, base_text = col0[start + 1], col0[start + 2]
    unweighted = weighted = None
    rows = []
    for r in range(start, end - 1):
        label = col0[r]
        if label == "Unweighted Bases":
            unweighted = int(sheet.iloc[r, 1])
        elif label == "Weighted Bases":
            weighted = int(sheet.iloc[r, 1])
        elif label and not label.startswith(("Table", "Base:", "Column", "Columns Tested")) and r > start + 2:
            share = sheet.iloc[r + 1, 1]
            if isinstance(share, (int, float)) and not math.isnan(share) and col0[r + 1] == "":
                rows.append({"response": label, "weighted_count": int(sheet.iloc[r, 1]), "share": float(share)})
    frame = pd.DataFrame(rows)
    frame.insert(0, "table", table)
    frame["question"] = question
    frame["base"] = base_text.replace("Base: ", "")
    frame["unweighted_base"] = unweighted
    frame["weighted_base"] = weighted
    frame["percent"] = (frame["share"] * 100).round(0)
    return frame


def extract_bist() -> pd.DataFrame:
    sheet = pd.read_excel(BIST_FILE, sheet_name="Tables", header=None, engine="odf")
    frame = pd.concat([bist_table(sheet, t) for t in BIST_TABLES], ignore_index=True)
    frame["source_file"] = BIST_FILE.relative_to(ROOT).as_posix()
    return frame


def extract_ukbds_ci() -> pd.DataFrame:
    sheets = pd.read_excel(UKBDS_CI_FILE, sheet_name=["49", "49_lcl", "49_ucl"], header=None, engine="odf")
    out = []
    for kind, name in (("estimate", "49"), ("lcl", "49_lcl"), ("ucl", "49_ucl")):
        sheet = sheets[name]
        header_row = _cells(sheet).index("Breakdown")
        header = [str(v).strip() for v in sheet.iloc[header_row]]
        for r in range(header_row + 1, len(sheet)):
            label = str(sheet.iloc[r, 0]).strip()
            if label not in UKBDS_ROWS:
                continue
            for col, key in UKBDS_COLS.items():
                value = sheet.iloc[r, header.index(col)]
                out.append({"breakdown": UKBDS_ROWS[label], "response": key, "kind": kind,
                            "value": pd.to_numeric(value, errors="coerce") * 100,
                            "unweighted_base": int(sheet.iloc[r, header.index("Unweighted base")])})
    long = pd.DataFrame(out)
    wide = long.pivot_table(index=["breakdown", "response", "unweighted_base"], columns="kind", values="value").reset_index()
    wide = wide.rename(columns={"estimate": "percent", "lcl": "lcl_95", "ucl": "ucl_95"})
    wide.columns.name = None
    order = list(UKBDS_ROWS.values())
    wide["order"] = wide["breakdown"].map(order.index)
    wide = wide.sort_values(["order", "response"]).drop(columns="order").round(1).reset_index(drop=True)
    wide["source_file"] = UKBDS_CI_FILE.relative_to(ROOT).as_posix()
    return wide[["breakdown", "response", "percent", "lcl_95", "ucl_95", "unweighted_base", "source_file"]]


def ons_trend_robustness(trend: pd.DataFrame) -> pd.DataFrame:
    """Descriptive summaries of the published ONS wave estimates (no sampling error is available)."""
    t = trend.copy()
    t["start"] = pd.to_datetime(t["period"].map(ons_wave_start))
    t["years"] = (t["start"] - t["start"].iloc[0]).dt.days / 365.25
    y = t["adoption_percent"].to_numpy(float)
    x = t["years"].to_numpy(float)
    logit = np.log(y / (100 - y))

    def slope(xs, ys):
        b, a = np.polyfit(xs, ys, 1)
        fitted = a + b * xs
        r2 = 1 - ((ys - fitted) ** 2).sum() / ((ys - ys.mean()) ** 2).sum()
        return b, r2

    rows = []
    b, r2 = slope(x, y)
    rows.append(("Linear trend, all 12 waves", "percentage points per year", b, r2))
    half = len(t) // 2
    for label, sl in (("first 6 waves (Sep 2023-Dec 2024)", slice(0, half)), ("last 6 waves (Mar 2025-Jun 2026)", slice(half, None))):
        b, r2 = slope(x[sl], y[sl])
        rows.append((f"Linear trend, {label}", "percentage points per year", b, r2))
    b, r2 = slope(x, logit)
    rows.append(("Log-odds trend, all 12 waves", "log-odds per year", b, r2))
    for label, sl in (("first 6 waves", slice(0, half)), ("last 6 waves", slice(half, None))):
        b, r2 = slope(x[sl], logit[sl])
        rows.append((f"Log-odds trend, {label}", "log-odds per year", b, r2))
    frame = pd.DataFrame(rows, columns=["specification", "unit", "slope", "r_squared"])
    # Same-quarter year-on-year changes avoid any seasonal pattern in wave timing.
    yoy = []
    for i in range(4, len(t)):
        yoy.append({"specification": f"Year-on-year change to {t['start'].iloc[i]:%b %Y}",
                    "unit": "percentage points", "slope": y[i] - y[i - 4], "r_squared": np.nan})
    summary = [
        {"specification": "First wave (Sep 2023)", "unit": "percent", "slope": y[0], "r_squared": np.nan},
        {"specification": "Latest wave (Jun 2026)", "unit": "percent", "slope": y[-1], "r_squared": np.nan},
        {"specification": "Ratio latest/first", "unit": "ratio", "slope": y[-1] / y[0], "r_squared": np.nan},
    ]
    return pd.concat([pd.DataFrame(summary), frame, pd.DataFrame(yoy)], ignore_index=True).round(3)


def sector_dispersion(sector: pd.DataFrame) -> pd.DataFrame:
    s = sector["total_ai_use"].astype(float)
    q1, q3 = s.quantile([0.25, 0.75])
    top, bottom = sector.loc[s.idxmax()], sector.loc[s.idxmin()]
    return pd.DataFrame([
        ("Sectors reported", s.size), ("Median sector adoption (%)", s.median()),
        ("Lower quartile (%)", q1), ("Upper quartile (%)", q3),
        (f"Highest: {top['industry']} (%)", s.max()), (f"Lowest: {bottom['industry']} (%)", s.min()),
        ("Range (percentage points)", s.max() - s.min()),
    ], columns=["statistic", "value"]).round(1)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    TABLES.mkdir(parents=True, exist_ok=True)
    bist = extract_bist()
    bist.to_csv(PROCESSED / "BIST_2026_Detail.csv", index=False)
    ukbds = extract_ukbds_ci()
    ukbds.to_csv(PROCESSED / "UKBDS_2026_Policy_CI.csv", index=False)
    ons = parse_ons(write=False)
    ons_trend_robustness(ons["adoption_trend"]).to_csv(TABLES / "ons_trend_robustness.csv", index=False)
    sector_dispersion(ons["sector_adoption"]).to_csv(TABLES / "ons_sector_dispersion.csv", index=False)
    log.info("BIST detail rows: %d; UKBDS CI rows: %d", len(bist), len(ukbds))


if __name__ == "__main__":
    main()
