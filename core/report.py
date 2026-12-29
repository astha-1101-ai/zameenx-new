"""Builds the downloadable PDF risk report (always in English). Uses ReportLab. No Streamlit code."""
import io
import uuid
from datetime import datetime, timedelta, timezone
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle)

from core.messages import MESSAGES

NAVY, GOLD = colors.HexColor("#0B1F3A"), colors.HexColor("#B8923A")
SEV_COLOR = {"green": colors.HexColor("#2F7D5B"), "yellow": colors.HexColor("#B7791F"), "red": colors.HexColor("#B3382C")}
SEV_TINT = {"green": colors.HexColor("#EAF4EE"), "yellow": colors.HexColor("#FBF1DD"), "red": colors.HexColor("#F8E5E2")}
IST = timezone(timedelta(hours=5, minutes=30))
DISCLAIMER = ("This report is an informational assessment based on fictional demo data. It is not a government "
              "certificate, a legal opinion or a verification of legal title. ZameenX is not connected to any "
              "government database. Before buying land, consult a qualified property lawyer and confirm the records "
              "with the local revenue (tehsil) office.")

_base = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=_base["BodyText"], fontName="Helvetica", fontSize=9.5, leading=13.5, alignment=TA_LEFT)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=8.2, leading=11, textColor=colors.HexColor("#5B6575"))
H2 = ParagraphStyle("h2", parent=BODY, fontName="Helvetica-Bold", fontSize=12.5, leading=16, textColor=NAVY, spaceBefore=12, spaceAfter=5)
CELL = ParagraphStyle("cell", parent=BODY, fontSize=9, leading=12)
CELLB = ParagraphStyle("cellb", parent=CELL, fontName="Helvetica-Bold")


def _p(text, style=BODY):
    return Paragraph(escape(str(text)), style)


def _kv_table(rows, width):
    data = [[_p(k, CELLB), _p(v, CELL)] for k, v in rows]
    tbl = Table(data, colWidths=[width * 0.34, width * 0.66])
    tbl.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -1), 0.4, colors.HexColor("#E3E7ED")),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return tbl


def _page_chrome(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setFillColor(NAVY)
    canvas.rect(0, h - 22 * mm, w, 22 * mm, stroke=0, fill=1)
    canvas.setFillColor(GOLD)
    canvas.rect(0, h - 23.2 * mm, w, 1.2 * mm, stroke=0, fill=1)
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 17)
    canvas.drawString(18 * mm, h - 14 * mm, "Zameen")
    canvas.setFillColor(GOLD)
    canvas.drawString(18 * mm + canvas.stringWidth("Zameen", "Helvetica-Bold", 17), h - 14 * mm, "X")
    canvas.setFillColor(colors.HexColor("#C8D2E2"))
    canvas.setFont("Helvetica", 8.5)
    canvas.drawRightString(w - 18 * mm, h - 13 * mm, "Land Risk Assessment Report")
    canvas.setStrokeColor(colors.HexColor("#E3E7ED"))
    canvas.line(18 * mm, 14 * mm, w - 18 * mm, 14 * mm)
    canvas.setFillColor(colors.HexColor("#5B6575"))
    canvas.setFont("Helvetica", 7.5)
    canvas.drawString(18 * mm, 9.5 * mm, "ZameenX | Informational assessment on fictional demo data | Not a government certificate")
    canvas.drawRightString(w - 18 * mm, 9.5 * mm, f"Page {doc.page}")
    canvas.restoreState()


def build_pdf(ctx):
    """ctx keys: khasra, seller, claimed_area, heirs_label, record (dict or None), result (from risk.assess)."""
    result, record = ctx["result"], ctx["record"]
    en = MESSAGES["en"]
    now = datetime.now(IST)
    report_id = "ZX-" + now.strftime("%Y%m%d") + "-" + uuid.uuid4().hex[:6].upper()
    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=30 * mm,
                            bottomMargin=20 * mm, title=f"ZameenX risk report - Khasra {ctx['khasra']}", author="ZameenX")
    width = A4[0] - 36 * mm
    story = [Paragraph("Land Risk Assessment", ParagraphStyle("t", parent=H2, fontSize=20, leading=24, spaceBefore=0)),
             _p(f"Report ID {report_id}  |  Generated {now.strftime('%d %B %Y, %H:%M')} IST", SMALL), Spacer(1, 4)]

    banner = Table([[_p("DEMO DATA: this assessment uses fictional sample records, not government records.", CELLB)]], colWidths=[width])
    banner.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#FFF8E6")),
                                ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#E8D9A8")),
                                ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    story += [banner, Paragraph("Search details", H2),
              _kv_table([("Khasra number searched", ctx["khasra"]), ("Seller's name (as entered)", ctx["seller"]),
                         ("Area claimed by seller", f"{ctx['claimed_area']:,} sq ft"),
                         ("Legal heirs consent (as entered)", ctx["heirs_label"])], width)]

    story.append(Paragraph("Property information", H2))
    if record is None:
        story.append(_p("No record was found for this khasra number in the demo data."))
    else:
        story.append(_kv_table([
            ("Khasra number", record["khasra_no"]), ("Recorded owner", record["owner"]),
            ("Village", record["village"]), ("Tehsil / District", f"{record['tehsil']} / {record['district']}"),
            ("Recorded area", f"{int(record['area_sqft']):,} sq ft"), ("Land type", record["land_type"]),
            ("Mutation status", record["mutation_status"]), ("Court case recorded", record["litigation"]),
            ("Mortgage or loan recorded", record["mortgage"]), ("Legal heirs on record", record["heirs"]),
            ("Sample location (fictional)", f"{record['lat']}, {record['lon']}")], width))

    sev = {"Green": "green", "Yellow": "yellow", "Red": "red"}[result["level"]]
    score_box = Table([[Paragraph(f'<font size="26" color="{SEV_COLOR[sev].hexval()}"><b>{result["score"]}</b></font><font size="10"> / 100</font>', BODY),
                        Paragraph(f'<b>{result["level_label"]} risk</b><br/>{escape(_summary(result["level"]))}', BODY)]],
                      colWidths=[width * 0.28, width * 0.72])
    score_box.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), SEV_TINT[sev]), ("BOX", (0, 0), (-1, -1), 0.8, SEV_COLOR[sev]),
                                   ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 9),
                                   ("BOTTOMPADDING", (0, 0), (-1, -1), 9), ("LEFTPADDING", (0, 0), (-1, -1), 12)]))
    story += [Paragraph("Risk score", H2), score_box, Paragraph("The six risk checks", H2)]

    rows = [[_p("Check", CELLB), _p("Result", CELLB), _p("Finding", CELLB)]]
    for c in result["checks"]:
        rows.append([_p(en["param"][c["param"]], CELLB), _p(en["sev"][c["severity"]], CELLB), _p(c["message"], CELL)])
    style = [("BACKGROUND", (0, 0), (-1, 0), NAVY), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white), ("VALIGN", (0, 0), (-1, -1), "TOP"),
             ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#D5DBE4")), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]
    for i, c in enumerate(result["checks"], start=1):
        style += [("BACKGROUND", (1, i), (1, i), SEV_TINT[c["severity"]]), ("TEXTCOLOR", (1, i), (1, i), SEV_COLOR[c["severity"]])]
    white = ParagraphStyle("wh", parent=CELLB, textColor=colors.white)
    rows[0] = [_p("Check", white), _p("Result", white), _p("Finding", white)]
    for i, c in enumerate(result["checks"], start=1):
        rows[i][1] = Paragraph(escape(en["sev"][c["severity"]]), ParagraphStyle(f"s{i}", parent=CELLB, textColor=SEV_COLOR[c["severity"]]))
    tbl = Table(rows, colWidths=[width * 0.24, width * 0.13, width * 0.63], repeatRows=1)
    tbl.setStyle(TableStyle(style))
    story.append(tbl)

    issues = [c for c in result["checks"] if c["severity"] != "green"]
    story.append(Paragraph("Detected issues", H2))
    if issues:
        for c in issues:
            story.append(KeepTogether([
                Paragraph(f'<b>{escape(en["param"][c["param"]])}</b> ({escape(en["sev"][c["severity"]])}): {escape(c["message"])}', BODY),
                _p("Why it matters: " + en["explain"][c["param"]], SMALL), Spacer(1, 4)]))
    else:
        story.append(_p("No issues were detected in the available demo data."))

    story.append(Paragraph("Suggested next steps", H2))
    for i, step in enumerate(result["steps"], 1):
        story.append(_p(f"{i}. {step}"))
    story.append(Paragraph("Documents to ask the seller for", H2))
    story.append(_p("- " + en["docs_base"]))
    for c in issues:
        story.append(_p("- " + en["docs"][c["param"]]))

    disc = Table([[_p("Disclaimer", CELLB)], [_p(DISCLAIMER, CELL)]], colWidths=[width])
    disc.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F1F3F7")), ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#C9D1DD")),
                              ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5), ("LEFTPADDING", (0, 0), (-1, -1), 9)]))
    story += [Spacer(1, 14), KeepTogether([disc])]
    doc.build(story, onFirstPage=_page_chrome, onLaterPages=_page_chrome)
    return buf.getvalue()


def _summary(level):
    return {"Green": "No warning signs in the available data. Still confirm with the tehsil office.",
            "Yellow": "Some issues need to be resolved before you pay anything.",
            "Red": "Do not buy until the red flags are cleared."}[level]
