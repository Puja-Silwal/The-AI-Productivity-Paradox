"""Generate the seven figures embedded in the final paper in one consistent style.

Every value is read from the validated processed tables or the preserved raw
source files (via ``src.paper_evidence`` and ``parse_ons``); nothing is typed in
by hand. Figure numbers and source notes live in the paper captions, so the
images carry no "Figure N" titles. Output is byte-deterministic (fixed PNG
metadata), which lets ``src.paper_figures`` verify the DOCX against it.

Usage: ``python -m src.paper_charts``  ->  outputs/charts/paper/P01..P07.png
"""
from __future__ import annotations

import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

from src.common import PROCESSED, ROOT, ons_wave_short_label  # noqa: E402
from src.complete_analysis import parse_ons  # noqa: E402

OUT = ROOT / "outputs" / "charts" / "paper"
BLUE, ORANGE, GREY, INK, MUTED = "#2F5D8C", "#C8642A", "#A7B1BC", "#222222", "#5A5A5A"
WIDTH = 6.4

STYLE = {
    "font.family": "DejaVu Sans", "font.size": 8.5, "axes.titlesize": 9, "axes.labelsize": 8.5,
    "axes.edgecolor": "#BBBBBB", "axes.linewidth": 0.6, "axes.spines.top": False, "axes.spines.right": False,
    "xtick.color": MUTED, "ytick.color": INK, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "legend.frameon": False, "legend.fontsize": 8, "svg.hashsalt": "com7203",
}  # applied per figure via rc_context, so importing this module changes no global state


def wrap(text: str, width: int = 34) -> str:
    return "\n".join(textwrap.wrap(text, width))


def save(fig, name: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.png", dpi=220, bbox_inches="tight", metadata={"Software": None})
    plt.close(fig)


def hbar(ax, labels, values, colours, xmax=100, fmt="{:.0f}%", xlabel="Share of respondents (%)"):
    ys = range(len(labels))[::-1]
    ax.barh(list(ys), values, color=colours, height=0.62)
    for y, v in zip(ys, values, strict=True):
        ax.text(v + xmax * 0.01, y, fmt.format(v), va="center", fontsize=7.8, color=INK)
    ax.set_yticks(list(ys), labels)
    ax.set_xlim(0, xmax)
    ax.set_xlabel(xlabel)
    ax.grid(axis="x", color="#E6E6E6", linewidth=0.6)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)


def bist() -> pd.DataFrame:
    return pd.read_csv(PROCESSED / "BIST_2026_Detail.csv")


def p01_ons_trend() -> None:
    trend = parse_ons(write=False)["adoption_trend"]
    labels = [ons_wave_short_label(p).replace(" ", "\n") for p in trend["period"]]
    y = trend["adoption_percent"].tolist()
    fig, ax = plt.subplots(figsize=(WIDTH, 2.7))
    ax.plot(range(len(y)), y, color=BLUE, linewidth=2, marker="o", markersize=4)
    for i in (0, 3, 7, len(y) - 1):
        ax.annotate(f"{y[i]:.1f}%", (i, y[i]), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=7.8)
    ax.set_xticks(range(len(y)), labels, rotation=0, fontsize=7)
    ax.set_ylim(0, 40)
    ax.set_ylabel("Businesses using AI (%)")
    ax.set_xlabel("ONS BICS wave (fieldwork start month)")
    ax.grid(axis="y", color="#E6E6E6", linewidth=0.6)
    save(fig, "P01_ONS_adoption_trend")


def p02_bist_impacts() -> None:
    d = bist()
    d1 = d[(d.table == 65) & ~d.response.isin(["Other"])].sort_values("percent", ascending=False)
    names = {
        "Improved productivity of workforce": "Improved workforce productivity",
        "Developed new/ improved/ more flexible processes or operations": "New or more flexible processes",
        "Reduced production or operating costs": "Reduced production or operating costs",
        "Developed new/improved products/services, or extended product range": "New or improved products/services",
        "Facilitated compliance with regulatory standards": "Easier regulatory compliance",
        "Improved staff retention and/ or wellbeing": "Improved staff retention and/or wellbeing",
        "Increased market share": "Increased market share",
        "Improved environmental sustainability of organisation or operations": "Improved environmental sustainability",
        "Entered new markets": "Entered new markets",
        "No impacts so far": "No impacts so far",
    }
    d5 = d[(d.table == 68) & ~d.response.str.startswith("Summary")]
    groups = {"Decrease": ["Decrease by >= 20%", "Decrease by 10-19%", "Decrease by <10%"],
              "No change": ["No change"], "Increase <10%": ["Increase by <10%"],
              "Increase 10-19%": ["Increase by 10-19%"], "Increase ≥20%": ["Increase by >= 20%"],
              "Don't know": ["Don't know"]}
    mag = {k: d5[d5.response.isin(v)]["share"].sum() * 100 for k, v in groups.items()}
    fig, (a, b) = plt.subplots(1, 2, figsize=(WIDTH, 3.3), gridspec_kw={"width_ratios": [1.55, 1], "wspace": 0.95})
    colours = [ORANGE if "staff" in r else BLUE for r in d1.response]
    hbar(a, [names[r] for r in d1.response], d1.percent.tolist(), colours, xmax=85)
    a.set_title("(a) Impacts reported so far (multiple response)", loc="left", fontsize=8.5)
    hbar(b, list(mag)[::1], [round(v) for v in mag.values()], [GREY, GREY, BLUE, BLUE, BLUE, GREY], xmax=55,
         xlabel="Share of respondents (%)")
    b.set_title("(b) Reported change in\nemployee productivity", loc="left", fontsize=8.5)
    save(fig, "P02_BIST_reported_impacts")


def p03_pwc() -> None:
    p = pd.read_csv(PROCESSED / "PwC_UK_2026_Validated_v2.csv")
    items = [("PWC06", "AI improved quality of my work"), ("PWC07", "AI lets me use more of my skills"),
             ("PWC08", "AI increases value I bring to employer"), ("PWC09", "My role has become more complex"),
             ("PWC10", "My workload has increased")]
    vals = [float(p.loc[p.metric_id == m, "value"].iloc[0]) for m, _ in items]
    fig, ax = plt.subplots(figsize=(WIDTH, 2.3))
    hbar(ax, [t for _, t in items], vals, [BLUE, BLUE, BLUE, ORANGE, ORANGE], xmax=85,
         xlabel="UK workers using AI who agree (%)")
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=BLUE, label="Work quality and value"), Patch(color=ORANGE, label="Work demands")],
              loc="lower right")
    save(fig, "P03_PwC_employee_experience")


def p04_bist_constraints() -> None:
    d = bist()
    t = d[(d.table == 60) & ~d.response.isin(["Anything else", "Nothing is technically hindering successful AI adoption for my business",
                                               "We didn't face any barriers in adopting AI"])].sort_values("percent", ascending=False)
    short = {
        "We have limited AI skills, expertise or knowledge": "Limited AI skills or expertise",
        "We have limited knowledge of how AI could help our business": "Limited knowledge of how AI could help",
        "We have concerns about bias or lack of accuracy": "Bias or accuracy concerns",
        "We have confidentiality, privacy or data protection concerns": "Confidentiality, privacy or data protection",
        "We have concerns about intellectual property rights": "Intellectual property concerns",
        "We have concerns about regulation or industry standards": "Regulation or industry standards",
        "There isn't a clear business case or proven return on investment for my organisation": "No clear business case or proven return",
        "AI projects are technically complex or difficult to integrate and scale (for example, due to vendor lock-in)": "Technical complexity or integration",
        "We don't trust AI product safety or transparency": "Distrust of AI safety or transparency",
        "The cost is too high or we lack access to finance": "Cost or lack of finance",
        "Our employees have concerns about job security or workload": "Employees' job-security or workload concerns",
    }
    colours = [ORANGE if "Employees" in short[r] else BLUE for r in t.response]
    fig, ax = plt.subplots(figsize=(WIDTH, 3.0))
    hbar(ax, [short[r] for r in t.response], t.percent.tolist(), colours, xmax=80,
         xlabel="AI-using businesses citing the factor (%)")
    save(fig, "P04_BIST_constraints")


def p05_ukbds_policy() -> None:
    u = pd.read_csv(PROCESSED / "UKBDS_2026_Policy_CI.csv")
    order = ["All AI-using businesses", "Sole traders", "Micro (1-9)", "Small (10-49)", "Medium (50-249)", "Large (250+)"]
    fig, ax = plt.subplots(figsize=(WIDTH, 2.8))
    width = 0.36
    for k, (resp, colour, label) in enumerate((("formal", BLUE, "Formal written policy"), ("informal", GREY, "Informal policy or guidance"))):
        s = u[u.response == resp].set_index("breakdown").loc[order]
        xs = [i + (k - 0.5) * width for i in range(len(order))]
        err = [s.percent - s.lcl_95, s.ucl_95 - s.percent]
        ax.bar(xs, s.percent, width=width, color=colour, label=label)
        ax.errorbar(xs, s.percent, yerr=err, fmt="none", ecolor=INK, elinewidth=0.8, capsize=2.5)
        for x, v, hi in zip(xs, s.percent, s.ucl_95, strict=True):
            ax.text(x, hi + 1.5, f"{v:.0f}", ha="center", fontsize=7.2, color=INK)
    bases = u[u.response == "formal"].set_index("breakdown").loc[order, "unweighted_base"]
    ax.set_xticks(range(len(order)), [f"{wrap(o, 14)}\n(n={b:,})" for o, b in zip(order, bases, strict=True)], fontsize=7.2)
    ax.set_ylim(0, 75)
    ax.set_ylabel("AI-using businesses (%)")
    ax.grid(axis="y", color="#E6E6E6", linewidth=0.6)
    ax.set_axisbelow(True)
    ax.legend(loc="upper left")
    save(fig, "P05_UKBDS_policy_by_size")


def p06_headcount() -> None:
    h = parse_ons(write=False)["headcount_by_operations"]
    cats = h["headcount_outcome"].tolist()
    fig, ax = plt.subplots(figsize=(WIDTH, 2.4))
    width = 0.36
    for k, (col, colour, label) in enumerate((("uses_ai_to_improve_operations", BLUE, "Uses AI to improve operations"),
                                              ("other_purposes_only", GREY, "Uses AI for other purposes only"))):
        xs = [i + (k - 0.5) * width for i in range(len(cats))]
        ax.bar(xs, h[col], width=width, color=colour, label=label)
        for x, v in zip(xs, h[col], strict=True):
            ax.text(x, v + 1.2, f"{v:.1f}", ha="center", fontsize=7.4)
    ax.set_xticks(range(len(cats)), cats)
    ax.set_ylim(0, 75)
    ax.set_ylabel("AI-using businesses (%)")
    ax.grid(axis="y", color="#E6E6E6", linewidth=0.6)
    ax.set_axisbelow(True)
    ax.legend(loc="upper right")
    save(fig, "P06_ONS_headcount_by_purpose")


def p07_training() -> None:
    t = parse_ons(write=False)["training_by_barrier"]
    labels = {"Training or retraining existing staff": "Train or retrain existing staff",
              "Automating or replacing roles with artificial intelligence technologies": "Automate or replace roles with AI",
              "Recruiting new staff with artificial intelligence related skills": "Recruit staff with AI skills",
              "Outsourcing roles": "Outsource roles"}
    fig, ax = plt.subplots(figsize=(WIDTH, 2.5))
    height = 0.36
    for k, (col, colour, label) in enumerate((("lack_of_expertise_barrier", BLUE, "Cite lack of AI expertise as a barrier"),
                                              ("no_barriers", GREY, "Report no barriers"))):
        ys = [len(t) - 1 - i - (k - 0.5) * height for i in range(len(t))]
        ax.barh(ys, t[col], height=height, color=colour, label=label)
        for y, v in zip(ys, t[col], strict=True):
            ax.text(v + 0.8, y, f"{v:.1f}%", va="center", fontsize=7.4)
    ax.set_yticks([len(t) - 1 - i for i in range(len(t))], [labels[a] for a in t["approach"]])
    ax.set_xlim(0, 75)
    ax.set_xlabel("Businesses reporting the approach (%)")
    ax.grid(axis="x", color="#E6E6E6", linewidth=0.6)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    ax.legend(loc="lower right")
    save(fig, "P07_ONS_training_by_barrier")


FIGURES = (p01_ons_trend, p02_bist_impacts, p03_pwc, p04_bist_constraints, p05_ukbds_policy, p06_headcount, p07_training)


def main() -> None:
    for make in FIGURES:
        with plt.rc_context(STYLE):
            make()
    print(f"wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
