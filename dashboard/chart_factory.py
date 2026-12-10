"""Plotly figure builders. Each chart shows one source's estimates only."""
from __future__ import annotations

from collections.abc import Iterable

import pandas as pd
import plotly.graph_objects as go

from src.common import ons_wave_short_label, ons_wave_start

from .config import CATEGORICAL, MUTED, POPULATION_COLOURS, TEXT

FALLBACK_COLOUR = "#64748b"


def base(fig: go.Figure, title: str, caveat: str = "", height: int = 460) -> go.Figure:
    fig.update_layout(
        title={"text": title, "x": 0.02, "xanchor": "left"},
        template="plotly_white",
        height=height,
        margin={"l": 20, "r": 30, "t": 70, "b": 125},
        font={"family": "Arial", "size": 13, "color": TEXT},
        hoverlabel={"bgcolor": "white", "font_size": 12},
        legend={"orientation": "h", "yanchor": "bottom", "y": 1.0, "x": 0, "title_font_size": 12},
    )
    if caveat:
        # Fixed pixel offset below the x-axis title, so the caveat stays on-canvas at any chart height.
        fig.add_annotation(text=caveat, xref="paper", yref="paper", x=0, y=0, yshift=-62, xanchor="left", yanchor="top",
                           showarrow=False, font={"size": 11, "color": MUTED}, align="left")
    return fig


def empty(title: str, message: str = "No measures selected. Choose at least one item in the filter above.") -> go.Figure:
    fig = go.Figure()
    fig.add_annotation(text=message, xref="paper", yref="paper", x=0.5, y=0.5, showarrow=False, font={"size": 14, "color": MUTED})
    fig.update_xaxes(visible=False)
    fig.update_yaxes(visible=False)
    return base(fig, title, height=300)


def adoption(trend: pd.DataFrame, periods: Iterable[str] | None = None) -> go.Figure:
    """ONS adoption across every published wave (repeated cross-sections, not a panel)."""
    title = "UK businesses reporting AI use, by ONS wave"
    frame = trend.copy()
    if periods is not None:
        frame = frame[frame.period.isin(list(periods))]
    if frame.empty:
        return empty(title, "No ONS waves selected.")
    frame["start"] = frame.period.map(ons_wave_start)
    frame = frame.sort_values("start")
    frame["label"] = frame.period.map(ons_wave_short_label)
    fig = go.Figure(go.Scatter(
        x=frame.label, y=frame.adoption_percent, mode="lines+markers",
        line={"color": CATEGORICAL[0], "width": 2}, marker={"size": 9},
        customdata=frame[["period"]], name="AI adoption",
        hovertemplate="<b>%{y:.1f}%</b> of businesses<br>Fieldwork: %{customdata[0]}<extra></extra>",
    ))
    last = frame.iloc[-1]
    fig.add_annotation(x=last.label, y=last.adoption_percent, text=f"{last.adoption_percent:.1f}%", showarrow=False,
                       yshift=16, font={"color": TEXT, "size": 12})
    fig.update_yaxes(title="Businesses reporting AI use (%)", range=[0, max(50, frame.adoption_percent.max() * 1.2)], ticksuffix="%", gridcolor="#eef1f5")
    fig.update_xaxes(title="ONS wave (fieldwork start month; each wave covers two weeks)", type="category", showgrid=False)
    return base(fig, title, "Source: ONS Figure 1, BICS weighted estimates, businesses with 10+ employees. "
                "Each wave is a separate sample (not a panel); change is descriptive, not causal.")


def metric_bars(frame: pd.DataFrame, label_col: str, title: str, caveat: str,
                base_col: str = "denominator", colour_by_population: bool = True) -> go.Figure:
    """Horizontal bars of independently based estimates from ONE source.

    Bars are coloured by the population each estimate describes, so items with
    different bases are not visually presented as one comparable distribution.
    """
    if frame.empty:
        return empty(title)
    # Keep each population's bars together (largest first within a group) so a
    # subgroup is never read as part of another population's distribution.
    groups_in_order = list(dict.fromkeys(frame.population))
    frame = frame.assign(_group=frame.population.map(groups_in_order.index))
    frame = frame.sort_values(["_group", "value"], ascending=[True, False]).iloc[::-1]
    fig = go.Figure()
    groups = frame.groupby("population", sort=False) if colour_by_population else [("All", frame)]
    for population, part in groups:
        colour = POPULATION_COLOURS.get(population, FALLBACK_COLOUR)
        fig.add_trace(go.Bar(
            x=part.value, y=part[label_col], orientation="h", name=population,
            marker={"color": colour, "line": {"width": 0}}, width=0.6,
            text=[f"{v:.0f}%" for v in part.value], textposition="outside", cliponaxis=False,
            textfont={"color": TEXT},
            customdata=part[["population", base_col, "status"]].astype(str),
            hovertemplate="<b>%{y}</b><br>%{x:.0f}%<br>Population: %{customdata[0]}"
                          "<br>Base: %{customdata[1]}<br>Status: %{customdata[2]}<extra></extra>",
        ))
    multiple = colour_by_population and frame.population.nunique() > 1
    fig.update_layout(showlegend=multiple, legend_traceorder="reversed", legend_title_text="Population (separate bases, not comparable)" if multiple else None,
                      bargap=0.35)
    fig.update_xaxes(range=[0, 105], title="Reported share (%)", ticksuffix="%", gridcolor="#eef1f5")
    fig.update_yaxes(title=None, categoryorder="array", categoryarray=list(frame[label_col]), automargin=True)
    return base(fig, title, caveat, height=max(360, 150 + 34 * len(frame)))
