from __future__ import annotations

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from .config import CHART_OUTPUT
from .data_loader import load_data

def save(frame, labels, filename, title, colour, caveat):
    CHART_OUTPUT.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.barh(labels, frame["value"], color=colour)
    ax.set_xlim(0, 100)
    ax.set_xlabel("Reported share (%)")
    ax.set_title(title)
    ax.grid(axis="x", alpha=.2)
    fig.text(.01, .01, caveat, fontsize=8, color="#526071")
    fig.tight_layout(rect=(0, .04, 1, 1))
    fig.savefig(CHART_OUTPUT / f"{filename}.png", dpi=200)
    fig.savefig(CHART_OUTPUT / f"{filename}.svg")
    plt.close(fig)

def main():
    data = load_data()
    bist = data["bist"].copy()
    bist = bist[bist.metric_id.isin(["BIST26_WORKFORCE_PRODUCTIVITY", "BIST26_PROCESS", "BIST26_PRODUCTIVITY"])]
    save(bist, ["Workforce productivity", "Process efficiency", "Overall productivity"], "dashboard_employer_value", "Employer-reported AI value outcomes", "#2563eb", "BIST 2026; self-reported outcomes; item bases differ.")
    pwc = data["pwc"].copy()
    save(pwc, pwc.measure.tolist(), "dashboard_employee_experience", "Mixed employee experience of workplace AI", "#ea580c", "PwC item-specific technical denominators are unavailable.")

if __name__ == "__main__":
    main()
