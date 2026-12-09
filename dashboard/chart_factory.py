from __future__ import annotations

import plotly.express as px

def base(fig, title, caveat=""):
    fig.update_layout(title={"text": title, "x": 0.02, "xanchor": "left"}, template="plotly_white", margin={"l": 55, "r": 25, "t": 70, "b": 75}, font={"family": "Arial", "size": 13, "color": "#172033"})
    fig.update_yaxes(rangemode="tozero")
    if caveat:
        fig.add_annotation(text=caveat, xref="paper", yref="paper", x=0, y=-0.22, showarrow=False, font={"size": 11, "color": "#526071"}, align="left")
    return fig

def adoption(ons, period=None):
    frame = ons[ons.metric_id == "ONS_ADOPTION_TREND"].copy()
    if period:
        frame = frame[frame.period.isin(period)]
    fig = px.line(frame, x="period", y="value", markers=True, labels={"period": "ONS reporting period", "value": "AI adoption (%)"}, color_discrete_sequence=["#2563eb"])
    return base(fig, "AI adoption among UK businesses", "ONS BICS weighted wave estimates; waves are not an identical panel sample.")

def metric_bars(frame, title, color, caveat):
    fig = px.bar(frame, x="value", y="label", orientation="h", text="value", labels={"value": "Reported share (%)", "label": "Measure"}, color_discrete_sequence=[color])
    fig.update_traces(texttemplate="%{text:.0f}%", textposition="outside")
    return base(fig, title, caveat)
