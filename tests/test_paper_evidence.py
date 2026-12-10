"""The additional evidence used in the final paper reconciles with the raw sources
and the previously validated values, and the paper charts regenerate exactly."""
from __future__ import annotations

import hashlib

import pandas as pd
import pytest

from src import paper_charts, paper_evidence
from src.common import PROCESSED
from src.complete_analysis import parse_ons

pytestmark = pytest.mark.slow  # reads ODS workbooks


@pytest.fixture(scope="module")
def bist():
    return paper_evidence.extract_bist()


@pytest.fixture(scope="module")
def ukbds():
    return paper_evidence.extract_ukbds_ci()


def pct(frame, table, response):
    rows = frame[(frame.table == table) & (frame.response == response)]
    assert len(rows) == 1, (table, response)
    return float(rows.percent.iloc[0])


def test_processed_detail_files_match_fresh_extraction(bist, ukbds):
    pd.testing.assert_frame_equal(pd.read_csv(PROCESSED / "BIST_2026_Detail.csv"), bist, check_dtype=False)
    pd.testing.assert_frame_equal(pd.read_csv(PROCESSED / "UKBDS_2026_Policy_CI.csv"), ukbds, check_dtype=False)


def test_bist_detail_agrees_with_validated_headline_values(bist):
    validated = pd.read_csv(PROCESSED / "BIST_2026_Validated.csv").set_index("metric_id")["value"]
    assert pct(bist, 65, "Improved productivity of workforce") == validated["BIST26_WORKFORCE_PRODUCTIVITY"] == 71
    assert pct(bist, 65, "Developed new/ improved/ more flexible processes or operations") == validated["BIST26_PROCESS"]
    assert pct(bist, 60, "We have limited AI skills, expertise or knowledge") == validated["BIST26_SKILLS_LIMITATION"]
    assert pct(bist, 68, "Summary: Increase") == validated["BIST26_PRODUCTIVITY"]


def test_bist_same_base_comparison_uses_one_denominator(bist):
    """Productivity and staff wellbeing come from the same question and base (Table 65)."""
    t65 = bist[bist.table == 65]
    assert t65.unweighted_base.nunique() == 1 and int(t65.unweighted_base.iloc[0]) == 1224
    assert pct(bist, 65, "Improved staff retention and/ or wellbeing") == 17
    assert pct(bist, 60, "Our employees have concerns about job security or workload") == 18
    magnitude = bist[(bist.table == 68) & bist.response.str.startswith("Increase by")]
    assert round(magnitude[magnitude.response != "Increase by <10%"].share.sum() * 100) == 21


def test_ukbds_confidence_limits_bracket_estimates_and_match_headline(ukbds):
    assert (ukbds.lcl_95 <= ukbds.percent).all() and (ukbds.percent <= ukbds.ucl_95).all()
    total = ukbds[ukbds.breakdown == "All AI-using businesses"].set_index("response")["percent"]
    validated = pd.read_csv(PROCESSED / "UKBDS_2026_Validated.csv").set_index("metric_id")["value"]
    assert round(total["formal"]) == validated["UKBDS_AI_POLICY_FORMAL"]
    assert round(total["informal"]) == validated["UKBDS_AI_POLICY_INFORMAL"]
    assert round(total["none"]) == validated["UKBDS_AI_POLICY_NONE"]
    formal = ukbds[ukbds.response == "formal"].set_index("breakdown")
    # The size gradient claimed in the paper: intervals for micro and large firms do not overlap.
    assert formal.loc["Micro (1-9)", "ucl_95"] < formal.loc["Large (250+)", "lcl_95"]


def test_ons_trend_robustness_summaries():
    table = paper_evidence.ons_trend_robustness(parse_ons(write=False)["adoption_trend"]).set_index("specification")
    assert table.loc["First wave (Sep 2023)", "slope"] == 11.9
    assert table.loc["Latest wave (Jun 2026)", "slope"] == 34.9
    early = table.loc["Linear trend, first 6 waves (Sep 2023-Dec 2024)", "slope"]
    late = table.loc["Linear trend, last 6 waves (Mar 2025-Jun 2026)", "slope"]
    assert late > early  # percentage-point growth accelerated
    assert table.loc["Year-on-year change to Jun 2026", "slope"] == pytest.approx(9.8)


def test_paper_charts_regenerate_byte_identically(tmp_path, monkeypatch):
    committed = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in paper_charts.OUT.glob("P0*.png")}
    assert len(committed) == 7
    monkeypatch.setattr(paper_charts, "OUT", tmp_path)
    paper_charts.main()
    fresh = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in tmp_path.glob("P0*.png")}
    assert fresh == committed


def test_paper_charts_leave_global_matplotlib_style_untouched(tmp_path, monkeypatch):
    """Regression: a module-level rcParams update leaked into other chart pipelines in the same process."""
    import matplotlib.pyplot as plt

    before = {k: str(v) for k, v in plt.rcParams.items()}
    monkeypatch.setattr(paper_charts, "OUT", tmp_path)
    paper_charts.main()
    assert {k: str(v) for k, v in plt.rcParams.items()} == before
