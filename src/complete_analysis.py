"""Reproducible source-specific extraction, analysis and static visualisation.

This pipeline reads only acquired official source files and Stage 5 validated
tables. It keeps survey populations separate, preserves suppression markers,
and creates descriptive outputs only. It does not estimate denominators or
calculate a productivity-dividend score.
"""
from __future__ import annotations

import csv
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "official"
PROCESSED = ROOT / "data" / "processed"
TABLES = ROOT / "outputs" / "tables"
CHARTS = ROOT / "outputs" / "charts" / "python_analysis"
DOCS = ROOT / "documentation"
TABLES.mkdir(parents=True, exist_ok=True)
CHARTS.mkdir(parents=True, exist_ok=True)

def raw_rows(path: Path) -> list[list[str]]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f))

def num(value):
    try:
        return float(str(value).replace("%", "").strip())
    except (TypeError, ValueError):
        return np.nan

def save_table(frame: pd.DataFrame, name: str) -> Path:
    path = TABLES / name
    frame.to_csv(path, index=False)
    return path

def save_fig(fig, chart_id: str) -> None:
    fig.tight_layout(rect=(0, 0.12, 1, 1))
    fig.savefig(CHARTS / f"{chart_id}.png", dpi=220, bbox_inches="tight")
    fig.savefig(CHARTS / f"{chart_id}.svg", bbox_inches="tight")
    plt.close(fig)

def note(ax, text: str) -> None:
    ax.text(0.01, -0.25, text, transform=ax.transAxes, fontsize=8, color="#444444", va="top")

def parse_ons() -> dict[str, pd.DataFrame]:
    folder = RAW / "ONS_2023_2026"
    out: dict[str, pd.DataFrame] = {}
    rows = raw_rows(folder / "figure1_adoption_trend.csv")
    start = next(i for i, r in enumerate(rows) if r and r[0] == "Date")
    out["adoption_trend"] = pd.DataFrame(rows[start + 1:], columns=["period", "adoption_percent"]).query("period != ''").assign(adoption_percent=lambda d: d.adoption_percent.map(num))

    rows = raw_rows(folder / "figure2_adoption_intensity.csv")
    start = next(i for i, r in enumerate(rows) if r and r[0] == "Date")
    out["technology_intensity"] = pd.DataFrame(rows[start + 1:], columns=["period", "average_ai_technologies"]).query("period != ''").assign(average_ai_technologies=lambda d: d.average_ai_technologies.map(num))

    rows = raw_rows(folder / "figure3_sector_adoption.csv")
    start = next(i for i, r in enumerate(rows) if r and r[0] == "Industry")
    out["sector_adoption"] = pd.DataFrame(rows[start + 1:], columns=["industry", "two_or_more_use_cases", "single_use_case"]).query("industry != ''").assign(**{"two_or_more_use_cases": lambda d: d.two_or_more_use_cases.map(num), "single_use_case": lambda d: d.single_use_case.map(num)})
    out["sector_adoption"]["total_ai_use"] = out["sector_adoption"][["two_or_more_use_cases", "single_use_case"]].sum(axis=1)

    for key, filename, first_col in [("purpose_by_size", "figure5_purpose.csv", "Industry size band"), ("training_by_size", "figure12_training_approaches.csv", "Industry size band"), ("headcount_by_size", "figure7_headcount.csv", "Industry size band")]:
        rows = raw_rows(folder / filename)
        start = next(i for i, r in enumerate(rows) if r and r[0].strip() == first_col)
        cols = [x.strip() or "unknown" for x in rows[start]]
        frame = pd.DataFrame(rows[start + 1:], columns=cols).query(f"`{cols[0]}` != ''")
        for col in cols[1:]: frame[col] = frame[col].map(num)
        frame = frame.rename(columns={cols[0]: "category"})
        out[key] = frame

    rows = raw_rows(folder / "figure8_headcount_operations.csv")
    start = next(i for i, r in enumerate(rows) if len(r) > 1 and "Uses AI to improve" in r[1])
    frame = pd.DataFrame(rows[start + 1:], columns=["headcount_outcome", "uses_ai_to_improve_operations", "other_purposes_only"]).query("headcount_outcome != ''")
    for col in frame.columns[1:]: frame[col] = frame[col].map(num)
    out["headcount_by_operations"] = frame

    rows = raw_rows(folder / "figure11_training_by_expertise_barrier.csv")
    start = next(i for i, r in enumerate(rows) if len(r) > 1 and "Cite lack of expertise" in r[1])
    frame = pd.DataFrame(rows[start + 1:], columns=["approach", "lack_of_expertise_barrier", "no_barriers"]).query("approach != ''")
    for col in frame.columns[1:]: frame[col] = frame[col].map(num)
    out["training_by_barrier"] = frame
    for key, value in out.items(): save_table(value, f"ONS_{key}.csv")
    return out

def load_validated() -> dict[str, pd.DataFrame]:
    names = {"bist": "BIST_2026_Validated.csv", "bist_compare": "BIST_2025_2026_Comparison.csv", "pwc": "PwC_UK_2026_Validated_v2.csv", "ukbds": "UKBDS_2026_Validated.csv"}
    return {key: pd.read_csv(PROCESSED / filename) for key, filename in names.items()}

def make_charts(ons: dict[str, pd.DataFrame], data: dict[str, pd.DataFrame]) -> None:
    d = ons["adoption_trend"]
    fig, ax = plt.subplots(figsize=(11, 6)); ax.plot(d.period, d.adoption_percent, marker="o", color="#1f4e79"); ax.set_ylim(0, 100); ax.set_ylabel("Businesses reporting AI use (%)"); ax.set_xlabel("ONS BICS wave"); ax.tick_params(axis="x", rotation=55, labelsize=8); ax.set_title("C01 — UK AI adoption has risen across ONS waves"); note(ax, "Source: ONS Figure 1, 2023–2026. Businesses with 10+ employees; weighted waves; not a panel."); save_fig(fig, "C01_ONS_adoption_trend")

    d = ons["technology_intensity"]; fig, ax = plt.subplots(figsize=(11, 6)); ax.plot(d.period, d.average_ai_technologies, marker="o", color="#5b9bd5"); ax.set_ylabel("Average AI technologies per adopting business"); ax.set_xlabel("ONS BICS wave"); ax.tick_params(axis="x", rotation=55, labelsize=8); ax.set_title("C02 — Average AI-use intensity has changed modestly"); note(ax, "Source: ONS Figure 2. Mean is conditional on businesses reporting AI use; it is not an output or productivity measure."); save_fig(fig, "C02_ONS_technology_intensity")

    d = ons["sector_adoption"].sort_values("total_ai_use"); fig, ax = plt.subplots(figsize=(10, 6)); ax.barh(d.industry, d.single_use_case, label="Single use case", color="#9dc3e6"); ax.barh(d.industry, d.two_or_more_use_cases, left=d.single_use_case, label="Two or more use cases", color="#2f75b5"); ax.set_xlabel("Businesses using AI (%)"); ax.set_title("C03 — AI adoption differs by industry"); ax.legend(); note(ax, "Source: ONS Figure 3, June 2026. Stacked components are reported use categories; total height is AI use."); save_fig(fig, "C03_ONS_sector_adoption")

    d = ons["purpose_by_size"].set_index("category"); fig, ax = plt.subplots(figsize=(10, 6)); d.T.plot(kind="bar", ax=ax, color=["#4472c4", "#70ad47", "#ed7d31", "#a5a5a5"]); ax.set_ylabel("Businesses reporting purpose (%)"); ax.set_xlabel("Employment size band"); ax.set_title("C04 — Improving operations is the leading reported AI purpose"); ax.legend(title="Purpose", fontsize=7); note(ax, "Source: ONS Figure 5, June 2026. Multiple responses permitted; purpose percentages are not mutually exclusive."); save_fig(fig, "C04_ONS_purpose_by_size")

    d = data["bist"]; ids = ["BIST26_WORKFORCE_PRODUCTIVITY", "BIST26_PROCESS", "BIST26_PRODUCTIVITY"]; d = d[d.metric_id.isin(ids)]; fig, ax = plt.subplots(figsize=(8, 5)); ax.bar(d.question_or_measure, d.value, color="#4472c4"); ax.set_ylim(0, 100); ax.set_ylabel("Reported share (%)"); ax.tick_params(axis="x", rotation=25, labelsize=8); ax.set_title("C05 — Employer-reported organisational value outcomes"); note(ax, "Source: DSIT BIST 2026. AI-using respondents; self-reported outcomes; question bases must not be assumed identical."); save_fig(fig, "C05_BIST_employer_value")

    d = data["bist"]; d = d[d.metric_id.isin(["BIST26_COST_REDUCTION", "BIST26_COST_NO_EFFECT"])]; fig, ax = plt.subplots(figsize=(7, 5)); ax.bar(d.question_or_measure, d.value, color="#70ad47"); ax.set_ylim(0, 100); ax.set_ylabel("Reported share (%)"); ax.tick_params(axis="x", rotation=25, labelsize=8); ax.set_title("C06 — Selected reported operating-cost outcomes"); note(ax, "Source: DSIT BIST 2026. These categories are not a productivity-share measure and do not establish employee benefit sharing."); save_fig(fig, "C06_BIST_cost_outcomes")

    d = data["pwc"].sort_values("value"); fig, ax = plt.subplots(figsize=(11, 8)); ax.barh(d.measure, d.value, color="#ed7d31"); ax.set_xlim(0, 100); ax.set_xlabel("Reported share (%)"); ax.set_title("C07 — Employee-reported experience of AI at work"); note(ax, "Source: PwC UK Hopes and Fears 2026. Item-level technical denominators are unavailable; descriptive use is provisional and not a matched employer comparison."); save_fig(fig, "C07_PwC_employee_experience")

    d = ons["training_by_barrier"]; fig, ax = plt.subplots(figsize=(10, 6)); x=np.arange(len(d)); w=.38; ax.bar(x-w/2, d.lack_of_expertise_barrier, w, label="Lack of expertise barrier", color="#a5a5a5"); ax.bar(x+w/2, d.no_barriers, w, label="No barriers", color="#5b9bd5"); ax.set_xticks(x, d.approach, rotation=30, ha="right", fontsize=8); ax.set_ylabel("Businesses reporting approach (%)"); ax.set_title("C08 — Skills response differs by reported expertise barrier"); ax.legend(); note(ax, "Source: ONS Figure 11, June 2026. Multiple responses permitted; subgroup comparison is descriptive, not causal."); save_fig(fig, "C08_ONS_training_by_barrier")

    d = ons["headcount_by_operations"]; fig, ax = plt.subplots(figsize=(9, 5)); d.set_index("headcount_outcome").plot(kind="bar", ax=ax, color=["#4472c4", "#ed7d31"]); ax.set_ylabel("Businesses reporting outcome (%)"); ax.set_xlabel(""); ax.set_title("C09 — Conditional headcount reports by AI purpose"); ax.legend(title="Group", fontsize=8); note(ax, "Source: ONS Figure 8, June 2026. Conditional business reports; not evidence that AI caused employment changes."); save_fig(fig, "C09_ONS_conditional_headcount")

    d = ons["training_by_size"].set_index("category"); fig, ax = plt.subplots(figsize=(9, 5)); d.T.plot(kind="bar", ax=ax, color=["#70ad47", "#a5a5a5", "#ed7d31", "#8064a2"]); ax.set_ylabel("Businesses reporting approach (%)"); ax.set_xlabel("Employment size band"); ax.set_title("C10 — Reported approaches to integrating AI skills by size"); ax.legend(title="Approach", fontsize=7); note(ax, "Source: ONS Figure 12, June 2026. Multiple responses permitted; size bands are not individual employees."); save_fig(fig, "C10_ONS_training_by_size")

    d = data["ukbds"]; d = d[d.metric_id.isin(["UKBDS_AI_POLICY_FORMAL", "UKBDS_AI_POLICY_INFORMAL", "UKBDS_AI_POLICY_NONE"])]; fig, ax = plt.subplots(figsize=(7, 5)); ax.bar(d.breakdown, d.value, color="#8064a2"); ax.set_ylim(0, 100); ax.set_ylabel("AI-using businesses (%)"); ax.tick_params(axis="x", rotation=20); ax.set_title("C11 — AI policy status among AI-using businesses"); note(ax, "Source: UKBDS 2026 Table 49. Policy presence is not evidence of effective governance or employee benefit sharing."); save_fig(fig, "C11_UKBDS_policy")

    evidence = pd.DataFrame([["Organisational value creation", "BIST/ONS", "Moderate", "Self-report; no objective output panel"], ["Employee experience", "PwC", "Moderate", "Item denominators unavailable"], ["Employee value sharing", "No matched source", "Weak/absent", "No direct redistribution, pay or workload allocation measure"], ["Distribution conditions", "BIST/ONS/UKBDS", "Moderate", "Descriptive conditions, not tested mechanisms"]], columns=["domain", "sources", "evidence_strength", "limitation"]); save_table(evidence, "complete_productivity_dividend_evidence_map.csv"); fig, ax = plt.subplots(figsize=(10, 5)); ax.axis("off"); table=ax.table(cellText=evidence.values, colLabels=evidence.columns, loc="center", cellLoc="left"); table.auto_set_font_size(False); table.set_fontsize(8); table.scale(1, 2); ax.set_title("C12 — Productivity Dividend evidence map", pad=20); note(ax, "Conceptual evidence map; no numerical dividend score. Employee experience does not establish employee value sharing."); save_fig(fig, "C12_productivity_dividend_evidence_map")

def write_catalogue() -> None:
    rows = [
        ["C01","UK AI adoption trend","A","ONS Figure 1","ONS_2023_2026","adoption_trend","period; adoption_percent","line","reported percentage","Businesses with 10+ employees; weighted waves","outputs/charts/python_analysis/C01_ONS_adoption_trend.png","Findings/Discussion","Trend, not panel and not causal"],
        ["C02","AI-use intensity","A","ONS Figure 2","ONS_2023_2026","technology_intensity","period; average_ai_technologies","line","mean count","AI-using businesses","outputs/charts/python_analysis/C02_ONS_technology_intensity.png","Findings/Discussion","Conditional mean"],
        ["C03","Industry adoption differences","A","ONS Figure 3","ONS_2023_2026","sector_adoption","industry; single_use_case; two_or_more_use_cases","stacked bar","percentage","Businesses with 10+ employees","outputs/charts/python_analysis/C03_ONS_sector_adoption.png","Findings/Discussion","Total is component sum"],
        ["C04","AI purpose by business size","A","ONS Figure 5","ONS_2023_2026","purpose_by_size","category; size bands","grouped bar","percentage","Businesses using AI","outputs/charts/python_analysis/C04_ONS_purpose_by_size.png","Findings/Discussion","Multiple responses"],
        ["C05","Employer-reported value","B","BIST 2026 Tables","BIST_2026_Validated","BIST_employer_value","metric_id; value","bar","percentage","AI-using respondents","outputs/charts/python_analysis/C05_BIST_employer_value.png","Findings/Discussion","Question denominators differ"],
        ["C06","Cost outcomes","B","BIST 2026 Tables","BIST_2026_Validated","BIST_cost_outcomes","metric_id; value","bar","percentage","AI-using respondents","outputs/charts/python_analysis/C06_BIST_cost_outcomes.png","Findings/Discussion","Not employee sharing"],
        ["C07","Employee AI experience","C","PwC Hopes and Fears 2026","PwC_UK_2026_Validated_v2","pwc","measure; value","horizontal bar","percentage","UK workers; item-specific denominators unavailable","outputs/charts/python_analysis/C07_PwC_employee_experience.png","Findings/Discussion","Provisional denominators"],
        ["C08","Training response by expertise barrier","D","ONS Figure 11","ONS_2023_2026","training_by_barrier","approach; subgroup values","grouped bar","percentage","Businesses with 10+ employees; subgroup bases","outputs/charts/python_analysis/C08_ONS_training_by_barrier.png","Discussion","Multiple responses; descriptive"],
        ["C09","Conditional headcount reports","A","ONS Figure 8","ONS_2023_2026","headcount_by_operations","outcome; AI-purpose groups","grouped bar","percentage","Businesses grouped by AI purpose","outputs/charts/python_analysis/C09_ONS_conditional_headcount.png","Discussion","Not causal employment evidence"],
        ["C10","Training approaches by size","D","ONS Figure 12","ONS_2023_2026","training_by_size","approach; size bands","grouped bar","percentage","Businesses with 10+ employees","outputs/charts/python_analysis/C10_ONS_training_by_size.png","Discussion","Multiple responses"],
        ["C11","AI policy status","D","UKBDS Table 49","UKBDS_2026_Validated","UKBDS_policy","breakdown; value","bar","percentage","AI-using businesses; base 1,870","outputs/charts/python_analysis/C11_UKBDS_policy.png","Findings/Discussion","Policy presence ≠ effectiveness"],
        ["C12","Productivity Dividend evidence map","E","Approved research framework","productivity_dividend_evidence_map","complete_productivity_dividend_evidence_map","domain; evidence_strength","evidence matrix","qualitative","Source-specific evidence domains","outputs/charts/python_analysis/C12_productivity_dividend_evidence_map.png","Discussion/Conclusion","No score; sharing evidence absent"],
    ]
    cols=["chart_id","chart_title","research_question_area","source_table_or_question","source","dataset","metrics","chart_type","unit","population_denominator","output_path","paper_section","limitation"]
    pd.DataFrame(rows, columns=cols).to_csv(DOCS / "COMPLETE_VISUALISATION_CATALOGUE.csv", index=False)

def write_extraction_register(ons: dict[str, pd.DataFrame]) -> None:
    rows = [
        ["S01","BIST 2026","Contents/Tables","Adoption, productivity, process, cost, skills and trust measures","complete","Stage 5 validated; question-specific denominators retained"],
        ["S02","BIST 2025","Tables","Adoption comparison","partial","Instrument/wording comparability remains provisional"],
        ["S03","ONS 2023–2026","Figure 1","Adoption trend","complete","Extracted to ONS_adoption_trend.csv"],
        ["S03","ONS 2023–2026","Figure 2","Technology intensity","complete","Extracted to ONS_technology_intensity.csv"],
        ["S03","ONS 2023–2026","Figure 3","Industry adoption","complete","Extracted to ONS_sector_adoption.csv"],
        ["S03","ONS 2023–2026","Figure 5","Purpose by employment size","complete","Multiple responses"],
        ["S03","ONS 2023–2026","Figure 7","Headcount by size","complete","Conditional, not causal"],
        ["S03","ONS 2023–2026","Figure 8","Headcount by operations use","complete","Conditional, not causal"],
        ["S03","ONS 2023–2026","Figure 11","Training by expertise barrier","complete","Subgroup and multiple-response caveats"],
        ["S03","ONS 2023–2026","Figure 12","Training by size","complete","Multiple responses"],
        ["S04","PwC UK 2026","UK release/headlines","Employee experience outcomes","complete-provisional","v2 corrected; item denominators unavailable"],
        ["S05","UKBDS 2026","Table 49","Formal/informal/no policy","complete","17% contradiction resolved as population-specific"],
        ["S08","BoE January 2026","Monthly/quarterly DMP","Macro context","context-only","Excluded from AI outcome dashboard"],
    ]
    pd.DataFrame(rows, columns=["source_id","publication","table_or_question","measure_scope","extraction_status","notes"]).to_csv(DOCS / "DATA_EXTRACTION_REGISTER.csv", index=False)

def main() -> None:
    ons = parse_ons(); data = load_validated(); make_charts(ons, data); write_catalogue(); write_extraction_register(ons)
    summary = pd.DataFrame([{ "dataset": key, "rows": len(frame), "columns": len(frame.columns), "numeric_percentage_violations": int(((frame["value"] < 0) | (frame["value"] > 100)).sum()) if "value" in frame and pd.api.types.is_numeric_dtype(frame["value"]) else 0} for key, frame in data.items()])
    summary.to_csv(TABLES / "complete_analysis_summary.csv", index=False)
    print(f"Generated {len(list(CHARTS.glob('*.png')))} PNG charts and {len(list(CHARTS.glob('*.svg')))} SVG charts")

if __name__ == "__main__": main()
