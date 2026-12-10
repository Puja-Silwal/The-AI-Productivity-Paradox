"""Execute the approved Stage 5 descriptive analysis.

This script is deliberately source-specific. It validates schemas, writes audit
tables, and produces descriptive charts only. It never merges respondents or
calculates a productivity-dividend score.
"""
from __future__ import annotations

import csv
from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import sys

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from src.common import ons_wave_short_label  # noqa: E402
from src.complete_analysis import parse_ons  # noqa: E402

PROCESSED = ROOT / "data" / "processed"
RAW = ROOT / "data" / "raw" / "official"
OUT_TABLES = ROOT / "outputs" / "tables"
OUT_CHARTS = ROOT / "outputs" / "charts"
OUT_TABLES.mkdir(parents=True, exist_ok=True)
OUT_CHARTS.mkdir(parents=True, exist_ok=True)

DATASETS = {
    "BIST_2026": PROCESSED / "BIST_2026_Validated.csv",
    "BIST_2025_2026": PROCESSED / "BIST_2025_2026_Comparison.csv",
    "ONS_2023_2026": PROCESSED / "ONS_2023_2026_Validated.csv",
    "PwC_2026_v2": PROCESSED / "PwC_UK_2026_Validated_v2.csv",
    "UKBDS_2026": PROCESSED / "UKBDS_2026_Validated.csv",
    "BoE_context": PROCESSED / "BoE_January_2026_Context.csv",
}

def strict_read(path: Path) -> pd.DataFrame:
    with path.open(newline="", encoding="utf-8-sig") as f:
        rows = [row for row in csv.reader(f) if row]
    widths = {len(r) for r in rows}
    if len(widths) != 1:
        raise ValueError(f"{path.name}: inconsistent CSV field counts {sorted(widths)}")
    return pd.read_csv(path)

def save_chart(fig, name: str) -> None:
    fig.tight_layout(rect=(0, 0.14, 1, 1))
    fig.savefig(OUT_CHARTS / name, dpi=180, bbox_inches="tight")
    plt.close(fig)

def main() -> None:
    validation = []
    frames = {}
    for name, path in DATASETS.items():
        frame = strict_read(path)
        frames[name] = frame
        validation.append({"dataset": name, "file": str(path.relative_to(ROOT)),
                           "rows": len(frame), "columns": len(frame.columns),
                           "null_cells": int(frame.isna().sum().sum()), "status": "pass"})
        frame.to_csv(OUT_TABLES / f"{name}_validated_copy.csv", index=False)
    pd.DataFrame(validation).to_csv(OUT_TABLES / "validation_summary.csv", index=False)

    # V01: complete ONS adoption trend from official chart CSV. Uses the shared
    # parser: a fixed `header=8` read silently dropped the first two waves
    # because the quoted multi-line notes shift pandas' line count.
    raw = parse_ons(write=False)["adoption_trend"]
    raw.to_csv(OUT_TABLES / "ONS_adoption_trend.csv", index=False)
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.plot(range(len(raw)), raw["adoption_percent"], marker="o", color="#1f4e79")
    ax.set_title("UK businesses reporting AI use, 2023–2026")
    ax.set_ylabel("Percentage of businesses (%)")
    ax.set_ylim(0, 100)
    ax.set_xticks(range(len(raw)), [ons_wave_short_label(x) for x in raw["period"]], rotation=45, ha="right", fontsize=8)
    ax.set_xlabel("ONS BICS wave (fieldwork start; two-week waves)")
    ax.text(0.01, -0.30, "Source: ONS Figure 1. Businesses with 10+ employees; weighted wave estimates; not a panel.", transform=ax.transAxes, fontsize=8)
    save_chart(fig, "V01_ONS_adoption_trend.png")

    # V05: employer value, kept within BIST and same reported population.
    bist = frames["BIST_2026"]
    ids = ["BIST26_WORKFORCE_PRODUCTIVITY", "BIST26_PROCESS", "BIST26_PRODUCTIVITY"]
    employer = bist[bist.metric_id.isin(ids)].copy()
    employer.to_csv(OUT_TABLES / "BIST_employer_value.csv", index=False)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(employer["question_or_measure"], employer["value"], color="#4472c4")
    ax.tick_params(axis="x", rotation=25, labelsize=8)
    ax.set_ylim(0, 100); ax.set_ylabel("Reported share (%)")
    ax.set_title("BIST: employer-reported AI value outcomes, 2026")
    ax.text(0.01, -0.22, "Source: DSIT BIST 2026. AI-using respondents; self-reported outcomes; verify item bases before publication.", transform=ax.transAxes, fontsize=8)
    save_chart(fig, "V05_BIST_employer_value.png")

    # V06: BIST cost categories, not a dividend calculation.
    costs = bist[bist.metric_id.isin(["BIST26_COST_REDUCTION", "BIST26_COST_NO_EFFECT"])].copy()
    costs.to_csv(OUT_TABLES / "BIST_cost_outcomes.csv", index=False)
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.bar(costs["question_or_measure"], costs["value"], color="#70ad47")
    ax.tick_params(axis="x", rotation=25, labelsize=8)
    ax.set_ylim(0, 100); ax.set_ylabel("Reported share (%)")
    ax.set_title("BIST: reported operating-cost outcomes, 2026")
    ax.text(0.01, -0.22, "Source: DSIT BIST 2026. Cost categories are not evidence of employee benefit sharing.", transform=ax.transAxes, fontsize=8)
    save_chart(fig, "V06_BIST_cost_outcomes.png")

    # V08/V09: provisional but structurally valid PwC v2 experience outcomes.
    pwc = frames["PwC_2026_v2"]
    exp_ids = ["PWC06", "PWC07", "PWC08", "PWC09", "PWC10", "PWC13", "PWC15", "PWC16"]
    experience = pwc[pwc.metric_id.isin(exp_ids)].copy()
    experience.to_csv(OUT_TABLES / "PwC_employee_experience.csv", index=False)
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.barh(experience["measure"], experience["value"], color="#ed7d31")
    ax.invert_yaxis()
    ax.set_xlim(0, 100); ax.set_xlabel("Reported share (%)")
    ax.set_title("PwC: reported employee experience of AI, 2026")
    ax.text(0.01, -0.22, "Source: PwC UK release; item-level technical denominators unavailable; provisional descriptive use only.", transform=ax.transAxes, fontsize=8)
    save_chart(fig, "V08_PwC_employee_experience.png")

    # V10/V11: conditions, preserving separate source populations.
    conditions = pd.concat([
        bist[bist.metric_id.isin(["BIST26_SKILLS_LIMITATION", "BIST26_BIAS_ACCURACY"])].assign(source_group="BIST"),
        frames["ONS_2023_2026"][frames["ONS_2023_2026"].metric_id.isin(["ONS_TRAINING_BARRIER", "ONS_TRAINING_GENERAL"])].assign(source_group="ONS")
    ], ignore_index=True)
    conditions.to_csv(OUT_TABLES / "conditions_source_specific.csv", index=False)
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(conditions["metric_id"], conditions["value"], color="#a5a5a5")
    ax.tick_params(axis="x", rotation=25, labelsize=8)
    ax.set_ylim(0, 100); ax.set_ylabel("Reported share (%)")
    ax.set_title("Skills, accuracy and training conditions")
    ax.text(0.01, -0.22, "Sources: DSIT BIST and ONS. Populations and denominators differ; bars are not a common scale for inference.", transform=ax.transAxes, fontsize=8)
    save_chart(fig, "V10_V11_conditions.png")

    # V12: UKBDS policy categories within one table/population.
    uk = frames["UKBDS_2026"]
    policy = uk[uk.metric_id.isin(["UKBDS_AI_POLICY_FORMAL", "UKBDS_AI_POLICY_INFORMAL", "UKBDS_AI_POLICY_NONE"])].copy()
    policy.to_csv(OUT_TABLES / "UKBDS_policy.csv", index=False)
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.bar(policy["breakdown"], policy["value"], color="#8064a2")
    ax.tick_params(axis="x", rotation=20, labelsize=8)
    ax.set_ylim(0, 100); ax.set_ylabel("AI-using businesses (%)")
    ax.set_title("UKBDS: AI policy status among AI-using businesses")
    ax.text(0.01, -0.22, "Source: DSIT UKBDS 2026 Table 49; central estimates; unweighted base 1,870.", transform=ax.transAxes, fontsize=8)
    save_chart(fig, "V12_UKBDS_policy.png")

    # V13: qualitative evidence map.
    evidence = pd.DataFrame([
        ["Adoption/capacity", "ONS/BIST", "strong-moderate", "Different populations and instruments"],
        ["Employer value creation", "BIST/ONS", "moderate", "Self-report; no objective output panel"],
        ["Employee experience", "PwC", "moderate", "Item denominators technically unavailable"],
        ["Employee value sharing", "No matched source", "weak/absent", "No direct measure of redistribution, pay or workload allocation"],
        ["Distribution conditions", "BIST/ONS/UKBDS", "moderate", "Descriptive conditions, not tested mechanisms"],
    ], columns=["domain", "sources", "evidence_strength", "limitation"])
    evidence.to_csv(OUT_TABLES / "productivity_dividend_evidence_map.csv", index=False)

if __name__ == "__main__":
    main()
