import re

import streamlit as st

from core import charts
from core.data import find_record
from core.i18n import lang, t
from core.messages import MESSAGES
from core.report import build_pdf
from core.risk import HEIRS_NO, HEIRS_UNSURE, HEIRS_YES, PARAMS, RED_PENALTY, YELLOW_PENALTY, assess
from core.store import get_records
from core.ui import COLORS, check_cards, esc, footer, html, icon, page_title, score_ring, section

records = get_records()
L = lang()
KHASRA_RE = re.compile(r"^[A-Za-z0-9/\-]{1,20}$")

if "prefill_khasra" in st.session_state:  # set by the Search page
    st.session_state["c_khasra"] = st.session_state.pop("prefill_khasra")
    st.session_state.pop("report", None)

page_title(t("check_title"), t("check_sub"), "record")

with st.expander(t("samples")):
    st.dataframe(records[["khasra_no", "village", "tehsil", "district", "owner", "area_sqft"]], hide_index=True,
                 width="stretch",
                 column_config={"khasra_no": t("c_khasra"), "village": t("c_village"), "tehsil": t("c_tehsil"),
                                "district": t("c_district"), "owner": t("c_owner"), "area_sqft": t("c_area")})

form_col, panel_col = st.columns([1.7, 1], gap="large")
with form_col:
    with st.form("risk_form"):
        html(f'<h4 style="margin:0 0 .8rem">{esc(t("form_title"))}</h4>')
        c1, c2 = st.columns(2)
        khasra = c1.text_input(t("f_khasra"), placeholder=t("f_khasra_ph"), key="c_khasra", max_chars=20)
        seller = c2.text_input(t("f_seller"), placeholder=t("f_seller_ph"), key="c_seller", max_chars=80)
        c3, c4 = st.columns(2)
        area = c3.number_input(t("f_area"), min_value=100, value=2700, step=50, key="c_area")
        heirs = c4.selectbox(t("f_heirs"), [HEIRS_YES, HEIRS_UNSURE, HEIRS_NO], key="c_heirs",
                             format_func=lambda v: t(f"heirs_{v}"))
        submitted = st.form_submit_button(t("btn_check"), type="primary")
with panel_col:
    items = "".join(f'<li style="display:flex;gap:.6rem;align-items:center"><span class="zx-ico" style="margin:0;width:34px;height:34px;border-radius:10px;flex:none">'
                    f'{icon(p, 18)}</span>{esc(MESSAGES[L]["param"][p])}</li>' for p in PARAMS)
    html(f'<div class="zx-card"><h4>{esc(t("panel_title"))}</h4><p class="zx-muted">{esc(t("panel_body"))}</p>'
         f'<ul class="zx-list plain" style="margin-top:.6rem">{items}</ul></div>')

if submitted:
    khasra, seller = khasra.strip(), seller.strip()
    if not khasra or not seller:
        st.warning(t("err_both"))
    elif not KHASRA_RE.match(khasra):
        st.warning(t("err_khasra"))
    elif not 2 <= len(seller) <= 80:
        st.warning(t("err_seller"))
    else:
        with st.spinner(t("spin_check")):
            record = find_record(records, khasra)
            result = assess(record, seller, int(area), heirs)
            ctx = {"khasra": khasra, "seller": seller, "claimed_area": int(area), "heirs_label": heirs,
                   "record": None if record is None else record.to_dict(), "result": result}
            try:
                pdf = build_pdf(ctx)
            except Exception:  # the on-screen report must still work if the PDF fails
                pdf = None
        st.session_state["report"] = {**ctx, "pdf": pdf}

rep = st.session_state.get("report")
if rep:
    result, record = rep["result"], rep["record"]
    st.write("")
    with st.container(key="sheet"):
        meta = (f'<span>{esc(t("c_khasra"))} {esc(rep["khasra"])}</span><span>{esc(rep["seller"])}</span>'
                f'<span>{int(rep["claimed_area"]):,} {esc("sq ft")}</span>')
        html(f'<div class="zx-sheet-head"><div><b>{esc(t("sheet_title"))}</b><small>{esc(t("sheet_sub"))}</small></div>'
             f'<div class="zx-meta">{meta}</div></div>')
        if record is None:
            st.error(f"**{t('nf_title')}**  \n{t('nf_body', k=rep['khasra'])}")
            if rep["pdf"]:
                st.download_button(t("dl_pdf"), rep["pdf"], file_name=f"zameenx_report_khasra_{rep['khasra']}.pdf",
                                   mime="application/pdf", key="dl_nf")
        else:
            left, right = st.columns([1, 2.2], gap="large")
            with left:
                score_ring(result["score"], result["level"], L)
                st.write("")
                html(f'<div class="zx-card"><h4>{esc(t("pdf_title"))}</h4><p class="zx-muted">{esc(t("pdf_body"))}</p></div>')
                if rep["pdf"]:
                    st.download_button(t("dl_pdf"), rep["pdf"], file_name=f"zameenx_report_khasra_{rep['khasra']}.pdf",
                                       mime="application/pdf", type="primary", width="stretch", key="dl_ok")
                    st.caption(t("pdf_note"))
                else:
                    st.warning(t("pdf_fail"))
            with right:
                section(t("checks_title"))
                check_cards(result["checks"], L)

            section(t("ch_points"), t("ch_points_note", red=RED_PENALTY, yellow=YELLOW_PENALTY))
            pts = {"red": RED_PENALTY, "yellow": YELLOW_PENALTY, "green": 0}
            st.altair_chart(charts.hbar([MESSAGES[L]["param"][c["param"]] for c in result["checks"]],
                                        [pts[c["severity"]] for c in result["checks"]],
                                        [COLORS[c["severity"]] for c in result["checks"]], vmax=RED_PENALTY * 1.3),
                            width="stretch", theme=None)

            issues = [c for c in result["checks"] if c["severity"] != "green"]
            col_a, col_b = st.columns(2, gap="large")
            steps = "".join(f"<li>{esc(s)}</li>" for s in MESSAGES[L]["steps"][result["level"]])
            docs = f"<li>{esc(MESSAGES[L]['docs_base'])}</li>" + "".join(f"<li>{esc(MESSAGES[L]['docs'][c['param']])}</li>" for c in issues)
            with col_a:
                html(f'<div class="zx-card"><h4>{esc(t("steps_title"))}</h4><ol style="padding-left:1.2rem;margin:.4rem 0 0">{steps}</ol></div>')
            with col_b:
                html(f'<div class="zx-card"><h4>{esc(t("docs_title"))}</h4><ul class="zx-list">{docs}</ul></div>')

            section(t("loc_title"), t("loc_note"))
            st.map({"lat": [record["lat"]], "lon": [record["lon"]]}, zoom=13, size=60, color="#B3382C")
            with st.expander(t("full_record")):
                st.dataframe([{"field": k, "value": str(v)} for k, v in record.items()], hide_index=True, width="stretch")
        st.caption(t("report_disc"))

footer()
