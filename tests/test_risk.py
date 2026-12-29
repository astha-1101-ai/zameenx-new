import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from core.data import find_record, load_records, search_records
from core.risk import assess, record_risk

df = load_records()


def run(khasra, seller, area, heirs="Yes, all heirs agree"):
    return assess(find_record(df, khasra), seller, area, heirs)


def test_clean_record_is_low_risk():
    r = run("101", "Ramesh Kumar", 2700)
    assert (r["level"], r["score"]) == ("Green", 100) and r["level_label"] == "Low"


def test_scoring_matches_original_rules():
    r = run("106", "Shyam Singh", 4500, "No")  # litigation + heirs = 2 red; mutation + mortgage = 2 yellow
    assert r["score"] == 100 - 2 * 35 - 2 * 12 and r["level"] == "Red"


def test_name_mismatch_and_area_gap():
    assert run("101", "Someone Else", 2700)["checks"][0]["severity"] == "red"
    assert run("101", "Ramesh Kumar", 3600)["checks"][4]["severity"] == "red"
    assert run("101", "Ramesh Kumar", 2900)["checks"][4]["severity"] == "yellow"


def test_unknown_khasra_and_whitespace():
    assert run("999", "x", 1000)["level"] == "Red"
    assert find_record(df, "  101 ") is not None and find_record(df, "") is None


def test_search():
    assert len(search_records(df)) == 8
    assert list(search_records(df, district="Banda")["khasra_no"]) == ["106"]
    assert list(search_records(df, tehsil="Charkhari", khasra="10")["khasra_no"]) == ["103", "104", "108"]


def test_record_risk_for_every_record():
    assert all(record_risk(row)["level"] in {"Green", "Yellow", "Red"} for _, row in df.iterrows())


def test_pdf_validation():
    import importlib.util
    from unittest import mock
    sys.modules.setdefault("streamlit", mock.MagicMock())  # views import streamlit at module level
    src = (Path(__file__).resolve().parent.parent / "views" / "documents.py").read_text().split("page_title(")[0]
    ns = {"__name__": "docs_test"}
    with mock.patch("core.store.get_records", return_value=df):
        exec(compile(src, "documents_head", "exec"), ns)
    inspect = ns["inspect_pdf"]
    good = (Path("/tmp/t101.pdf").read_bytes() if Path("/tmp/t101.pdf").exists() else None)
    assert inspect("a.txt", b"hello world")[1] == "doc_err_type"
    assert inspect("a.pdf", b"")[1] == "doc_err_empty"
    assert inspect("a.pdf", b"%PDF-1.4" + b"0" * (6 * 1024 * 1024))[1] == "doc_err_size"
    assert inspect("a.pdf", b"%PDF-1.4 broken")[1] == "doc_err_read"
    if good:
        info, err = inspect("good.pdf", good)
        assert err is None and info["pages"] >= 1 and info["has_text"]
