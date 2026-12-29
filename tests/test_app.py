"""Smoke tests: every page renders without exceptions, in both languages, and key flows work."""
import sys
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
PAGES = ["home", "check", "search", "dashboard", "documents", "map", "about"]


def run(page, lang="en", **state):
    at = AppTest.from_file(str(ROOT / "views" / f"{page}.py"), default_timeout=30)
    at.session_state["lang"] = lang
    for k, v in state.items():
        at.session_state[k] = v
    return at.run()


@pytest.mark.parametrize("lang", ["en", "hi"])
@pytest.mark.parametrize("page", PAGES)
def test_page_renders(page, lang):
    at = run(page, lang)
    assert not at.exception, at.exception


def test_check_flow_high_risk():
    at = run("check")
    at.text_input(key="c_khasra").set_value("106")
    at.text_input(key="c_seller").set_value("Shyam Singh")
    at.number_input(key="c_area").set_value(4500)
    at.selectbox(key="c_heirs").set_value("Not sure")
    at.button[0].click()
    at.run()
    assert not at.exception
    rep = at.session_state["report"]
    assert rep["result"]["level"] == "Red" and rep["pdf"][:5] == b"%PDF-"


def test_check_not_found_and_validation():
    at = run("check")
    at.text_input(key="c_khasra").set_value("999")
    at.text_input(key="c_seller").set_value("Test Seller")
    at.button[0].click()
    at.run()
    assert not at.exception and at.session_state["report"]["record"] is None
    at = run("check")
    at.text_input(key="c_khasra").set_value("10<script>")
    at.text_input(key="c_seller").set_value("X Y")
    at.button[0].click()
    at.run()
    assert at.warning and "report" not in at.session_state


def test_search_filters():
    at = run("search")
    at.selectbox(key="s_district").set_value("Mahoba")
    at.button[0].click()
    at.run()
    assert not at.exception
    assert sorted(at.session_state["s_results"]) == ["101", "102", "103", "104", "107", "108"]
    at.text_input(key="s_khasra").set_value("zzz")
    at.button[0].click()
    at.run()
    assert at.session_state["s_results"] == [] and at.warning


def test_hindi_check_report():
    from core.data import find_record, load_records
    from core.risk import assess
    rec = find_record(load_records(), "103")
    res = assess(rec, "Mohan Lal", 5400, "No")
    ctx = {"khasra": "103", "seller": "Mohan Lal", "claimed_area": 5400, "heirs_label": "No",
           "record": rec.to_dict(), "result": res, "pdf": b"%PDF-test"}
    at = run("check", "hi", report=ctx)
    assert not at.exception
    page = " ".join(m.value for m in at.markdown)
    assert "उच्च जोखिम" in page and "वारिसों की सहमति" in page and "इस ज़मीन पर अदालती मामला" in page
