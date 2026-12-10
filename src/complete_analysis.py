"""Reproducible source-specific extraction, analysis and static visualisation.

This pipeline reads only acquired official source files and Stage 5 validated
tables. It keeps survey populations separate, preserves suppression markers,
and creates descriptive outputs only. It does not estimate denominators or
calculate a productivity-dividend score.

Run from the project root (after ``python -m src.stage5_execute``)::

    python -m src.complete_analysis
"""
from __future__ import annotations

import logging
import sys
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402  (backend must be set first)

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.common import (  # noqa: E402
    DOCS,
    PROCESSED,
    RAW,
    TABLES,
    clean_ons_period,
    ons_wave_short_label,
    read_csv_rows,
    to_number,
)

CHARTS = ROOT / "outputs" / "charts" / "python_analysis"
EVIDENCE_MAP = TABLES / "productivity_dividend_evidence_map.csv"
LOG = logging.getLogger("complete_analysis")


def save_table(frame: pd.DataFrame, name: str) -> Path:
    path = TABLES / name
    frame.to_csv(path, index=False)
    return path


def save_fig(fig, chart_id: str) -> None:
    fig.tight_layout(rect=(0, 0.12, 1, 1))
    # Fixed SVG hash salt and no PNG timestamp keep re-runs byte-stable.
    fig.savefig(CHARTS / f"{chart_id}.png", dpi=220, bbox_inches="tight", metadata={"Software": None})
    fig.savefig(CHARTS / f"{chart_id}.svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)


def note(ax, text: str) -> None:
    ax.text(0.01, -0.25, text, transform=ax.transAxes, fontsize=8, color="#444444", va="top")


def _table_after(rows: list[list[str]], predicate) -> tuple[int, list[str]]:
    for index, row in enumerate(rows):
        if predicate(row):
            return index, row
    raise ValueError("Expected header row not found in ONS chart download")


def parse_ons(raw: Path = RAW, write: bool = True) -> dict[str, pd.DataFrame]:
    """Extract the ONS 2023-2026 chart downloads into tidy source-specific tables."""
    folder = raw / "ONS_2023_2026"
    out: dict[str, pd.DataFrame] = {}

    for key, filename, value_col in [
        ("adoption_trend", "figure1_adoption_trend.csv", "adoption_percent"),
        ("technology_intensity", "figure2_adoption_intensity.csv", "average_ai_technologies"),
    ]:
        rows = read_csv_rows(folder / filename)
        start, _ = _table_after(rows, lambda r: bool(r) and r[0] == "Date")
        frame = pd.DataFrame(rows[start + 1:], columns=["period", value_col])
        frame = frame[frame["period"].str.strip() != ""].copy()
        frame["period"] = frame["period"].map(clean_ons_period)
        frame[value_col] = frame[value_col].map(to_number)
        out[key] = frame.reset_index(drop=True)

    rows = read_csv_rows(folder / "figure3_sector_adoption.csv")
    start, _ = _table_after(rows, lambda r: bool(r) and r[0] == "Industry")
    sector = pd.DataFrame(rows[start + 1:], columns=["industry", "two_or_more_use_cases", "single_use_case"])
    sector = sector[sector["industry"] != ""].copy()
    for col in ("two_or_more_use_cases", "single_use_case"):
        sector[col] = sector[col].map(to_number)
    # ONS note 2: the total bar height is the proportion using AI, i.e. the component sum.
    sector["total_ai_use"] = sector[["two_or_more_use_cases", "single_use_case"]].sum(axis=1).round(1)
    out["sector_adoption"] = sector.reset_index(drop=True)

    for key, filename in [
        ("purpose_by_size", "figure5_purpose.csv"),
        ("training_by_size", "figure12_training_approaches.csv"),
        ("headcount_by_size", "figure7_headcount.csv"),
    ]:
        rows = read_csv_rows(folder / filename)
        start, header = _table_after(rows, lambda r: bool(r) and r[0].strip() == "Industry size band")
        cols = [x.strip() or "unknown" for x in header]
        frame = pd.DataFrame(rows[start + 1:], columns=cols)
        frame = frame[frame[cols[0]] != ""].copy()
        for col in cols[1:]:
            frame[col] = frame[col].map(to_number)
        out[key] = frame.rename(columns={cols[0]: "category"}).reset_index(drop=True)

    rows = read_csv_rows(folder / "figure8_headcount_operations.csv")
    start, _ = _table_after(rows, lambda r: len(r) > 1 and "Uses AI to improve" in r[1])
    frame = pd.DataFrame(rows[start + 1:], columns=["headcount_outcome", "uses_ai_to_improve_operations", "other_purposes_only"])
    frame = frame[frame["headcount_outcome"] != ""].copy()
    for col in frame.columns[1:]:
        frame[col] = frame[col].map(to_number)
    out["headcount_by_operations"] = frame.reset_index(drop=True)

    rows = read_csv_rows(folder / "figure11_training_by_expertise_barrier.csv")
    start, _ = _table_after(rows, lambda r: len(r) > 1 and "Cite lack of expertise" in r[1])
    frame = pd.DataFrame(rows[start + 1:], columns=["approach", "lack_of_expertise_barrier", "no_barriers"])
    frame = frame[frame["approach"] != ""].copy()
    for col in frame.columns[1:]:
        frame[col] = frame[col].map(to_number)
    out["training_by_barrier"] = frame.reset_index(drop=True)

    if write:
        for key, value in out.items():
            save_table(value, f"ONS_{key}.csv")
    return out


def load_validated() -> dict[str, pd.DataFrame]:
    names = {
        "bist": "BIST_2026_Validated.csv",
        "bist_compare": "BIST_2025_2026_Comparison.csv",
        "pwc": "PwC_UK_2026_Validated_v2.csv",
        "ukbds": "UKBDS_2026_Validated.csv",
    }
    return {key: pd.read_csv(PROCESSED / filename) for key, filename in names.items()}


def load_evidence_map() -> pd.DataFrame:
    """The single qualitative evidence map shared by the dashboard, Power BI and C12."""
    if not EVIDENCE_MAP.exists():
        raise FileNotFoundError(f"{EVIDENCE_MAP} is missing; run `python -m src.stage5_execute` first")
    return pd.read_csv(EVIDENCE_MAP)


def _wave_axis(ax, periods: pd.Series) -> None:
    ax.set_xticks(range(len(periods)), [ons_wave_short_label(p) for p in periods], rotation=45, ha="right", fontsize=8)
    ax.set_xlabel("ONS BICS wave (fieldwork start; each wave covers two weeks)")


def make_charts(ons: dict[str, pd.DataFrame], data: dict[str, pd.DataFrame], evidence: pd.DataFrame) -> None:
    d = ons["adoption_trend"]
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.plot(range(len(d)), d.adoption_percent, marker="o", color="#1f4e79")
    ax.set_ylim(0, 100)
    ax.set_ylabel("Businesses reporting AI use (%)")
    _wave_axis(ax, d.period)
    ax.set_title("C01 — UK AI adoption has risen across ONS waves")
    note(ax, "Source: ONS Figure 1, 2023–2026. Businesses with 10+ employees; weighted waves; not a panel.")
    save_fig(fig, "C01_ONS_adoption_trend")

    d = ons["technology_intensity"]
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.plot(range(len(d)), d.average_ai_technologies, marker="o", color="#5b9bd5")
    ax.set_ylim(0, max(2.0, float(d.average_ai_technologies.max()) * 1.15))
    ax.set_ylabel("Average AI technologies per adopting business")
    _wave_axis(ax, d.period)
    ax.set_title("C02 — Average AI-use intensity has changed modestly")
    note(ax, "Source: ONS Figure 2. Mean is conditional on businesses reporting AI use; it is not an output or productivity measure.")
    save_fig(fig, "C02_ONS_technology_intensity")

    d = ons["sector_adoption"].sort_values("total_ai_use")
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(d.industry, d.single_use_case, label="Single use case", color="#9dc3e6")
    ax.barh(d.industry, d.two_or_more_use_cases, left=d.single_use_case, label="Two or more use cases", color="#2f75b5")
    ax.set_xlabel("Businesses using AI (%)")
    ax.set_title("C03 — AI adoption differs by industry")
    ax.legend()
    note(ax, "Source: ONS Figure 3, June 2026. Stacked components are reported use categories; total height is AI use.")
    save_fig(fig, "C03_ONS_sector_adoption")

    d = ons["purpose_by_size"].set_index("category")
    fig, ax = plt.subplots(figsize=(10, 6))
    d.T.plot(kind="bar", ax=ax, color=["#4472c4", "#70ad47", "#ed7d31", "#a5a5a5"])
    ax.set_ylabel("Businesses reporting purpose (%)")
    ax.set_xlabel("Employment size band")
    ax.set_title("C04 — Improving operations is the leading reported AI purpose")
    ax.legend(title="Purpose", fontsize=7)
    note(ax, "Source: ONS Figure 5, June 2026. Multiple responses permitted; purpose percentages are not mutually exclusive.")
    save_fig(fig, "C04_ONS_purpose_by_size")

    bist = data["bist"]
    d = bist[bist.metric_id.isin(["BIST26_WORKFORCE_PRODUCTIVITY", "BIST26_PROCESS", "BIST26_PRODUCTIVITY"])]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(d.question_or_measure, d.value, color="#4472c4")
    ax.set_ylim(0, 100)
    ax.set_ylabel("Reported share (%)")
    ax.tick_params(axis="x", rotation=25, labelsize=8)
    ax.set_title("C05 — Employer-reported organisational value outcomes")
    note(ax, "Source: DSIT BIST 2026. AI-using respondents; self-reported outcomes; question bases must not be assumed identical.")
    save_fig(fig, "C05_BIST_employer_value")

    d = bist[bist.metric_id.isin(["BIST26_COST_REDUCTION", "BIST26_COST_NO_EFFECT"])]
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.bar(d.question_or_measure, d.value, color="#70ad47")
    ax.set_ylim(0, 100)
    ax.set_ylabel("Reported share (%)")
    ax.tick_params(axis="x", rotation=25, labelsize=8)
    ax.set_title("C06 — Selected reported operating-cost outcomes")
    note(ax, "Source: DSIT BIST 2026. These categories are not a productivity-share measure and do not establish employee benefit sharing.")
    save_fig(fig, "C06_BIST_cost_outcomes")

    d = data["pwc"].sort_values("value")
    fig, ax = plt.subplots(figsize=(11, 8))
    ax.barh(d.measure, d.value, color="#ed7d31")
    ax.set_xlim(0, 100)
    ax.set_xlabel("Reported share (%)")
    ax.set_title("C07 — Employee-reported experience of AI at work")
    note(ax, "Source: PwC UK Hopes and Fears 2026. Item-level technical denominators are unavailable; descriptive use is provisional and not a matched employer comparison.")
    save_fig(fig, "C07_PwC_employee_experience")

    d = ons["training_by_barrier"]
    fig, ax = plt.subplots(figsize=(10, 6))
    x = np.arange(len(d))
    w = 0.38
    ax.bar(x - w / 2, d.lack_of_expertise_barrier, w, label="Lack of expertise barrier", color="#a5a5a5")
    ax.bar(x + w / 2, d.no_barriers, w, label="No barriers", color="#5b9bd5")
    ax.set_xticks(x, d.approach, rotation=30, ha="right", fontsize=8)
    ax.set_ylabel("Businesses reporting approach (%)")
    ax.set_title("C08 — Skills response differs by reported expertise barrier")
    ax.legend()
    note(ax, "Source: ONS Figure 11, June 2026. Multiple responses permitted; subgroup comparison is descriptive, not causal.")
    save_fig(fig, "C08_ONS_training_by_barrier")

    d = ons["headcount_by_operations"]
    fig, ax = plt.subplots(figsize=(9, 5))
    d.set_index("headcount_outcome").plot(kind="bar", ax=ax, color=["#4472c4", "#ed7d31"])
    ax.set_ylabel("Businesses reporting outcome (%)")
    ax.set_xlabel("")
    ax.set_title("C09 — Conditional headcount reports by AI purpose")
    ax.legend(title="Group", fontsize=8)
    note(ax, "Source: ONS Figure 8, June 2026. Conditional business reports; not evidence that AI caused employment changes.")
    save_fig(fig, "C09_ONS_conditional_headcount")

    d = ons["training_by_size"].set_index("category")
    fig, ax = plt.subplots(figsize=(9, 5))
    d.T.plot(kind="bar", ax=ax, color=["#70ad47", "#a5a5a5", "#ed7d31", "#8064a2"])
    ax.set_ylabel("Businesses reporting approach (%)")
    ax.set_xlabel("Employment size band")
    ax.set_title("C10 — Reported approaches to integrating AI skills by size")
    ax.legend(title="Approach", fontsize=7)
    note(ax, "Source: ONS Figure 12, June 2026. Multiple responses permitted; size bands are not individual employees.")
    save_fig(fig, "C10_ONS_training_by_size")

    ukbds = data["ukbds"]
    d = ukbds[ukbds.metric_id.isin(["UKBDS_AI_POLICY_FORMAL", "UKBDS_AI_POLICY_INFORMAL", "UKBDS_AI_POLICY_NONE"])]
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.bar(d.breakdown, d.value, color="#8064a2")
    ax.set_ylim(0, 100)
    ax.set_ylabel("AI-using businesses (%)")
    ax.tick_params(axis="x", rotation=20)
    ax.set_title("C11 — AI policy status among AI-using businesses")
    note(ax, "Source: UKBDS 2026 Table 49. 'Don't know' (<1%) not shown. Policy presence is not evidence of effective governance or employee benefit sharing.")
    save_fig(fig, "C11_UKBDS_policy")

    save_table(evidence, "complete_productivity_dividend_evidence_map.csv")
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.axis("off")
    table = ax.table(cellText=evidence.values, colLabels=evidence.columns, loc="center", cellLoc="left")
    table.auto_set_font_size(False)
    table.set_fontsize(8)
    table.scale(1, 2)
    ax.set_title("C12 — Productivity Dividend evidence map", pad=20)
    note(ax, "Conceptual evidence map; no numerical dividend score. Employee experience does not establish employee value sharing.")
    save_fig(fig, "C12_productivity_dividend_evidence_map")


CATALOGUE_COLUMNS = ["chart_id", "chart_title", "research_question_area", "source_table_or_question", "source", "dataset", "metrics", "chart_type", "unit", "population_denominator", "output_path", "paper_section", "limitation"]
CATALOGUE_ROWS = [
    ["C01", "UK AI adoption trend", "A", "ONS Figure 1", "ONS_2023_2026", "adoption_trend", "period; adoption_percent", "line", "reported percentage", "Businesses with 10+ employees; weighted waves", "outputs/charts/python_analysis/C01_ONS_adoption_trend.png", "Findings/Discussion", "Trend, not panel and not causal"],
    ["C02", "AI-use intensity", "A", "ONS Figure 2", "ONS_2023_2026", "technology_intensity", "period; average_ai_technologies", "line", "mean count", "AI-using businesses", "outputs/charts/python_analysis/C02_ONS_technology_intensity.png", "Findings/Discussion", "Conditional mean"],
    ["C03", "Industry adoption differences", "A", "ONS Figure 3", "ONS_2023_2026", "sector_adoption", "industry; single_use_case; two_or_more_use_cases", "stacked bar", "percentage", "Businesses with 10+ employees", "outputs/charts/python_analysis/C03_ONS_sector_adoption.png", "Findings/Discussion", "Total is component sum"],
    ["C04", "AI purpose by business size", "A", "ONS Figure 5", "ONS_2023_2026", "purpose_by_size", "category; size bands", "grouped bar", "percentage", "Businesses using AI", "outputs/charts/python_analysis/C04_ONS_purpose_by_size.png", "Findings/Discussion", "Multiple responses"],
    ["C05", "Employer-reported value", "B", "BIST 2026 Table 65 and Table 68", "BIST_2026_Validated", "BIST_employer_value", "metric_id; value", "bar", "percentage", "AI-using respondents", "outputs/charts/python_analysis/C05_BIST_employer_value.png", "Findings/Discussion", "Question denominators differ"],
    ["C06", "Cost outcomes", "B", "BIST 2026 Table 67", "BIST_2026_Validated", "BIST_cost_outcomes", "metric_id; value", "bar", "percentage", "AI-using respondents", "outputs/charts/python_analysis/C06_BIST_cost_outcomes.png", "Findings/Discussion", "Not employee sharing"],
    ["C07", "Employee AI experience", "C", "PwC Hopes and Fears 2026", "PwC_UK_2026_Validated_v2", "pwc", "measure; value", "horizontal bar", "percentage", "UK workers; item-specific denominators unavailable", "outputs/charts/python_analysis/C07_PwC_employee_experience.png", "Findings/Discussion", "Provisional denominators"],
    ["C08", "Training response by expertise barrier", "D", "ONS Figure 11", "ONS_2023_2026", "training_by_barrier", "approach; subgroup values", "grouped bar", "percentage", "Businesses with 10+ employees; subgroup bases", "outputs/charts/python_analysis/C08_ONS_training_by_barrier.png", "Discussion", "Multiple responses; descriptive"],
    ["C09", "Conditional headcount reports", "A", "ONS Figure 8", "ONS_2023_2026", "headcount_by_operations", "outcome; AI-purpose groups", "grouped bar", "percentage", "Businesses grouped by AI purpose", "outputs/charts/python_analysis/C09_ONS_conditional_headcount.png", "Discussion", "Not causal employment evidence"],
    ["C10", "Training approaches by size", "D", "ONS Figure 12", "ONS_2023_2026", "training_by_size", "approach; size bands", "grouped bar", "percentage", "Businesses with 10+ employees", "outputs/charts/python_analysis/C10_ONS_training_by_size.png", "Discussion", "Multiple responses"],
    ["C11", "AI policy status", "D", "UKBDS Table 49", "UKBDS_2026_Validated", "UKBDS_policy", "breakdown; value", "bar", "percentage", "AI-using businesses; base 1,870", "outputs/charts/python_analysis/C11_UKBDS_policy.png", "Findings/Discussion", "Policy presence ≠ effectiveness"],
    ["C12", "Productivity Dividend evidence map", "E", "Approved research framework", "productivity_dividend_evidence_map", "productivity_dividend_evidence_map", "domain; evidence_strength", "evidence matrix", "qualitative", "Source-specific evidence domains", "outputs/charts/python_analysis/C12_productivity_dividend_evidence_map.png", "Discussion/Conclusion", "No score; sharing evidence absent"],
]


def write_catalogue() -> None:
    pd.DataFrame(CATALOGUE_ROWS, columns=CATALOGUE_COLUMNS).to_csv(DOCS / "COMPLETE_VISUALISATION_CATALOGUE.csv", index=False)


def write_extraction_register() -> None:
    rows = [
        ["S01", "BIST 2026", "Tables 3, 60, 65, 67, 68, 78", "Adoption, productivity, process, cost, skills and trust measures", "complete", "Values reconciled to raw ODS by tests/test_source_reconciliation.py; 32% adoption field is provisional (Table 3: 29% adopted, 5% adopting)"],
        ["S02", "BIST 2025", "Tables", "Adoption comparison", "partial", "Instrument/wording comparability remains provisional"],
        ["S03", "ONS 2023–2026", "Figure 1", "Adoption trend", "complete", "Extracted to ONS_adoption_trend.csv"],
        ["S03", "ONS 2023–2026", "Figure 2", "Technology intensity", "complete", "Extracted to ONS_technology_intensity.csv"],
        ["S03", "ONS 2023–2026", "Figure 3", "Industry adoption", "complete", "Extracted to ONS_sector_adoption.csv"],
        ["S03", "ONS 2023–2026", "Figure 5", "Purpose by employment size", "complete", "Multiple responses"],
        ["S03", "ONS 2023–2026", "Figure 7", "Headcount by size", "complete", "Conditional, not causal"],
        ["S03", "ONS 2023–2026", "Figure 8", "Headcount by operations use", "complete", "Conditional, not causal"],
        ["S03", "ONS 2023–2026", "Figure 11", "Training by expertise barrier", "complete", "Subgroup and multiple-response caveats"],
        ["S03", "ONS 2023–2026", "Figure 12", "Training by size", "complete", "Multiple responses"],
        ["S04", "PwC UK 2026", "UK release/headlines", "Employee experience outcomes", "complete-provisional", "v2 corrected; item denominators unavailable"],
        ["S05", "UKBDS 2026", "Table 49", "Formal/informal/no policy", "complete", "17% contradiction resolved as population-specific (small businesses, base 350)"],
        ["S08", "BoE January 2026", "Monthly/quarterly DMP", "Macro context", "context-only", "Excluded from AI outcome dashboard"],
    ]
    pd.DataFrame(rows, columns=["source_id", "publication", "table_or_question", "measure_scope", "extraction_status", "notes"]).to_csv(DOCS / "DATA_EXTRACTION_REGISTER.csv", index=False)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    TABLES.mkdir(parents=True, exist_ok=True)
    CHARTS.mkdir(parents=True, exist_ok=True)
    plt.rcParams["svg.hashsalt"] = "com7203"
    ons = parse_ons()
    data = load_validated()
    make_charts(ons, data, load_evidence_map())
    write_catalogue()
    write_extraction_register()
    summary = pd.DataFrame([
        {
            "dataset": key,
            "rows": len(frame),
            "columns": len(frame.columns),
            "numeric_percentage_violations": int(((frame["value"] < 0) | (frame["value"] > 100)).sum())
            if "value" in frame and pd.api.types.is_numeric_dtype(frame["value"]) else 0,
        }
        for key, frame in data.items()
    ])
    summary.to_csv(TABLES / "complete_analysis_summary.csv", index=False)
    LOG.info("Generated %d PNG and %d SVG charts in %s", len(list(CHARTS.glob("*.png"))), len(list(CHARTS.glob("*.svg"))), CHARTS.relative_to(ROOT))


if __name__ == "__main__":
    main()
