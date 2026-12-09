from __future__ import annotations

import dash
from dash import Dash, Input, Output, dcc, html
import dash_bootstrap_components as dbc

from .chart_factory import adoption, metric_bars
from .data_loader import load_data

DATA = load_data()
PAGES = {
    "adoption": "UK AI Adoption Landscape",
    "employer": "Employer-Reported Productivity and Organisational Value",
    "employee": "Employee Experience and AI-Related Work Changes",
    "conditions": "Organisational Conditions and Responsible AI",
    "framework": "Productivity Dividend Evidence Map",
}

def note(text):
    return html.Div(text, className="method-note")

def card(label, value, context):
    return html.Div([html.Div(label, className="card-label"), html.Div(value, className="card-value"), html.Div(context, className="card-context")], className="metric-card")

def shell(page="adoption"):
    return html.Div([
        dcc.Store(id="page", data=page),
        html.Aside([
            html.H2("COM7203", className="brand"),
            html.Div("AI Productivity Dividend", className="brand-subtitle"),
            html.Div([html.Button(label, id=f"nav-{key}", n_clicks=0, className="nav-button") for key, label in PAGES.items()], className="nav"),
            html.Div("Independent survey populations are kept separate. Percentages are descriptive, not causal.", className="sidebar-note"),
        ], className="sidebar"),
        html.Main(id="page-content", className="content"),
    ], className="app-shell")

def adoption_page():
    ons = DATA["ons"]
    latest = ons[ons.metric_id == "ONS_ADOPTION_TREND"].sort_values("period").iloc[-1]
    periods = sorted(ons[ons.metric_id == "ONS_ADOPTION_TREND"].period.unique())
    return html.Div([html.H1(PAGES["adoption"]), html.P("How is AI adoption progressing across UK organisations?", className="subtitle"), html.Div([card("Latest ONS adoption", f"{latest.value:.1f}%", "UK businesses with 10+ employees"), card("Published waves", str(len(periods)), "Wave-specific estimates"), card("Average technologies", "1.4–1.6", "Among adopting businesses")], className="card-grid"), dcc.Dropdown(periods, periods, id="ons-period-filter", multi=True, placeholder="Filter ONS reporting periods"), dcc.Graph(id="adoption-chart", figure=adoption(ons, periods)), note("Source: ONS Artificial Intelligence in UK Businesses: 2023 to 2026. Adoption is business-level use, not employee use; wave estimates are not a causal time series.")])

def employer_page():
    frame = DATA["bist"].copy()
    frame = frame[frame.metric_id.isin(["BIST26_WORKFORCE_PRODUCTIVITY", "BIST26_PROCESS", "BIST26_PRODUCTIVITY"])].copy()
    labels = {"BIST26_WORKFORCE_PRODUCTIVITY": "Workforce productivity improved", "BIST26_PROCESS": "Processes more efficient/flexible", "BIST26_PRODUCTIVITY": "Overall productivity increased"}
    frame["label"] = frame.metric_id.map(labels)
    return html.Div([html.H1(PAGES["employer"]), html.P("What organisational value do businesses report?", className="subtitle"), dcc.Dropdown(sorted(frame.metric_id), sorted(frame.metric_id), id="bist-filter", multi=True), dcc.Graph(id="employer-chart", figure=metric_bars(frame, "Employer-reported AI value outcomes", "#2563eb", "BIST 2026 AI-using respondents; item bases differ and require table-level interpretation.")), note("These are self-reported organisational outcomes. They are not audited productivity, profit or evidence that gains were shared with employees.")])

def employee_page():
    frame = DATA["pwc"].copy()
    frame["label"] = frame["measure"]
    return html.Div([html.H1(PAGES["employee"]), html.P("What benefits and pressures do employees report?", className="subtitle"), dcc.Dropdown(sorted(frame.metric_id), sorted(frame.metric_id), id="pwc-filter", multi=True), dcc.Graph(id="employee-chart", figure=metric_bars(frame, "Mixed employee experience of workplace AI", "#ea580c", "PwC UK release; item-specific technical denominators are unavailable in the accessible publication.")), note("Positive experience is not equivalent to employee value sharing. Workload and complexity outcomes must not be interpreted as causal effects.")])

def conditions_page():
    frame = DATA["ukbds"].copy()
    frame["label"] = frame.metric_id
    return html.Div([html.H1(PAGES["conditions"]), html.P("Which organisational conditions may influence distribution?", className="subtitle"), dcc.Dropdown(sorted(frame.metric_id), sorted(frame.metric_id), id="ukbds-filter", multi=True), dcc.Graph(id="conditions-chart", figure=metric_bars(frame, "UKBDS governance indicators", "#64748b", "UKBDS Table 49 central estimates; policy presence does not prove effectiveness.")), note("BIST skills and accuracy constraints, ONS training and UKBDS governance are separate evidence streams with different populations.")])

def framework_page():
    frame = DATA["evidence_map"]
    return html.Div([html.H1(PAGES["framework"]), html.P("Creating value and sharing value are not the same thing.", className="subtitle"), html.Div([card("Value creation", "Supported", "Moderate employer evidence"), card("Employee experience", "Mixed", "Positive and adverse outcomes"), card("Value sharing", "Evidence gap", "No matched employer–employee measure")], className="card-grid"), dcc.Dropdown(sorted(frame.evidence_strength.unique()), sorted(frame.evidence_strength.unique()), id="evidence-filter", multi=True), html.Div(id="evidence-table"), note("The evidence map is qualitative. It does not calculate a productivity-dividend score or imply that employee experience proves redistribution.")])

def render(key):
    return {"adoption": adoption_page, "employer": employer_page, "employee": employee_page, "conditions": conditions_page, "framework": framework_page}[key]()

app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP], suppress_callback_exceptions=True, title="COM7203 AI Productivity Dividend")
app.layout = shell()

@app.callback(Output("page", "data"), [Input(f"nav-{key}", "n_clicks") for key in PAGES], prevent_initial_call=True)
def navigate(*_clicks):
    trigger = dash.ctx.triggered_id or "nav-adoption"
    return trigger.removeprefix("nav-")

@app.callback(Output("page-content", "children"), Input("page", "data"))
def show_page(key):
    return render(key if key in PAGES else "adoption")

@app.callback(Output("adoption-chart", "figure"), Input("ons-period-filter", "value"))
def update_adoption(period):
    return adoption(DATA["ons"], period)

def update_bars(ids, data_key, title, color, caveat):
    frame = DATA[data_key].copy()
    frame = frame[frame.metric_id.isin(ids or [])]
    frame["label"] = frame["measure"] if "measure" in frame else frame["metric_id"]
    return metric_bars(frame, title, color, caveat)

@app.callback(Output("employer-chart", "figure"), Input("bist-filter", "value"))
def update_employer(ids):
    return update_bars(ids, "bist", "Employer-reported AI value outcomes", "#2563eb", "BIST 2026; item bases differ.")

@app.callback(Output("employee-chart", "figure"), Input("pwc-filter", "value"))
def update_employee(ids):
    return update_bars(ids, "pwc", "Mixed employee experience of workplace AI", "#ea580c", "PwC item-specific denominators unavailable.")

@app.callback(Output("conditions-chart", "figure"), Input("ukbds-filter", "value"))
def update_conditions(ids):
    return update_bars(ids, "ukbds", "UKBDS governance indicators", "#64748b", "UKBDS Table 49; policy presence does not prove effectiveness.")

@app.callback(Output("evidence-table", "children"), Input("evidence-filter", "value"))
def update_evidence(values):
    frame = DATA["evidence_map"]
    if values:
        frame = frame[frame.evidence_strength.isin(values)]
    return dbc.Table.from_dataframe(frame, striped=True, bordered=False, hover=True, size="sm", class_name="evidence-table")

if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1", port=8050)
