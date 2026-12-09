from dashboard.data_loader import load_data
from dashboard.app import PAGES, render

def test_validated_data_loads():
    data = load_data()
    assert set(data) == {"bist", "ons", "pwc", "ukbds", "evidence_map"}
    assert len(data["pwc"]) == 20
    assert data["bist"]["value"].between(0, 100).all()

def test_five_pages_render():
    assert len(PAGES) == 5
    for key in PAGES:
        assert render(key) is not None
