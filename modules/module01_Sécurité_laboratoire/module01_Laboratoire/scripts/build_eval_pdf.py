#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 1 — GENERATEUR DES PDF D'ÉVALUATION (CC1 + Examen final, sujet + corrigé)
 Produit 4 PDF dans ../eval : M1_CC1_Sujet.pdf · M1_CC1_Corrige.pdf
                                   M1_ExamenFinal_Sujet.pdf · M1_ExamenFinal_Corrige.pdf
 Usage : python3 build_eval_pdf.py [--outdir ../eval]
=============================================================================
"""
from __future__ import annotations
import argparse
import os
import sys
from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, HRFlowable)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from contenu_eval_module1 import EVAL   # noqa: E402
from contenu_module1 import META         # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
NAVY = colors.HexColor("#003366")
CLE = colors.HexColor("#E8F4FD")
PROT = colors.HexColor("#FFF8E1")
RET = colors.HexColor("#E8F5E9")
ATT = colors.HexColor("#FDECEA")
GREY = colors.HexColor("#555555")

ss = getSampleStyleSheet()
ST_TITLE = ParagraphStyle("t", parent=ss["Title"], textColor=NAVY, fontSize=16, spaceAfter=4)
ST_SUB = ParagraphStyle("s", parent=ss["Normal"], textColor=GREY, fontSize=10.5, alignment=TA_CENTER)
ST_H2 = ParagraphStyle("h2", parent=ss["Heading2"], textColor=NAVY, fontSize=12.5, spaceBefore=10, spaceAfter=4)
ST_BODY = ParagraphStyle("b", parent=ss["Normal"], fontSize=10.5, leading=14, alignment=TA_JUSTIFY)
ST_Q = ParagraphStyle("q", parent=ss["Normal"], fontSize=10.5, leading=14, spaceBefore=6, spaceAfter=3)
ST_PROP = ParagraphStyle("p", parent=ss["Normal"], fontSize=10, leading=13, leftIndent=10)
ST_CORR = ParagraphStyle("c", parent=ss["Normal"], fontSize=10, leading=13.5, textColor=colors.HexColor("#1B5E20"))
ST_LABEL = ParagraphStyle("l", parent=ss["Normal"], fontSize=9, leading=11, textColor=NAVY, fontName="Helvetica-Bold")


def E(t: str) -> str:
    return escape(str(t))


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(GREY)
    canvas.drawString(2 * cm, 1.1 * cm, META["parcours"])
    canvas.drawRightString(A4[0] - 2 * cm, 1.1 * cm, "page %d" % doc.page)
    canvas.setStrokeColor(NAVY)
    canvas.setLineWidth(0.5)
    canvas.line(2 * cm, 1.4 * cm, A4[0] - 2 * cm, 1.4 * cm)
    canvas.restoreState()


def build_exam(exam: dict, with_correction: bool):
    flow = []
    flow.append(Paragraph(META["module"], ST_TITLE))
    flow.append(Paragraph(exam["intitule"], ST_SUB))
    flow.append(Spacer(1, 4))
    meta = (f"<b>Durée :</b> {E(exam['duree'])} &nbsp;|&nbsp; <b>Total :</b> {exam['total']} points "
            f"&nbsp;|&nbsp; <b>Session :</b> {'Corrigé' if with_correction else 'Sujet'}")
    flow.append(Paragraph(meta, ST_SUB))
    flow.append(Spacer(1, 6))
    flow.append(Paragraph(E(exam["documents"]), ST_BODY))
    flow.append(Spacer(1, 4))
    flow.append(Paragraph(E(exam["consignes"]), ST_BODY))
    flow.append(HRFlowable(width="100%", color=NAVY, thickness=1, spaceBefore=6, spaceAfter=6))

    n = 0
    for ep in exam["epreuves"]:
        n += 1
        label = {"qcm": "QCM", "qcm_multi": "QCM (plusieurs réponses)", "court": "Question courte",
                 "exercice": "Exercice"}[ep["type"]]
        head = f"{label} n°{n} — {ep['pts']} pt{'s' if ep['pts'] > 1 else ''}"
        flow.append(Paragraph(E(head), ST_LABEL))
        flow.append(Paragraph(E(ep["q"]).replace("\n", "<br/>"), ST_Q))
        if ep["type"] in ("qcm", "qcm_multi"):
            letters = "ABCDE"
            for j, pr in enumerate(ep["props"]):
                flow.append(Paragraph(f"<b>{letters[j]}.</b> {E(pr)}", ST_PROP))
        flow.append(Spacer(1, 2))
        if with_correction:
            if ep["type"] in ("qcm", "qcm_multi"):
                ok = ep["ok"] if isinstance(ep["ok"], list) else [ep["ok"]]
                bonnes = ", ".join(letters[k] for k in ok)
                corr_text = f"<b>Réponse(s) attendue(s) : {bonnes}.</b> {E(ep['just'])}"
            else:
                corr_text = f"<b>Corrigé :</b> {E(ep['corr']).replace(chr(10), '<br/>')}"
            tbl = Table([[Paragraph(corr_text, ST_CORR)]], colWidths=[16.5 * cm])
            tbl.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), RET),
                ("BOX", (0, 0), (-1, -1), 0.8, colors.HexColor("#1B5E20")),
                ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]))
            flow.append(tbl)
            flow.append(Spacer(1, 6))

    flow.append(HRFlowable(width="100%", color=NAVY, thickness=1, spaceBefore=8, spaceAfter=6))
    flow.append(Paragraph("Barème", ST_H2))
    flow.append(Paragraph(E(exam["bareme"]), ST_BODY))
    return flow


def main():
    ap = argparse.ArgumentParser(description="Génération des PDF d'évaluation du Module 1")
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "eval"))
    a = ap.parse_args()
    od = os.path.abspath(a.outdir)
    os.makedirs(od, exist_ok=True)
    prefix = "M1"

    for code, exam in EVAL.items():
        tag = "CC1" if code == "cc1" else "ExamenFinal"
        for corr in (False, True):
            suffix = "Sujet" if not corr else "Corrige"
            fname = f"{prefix}_{tag}_{suffix}.pdf"
            doc = SimpleDocTemplate(os.path.join(od, fname), pagesize=A4,
                                   leftMargin=2 * cm, rightMargin=2 * cm,
                                   topMargin=2 * cm, bottomMargin=1.8 * cm,
                                   title=f"{META['module']} — {exam['intitule']} ({suffix})")
            doc.build(build_exam(exam, corr), onFirstPage=header_footer, onLaterPages=header_footer)
            print(f"  [OK] {fname}")

    # fiche récapitulative barème
    print(f"[Module 1] PDF d'évaluation terminés dans {od}")


if __name__ == "__main__":
    main()
