"""Cached access to the records, with a friendly error if the CSV is broken."""
import streamlit as st

from core.data import DataError, load_records


@st.cache_data(show_spinner=False)
def _load():
    return load_records()


def get_records():
    try:
        return _load().copy()
    except DataError as exc:
        st.error(f"The land record data could not be loaded. {exc}")
        st.stop()


@st.cache_data(show_spinner=False)
def _scored():
    from core.risk import record_risk
    df = _load().copy()
    results = [record_risk(r) for _, r in df.iterrows()]
    df["level"] = [r["level"] for r in results]            # Green / Yellow / Red
    df["score"] = [r["score"] for r in results]
    df["risk_en"] = [r["level_label"] for r in results]    # Low / Medium / High
    return df


def scored_records():
    """Records plus record-based risk (assumes seller = recorded owner, area as recorded, heirs consent)."""
    get_records()  # shows the friendly error and stops if the CSV is broken
    return _scored().copy()
