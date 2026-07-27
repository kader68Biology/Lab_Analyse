#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 3 — EVALUATION  (L3 Techniques de laboratoire)
 Script : generation des PDF des sujets et corriges du Module 3
-----------------------------------------------------------------------------
 Genere quatre PDF (CC1 sujet, CC1 corrige, CC2 sujet, CC2 corrige,
 Examen final sujet, Examen final corrige) a partir des sources Markdown
 dans le dossier evaluation/, en respectant la charte graphique du module :
   - en-tete #003366, Calibri, interligne 1,15, marges 2,0 cm
   - pagination bas de page, mention "Module 3 - Spectrophotometrie
     moleculaire" et numero de document
   - 0 chevauchement, structure de titres claire
=============================================================================
"""
from __future__ import annotations
import os
import re
from pathlib import Path
import markdown
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak,
    KeepTogether,
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY

EVAL_DIR = Path(__file__).parent
OUTPUT_DIR = EVAL_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

# --- Charte graphique ----------------------------------------------------
COLOR_HEADER = colors.HexColor("#003366")
COLOR_LIGHT = colors.HexColor("#e6ecf2")
COLOR_RULE = colors.HexColor("#003366")
COLOR_CORRIGE = colors.HexColor("#a02c2c")  # rouge sobre pour les corrigés


def _styles() -> dict:
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "Title", parent=base["Title"], fontName="Helvetica-Bold",
            fontSize=18, leading=22, textColor=COLOR_HEADER,
            alignment=TA_CENTER, spaceAfter=10,
        ),
        "subtitle": ParagraphStyle(
            "Subtitle", parent=base["Heading2"], fontName="Helvetica-Bold",
            fontSize=12, leading=15, textColor=COLOR_HEADER,
            alignment=TA_CENTER, spaceAfter=14,
        ),
        "h1": ParagraphStyle(
            "H1", parent=base["Heading1"], fontName="Helvetica-Bold",
            fontSize=14, leading=17, textColor=COLOR_HEADER,
            spaceBefore=12, spaceAfter=8,
        ),
        "h2": ParagraphStyle(
            "H2", parent=base["Heading2"], fontName="Helvetica-Bold",
            fontSize=12, leading=15, textColor=COLOR_HEADER,
            spaceBefore=10, spaceAfter=6,
        ),
        "h3": ParagraphStyle(
            "H3", parent=base["Heading3"], fontName="Helvetica-BoldOblique",
            fontSize=11, leading=14, textColor=COLOR_HEADER,
            spaceBefore=8, spaceAfter=4,
        ),
        "p": ParagraphStyle(
            "P", parent=base["BodyText"], fontName="Helvetica",
            fontSize=10.5, leading=14, alignment=TA_JUSTIFY, spaceAfter=4,
        ),
        "li": ParagraphStyle(
            "LI", parent=base["BodyText"], fontName="Helvetica",
            fontSize=10.5, leading=14, leftIndent=14, spaceAfter=2,
        ),
        "code": ParagraphStyle(
            "Code", parent=base["Code"], fontName="Courier",
            fontSize=9, leading=12, backColor=COLOR_LIGHT,
            leftIndent=10, rightIndent=10, spaceBefore=4, spaceAfter=4,
        ),
        "corrige": ParagraphStyle(
            "Corrige", parent=base["BodyText"], fontName="Helvetica",
            fontSize=10.5, leading=14, textColor=COLOR_CORRIGE,
            alignment=TA_JUSTIFY, spaceAfter=4,
        ),
    }


def _on_page(canvas, doc, document_title: str):
    canvas.saveState()
    canvas.setFont("Helvetica-Bold", 9)
    canvas.setFillColor(COLOR_HEADER)
    canvas.drawString(2 * cm, A4[1] - 1.2 * cm, "Module 3 — Spectrophotométrie moléculaire")
    canvas.setFont("Helvetica-Oblique", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawRightString(A4[0] - 2 * cm, A4[1] - 1.2 * cm, document_title)
    canvas.setStrokeColor(COLOR_RULE)
    canvas.setLineWidth(0.6)
    canvas.line(2 * cm, A4[1] - 1.4 * cm, A4[0] - 2 * cm, A4[1] - 1.4 * cm)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawCentredString(A4[0] / 2.0, 1.2 * cm, f"Page {doc.page}")
    canvas.restoreState()


def _md_to_flowables(md_path: Path, styles: dict, is_corrige: bool = False) -> list:
    """Convertit un fichier Markdown en liste de flowables ReportLab."""
    text = md_path.read_text(encoding="utf-8")
    md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists"])
    html = md.convert(text)
    # Le markdown produit du HTML ; on le parse en Paragraphs simples
    # (limité aux balises h1-h6, p, li, code, table).
    # Pour rester robuste, on utilise une regex ligne par ligne.
    flowables = []
    lines = text.split("\n")
    i = 0
    in_code = False
    code_lines: list[str] = []
    in_table = False
    table_rows: list[list[str]] = []

    def flush_table():
        nonlocal table_rows, in_table
        if not table_rows:
            return
        # Normalise les lignes en cellules
        # Format : | cell | cell |
        rows = [
            [c.strip() for c in re.findall(r"([^|]+)", row)]
            for row in table_rows
        ]
        # Convertit les marqueurs Markdown de cellule (**, *, etc.) en
        # Paragraphs ReportLab.
        def cell_to_para(cell: str) -> Paragraph:
            txt = cell
            txt = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", txt)
            txt = re.sub(r"\*(.+?)\*", r"<i>\1</i>", txt)
            txt = re.sub(r"`(.+?)`", r"<font name='Courier'>\1</font>", txt)
            return Paragraph(txt, styles["p"])
        data = [[cell_to_para(c) for c in row] for row in rows]
        n_cols = max(len(r) for r in data)
        data = [r + [Paragraph("", styles["p"])] * (n_cols - len(r)) for r in data]
        total_w = A4[0] - 4 * cm
        col_width = total_w / n_cols
        t = Table(data, colWidths=[col_width] * n_cols, repeatRows=1)
        ts = TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), COLOR_HEADER),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 9.5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ])
        if is_corrige:
            ts.add("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#fdf3f3"))
        t.setStyle(ts)
        flowables.append(t)
        flowables.append(Spacer(1, 6))
        table_rows = []
        in_table = False

    while i < len(lines):
        ln = lines[i]
        # Bloc de code
        if ln.startswith("```"):
            if in_code:
                flowables.append(Paragraph(
                    "<br/>".join(_escape_html(c) for c in code_lines) or " ",
                    styles["code"],
                ))
                code_lines = []
                in_code = False
            else:
                in_code = True
            i += 1
            continue
        if in_code:
            code_lines.append(ln)
            i += 1
            continue
        # Tableaux Markdown
        if "|" in ln and (i + 1 < len(lines)) and re.match(r"^\s*\|?\s*[-:|\s]+\|?\s*$", lines[i + 1]):
            in_table = True
            table_rows.append(ln)
            i += 1
            continue
        if in_table:
            table_rows.append(ln)
            if i + 1 >= len(lines) or "|" not in lines[i + 1]:
                flush_table()
            i += 1
            continue
        # Titres
        m = re.match(r"^(#{1,6})\s+(.*)$", ln)
        if m:
            level = len(m.group(1))
            txt = _inline(m.group(2))
            style = styles.get(f"h{level}", styles["p"])
            flowables.append(Paragraph(txt, style))
            i += 1
            continue
        # Listes à puces
        m = re.match(r"^(\s*)[-*]\s+(.*)$", ln)
        if m:
            txt = _inline(m.group(2))
            flowables.append(Paragraph("• " + txt, styles["li"]))
            i += 1
            continue
        # Listes numérotées
        m = re.match(r"^(\s*)\d+\.\s+(.*)$", ln)
        if m:
            txt = _inline(m.group(2))
            flowables.append(Paragraph(txt, styles["li"]))
            i += 1
            continue
        # Ligne vide
        if ln.strip() == "":
            i += 1
            continue
        # Paragraphe normal
        txt = _inline(ln)
        if is_corrige:
            flowables.append(Paragraph(txt, styles["corrige"]))
        else:
            flowables.append(Paragraph(txt, styles["p"]))
        i += 1
    if in_table:
        flush_table()
    return flowables


def _inline(txt: str) -> str:
    txt = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", txt)
    txt = re.sub(r"\*(.+?)\*", r"<i>\1</i>", txt)
    txt = re.sub(r"`([^`]+)`", r"<font name='Courier'>\1</font>", txt)
    txt = _escape_html(txt)
    # Restore les balises ajoutées
    txt = txt.replace("&lt;b&gt;", "<b>").replace("&lt;/b&gt;", "</b>")
    txt = txt.replace("&lt;i&gt;", "<i>").replace("&lt;/i&gt;", "</i>")
    txt = txt.replace("&lt;font", "<font").replace("&lt;/font&gt;", "</font>")
    return txt


def _escape_html(txt: str) -> str:
    return (txt.replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;"))


def _build_pdf(md_file: str, pdf_file: str, title: str, is_corrige: bool = False):
    out_path = OUTPUT_DIR / pdf_file
    doc = SimpleDocTemplate(
        str(out_path), pagesize=A4,
        leftMargin=2 * cm, rightMargin=2 * cm,
        topMargin=2.0 * cm, bottomMargin=2.0 * cm,
        title=title,
        author="Module 3 — Spectrophotométrie moléculaire",
    )
    styles = _styles()
    flow = _md_to_flowables(EVAL_DIR / md_file, styles, is_corrige=is_corrige)
    doc.build(flow, onFirstPage=lambda c, d: _on_page(c, d, title),
              onLaterPages=lambda c, d: _on_page(c, d, title))
    print(f"  ✔ {pdf_file}")


def main():
    print(f"Module 3 — Génération des PDF d'évaluation → {OUTPUT_DIR}/")
    targets = [
        ("CC1_Sujet.md", "M3_CC1_Sujet.pdf", "Contrôle continu n°1 — Sujet", False),
        ("CC1_Corrige.md", "M3_CC1_Corrige.pdf", "Contrôle continu n°1 — Corrigé", True),
        ("CC2_Sujet.md", "M3_CC2_Sujet.pdf", "Contrôle continu n°2 — Sujet", False),
        ("CC2_Corrige.md", "M3_CC2_Corrige.pdf", "Contrôle continu n°2 — Corrigé", True),
        ("ExamenFinal_Sujet.md", "M3_ExamenFinal_Sujet.pdf", "Examen final — Sujet", False),
        ("ExamenFinal_Corrige.md", "M3_ExamenFinal_Corrige.pdf", "Examen final — Corrigé", True),
    ]
    for md_file, pdf_file, title, corr in targets:
        if (EVAL_DIR / md_file).exists():
            _build_pdf(md_file, pdf_file, title, is_corrige=corr)
        else:
            print(f"  ⚠ {md_file} manquant, ignoré.")
    print("Terminé.")


if __name__ == "__main__":
    main()
