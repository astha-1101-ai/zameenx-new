"""Shared look and feel: CSS, icons and small HTML components used by every page."""
import html as _html

import streamlit as st

from core import config
from core.i18n import t
from core.messages import MESSAGES, finding_text

COLORS = {"green": "#2F7D5B", "yellow": "#B7791F", "red": "#B3382C"}
LEVEL_SEV = {"Green": "green", "Yellow": "yellow", "Red": "red"}

# Simple stroke icons (24x24). Drawn for ZameenX, rendered with currentColor.
ICONS = {
    "owner": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-8 8-8s8 3.6 8 8"/>',
    "litigation": '<path d="M12 3v18M6 21h12M5 7h14"/><path d="M5 7l-3 7a3.5 3.5 0 0 0 6 0zM19 7l-3 7a3.5 3.5 0 0 0 6 0z"/>',
    "mutation": '<path d="M6 3h8l5 5v13H6z"/><path d="M14 3v5h5M9 14l2 2 4-4"/>',
    "mortgage": '<path d="M3 10l9-6 9 6M5 10v8M9 10v8M15 10v8M19 10v8M3 21h18"/>',
    "area": '<path d="M3 17L17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/>',
    "heirs": '<circle cx="9" cy="8" r="3.5"/><path d="M2 20c0-3.9 3.1-7 7-7s7 3.1 7 7"/><circle cx="17" cy="9" r="2.8"/><path d="M17 14c2.8 0 5 2.2 5 5"/>',
    "record": '<circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5M8.5 11h5"/>',
    "pin": '<path d="M12 21s7-6.2 7-11a7 7 0 0 0-14 0c0 4.8 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "shield": '<path d="M12 3l8 3v6c0 4.5-3.2 8-8 9-4.8-1-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5"/>',
    "upload": '<path d="M12 16V4M7 9l5-5 5 5M4 20h16"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "check": '<path d="M5 12l5 5 9-10"/>',
    "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    "file": '<path d="M6 3h8l5 5v13H6z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
    "route": '<circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="6" r="2.5"/><path d="M8.5 18H15a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h6.5"/>',
}


def icon(name, size=22):
    return (f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&family=Source+Serif+4:wght@600;700&family=Noto+Sans+Devanagari:wght@400;600;700&family=Noto+Serif+Devanagari:wght@600;700&display=swap');
:root{--navy:#0B1F3A;--navy2:#14305A;--forest:#1F5A43;--forest2:#2F7D5B;--ivory:#FAF6EC;--ivory2:#F2ECDB;
--gold:#B8923A;--gold2:#D9BE78;--amber:#B7791F;--red:#B3382C;--ink:#1B2433;--muted:#5E6676;--line:#E7E0CC;--card:#FFFFFF;
--shadow:0 1px 2px rgba(11,31,58,.05),0 8px 24px rgba(11,31,58,.06);--serif:'Source Serif 4','Noto Serif Devanagari',Georgia,serif;}
html,body,.stApp,.stMarkdown,button,input,textarea,select{font-family:'Source Sans 3','Noto Sans Devanagari',system-ui,sans-serif;}
.stApp{background:var(--ivory);color:var(--ink);}
header[data-testid="stHeader"]{background:transparent;}
.block-container{max-width:1180px;padding-top:1.6rem;padding-bottom:3rem;}
h1,h2,h3,h4{font-family:var(--serif)!important;color:var(--navy);letter-spacing:-0.01em;}
h1{font-size:2.15rem!important;font-weight:700!important;line-height:1.15!important;}
h2{font-size:1.5rem!important;font-weight:700!important;} h3{font-size:1.2rem!important;font-weight:600!important;}
p,li{line-height:1.6;}
a{color:var(--forest);}
/* ---------- sidebar ---------- */
section[data-testid="stSidebar"]{background:var(--navy);border-right:0;}
section[data-testid="stSidebar"] [data-testid="stSidebarContent"]{background:var(--navy);}
section[data-testid="stSidebar"] label,section[data-testid="stSidebar"] p,section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] div{color:#D5DDEA;}
[data-testid="stSidebarNavLink"]{border-radius:10px;margin:2px 0;padding:.55rem .8rem;transition:background .15s;}
[data-testid="stSidebarNavLink"]:hover{background:rgba(255,255,255,.07);}
[data-testid="stSidebarNavLink"][aria-current="page"]{background:rgba(184,146,58,.18);box-shadow:inset 3px 0 0 var(--gold);}
[data-testid="stSidebarNavLink"][aria-current="page"] span{color:#fff;font-weight:700;}
.zx-side{border:1px solid rgba(255,255,255,.12);border-radius:14px;padding:.9rem 1rem;margin-top:.6rem;background:rgba(255,255,255,.04);}
.zx-side b{color:#fff!important;font-family:var(--serif);}
.zx-side small{display:block;font-size:.84rem;line-height:1.45;margin-top:.25rem;color:#B9C5D8!important;}
.zx-side .zx-chip-d{display:inline-block;font-size:.72rem;font-weight:700;letter-spacing:.04em;color:var(--navy)!important;background:var(--gold2);border-radius:99px;padding:.1rem .55rem;margin-bottom:.45rem;}
section[data-testid="stSidebar"] .stButton>button{padding:.4rem .5rem;border-radius:10px;}
section[data-testid="stSidebar"] .stButton>button[data-testid^="stBaseButton-secondary"]{background:transparent;border:1px solid rgba(255,255,255,.28);}
section[data-testid="stSidebar"] .stButton>button[data-testid^="stBaseButton-secondary"] p{color:#D5DDEA;}
section[data-testid="stSidebar"] .stButton>button[data-testid^="stBaseButton-primary"]{background:var(--gold);border-color:var(--gold);}
section[data-testid="stSidebar"] .stButton>button[data-testid^="stBaseButton-primary"] p{color:var(--navy)!important;font-weight:700;}
.zx-side-label{font-size:.82rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;margin:1.2rem 0 .4rem;color:#9FB0C8!important;}
/* ---------- page heading ---------- */
.zx-pagehead{display:flex;gap:1rem;align-items:center;margin:.1rem 0 1.4rem;}
.zx-pagehead h1{margin:0!important;}
.zx-pagehead p{margin:.3rem 0 0;color:var(--muted);font-size:1.05rem;max-width:64ch;}
.zx-tile{width:50px;height:50px;border-radius:14px;background:var(--navy);color:var(--gold2);display:grid;place-items:center;flex:none;box-shadow:var(--shadow);}
.zx-sec{margin:2.6rem 0 1.1rem;}
.zx-sec h2{margin:0!important;position:relative;padding-left:.9rem;}
.zx-sec h2::before{content:"";position:absolute;left:0;top:.18em;bottom:.18em;width:4px;border-radius:2px;background:var(--gold);}
.zx-sec p{margin:.35rem 0 0 .9rem;color:var(--muted);max-width:70ch;}
.zx-banner{display:flex;gap:.6rem;align-items:flex-start;background:#FFF7E0;border:1px solid #E8D9A8;color:#6B5413;border-radius:12px;padding:.55rem .9rem;font-size:.92rem;margin:0 0 1.2rem;}
.zx-banner svg{flex:none;margin-top:.15rem;}
/* ---------- buttons & inputs ---------- */
.stButton>button,.stFormSubmitButton>button,.stDownloadButton>button{border-radius:11px;font-weight:600;padding:.6rem 1.25rem;border:1px solid var(--navy);transition:background .15s,box-shadow .15s,transform .15s;}
.stButton>button[data-testid^="stBaseButton-primary"],.stFormSubmitButton>button[data-testid^="stBaseButton-primary"],.stDownloadButton>button[data-testid^="stBaseButton-primary"]{background:var(--navy);color:#fff;}
.stButton>button[data-testid^="stBaseButton-primary"]:hover,.stFormSubmitButton>button[data-testid^="stBaseButton-primary"]:hover,.stDownloadButton>button[data-testid^="stBaseButton-primary"]:hover{background:var(--navy2);color:#fff;box-shadow:0 4px 14px rgba(11,31,58,.25);}
.stButton>button[data-testid^="stBaseButton-secondary"]{background:#fff;color:var(--navy);}
.stButton>button[data-testid^="stBaseButton-secondary"]:hover{border-color:var(--forest);color:var(--forest);}
.stButton>button:focus-visible,.stDownloadButton>button:focus-visible{outline:3px solid var(--gold);outline-offset:2px;}
[data-baseweb="input"],[data-baseweb="select"]>div,[data-baseweb="base-input"]{border-radius:10px!important;}
div[data-testid="stForm"]{background:#fff;border:1px solid var(--line);border-radius:18px;padding:1.4rem;box-shadow:var(--shadow);}
[data-testid="stExpander"]{background:#fff;border:1px solid var(--line)!important;border-radius:14px;}
[data-testid="stDataFrame"]{border:1px solid var(--line);border-radius:12px;overflow:hidden;}
/* ---------- hero ---------- */
.st-key-hero{position:relative;border-radius:22px;padding:2.6rem 2.4rem 2.2rem;margin-bottom:1.6rem;overflow:hidden;
background-color:var(--navy);border-bottom:4px solid var(--gold);
background-image:radial-gradient(560px 280px at 88% -10%,rgba(184,146,58,.28),transparent 70%),
linear-gradient(rgba(255,255,255,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px);
background-size:auto,38px 38px,38px 38px;}
.st-key-hero h1,.st-key-hero p,.st-key-hero span{color:#fff;}
.st-key-hero h1{font-size:2.55rem!important;max-width:17ch;margin:.7rem 0 .8rem!important;}
.st-key-hero p.zx-lead{color:#D5DDEA;font-size:1.12rem;max-width:46ch;margin:0 0 1.3rem;}
.zx-pill{display:inline-flex;align-items:center;gap:.45rem;border:1px solid rgba(217,190,120,.6);color:var(--gold2)!important;border-radius:99px;padding:.2rem .8rem;font-size:.82rem;font-weight:700;}
.zx-pill i{width:.45rem;height:.45rem;border-radius:50%;background:var(--gold2);display:inline-block;}
.zx-trust{display:flex;flex-wrap:wrap;gap:.5rem 1.3rem;margin-top:1.3rem;font-size:.92rem;}
.zx-trust span{display:inline-flex;align-items:center;gap:.4rem;color:#C8D2E2!important;}
.zx-trust svg{color:var(--gold2);}
.st-key-hero .stButton>button[data-testid^="stBaseButton-primary"]{background:var(--gold);border-color:var(--gold);color:var(--navy);}
.st-key-hero .stButton>button[data-testid^="stBaseButton-primary"] p{color:var(--navy);font-weight:700;}
.st-key-hero .stButton>button[data-testid^="stBaseButton-primary"]:hover{background:var(--gold2);}
.st-key-hero .stButton>button[data-testid^="stBaseButton-secondary"]{background:transparent;border-color:#8FA2BF;}
.st-key-hero .stButton>button[data-testid^="stBaseButton-secondary"] p{color:#fff;}
.st-key-hero .stButton>button[data-testid^="stBaseButton-secondary"]:hover{border-color:#fff;background:rgba(255,255,255,.08);}
.zx-scan{background:#fff;border-radius:18px;padding:1.1rem 1.2rem;box-shadow:0 18px 40px rgba(0,0,0,.28);}
.zx-scan,.zx-scan span,.zx-scan p,.zx-scan div{color:var(--ink);}
.zx-scan-head{display:flex;justify-content:space-between;align-items:center;gap:.6rem;margin-bottom:.7rem;}
.zx-scan-head b{font-family:var(--serif);color:var(--navy);font-size:1.05rem;}
.zx-scan-head small{display:block;color:var(--muted);font-size:.8rem;}
.zx-tag{font-size:.72rem;font-weight:700;border-radius:99px;padding:.15rem .6rem;background:#FFF1CC;color:#7A5A0A!important;white-space:nowrap;}
.zx-scan-body{display:grid;grid-template-columns:118px 1fr;gap:.9rem;align-items:center;}
.zx-ring-sm svg{width:118px;height:118px;}
.zx-row{display:flex;align-items:center;gap:.55rem;padding:.3rem 0;border-top:1px solid var(--line);font-size:.9rem;}
.zx-row:first-child{border-top:0;}
.zx-dot{width:.62rem;height:.62rem;border-radius:50%;flex:none;display:inline-block;}
.zx-row .zx-st{margin-left:auto;font-weight:700;font-size:.8rem;}
/* ---------- cards ---------- */
.zx-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:1rem;}
.zx-grid.g4{grid-template-columns:repeat(auto-fit,minmax(200px,1fr));}
.zx-card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:1.15rem 1.25rem;box-shadow:var(--shadow);}
.zx-card h4{margin:0 0 .35rem;font-size:1.05rem;}
.zx-card p{margin:.2rem 0;font-size:.95rem;}
.zx-card p.zx-muted,.zx-muted{color:var(--muted);font-size:.9rem;}
.zx-ico{width:44px;height:44px;border-radius:13px;background:#E7F0EA;color:var(--forest);display:grid;place-items:center;margin-bottom:.75rem;}
.zx-ico.gold{background:#F6EBCB;color:#8A6A1B;}.zx-ico.navy{background:#E3E9F3;color:var(--navy);}
.zx-check{border-left:5px solid var(--line);}
.zx-check.green{border-left-color:var(--forest2);}.zx-check.yellow{border-left-color:var(--amber);}.zx-check.red{border-left-color:var(--red);}
.zx-check-top{display:flex;align-items:center;gap:.7rem;margin-bottom:.45rem;}
.zx-check-top .zx-ico{margin:0;width:38px;height:38px;border-radius:11px;flex:none;}
.zx-check-top h4{margin:0;flex:1;}
.zx-badge{display:inline-block;font-size:.76rem;font-weight:700;padding:.14rem .62rem;border-radius:99px;color:#fff;white-space:nowrap;}
.zx-badge.green{background:var(--forest2);}.zx-badge.yellow{background:var(--amber);}.zx-badge.red{background:var(--red);}
.zx-kpi{display:flex;gap:.9rem;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:1rem 1.15rem;box-shadow:var(--shadow);}
.zx-kpi .zx-ico{margin:0;flex:none;}
.zx-kpi b{display:block;font-family:var(--serif);font-size:1.85rem;line-height:1.05;color:var(--navy);}
.zx-kpi span{color:var(--muted);font-size:.9rem;}
.zx-steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1rem;counter-reset:s;}
.zx-step{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:1.2rem 1.25rem;box-shadow:var(--shadow);position:relative;border-top:4px solid var(--gold);}
.zx-step .n{width:34px;height:34px;border-radius:50%;background:var(--navy);color:var(--gold2);display:grid;place-items:center;font-family:var(--serif);font-weight:700;margin-bottom:.7rem;}
.zx-step h4{margin:0 0 .25rem;}
.zx-list{list-style:none;margin:0;padding:0;}
.zx-list li{position:relative;padding:.45rem 0 .45rem 1.9rem;border-top:1px solid var(--line);}
.zx-list li:first-child{border-top:0;}
.zx-list li::before{content:"";position:absolute;left:0;top:.62rem;width:1.05rem;height:1.05rem;border-radius:5px;border:2px solid var(--forest2);background:#E7F0EA;}
.zx-list li::after{content:"";position:absolute;left:.34rem;top:.78rem;width:.3rem;height:.55rem;border:solid var(--forest);border-width:0 2px 2px 0;transform:rotate(45deg) scale(.9);}
.zx-list.plain li::before,.zx-list.plain li::after{display:none;}.zx-list.plain li{padding-left:0;}
/* ---------- score ring ---------- */
.zx-score{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:1.3rem 1.1rem;text-align:center;box-shadow:var(--shadow);}
.zx-score svg{width:156px;height:156px;}
.zx-level{font-weight:700;font-size:1.2rem;margin:.3rem 0 .3rem;font-family:var(--serif);}
.zx-level.green{color:var(--forest2);}.zx-level.yellow{color:var(--amber);}.zx-level.red{color:var(--red);}
.zx-score p{color:var(--muted);font-size:.93rem;margin:0;}
/* ---------- report sheet & containers ---------- */
.st-key-sheet,.st-key-filters,.st-key-panel,.st-key-mapcard,[class*="st-key-chartcard"]{background:#fff;border:1px solid var(--line);border-radius:18px;box-shadow:var(--shadow);padding:1.2rem 1.4rem 1.3rem;}
.st-key-sheet{padding-top:0;overflow:hidden;}
.zx-sheet-head{margin:0 -1.4rem 1.1rem;background:var(--navy);color:#fff;padding:1.05rem 1.4rem;border-bottom:3px solid var(--gold);display:flex;justify-content:space-between;align-items:center;gap:.8rem;flex-wrap:wrap;}
.zx-sheet-head b{font-family:var(--serif);font-size:1.2rem;color:#fff;}
.zx-sheet-head small{display:block;color:#B9C5D8;font-size:.86rem;}
.zx-meta{display:flex;gap:.5rem;flex-wrap:wrap;}
.zx-meta span{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.18);color:#fff;border-radius:99px;padding:.18rem .75rem;font-size:.84rem;}
.zx-recordhead{display:flex;justify-content:space-between;align-items:center;gap:.8rem;flex-wrap:wrap;margin:.4rem 0 .9rem;}
.zx-recordhead h3{margin:0;}
.st-key-cta_band{border-radius:22px;padding:2rem 2.2rem;margin-top:2.6rem;background:var(--forest);
background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:34px 34px;border-bottom:4px solid var(--gold);}
.st-key-cta_band h3,.st-key-cta_band p{color:#fff!important;}
.st-key-cta_band h3{font-size:1.55rem!important;margin:0 0 .3rem;}
.st-key-cta_band .stButton>button{background:var(--gold);border-color:var(--gold);}
.st-key-cta_band .stButton>button p{color:var(--navy);font-weight:700;}
.zx-footer{margin-top:3rem;background:var(--navy);color:#C8D2E2;border-radius:18px;padding:1.7rem 1.9rem;font-size:.9rem;border-top:4px solid var(--gold);}
.zx-footer b{color:#fff;font-family:var(--serif);font-size:1.2rem;}
.zx-footer a{color:var(--gold2);}
.zx-footer p{margin:.4rem 0;color:#C8D2E2;max-width:92ch;}
@media (max-width:640px){
.st-key-hero{padding:1.5rem 1.1rem;}.st-key-hero h1{font-size:1.85rem!important;}h1{font-size:1.7rem!important;}
.zx-scan-body{grid-template-columns:1fr;justify-items:center;}.zx-scan-body>div:last-child{width:100%;}
.st-key-cta_band{padding:1.4rem 1.1rem;}.zx-kpi b{font-size:1.5rem;}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;}}
</style>
"""


def inject_css():
    st.markdown(CSS, unsafe_allow_html=True)


def html(markup):
    """Render HTML inside Streamlit's markdown (strips indentation so it is not read as a code block)."""
    st.markdown("".join(line.strip() for line in markup.splitlines()), unsafe_allow_html=True)


def esc(value):
    return _html.escape(str(value))


def page_title(title, subtitle="", icon_name=None):
    tile = f'<div class="zx-tile">{icon(icon_name, 26)}</div>' if icon_name else ""
    sub = f"<p>{esc(subtitle)}</p>" if subtitle else ""
    html(f'<div class="zx-pagehead">{tile}<div><h1>{esc(title)}</h1>{sub}</div></div>')


def section(title, subtitle=""):
    sub = f"<p>{esc(subtitle)}</p>" if subtitle else ""
    html(f'<div class="zx-sec"><h2>{esc(title)}</h2>{sub}</div>')


def demo_banner():
    html(f'<div class="zx-banner" role="note">{icon("shield", 18)}<span>{esc(t("demo_banner"))}</span></div>')


def kpi(value, label, icon_name="chart", tone=""):
    return (f'<div class="zx-kpi"><div class="zx-ico {tone}">{icon(icon_name)}</div>'
            f'<div><b>{esc(value)}</b><span>{esc(label)}</span></div></div>')


def kpi_row(items):
    html('<div class="zx-grid g4">' + "".join(kpi(*i) for i in items) + "</div>")


def feature_card(icon_name, title, body, tone=""):
    return (f'<div class="zx-card"><div class="zx-ico {tone}">{icon(icon_name)}</div>'
            f'<h4>{esc(title)}</h4><p class="zx-muted">{esc(body)}</p></div>')


def score_ring(score, level, lang, compact=False):
    sev = LEVEL_SEV[level]
    circ = 2 * 3.14159 * 52
    dash = circ * score / 100
    risk_word = t(f"risk_{MESSAGES['en']['level'][level]}")
    ring = (f'<svg viewBox="0 0 120 120" role="img" aria-label="{esc(t("score_label"))} {score}/100, {esc(risk_word)}">'
            f'<circle cx="60" cy="60" r="52" fill="none" stroke="#EEE8D6" stroke-width="10"/>'
            f'<circle cx="60" cy="60" r="52" fill="none" stroke="{COLORS[sev]}" stroke-width="10" stroke-linecap="round" '
            f'stroke-dasharray="{dash:.1f} {circ:.1f}" transform="rotate(-90 60 60)"/>'
            f'<text x="60" y="64" text-anchor="middle" font-size="32" font-weight="700" fill="#0B1F3A" font-family="Source Serif 4, serif">{score}</text>'
            f'<text x="60" y="82" text-anchor="middle" font-size="10" fill="#5E6676">{esc(t("score_of"))}</text></svg>')
    if compact:
        return f'<div class="zx-ring-sm">{ring}</div>'
    html(f'<div class="zx-score">{ring}<div class="zx-level {sev}">{esc(risk_word)}</div><p>{esc(t("sum_" + level))}</p></div>')


def check_cards(checks, lang):
    cards = []
    for c in checks:
        sev = c["severity"]
        tone = {"green": "", "yellow": "gold", "red": "gold"}[sev]
        cards.append(
            f'<div class="zx-card zx-check {sev}"><div class="zx-check-top">'
            f'<div class="zx-ico {tone}">{icon(c["param"], 20)}</div><h4>{esc(MESSAGES[lang]["param"][c["param"]])}</h4>'
            f'<span class="zx-badge {sev}">{esc(MESSAGES[lang]["sev"][sev])}</span></div>'
            f'<p>{esc(finding_text(lang, c))}</p><p class="zx-muted">{esc(MESSAGES[lang]["explain"][c["param"]])}</p></div>')
    html('<div class="zx-grid">' + "".join(cards) + "</div>")


def footer():
    contact = ""
    if config.CONTACT_EMAIL:
        contact = f'<p>{esc(t("footer_contact"))}: <a href="mailto:{esc(config.CONTACT_EMAIL)}">{esc(config.CONTACT_EMAIL)}</a></p>'
    line = t("footer_line", team=config.TEAM, event=config.EVENT)
    html(f'<div class="zx-footer"><b>ZameenX</b><p>{esc(t("tagline"))}</p><p>{esc(t("footer_disc"))}</p>{contact}<p>{esc(line)}</p></div>')
