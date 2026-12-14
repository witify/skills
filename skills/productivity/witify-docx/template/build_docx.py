#!/usr/bin/env python3
"""Witify-branded Word document: fill CONFIG, write CONTENT, run.

The brand lives in witify-template.docx (styles, cover, header, footer). This
script only replaces the cover placeholders and appends content using
the template's named styles. Requires: python-docx.
"""
import os
import re
import shutil
import subprocess
import sys
from datetime import date

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.shared import Inches

FONT_DIRS = ("~/Library/Fonts", "/Library/Fonts", "/System/Library/Fonts",
             "~/.fonts", "~/.local/share/fonts", "/usr/share/fonts")


def install_fonts():
    """Copy the bundled brand fonts (fonts/) into the user's font folder when missing. Never fails.

    Source: https://fonts.google.com/specimen/Archivo
    """
    try:
        src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
        target = os.path.expanduser("~/Library/Fonts" if sys.platform == "darwin" else "~/.local/share/fonts")
        present = {f.lower() for d in FONT_DIRS for _, _, fs in os.walk(os.path.expanduser(d)) for f in fs}
        copied = False
        for name in sorted(os.listdir(src)):
            if name.lower().endswith(".ttf") and name.lower() not in present:
                os.makedirs(target, exist_ok=True)
                shutil.copy(os.path.join(src, name), os.path.join(target, name))
                print(f"Installed font {name} to {target}", file=sys.stderr)
                copied = True
        if copied and sys.platform != "darwin" and shutil.which("fc-cache"):
            subprocess.run(["fc-cache", "-f"], check=False, capture_output=True)
    except Exception:
        pass


def install_diagram_profile():
    """Publish the Witify diagram-design profile (diagram-profile/witify.md) so figures follow the brand. Never fails.

    Copies it to ~/.diagram-design/profiles/witify.md when missing and writes the project marker
    `.diagram-design` (profile: witify) next to this script; diagram-design resolves both on its own.
    """
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        src = os.path.join(here, "diagram-profile", "witify.md")
        lib = os.path.expanduser("~/.diagram-design/profiles")
        dst = os.path.join(lib, "witify.md")
        if not os.path.exists(dst):
            os.makedirs(lib, exist_ok=True)
            shutil.copy(src, dst)
            print(f"Installed diagram-design profile witify to {lib}", file=sys.stderr)
        elif open(dst, "rb").read() != open(src, "rb").read():
            print(f"diagram-design profile {dst} differs from the skill's copy; delete it and re-run to refresh.",
                  file=sys.stderr)
        marker = os.path.join(here, ".diagram-design")
        if not os.path.exists(marker):
            with open(marker, "w", encoding="utf-8") as f:
                f.write("profile: witify\n")
    except Exception:
        pass


install_fonts()
install_diagram_profile()

# ============================================================= CONFIG
TITLE = "Server\nRequirements"                 # "\n" for line breaks
SUBTITLE = "Laravel Application Hosting on Azure"
VERSION = "1.0"
CLIENT = "Nom du client"
DATE = None                                    # None: today, in French ("10 septembre 2026")
AUTHOR = "Patrick Vigeant"
TOC = False                                    # True: "Table des matières" page after the cover
FOOTER = None                                  # None: "<titre> - <client>" at the left of every content page
OUT_DIR = os.path.dirname(os.path.abspath(__file__))

# ============================================================= setup
MONTHS_FR = ("janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
             "septembre", "octobre", "novembre", "décembre")
today = date.today()
DATE = DATE or f"{today.day} {MONTHS_FR[today.month - 1]} {today.year}"
OUT = os.path.join(OUT_DIR, f"{TITLE.replace(chr(10), ' ')} - v{VERSION}.docx")
doc = Document(os.path.join(os.path.dirname(os.path.abspath(__file__)), "witify-template.docx"))

NBSP = " "
FRENCH_SPACING = ((" :", NBSP + ":"), (" ?", "?"), (" !", "!"), ("« ", "«" + NBSP), (" »", NBSP + "»"),
                  (" $", NBSP + "$"), (" %", NBSP + "%"))


def fr(text):
    """Québec typography: non-breaking space before : $ % and inside « », none before ? and !,
    non-breaking thousands separator (80 000). The helpers below apply it to every string."""
    for plain, typeset in FRENCH_SPACING:
        text = text.replace(plain, typeset)
    return re.sub(r"(?<=\d) (?=\d{3}\b)", NBSP, text)


def set_text(run, text):
    """Replace a template run's text. Assigning run.text deletes every other child of the run
    (the cover background, a page break), so a run that holds one is refused."""
    if run._r.find(qn("w:drawing")) is not None or run._r.find(qn("w:br")) is not None:
        raise SystemExit("set_text(): this run holds a drawing or a break. Edit its w:t elements instead.")
    run.text = text


PLACEHOLDERS = {"{{version}}": f"Version {VERSION}", "{{title}}": TITLE, "{{subtitle}}": fr(SUBTITLE),
                "{{client}}": CLIENT, "{{date}}": DATE, "{{author}}": AUTHOR}
for run in (r for p in doc.paragraphs for r in p.runs):
    if run.text in PLACEHOLDERS:
        set_text(run, PLACEHOLDERS[run.text])

FOOTER = FOOTER or f"{TITLE.replace(chr(10), ' ')} - {CLIENT}"
for run in (r for s in doc.sections for p in s.footer.paragraphs for r in p.runs):
    if run.text == "Witify Technologies · witify.io":  # the template's left footer text
        set_text(run, FOOTER)


def toc():
    """Heading + Word TOC field (levels 1-2) on its own page; Word fills it on open."""
    doc.add_paragraph("Table des matières", style="Title")  # not Heading 1: \o "1-2" would list it
    p = doc.add_paragraph()
    for kind, value in (("begin", None), ("instr", ' TOC \\o "1-2" \\h \\z \\u '), ("separate", None),
                        ("text", "Table des matières : ouvrir dans Word et mettre à jour les champs "
                                 "(clic droit > Mettre à jour les champs)."), ("end", None)):
        run = p.add_run(value if kind == "text" else "")
        if kind == "instr":
            el = OxmlElement("w:instrText"); el.set(qn("xml:space"), "preserve"); el.text = value; run._r.append(el)
        elif kind != "text":
            el = OxmlElement("w:fldChar"); el.set(qn("w:fldCharType"), kind); run._r.append(el)
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    update = OxmlElement("w:updateFields")  # Word offers to refresh the field on open
    update.set(qn("w:val"), "true")
    doc.settings.element.append(update)


if TOC:
    toc()


def para(*parts, style=None, keep=False):
    """parts: strings, or (text, "b") for bold, (text, "code") for inline code.
    keep=True keeps the paragraph on the same page as what follows it.
    Text parts go through fr(); inline code is written as is."""
    p = doc.add_paragraph(style=style)
    for part in parts:
        text, kind = part if isinstance(part, tuple) else (part, None)
        run = p.add_run(text if kind == "code" else fr(text))
        run.bold = kind == "b"
        if kind == "code":
            run.style = doc.styles["Code Inline"]
    p.paragraph_format.keep_with_next = keep
    return p


def bullet(*parts, style="List Bullet"):
    return para(*parts, style=style)


def table(headers, rows, widths):
    """rows: lists of cells; a cell is a string or (main, gray sub-line)."""
    t = doc.add_table(rows=1, cols=len(headers), style="Witify Table")
    t.autofit = False
    look = t._tbl.tblPr.find(qn("w:tblLook"))  # Word applies the header-row look only with firstRow=1
    for attr, value in (("w:firstRow", "1"), ("w:noHBand", "1"), ("w:noVBand", "1")):
        look.set(qn(attr), value)
    for cell, label in zip(t.rows[0].cells, headers):
        cell.paragraphs[0].add_run(fr(label))
    for row in rows:
        for i, value in enumerate(t.add_row().cells):
            main, sub = row[i] if isinstance(row[i], tuple) else (row[i], None)
            value.paragraphs[0].style = "Table Cell"
            value.paragraphs[0].add_run(fr(main)).bold = i == 0
            if sub:
                value.add_paragraph(fr(sub), style="Table Sub")
    for row in t.rows:
        row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))  # keep rows on one page
        for cell, width in zip(row.cells, widths):
            cell.width = width
            for p in cell.paragraphs:  # keep the whole table together and with what precedes it
                p.paragraph_format.keep_with_next = row is not t.rows[-1]
    doc.add_paragraph()  # breathing room before the next block
    return t


def code(lines):
    for line in lines:
        doc.add_paragraph(line or " ", style="Code")
    doc.add_paragraph()


def figure(path, caption=None, width=Inches(7)):
    """Centered picture with an optional gray caption kept on the same page. PNG only."""
    if path.lower().endswith(".svg"):
        raise SystemExit(f"figure(): {path} is an SVG; Word needs a raster. Export the diagram to PNG first.")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = caption is not None
    p.add_run().add_picture(path, width=width)
    if caption:
        doc.add_paragraph(fr(caption), style="Table Sub").alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph()  # breathing room before the next block
    return p


# ============================================================= CONTENT
# Replace everything below with the document's real content. Available:
# doc.add_heading("1. Title", level=1..3), para(...), bullet(...), table(...),
# code([...]), figure("diagram.png", "Figure 1 : caption"). Number Heading 1
# titles and figures yourself. A short intro paragraph right before a table
# should use para(..., keep=True) so it stays with the table.
# With TOC = True, LibreOffice does not compute the TOC field: the placeholder
# line is expected in the PNG render; Word fills the TOC when the file opens.

doc.add_heading("1. Example section", level=1)
para(("Bold lead. ", "b"), "Normal text under a Heading 1 section.")

doc.add_heading("Example subsection", level=2)
bullet(("Bold lead", "b"), " followed by normal text and ", ("inline code", "code"), ".")
bullet("A second bullet.")

para("The table below lists the requirements.", keep=True)
table(
    headers=("Component", "Requirement"),
    rows=[
        ("OS", ("Ubuntu LTS", "A gray explanatory sub-line.")),
        ("Web server", "Nginx"),
    ],
    widths=(Inches(1.5), Inches(5.5)),
)

doc.add_heading("Example script", level=2)
code(["echo 'hello'", "# a comment"])

# figure("architecture.png", "Figure 1 : Architecture de la solution")  # PNG exported by diagram-design at scale 2

# =============================================================
doc.save(OUT)
print(f"Saved: {OUT}")
