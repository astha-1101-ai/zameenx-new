import hashlib
import io
from datetime import datetime, timedelta, timezone

import streamlit as st
from pypdf import PdfReader
from pypdf.errors import PyPdfError

from core import config
from core.i18n import t
from core.store import get_records
from core.ui import esc, footer, html, icon, page_title, section

IST = timezone(timedelta(hours=5, minutes=30))
MAX_BYTES = config.MAX_UPLOAD_MB * 1024 * 1024
records = get_records()


def inspect_pdf(name, data):
    """Return (info dict, error key). Only reads basic facts; never judges authenticity."""
    if not data:
        return None, "doc_err_empty"
    if len(data) > MAX_BYTES:
        return None, "doc_err_size"
    if not data[:1024].lstrip().startswith(b"%PDF-"):  # real PDFs begin with this marker
        return None, "doc_err_type"
    try:
        reader = PdfReader(io.BytesIO(data))
        encrypted = reader.is_encrypted
        if encrypted:
            return None, "doc_err_read"
        pages = len(reader.pages)
        sample = "".join((reader.pages[i].extract_text() or "") for i in range(min(pages, 3)))
    except (PyPdfError, ValueError, KeyError, OSError, RecursionError):
        return None, "doc_err_read"
    return {"name": name, "bytes": len(data), "pages": pages, "has_text": len(sample.strip()) > 20,
            "encrypted": encrypted, "hash": hashlib.sha256(data).hexdigest()[:16],
            "time": datetime.now(IST).strftime("%d %b %Y, %H:%M IST")}, None


page_title(t("docs_page_title"), t("docs_page_sub"), "upload")
docs = st.session_state.setdefault("documents", [])

left, right = st.columns([1.5, 1], gap="large")
with left.container(key="panel"):
    link_opts = [""] + records["khasra_no"].tolist()
    link = st.selectbox(t("doc_link"), link_opts, key="doc_link",
                        format_func=lambda v: t("doc_link_none") if v == "" else f"{t('c_khasra')} {v}")
    upload = st.file_uploader(t("doc_upload"), type=None, accept_multiple_files=False, key="doc_uploader",
                              help=t("doc_limits", mb=config.MAX_UPLOAD_MB))
    st.caption(t("doc_limits", mb=config.MAX_UPLOAD_MB))
    if upload is not None:
        info, err = inspect_pdf(upload.name, upload.getvalue())
        if err:
            st.error(t(err, mb=config.MAX_UPLOAD_MB))
        else:
            info["khasra"] = link
            if not any(d["hash"] == info["hash"] and d["khasra"] == link for d in docs):
                docs.append(info)
            st.success(t("doc_ok"))
with right:
    def _card(title_key, keys, ic, tone):
        items = "".join(f"<li>{esc(t(k))}</li>" for k in keys)
        return (f'<div class="zx-card" style="margin-bottom:1rem"><div class="zx-ico {tone}">{icon(ic)}</div><h4>{esc(t(title_key))}</h4>'
                f'<ul class="zx-list">{items}</ul></div>')
    html(_card("doc_does_t", ("doc_does1", "doc_does2", "doc_does3"), "file", ""))
    html(_card("doc_not_t", ("doc_not1", "doc_not2", "doc_not3"), "shield", "gold").replace('class="zx-list"', 'class="zx-list plain"'))

html(f'<div class="zx-banner" role="note">{icon("shield", 18)}<span>{esc(t("doc_notice"))}</span></div>')

section(t("doc_list"))
if not docs:
    st.info(t("doc_none"))
else:
    for d in reversed(docs):
        size = f"{d['bytes'] / 1024:,.0f} KB" if d["bytes"] < 1024 * 1024 else f"{d['bytes'] / 1048576:.1f} MB"
        rows = [(t("doc_size"), size), (t("doc_pages"), d["pages"]),
                (t("doc_text"), t("doc_text_yes") if d["has_text"] else t("doc_text_no")),
                (t("doc_enc"), t("v_No")), (t("doc_time"), d["time"]), (t("doc_hash"), d["hash"]),
                (t("doc_khasra"), d["khasra"] or t("doc_link_none"))]
        cells = "".join(f'<div><p class="zx-muted" style="margin:0">{esc(k)}</p><p style="margin:0"><b>{esc(v)}</b></p></div>' for k, v in rows)
        html(f'<div class="zx-card" style="margin-bottom:1rem"><div class="zx-check-top"><div class="zx-ico navy">{icon("file", 20)}</div>'
             f'<h4>{esc(d["name"])}</h4><span class="zx-badge yellow">{esc(t("doc_status_v"))}</span></div>'
             f'<div class="zx-grid g4" style="gap:.8rem">{cells}</div></div>')
    if st.button(t("doc_clear")):
        st.session_state["documents"] = []
        st.rerun()
st.caption(t("doc_session"))

section(t("doc_future_t"))
html('<div class="zx-steps">' + "".join(
    f'<div class="zx-step" style="border-top-color:var(--line)"><div class="n" style="background:var(--ivory2);color:var(--muted)">{i}</div>'
    f'<p>{esc(t(k))}</p></div>' for i, k in enumerate(("doc_f1", "doc_f2", "doc_f3"), 1)) + "</div>")
footer()
