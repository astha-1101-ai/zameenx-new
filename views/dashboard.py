import streamlit as st

from core import charts
from core.i18n import lang, t, val
from core.messages import MESSAGES
from core.store import scored_records
from core.ui import COLORS, esc, footer, html, kpi_row, page_title, section

L = lang()
records = scored_records()
level_names = {"Low": MESSAGES[L]["level"]["Green"], "Medium": MESSAGES[L]["level"]["Yellow"], "High": MESSAGES[L]["level"]["Red"]}
page_title(t("dash_title"), t("dash_sub"), "chart")

with st.container(key="filters"):
    f1, f2 = st.columns(2)
    districts = sorted(records["district"].unique())
    types = sorted(records["land_type"].unique())
    sel_d = f1.multiselect(t("dash_f_district"), districts, default=districts, key="d_district")
    sel_t = f2.multiselect(t("dash_f_type"), types, default=types, key="d_type", format_func=lambda v: val("v", v))
view = records[records["district"].isin(sel_d) & records["land_type"].isin(sel_t)]

if view.empty:
    st.info(t("dash_empty"))
else:
    kpi_row([(f"{view['score'].mean():.0f}", t("dash_k_avg"), "shield", "navy"),
             (int((view["risk_en"] == "High").sum()), t("dash_k_high"), "litigation", "gold"),
             (int((view["risk_en"] == "Low").sum()), t("dash_k_low"), "check", ""),
             (f"{int(view['area_sqft'].sum()):,}", t("dash_k_area"), "area", "navy")])

    a, b = st.columns([1, 1.5], gap="large")
    with a.container(key="chartcard_1"):
        html(f'<h4>{esc(t("ch_levels"))}</h4>')
        st.altair_chart(charts.donut(view["risk_en"].value_counts().to_dict(), level_names), width="content", theme=None)
    with b.container(key="chartcard_2"):
        html(f'<h4>{esc(t("ch_scores"))}</h4>')
        st.altair_chart(charts.score_bars(view, level_names, t("c_khasra"), t("c_owner"), t("c_score")), width="stretch", theme=None)

    c, d = st.columns(2, gap="large")
    with c.container(key="chartcard_3"):
        html(f'<h4>{esc(t("ch_scatter"))}</h4><p class="zx-muted">{esc(t("ch_scatter_note"))}</p>')
        st.altair_chart(charts.scatter(view, level_names, t("c_area"), t("c_score"), t("c_heirs"), t("c_khasra")),
                        width="stretch", theme=None)
    with d.container(key="chartcard_4"):
        html(f'<h4>{esc(t("ch_district"))}</h4>')
        st.altair_chart(charts.stacked_districts(view, level_names, t("c_district")), width="stretch", theme=None)
        flags = [(t("flag_litigation"), int((view["litigation"].str.lower() == "yes").sum()), COLORS["red"]),
                 (t("flag_mutation"), int((view["mutation_status"].str.lower() == "pending").sum()), COLORS["yellow"]),
                 (t("flag_mortgage"), int((view["mortgage"].str.lower() == "yes").sum()), COLORS["yellow"]),
                 (t("flag_heirs"), int((view["heirs"] > 1).sum()), "#14305A")]
        flags.sort(key=lambda f: -f[1])
        html(f'<h4 style="margin-top:1rem">{esc(t("ch_flags"))}</h4>')
        st.altair_chart(charts.hbar([f[0] for f in flags], [f[1] for f in flags], [f[2] for f in flags], vmax=len(view)),
                        width="stretch", theme=None)

    section(t("dash_table"), t("dash_basis"))
    table = view.assign(land_type=view["land_type"].map(lambda v: val("v", v)),
                        risk=view["risk_en"].map(lambda v: t("risk_" + v)))
    st.dataframe(table[["khasra_no", "owner", "village", "district", "land_type", "area_sqft", "risk", "score"]],
                 hide_index=True, width="stretch",
                 column_config={"khasra_no": t("c_khasra"), "owner": t("c_owner"), "village": t("c_village"),
                                "district": t("c_district"), "land_type": t("c_type"), "area_sqft": t("c_area"),
                                "risk": t("c_risk"),
                                "score": st.column_config.ProgressColumn(t("c_score"), min_value=0, max_value=100, format="%d")})
footer()
