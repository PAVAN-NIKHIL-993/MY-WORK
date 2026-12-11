#!/usr/bin/env python3
"""Build HTML / DOCX / XLSX / PDF deliverables from project_report.md.

Usage:  python3 build_formats.py
Input:  project_report.md  (same directory)
Output: project_report.{html,docx,xlsx,pdf}
"""
from __future__ import annotations

import datetime
import html as html_mod
import math
import re
import shutil
import sys
from pathlib import Path

import markdown
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

BASE = Path(__file__).resolve().parent
REPO = BASE.parents[1]
MD_PATH = BASE / "project_report.md"
HTML_PATH = BASE / "project_report.html"
DOCX_PATH = BASE / "project_report.docx"
XLSX_PATH = BASE / "project_report.xlsx"
PDF_PATH = BASE / "project_report.pdf"

FONT_DIR = REPO / ".pdf-fonts"
FONT_SOURCES = {
    "DejaVuSans.ttf": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "DejaVuSans-Bold.ttf": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "DejaVuSansMono.ttf": "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    "DejaVuSansMono-Bold.ttf": "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
}

# ---------------------------------------------------------------------------
# Shared CSS (works both in browsers and in xhtml2pdf)
# ---------------------------------------------------------------------------
CSS = """
@font-face { font-family: 'DejaVu'; src: url('%s/DejaVuSans.ttf'); }
@font-face { font-family: 'DejaVu'; font-weight: bold; src: url('%s/DejaVuSans-Bold.ttf'); }
@font-face { font-family: 'DejaVuMono'; src: url('%s/DejaVuSansMono.ttf'); }
@font-face { font-family: 'DejaVuMono'; font-weight: bold; src: url('%s/DejaVuSansMono-Bold.ttf'); }

@page { size: A4; margin: 1.4cm 1.3cm 1.5cm 1.3cm; }

body {
  font-family: 'DejaVu', 'Segoe UI', Arial, sans-serif;
  font-size: 9.5pt; line-height: 1.45; color: #1c1c1c;
  max-width: 19cm; margin: 0 auto; padding: 18px;
}
h1 { font-size: 19pt; color: #123a6b; line-height: 1.25; margin: 0 0 8px 0;
     border-bottom: 2.5px solid #123a6b; padding-bottom: 8px; }
h2 { font-size: 13.5pt; color: #14508f; margin: 20px 0 8px 0;
     border-bottom: 1px solid #c5d6ea; padding-bottom: 4px; page-break-after: avoid; }
h3 { font-size: 11pt; color: #1c5e9e; margin: 14px 0 6px 0; page-break-after: avoid; }
p  { margin: 5px 0; text-align: justify; }
ul, ol { margin: 5px 0 8px 0; padding-left: 22px; }
li { margin: 2px 0; }
strong { color: #0f2f57; }
code { font-family: 'DejaVuMono', 'Courier New', monospace; font-size: 8.5pt;
       background: #eef1f5; padding: 0 2px; }
pre { font-family: 'DejaVuMono', 'Courier New', monospace; font-size: 7.6pt;
      background: #f4f6f8; border: 0.7px solid #d4dbe4; border-left: 3px solid #14508f;
      padding: 7px 8px; white-space: pre-wrap; word-wrap: break-word;
      page-break-inside: avoid; line-height: 1.3; }
pre code { background: none; padding: 0; font-size: 7.6pt; }
table { border-collapse: collapse; width: 100%%; margin: 8px 0 12px 0;
        font-size: 8.3pt; page-break-inside: avoid; }
th { background: #dce7f4; color: #0f2f57; border: 0.7px solid #8fa8c4;
     padding: 4px 6px; text-align: left; }
td { border: 0.7px solid #aebfd4; padding: 3.6px 6px; vertical-align: top; }
tr:nth-child(even) td { background: #f6f9fc; }
blockquote { margin: 8px 0; padding: 6px 10px; background: #fff8e6;
             border-left: 3px solid #e0a800; color: #4a3c10; }
hr { border: none; border-top: 1px solid #ccd6e2; margin: 16px 0; }
a { color: #14508f; }
""" % (FONT_DIR, FONT_DIR, FONT_DIR, FONT_DIR)

TOC_CSS_PRINT = ""


# ---------------------------------------------------------------------------
# Markdown block parser (for DOCX / XLSX)
# ---------------------------------------------------------------------------
def parse_blocks(md_text: str):
    """Yield typed blocks from markdown text."""
    lines = md_text.splitlines()
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # horizontal rule
        if re.fullmatch(r"-{3,}", stripped):
            yield ("hr", None)
            i += 1
            continue

        # fenced code
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            i += 1
            buf = []
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1  # closing fence
            yield ("code", lang, "\n".join(buf))
            continue

        # headings
        m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if m:
            yield (f"h{len(m.group(1))}", m.group(2).strip())
            i += 1
            continue

        # blockquote (consecutive > lines)
        if stripped.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip())
                i += 1
            yield ("quote", " ".join(b for b in buf if b))
            continue

        # table (consecutive | lines)
        if stripped.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(cells)
                i += 1
            # drop separator row(s) like |---|---|
            rows = [r for r in rows if not all(re.fullmatch(r":?-{2,}:?", c or "-") for c in r)]
            if rows:
                yield ("table", rows)
            continue

        # unordered list
        if re.match(r"^[-*]\s+", stripped):
            items = []
            while i < n and re.match(r"^[-*]\s+", lines[i].strip()):
                items.append(re.sub(r"^[-*]\s+", "", lines[i].strip()))
                i += 1
            yield ("ul", items)
            continue

        # ordered list
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i].strip()))
                i += 1
            yield ("ol", items)
            continue

        # paragraph (consecutive plain lines)
        buf = [stripped]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (not nxt or nxt.startswith(("#", "|", "```", ">"))
                    or re.match(r"^[-*]\s+", nxt) or re.match(r"^\d+\.\s+", nxt)
                    or re.fullmatch(r"-{3,}", nxt)):
                break
            buf.append(nxt)
            i += 1
        yield ("p", " ".join(buf))


INLINE_RE = re.compile(r"(\*\*.+?\*\*|`[^`]+`)")


def inline_runs(paragraph, text: str, base_size=10.5, base_bold=False,
                mono_size=None, color=None):
    """Add runs to a docx paragraph handling **bold** and `code`."""
    for part in INLINE_RE.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            run = paragraph.add_run(part[2:-2])
            run.bold = True
        elif part.startswith("`") and part.endswith("`") and len(part) > 2:
            run = paragraph.add_run(part[1:-1])
            run.font.name = "Consolas"
            run.font.size = Pt(mono_size or (base_size - 1))
            run.font.color.rgb = RGBColor(0x8A, 0x1F, 0x1F)
        else:
            run = paragraph.add_run(part)
            run.bold = base_bold
        run.font.size = run.font.size or Pt(base_size)
        if color is not None and run.font.color.rgb is None:
            run.font.color.rgb = color
        if not part.startswith("`"):
            run.font.name = run.font.name or "Calibri"


def shade_paragraph(paragraph, fill="F2F4F7"):
    pPr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    pPr.append(shd)


# ---------------------------------------------------------------------------
# HTML
# ---------------------------------------------------------------------------
def build_html(md_text: str) -> str:
    body = markdown.markdown(
        md_text,
        extensions=["tables", "fenced_code", "sane_lists"],
        output_format="html5",
    )
    m = re.search(r"<h1>(.*?)</h1>", body, re.S)
    title = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else "Project Report"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html_mod.escape(title)}</title>
<style>{CSS}</style>
</head>
<body>
{body}
</body>
</html>
"""


# ---------------------------------------------------------------------------
# DOCX
# ---------------------------------------------------------------------------
def build_docx(md_text: str, out: Path):
    doc = Document()

    # page setup: A4
    for section in doc.sections:
        section.orientation = WD_ORIENT.PORTRAIT
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.left_margin = Cm(2.0)
        section.right_margin = Cm(2.0)
        section.top_margin = Cm(1.8)
        section.bottom_margin = Cm(1.8)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.paragraph_format.space_after = Pt(5)
    normal.paragraph_format.line_spacing = 1.12

    for level, size, color in ((1, 22, 0x123A6B), (2, 15, 0x14508F), (3, 12.5, 0x1C5E9E)):
        st = doc.styles[f"Heading {level}"]
        st.font.name = "Calibri"
        st.font.size = Pt(size)
        st.font.color.rgb = RGBColor((color >> 16) & 255, (color >> 8) & 255, color & 255)

    for kind, *payload in parse_blocks(md_text):
        if kind in ("h1", "h2", "h3"):
            lvl = int(kind[1])
            doc.add_heading(payload[0], level=min(lvl, 3))
        elif kind == "hr":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(4)
            pPr = p._p.get_or_add_pPr()
            pbdr = OxmlElement("w:pBdr")
            bottom = OxmlElement("w:bottom")
            bottom.set(qn("w:val"), "single")
            bottom.set(qn("w:sz"), "6")
            bottom.set(qn("w:color"), "C5D6EA")
            pbdr.append(bottom)
            pPr.append(pbdr)
        elif kind == "p":
            p = doc.add_paragraph()
            inline_runs(p, payload[0])
        elif kind == "quote":
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.6)
            inline_runs(p, payload[0])
            for r in p.runs:
                r.italic = True
                r.font.color.rgb = RGBColor(0x4A, 0x3C, 0x10)
            shade_paragraph(p, "FFF8E6")
        elif kind == "ul":
            for item in payload[0]:
                p = doc.add_paragraph(style="List Bullet")
                inline_runs(p, item)
        elif kind == "ol":
            for item in payload[0]:
                p = doc.add_paragraph(style="List Number")
                inline_runs(p, item)
        elif kind == "code":
            lines = payload[1].split("\n")
            for idx, line in enumerate(lines):
                p = doc.add_paragraph()
                p.paragraph_format.space_after = Pt(0 if idx < len(lines) - 1 else 6)
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.line_spacing = 1.0
                run = p.add_run(line if line else " ")
                run.font.name = "Consolas"
                run.font.size = Pt(8)
                run.font.color.rgb = RGBColor(0x14, 0x2A, 0x40)
                shade_paragraph(p, "F4F6F8")
        elif kind == "table":
            rows = payload[0]
            cols = max(len(r) for r in rows)
            table = doc.add_table(rows=len(rows), cols=cols)
            table.style = "Table Grid"
            for r_idx, row in enumerate(rows):
                for c_idx in range(cols):
                    cell = table.cell(r_idx, c_idx)
                    cell.text = ""
                    p = cell.paragraphs[0]
                    p.paragraph_format.space_after = Pt(1)
                    p.paragraph_format.space_before = Pt(1)
                    val = row[c_idx] if c_idx < len(row) else ""
                    inline_runs(p, val, base_size=9,
                                base_bold=(r_idx == 0))
                    if r_idx == 0:
                        for run in p.runs:
                            run.bold = True
                        tcPr = cell._tc.get_or_add_tcPr()
                        shd = OxmlElement("w:shd")
                        shd.set(qn("w:val"), "clear")
                        shd.set(qn("w:color"), "auto")
                        shd.set(qn("w:fill"), "DCE7F4")
                        tcPr.append(shd)
            doc.add_paragraph().paragraph_format.space_after = Pt(2)

    # core properties
    doc.core_properties.title = "ESP32-S3-N32R16 + GSM + NavIC Server-Link System — Project Report"
    doc.core_properties.subject = "Embedded IoT project report refined from chat"
    doc.core_properties.author = "Refined Chat Archive"
    doc.save(out)


# ---------------------------------------------------------------------------
# XLSX
# ---------------------------------------------------------------------------
def sanitize_sheet_name(name: str, used: set) -> str:
    name = re.sub(r"[\\/*?:\[\]]", "", name).strip() or "Sheet"
    if len(name) > 31:
        name = name[:31].rstrip()
    base = name
    k = 2
    while name in used:
        suffix = f" {k}"
        name = base[: 31 - len(suffix)] + suffix
        k += 1
    used.add(name)
    return name


def xlsx_text(s: str) -> str:
    """Strip markdown inline markers for cell text."""
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = s.replace("`", "")
    return s


def build_xlsx(md_text: str, out: Path):
    wb = Workbook()

    thin = Side(style="thin", color="AEBFD4")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    head_fill = PatternFill("solid", fgColor="DCE7F4")
    head_font = Font(bold=True, color="0F2F57", size=10.5)
    mono = Font(name="Consolas", size=9, color="142A40")
    wrap_top = Alignment(wrap_text=True, vertical="top")
    col_widths = [52, 30, 46, 54]

    # split markdown into H2 sections
    sections = []  # (title, blocks)
    cur_title = "Front Matter"
    cur_blocks = []
    for block in parse_blocks(md_text):
        if block[0] == "h2":
            sections.append((cur_title, cur_blocks))
            cur_title = xlsx_text(block[1])
            cur_blocks = []
        elif block[0] == "h1":
            continue  # title handled in overview
        else:
            cur_blocks.append(block)
    sections.append((cur_title, cur_blocks))
    sections = sections[1:]  # drop front-matter (title/meta/hr before first H2)

    used_names: set = set()

    # ---- Overview sheet ----
    ws = wb.active
    ws.title = "Overview"
    used_names.add("Overview")
    for col, w in enumerate(col_widths, start=1):
        ws.column_dimensions[get_column_letter(col)].width = w

    md_lines = md_text.splitlines()
    h1 = next((l[2:].strip() for l in md_lines if l.startswith("# ")), "Project Report")
    meta = [l for l in md_lines[:12] if l.startswith("**")]
    ws["A1"] = xlsx_text(h1)
    ws["A1"].font = Font(bold=True, size=15, color="123A6B")
    ws.merge_cells("A1:D1")
    r = 3
    for mrow in meta:
        ws.cell(row=r, column=1, value=xlsx_text(mrow.strip("*").strip()))
        ws.cell(row=r, column=1).alignment = wrap_top
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
        r += 1
    r += 1
    ws.cell(row=r, column=1, value="Contents").font = Font(bold=True, size=12, color="14508F")
    r += 1
    for idx, (title, _) in enumerate(sections, start=1):
        ws.cell(row=r, column=1, value=title).alignment = wrap_top
        r += 1
    ws.cell(row=r + 1, column=1,
            value=f"Generated {datetime.date.today().isoformat()} from project_report.md"
                  " — sheets mirror every report section.")

    # ---- one sheet per H2 section ----
    for title, blocks in sections:
        name = sanitize_sheet_name(title, used_names)
        ws = wb.create_sheet(name)
        for col, w in enumerate(col_widths, start=1):
            ws.column_dimensions[get_column_letter(col)].width = w

        ws.cell(row=1, column=1, value=title).font = Font(bold=True, size=13, color="123A6B")
        ws.merge_cells("A1:D1")
        row = 3
        for block in blocks:
            kind = block[0]
            if kind == "h3":
                c = ws.cell(row=row, column=1, value=xlsx_text(block[1]))
                c.font = Font(bold=True, size=11, color="14508F")
                row += 1
            elif kind == "p":
                c = ws.cell(row=row, column=1, value=xlsx_text(block[1]))
                c.alignment = wrap_top
                row += 1
            elif kind == "quote":
                c = ws.cell(row=row, column=1, value="NOTE: " + xlsx_text(block[1]))
                c.alignment = wrap_top
                c.fill = PatternFill("solid", fgColor="FFF8E6")
                row += 1
            elif kind in ("ul", "ol"):
                prefix = "- " if kind == "ul" else ""
                for j, item in enumerate(block[1], start=1):
                    text = (f"{j}. " if kind == "ol" else prefix) + xlsx_text(item)
                    c = ws.cell(row=row, column=1, value=text)
                    c.alignment = wrap_top
                    row += 1
                row += 1  # spacer
            elif kind == "code":
                for line in block[1].split("\n"):
                    c = ws.cell(row=row, column=1, value=line)
                    c.font = mono
                    c.alignment = Alignment(wrap_text=False, vertical="top")
                    c.fill = PatternFill("solid", fgColor="F4F6F8")
                    row += 1
                row += 1
            elif kind == "table":
                rows = block[1]
                for r_idx, rws in enumerate(rows):
                    for c_idx, val in enumerate(rws, start=1):
                        c = ws.cell(row=row, column=c_idx, value=xlsx_text(val))
                        c.border = border
                        c.alignment = wrap_top
                        if r_idx == 0:
                            c.fill = head_fill
                            c.font = head_font
                    row += 1
                row += 1
            elif kind == "hr":
                row += 1

    wb.save(out)


# ---------------------------------------------------------------------------
# PDF
# ---------------------------------------------------------------------------
def ensure_fonts():
    FONT_DIR.mkdir(parents=True, exist_ok=True)
    for name, src in FONT_SOURCES.items():
        dst = FONT_DIR / name
        if not dst.exists() and Path(src).exists():
            shutil.copy(src, dst)


def build_pdf(html_text: str, out: Path):
    from xhtml2pdf import pisa
    ensure_fonts()
    with open(out, "wb") as fh:
        result = pisa.CreatePDF(src=html_text, dest=fh, encoding="utf-8",
                                path=str(REPO))
    if result.err:
        raise RuntimeError(f"PDF generation failed with {result.err} errors")


# ---------------------------------------------------------------------------
def main():
    if not MD_PATH.exists():
        sys.exit(f"missing {MD_PATH}")
    md_text = MD_PATH.read_text(encoding="utf-8")

    print("building HTML ...")
    html_text = build_html(md_text)
    HTML_PATH.write_text(html_text, encoding="utf-8")

    print("building DOCX ...")
    build_docx(md_text, DOCX_PATH)

    print("building XLSX ...")
    build_xlsx(md_text, XLSX_PATH)

    print("building PDF ...")
    build_pdf(html_text, PDF_PATH)

    for p in (HTML_PATH, DOCX_PATH, XLSX_PATH, PDF_PATH):
        print(f"  {p.name}: {p.stat().st_size} bytes")


if __name__ == "__main__":
    main()
