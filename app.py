"""ZameenX entry point: page setup, branded sidebar navigation and language switch."""
import streamlit as st

from core.data import dataset_stats
from core.i18n import LANGS, lang, t
from core.store import get_records
from core.ui import demo_banner, esc, html, inject_css

st.set_page_config(page_title="ZameenX", page_icon="assets/favicon.png", layout="wide",
                   initial_sidebar_state="auto")
st.logo("assets/logo_light.svg", size="large", icon_image="assets/favicon.png")
inject_css()

pages = [
    st.Page("views/home.py", title=t("nav_home"), icon=":material/home:", default=True),
    st.Page("views/check.py", title=t("nav_check"), icon=":material/fact_check:", url_path="check"),
    st.Page("views/search.py", title=t("nav_search"), icon=":material/search:", url_path="search"),
    st.Page("views/dashboard.py", title=t("nav_dash"), icon=":material/insights:", url_path="insights"),
    st.Page("views/map.py", title=t("nav_map"), icon=":material/map:", url_path="map"),
    st.Page("views/documents.py", title=t("nav_docs"), icon=":material/upload_file:", url_path="documents"),
    st.Page("views/about.py", title=t("nav_about"), icon=":material/menu_book:", url_path="method"),
]
navigation = st.navigation(pages)

def _set_lang(code):
    st.session_state["lang"] = code


stats = dataset_stats(get_records())
with st.sidebar:
    html(f'<div class="zx-side-label">{esc(t("lang_label"))}</div>')
    for col, code in zip(st.columns(len(LANGS)), LANGS):
        col.button(LANGS[code], key=f"lang_{code}", type="primary" if lang() == code else "secondary",
                   on_click=_set_lang, args=(code,), width="stretch")
    html(f'<div class="zx-side"><span class="zx-chip-d">{esc(t("side_tag"))}</span><br><b>{esc(t("side_t"))}</b>'
         f'<small>{esc(t("side_d", n=stats["records"], d=stats["districts"]))}</small></div>')

demo_banner()
navigation.run()
