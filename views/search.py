import re

import streamlit as st

from core.data import search_records
from core.i18n import lang, t, val
from core.messages import MESSAGES
from core.risk import record_risk
from core.store import scored_records
from core.ui import COLORS, LEVEL_SEV, esc, footer, html, icon, page_title

records = scored_records()
L = lang()
KHASRA_RE = re.compile(r"^[A-Za-z0-9/\-]{0,20}$")
ALL = ""

page_title(t("search_title"), t("search_sub"), "search")


def _reset():
    for key in ("s_khasra", "s_district", "s_tehsil", "s_results"):
        st.session_state.pop(key, None)


with st.container(key="filters"):
    html(f'<h4 style="margin:0 0 .6rem">{esc(t("filters_t"))}</h4>')
    districts = sorted(records["district"].unique())
    c1, c2, c3 = st.columns(3)
    district = c1.selectbox(t("s_district"), [ALL] + districts, key="s_district",
                            format_func=lambda v: t("s_all") if v == ALL else v)
    tehsil_pool = records if not district else records[records["district"] == district]
    tehsils = sorted(tehsil_pool["tehsil"].unique())
    if st.session_state.get("s_tehsil") not in [ALL] + tehsils:
        st.session_state["s_tehsil"] = ALL
    tehsil = c2.selectbox(t("s_tehsil"), [ALL] + tehsils, key="s_tehsil",
                          format_func=lambda v: t("s_all") if v == ALL else v)
    khasra = c3.text_input(t("s_khasra"), key="s_khasra", max_chars=20)
    b1, b2, _ = st.columns([1, 1, 4])
    go = b1.button(t("btn_search"), type="primary", width="stretch")
    b2.button(t("btn_reset"), on_click=_reset, width="stretch")

if go:
    if not KHASRA_RE.match(khasra.strip()):
        st.warning(t("s_err_khasra"))
    else:
        with st.spinner(t("spin_search")):
            st.session_state["s_results"] = search_records(records, khasra, district, tehsil)["khasra_no"].tolist()

st.write("")
if "s_results" not in st.session_state:
    st.info(t("s_start"))
else:
    found = records[records["khasra_no"].isin(st.session_state["s_results"])].reset_index(drop=True)
    if found.empty:
        st.warning(f"**{t('s_empty_t')}**  \n{t('s_empty_d')}")
    else:
        counts = found["risk_en"].value_counts()
        chips = "".join(
            f'<span class="zx-badge {LEVEL_SEV[g]}" style="margin-right:.4rem">{int(counts.get(MESSAGES["en"]["level"][g], 0))} · '
            f'{esc(t("risk_" + MESSAGES["en"]["level"][g]))}</span>' for g in ("Green", "Yellow", "Red"))
        html(f'<p style="margin:.2rem 0 .6rem"><b>{esc(t("s_n", n=len(found)))}</b> &nbsp; {chips}</p>')
        view = found.assign(
            land_type=found["land_type"].map(lambda v: val("v", v)),
            mutation_status=found["mutation_status"].map(lambda v: val("v", v)),
            litigation=found["litigation"].map(lambda v: val("v", v)),
            mortgage=found["mortgage"].map(lambda v: val("v", v)),
            risk=found["risk_en"].map(lambda v: t("risk_" + v)),
        )[["khasra_no", "owner", "risk", "village", "tehsil", "district", "area_sqft", "land_type",
           "mutation_status", "litigation", "mortgage", "heirs"]]
        event = st.dataframe(
            view, hide_index=True, width="stretch", on_select="rerun", selection_mode="single-row", key="s_table",
            column_config={"khasra_no": t("c_khasra"), "owner": t("c_owner"), "village": t("c_village"),
                           "tehsil": t("c_tehsil"), "district": t("c_district"), "area_sqft": t("c_area"),
                           "land_type": t("c_type"), "mutation_status": t("c_mut"), "litigation": t("c_lit"),
                           "mortgage": t("c_mort"), "heirs": t("c_heirs"), "risk": t("c_risk")})
        rows = event.selection.rows
        if not rows:
            st.caption(t("s_pick"))
        else:
            rec = found.iloc[rows[0]]
            risk = record_risk(rec)
            sev = LEVEL_SEV[risk["level"]]
            st.write("")
            html(f'<div class="zx-recordhead"><h3>{esc(t("detail_title"))}: {esc(t("c_khasra"))} {esc(rec["khasra_no"])}</h3>'
                 f'<span class="zx-badge {sev}">{esc(t("risk_" + MESSAGES["en"]["level"][risk["level"]]))} · {risk["score"]}/100</span></div>')
            fields = [("owner", t("c_owner"), rec["owner"]), ("area", t("c_area"), f"{rec['area_sqft']:,}"),
                      ("pin", t("c_village"), rec["village"]), ("pin", t("c_tehsil"), rec["tehsil"]),
                      ("pin", t("c_district"), rec["district"]), ("layers", t("c_type"), val("v", rec["land_type"])),
                      ("mutation", t("c_mut"), val("v", rec["mutation_status"])), ("litigation", t("c_lit"), val("v", rec["litigation"])),
                      ("mortgage", t("c_mort"), val("v", rec["mortgage"])), ("heirs", t("c_heirs"), rec["heirs"])]
            cells = "".join(f'<div class="zx-card" style="display:flex;gap:.8rem;align-items:center"><div class="zx-ico navy" style="margin:0;flex:none">{icon(i, 20)}</div>'
                            f'<div><p class="zx-muted" style="margin:0">{esc(k)}</p><p style="margin:0"><b>{esc(v)}</b></p></div></div>'
                            for i, k, v in fields)
            html(f'<div class="zx-grid g4">{cells}</div>')
            m1, m2 = st.columns([1.4, 1], gap="large")
            with m1:
                st.map({"lat": [rec["lat"]], "lon": [rec["lon"]]}, zoom=13, size=60, color=COLORS[sev], height=240)
                st.caption(f'{t("c_loc")}: {rec["lat"]}, {rec["lon"]}. {t("loc_note")}')
            with m2:
                if st.button(t("btn_run"), type="primary", key="run_from_search", width="stretch"):
                    st.session_state["prefill_khasra"] = rec["khasra_no"]
                    st.switch_page("views/check.py")
footer()
