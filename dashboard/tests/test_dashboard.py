"""Dashboard data validation, page rendering, filters, navigation and export."""
from __future__ import annotations

import pandas as pd
import pytest
from matplotlib.image import imread

from dashboard import app as dash_app
from dashboard.chart_factory import adoption, metric_bars
from dashboard.config import DATASETS
from dashboard.data_loader import DashboardDataError, load_data, validate
from dashboard.export_figures import main as export_main

# ----------------------------------------------------------------- data loading

def test_validated_data_loads():
    data = load_data()
    assert set(data) == set(DATASETS)
    assert len(data["pwc"]) == 20
    assert len(data["ons_trend"]) == 12
    assert data["bist"]["value"].between(0, 100).all()


def test_missing_file_raises_clear_error(tmp_path):
    with pytest.raises(FileNotFoundError, match="missing"):
        load_data({"bist": tmp_path / "absent.csv"})


def _bist(**overrides):
    row = {"metric_id": "X", "question_or_measure": "q", "value": 50, "unit": "percent",
           "population": "p", "denominator": "d", "status": "verified"}
    row.update(overrides)
    return pd.DataFrame([row])


def test_missing_columns_rejected():
    with pytest.raises(DashboardDataError, match="missing columns"):
        validate("bist", _bist().drop(columns="population"))


@pytest.mark.parametrize("bad", [150, -1])
def test_out_of_range_percentage_rejected(bad):
    with pytest.raises(DashboardDataError, match="outside 0-100"):
        validate("bist", _bist(value=bad))


def test_non_percent_unit_is_not_range_checked():
    assert validate("bist", _bist(value=150, unit="mean")).value.iloc[0] == 150


def test_non_numeric_value_rejected():
    with pytest.raises(DashboardDataError, match="non-numeric"):
        validate("bist", _bist(value="c"))


def test_missing_value_rejected():
    with pytest.raises(DashboardDataError, match="missing value"):
        validate("bist", _bist(value=None))


def test_duplicate_keys_rejected():
    with pytest.raises(DashboardDataError, match="duplicate"):
        validate("bist", pd.concat([_bist(), _bist()]))


def test_empty_and_unknown_datasets_rejected():
    with pytest.raises(DashboardDataError, match="empty"):
        validate("bist", _bist().iloc[0:0])
    with pytest.raises(DashboardDataError, match="Unknown"):
        validate("nope", _bist())


def test_loader_validates_csv_on_disk(tmp_path):
    path = tmp_path / "bist.csv"
    _bist(value=101).to_csv(path, index=False)
    with pytest.raises(DashboardDataError):
        load_data({"bist": path})

# ----------------------------------------------------------------------- charts

def test_adoption_chart_uses_every_wave_in_time_order():
    trend = dash_app.DATA["ons_trend"]
    fig = adoption(trend.sample(frac=1, random_state=1), trend.period)
    xs = list(fig.data[0].x)
    assert len(xs) == 12
    assert xs[0] == "Sep 2023" and xs[-1] == "Jun 2026"
    assert list(fig.data[0].y) == trend.adoption_percent.tolist()
    assert "<" not in "".join(xs)
    assert fig.layout.yaxis.range[0] == 0


def test_adoption_period_filter_and_empty_selection():
    trend = dash_app.DATA["ons_trend"]
    assert len(adoption(trend, trend.period[:3]).data[0].x) == 3
    empty = adoption(trend, [])
    assert len(empty.data) == 0 and "No ONS waves" in empty.layout.annotations[0].text


def test_metric_bars_colour_by_population_and_carry_provenance():
    pwc = dash_app.DATA["pwc"]
    fig = metric_bars(pwc, "measure", "t", "caveat")
    assert {trace.name for trace in fig.data} == set(pwc.population)
    assert fig.layout.showlegend is True
    assert all("Population" in trace.hovertemplate and "Status" in trace.hovertemplate for trace in fig.data)
    assert sum(len(trace.x) for trace in fig.data) == len(pwc)


def test_single_population_chart_has_no_legend():
    bist = dash_app.DATA["bist"]
    fig = metric_bars(bist[bist.population == "AI-using respondents"], "question_or_measure", "t", "c")
    assert fig.layout.showlegend is False

# ---------------------------------------------------------- pages and filters

def test_five_pages_render():
    assert len(dash_app.PAGES) == 5
    for key in dash_app.PAGES:
        assert dash_app.render(key) is not None


def test_unknown_page_falls_back_to_adoption():
    assert dash_app.page_from_trigger("nav-unknown") == "adoption"
    assert dash_app.page_from_trigger(None) == "adoption"
    assert dash_app.page_from_trigger("nav-employee") == "employee"


def test_page_view_marks_only_the_active_nav_button():
    content, *classes = dash_app.page_view("conditions")
    assert content is not None
    assert classes.count("nav-button active") == 1
    assert classes[list(dash_app.PAGES).index("conditions")] == "nav-button active"


@pytest.mark.parametrize("key", list(dash_app.BAR_SPECS))
def test_filter_callback_matches_initial_render(key):
    """Regression: callbacks used to relabel bars with raw metric ids and a different caveat."""
    spec = dash_app.BAR_SPECS[key]
    first = spec.figure(dash_app.DATA, spec.defaults(dash_app.DATA))
    again = spec.figure(dash_app.DATA, list(spec.defaults(dash_app.DATA)))
    labels = [y for trace in first.data for y in trace.y]
    assert not any(str(label).startswith(("BIST", "PWC", "UKBDS")) for label in labels)
    assert first.to_json() == again.to_json()
    assert spec.caveat in first.layout.annotations[0].text


@pytest.mark.parametrize("key", list(dash_app.BAR_SPECS))
def test_filter_subset_and_clear(key):
    spec = dash_app.BAR_SPECS[key]
    ids = spec.defaults(dash_app.DATA)
    subset = spec.figure(dash_app.DATA, ids[:1])
    assert sum(len(trace.x) for trace in subset.data) == 1
    for cleared in ([], None):
        assert len(spec.figure(dash_app.DATA, cleared).data) == 0


def test_conditions_default_excludes_small_business_subgroup():
    spec = dash_app.BAR_SPECS["conditions"]
    assert "UKBDS_AI_POLICY_SMALL_FORMAL" not in spec.defaults(dash_app.DATA)
    assert "UKBDS_AI_POLICY_SMALL_FORMAL" in [o["value"] for o in spec.options(dash_app.DATA)]


def test_provisional_bist_adoption_is_never_charted():
    for spec in [*dash_app.BAR_SPECS.values(), dash_app.CONSTRAINTS_SPEC]:
        if spec.dataset == "bist":
            assert "BIST26_ADOPTION" not in spec.metric_ids


def test_evidence_filter():
    assert dash_app.evidence_table(None).__class__.__name__ == "Table"
    strengths = dash_app.DATA["evidence_map"].evidence_strength.unique()
    assert dash_app.evidence_table([strengths[0]]).__class__.__name__ == "Table"
    assert "No evidence domains" in dash_app.evidence_table([]).children


def test_app_registers_all_callbacks_and_serves_layout():
    app = dash_app.create_app()
    outputs = " ".join(app.callback_map)
    for target in ["page.data", "page-content.children", "adoption-chart.figure", "employer-chart.figure",
                   "employee-chart.figure", "conditions-chart.figure", "evidence-table.children"]:
        assert target in outputs
    client = app.server.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"COM7203 AI Productivity Dividend" in response.data
    assert client.get("/_dash-layout").status_code == 200

# ------------------------------------------------------------------------ export

def test_static_export_writes_nonblank_png_and_svg(tmp_path):
    paths = export_main(tmp_path)
    assert sorted(p.name for p in paths) == sorted(
        ["dashboard_employer_value.png", "dashboard_employer_value.svg",
         "dashboard_employee_experience.png", "dashboard_employee_experience.svg"])
    for path in paths:
        assert path.stat().st_size > 5000
    for path in [p for p in paths if p.suffix == ".png"]:
        assert imread(path)[..., :3].std() > 0.05
    assert "<svg" in paths[1].read_text(encoding="utf-8")[:500]
