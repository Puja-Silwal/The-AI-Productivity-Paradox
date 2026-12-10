"""Static PNG (200 dpi) and SVG exports of the dashboard's employer and employee charts.

Run from the project root::

    python -m dashboard.export_figures
"""
from __future__ import annotations

import logging
from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

from .config import CHART_OUTPUT, POPULATION_COLOURS  # noqa: E402
from .data_loader import load_data  # noqa: E402

LOG = logging.getLogger("dashboard.export")
FALLBACK = "#64748b"


def save(frame: pd.DataFrame, labels: list[str], filename: str, title: str, caveat: str, output_dir: Path) -> list[Path]:
    """Write one horizontal bar chart as PNG and SVG; bars coloured by population."""
    output_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams["svg.hashsalt"] = "com7203"
    colours = [POPULATION_COLOURS.get(p, FALLBACK) for p in frame["population"]]
    fig, ax = plt.subplots(figsize=(11, max(4.5, 1.2 + 0.38 * len(frame))))
    bars = ax.barh(labels, frame["value"], color=colours, height=0.6)
    ax.bar_label(bars, labels=[f"{v:.0f}%" for v in frame["value"]], padding=3, fontsize=8, color="#172033")
    ax.set_xlim(0, 105)
    ax.set_xlabel("Reported share (%)")
    ax.set_title(title, loc="left")
    ax.grid(axis="x", alpha=0.2)
    ax.spines[["top", "right"]].set_visible(False)
    populations = list(dict.fromkeys(frame["population"]))
    if len(populations) > 1:
        ax.legend(handles=[Patch(color=POPULATION_COLOURS.get(p, FALLBACK), label=p) for p in populations],
                  title="Population (separate bases)", fontsize=8, title_fontsize=8, loc="lower right")
    fig.text(0.01, 0.01, caveat, fontsize=8, color="#526071")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    paths = [output_dir / f"{filename}.png", output_dir / f"{filename}.svg"]
    fig.savefig(paths[0], dpi=200, metadata={"Software": None})
    fig.savefig(paths[1], metadata={"Date": None})
    plt.close(fig)
    return paths


def main(output_dir: Path | None = None) -> list[Path]:
    output_dir = CHART_OUTPUT if output_dir is None else Path(output_dir)
    data = load_data()
    bist = data["bist"]
    bist = bist[bist.metric_id.isin(["BIST26_WORKFORCE_PRODUCTIVITY", "BIST26_PROCESS", "BIST26_PRODUCTIVITY"])].sort_values("value")
    labels = {"BIST26_WORKFORCE_PRODUCTIVITY": "Workforce productivity improved", "BIST26_PROCESS": "Processes more efficient/flexible",
              "BIST26_PRODUCTIVITY": "Employee productivity increased"}
    paths = save(bist, bist.metric_id.map(labels).tolist(), "dashboard_employer_value", "Employer-reported AI value outcomes, DSIT BIST 2026",
                 "Source: DSIT BIST 2026 Tables 65 and 68; AI-using respondents; self-reported; item bases differ.", output_dir)
    pwc = data["pwc"].sort_values("value")
    paths += save(pwc, pwc.measure.tolist(), "dashboard_employee_experience", "Employee-reported AI experience, PwC UK 2026",
                  "Source: PwC UK Hopes and Fears 2026; item-level technical denominators unavailable; populations differ by item.", output_dir)
    LOG.info("Exported %d files to %s", len(paths), output_dir)
    return paths


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    main()
