#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 4 — EVALUATION  (L3 Techniques de laboratoire)
 Script : generation des PDF des sujets et corriges du Module 4
-----------------------------------------------------------------------------
 Genere quatre PDF (CC1 sujet, CC1 corrige, Examen final sujet,
 Examen final corrige) a partir des sources Markdown dans le dossier
 evaluation/, en respectant la charte graphique du module 4.
=============================================================================
"""
from __future__ import annotations
import os
import re
import sys
from pathlib import Path

# Reutilise les fonctions de generation du Module 3 (meme charte)
M3_DIR = Path(__file__).resolve().parents[2] / "module03_spectrophotometrie" / "evaluation"
sys.path.insert(0, str(M3_DIR))
from build_eval_pdf import _styles, _on_page, _md_to_flowables, _inline, _escape_html  # noqa: E402

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.enums import TA_CENTER

# --- Couleurs spécifiques Module 4 (charte légèrement différente) -------
COLOR_HEADER = colors.HexColor("#5a2e0c")  # brun-rouge sobre
COLOR_RULE = colors.HexColor("#5a2e0c")
COLOR_LIGHT = colors.HexColor("#f3ece6")
COLOR_CORRIGE = colors.HexColor("#a02c2c")


def _styles_m4() -> dict:
    s = _styles()
    s["title"].textColor = COLOR_HEADER
    s["subtitle"].textColor = COLOR_HEADER
    s["h1"].textColor = COLOR_HEADER
    s["h2"].textColor = COLOR_HEADER
    s["h3"].textColor = COLOR_HEADER
    s["code"].backColor = COLOR_LIGHT
    s["corrige"].textColor = COLOR_CORRIGE
    return s


def _on_page_m4(canvas, doc, document_title: str):
    canvas.saveState()
    canvas.setFont("Helvetica-Bold", 9)
    canvas.setFillColor(COLOR_HEADER)
    canvas.drawString(2 * cm, A4[1] - 1.2 * cm, "Module 4 — Spectrophotométrie atomique")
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


EVAL_DIR = Path(__file__).parent
OUTPUT_DIR = EVAL_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def _build_pdf(md_file: str, pdf_file: str, title: str, is_corrige: bool = False):
    out_path = OUTPUT_DIR / pdf_file
    doc = SimpleDocTemplate(
        str(out_path), pagesize=A4,
        leftMargin=2 * cm, rightMargin=2 * cm,
        topMargin=2.0 * cm, bottomMargin=2.0 * cm,
        title=title,
        author="Module 4 — Spectrophotométrie atomique",
    )
    styles = _styles_m4()
    flow = _md_to_flowables(EVAL_DIR / md_file, styles, is_corrige=is_corrige)
    doc.build(flow, onFirstPage=lambda c, d: _on_page_m4(c, d, title),
              onLaterPages=lambda c, d: _on_page_m4(c, d, title))
    print(f"  ✔ {pdf_file}")


def main():
    print(f"Module 4 — Génération des PDF d'évaluation → {OUTPUT_DIR}/")
    targets = [
        ("CC1_Sujet.md", "M4_CC1_Sujet.pdf", "Contrôle continu n°1 — Sujet", False),
        ("CC1_Corrige.md", "M4_CC1_Corrige.pdf", "Contrôle continu n°1 — Corrigé", True),
        ("ExamenFinal_Sujet.md", "M4_ExamenFinal_Sujet.pdf", "Examen final — Sujet", False),
        ("ExamenFinal_Corrige.md", "M4_ExamenFinal_Corrige.pdf", "Examen final — Corrigé", True),
    ]
    for md_file, pdf_file, title, corr in targets:
        if (EVAL_DIR / md_file).exists():
            _build_pdf(md_file, pdf_file, title, is_corrige=corr)
        else:
            print(f"  ⚠ {md_file} manquant, ignoré.")
    print("Terminé.")


if __name__ == "__main__":
    main()
