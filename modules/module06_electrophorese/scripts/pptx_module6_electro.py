#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 6 — TECHNIQUES D'ELECTROPHORESE  (L3 Techniques de laboratoire)
 Script 3/5 : GENERATEUR DE DIAPORAMA .PPTX
-----------------------------------------------------------------------------
 Charte imposee :
   * 16:9 (33,87 x 19,05 cm), fond blanc, barre de titre bleu marine #003366
   * Calibri : titres 24-26 pt, corps 12-14 pt (14-18 pt en pratique)
   * Maximum 10 lignes par diapositive
   * Cadres positionnes sur une grille stricte : AUCUN chevauchement
     (verification geometrique automatique en fin de generation)
   * Diapositives « Question de reflexion » sur fond bleu clair
   * Diapositives recapitulatives vertes en fin de chaque partie
 Sortie : M6_Diaporama_Electrophorese.pptx
 Usage  : python3 pptx_module6_electro.py [--outdir ../output]
=============================================================================
"""
from __future__ import annotations

import argparse
import os
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Cm, Pt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from contenu_module6_electro import META, QCM, TP  # noqa: E402

# ---------------------------------------------------------------------------
# CHARTE
# ---------------------------------------------------------------------------
NAVY = RGBColor(0x00, 0x33, 0x66)   # bleu marine
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BLACK = RGBColor(0x1A, 0x1A, 0x1A)
GREY = RGBColor(0x55, 0x55, 0x55)
LBLUE = RGBColor(0xE8, 0xF1, 0xFA)
LGREEN = RGBColor(0xE8, 0xF5, 0xE9)
GREEN = RGBColor(0x2E, 0x7D, 0x32)
LAMBER = RGBColor(0xFF, 0xF8, 0xE1)
AMBER = RGBColor(0xF9, 0xA8, 0x25)
LRED = RGBColor(0xFB, 0xE9, 0xE9)
RED = RGBColor(0xA0, 0x2C, 0x2C)
PURPLE = RGBColor(0x6A, 0x1B, 0x9A)
LPURPLE = RGBColor(0xF3, 0xE5, 0xF5)
BLUE = RGBColor(0x1F, 0x6F, 0xB4)

FONT = "Calibri"

# Geometrie (cm) — 16:9
W, H = 33.87, 19.05
MARGIN = 1.4
TITLEBAR_H = 2.5
CONTENT_TOP = TITLEBAR_H + 0.9          # 3,4 cm
CONTENT_BOTTOM = H - 1.5                # 17,55 cm — au-dessus du pied de page
CONTENT_H = CONTENT_BOTTOM - CONTENT_TOP
CONTENT_W = W - 2 * MARGIN

HERE = os.path.dirname(os.path.abspath(__file__))
FIGDIR = os.path.abspath(os.path.join(HERE, "..", "figures"))

BOXES: list[tuple[int, str, float, float, float, float]] = []   # controle de collision


# ===========================================================================
# PRIMITIVES
# ===========================================================================
class Deck:
    def __init__(self):
        self.prs = Presentation()
        self.prs.slide_width = Cm(W)
        self.prs.slide_height = Cm(H)
        self.blank = self.prs.slide_layouts[6]
        self.n = 0

    def _new(self, bg: RGBColor = WHITE):
        s = self.prs.slides.add_slide(self.blank)
        self.n += 1
        bgshape = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Cm(W), Cm(H))
        bgshape.fill.solid()
        bgshape.fill.fore_color.rgb = bg
        bgshape.line.fill.background()
        bgshape.shadow.inherit = False
        return s

    def _register(self, name, x, y, w, h):
        BOXES.append((self.n, name, x, y, w, h))

    # -------------------------------------------------------------- title
    def _titlebar(self, s, titre: str, sur: str = "", color: RGBColor = NAVY):
        bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Cm(W), Cm(TITLEBAR_H))
        bar.fill.solid()
        bar.fill.fore_color.rgb = color
        bar.line.fill.background()
        bar.shadow.inherit = False
        tf = bar.text_frame
        tf.margin_left, tf.margin_right = Cm(1.2), Cm(1.2)
        tf.margin_top, tf.margin_bottom = Cm(0.15), Cm(0.15)
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        r = p.add_run()
        r.text = titre
        r.font.size = Pt(26)
        r.font.bold = True
        r.font.name = FONT
        r.font.color.rgb = WHITE
        if sur:
            p2 = tf.add_paragraph()
            p2.alignment = PP_ALIGN.LEFT
            r2 = p2.add_run()
            r2.text = sur
            r2.font.size = Pt(13)
            r2.font.italic = True
            r2.font.name = FONT
            r2.font.color.rgb = RGBColor(0xCF, 0xE2, 0xF3)
        self._register("titlebar", 0, 0, W, TITLEBAR_H)

    def _footer(self, s, txt: str = ""):
        tb = s.shapes.add_textbox(Cm(MARGIN), Cm(H - 1.25), Cm(CONTENT_W), Cm(0.9))
        tf = tb.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.RIGHT
        r = p.add_run()
        r.text = txt or f"Module 6 — Techniques d'électrophorèse · diapositive {self.n}"
        r.font.size = Pt(10)
        r.font.name = FONT
        r.font.color.rgb = GREY

    # ------------------------------------------------------------- blocks
    def _textbox(self, s, x, y, w, h, lines, size=16, name="txt",
                 align=PP_ALIGN.LEFT, color=BLACK, bullet=True, bold_first=False,
                 anchor=MSO_ANCHOR.TOP, space=8):
        tb = s.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = anchor
        tf.margin_left = tf.margin_right = Cm(0.2)
        tf.margin_top = tf.margin_bottom = Cm(0.1)
        first = True
        for ln in lines:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.alignment = align
            p.space_after = Pt(space)
            p.line_spacing = 1.12
            txt = ln
            lvl = 0
            if txt.startswith("  "):
                lvl = 1
                txt = txt.strip()
            if bullet and txt and not txt.startswith(("»", "→", "•")):
                txt = ("– " if lvl else "• ") + txt
            p.level = lvl
            r = p.add_run()
            r.text = txt
            r.font.size = Pt(size - (1.5 if lvl else 0))
            r.font.name = FONT
            r.font.color.rgb = color
            if bold_first and ":" in txt:
                head, tail = txt.split(":", 1)
                p.runs[0].text = head + " :"
                p.runs[0].font.bold = True
                r2 = p.add_run()
                r2.text = tail
                r2.font.size = Pt(size - (1.5 if lvl else 0))
                r2.font.name = FONT
                r2.font.color.rgb = color
        self._register(name, x, y, w, h)
        return tb

    def _card(self, s, x, y, w, h, titre, lines, fill=LBLUE, edge=NAVY,
              tsize=17, size=14, name="card"):
        sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Cm(x), Cm(y), Cm(w), Cm(h))
        sh.fill.solid()
        sh.fill.fore_color.rgb = fill
        sh.line.color.rgb = edge
        sh.line.width = Pt(1.5)
        sh.shadow.inherit = False
        tf = sh.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Cm(0.35)
        tf.margin_top = Cm(0.25)
        tf.margin_bottom = Cm(0.2)
        tf.vertical_anchor = MSO_ANCHOR.TOP
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        p.space_after = Pt(6)
        r = p.add_run()
        r.text = titre
        r.font.size = Pt(tsize)
        r.font.bold = True
        r.font.name = FONT
        r.font.color.rgb = edge
        for ln in lines:
            p2 = tf.add_paragraph()
            p2.alignment = PP_ALIGN.LEFT
            p2.space_after = Pt(4)
            p2.line_spacing = 1.1
            r2 = p2.add_run()
            r2.text = ("• " + ln) if not ln.startswith(("→", "»", "•")) else ln
            r2.font.size = Pt(size)
            r2.font.name = FONT
            r2.font.color.rgb = BLACK
        self._register(name, x, y, w, h)
        return sh

    def _banner(self, s, x, y, w, h, txt, fill=LAMBER, edge=AMBER, size=16, bold=True):
        sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Cm(x), Cm(y), Cm(w), Cm(h))
        sh.fill.solid()
        sh.fill.fore_color.rgb = fill
        sh.line.color.rgb = edge
        sh.line.width = Pt(1.5)
        sh.shadow.inherit = False
        tf = sh.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = tf.margin_right = Cm(0.4)
        tf.margin_top = tf.margin_bottom = Cm(0.12)
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        p.line_spacing = 1.08
        r = p.add_run()
        r.text = txt
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.name = FONT
        r.font.color.rgb = BLACK
        self._register("banner", x, y, w, h)
        return sh

    def _table(self, s, x, y, w, h, headers, rows, size=12.5, name="table"):
        gt = s.shapes.add_table(len(rows) + 1, len(headers), Cm(x), Cm(y), Cm(w), Cm(h))
        tbl = gt.table
        for j, htxt in enumerate(headers):
            c = tbl.cell(0, j)
            c.text = ""
            c.fill.solid()
            c.fill.fore_color.rgb = NAVY
            c.margin_left = c.margin_right = Cm(0.15)
            c.margin_top = c.margin_bottom = Cm(0.06)
            p = c.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            r = p.add_run()
            r.text = htxt
            r.font.size = Pt(size)
            r.font.bold = True
            r.font.name = FONT
            r.font.color.rgb = WHITE
        for i, row in enumerate(rows, 1):
            for j, val in enumerate(row):
                c = tbl.cell(i, j)
                c.text = ""
                c.fill.solid()
                c.fill.fore_color.rgb = RGBColor(0xF2, 0xF6, 0xFA) if i % 2 else WHITE
                c.margin_left = c.margin_right = Cm(0.15)
                c.margin_top = c.margin_bottom = Cm(0.05)
                c.vertical_anchor = MSO_ANCHOR.MIDDLE
                p = c.text_frame.paragraphs[0]
                p.alignment = PP_ALIGN.LEFT
                r = p.add_run()
                r.text = str(val)
                r.font.size = Pt(size)
                r.font.name = FONT
                r.font.color.rgb = BLACK
                r.font.bold = (j == 0)
        self._register(name, x, y, w, h)
        return gt

    def _picture(self, s, key, x, y, w, h, caption=None):
        path = os.path.join(FIGDIR, f"{key}.png")
        if not os.path.exists(path):
            self._banner(s, x, y, w, min(h, 2.0), f"[figure {key} absente]", LRED, RED)
            return
        from PIL import Image
        iw, ih = Image.open(path).size
        ar = iw / ih
        cap_h = 0.85 if caption else 0.0
        avail_h = h - cap_h
        pw, ph = w, w / ar
        if ph > avail_h:
            ph, pw = avail_h, avail_h * ar
        px = x + (w - pw) / 2
        py = y + (avail_h - ph) / 2
        s.shapes.add_picture(path, Cm(px), Cm(py), Cm(pw), Cm(ph))
        self._register("picture", px, py, pw, ph)
        if caption:
            tb = s.shapes.add_textbox(Cm(x), Cm(y + avail_h), Cm(w), Cm(cap_h))
            tf = tb.text_frame
            tf.word_wrap = True
            tf.margin_top = tf.margin_bottom = 0
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            r = p.add_run()
            r.text = caption
            r.font.size = Pt(11)
            r.font.italic = True
            r.font.name = FONT
            r.font.color.rgb = GREY
            self._register("caption", x, y + avail_h, w, cap_h)

    # =======================================================================
    # MODELES DE DIAPOSITIVES
    # =======================================================================
    def title_slide(self):
        s = self._new(WHITE)
        band = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Cm(W), Cm(9.6))
        band.fill.solid(); band.fill.fore_color.rgb = NAVY
        band.line.fill.background(); band.shadow.inherit = False
        self._textbox(s, MARGIN, 1.4, CONTENT_W, 1.4, [META["etablissement"]], 16,
                      "etab", PP_ALIGN.CENTER, WHITE, bullet=False)
        self._textbox(s, MARGIN, 2.9, CONTENT_W, 1.2, [META["parcours"]], 15,
                      "parc", PP_ALIGN.CENTER, RGBColor(0xCF, 0xE2, 0xF3), bullet=False)
        self._textbox(s, MARGIN, 4.6, CONTENT_W, 2.2, ["MODULE 6"], 44,
                      "m", PP_ALIGN.CENTER, WHITE, bullet=False)
        self._textbox(s, MARGIN, 6.9, CONTENT_W, 1.8, ["TECHNIQUES D'ÉLECTROPHORÈSE"], 30,
                      "st", PP_ALIGN.CENTER, RGBColor(0xFF, 0xD5, 0x4F), bullet=False)
        self._card(s, MARGIN, 10.6, 15.4, 5.6, "CONTENU DU MODULE",
                   ["Forces, v = qE/f et mobilité μ = q/(6πηr)",
                    "Agarose 0,5–3 %, tamisage, TAE et TBE",
                    "ADN, ARN et protéines végétales",
                    "SDS-PAGE : le système discontinu de Laemmli",
                    "IEF, isotachophorèse, immunoélectrophorèse",
                    "Western blot, 2D-PAGE, capillaire, PFGE"], LBLUE, NAVY, 18, 14.5, "c1")
        self._card(s, MARGIN + 16.2, 10.6, 15.4, 5.6, "ORGANISATION",
                   [META["volume"], META["semestre"],
                    "8 chapitres · 12 planches figuratives",
                    "TD : 10 synthèses · 10 calculs · 20 QCM",
                    "TP : 3 séances de 3 h pour 5 binômes",
                    META["evaluation"]], LGREEN, GREEN, 18, 14.5, "c2")
        self._footer(s, "Diapositive de titre")
        return s

    def section_slide(self, numero: str, titre: str, points: list[str]):
        s = self._new(NAVY)
        self._textbox(s, MARGIN, 3.9, CONTENT_W, 2.0, [numero], 24,
                      "num", PP_ALIGN.CENTER, RGBColor(0xFF, 0xD5, 0x4F), bullet=False)
        self._textbox(s, MARGIN, 6.1, CONTENT_W, 3.2, [titre], 34,
                      "tit", PP_ALIGN.CENTER, WHITE, bullet=False)
        self._card(s, 6.0, 10.0, W - 12.0, 6.2, "AU PROGRAMME DE CETTE PARTIE",
                   points, WHITE, RGBColor(0xFF, 0xD5, 0x4F), 18, 15.5, "prog")
        self._footer(s, "Ouverture de partie")
        return s

    def bullets_slide(self, titre, sur, lines, size=17, banner=None, bcolor=("amber",)):
        s = self._new()
        self._titlebar(s, titre, sur)
        h = CONTENT_H - (1.9 if banner else 0)
        self._textbox(s, MARGIN, CONTENT_TOP, CONTENT_W, h, lines, size, "body",
                      bold_first=True)
        if banner:
            fill, edge = {"amber": (LAMBER, AMBER), "green": (LGREEN, GREEN),
                          "red": (LRED, RED), "blue": (LBLUE, NAVY),
                          "purple": (LPURPLE, PURPLE)}[bcolor[0]]
            self._banner(s, MARGIN, CONTENT_TOP + h + 0.25, CONTENT_W, 1.55, banner, fill,
                         edge, 15)
        self._footer(s)
        return s

    def twocol_slide(self, titre, sur, left, right, ltitle="", rtitle="",
                     lfill=LBLUE, ledge=NAVY, rfill=LGREEN, redge=GREEN, size=14.5):
        s = self._new()
        self._titlebar(s, titre, sur)
        cw = (CONTENT_W - 0.8) / 2
        self._card(s, MARGIN, CONTENT_TOP, cw, CONTENT_H, ltitle, left, lfill, ledge, 18,
                   size, "L")
        self._card(s, MARGIN + cw + 0.8, CONTENT_TOP, cw, CONTENT_H, rtitle, right,
                   rfill, redge, 18, size, "R")
        self._footer(s)
        return s

    def figure_slide(self, titre, sur, key, caption, side_lines=None,
                     side_title="LECTURE DE LA FIGURE"):
        s = self._new()
        self._titlebar(s, titre, sur)
        if side_lines:
            fw = CONTENT_W * 0.62
            self._picture(s, key, MARGIN, CONTENT_TOP, fw, CONTENT_H, caption)
            self._card(s, MARGIN + fw + 0.6, CONTENT_TOP, CONTENT_W - fw - 0.6, CONTENT_H,
                       side_title, side_lines, LBLUE, NAVY, 17, 14, "side")
        else:
            self._picture(s, key, MARGIN, CONTENT_TOP, CONTENT_W, CONTENT_H, caption)
        self._footer(s)
        return s

    def equation_slide(self, titre, sur, eq_lines, commentaires, note=None):
        s = self._new()
        self._titlebar(s, titre, sur)
        eq_h = 1.5 + 1.15 * len(eq_lines)
        sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Cm(MARGIN), Cm(CONTENT_TOP),
                                Cm(CONTENT_W), Cm(eq_h))
        sh.fill.solid(); sh.fill.fore_color.rgb = LBLUE
        sh.line.color.rgb = NAVY; sh.line.width = Pt(2); sh.shadow.inherit = False
        tf = sh.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_top = tf.margin_bottom = Cm(0.2)
        for i, ln in enumerate(eq_lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = PP_ALIGN.CENTER
            p.space_after = Pt(6)
            r = p.add_run()
            r.text = ln
            r.font.size = Pt(21 if len(eq_lines) <= 2 else 18)
            r.font.bold = True
            r.font.name = "Cambria Math"
            r.font.color.rgb = NAVY
        self._register("eq", MARGIN, CONTENT_TOP, CONTENT_W, eq_h)
        y = CONTENT_TOP + eq_h + 0.5
        rest = CONTENT_BOTTOM - y - (1.75 if note else 0)
        self._textbox(s, MARGIN, y, CONTENT_W, rest, commentaires, 16, "com", bold_first=True)
        if note:
            self._banner(s, MARGIN, CONTENT_BOTTOM - 1.55, CONTENT_W, 1.55, note, LAMBER,
                         AMBER, 15)
        self._footer(s)
        return s

    def table_slide(self, titre, sur, headers, rows, size=12.5, note=None):
        s = self._new()
        self._titlebar(s, titre, sur)
        h = CONTENT_H - (1.9 if note else 0)
        row_h = min(1.15, h / (len(rows) + 1))
        th = row_h * (len(rows) + 1)
        self._table(s, MARGIN, CONTENT_TOP, CONTENT_W, th, headers, rows, size)
        if note:
            self._banner(s, MARGIN, CONTENT_TOP + th + 0.4, CONTENT_W,
                         min(1.55, CONTENT_BOTTOM - CONTENT_TOP - th - 0.4), note, LAMBER,
                         AMBER, 14)
        self._footer(s)
        return s

    def reflexion_slide(self, question, pistes, reponse=None):
        s = self._new(LBLUE)
        self._titlebar(s, "Question de réflexion", "Échange en binôme — 3 minutes", NAVY)
        self._banner(s, MARGIN, CONTENT_TOP, CONTENT_W, 3.4, question, WHITE, NAVY, 20)
        y = CONTENT_TOP + 3.8
        hh = (CONTENT_BOTTOM - y) if not reponse else (CONTENT_BOTTOM - y) * 0.45
        self._card(s, MARGIN, y, CONTENT_W, hh, "PISTES DE RÉFLEXION", pistes,
                   WHITE, BLUE, 18, 15.5, "pistes")
        if reponse:
            y2 = y + hh + 0.5
            self._card(s, MARGIN, y2, CONTENT_W, CONTENT_BOTTOM - y2, "ÉLÉMENTS DE RÉPONSE",
                       reponse, LGREEN, GREEN, 18, 15.5, "rep")
        self._footer(s, "Question de réflexion")
        return s

    def recap_slide(self, titre, blocs, formule=None):
        s = self._new(LGREEN)
        self._titlebar(s, titre, "Synthèse de fin de partie", GREEN)
        n = len(blocs)
        cw = (CONTENT_W - 0.7 * (n - 1)) / n
        ch = CONTENT_H - (2.1 if formule else 0)
        for i, (t, lines) in enumerate(blocs):
            self._card(s, MARGIN + i * (cw + 0.7), CONTENT_TOP, cw, ch, t, lines,
                       WHITE, GREEN, 17, 14, f"rec{i}")
        if formule:
            self._banner(s, MARGIN, CONTENT_TOP + ch + 0.4, CONTENT_W, 1.7, formule,
                         WHITE, GREEN, 18)
        self._footer(s, "Récapitulatif de partie")
        return s

    def qcm_slide(self, idx, question, props, ok, just):
        s = self._new()
        self._titlebar(s, f"QCM {idx} — auto-évaluation", "Une seule réponse exacte")
        self._banner(s, MARGIN, CONTENT_TOP, CONTENT_W, 2.2, question, LBLUE, NAVY, 17)
        y = CONTENT_TOP + 2.5
        letters = "ABCDE"
        lines = [f"{letters[j]}.  {p}" for j, p in enumerate(props)]
        self._textbox(s, MARGIN, y, CONTENT_W, 5.6, lines, 15, "props", bullet=False)
        self._banner(s, MARGIN, y + 5.9, CONTENT_W, 1.3,
                     f"Réponse : {letters[ok]}", LGREEN, GREEN, 18)
        self._textbox(s, MARGIN, y + 7.4, CONTENT_W, CONTENT_BOTTOM - (y + 7.4),
                      [just], 14, "just", bullet=False, color=GREY)
        self._footer(s)
        return s

    def save(self, path):
        self.prs.save(path)
        print(f"  [OK] {os.path.basename(path)} — {self.n} diapositives")


# ===========================================================================
# VERIFICATION GEOMETRIQUE ANTI-CHEVAUCHEMENT
# ===========================================================================
def check_overlaps(tol: float = 0.05) -> int:
    from collections import defaultdict
    per = defaultdict(list)
    for sl, name, x, y, w, h in BOXES:
        per[sl].append((name, x, y, w, h))
    issues = 0
    for sl, items in per.items():
        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                n1, x1, y1, w1, h1 = items[i]
                n2, x2, y2, w2, h2 = items[j]
                ox = min(x1 + w1, x2 + w2) - max(x1, x2)
                oy = min(y1 + h1, y2 + h2) - max(y1, y2)
                if ox > tol and oy > tol:
                    print(f"  [!] Diapo {sl} : chevauchement {n1} / {n2} "
                          f"({ox:.2f} × {oy:.2f} cm)")
                    issues += 1
    for sl, name, x, y, w, h in BOXES:
        if x < -0.01 or y < -0.01 or x + w > W + 0.01 or y + h > H + 0.01:
            print(f"  [!] Diapo {sl} : {name} déborde de la diapositive")
            issues += 1
    print(f"  Contrôle géométrique : {len(BOXES)} cadres analysés, {issues} anomalie(s).")
    return issues


# ===========================================================================
# CONSTRUCTION DU DIAPORAMA
# ===========================================================================
def build(outdir: str) -> str:
    d = Deck()

    # ------------------------------------------------------------ ouverture
    d.title_slide()

    d.bullets_slide("Objectifs pédagogiques du module",
                    "Ce que vous saurez faire à l'issue des 20 heures",
                    [o.split(".")[0] + "." for o in META["objectifs"][:8]], 15.5,
                    banner="14 objectifs au total — la liste complète figure dans le polycopié")

    d.table_slide("Progression pédagogique", "Répartition des 20 heures",
                  ["Séance", "Contenu", "Chapitres"],
                  [["Séance 1 (CM, 2 h)", "Forces, v = qE/f, mobilité, appareillage, effet Joule",
                    "Chap. 1"],
                   ["Séance 2 (CM, 2 h)", "Agarose, tamisage, TAE/TBE, ADN, ARN, protéines "
                    "végétales", "Chap. 2–3"],
                   ["Séance 3 (CM, 2 h)", "SDS-PAGE Laemmli, IEF, isotachophorèse, "
                    "immunoélectrophorèse", "Chap. 4–5"],
                   ["Séance 4 (CM, 2 h)", "Western blot, 2D-PAGE, capillaire, PFGE, arbre "
                    "décisionnel", "Chap. 6–8"],
                   ["TD 1 à 3 (6 h)", "Synthèses, exercices de calcul, QCM commenté",
                    "Tous"],
                   ["TP 1 (3 h)", "Agarose : ADN plasmidique, PCR et ARN totaux", "TP 1"],
                   ["TP 2 (3 h)", "Extraction végétale et SDS-PAGE Laemmli", "TP 2"],
                   ["TP 3 (3 h)", "Western blot de la Rubisco et densitométrie", "TP 3"]],
                  13.0)

    # ==================================================== PARTIE 1 — CHAPITRE 1
    d.section_slide("PARTIE 1 — CHAPITRE 1",
                    "Principes physiques et appareillage",
                    ["Définition et positionnement de l'électrophorèse",
                     "Bilan des forces : F = qE contre F = 6πηrv",
                     "Vitesse v = qE/f et mobilité μ = q/(6πηr)",
                     "Facteurs influençant la mobilité · effet du pH et pI",
                     "Appareillage : générateur, cuves, refroidissement",
                     "Tampon de migration et effet Joule P = U·I = R·I²",
                     "Électro-osmose : un flux parasite à connaître"])

    d.bullets_slide("Définition et positionnement", "Chapitre 1.1",
                    ["Électrophorèse : séparation d'espèces CHARGÉES par migration "
                     "différentielle dans un champ électrique",
                     "Les anions migrent vers l'ANODE (+), les cations vers la CATHODE (−)",
                     "Différence essentielle avec la chromatographie : une seule phase, "
                     "phénomène CINÉTIQUE de transport, non un équilibre de partage",
                     "  On ne parle plus de facteur de rétention mais de MOBILITÉ",
                     "  Non de coefficient de partage mais de rapport CHARGE / TAILLE",
                     "Tiselius 1937 : électrophorèse à front mobile, prix Nobel 1948",
                     "Supports anticonvectifs à partir des années 1950 : papier, acétate de "
                     "cellulose, puis agarose et polyacrylamide",
                     "Laemmli 1970 : article le plus cité de toute la littérature biologique"],
                    16.5,
                    banner="Toute électrophorèse se définit par un QUADRUPLET : espèce et sa "
                           "charge · support et son tamisage · tampon et son pH · régime "
                           "électrique")

    d.figure_slide("Principe de l'électrophorèse", "Chapitre 1.2 — figure 1",
                   "fig01_principe_electrophorese",
                   "Figure 1 — Migration différentielle, bilan des forces et mobilité")

    d.equation_slide("Bilan des forces et vitesse de migration", "Chapitre 1.2",
                     ["F_élec = q · E              F_frot = f · v = 6π · η · r · v",
                      "À l'équilibre :   q·E = 6πηr·v",
                      "v = q·E / (6πηr)      [m·s⁻¹]"],
                     ["Force motrice : force de Coulomb, proportionnelle à la charge et au champ",
                      "Force résistante : friction de Stokes, proportionnelle à la vitesse",
                      "Le régime permanent est atteint en MOINS D'UNE MICROSECONDE : la vitesse "
                      "est constante pendant toute l'expérience",
                      "f = 6πηr est le coefficient de friction, en kg·s⁻¹",
                      "La vitesse croît avec q et E, décroît avec r et η"],
                     note="Deux espèces de MÊME rapport charge/taille migrent à la MÊME vitesse "
                          "et ne se séparent JAMAIS en solution libre")

    d.equation_slide("La mobilité électrophorétique", "Chapitre 1.3 — la grandeur de référence",
                     ["μ = v / E = q / (6πηr) = q / f",
                      "Unité SI : m²·V⁻¹·s⁻¹      (1 m²·V⁻¹·s⁻¹ = 10⁴ cm²·V⁻¹·s⁻¹)"],
                     ["Grandeur INTRINSÈQUE de l'espèce dans un milieu donné, à T et pH fixés",
                      "Indépendante de la tension appliquée et de la longueur du support",
                      "Joue en électrophorèse le rôle du facteur de rétention k' en "
                      "chromatographie : c'est la grandeur de TRANSFERT DE MÉTHODE",
                      "Valeurs usuelles pour les biomolécules : 10⁻⁹ à 10⁻⁸ m²·V⁻¹·s⁻¹",
                      "En pratique on mesure le Rf = d_bande / d_front, sans dimension"])

    d.table_slide("Mobilités de référence à 25 °C", "Chapitre 1.3 — solution libre",
                  ["Espèce", "Milieu", "μ (10⁻⁹ m²·V⁻¹·s⁻¹)", "Observation"],
                  [["H₃O⁺", "eau, dilution infinie", "362", "mécanisme de Grotthuss"],
                   ["OH⁻", "eau, dilution infinie", "205", "mécanisme de Grotthuss"],
                   ["Na⁺", "eau, dilution infinie", "51,9", "cation fortement hydraté"],
                   ["Cl⁻", "eau, dilution infinie", "79,1", "anion peu hydraté"],
                   ["Sérum-albumine bovine", "barbital pH 8,6", "≈ 6,0", "globulaire 66 kDa"],
                   ["γ-globulines", "barbital pH 8,6", "≈ 1,0", "fraction la plus lente"],
                   ["ADN double brin", "TAE pH 8,3", "≈ 30", "INDÉPENDANTE de la longueur"],
                   ["Complexe SDS-protéine", "Tris-glycine pH 8,3", "≈ 20 à 60",
                    "dépend du seul tamisage"]],
                  12.5,
                  note="Dès qu'un gel est introduit, la mobilité chute d'un à deux ordres de "
                       "grandeur et devient FONCTION DE LA TAILLE : c'est l'effet recherché")

    d.reflexion_slide(
        "Un fragment d'ADN de 100 pb et un fragment de 10 000 pb sont déposés dans une cuve "
        "sans gel, remplie de tampon TAE. Que va-t-il se passer ?",
        ["Quelle est la charge portée par chaque nucléotide au pH de travail ?",
         "Quelle est la masse moyenne d'un nucléotide dans un duplex ?",
         "Le rapport charge/masse dépend-il de la longueur du fragment ?",
         "Que devient alors la mobilité de chacun des deux fragments ?"],
        ["Chaque nucléotide porte UNE charge négative pour ≈ 330 g·mol⁻¹ : le rapport "
         "charge/masse est INDÉPENDANT de la longueur",
         "Les deux fragments migrent donc à la MÊME vitesse : aucune séparation",
         "C'est le TAMISAGE par le gel, et lui seul, qui rend la séparation possible",
         "Retenez : en solution libre l'ADN ne se sépare pas, c'est le GEL qui sépare"])

    d.bullets_slide("Cinq familles de facteurs influençant la mobilité", "Chapitre 1.5",
                    ["Liés à la MOLÉCULE : charge nette q · taille et rayon de Stokes r · forme "
                     "(f/f₀ = 1,0 pour une sphère, 1,2–1,3 pour une globulaire, > 2 pour une "
                     "fibrillaire)",
                     "Liés au TAMPON : pH (fixe l'état d'ionisation) · force ionique (comprime "
                     "la double couche) · nature des ions (conductivité, donc chaleur)",
                     "Liés au SUPPORT : nature du polymère · concentration, donc taille de pore · "
                     "homogénéité du gel",
                     "Liés au RÉGIME ÉLECTRIQUE : champ E = U/L · durée · mode de régulation",
                     "THERMIQUES : la viscosité de l'eau chute de ≈ 2,5 % par degré ; +10 °C "
                     "accroît la mobilité d'environ 25 %"],
                    16.0,
                    banner="Toute hétérogénéité thermique dans le gel produit une DÉFORMATION "
                           "des bandes — c'est le « sourire »", bcolor=("red",))

    d.equation_slide("Effet du pH : charge nette et point isoélectrique", "Chapitre 1.6",
                     ["pH < pI  ⟹  q > 0  ⟹  migration vers la CATHODE (−)",
                      "pH = pI  ⟹  q = 0  ⟹  AUCUNE migration · solubilité minimale",
                      "pH > pI  ⟹  q < 0  ⟹  migration vers l'ANODE (+)"],
                     ["Le pI est le pH pour lequel la somme algébrique des charges s'annule",
                      "Fondement de la focalisation isoélectrique (chapitre 5)",
                      "En électrophorèse de zone des protéines sériques on travaille à pH 8,6, "
                      "très supérieur à tous les pI : toutes migrent vers l'anode",
                      "L'albumine (pI 4,7) est la plus rapide : plus fort excès de charge "
                      "négative rapporté à sa taille"])

    d.table_slide("Points isoélectriques de référence", "Chapitre 1.6",
                  ["Protéine", "Origine", "M (kDa)", "pI", "Comportement à pH 8,6"],
                  [["Pepsine", "estomac de porc", "35", "≈ 1,0", "très fortement anionique"],
                   ["Sérum-albumine", "sérum bovin", "66,4", "4,7", "fraction la plus rapide"],
                   ["Ovalbumine", "blanc d'œuf", "45", "4,6", "anionique"],
                   ["Rubisco", "feuille en C3", "≈ 550", "6,0–6,3", "faiblement anionique"],
                   ["Hémoglobine A", "érythrocyte", "64,5", "6,8", "faiblement anionique"],
                   ["Myoglobine", "muscle de cheval", "17,0", "7,0", "quasi neutre, très lente"],
                   ["Ribonucléase A", "pancréas bovin", "13,7", "9,6", "CATIONIQUE → cathode"],
                   ["Cytochrome c", "cœur de cheval", "12,4", "10,2", "cationique"],
                   ["Lysozyme", "blanc d'œuf", "14,3", "11,0", "fortement cationique"]],
                  12.0)

    d.figure_slide("Appareillage et effet Joule", "Chapitre 1.7 — figure 3",
                   "fig03_appareillage_cuves",
                   "Figure 3 — Cuve horizontale, cuve verticale et modes de régulation")

    d.twocol_slide("Deux géométries de cuve", "Chapitre 1.7 — comparaison",
                   ["Support : gel d'AGAROSE 0,5–3 %",
                    "Analytes : ADN et ARN",
                    "Gel IMMERGÉ sous 2 à 5 mm de tampon",
                    "Coulage dans un moule ouvert",
                    "Tension : 5–10 V·cm⁻¹, soit 80–120 V",
                    "Durée : 30 min à 2 h",
                    "Refroidissement rarement nécessaire",
                    "Résolution moyenne (≈ 2 % en taille)",
                    "Support inerte, non toxique"],
                   ["Support : POLYACRYLAMIDE 4–20 %",
                    "Analytes : protéines (SDS, natif, IEF)",
                    "Gel entre deux plaques, 0,75–1,5 mm",
                    "Coulage entre plaques, peigne inséré",
                    "Tension : 100–200 V ou 25 mA constants",
                    "Durée : 45 min à 4 h",
                    "Refroidissement conseillé > 200 V",
                    "Résolution élevée (< 1 kDa en gradient)",
                    "Acrylamide monomère NEUROTOXIQUE et CMR"],
                   "CUVE HORIZONTALE (submarine)", "CUVE VERTICALE",
                   LBLUE, NAVY, LPURPLE, PURPLE, 14.5)

    d.bullets_slide("Le tampon de migration : trois fonctions indissociables", "Chapitre 1.8",
                    ["MAINTENIR LE pH : l'électrolyse produit H⁺ à l'anode (2 H₂O → O₂ + 4 H⁺ + "
                     "4 e⁻) et OH⁻ à la cathode (2 H₂O + 2 e⁻ → H₂ + 2 OH⁻)",
                     "ASSURER LA CONDUCTIVITÉ : sans ions mobiles, aucun courant et aucune "
                     "migration",
                     "FIXER LA FORCE IONIQUE : elle conditionne l'épaisseur de la double couche "
                     "et donc la mobilité effective",
                     "Compromis délicat sur la force ionique :",
                     "  Élevée → bandes fines MAIS conductivité et échauffement accrus",
                     "  Faible → peu de chaleur MAIS bandes étalées et pouvoir tampon insuffisant",
                     "Valeurs usuelles : 0,01 à 0,10 mol·L⁻¹"],
                    16.0)

    d.table_slide("Tampons d'électrophorèse usuels", "Chapitre 1.8",
                  ["Tampon", "Composition (1×)", "pH", "Application"],
                  [["TAE 1×", "Tris 40 mM · acétate 20 mM · EDTA 1 mM", "8,3",
                    "ADN db, gels préparatifs"],
                   ["TBE 0,5×", "Tris 45 mM · borate 45 mM · EDTA 1 mM", "8,3",
                    "petits fragments, analytique"],
                   ["MOPS 1×", "MOPS 20 mM · acétate 5 mM · EDTA 1 mM", "7,0",
                    "ARN sur agarose-formaldéhyde"],
                   ["Tris-glycine", "Tris 25 mM · glycine 192 mM · SDS 0,1 %", "8,3",
                    "SDS-PAGE de Laemmli"],
                   ["Tris-tricine", "Tris 100 mM · tricine 100 mM · SDS 0,1 %", "8,25",
                    "peptides < 20 kDa"],
                   ["Barbital", "barbital sodique 50 mM", "8,6",
                    "protéines sériques, acétate de cellulose"],
                   ["Towbin", "Tris 25 mM · glycine 192 mM · MeOH 20 %", "8,3",
                    "transfert Western en cuve"]],
                  12.5)

    d.equation_slide("Effet Joule : le facteur limitant", "Chapitre 1.9",
                     ["P = U · I = R · I² = U² / R      [W]",
                      "Champ électrique :  E = U / L      [V·cm⁻¹]"],
                     ["Chaleur PRODUITE ∝ volume du gel · chaleur ÉVACUÉE ∝ surface",
                      "Doubler l'épaisseur double la production sans améliorer l'évacuation",
                      "Quatre conséquences : sourire des bandes · élargissement par diffusion · "
                      "dénaturation des complexes non covalents · fonte du gel",
                      "D'où : gels FINS (0,75–1,5 mm) et capillaires (25–100 µm)"],
                     note="Cinq règles : ≤ 10 V·cm⁻¹ en agarose · TBE à 0,5× et non 1× · gels "
                          "fins · migration à 4 °C si natif · vérifier les bulles aux électrodes")

    d.bullets_slide("SÉCURITÉ ÉLECTRIQUE — trois règles absolues", "Chapitre 1.9",
                    ["Une cuve d'électrophorèse est un CONDUCTEUR LIQUIDE SOUS TENSION",
                     "À 100 V dans un tampon salin, le courant traversant un corps humain peut "
                     "dépasser le seuil de fibrillation ventriculaire (30 mA en continu)",
                     "COUPER le générateur AVANT toute manipulation de la cuve, y compris pour un "
                     "simple ajout de tampon",
                     "NE JAMAIS utiliser une cuve fissurée ou dont le couvercle de sécurité est "
                     "défectueux",
                     "NE JAMAIS avoir les mains humides à proximité du montage",
                     "RÈGLE DE LA MAIN UNIQUE : garder une main dans le dos, afin qu'aucun "
                     "courant ne traverse le thorax d'une main à l'autre"],
                    16.5,
                    banner="Ces règles ne sont pas négociables et conditionnent l'accès à la "
                           "paillasse en travaux pratiques", bcolor=("red",))

    d.equation_slide("Électro-osmose : un flux parasite", "Chapitre 1.10",
                     ["μ_apparente = μ_électrophorétique + μ_électro-osmotique",
                      "μ_EOF = ε · ζ / η    (Helmholtz-Smoluchowski)"],
                     ["Les charges fixes du support (sulfates de l'agarose, silanolates de la "
                      "silice) attirent des contre-ions mobiles qui entraînent tout le liquide",
                      "En AGAROSE : le FEO est dirigé vers la cathode et s'oppose à la migration "
                      "de l'ADN — perte de 5 à 15 % de mobilité",
                      "  D'où les agaroses « low EEO », dont les sulfates ont été éliminés",
                      "En CAPILLAIRE : le FEO est si intense qu'il entraîne cations, neutres ET "
                      "anions vers le détecteur — il devient une POMPE (chapitre 7)"])

    d.recap_slide("Récapitulatif — Partie 1",
                  [("LES CINQ RELATIONS",
                    ["F_élec = qE",
                     "F_frot = 6πηr·v",
                     "v = qE/(6πηr)",
                     "μ = v/E = q/(6πηr)",
                     "P = U·I = R·I²"]),
                   ("CE QUI COMMANDE",
                    ["Charge nette, fixée par le pH",
                     "Taille et forme (rayon de Stokes)",
                     "Porosité du support",
                     "Force ionique du tampon",
                     "Température (viscosité)"]),
                   ("LES PIÈGES",
                    ["Même q/M ⇒ aucune séparation",
                     "Effet Joule ⇒ sourire des bandes",
                     "TBE 1× ⇒ chaleur doublée",
                     "Électro-osmose ⇒ mobilité réduite",
                     "Sécurité : couper AVANT d'ouvrir"])],
                  formule="v = q·E / (6πηr)          μ = v / E = q / (6πηr)          "
                          "P = U · I = R · I²")

    # =============================================== PARTIE 2 — CHAPITRES 2 ET 3
    d.section_slide("PARTIE 2 — CHAPITRES 2 ET 3",
                    "Agarose, acides nucléiques et protéines végétales",
                    ["L'agarose : structure, gélification thermoréversible",
                     "Tamisage moléculaire : Ogston, reptation, reptation orientée",
                     "Choix de la concentration : de 0,3 % à 3 %",
                     "TAE ou TBE : un choix argumenté",
                     "Révélation des acides nucléiques et sécurité",
                     "ADN double brin, conformères plasmidiques, ARN dénaturant",
                     "Extraction des protéines de feuilles et de graines"])

    d.bullets_slide("L'agarose : structure et propriétés", "Chapitre 2.1",
                    ["Polysaccharide linéaire extrait d'algues rouges (Gelidium, Gracilaria)",
                     "Motif répétitif : l'agarobiose (D-galactose + 3,6-anhydro-L-galactose)",
                     "Gélification PHYSIQUE : doubles hélices puis faisceaux — donc RÉVERSIBLE",
                     "Fusion vers 85 °C · gélification vers 36 °C : large hystérésis",
                     "  Une bande peut être découpée puis récupérée par simple fusion",
                     "Agarose bas point de fusion (LMP) : gélifie à 26 °C, fond à 65 °C — "
                     "réactions enzymatiques possibles dans le gel fondu",
                     "Pores de 100 à 500 nm, contre 5 à 100 nm pour le polyacrylamide"],
                    16.5)

    d.figure_slide("Les trois régimes de migration", "Chapitre 2.2 — figure 2",
                   "fig02_forces_mobilite",
                   "Figure 2 — Ogston, reptation, reptation orientée et relation de Ferguson")

    d.equation_slide("La relation de Ferguson", "Chapitre 2.2 — diagnostic charge ou taille",
                     ["log μ = log μ₀ − K_R · T"],
                     ["μ₀ : mobilité en solution libre, extrapolée à T = 0",
                      "K_R : coefficient de retard, croissant comme le CARRÉ du rayon",
                      "T : concentration totale du gel, en % (m/v)",
                      "Deux espèces de même TAILLE et de charges différentes : droites PARALLÈLES",
                      "Deux espèces de même CHARGE et de tailles différentes : même μ₀, pentes "
                      "différentes",
                      "Deux espèces différant par les deux : les droites SE CROISENT, et l'ordre "
                      "de migration s'inverse de part et d'autre du croisement"],
                     note="Le tracé de Ferguson est l'outil qui permet de distinguer un effet de "
                          "CHARGE d'un effet de TAILLE — exercice 5 du fascicule de TD")

    d.figure_slide("Choix de la concentration d'agarose", "Chapitre 2.3 — figure 4",
                   "fig04_agarose_concentration",
                   "Figure 4 — Domaines de résolution et comparaison TAE / TBE")

    d.table_slide("Concentration d'agarose selon la taille", "Chapitre 2.3",
                  ["Agarose", "Domaine optimal", "Application typique"],
                  [["0,3 %", "5 à 60 kb", "ADN génomique non digéré, grands cosmides"],
                   ["0,5 %", "1 à 30 kb", "digestions de BAC, ADN génomique"],
                   ["0,7 %", "0,8 à 12 kb", "digestions plasmidiques, cartographie"],
                   ["1,0 %", "0,5 à 10 kb", "produits de PCR courants, contrôle de clonage"],
                   ["1,2 %", "0,4 à 7 kb", "PCR de 500 à 3 000 pb"],
                   ["1,5 %", "0,2 à 3 kb", "PCR courtes, RFLP, génotypage"],
                   ["2,0 %", "0,1 à 2 kb", "petits amplicons, microsatellites"],
                   ["3,0 %", "0,05 à 1 kb", "allèles proches — préférer la PAGE"]],
                  12.5,
                  note="Règle : viser une migration entre le TIERS et les DEUX TIERS de la "
                       "longueur du gel, seule zone où log M = f(d) est linéaire")

    d.twocol_slide("TAE ou TBE : le choix décisif", "Chapitre 2.5",
                   ["Anion : ACÉTATE (pKa 4,75)",
                    "Pouvoir tampon FAIBLE — s'épuise en 2 h",
                    "Conductivité FAIBLE → peu de chaleur",
                    "Migration ≈ 10 % plus rapide",
                    "Bonne résolution des GRANDS fragments",
                    "Médiocre en dessous de 1 kb",
                    "COMPATIBLE avec les enzymes en aval",
                    "→ gels préparatifs, clonage, > 12 kb"],
                   ["Anion : BORATE (pKa 9,24)",
                    "Pouvoir tampon ÉLEVÉ — tient > 6 h",
                    "Conductivité ÉLEVÉE → échauffement",
                    "Migration plus lente",
                    "Excellente résolution des PETITS fragments",
                    "Médiocre au-delà de 12 kb",
                    "Le borate INHIBE ligases et polymérases",
                    "→ gels analytiques, PAGE, < 1 kb"],
                   "TAE 1×", "TBE 0,5×", LBLUE, NAVY, LPURPLE, PURPLE, 15.0)

    d.bullets_slide("Ne jamais mélanger TAE et TBE", "Chapitre 2.5 — piège classique",
                    ["Le gel doit être coulé dans le MÊME tampon que celui de la cuve, à la MÊME "
                     "concentration",
                     "Un gel coulé en TAE et migré en TBE — ou l'inverse — crée une "
                     "DISCONTINUITÉ DE CONDUCTIVITÉ à l'interface gel / tampon",
                     "Conséquences observées : front de migration déformé, bandes obliques, "
                     "tailles apparentes fausses",
                     "Le même raisonnement vaut pour la concentration : ne pas migrer un gel "
                     "coulé en TBE 0,5× dans du TBE 1×"],
                    17.0,
                    banner="Vérifier systématiquement l'étiquette du bidon AVANT de remplir la "
                           "cuve — cette erreur coûte une séance entière", bcolor=("red",))

    d.table_slide("Colorants de front du tampon de charge", "Chapitre 2.6",
                  ["Colorant", "Couleur", "Migre comme (1 %)", "Migre comme (2 %)", "Remarque"],
                  [["Bleu de bromophénol", "bleu-violet", "≈ 300 pb", "≈ 150 pb",
                    "référence pour le Rf"],
                   ["Xylène cyanol FF", "bleu-cyan", "≈ 4 000 pb", "≈ 750 pb",
                    "utile pour les grands fragments"],
                   ["Orange G", "orange", "≈ 50 pb", "≈ 30 pb",
                    "devance tout, n'en masque aucun"],
                   ["Rouge de crésol", "rose-rouge", "≈ 125 pb", "≈ 60 pb",
                    "compatible avec la PCR directe"]],
                  13.0,
                  note="Un colorant qui comigre avec le fragment d'intérêt en MASQUE la "
                       "fluorescence et fausse toute quantification densitométrique")

    d.table_slide("Révélation des acides nucléiques", "Chapitre 2.7",
                  ["Agent", "λ exc / ém (nm)", "Sensibilité", "Toxicité"],
                  [["Bromure d'éthidium", "300 et 520 / 590", "1 à 5 ng",
                    "MUTAGÈNE avéré (test d'Ames)"],
                   ["GelRed / GelGreen", "290 et 520 / 595", "0,5 à 1 ng",
                    "non mutagène (Ames négatif)"],
                   ["SYBR Safe", "280 et 502 / 530", "1 à 2 ng",
                    "faible — visible en lumière bleue"],
                   ["SYBR Gold", "300 et 495 / 537", "0,02 à 0,1 ng", "faible — le plus sensible"],
                   ["Bleu de méthylène", "visible, abs. 665 nm", "50 à 100 ng",
                    "nulle — adapté à l'enseignement"],
                   ["Nitrate d'argent", "densité optique", "0,1 à 1 ng",
                    "modérée — réservé au polyacrylamide"]],
                  13.0,
                  note="UV 254 nm : kératogène et cancérogène cutané — écran facial obligatoire, "
                       "ou transilluminateur à lumière bleue 470 nm")

    d.table_slide("Diagnostic des anomalies en agarose", "Chapitre 2.8",
                  ["Anomalie", "Cause probable", "Correction"],
                  [["Bandes en sourire", "échauffement central, tension trop élevée",
                    "≤ 5 V·cm⁻¹, 4 °C, diluer le tampon"],
                   ["Traînée verticale", "surcharge, ADN dégradé ou mal digéré",
                    "diviser la charge par 5, prolonger la digestion"],
                   ["Bandes floues", "gel vieux, migration trop longue, agarose mal dissous",
                    "gel frais, arrêt aux 2/3, dissolution complète"],
                   ["ADN bloqué au puits", "très haute masse, protéines résiduelles",
                    "protéinase K, diluer, employer la PFGE"],
                   ["Bandes obliques", "gel non horizontal, électrodes déséquilibrées",
                    "niveau à bulle, vérifier les connexions"],
                   ["Aucune migration", "circuit ouvert, tampon absent",
                    "vérifier les bulles aux électrodes"],
                   ["Front très lent", "tampon épuisé (TAE après 2 h)",
                    "renouveler, recirculer, ou passer au TBE"],
                   ["Bande inattendue", "conformères plasmidiques",
                    "linéariser par une enzyme à site unique"]],
                  12.0)

    d.bullets_slide("Conformères plasmidiques : une erreur classique", "Chapitre 3.2",
                    ["Un plasmide NON DIGÉRÉ ne donne JAMAIS une bande unique",
                     "Ordre de migration, du plus rapide au plus lent :",
                     "  Superenroulé (forme I) — très compact, apparaît plus « petit » qu'il "
                     "n'est",
                     "  Linéaire (forme III) — coupure des deux brins",
                     "  Circulaire relâché (forme II) — ouvert sur un brin, très encombrant",
                     "  Multimères et concatémères",
                     "La droite log M = f(d) n'est valable que pour des fragments LINÉAIRES "
                     "double brin"],
                    16.0,
                    banner="Pour déterminer la taille réelle d'un plasmide, il faut "
                           "IMPÉRATIVEMENT le linéariser par une enzyme coupant en un site unique",
                    bcolor=("red",))

    d.table_slide("Contrôle d'intégrité des ARN totaux", "Chapitre 3.3",
                  ["Observation sur gel", "Interprétation", "Décision"],
                  [["28S et 18S nettes, rapport ≈ 2,0", "ARN intact, qualité optimale",
                    "utilisable en RT-qPCR et séquençage"],
                   ["Rapport 1,5 à 2,0", "légère dégradation", "utilisable en RT-qPCR ciblée"],
                   ["Rapport < 1,0, traînée", "dégradation par les RNases",
                    "à rejeter, refaire l'extraction"],
                   ["Traînée continue sans bande", "dégradation totale",
                    "décontaminer le matériel"],
                   ["Bande au-dessus de 28S", "contamination par l'ADN génomique",
                    "DNase I sans RNase"],
                   ["25S et 18S (végétaux)", "profil normal chez les plantes",
                    "rapport attendu ≈ 1,5 à 2,0"],
                   ["Bandes à 1,5 et 1,9 kb (feuille)", "ARNr chloroplastiques 16S et 23S",
                    "NORMAL — ne pas confondre avec une dégradation"]],
                  12.5)

    d.bullets_slide("Protéines végétales : cinq obstacles spécifiques", "Chapitre 3.4",
                    ["PAROI CELLULOSIQUE : lyse mécanique énergique obligatoire — broyage à "
                     "l'azote liquide au mortier ou broyeur à billes",
                     "VACUOLE : jusqu'à 90 % du volume cellulaire, contenu acide (pH 5–5,5) riche "
                     "en protéases — tampon à fort pouvoir tampon",
                     "COMPOSÉS PHÉNOLIQUES : oxydés en quinones qui se lient aux protéines — "
                     "traînées et brunissement ; neutralisés par la PVPP 1–2 % et un réducteur",
                     "POLYSACCHARIDES ET AMIDON : viscosité, dépôt perturbé — précipitation "
                     "TCA-acétone",
                     "RUBISCO : 30 à 60 % des protéines solubles de la feuille (LSU 55 kDa, "
                     "SSU 14 kDa) — elle SATURE le gel et masque les minoritaires"],
                    15.5,
                    banner="La Rubisco est la protéine la plus abondante de la biosphère — c'est "
                           "à la fois un repère commode et un obstacle majeur")

    d.table_slide("Tampons d'extraction selon le matériel végétal", "Chapitre 3.4",
                  ["Matériel", "Difficulté dominante", "Méthode recommandée",
                   "Additifs indispensables"],
                  [["Feuille jeune", "Rubisco, chlorophylle", "Tris-HCl 50 mM pH 7,5",
                    "PVPP 2 %, DTT, PMSF"],
                   ["Feuille âgée / arbre", "phénols, tanins", "TCA-acétone",
                    "PVPP 5 %, ascorbate, 2-ME"],
                   ["Graine oléagineuse", "lipides", "hexane puis TCA-acétone",
                    "délipidation obligatoire"],
                   ["Graine amylacée", "amidon, gluténines", "extraction d'Osborne",
                    "SDS 2 % + urée 6 M"],
                   ["Légumineuse", "globulines majoritaires", "phosphate 50 mM + NaCl 0,5 M",
                    "inhibiteurs de protéases"],
                   ["Racine, tubercule", "amidon, faible teneur", "phénol saturé pH 8,0",
                    "acétate d'ammonium méthanolique"],
                   ["Fruit mûr", "acidité, pectines, sucres", "TCA-acétone",
                    "PVPP, fort pouvoir tampon"]],
                  12.0)

    d.recap_slide("Récapitulatif — Partie 2",
                  [("AGAROSE",
                    ["Gélification physique réversible",
                     "Pores de 100 à 500 nm",
                     "0,3 % → 60 kb · 3 % → 50 pb",
                     "Règle : migrer entre 1/3 et 2/3",
                     "Ferguson : charge ou taille ?"]),
                   ("TAMPONS",
                    ["TAE : préparatif, grands, enzymes",
                     "TBE : analytique, petits, longs",
                     "Ne JAMAIS mélanger les deux",
                     "MOPS pH 7,0 pour l'ARN",
                     "Colorant de front ≠ analyte"]),
                   ("MATRICE VÉGÉTALE",
                    ["Paroi → azote liquide",
                     "Phénols → PVPP + réducteur",
                     "Amidon → TCA-acétone",
                     "Rubisco → 30 à 60 % du total",
                     "Protéases → inhibiteurs + glace"])],
                  formule="log₁₀(taille) = a − b · Rf          "
                          "Rf = d_bande / d_front          valable pour l'ADN LINÉAIRE seulement")

    # =============================================== PARTIE 3 — CHAPITRES 4 ET 5
    d.section_slide("PARTIE 3 — CHAPITRES 4 ET 5",
                    "SDS-PAGE, focalisation isoélectrique et méthodes apparentées",
                    ["Le polyacrylamide : %T, %C et toxicité de l'acrylamide",
                     "Le SDS : linéarisation et charge proportionnelle à la masse",
                     "Le système discontinu de Laemmli et l'effet d'empilement",
                     "Coloration et détermination des masses molaires",
                     "Focalisation isoélectrique et gradients immobilisés",
                     "Isotachophorèse et immunoélectrophorèse",
                     "Situation par rapport aux techniques planaires (CCM)"])

    d.equation_slide("Le polyacrylamide : deux paramètres", "Chapitre 4.1",
                     ["%T = (m_acrylamide + m_bis) / V_total × 100      [% m/v]",
                      "%C = m_bis / (m_acrylamide + m_bis) × 100      [%]"],
                     ["Copolymérisation radicalaire acrylamide + N,N'-méthylène-bis-acrylamide",
                      "Amorçage par le persulfate d'ammonium (APS), catalyse par le TEMED",
                      "%T commande la TAILLE DES PORES : plus il est élevé, plus le tamisage est "
                      "sévère",
                      "%C fixé à 2,6 % en général (rapport acrylamide/bis de 37,5:1)",
                      "Curiosité : la taille de pore passe par un MINIMUM vers %C = 5 % ; au-delà "
                      "la réticulation excessive la fait réaugmenter"],
                     note="Tout gel doit être décrit par son couple (%T, %C) — c'est une exigence "
                          "de reproductibilité et de publication")

    d.bullets_slide("TOXICITÉ DE L'ACRYLAMIDE", "Chapitre 4.1 — sécurité renforcée",
                    ["Le MONOMÈRE est une NEUROTOXINE CUMULATIVE (neuropathie périphérique)",
                     "Classé cancérogène 1B et mutagène 1B au sens du règlement CLP",
                     "ABSORBÉ PAR VOIE CUTANÉE — les gants ne sont pas facultatifs",
                     "Le POLYMÈRE est inerte, mais tout gel contient 0,1 à 0,5 % de monomère "
                     "résiduel : un gel polymérisé se manipule aussi avec des gants",
                     "Privilégier les solutions commerciales prêtes à l'emploi plutôt que la "
                     "poudre ; en cas de pesée, hotte et masque FFP3",
                     "Élimination en filière de déchets chimiques CMR — jamais aux ordures"],
                    16.5,
                    banner="Ne JAMAIS manipuler un gel de polyacrylamide à mains nues, même "
                           "polymérisé", bcolor=("red",))

    d.table_slide("Choix du pourcentage de polyacrylamide", "Chapitre 4.1",
                  ["%T (résolution)", "Domaine de séparation", "Application typique"],
                  [["6 %", "60 – 400 kDa", "très grandes protéines, myosine, spectrine"],
                   ["8 %", "40 – 200 kDa", "immunoglobulines entières"],
                   ["10 %", "20 – 120 kDa", "usage général, le plus courant"],
                   ["12 %", "12 – 70 kDa", "masse moyenne, sous-unités de la Rubisco"],
                   ["15 %", "8 – 50 kDa", "petites protéines, SSU, histones"],
                   ["18 %", "5 – 30 kDa", "peptides, insuline, lysozyme"],
                   ["Gradient 4–15 %", "5 – 250 kDa", "échantillon de composition inconnue"],
                   ["Tris-tricine 16,5 %", "1 – 20 kDa", "peptides — résolution optimale"]],
                  12.5)

    d.figure_slide("Le système de Laemmli", "Chapitre 4.3 — figure 5",
                   "fig05_sds_page_laemmli",
                   "Figure 5 — Action du SDS, effet d'empilement et droite log M = f(Rf)")

    d.bullets_slide("Le SDS : trois effets simultanés", "Chapitre 4.2",
                    ["DÉNATURE : les chaînes hydrocarbonées s'insèrent dans le cœur hydrophobe et "
                     "détruisent les structures tertiaire et quaternaire",
                     "CHARGE PROPORTIONNELLEMENT À LA MASSE : fixation de 1,4 g de SDS par gramme "
                     "de protéine, soit ≈ 1 molécule pour 2 résidus",
                     "  La charge intrinsèque devient NÉGLIGEABLE devant celle du détergent",
                     "IMPOSE UNE CONFORMATION COMMUNE : bâtonnet allongé de longueur "
                     "proportionnelle au nombre de résidus",
                     "Conséquence : toutes les protéines ont le MÊME rapport charge/masse",
                     "  ⇒ comme pour l'ADN, seul le TAMISAGE sépare — et il sépare par la MASSE"],
                    16.0,
                    banner="log₁₀(M) = a − b · Rf      domaine de linéarité : 0,15 < Rf < 0,85")

    d.twocol_slide("Les deux gels du système de Laemmli", "Chapitre 4.3",
                   ["Concentration : 4 à 5 %T",
                    "Tampon : Tris-HCl 0,125 M",
                    "pH 6,8",
                    "Hauteur : 1 à 1,5 cm au-dessus des puits",
                    "Grande taille de pore : AUCUN tamisage",
                    "Rôle : EMPILER l'échantillon",
                    "Glycine essentiellement ZWITTERIONIQUE",
                    "Traversée en 10 à 15 min"],
                   ["Concentration : 8 à 15 %T (ou gradient)",
                    "Tampon : Tris-HCl 0,375 M",
                    "pH 8,8",
                    "Hauteur : 5 à 8 cm",
                    "Petite taille de pore : tamisage SÉLECTIF",
                    "Rôle : SÉPARER par la masse molaire",
                    "Glycine ANIONIQUE, très mobile",
                    "Traversée en 45 min à 3 h"],
                   "GEL DE CONCENTRATION (stacking)", "GEL DE RÉSOLUTION (running)",
                   LAMBER, AMBER, LBLUE, NAVY, 15.0)

    d.equation_slide("Mécanisme de l'empilement", "Chapitre 4.4 — isotachophorèse transitoire",
                     ["μ_chlorure  >  μ_complexes SDS-protéine  >  μ_glycine (pH 6,8)",
                      "v = μ₁·E₁ = μ₂·E₂ = μ₃·E₃   ⟹   E d'autant plus FORT que μ est FAIBLE"],
                     ["À pH 6,8 (≪ pKa 9,6) la glycine est ZWITTERIONIQUE : mobilité effondrée — "
                      "c'est l'ion TRAÎNANT",
                      "Le chlorure du Tris-HCl est totalement dissocié : c'est l'ion MENEUR",
                      "Les protéines, de mobilité intermédiaire, sont prises en sandwich",
                      "Le champ s'AUTO-AJUSTE : une protéine en retard entre dans le champ fort "
                      "et est accélérée ; en avance, dans le champ faible et est ralentie",
                      "Résultat : un disque de quelques dizaines de µm — gain de résolution "
                      "d'un facteur 10 à 20"],
                     note="À pH 8,8 la glycine se déprotone, dépasse les protéines et libère "
                          "l'empilement : le TAMISAGE prend le relais")

    d.figure_slide("Isotachophorèse : le mécanisme général", "Chapitre 5.4 — figure 10",
                   "fig10_isotachophorese",
                   "Figure 10 — Zones jointives, champ auto-ajusté et auto-correction")

    d.table_slide("Le tampon de charge de Laemmli", "Chapitre 4.5 — rôle de chaque constituant",
                  ["Constituant", "Concentration finale", "Rôle"],
                  [["Tris-HCl pH 6,8", "62,5 mM", "impose le pH du gel de concentration au dépôt"],
                   ["SDS", "2 % (m/v)", "dénature et charge proportionnellement à la masse"],
                   ["Glycérol", "10 % (v/v)", "alourdit l'échantillon : il tombe dans le puits"],
                   ["2-mercaptoéthanol ou DTT", "5 % ou 100 mM", "réduit les ponts disulfure"],
                   ["Bleu de bromophénol", "0,01 % (m/v)", "colorant de front, permet le Rf"]],
                  13.5,
                  note="Chauffage 5 min à 95 °C — MAIS 10 min à 37 °C seulement pour les "
                       "protéines membranaires polytopiques, qui agrègent irréversiblement")

    d.table_slide("Conditions réductrices et non réductrices", "Chapitre 4.5",
                  ["Protéine", "Structure", "M réduite", "M non réduite", "Interprétation"],
                  [["Immunoglobuline G", "2 chaînes H + 2 L", "50 et 25 kDa", "≈ 150 kDa",
                    "ponts disulfure intercaténaires"],
                   ["Insuline", "chaînes A et B liées", "3,4 et 2,3 kDa", "5,7 kDa",
                    "deux ponts interchaînes"],
                   ["Albumine sérique", "17 ponts internes", "66 kDa", "≈ 60 kDa",
                    "reste compacte, migre plus vite"],
                   ["Lysozyme", "4 ponts internes", "14,3 kDa", "≈ 13 kDa", "même phénomène"],
                   ["Rubisco", "8 LSU + 8 SSU", "55 et 14 kDa", "55 et 14 kDa",
                    "assemblage NON covalent : le SDS suffit"]],
                  12.5)

    d.table_slide("Méthodes de coloration des protéines", "Chapitre 4.7",
                  ["Méthode", "Sensibilité", "Durée", "Linéarité", "Compatible MS"],
                  [["Coomassie R-250", "50 – 100 ng", "2 – 4 h", "10 – 100 µg",
                    "oui après décoloration"],
                   ["Coomassie G-250 colloïdal", "10 – 30 ng", "1 – 2 h", "bonne (2 décades)",
                    "excellente"],
                   ["Argent classique", "0,5 – 1 ng", "2 – 3 h", "mauvaise (< 1 décade)",
                    "non (glutaraldéhyde)"],
                   ["Argent compatible MS", "1 – 5 ng", "2 h", "mauvaise", "oui"],
                   ["SYPRO Ruby", "1 – 2 ng", "3 h à une nuit", "excellente (3 décades)", "oui"],
                   ["Stain-Free (trihalo)", "5 – 10 ng", "5 min", "bonne", "oui"],
                   ["Ponceau S (membrane)", "200 – 500 ng", "5 min", "faible",
                    "oui — réversible"]],
                  12.5,
                  note="Pour une étude QUANTITATIVE : Coomassie colloïdal ou SYPRO Ruby. "
                       "L'argent est très sensible mais son domaine linéaire est trop court")

    d.reflexion_slide(
        "Une glycoprotéine membranaire de 60 kDa de masse polypeptidique apparaît à 90 kDa sur "
        "votre gel. Comment expliquer cet écart de 50 %, et comment le démontrer ?",
        ["Les chaînes glycanniques fixent-elles du SDS ?",
         "Qu'apportent-elles alors : de la masse, de la charge, ou les deux ?",
         "Quel est l'effet sur le rapport charge/masse du complexe ?",
         "Quelle enzyme permettrait de tester l'hypothèse expérimentalement ?"],
        ["Les glycanes, très hydrophiles, NE fixent PAS de SDS : ils ajoutent de la masse et du "
         "volume sans ajouter de charge",
         "Le rapport charge/masse diminue, la migration est ralentie, la masse est SURESTIMÉE",
         "Test décisif : traitement par la PNGase F, qui clive les N-glycanes — la bande doit "
         "descendre d'une valeur correspondant à la masse retirée",
         "Rappel : la SDS-PAGE mesure une masse APPARENTE, jamais une masse absolue"])

    d.table_slide("Écarts entre masse apparente et masse théorique", "Chapitre 4.8",
                  ["Phénomène", "Effet", "Exemple", "Diagnostic"],
                  [["Glycosylation", "surestimation 10 à 50 %", "glycoprotéines membranaires",
                    "PNGase F : la bande descend"],
                   ["Phosphorylation multiple", "surestimation 1 à 5 kDa", "signalisation",
                    "phosphatase alcaline"],
                   ["Excès de résidus acides", "surestimation", "protéines très acides",
                    "comparer à la séquence"],
                   ["Excès de résidus basiques", "sous-estimation", "histones, protamines",
                    "employer un gel Tris-tricine"],
                   ["Domaines transmembranaires", "sous-estimation 10 à 20 %", "transporteurs",
                    "fixation anormale du SDS"],
                   ["Ponts disulfure non réduits", "sous-estimation", "albumine, lysozyme",
                    "comparer réduit / non réduit"],
                   ["Protéolyse partielle", "bandes plus légères", "extraits végétaux",
                    "inhibiteurs de protéases"],
                   ["Agrégation", "bande piégée au puits", "membranaires surchauffées",
                    "chauffer à 37 °C, non 95 °C"]],
                  12.0)

    d.table_slide("Les variantes de la PAGE", "Chapitre 4.9",
                  ["Variante", "Conditions", "Information obtenue"],
                  [["SDS-PAGE réductrice", "SDS + DTT, 95 °C", "masse des chaînes polypeptidiques"],
                   ["SDS-PAGE non réductrice", "SDS sans réducteur", "masse des assemblages liés"],
                   ["PAGE native", "sans SDS ni réducteur", "charge, taille et forme natives"],
                   ["Blue-Native PAGE", "Coomassie G comme donneur de charge",
                    "complexes membranaires intacts"],
                   ["Tris-tricine", "tampon tricine, gel 16,5 %", "peptides de 1 à 20 kDa"],
                   ["Gradient 4–20 %", "gradient de porosité", "large gamme en une migration"],
                   ["Zymogramme", "substrat copolymérisé", "activité enzymatique in situ"],
                   ["Urée-PAGE", "urée 7 M, sans SDS", "ARN et oligonucléotides"],
                   ["Gel-retard (EMSA)", "PAGE native 5 %, 4 °C", "interaction protéine-ADN"]],
                  12.0)

    d.figure_slide("La focalisation isoélectrique", "Chapitre 5.1 — figure 6",
                   "fig06_ief_gradient_ph",
                   "Figure 6 — Gradient de pH, auto-focalisation et comparaison des régimes")

    d.bullets_slide("IEF : la seule technique dont la résolution s'AMÉLIORE", "Chapitre 5.1",
                    ["Gradient de pH stable entre l'anode (acide) et la cathode (basique)",
                     "Une protéine migre jusqu'à la position où pH = pI, où sa charge s'annule",
                     "Processus d'ÉQUILIBRE et non de transport : la position ne dépend pas du "
                     "temps",
                     "AUTO-CORRECTEUR : toute molécule qui diffuse hors de sa bande se RECHARGE "
                     "et est ramenée à sa position",
                     "  Vers l'anode → milieu plus acide → charge + → retour vers la cathode",
                     "  Vers la cathode → milieu plus basique → charge − → retour vers l'anode",
                     "Résolution atteinte : 0,01 unité de pI — suffisant pour séparer des "
                     "isoformes ne différant que par UN groupement phosphate"],
                    15.5,
                    banner="On quantifie une focalisation en VOLTS-HEURES cumulés, et non en "
                           "durée : 20 000 à 60 000 V·h selon la longueur de la bandelette")

    d.table_slide("Choix d'une bandelette IPG", "Chapitre 5.2",
                  ["Gamme de pH", "Longueur", "Résolution en pI", "Application", "Charge"],
                  [["3 – 10 linéaire", "7 cm", "≈ 0,1 unité", "mise au point, criblage",
                    "50 – 150 µg"],
                   ["3 – 10 non linéaire", "18 cm", "≈ 0,05 unité", "carte protéomique globale",
                    "300 – 500 µg"],
                   ["4 – 7 linéaire", "18 cm", "≈ 0,02 unité", "protéome soluble majoritaire",
                    "300 – 800 µg"],
                   ["6 – 11 linéaire", "18 cm", "≈ 0,03 unité", "protéines basiques",
                    "200 – 400 µg"],
                   ["4,5 – 5,5 (zoom)", "24 cm", "≈ 0,005 unité", "isoformes phosphorylées",
                    "1 – 2 mg"],
                   ["3 – 11 non linéaire", "24 cm", "≈ 0,04 unité", "cartographie préparative",
                    "1 – 3 mg"]],
                  12.5)

    d.bullets_slide("IEF : trois pièges à connaître", "Chapitre 5.3",
                    ["LES SELS : au-delà de 10 mM, courant excessif, échauffement local, brûlure "
                     "du gel — dessaler impérativement (TCA-acétone, colonne)",
                     "L'URÉE CHAUFFÉE : au-delà de 30 °C elle libère de l'isocyanate qui "
                     "CARBAMYLE les amines, décale le pI et crée des chaînes horizontales "
                     "d'artefacts",
                     "LA FOCALISATION INCOMPLÈTE : bandes floues et positions de pI fausses — "
                     "cumuler suffisamment de volts-heures",
                     "Solubilité au pI : elle est MINIMALE précisément où la protéine se "
                     "focalise — d'où urée 7 M, thiourée 2 M et CHAPS 2–4 %",
                     "Le SDS est RIGOUREUSEMENT PROSCRIT en IEF : il masquerait la charge propre"],
                    16.0)

    d.table_slide("Les trois régimes électrophorétiques", "Chapitre 5.4 — vue d'ensemble",
                  ["Critère", "Électrophorèse de zone", "Isotachophorèse", "IEF"],
                  [["Tampon", "unique et homogène", "discontinu (meneur + terminal)",
                    "gradient de pH"],
                   ["Nature", "transport cinétique", "transport à vitesse commune", "ÉQUILIBRE"],
                   ["Résultat", "zones séparées", "zones JOINTIVES", "bandes focalisées"],
                   ["Avec le temps", "s'élargit (diffusion)", "état stationnaire stable",
                    "S'AFFINE"],
                   ["Grandeur mesurée", "mobilité ou Rf", "LONGUEUR de zone", "pI"],
                   ["Quantification", "aire du pic", "longueur de la zone", "intensité"],
                   ["Effet de concentration", "aucun (dilution)", "AUTO-CONCENTRATION",
                    "concentration au pI"],
                   ["Application", "SDS-PAGE, agarose", "préconcentration, ions",
                    "protéomique, isoformes"]],
                  12.0)

    d.table_slide("Les variantes de l'immunoélectrophorèse", "Chapitre 5.5",
                  ["Technique", "Principe", "Résultat", "Application"],
                  [["Ouchterlony", "diffusion passive en agarose", "arcs de précipitation",
                    "comparaison qualitative"],
                   ["Grabar-Williams", "électrophorèse puis diffusion", "arcs elliptiques",
                    "protéines sériques"],
                   ["Laurell (en fusée)", "migration dans un gel à anticorps",
                    "pics dont la HAUTEUR ∝ concentration", "dosage QUANTITATIF"],
                   ["Croisée (2D)", "1ʳᵉ dim. classique, 2ᵈᵉ dans un gel à Ac",
                    "pics dont l'AIRE ∝ quantité", "profil complexe"],
                   ["Immunofixation", "électrophorèse puis antisérums", "bande fixée puis colorée",
                    "typage des Ig monoclonales"],
                   ["Contre-immunoélectrophorèse", "antigène et Ac migrent l'un vers l'autre",
                    "ligne en 30 à 60 min", "diagnostic rapide"]],
                  12.0)

    d.table_slide("CCM et électrophorèse planaire", "Chapitre 5.6 — ne pas confondre",
                  ["Critère", "Chromatographie sur couche mince", "Électrophorèse en gel"],
                  [["Force motrice", "CAPILLARITÉ de la phase mobile", "CHAMP ÉLECTRIQUE appliqué"],
                   ["Mécanisme", "partage ou adsorption, deux phases", "différence de MOBILITÉ"],
                   ["Grandeur de séparation", "polarité, affinité", "rapport CHARGE / TAILLE"],
                   ["Analytes typiques", "petites molécules (< 1 000 Da)", "macromolécules chargées"],
                   ["Support", "silice, alumine, cellulose, RP-18", "agarose, polyacrylamide"],
                   ["Résultat", "Rf = d_soluté / d_front de solvant", "Rf = d_bande / d_colorant"],
                   ["Espèces NEUTRES", "séparées normalement", "NON séparées (charge nulle)"],
                   ["Durée", "20 à 45 min", "30 min à 4 h"]],
                  12.0,
                  note="Ingram 1957 : carte peptidique 2D (électrophorèse + chromatographie) — "
                       "première démonstration qu'une maladie génétique résulte d'une mutation "
                       "ponctuelle")

    d.recap_slide("Récapitulatif — Partie 3",
                  [("SDS-PAGE",
                    ["1,4 g SDS par g de protéine",
                     "%T commande la taille de pore",
                     "Concentration 4–5 % pH 6,8",
                     "Résolution 8–15 % pH 8,8",
                     "log M = a − b·Rf (0,15–0,85)"]),
                   ("EMPILEMENT",
                    ["Cl⁻ meneur, glycine traînante",
                     "Isotachophorèse transitoire",
                     "Champ auto-ajusté, correcteur",
                     "Gain de résolution × 10 à 20",
                     "Levé par le passage à pH 8,8"]),
                   ("IEF ET APPARENTÉES",
                    ["IEF : équilibre, s'affine",
                     "pI = grandeur intrinsèque",
                     "IPG : 0,01 unité de pI",
                     "Isotacho. : zones jointives",
                     "Laurell : hauteur ∝ concentration"])],
                  formule="Masse APPARENTE, jamais absolue : incertitude de ±5 à 10 %, jusqu'à "
                          "50 % pour une glycoprotéine")

    # =============================================== PARTIE 4 — CHAPITRES 6 À 8
    d.section_slide("PARTIE 4 — CHAPITRES 6 À 8",
                    "Western blot, 2D-PAGE, capillaire, PFGE et stratégie analytique",
                    ["Le Western blot : transfert, membranes, immunodétection",
                     "Saturation, anticorps et révélation ECL",
                     "Quantification et contrôles de charge",
                     "2D-PAGE : orthogonalité et capacité de pics",
                     "Électrophorèse capillaire : CZE, CGE, MEKC, cIEF",
                     "Électrophorèse en champ pulsé (PFGE)",
                     "Arbre décisionnel, validation et perspectives"])

    d.figure_slide("Le Western blot", "Chapitre 6.2 — figure 7",
                   "fig07_western_blot",
                   "Figure 7 — Sandwich de transfert, immunodétection et linéarité de l'ECL")

    d.bullets_slide("La famille des blots", "Chapitre 6.1",
                    ["Southern blot (1975) : ADN sur agarose, sonde nucléique marquée",
                     "Northern blot (1977) : ARN sur agarose dénaturant, sonde nucléique",
                     "WESTERN BLOT (Towbin 1979, Burnette 1981) : protéines sur polyacrylamide, "
                     "révélation par ANTICORPS",
                     "Southwestern (1980) : protéines liant l'ADN, sonde ADN marquée",
                     "Far-Western (1990) : protéine partenaire marquée comme sonde",
                     "Le nom vient d'un jeu de mots sur celui d'Edwin Southern",
                     "Pourquoi transférer ? Un gel est un mauvais support d'immunodétection : les "
                     "anticorps (150 kDa) y diffusent très mal et le gel est fragile"],
                    16.0)

    d.table_slide("Modalités de transfert", "Chapitre 6.2 — comparaison critique",
                  ["Critère", "Cuve (tank, humide)", "Semi-sec", "Cassette rapide"],
                  [["Tampon", "1 à 4 L de Towbin", "20 à 50 mL", "5 mL propriétaire"],
                   ["Champ", "faible (≈ 3 V·cm⁻¹)", "élevé (≈ 15 V·cm⁻¹)", "très élevé"],
                   ["Durée", "1 h à 100 V, ou une nuit", "15 à 45 min", "3 à 10 min"],
                   ["Refroidissement", "INDISPENSABLE", "non nécessaire", "intégré"],
                   ["Efficacité > 150 kDa", "excellente", "médiocre", "bonne"],
                   ["Efficacité < 20 kDa", "risque de traversée", "bonne", "bonne"],
                   ["Reproductibilité", "excellente", "bonne", "excellente"],
                   ["Coût par transfert", "faible", "faible", "élevé"],
                   ["Indication", "grandes protéines, quantification", "routine, haut débit",
                    "urgence"]],
                  12.0)

    d.bullets_slide("La règle absolue du montage", "Chapitre 6.2",
                    ["Ordre du sandwich, du côté CATHODE vers le côté ANODE :",
                     "  éponge → papier Whatman → GEL → MEMBRANE → papier Whatman → éponge",
                     "Les complexes SDS-protéine sont CHARGÉS NÉGATIVEMENT : ils migrent vers "
                     "l'anode et doivent rencontrer la membrane sur leur trajet",
                     "Inverser gel et membrane envoie toutes les protéines dans le tampon — "
                     "l'expérience est irrécupérable",
                     "Chasser TOUTES les bulles au rouleau, du centre vers les bords : une bulle "
                     "laisse une zone circulaire sans signal",
                     "Le méthanol du tampon de Towbin élimine le SDS et prévient le gonflement, "
                     "mais RALENTIT le transfert des grandes protéines"],
                    16.0,
                    banner="> 100 kDa : méthanol réduit à 10 % et ajout de 0,05–0,1 % de SDS · "
                           "< 20 kDa : membrane de porosité 0,2 µm", bcolor=("blue",))

    d.twocol_slide("Nitrocellulose ou PVDF ?", "Chapitre 6.3",
                   ["Fixation hydrophobe et électrostatique",
                    "Capacité : 80 à 100 µg·cm⁻²",
                    "Prémouillage : eau ou tampon directement",
                    "FRAGILE, cassante à sec",
                    "Fond non spécifique faible",
                    "Stripping : 1 à 2 fois maximum",
                    "Séquençage N-terminal : NON",
                    "Coût faible"],
                   ["Fixation hydrophobe forte",
                    "Capacité : 150 à 200 µg·cm⁻²",
                    "MÉTHANOL 100 % OBLIGATOIRE 30 s",
                    "Robuste et souple",
                    "Fond un peu plus élevé",
                    "Stripping : 3 à 5 fois possible",
                    "Séquençage d'Edman : OUI",
                    "Coût modéré"],
                   "NITROCELLULOSE", "PVDF", LBLUE, NAVY, LPURPLE, PURPLE, 15.0)

    d.bullets_slide("Saturation : le choix de l'agent n'est pas indifférent", "Chapitre 6.4",
                    ["LAIT ÉCRÉMÉ 5 % : agent par défaut, peu coûteux, très efficace",
                     "MAIS il contient de la caséine (une PHOSPHOprotéine), de la phosphatase "
                     "alcaline endogène et de la BIOTINE",
                     "  ⇒ PROSCRIT pour toute détection de phosphoprotéine (anti-phospho)",
                     "  ⇒ PROSCRIT avec les systèmes streptavidine-biotine",
                     "BSA 5 % : le choix obligatoire pour les phospho-anticorps",
                     "Sérum normal de l'espèce du secondaire à 5 % : réduit fortement le fond",
                     "L'agent saturant doit être le MÊME dans le tampon de saturation et dans "
                     "les tampons de dilution des anticorps"],
                    16.0,
                    banner="Contrôler le transfert au ROUGE PONCEAU avant toute "
                           "immunodétection — cette image est aujourd'hui exigée par les revues")

    d.table_slide("Systèmes de révélation", "Chapitre 6.5",
                  ["Système", "Marqueur", "Substrat", "Sensibilité", "Domaine linéaire"],
                  [["ECL standard", "peroxydase HRP", "luminol + H₂O₂", "1 – 10 pg",
                    "1 à 1,5 décade"],
                   ["ECL haute sensibilité", "peroxydase HRP", "luminol amélioré", "0,05 – 0,5 pg",
                    "1 décade"],
                   ["Chromogène DAB", "peroxydase HRP", "diaminobenzidine", "0,5 – 1 ng",
                    "très faible"],
                   ["Chromogène BCIP/NBT", "phosphatase alcaline", "BCIP + NBT", "0,1 – 0,5 ng",
                    "faible"],
                   ["Fluorescence IR", "fluorophore IRDye", "aucun", "10 – 50 pg",
                    "3 à 4 DÉCADES"],
                   ["Radioactivité", "¹²⁵I", "aucun", "1 – 10 pg", "3 décades"]],
                  13.0,
                  note="La fluorescence infrarouge permet en outre le MULTIPLEXAGE : cible et "
                       "contrôle de charge sur la même membrane, sans stripping")

    d.table_slide("Contrôles de charge : choix et limites", "Chapitre 6.6",
                  ["Contrôle", "M (kDa)", "Avantage", "Limite"],
                  [["β-actine", "42", "très abondante, Ac universels",
                    "varie selon tissu, traitement, confluence"],
                   ["GAPDH", "36", "abondante, peu coûteuse",
                    "induite par l'hypoxie, le glucose, certains cancers"],
                   ["α-tubuline", "50", "stable dans de nombreux modèles",
                    "varie au cours du cycle cellulaire"],
                   ["Histone H3", "17", "contrôle de fraction nucléaire",
                    "inadaptée aux extraits totaux"],
                   ["Rubisco LSU (végétaux)", "55", "extrêmement abondante en feuille",
                    "varie avec l'éclairement et l'âge"],
                   ["Protéine totale (Stain-Free)", "—", "reflète la charge réelle",
                    "exige un imageur adapté — RECOMMANDÉ par les revues"]],
                  12.5,
                  note="Le contrôle doit être révélé sur la MÊME membrane et la MÊME migration "
                       "que la cible — un gel parallèle est une faute méthodologique")

    d.table_slide("Diagnostic des anomalies de Western blot", "Chapitre 6.6",
                  ["Anomalie", "Cause probable", "Correction"],
                  [["Aucun signal", "transfert inversé, Ac inactif, cible absente",
                    "vérifier le Ponceau, tester un contrôle positif"],
                   ["Fond général intense", "saturation courte, lavages écourtés, 2ᵈ Ac concentré",
                    "saturer 2 h, laver 4 × 10 min, diluer au 1/20 000"],
                   ["Taches noires", "bulles, agrégats de lait, doigts sur la membrane",
                    "filtrer le lait, rouleau, manipuler à la pince"],
                   ["Bandes multiples", "protéolyse, isoformes, réaction croisée",
                    "inhibiteurs, contrôle par extinction (siRNA/KO)"],
                   ["Bande blanche au centre", "SATURATION du signal ECL",
                    "réduire l'exposition et la quantité de primaire"],
                   ["Signal aux bords seulement", "sandwich mal serré, bulles au centre",
                    "remonter le sandwich, passer le rouleau"],
                   ["Signal dans toutes les pistes", "contamination du secondaire",
                    "tester le secondaire seul"]],
                  12.0)

    d.bullets_slide("Un Western blot valide exige QUATRE éléments", "Chapitre 6.6 — à retenir",
                    ["Un MARQUEUR DE MASSE PRÉTEINT visible sur l'image finale",
                     "Un CONTRÔLE DE CHARGE révélé sur la MÊME membrane",
                     "Un CONTRÔLE NÉGATIF de spécificité : secondaire seul, ou mieux, un "
                     "échantillon invalidé pour le gène (KO ou siRNA)",
                     "Une IMAGE NON SATURÉE, acquise en série de temps d'exposition croissants",
                     "L'absence d'UN SEUL de ces quatre éléments suffit à invalider la conclusion",
                     "Le reste — la beauté de la bande — n'est que cosmétique"],
                    17.0,
                    banner="Cinq conditions pour une quantification défendable : linéarité "
                           "vérifiée · aucun pixel saturé · normalisation · réplication "
                           "biologique · image brute conservée", bcolor=("green",))

    d.figure_slide("L'électrophorèse bidimensionnelle", "Chapitre 7.1 — figure 8",
                   "fig08_2d_page",
                   "Figure 8 — Enchaînement IEF puis SDS-PAGE, carte protéomique et artefacts")

    d.equation_slide("2D-PAGE : la puissance de l'orthogonalité", "Chapitre 7.1",
                     ["n_2D = n₁ × n₂        (et non n₁ + n₂)",
                      "1ʳᵉ dimension : IEF sur strip IPG  →  pI (3 à 11)",
                      "2ᵈᵉ dimension : SDS-PAGE  →  masse molaire (10 à 250 kDa)"],
                     ["Les deux propriétés séparatives sont physiquement INDÉPENDANTES : deux "
                      "protéines de même pI ont en général des masses différentes",
                      "La capacité de pics se MULTIPLIE au lieu de s'additionner",
                      "100 positions × 100 positions = 10 000 taches théoriques",
                      "En pratique : 1 500 à 3 000 taches sur un extrait cellulaire complexe",
                      "O'Farrell et Klose, 1975 — la technique fondatrice de la protéomique"],
                     note="Toute perte d'orthogonalité — deux dimensions séparant selon la même "
                          "propriété — ferait retomber la capacité à celle d'une seule dimension")

    d.table_slide("Artefacts caractéristiques d'une carte 2D", "Chapitre 7.2",
                  ["Artefact", "Aspect", "Cause", "Correction"],
                  [["Traînée verticale", "queues sous les taches", "alkylation incomplète",
                    "équilibrer 2 × 15 min"],
                   ["Traînée horizontale", "étalement selon le pI", "focalisation courte, sels",
                    "prolonger les V·h, dessaler"],
                   ["Chaîne de taches", "série horizontale régulière", "CARBAMYLATION par l'urée",
                    "urée fraîche, T < 30 °C"],
                   ["Zone pH > 9 vide", "protéines basiques absentes", "dérive cathodique",
                    "bandelette 6–11, cup loading"],
                   ["Membranaires absentes", "sous-représentation", "insolubilité en IEF",
                    "ASB-14, ou approche gel-free"],
                   ["Tache géante", "saturation locale", "Rubisco en extrait foliaire",
                    "déplétion, gamme de pH étroite"]],
                  12.5,
                  note="Limites structurelles : membranaires sous-représentées · pI > 10 et "
                       "M > 250 kDa absents · gamme dynamique de 3–4 décades contre 7 pour le "
                       "protéome réel")

    d.figure_slide("Capillaire et champ pulsé", "Chapitre 7.3 — figure 9",
                   "fig09_capillaire_pfge",
                   "Figure 9 — Électrophorèse capillaire, efficacité et principe de la PFGE")

    d.equation_slide("Électrophorèse capillaire : les relations", "Chapitre 7.3",
                     ["N = μ_app · V / (2 · D)          v_app = (μ_ep + μ_eof) · E",
                      "t_m = L_eff · L_tot / [(μ_ep + μ_eof) · V]"],
                     ["Capillaire de silice : 25 à 100 µm de diamètre, 30 à 100 cm de longueur",
                      "Rapport surface/volume ≈ 40 fois supérieur à celui d'un gel plan : "
                      "l'évacuation thermique est excellente",
                      "  ⇒ champs de 200 à 600 V·cm⁻¹, soit 30 à 50 fois plus qu'en gel",
                      "N est PROPORTIONNEL à la tension : 10⁵ à 10⁶ plateaux, contre 10³–10⁴ en gel",
                      "Profil d'écoulement PLAT (et non parabolique) : dispersion minimale"],
                     note="Ordre de sortie en capillaire de silice nue : cations → neutres "
                          "(non séparés) → anions — en une seule injection")

    d.table_slide("Les modes de l'électrophorèse capillaire", "Chapitre 7.3",
                  ["Mode", "Sigle", "Principe", "Application typique"],
                  [["Électrophorèse capillaire de zone", "CZE", "mobilité en solution libre",
                    "ions, acides organiques, peptides"],
                   ["Capillaire sur gel", "CGE", "tamisage par un polymère linéaire",
                    "séquençage d'ADN, biomédicaments"],
                   ["Chromatographie micellaire", "MEKC", "partage avec des micelles de SDS",
                    "molécules neutres, médicaments"],
                   ["Focalisation capillaire", "cIEF", "gradient de pH dans le capillaire",
                    "pI, isoformes d'anticorps"],
                   ["Isotachophorèse capillaire", "cITP", "électrolytes meneur et terminal",
                    "préconcentration en ligne"],
                   ["Électrochromatographie", "CEC", "phase stationnaire + FEO comme pompe",
                    "sélectivité et haute efficacité"]],
                  12.5,
                  note="La CGE en capillaires multiplexés a permis le séquençage du génome "
                       "humain par la méthode de Sanger")

    d.equation_slide("PFGE : franchir la limite des 50 kb", "Chapitre 7.4",
                     ["t_réorientation  ∝  L^α        avec  α ≈ 1,5 à 2",
                      "Temps de pulsation ≈ temps de réorientation des molécules à résoudre"],
                     ["Au-delà de 20 à 50 kb, l'ADN entre en REPTATION ORIENTÉE : il s'aligne sur "
                      "le champ, progresse comme une aiguille, la mobilité cesse de dépendre de L",
                      "Schwartz et Cantor, 1984 : alterner périodiquement la DIRECTION du champ",
                      "À chaque changement, la molécule doit se RÉORIENTER — et ce temps croît "
                      "fortement avec la longueur",
                      "Les petites se réorientent vite et perdent peu ; les grandes perdent une "
                      "fraction importante de chaque cycle",
                      "Exemples : 5 à 15 s pour 50–500 kb · 60 à 120 s pour 1–5 Mb"],
                     note="Configuration CHEF (hexagone de 24 électrodes, 120°) : pistes "
                          "parfaitement droites — c'est le standard actuel")

    d.table_slide("Applications de la PFGE", "Chapitre 7.4",
                  ["Application", "Domaine de taille", "Enzyme typique", "Durée"],
                  [["Caryotype de levure", "200 kb – 2,2 Mb", "aucune (chromosomes entiers)",
                    "24 h"],
                   ["Typage épidémiologique", "20 – 700 kb", "XbaI, SmaI, NotI", "20 – 24 h"],
                   ["Cartographie physique", "100 kb – 5 Mb", "NotI, SfiI", "36 – 48 h"],
                   ["Intégrité d'ADN génomique", "> 50 kb", "aucune", "16 h"],
                   ["Cassures double brin", "0,2 – 5 Mb", "aucune", "24 h"]],
                  13.5,
                  note="Préparation en BLOCS d'agarose : un ADN de plusieurs mégabases est "
                       "fragmenté par le simple cisaillement d'un pipetage")

    d.figure_slide("Arbre décisionnel complet", "Chapitre 8.2 — figure 11",
                   "fig11_arbre_decisionnel",
                   "Figure 11 — De la nature de l'analyte à la technique électrophorétique")

    d.bullets_slide("Sept questions AVANT toute manipulation", "Chapitre 8.1",
                    ["Quelle est la NATURE chimique de l'analyte ? Acide nucléique, protéine, "
                     "peptide, complexe, petite molécule chargée ?",
                     "Quelle TAILLE attendue, et quelle étendue de gamme à couvrir ?",
                     "Quelle PROPRIÉTÉ veut-on mesurer : taille, charge, pI, identité, quantité, "
                     "activité, intégrité ?",
                     "L'analyte doit-il rester NATIF et fonctionnel, ou peut-il être dénaturé ?",
                     "La finalité est-elle ANALYTIQUE ou PRÉPARATIVE ?",
                     "Quelle SENSIBILITÉ est requise : nanogramme ou picogramme ?",
                     "Quelles contraintes de DÉBIT, de COÛT et d'équipement disponible ?"],
                    16.0,
                    banner="Une carte 2D-PAGE mobilise deux jours de travail ; un gel d'agarose, "
                           "une heure — le choix se raisonne, il ne se subit pas")

    d.table_slide("Préparation de l'échantillon : points critiques", "Chapitre 8.3",
                  ["Point critique", "Risque encouru", "Bonne pratique"],
                  [["Concentration en sels", "courant excessif, brûlure en IEF",
                    "TCA-acétone ou colonne ; < 10 mM en IEF"],
                   ["Protéolyse", "bandes multiples, perte de la cible",
                    "glace, cocktail d'inhibiteurs, PMSF extemporané"],
                   ["Activité nucléasique", "dégradation de l'ARN, traînée",
                    "matériel dédié, eau sans nucléase, gants"],
                   ["Charge excessive", "traînée, saturation, distorsion",
                    "doser ; 10 à 30 µg par piste en mini-gel"],
                   ["Viscosité (ADN génomique)", "dépôt impossible, échantillon filant",
                    "sonication brève ou benzonase"],
                   ["Insolubilité membranaire", "agrégation, blocage au puits",
                    "détergents zwitterioniques, 37 °C au lieu de 95 °C"],
                   ["Phénols (végétaux)", "brunissement, traînées, adduits",
                    "PVPP 2 %, ascorbate, TCA-acétone à froid"]],
                  12.0,
                  note="La grande majorité des échecs en électrophorèse ne vient pas de la "
                       "migration mais de la PRÉPARATION DE L'ÉCHANTILLON")

    d.figure_slide("Synthèse comparative", "Chapitre 8.4 — figure 12",
                   "fig12_synthese_comparative",
                   "Figure 12 — Profil radar et tableau critique des techniques du module")

    d.table_slide("Validation d'une méthode électrophorétique", "Chapitre 8.5",
                  ["Critère", "Vérification pratique", "Acceptabilité usuelle"],
                  [["Spécificité", "témoin négatif, extinction du gène, peptide compétiteur",
                    "bande unique à la masse attendue"],
                   ["Linéarité", "gamme de charge croissante (5 à 40 µg)",
                    "r² ≥ 0,98 sur au moins une décade"],
                   ["Limite de détection", "dilution en série", "S/B ≥ 3"],
                   ["Limite de quantification", "dilution en série", "S/B ≥ 10, CV ≤ 20 %"],
                   ["Répétabilité intra-gel", "triplicats sur le même gel", "CV ≤ 10 %"],
                   ["Fidélité intermédiaire", "3 gels, 3 jours, 2 opérateurs", "CV ≤ 20 %"],
                   ["Justesse", "ajouts dosés d'antigène recombinant", "recouvrement 80 – 120 %"],
                   ["Robustesse", "variation du %T, du transfert, du lot d'Ac",
                    "signal maintenu à ± 15 %"],
                   ["Conformité du système", "marqueur, contrôle de charge, témoin positif",
                    "présents sur CHAQUE gel"]],
                  11.5)

    d.reflexion_slide(
        "Vous devez comparer le protéome foliaire de deux variétés de blé sous stress hydrique. "
        "2D-PAGE classique, 2D-DIGE ou protéomique shotgun ?",
        ["Quelle est la principale source de variabilité d'une 2D-PAGE classique ?",
         "Qu'apporte le marquage Cy3/Cy5 avec un standard interne Cy2 ?",
         "Combien de protéines identifie une approche shotgun contre une carte 2D ?",
         "Quelle information la 2D fournit-elle que le shotgun ne donne pas aisément ?"],
        ["La variabilité INTER-GELS est la faiblesse majeure de la 2D classique",
         "La 2D-DIGE fait comigrer les conditions sur le MÊME gel : cette variabilité disparaît",
         "Shotgun : 5 à 10 fois plus de protéines identifiées (> 5 000 contre ≈ 1 500 taches)",
         "MAIS la 2D visualise directement les ISOFORMES sous forme de chapelets horizontaux — "
         "information difficile à obtenir en shotgun",
         "Stratégie optimale : combiner les deux approches, elles sont complémentaires"])

    d.bullets_slide("Perspectives et évolutions techniques", "Chapitre 8.6",
                    ["MICROSYSTÈMES (lab-on-a-chip) : l'équivalent d'un gel en 30 min sur 1 µL, "
                     "avec quantification automatique et indice d'intégrité (RIN) calculé",
                     "WESTERN BLOT CAPILLAIRE automatisé : séparation, transfert, détection et "
                     "quantification dans un capillaire, gamme de 3 décades",
                     "CE-MS par interface sans jonction : sensibilité à l'attomole, protéomique "
                     "de la cellule unique",
                     "SÉQUENÇAGE PAR NANOPORE : électromigration d'un brin à travers un pore, "
                     "lecture sur le courant ionique — l'aboutissement de l'électromigration",
                     "PROTÉOMIQUE SANS GEL : > 10 000 protéines par expérience en shotgun",
                     "CHIMIE PLUS SÛRE : gels précoulés, intercalants non mutagènes, "
                     "transilluminateurs à lumière bleue"],
                    15.5,
                    banner="L'électrophorèse reste la technique la plus pratiquée au monde en "
                           "biologie moléculaire : aucune autre n'offre un rapport "
                           "information / coût comparable", bcolor=("green",))

    d.recap_slide("Récapitulatif — Partie 4",
                  [("WESTERN BLOT",
                    ["Membrane TOUJOURS côté anode",
                     "PVDF : méthanol obligatoire",
                     "Lait proscrit si anti-phospho",
                     "ECL : 1 à 1,5 décade seulement",
                     "4 éléments requis pour valider"]),
                   ("2D-PAGE ET CAPILLAIRE",
                    ["Orthogonalité : n₁ × n₂",
                     "IEF puis SDS-PAGE, jamais l'inverse",
                     "Carbamylation si urée > 30 °C",
                     "CE : 10⁵–10⁶ plateaux, 2–30 min",
                     "CE non préparative (nanolitres)"]),
                   ("PFGE ET STRATÉGIE",
                    ["Limite du champ constant : 50 kb",
                     "t_r ∝ L^1,5–2 · CHEF à 120°",
                     "7 questions avant de manipuler",
                     "Échec = préparation, pas migration",
                     "Bande ≠ preuve d'identité"])],
                  formule="Cinq décisions : propriété séparative · support · tampon et pH · "
                          "régime électrique · mode de révélation")

    # ==================================================== TD, TP ET CONCLUSION
    d.section_slide("TRAVAUX DIRIGÉS ET PRATIQUES",
                    "Mettre en œuvre et raisonner",
                    ["TD : 10 questions de synthèse · 10 exercices de calcul · 20 QCM",
                     "TP 1 : agarose — ADN plasmidique, PCR et ARN totaux",
                     "TP 2 : extraction végétale et SDS-PAGE de Laemmli",
                     "TP 3 : Western blot de la Rubisco et densitométrie",
                     "Trois séances de 3 h dimensionnées pour 5 binômes"])

    d.table_slide("Barème des travaux dirigés", "Répartition des 80 points",
                  ["Partie", "Décompte", "Total", "Critères de notation"],
                  [["A — Questions de synthèse", "10 × 2 pts", "20 pts",
                    "exactitude 50 % · argumentation 30 % · vocabulaire et SI 20 %"],
                   ["B — Exercices de calcul", "10 × 4 pts", "40 pts",
                    "formule 1 · application 1,5 · chiffres significatifs 0,5 · "
                    "interprétation 1"],
                   ["C — QCM", "20 × 1 pt (−0,25 si faux)", "20 pts",
                    "correction automatisée, distracteurs discutés en séance"],
                   ["Total", "—", "80 pts → /20", "CC1, soit 20 % de la note du module"]],
                  13.0,
                  note="Toute valeur numérique sans unité est sanctionnée de 0,5 point")

    # quatre QCM representatifs, un par partie
    for idx in (0, 6, 10, 17):
        q, props, ok, just = QCM[idx]
        d.qcm_slide(idx + 1, q, props, ok, just)

    for tp in TP:
        d.bullets_slide(f"TP {tp['num']} — {tp['titre'][:64]}",
                        f"{tp['duree']} · 5 binômes · salle d'électrophorèse",
                        [o for o in tp["objectifs"][:6]], 15.0,
                        banner=f"{len(tp['materiel_commun'])} postes de matériel · "
                               f"{len(tp['reactifs'])} réactifs quantifiés · "
                               f"{len(tp['protocole'])} étapes · "
                               f"{len(tp['questions'])} questions de compte rendu",
                        bcolor=("blue",))

    d.recap_slide("Synthèse générale du module 6",
                  [("CE QU'IL FAUT SAVOIR FAIRE",
                    ["Calculer v, μ, E et P",
                     "Choisir agarose ou polyacrylamide",
                     "Choisir TAE ou TBE, et le %T",
                     "Construire log M = f(Rf)",
                     "Conduire et valider un blot"]),
                   ("CE QU'IL FAUT COMPRENDRE",
                    ["Pourquoi le gel est indispensable",
                     "Pourquoi Laemmli empile",
                     "Pourquoi l'IEF s'affine",
                     "Pourquoi la PFGE alterne",
                     "Pourquoi la CE va si vite"]),
                   ("CE QU'IL FAUT ÉVITER",
                    ["Interpoler un plasmide circulaire",
                     "Saturer le signal ECL",
                     "Saturer au lait un anti-phospho",
                     "Chauffer l'urée au-dessus de 30 °C",
                     "Conclure sur une bande unique"])],
                  formule="Une bande sur un gel n'est jamais une preuve d'identité : "
                          "c'est une observation de MOBILITÉ")

    # diapositive de cloture
    s = d._new(NAVY)
    d._textbox(s, MARGIN, 5.6, CONTENT_W, 2.6, ["MODULE 6"], 42, "fin1",
               PP_ALIGN.CENTER, WHITE, bullet=False)
    d._textbox(s, MARGIN, 8.6, CONTENT_W, 2.0, ["Techniques d'électrophorèse"], 26, "fin2",
               PP_ALIGN.CENTER, RGBColor(0xFF, 0xD5, 0x4F), bullet=False)
    d._textbox(s, MARGIN, 11.4, CONTENT_W, 3.2,
               ["Polycopiés de cours, TD et TP · version web interactive avec QCM auto-corrigé "
                "et 4 calculateurs · évaluations CC1 et examen final"],
               15, "fin3", PP_ALIGN.CENTER, RGBColor(0xCF, 0xE2, 0xF3), bullet=False)
    d._textbox(s, MARGIN, 15.0, CONTENT_W, 1.6, [META["etablissement"]], 13, "fin4",
               PP_ALIGN.CENTER, RGBColor(0xB0, 0xC4, 0xDE), bullet=False)
    d._footer(s, "Fin du module 6")

    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "M6_Diaporama_Electrophorese.pptx")
    d.save(out)
    print("  Vérification géométrique anti-chevauchement…")
    check_overlaps()
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Génération du diaporama du Module 6")
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "output"))
    a = ap.parse_args()
    print("[Module 6] Génération du diaporama 16:9")
    build(os.path.abspath(a.outdir))
    print("[Module 6] Diaporama terminé.")
