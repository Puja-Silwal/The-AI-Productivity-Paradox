"""Five-page Dash dashboard for the COM7203 AI Productivity Dividend project.

Run from the project root::

    python -m dashboard.app          # then open http://127.0.0.1:8050

Every chart is drawn from one source's validated table. Independent surveys are
never joined, and no productivity-dividend score is calculated.
"""
from __future__ import annotations

from dataclasses import dataclass

import dash
import dash_bootstrap_components as dbc
import pandas as pd
from dash import Dash, Input, Output, dcc, html

from .chart_factory import adoption, metric_bars
from .config import HOST, PORT
from .data_loader import load_data

PAGES = {
    "adoption": "UK AI Adoption Landscape",
    "employer": "Employer-Reported Productivity and Organisational Value",
    "employee": "Employee Experience and AI-Related Work Changes",
    "conditions": "Organisational Conditions and Responsible AI",
    "framework": "Productivity Dividend Evidence Map",
}
GRAPH_CONFIG = {"displaylogo": False, "toImageButtonOptions": {"format": "svg", "filename": "com7203_chart"}}


@dataclass(frozen=True)
class BarSpec:
    """One filterable, single-source bar chart. Used for first render AND callbacks."""
    dataset: str
    label_col: str
    title: str
    caveat: str
    metric_ids: tuple[str, ...] | None = None  # None = every row of the dataset
    default_ids: tuple[str, ...] | None = None  # None = all metric_ids
    base_col: str = "denominator"
    labels: tuple[tuple[str, str], ...] = ()  # optional display-label overrides

    def frame(self, data: dict[str, pd.DataFrame]) -> pd.DataFrame:
        frame = data[self.dataset].copy()
        if self.metric_ids is not None:
            frame = frame[frame.metric_id.isin(self.metric_ids)]
        frame["label"] = frame[self.label_col]
        overrides = dict(self.labels)
        frame["label"] = frame.apply(lambda r: overrides.get(r.metric_id, r.label), axis=1)
        if self.base_col not in frame:
            frame[self.base_col] = "not stated"
        return frame

    def options(self, data):
        frame = self.frame(data)
        return [{"label": row.label, "value": row.metric_id} for row in frame.itertuples()]

    def defaults(self, data):
        return list(self.default_ids) if self.default_ids is not None else self.frame(data).metric_id.tolist()

    def figure(self, data, selected):
        frame = self.frame(data)
        frame = frame[frame.metric_id.isin(selected or [])]
        return metric_bars(frame, "label", self.title, self.caveat, base_col=self.base_col)


BAR_SPECS = {
    "employer": BarSpec(
        dataset="bist", label_col="question_or_measure",
        title="Employer-reported AI outcomes, DSIT BIST 2026",
        caveat="Source: DSIT BIST 2026 Tables 65, 67, 68. AI-using respondents; each item has its own question and weighted base.<br>"
               "Self-reported outcomes, not audited productivity; bars are separate questions, not one distribution.",
        metric_ids=("BIST26_WORKFORCE_PRODUCTIVITY", "BIST26_PROCESS", "BIST26_PRODUCTIVITY", "BIST26_COST_REDUCTION", "BIST26_COST_NO_EFFECT"),
        default_ids=("BIST26_WORKFORCE_PRODUCTIVITY", "BIST26_PROCESS", "BIST26_PRODUCTIVITY", "BIST26_COST_REDUCTION"),
        labels=(("BIST26_WORKFORCE_PRODUCTIVITY", "Workforce productivity improved (D1)"),
                ("BIST26_PROCESS", "Processes more efficient or flexible (D1)"),
                ("BIST26_PRODUCTIVITY", "Employee productivity increased (D5)"),
                ("BIST26_COST_REDUCTION", "Operating costs reduced (D3)"),
                ("BIST26_COST_NO_EFFECT", "No impact on operating costs (D3)")),
    ),
    "employee": BarSpec(
        dataset="pwc", label_col="measure", base_col="denominator",
        title="Employee-reported AI experience, PwC UK Hopes and Fears 2026",
        caveat="Source: PwC UK 2026 public release (2,023 UK workers overall). Item-level bases are not published; most items are provisional.<br>"
               "Colours mark different populations. Do not subtract or combine items, or compare them with employer surveys.",
    ),
    "conditions": BarSpec(
        dataset="ukbds", label_col="breakdown", base_col="unweighted_base",
        title="AI policy status among AI-using businesses, UKBDS 2026",
        caveat="Source: DSIT UKBDS 2026 Table 49, central estimates; unweighted base 1,870 (small-business row: 350). 'Don't know' (<1%) not shown.<br>"
               "The small-business row is a subgroup, not part of the total distribution. Policy presence is not policy effectiveness.",
        default_ids=("UKBDS_AI_POLICY_FORMAL", "UKBDS_AI_POLICY_INFORMAL", "UKBDS_AI_POLICY_NONE"),
    ),
}
CONSTRAINTS_SPEC = BarSpec(
    dataset="bist", label_col="question_or_measure",
    title="Reported constraints on AI adoption, DSIT BIST 2026",
    caveat="Source: DSIT BIST 2026 Table 60 (C2), businesses currently using AI; multiple responses allowed.<br>"
           "Perceived constraints, not observed error rates; separate population from the UKBDS chart above.",
    metric_ids=("BIST26_SKILLS_LIMITATION", "BIST26_BIAS_ACCURACY"),
)
FILTER_IDS = {"employer": "bist-filter", "employee": "pwc-filter", "conditions": "ukbds-filter"}
CHART_IDS = {"employer": "employer-chart", "employee": "employee-chart", "conditions": "conditions-chart"}

DATA = load_data()


def note(text):
    return html.Div(text, className="method-note")


def card(label, value, context):
    return html.Div([html.Div(label, className="card-label"), html.Div(value, className="card-value"),
                     html.Div(context, className="card-context")], className="metric-card")


def shell(page="adoption"):
    return html.Div([
        dcc.Store(id="page", data=page),
        html.Aside([
            html.H2("COM7203", className="brand"),
            html.Div("AI Productivity Dividend", className="brand-subtitle"),
            html.Nav([html.Button(label, id=f"nav-{key}", n_clicks=0, className="nav-button") for key, label in PAGES.items()],
                     className="nav", **{"aria-label": "Dashboard pages"}),
            html.Div("Independent survey populations are kept separate. Percentages are descriptive, not causal.", className="sidebar-note"),
        ], className="sidebar"),
        html.Main(id="page-content", className="content"),
    ], className="app-shell")


def filter_block(key, label):
    spec = BAR_SPECS[key]
    return html.Div([
        html.Label(label, htmlFor=FILTER_IDS[key], className="filter-label"),
        dcc.Dropdown(spec.options(DATA), spec.defaults(DATA), id=FILTER_IDS[key], multi=True, clearable=True),
    ], className="filter-row")


def adoption_page():
    trend, intensity = DATA["ons_trend"], DATA["ons_intensity"]
    periods = trend.period.tolist()
    latest, first = trend.iloc[-1], trend.iloc[0]
    tech = intensity.average_ai_technologies
    return html.Div([
        html.H1(PAGES["adoption"]),
        html.P("How is AI adoption progressing across UK organisations?", className="subtitle"),
        html.Div([
            card("Latest ONS adoption", f"{latest.adoption_percent:.1f}%", f"Businesses with 10+ employees, {latest.period}"),
            card("Published waves", str(len(periods)), f"From {first.adoption_percent:.1f}% in the first wave"),
            card("AI technologies per adopter", f"{tech.min():.2f}–{tech.max():.2f}", "Range of wave means (ONS Figure 2)"),
        ], className="card-grid"),
        html.Div([html.Label("ONS waves shown", htmlFor="ons-period-filter", className="filter-label"),
                  dcc.Dropdown(periods, periods, id="ons-period-filter", multi=True, placeholder="Select ONS waves")], className="filter-row"),
        dcc.Graph(id="adoption-chart", figure=adoption(trend, periods), config=GRAPH_CONFIG),
        note("Source: ONS, Artificial intelligence in UK businesses: 2023 to 2026, Figures 1 and 2. Adoption is business-level use, "
             "not employee use; wave estimates are repeated cross-sections and do not show that AI caused any productivity change."),
    ])


def employer_page():
    spec = BAR_SPECS["employer"]
    return html.Div([
        html.H1(PAGES["employer"]),
        html.P("What organisational value do businesses report?", className="subtitle"),
        filter_block("employer", "BIST outcome measures"),
        dcc.Graph(id=CHART_IDS["employer"], figure=spec.figure(DATA, spec.defaults(DATA)), config=GRAPH_CONFIG),
        note("These are self-reported organisational outcomes. They are not audited productivity or profit, and they are not "
             "evidence that gains were shared with employees. The 32% BIST adoption field is provisional and is not shown."),
    ])


def employee_page():
    spec = BAR_SPECS["employee"]
    return html.Div([
        html.H1(PAGES["employee"]),
        html.P("What benefits and pressures do employees report?", className="subtitle"),
        filter_block("employee", "PwC measures"),
        dcc.Graph(id=CHART_IDS["employee"], figure=spec.figure(DATA, spec.defaults(DATA)), config=GRAPH_CONFIG),
        note("Positive experience is not equivalent to employee value sharing. Workload and complexity outcomes must not be "
             "interpreted as causal effects, and PwC workers are not the employees of BIST businesses."),
    ])


def conditions_page():
    spec = BAR_SPECS["conditions"]
    return html.Div([
        html.H1(PAGES["conditions"]),
        html.P("Which organisational conditions may influence distribution?", className="subtitle"),
        filter_block("conditions", "UKBDS policy categories"),
        dcc.Graph(id=CHART_IDS["conditions"], figure=spec.figure(DATA, spec.defaults(DATA)), config=GRAPH_CONFIG),
        dcc.Graph(id="constraints-chart", figure=CONSTRAINTS_SPEC.figure(DATA, list(CONSTRAINTS_SPEC.metric_ids)), config=GRAPH_CONFIG),
        note("UKBDS governance and BIST skills and accuracy constraints are separate evidence streams with different populations; "
             "they describe conditions, not tested mechanisms of value sharing."),
    ])


def evidence_table(values=None):
    frame = DATA["evidence_map"]
    if values is not None:
        frame = frame[frame.evidence_strength.isin(values)]
    if frame.empty:
        return html.P("No evidence domains match the selected strength.", className="subtitle")
    return dbc.Table.from_dataframe(frame, striped=True, bordered=False, hover=True, size="sm", class_name="evidence-table")


def framework_page():
    strengths = sorted(DATA["evidence_map"].evidence_strength.unique())
    return html.Div([
        html.H1(PAGES["framework"]),
        html.P("Creating value and sharing value are not the same thing.", className="subtitle"),
        html.Div([card("Value creation", "Supported", "Moderate employer evidence"),
                  card("Employee experience", "Mixed", "Positive and adverse outcomes"),
                  card("Value sharing", "Evidence gap", "No matched employer–employee measure")], className="card-grid"),
        html.Div([html.Label("Evidence strength", htmlFor="evidence-filter", className="filter-label"),
                  dcc.Dropdown(strengths, strengths, id="evidence-filter", multi=True)], className="filter-row"),
        html.Div(evidence_table(strengths), id="evidence-table"),
        note("The evidence map is qualitative. It does not calculate a productivity-dividend score or imply that employee "
             "experience proves redistribution."),
    ])


RENDERERS = {"adoption": adoption_page, "employer": employer_page, "employee": employee_page,
             "conditions": conditions_page, "framework": framework_page}


def render(key):
    return RENDERERS[key if key in RENDERERS else "adoption"]()


def page_from_trigger(trigger_id: str | None) -> str:
    """Map a navigation button id (``nav-<page>``) to a page key."""
    key = (trigger_id or "nav-adoption").removeprefix("nav-")
    return key if key in PAGES else "adoption"


def page_view(key: str | None):
    """Page content plus the nav-button classes that mark the active page."""
    key = key if key in PAGES else "adoption"
    return render(key), *["nav-button active" if k == key else "nav-button" for k in PAGES]


def create_app() -> Dash:
    app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP], suppress_callback_exceptions=True,
               title="COM7203 AI Productivity Dividend")
    app.layout = shell()

    @app.callback(Output("page", "data"), [Input(f"nav-{key}", "n_clicks") for key in PAGES], prevent_initial_call=True)
    def navigate(*_clicks):
        return page_from_trigger(dash.ctx.triggered_id)

    app.callback(Output("page-content", "children"), *[Output(f"nav-{key}", "className") for key in PAGES],
                 Input("page", "data"))(page_view)

    @app.callback(Output("adoption-chart", "figure"), Input("ons-period-filter", "value"))
    def update_adoption(periods):
        return adoption(DATA["ons_trend"], periods or [])

    for key, spec in BAR_SPECS.items():
        app.callback(Output(CHART_IDS[key], "figure"), Input(FILTER_IDS[key], "value"))(
            lambda ids, spec=spec: spec.figure(DATA, ids))

    @app.callback(Output("evidence-table", "children"), Input("evidence-filter", "value"))
    def update_evidence(values):
        return evidence_table(values)

    return app


app = create_app()
server = app.server  # WSGI entry point

if __name__ == "__main__":
    app.run(debug=False, host=HOST, port=PORT)
