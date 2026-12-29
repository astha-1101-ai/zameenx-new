"""Interactive charts (Altair ships with Streamlit, so no extra dependency)."""
import altair as alt
import pandas as pd

FONT = "Source Sans 3, Noto Sans Devanagari, sans-serif"
LEVEL_COLOR = {"Low": "#2F7D5B", "Medium": "#B7791F", "High": "#B3382C"}
SEV_COLOR = {"green": "#2F7D5B", "yellow": "#B7791F", "red": "#B3382C"}
LEVELS = ["Low", "Medium", "High"]
FIT = alt.AutoSizeParams(type="fit-x", contains="padding")


def _style(chart):
    return (chart.configure(background="transparent", font=FONT, padding={"left": 22, "right": 14, "top": 6, "bottom": 10})
            .configure_view(strokeWidth=0)
            .configure_axis(labelFont=FONT, titleFont=FONT, labelColor="#5E6676", titleColor="#5E6676",
                            gridColor="#EEE8D6", domainColor="#D9D2BC", tickColor="#D9D2BC", labelFontSize=12)
            .configure_legend(labelFont=FONT, titleFont=FONT, orient="bottom", labelFontSize=12, symbolType="circle", offset=14))


def _level_scale(label_of):
    return alt.Scale(domain=[label_of[l] for l in LEVELS], range=[LEVEL_COLOR[l] for l in LEVELS])


def donut(counts, label_of):
    """counts: {'Low': n, 'Medium': n, 'High': n}; label_of: translated level names."""
    df = pd.DataFrame({"level": [label_of[l] for l in LEVELS], "count": [counts.get(l, 0) for l in LEVELS]})
    arc = (alt.Chart(df).mark_arc(innerRadius=62, outerRadius=94, cornerRadius=4, padAngle=0.025)
           .encode(theta=alt.Theta("count:Q"), color=alt.Color("level:N", scale=_level_scale(label_of), legend=alt.Legend(title=None)),
                   tooltip=[alt.Tooltip("level:N", title=""), alt.Tooltip("count:Q", title="#")]))
    total = alt.Chart(pd.DataFrame({"t": [str(int(df["count"].sum()))]})).mark_text(
        size=34, font="Source Serif 4, Georgia, serif", fontWeight="bold", color="#0B1F3A"
    ).encode(text="t:N", x=alt.value(105), y=alt.value(105))
    return _style(alt.layer(arc, total).properties(width=210, height=210))


def hbar(labels, values, colors, vmax=None, height=None):
    """Horizontal bars with value labels. labels/values/colors are equal-length lists."""
    df = pd.DataFrame({"label": labels, "value": values, "color": colors})
    x = alt.X("value:Q", title=None, scale=alt.Scale(domain=[0, vmax or max(max(values), 1) * 1.2]), axis=alt.Axis(tickMinStep=1, tickCount=5))
    base = alt.Chart(df).encode(y=alt.Y("label:N", sort=None, title=None, axis=alt.Axis(labelLimit=190)))
    bars = base.mark_bar(cornerRadiusEnd=5, size=20).encode(x=x, color=alt.Color("color:N", scale=None),
                                                           tooltip=[alt.Tooltip("label:N", title=""), alt.Tooltip("value:Q", title="#")])
    text = base.mark_text(align="left", dx=6, font=FONT, fontWeight="bold", color="#1B2433").encode(x="value:Q", text="value:Q")
    return _style(alt.layer(bars, text).properties(height=height or 38 * len(labels) + 10, autosize=FIT))


def score_bars(df, label_of, khasra_label, owner_label, score_label):
    """One bar per parcel, coloured by record-based risk level."""
    d = df.assign(parcel=khasra_label + " " + df["khasra_no"], level_t=df["risk_en"].map(label_of))
    d = d.sort_values("score", ascending=False)
    base = alt.Chart(d).encode(y=alt.Y("parcel:N", sort=list(d["parcel"]), title=None))
    bars = base.mark_bar(cornerRadiusEnd=5, size=18).encode(
        x=alt.X("score:Q", title=None, scale=alt.Scale(domain=[0, 100])),
        color=alt.Color("level_t:N", scale=_level_scale(label_of), legend=alt.Legend(title=None)),
        tooltip=[alt.Tooltip("parcel:N", title=""), alt.Tooltip("owner:N", title=owner_label),
                 alt.Tooltip("village:N"), alt.Tooltip("score:Q", title=score_label), alt.Tooltip("level_t:N", title="")])
    text = base.mark_text(align="left", dx=5, font=FONT, fontWeight="bold", color="#1B2433").encode(x="score:Q", text="score:Q")
    return _style(alt.layer(bars, text).properties(height=30 * len(d) + 40, autosize=FIT))


def scatter(df, label_of, area_label, score_label, heirs_label, khasra_label):
    d = df.assign(level_t=df["risk_en"].map(label_of), parcel=khasra_label + " " + df["khasra_no"])
    ch = (alt.Chart(d).mark_circle(opacity=0.9, stroke="#FFFFFF", strokeWidth=1.5)
          .encode(x=alt.X("area_sqft:Q", title=area_label, scale=alt.Scale(zero=False, nice=True, padding=18)),
                  y=alt.Y("score:Q", title=score_label, scale=alt.Scale(domain=[0, 105])),
                  size=alt.Size("heirs:Q", title=heirs_label, scale=alt.Scale(range=[120, 520]), legend=None),
                  color=alt.Color("level_t:N", scale=_level_scale(label_of), legend=alt.Legend(title=None)),
                  tooltip=[alt.Tooltip("parcel:N", title=""), alt.Tooltip("owner:N"), alt.Tooltip("area_sqft:Q", title=area_label, format=","),
                           alt.Tooltip("score:Q", title=score_label), alt.Tooltip("heirs:Q", title=heirs_label)])
          .properties(height=280, autosize=FIT).interactive())
    return _style(ch)


def stacked_districts(df, label_of, district_label):
    d = df.assign(level_t=df["risk_en"].map(label_of))
    g = d.groupby(["district", "level_t"]).size().reset_index(name="count")
    ch = (alt.Chart(g).mark_bar(cornerRadiusEnd=4, size=26)
          .encode(y=alt.Y("district:N", title=None), x=alt.X("count:Q", title=None, axis=alt.Axis(tickMinStep=1)),
                  color=alt.Color("level_t:N", scale=_level_scale(label_of), legend=alt.Legend(title=None)),
                  tooltip=[alt.Tooltip("district:N", title=district_label), alt.Tooltip("level_t:N", title=""), alt.Tooltip("count:Q", title="#")])
          .properties(height=max(90, 46 * d["district"].nunique() + 30), autosize=FIT))
    return _style(ch)
