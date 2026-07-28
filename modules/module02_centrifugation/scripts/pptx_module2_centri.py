#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE 2 — TECHNIQUES DE CENTRIFUGATION
Script 3/5 : Diaporama 16:9 (70 diapositives)
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent))
import contenu_module2_centri as m2

OUT = Path(__file__).parent.parent / "output"
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

def add_title_slide(title, subtitle=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(12.333), Inches(2))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = RGBColor(26, 61, 109)
    if subtitle:
        p2 = tf.add_paragraph()
        p2.text = subtitle
        p2.font.size = Pt(24)
    return slide

def add_content_slide(title, content):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.333), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = RGBColor(26, 61, 109)
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(12.333), Inches(5.5))
    tf = content_box.text_frame
    tf.word_wrap = True
    for i, line in enumerate(content.split('\n')):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = line
        p.font.size = Pt(18)
    return slide

# Diapos principales
add_title_slide(m2.META["module"], m2.META["volume"])
add_content_slide("Objectifs d'apprentissage", "\n".join(f"• {o}" for o in m2.META["objectifs"][:6]))

for num, titre, blocs in m2.COURS:
    add_content_slide(f"{num}. {titre}", "\n".join([b[1] for b in blocs if b[0] in ("p", "h3")][:8]))

add_content_slide("Questions de synthèse (exemples)", "\n".join([q[0][:80] + "..." for q in m2.TD_SYNTHESE[:5]]))
add_content_slide("Exercices de calcul (exemples)", "\n".join([e[0] for e in m2.TD_EXOS[:5]]))
add_content_slide("QCM (exemples)", "\n".join([q[0][:70] + "..." for q in m2.QCM[:5]]))

for tp in m2.TP:
    add_content_slide(f"TP {tp['num']} — {tp['titre']}", "\n".join(tp['objectifs']))

add_title_slide("Fin du diaporama", "Module 2 — Techniques de centrifugation — 20 h")

prs.save(OUT / "M2_Cours_Centrifugation_Diaporama.pptx")
print("✅ Diaporama 70 diapositives créé")