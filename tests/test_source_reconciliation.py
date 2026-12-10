"""Reconcile every verified processed value with the original official source file.

These tests read the raw ONS CSV downloads and the DSIT ODS workbooks directly,
so a processed value can only be marked ``verified`` if it is reproducible from
the acquired raw files. PwC (web release, no raw table) and the Bank of England
context table are outside the scope of this check and are documented as such.
"""
from __future__ import annotations

import math

import pandas as pd
import pytest

from src.common import PROCESSED, RAW
from src.complete_analysis import parse_ons

pytestmark = pytest.mark.slow  # ODS parsing takes a few seconds


@pytest.fixture(scope="module")
def processed():
    return {
        "bist": pd.read_csv(PROCESSED / "BIST_2026_Validated.csv"),
        "ons": pd.read_csv(PROCESSED / "ONS_2023_2026_Validated.csv"),
        "ukbds": pd.read_csv(PROCESSED / "UKBDS_2026_Validated.csv"),
    }


@pytest.fixture(scope="module")
def ons_raw():
    return parse_ons(write=False)


@pytest.fixture(scope="module")
def bist_raw():
    return pd.read_excel(RAW / "BIST_2026" / "ai-adoption-survey-2026-data-tables.ods", sheet_name="Tables", header=None, engine="odf")


@pytest.fixture(scope="module")
def ukbds_raw():
    return pd.read_excel(RAW / "UKBDS_2026" / "DSIT_UK_Business_Data_Survey_2026_tables.ods", sheet_name="49", header=None, engine="odf")


def bist_share(sheet: pd.DataFrame, table: int, label: str) -> float:
    """Weighted 'Total' share for a response row in a BIST 'Table N' block.

    BIST tables list a count row followed by a proportion row; the proportion
    sits in column 1 of the row after the label.
    """
    col0 = [v if isinstance(v, str) else "" for v in sheet.iloc[:, 0]]
    starts = [i for i, v in enumerate(col0) if v.strip().lower().startswith("table ")]
    start = col0.index(f"Table {table}")
    end = next((s for s in starts if s > start), len(col0))
    for row in range(start, end - 1):
        if col0[row].strip() == label:
            return float(sheet.iloc[row + 1, 1])
    raise AssertionError(f"Row {label!r} not found in BIST Table {table}")


def value_of(frame: pd.DataFrame, metric_id: str, **extra) -> float:
    rows = frame[frame.metric_id == metric_id]
    for col, val in extra.items():
        rows = rows[rows[col] == val]
    assert len(rows) == 1, f"{metric_id} {extra} should identify exactly one row"
    return float(rows.value.iloc[0])


BIST_EXPECTED = {
    "BIST26_WORKFORCE_PRODUCTIVITY": [(65, "Improved productivity of workforce")],
    "BIST26_PROCESS": [(65, "Developed new/ improved/ more flexible processes or operations")],
    "BIST26_PRODUCTIVITY": [(68, "Summary: Increase")],
    "BIST26_COST_REDUCTION": [(67, "It has significantly reduced operating costs"), (67, "It has slightly reduced operating costs")],
    "BIST26_COST_NO_EFFECT": [(67, "It has had no impact on operating costs")],
    "BIST26_SKILLS_LIMITATION": [(60, "We have limited AI skills, expertise or knowledge")],
    "BIST26_BIAS_ACCURACY": [(60, "We have concerns about bias or lack of accuracy")],
    "BIST26_EFFICIENCY_DRIVER": [(78, "Increase efficiency or productivity")],
}


@pytest.mark.parametrize("metric_id", sorted(BIST_EXPECTED))
def test_bist_values_match_ods_tables(metric_id, processed, bist_raw):
    raw_share = sum(bist_share(bist_raw, table, label) for table, label in BIST_EXPECTED[metric_id])
    assert value_of(processed["bist"], metric_id) == round(raw_share * 100)


def test_bist_headline_adoption_is_not_marked_verified(processed, bist_raw):
    """Table 3 gives 29% adopted + 5% adopting; the 32% field cannot be reproduced."""
    assert round(bist_share(bist_raw, 3, "We have adopted some AI tools in our organisation") * 100) == 29
    row = processed["bist"][processed["bist"].metric_id == "BIST26_ADOPTION"].iloc[0]
    assert row.status == "provisional"


def test_bist_verified_rows_are_all_reconciled(processed):
    verified = set(processed["bist"].loc[processed["bist"].status == "verified", "metric_id"])
    assert verified <= set(BIST_EXPECTED)


def test_ons_values_match_chart_downloads(processed, ons_raw):
    ons = processed["ons"]
    trend = ons_raw["adoption_trend"]
    assert value_of(ons, "ONS_ADOPTION_TREND", period="2023-09-18 to 2023-10-01") == trend.adoption_percent.iloc[0]
    assert value_of(ons, "ONS_ADOPTION_TREND", period="2026-06-15 to 2026-06-28") == trend.adoption_percent.iloc[-1]
    assert value_of(ons, "ONS_AVG_TECHNOLOGIES") == ons_raw["technology_intensity"].average_ai_technologies.iloc[-1]

    sector = ons_raw["sector_adoption"].set_index("industry").total_ai_use
    assert value_of(ons, "ONS_SECTOR_INFO_COMM") == pytest.approx(sector["Information and communication"])
    assert value_of(ons, "ONS_SECTOR_CONSTRUCTION") == pytest.approx(sector["Construction"])

    purpose = ons_raw["purpose_by_size"].set_index("category")
    assert value_of(ons, "ONS_PURPOSE_OPERATIONS") == purpose.loc["Improve business operations", "250 +"]

    headcount = ons_raw["headcount_by_operations"].set_index("headcount_outcome").uses_ai_to_improve_operations
    assert value_of(ons, "ONS_HEADCOUNT_OPS_NO_CHANGE") == headcount["No change"]
    assert value_of(ons, "ONS_HEADCOUNT_OPS_REDUCED") == headcount["Reduced headcount"]

    training = ons_raw["training_by_barrier"].set_index("approach").lack_of_expertise_barrier
    assert value_of(ons, "ONS_TRAINING_BARRIER") == training["Training or retraining existing staff"]


def test_ons_unreproducible_value_is_provisional(processed, ons_raw):
    """ONS_TRAINING_GENERAL (11%) is a bulletin-text figure absent from the acquired CSVs."""
    row = processed["ons"][processed["ons"].metric_id == "ONS_TRAINING_GENERAL"].iloc[0]
    published = ons_raw["training_by_size"].drop(columns="category").to_numpy().ravel()
    assert not any(math.isclose(row.value, v) for v in published)
    assert row.status == "provisional"


def test_ons_adoption_series_is_complete_and_clean(ons_raw):
    trend = ons_raw["adoption_trend"]
    assert len(trend) == 12
    assert not trend.period.str.contains("<", regex=False).any()
    assert trend.adoption_percent.between(0, 100).all()


def test_ukbds_policy_matches_table_49(processed, ukbds_raw):
    table = ukbds_raw.set_index(0)
    total, small = table.loc["Total"], table.loc["Size: Small (10 to 49 employees)"]
    ukbds = processed["ukbds"]
    assert value_of(ukbds, "UKBDS_AI_POLICY_FORMAL") == round(total[1] * 100)
    assert value_of(ukbds, "UKBDS_AI_POLICY_INFORMAL") == round(total[2] * 100)
    assert value_of(ukbds, "UKBDS_AI_POLICY_NONE") == round(total[3] * 100)
    assert value_of(ukbds, "UKBDS_AI_POLICY_SMALL_FORMAL") == round(small[1] * 100)
    bases = ukbds.set_index("metric_id").unweighted_base
    assert bases["UKBDS_AI_POLICY_FORMAL"] == total[5] == 1870
    assert bases["UKBDS_AI_POLICY_SMALL_FORMAL"] == small[5] == 350


def test_raw_files_match_published_checksums():
    """Raw downloads are byte-identical to the acquired originals (see data/raw/official/SHA256SUMS)."""
    import hashlib

    manifest = (RAW / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    assert len(manifest) == 14
    for line in manifest:
        digest, name = line.split(maxsplit=1)
        path = RAW / name.lstrip("*")
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest, name
