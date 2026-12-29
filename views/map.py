import folium
import streamlit as st

from core import charts
from core.i18n import lang, t
from core.messages import MESSAGES
from core.store import scored_records
from core.ui import COLORS, LEVEL_SEV, esc, footer, html, page_title

records = scored_records()
L = lang()
page_title(t("map_title"), t("map_sub"), "pin")
level_names = {"Low": MESSAGES[L]["level"]["Green"], "Medium": MESSAGES[L]["level"]["Yellow"], "High": MESSAGES[L]["level"]["Red"]}
scored = records.assign(risk_label=records["risk_en"].map(lambda v: t("risk_" + v)))

with st.container(key="filters"):
    c1, c2 = st.columns(2)
    districts = sorted(records["district"].unique())
    sel_d = c1.multiselect(t("map_district"), districts, default=districts)
    levels = ["Green", "Yellow", "Red"]
    sel_l = c2.multiselect(t("map_risk"), levels, default=levels, format_func=lambda v: t("risk_" + MESSAGES["en"]["level"][v]))
view = scored[scored["district"].isin(sel_d) & scored["level"].isin(sel_l)]

st.write("")
map_col, side_col = st.columns([2.2, 1], gap="large")
with map_col.container(key="mapcard"):
    if view.empty:
        st.info(t("map_none"))
    else:
        fmap = folium.Map(location=[view["lat"].mean(), view["lon"].mean()], zoom_start=13, tiles="OpenStreetMap", control_scale=True)
        for _, r in view.iterrows():
            color = COLORS[LEVEL_SEV[r["level"]]]
            popup = (f"<div style='font-family:sans-serif;font-size:13px;min-width:190px'>"
                     f"<b>{esc(t('pop_khasra'))} {esc(r['khasra_no'])}</b><br>"
                     f"{esc(t('pop_owner'))}: {esc(r['owner'])}<br>"
                     f"{esc(t('pop_loc'))}: {esc(r['village'])}, {esc(r['tehsil'])}, {esc(r['district'])}<br>"
                     f"{esc(t('pop_area'))}: {int(r['area_sqft']):,} sq ft<br>"
                     f"{esc(t('pop_risk'))}: <b style='color:{color}'>{esc(r['risk_label'])}</b> ({int(r['score'])}/100)<br>"
                     f"<i style='color:#5E6676'>{esc(t('pop_sample'))}</i></div>")
            folium.CircleMarker([r["lat"], r["lon"]], radius=11, color="#FFFFFF", weight=2, fill=True, fill_color=color,
                                fill_opacity=0.95, popup=folium.Popup(popup, max_width=280),
                                tooltip=f"{t('pop_khasra')} {r['khasra_no']}").add_to(fmap)
        if len(view) > 1:
            fmap.fit_bounds([[view["lat"].min(), view["lon"].min()], [view["lat"].max(), view["lon"].max()]], padding=(30, 30))
        st.iframe(fmap.get_root().render(), height=520)
    st.caption(t("map_note"))
with side_col:
    legend = "".join(f'<li><span class="zx-dot" style="background:{COLORS[LEVEL_SEV[g]]};margin-right:.6rem"></span>'
                     f'{esc(t("risk_" + MESSAGES["en"]["level"][g]))}</li>' for g in levels)
    html(f'<div class="zx-card"><h4>{esc(t("map_legend"))}</h4><ul class="zx-list plain">{legend}</ul>'
         f'<p class="zx-muted" style="margin-top:.6rem">{esc(t("map_basis"))}</p></div>')
    if not view.empty:
        st.write("")
        html(f'<div class="zx-card"><h4>{esc(t("map_chart"))}</h4></div>')
        st.altair_chart(charts.stacked_districts(view, level_names, t("c_district")), width="stretch", theme=None)

if not view.empty:
    st.write("")
    st.dataframe(view[["khasra_no", "owner", "village", "tehsil", "district", "area_sqft", "risk_label", "score"]],
                 hide_index=True, width="stretch",
                 column_config={"khasra_no": t("c_khasra"), "owner": t("c_owner"), "village": t("c_village"),
                                "tehsil": t("c_tehsil"), "district": t("c_district"), "area_sqft": t("c_area"),
                                "risk_label": t("c_risk"),
                                "score": st.column_config.ProgressColumn(t("score_label"), min_value=0, max_value=100, format="%d")})
footer()
