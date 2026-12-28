"""Turn report.md into module_summary.pdf.

Usage: python make_report.py [date]
"""
import re
import sys
from datetime import date

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Image, KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

styles = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=styles["BodyText"], fontSize=11, leading=15, spaceAfter=7)
HEAD = ParagraphStyle("head", parent=styles["Heading2"], textColor="#0B3C5D", spaceBefore=10, keepWithNext=1)
CELL = ParagraphStyle("cell", parent=BODY, fontSize=9.5, leading=12, spaceAfter=0)
BULLET = ParagraphStyle("bullet", parent=BODY, leftIndent=14, bulletIndent=3)
REF = ParagraphStyle("ref", parent=BODY, leftIndent=22, firstLineIndent=-22)


def inline(text):
    """Convert bold, italic and links to the format reportlab uses."""
    text = text.replace("&", "&amp;")
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\*(.+?)\*", r"<i>\1</i>", text)
    return re.sub(r"(https?://[^\s]*[^\s.,])", r'<link href="\1" color="#0B5CAD">\1</link>', text)


def make_table(lines):
    """Build a table from Markdown table lines."""
    rows = [[c.strip() for c in line.strip("|").split("|")] for line in lines if "---" not in line]
    rows = [[Paragraph(f"<b>{c}</b>" if i == 0 else c, CELL) for c in row] for i, row in enumerate(rows)]
    table = Table(rows, colWidths=[5.2 * cm] + [3.7 * cm] * 3)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E3ECF3")),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, colors.HexColor("#B8C4CE")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    return [KeepTogether([table, Spacer(1, 10)])]


def build(report_date):
    """Read report.md block by block and write the PDF."""
    story, section = [], ""
    for block in open("report.md", encoding="utf-8").read().strip().split("\n\n"):
        # A heading can be followed directly by text
        if block.startswith("# "):
            story.append(Paragraph(block[2:], styles["Title"]))
            story.append(Paragraph(f"Machine Learning Analysis Report<br/>Crispin Busane | {report_date}",
                                   ParagraphStyle("by", parent=BODY, alignment=1, spaceAfter=12)))
            continue
        if block.startswith("## "):
            section, _, block = block[3:].partition("\n")
            story.append(Paragraph(section, HEAD))
        if not block:
            continue
        if block.startswith("|"):
            story += make_table(block.split("\n"))
        elif block.startswith("- "):
            story += [Paragraph(inline(item[2:]), BULLET, bulletText="\u2022") for item in block.split("\n")]
        elif block.startswith("!["):
            caption, path = re.match(r"!\[(.+)\]\((.+)\)", block).groups()
            story.append(KeepTogether([Image(path, width=15 * cm, height=7.125 * cm),
                                       Paragraph(f"<i>{caption}</i>", CELL), Spacer(1, 10)]))
        else:
            story.append(Paragraph(inline(block), REF if section == "References" else BODY))

    SimpleDocTemplate("module_summary.pdf", pagesize=A4, title="Grouping US Banks by Type", author="Crispin Busane",
                      leftMargin=2.3 * cm, rightMargin=2.3 * cm, topMargin=2 * cm, bottomMargin=2 * cm).build(story)


if __name__ == "__main__":
    today = date.today()
    build(sys.argv[1] if len(sys.argv) > 1 else f"{today.day} {today:%B %Y}")
