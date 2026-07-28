#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE 2 — TECHNIQUES DE CENTRIFUGATION
Script 2/5 : Génération des 3 polycopiés Word (Cours, TD, TP)
"""
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent))
import contenu_module2_centri as m2

OUT = Path(__file__).parent.parent / "output"
OUT.mkdir(exist_ok=True, parents=True)

def set_style(doc):
    style = doc.styles['Normal']
    style.font.name = 'Calibri'
    style.font.size = Pt(11)
    style.paragraph_format.line_spacing = 1.15
    for section in doc.sections:
        section.top_margin = Cm(2)
        section.bottom_margin = Cm(2)
        section.left_margin = Cm(2)
        section.right_margin = Cm(2)

def create_cours():
    doc = Document()
    set_style(doc)
    doc.add_heading(m2.META["module"], 0)
    doc.add_paragraph(m2.META["volume"])
    doc.add_paragraph(m2.META["prerequis"])
    for num, titre, blocs in m2.COURS:
        doc.add_heading(f"{num}. {titre}", level=1)
        for typ, content in blocs:
            if typ == "h3":
                doc.add_heading(content, level=2)
            elif typ == "p":
                doc.add_paragraph(content)
            elif typ == "eq":
                p = doc.add_paragraph(content)
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            elif typ == "puces":
                for item in content:
                    doc.add_paragraph(item, style='List Bullet')
            elif typ == "attention":
                p = doc.add_paragraph(content)
                for run in p.runs:
                    run.font.color.rgb = RGBColor(160, 44, 44)
                    run.bold = True
            elif typ == "retenir":
                p = doc.add_paragraph(content)
                for run in p.runs:
                    run.font.color.rgb = RGBColor(46, 125, 50)
                    run.bold = True
    doc.save(OUT / "M2_Cours_Centrifugation.docx")
    print("✓ Polycopié Cours créé")

def create_td():
    doc = Document()
    set_style(doc)
    doc.add_heading("TD — MODULE 2 — TECHNIQUES DE CENTRIFUGATION", 0)
    doc.add_heading("Partie A — Questions de synthèse", level=1)
    for i, (q, r) in enumerate(m2.TD_SYNTHESE, 1):
        doc.add_paragraph(f"{i}. {q}", style='List Number')
        p = doc.add_paragraph(f"Corrigé : {r}")
        for run in p.runs:
            run.font.color.rgb = RGBColor(160, 44, 44)
    doc.add_heading("Partie B — Exercices de calcul", level=1)
    for i, (titre, enonce, corrige) in enumerate(m2.TD_EXOS, 1):
        doc.add_paragraph(f"{i}. {titre}", style='List Number')
        doc.add_paragraph(enonce)
        p = doc.add_paragraph(f"Corrigé : {corrige}")
        for run in p.runs:
            run.font.color.rgb = RGBColor(160, 44, 44)
    doc.save(OUT / "M2_TD_Centrifugation.docx")
    print("✓ Polycopié TD créé")

def create_tp():
    doc = Document()
    set_style(doc)
    doc.add_heading("TP — MODULE 2 — TECHNIQUES DE CENTRIFUGATION", 0)
    for tp in m2.TP:
        doc.add_heading(f"TP {tp['num']} — {tp['titre']}", level=1)
        doc.add_paragraph(f"Durée : {tp['duree']}")
        for obj in tp['objectifs']:
            doc.add_paragraph(obj, style='List Bullet')
    doc.save(OUT / "M2_TP_Centrifugation.docx")
    print("✓ Polycopié TP créé")

if __name__ == "__main__":
    create_cours()
    create_td()
    create_tp()
    print("✅ 3 polycopiés Word générés")