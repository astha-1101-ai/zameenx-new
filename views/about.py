import streamlit as st

from core.data import dataset_stats
from core.i18n import lang, t
from core.messages import MESSAGES
from core.risk import PARAMS, RED_PENALTY, YELLOW_PENALTY
from core.store import get_records
from core.ui import COLORS, esc, footer, html, icon, page_title, section

L = lang()
records = get_records()
stats = dataset_stats(records)
page_title(t("about_title"), t("about_sub"), "route")

section(t("rules_title"))
html('<div class="zx-grid">' + "".join(
    f'<div class="zx-card"><div class="zx-ico">{icon(p)}</div><h4>{esc(MESSAGES[L]["param"][p])}</h4>'
    f'<p class="zx-muted">{esc(t("rule_" + p))}</p></div>' for p in PARAMS) + "</div>")

section(t("score_title"))
html(f'<div class="zx-card"><h4>{esc(t("formula_t"))}</h4>'
     f'<p style="font-size:1.1rem">{esc(t("formula", red=RED_PENALTY, yellow=YELLOW_PENALTY))}</p>'
     f'<p class="zx-muted">{esc(t("score_body", red=RED_PENALTY, yellow=YELLOW_PENALTY))}</p>'
     f'<div class="zx-grid g4" style="margin-top:.8rem">'
     + "".join(f'<div class="zx-card" style="border-top:4px solid {COLORS[s]};box-shadow:none"><b style="color:{COLORS[s]}">{esc(t("risk_" + MESSAGES["en"]["level"][g]))}</b>'
               f'<p class="zx-muted">{esc(t("sum_" + g))}</p></div>' for g, s in (("Green", "green"), ("Yellow", "yellow"), ("Red", "red")))
     + '</div></div>')

section(t("limits_title"))
html('<div class="zx-card"><ul class="zx-list plain">' + "".join(f'<li>{esc(t(k))}</li>' for k in ("lim1", "lim2", "lim3")) + "</ul></div>")

section(t("road_title"))
html('<div class="zx-steps">' + "".join(
    f'<div class="zx-step"><div class="n">{i}</div><p>{esc(t(k))}</p></div>' for i, k in enumerate(("road1", "road2", "road3", "road4"), 1)) + "</div>")

section(t("data_title"), t("data_body", n=stats["records"], d=stats["districts"]))
with st.expander(t("data_view")):
    st.dataframe(records, hide_index=True, width="stretch")
footer()
