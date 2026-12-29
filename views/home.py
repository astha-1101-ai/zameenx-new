import streamlit as st

from core import charts
from core.data import dataset_stats
from core.i18n import lang, t
from core.messages import MESSAGES
from core.risk import PARAMS
from core.store import get_records, scored_records
from core.ui import (COLORS, esc, feature_card, footer, html, icon, kpi_row, score_ring, section)
from core.risk import record_risk

L = lang()
records = scored_records()
stats = dataset_stats(get_records())
worst = records.sort_values("score").iloc[0]
example = record_risk(worst)
attention = int((records["level"] != "Green").sum())
level_names = {"Low": MESSAGES[L]["level"]["Green"], "Medium": MESSAGES[L]["level"]["Yellow"], "High": MESSAGES[L]["level"]["Red"]}

# ------------------------------------------------------------------ hero
with st.container(key="hero"):
    left, right = st.columns([1.15, 1], gap="large", vertical_alignment="center")
    with left:
        html(f'<span class="zx-pill"><i></i>{esc(t("hero_pill"))}</span><h1>{esc(t("hero_title"))}</h1>'
             f'<p class="zx-lead">{esc(t("hero_sub"))}</p>')
        b1, b2, _ = st.columns([1.15, 1, 0.3])
        if b1.button(t("cta_check"), type="primary", key="cta_check", width="stretch"):
            st.switch_page("views/check.py")
        if b2.button(t("cta_search"), key="cta_search", width="stretch"):
            st.switch_page("views/search.py")
        html('<div class="zx-trust">' + "".join(
            f'<span>{icon("check", 16)}{esc(t(k))}</span>' for k in ("hero_b1", "hero_b2", "hero_b3")) + "</div>")
    with right:
        rows = "".join(
            f'<div class="zx-row"><span class="zx-dot" style="background:{COLORS[c["severity"]]}"></span>'
            f'<span>{esc(MESSAGES[L]["param"][c["param"]])}</span>'
            f'<span class="zx-st" style="color:{COLORS[c["severity"]]}">{esc(MESSAGES[L]["sev"][c["severity"]])}</span></div>'
            for c in example["checks"])
        html(f'<div class="zx-scan"><div class="zx-scan-head"><div><b>{esc(t("example_title", k=worst["khasra_no"]))}</b>'
             f'<small>{esc(worst["village"])}, {esc(worst["district"])}</small>'
             f'<span class="zx-tag" style="display:inline-block;margin-top:.45rem">{esc(t("example_note"))}</span></div></div>'
             f'<div class="zx-scan-body">{score_ring(example["score"], example["level"], L, compact=True)}<div>{rows}</div></div></div>')

kpi_row([(stats["records"], t("stat_records"), "layers", "navy"), (stats["districts"], t("stat_districts"), "pin", ""),
         (attention, t("stat_attention"), "shield", "gold"), (stats["litigation"], t("stat_lit"), "litigation", "gold")])

# ------------------------------------------------------------------ problem + how it works
section(t("problem_title"), t("problem_body"))
section(t("how_title"))
steps = [("how1_t", "how1_d"), ("how2_t", "how2_d"), ("how3_t", "how3_d")]
html('<div class="zx-steps">' + "".join(
    f'<div class="zx-step"><div class="n">{i}</div><h4>{esc(t(a))}</h4><p class="zx-muted">{esc(t(b))}</p></div>'
    for i, (a, b) in enumerate(steps, 1)) + "</div>")

# ------------------------------------------------------------------ what we check
section(t("feat_title"))
html('<div class="zx-grid">' + "".join(
    feature_card(p, MESSAGES[L]["param"][p], MESSAGES[L]["explain"][p]) for p in PARAMS) + "</div>")

# ------------------------------------------------------------------ live snapshot (real calculations)
section(t("snap_title"), t("snap_sub"))
c1, c2 = st.columns([1, 1.35], gap="large")
counts = records["risk_en"].value_counts().to_dict()
with c1.container(key="chartcard_a"):
    html(f'<h4>{esc(t("snap_levels"))}</h4>')
    st.altair_chart(charts.donut(counts, level_names), width="content", theme=None)
flags = [(t("flag_litigation"), int((records["litigation"].str.lower() == "yes").sum()), COLORS["red"]),
         (t("flag_mutation"), int((records["mutation_status"].str.lower() == "pending").sum()), COLORS["yellow"]),
         (t("flag_mortgage"), int((records["mortgage"].str.lower() == "yes").sum()), COLORS["yellow"]),
         (t("flag_heirs"), int((records["heirs"] > 1).sum()), "#14305A")]
flags.sort(key=lambda f: -f[1])
with c2.container(key="chartcard_b"):
    html(f'<h4>{esc(t("snap_flags"))}</h4>')
    st.altair_chart(charts.hbar([f[0] for f in flags], [f[1] for f in flags], [f[2] for f in flags], vmax=len(records)),
                    width="stretch", theme=None)
if st.button(t("snap_btn"), key="snap_btn"):
    st.switch_page("views/dashboard.py")

# ------------------------------------------------------------------ why + trust
section(t("why_title"))
html('<div class="zx-grid">' + "".join(
    feature_card(ic, t(a), t(b), tone) for ic, tone, a, b in [
        ("heirs", "gold", "why1_t", "why1_d"), ("mortgage", "gold", "why2_t", "why2_d"), ("mutation", "gold", "why3_t", "why3_d")]) + "</div>")
section(t("trust_title"))
html('<div class="zx-grid g4">' + "".join(
    f'<div class="zx-card"><div class="zx-ico navy">{icon("shield")}</div><p>{esc(t(k))}</p></div>'
    for k in ("trust1", "trust2", "trust3", "trust4")) + "</div>")

with st.container(key="cta_band"):
    a, b = st.columns([3, 1], vertical_alignment="center")
    a.markdown(f"### {t('cta_band_t')}\n\n{t('cta_band_d')}")
    if b.button(t("cta_check"), type="primary", key="cta_check2", width="stretch"):
        st.switch_page("views/check.py")
footer()
