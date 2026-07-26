#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 3 — SPECTROPHOTOMETRIE MOLECULAIRE  (L3 Techniques de laboratoire)
 Script 3/4 : GENERATEUR DE DIAPORAMA .PPTX
-----------------------------------------------------------------------------
 Charte imposee :
   * 16:9 (33,87 x 19,05 cm), fond blanc, barre de titre bleu marine #003366
   * Calibri : titres 26-28 pt, corps 14-18 pt
   * Maximum 10 lignes par diapositive
   * Cadres positionnes sur une grille stricte : AUCUN chevauchement
     (verification geometrique automatique en fin de generation)
   * Diapositives « Question de reflexion » sur fond bleu clair
   * Diapositives recapitulatives vertes en fin de chaque partie
 Sortie : M3_Diaporama_Spectrophotometrie.pptx
 Usage  : python3 pptx_module3.py [--outdir ../output]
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
from contenu_module3 import META, QCM, TP  # noqa: E402

# ---------------------------------------------------------------------------
# CHARTE
# ---------------------------------------------------------------------------
NAVY = RGBColor(0x00, 0x33, 0x66)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BLACK = RGBColor(0x1A, 0x1A, 0x1A)
GREY = RGBColor(0x55, 0x55, 0x55)
LBLUE = RGBColor(0xE8, 0xF4, 0xFD)
LGREEN = RGBColor(0xE8, 0xF5, 0xE9)
GREEN = RGBColor(0x2E, 0x7D, 0x32)
LAMBER = RGBColor(0xFF, 0xF8, 0xE1)
AMBER = RGBColor(0xF9, 0xA8, 0x25)
LRED = RGBColor(0xFD, 0xEC, 0xEA)
RED = RGBColor(0xC6, 0x28, 0x28)
BLUE = RGBColor(0x1F, 0x77, 0xB4)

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

    # ------------------------------------------------------------- slides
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
        r.font.size = Pt(27)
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
        r.text = txt or f"Module 3 — Spectrophotométrie moléculaire · diapositive {self.n}"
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
                # met en gras la partie avant les deux-points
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
                c.fill.fore_color.rgb = RGBColor(0xF5, 0xF9, 0xFC) if i % 2 else WHITE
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
        self._textbox(s, MARGIN, 4.6, CONTENT_W, 2.2, ["MODULE 3"], 44,
                      "m", PP_ALIGN.CENTER, WHITE, bullet=False)
        self._textbox(s, MARGIN, 6.9, CONTENT_W, 1.8, ["SPECTROPHOTOMÉTRIE MOLÉCULAIRE"], 30,
                      "st", PP_ALIGN.CENTER, RGBColor(0xFF, 0xD5, 0x4F), bullet=False)
        self._card(s, MARGIN, 10.6, 15.4, 5.6, "CONTENU DU MODULE",
                   ["Absorption UV-visible et loi de Beer-Lambert",
                    "Architecture instrumentale et métrologie",
                    "Dosage des acides nucléiques et des protéines",
                    "Spectrofluorimétrie, FRET",
                    "Dichroïsme circulaire, SPR",
                    "Choix méthodologique et perspectives"], LBLUE, NAVY, 18, 14.5, "c1")
        self._card(s, MARGIN + 16.2, 10.6, 15.4, 5.6, "ORGANISATION",
                   [META["volume"], META["semestre"],
                    "9 chapitres · 13 planches figuratives",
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
                          "red": (LRED, RED), "blue": (LBLUE, NAVY)}[bcolor[0]]
            self._banner(s, MARGIN, CONTENT_TOP + h + 0.25, CONTENT_W, 1.55, banner, fill, edge, 15)
        self._footer(s)
        return s

    def twocol_slide(self, titre, sur, left, right, ltitle="", rtitle="",
                     lfill=LBLUE, ledge=NAVY, rfill=LGREEN, redge=GREEN, size=14.5):
        s = self._new()
        self._titlebar(s, titre, sur)
        cw = (CONTENT_W - 0.8) / 2
        self._card(s, MARGIN, CONTENT_TOP, cw, CONTENT_H, ltitle, left, lfill, ledge, 18, size, "L")
        self._card(s, MARGIN + cw + 0.8, CONTENT_TOP, cw, CONTENT_H, rtitle, right,
                   rfill, redge, 18, size, "R")
        self._footer(s)
        return s

    def figure_slide(self, titre, sur, key, caption, side_lines=None, side_title="LECTURE DE LA FIGURE"):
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
            self._banner(s, MARGIN, CONTENT_BOTTOM - 1.55, CONTENT_W, 1.55, note, LAMBER, AMBER, 15)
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
                         min(1.55, CONTENT_BOTTOM - CONTENT_TOP - th - 0.4), note, LAMBER, AMBER, 14)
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
        if name in ("titlebar", "picture", "caption"):
            per[sl].append((name, x, y, w, h))
        else:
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
    # depassements de cadre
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

    # ------------------------------------------------------------ OUVERTURE
    d.title_slide()

    d.bullets_slide("Objectifs pédagogiques du module", "Ce que vous saurez faire à l'issue des 30 heures",
                    [o for o in META["objectifs"][:8]], 15,
                    banner="Évaluation : contrôle continu TD 20 % · comptes rendus de TP 30 % · "
                           "examen terminal écrit 2 h 50 %", bcolor=("green",))

    d.table_slide("Progression pédagogique", "Répartition des 30 heures",
                  ["Séance", "Contenu", "Support"],
                  [["Séance 1 — CM 3 h", "Lumière, transitions, Beer-Lambert, appareillage", "Chap. 1–2"],
                   ["Séance 2 — CM 3 h", "Dosages UV : acides nucléiques et protéines", "Chap. 3–4"],
                   ["Séance 3 — CM 3 h", "Spectrofluorimétrie et FRET", "Chap. 5–6"],
                   ["Séance 4 — CM 3 h", "CD, SPR, choix méthodologique, perspectives", "Chap. 7–9"],
                   ["TD 1 à 3 — 9 h", "Synthèses, calculs, QCM commentés", "Fascicule TD"],
                   ["TP 1 — 3 h", "Beer-Lambert et dosage Bradford", "Fascicule TP"],
                   ["TP 2 — 3 h", "Quantification et qualité d'un ADN génomique", "Fascicule TP"],
                   ["TP 3 — 3 h", "Spectrofluorimétrie, SYBR Green I et FRET", "Fascicule TP"]], 14)

    # ====================================================== PARTIE 1
    d.section_slide("PARTIE 1 — CHAPITRES 1 À 3",
                    "Fondements physiques et instrumentation",
                    ["Nature du rayonnement et transitions électroniques",
                     "Transmittance, absorbance, chromophores",
                     "Loi de Beer-Lambert : démonstration et validité",
                     "Déviations chimiques, instrumentales et physiques",
                     "Architecture du spectrophotomètre et métrologie"])

    d.bullets_slide("Définition et positionnement", "Chapitre 1.1",
                    ["Mesure de l'interaction entre un rayonnement UV-visible (190–800 nm) et les "
                     "molécules en solution",
                     "Différence avec la spectrométrie atomique : bandes larges de 20 à 80 nm au lieu de "
                     "raies fines",
                     "Origine : couplage des transitions électroniques aux sous-niveaux vibrationnels et "
                     "rotationnels",
                     "Trois usages en biochimie-génétique :",
                     "  Quantification — ADN, ARN, protéines, métabolites",
                     "  Suivi cinétique — activités enzymatiques, DO₆₀₀, dénaturation",
                     "  Caractérisation structurale — dichroïsme circulaire, fluorescence intrinsèque",
                     "Atouts : non destructive, rapide, peu coûteuse, automatisable en microplaques",
                     "Limite majeure : faible sélectivité intrinsèque"], 16.5,
                    banner="Outil de première intention du laboratoire de biochimie — à confirmer par une "
                           "méthode orthogonale quand l'enjeu est fort", bcolor=("amber",))

    d.figure_slide("Spectre électromagnétique et transitions", "Chapitre 1.2 — figure 1",
                   "fig01_spectre_em",
                   "Figure 1 — Spectre électromagnétique, transitions électroniques et chromophores "
                   "biologiques")

    d.equation_slide("Énergie des photons", "Chapitre 1.2",
                     ["E = h·ν = h·c / λ",
                      "E(260 nm) = N_A·h·c/λ ≈ 4,60 × 10⁵ J·mol⁻¹ = 460 kJ·mol⁻¹"],
                     ["h = 6,626 070 15 × 10⁻³⁴ J·s : constante de Planck, valeur exacte depuis le SI 2019",
                      "c = 2,997 924 58 × 10⁸ m·s⁻¹ : célérité de la lumière, valeur exacte",
                      "N_A = 6,022 140 76 × 10²³ mol⁻¹ : constante d'Avogadro, valeur exacte",
                      "Comparaison : liaison C–C ≈ 348 kJ·mol⁻¹ → l'UV est proche des énergies de liaison",
                      "Conséquence pratique : limiter le temps d'exposition des échantillons biologiques"],
                     note="Aucune incertitude sur h, c et N_A : les incertitudes proviennent uniquement de "
                          "A, ℓ et ε")

    d.equation_slide("Transmittance et absorbance", "Chapitre 1.3",
                     ["T = I / I₀        A = −log₁₀ T = log₁₀ (I₀/I)",
                      "A_totale(λ) = Σᵢ εᵢ(λ) · ℓ · cᵢ"],
                     ["T est sans dimension et comprise entre 0 et 1 ; %T = 100 × T",
                      "A est sans dimension, appelée aussi densité optique (DO)",
                      "Propriété fondamentale : l'absorbance est ADDITIVE pour des espèces indépendantes",
                      "C'est cette additivité qui autorise la soustraction du blanc et l'analyse "
                      "multicomposants"],
                     note="A = 1 → 90 % de la lumière absorbée ; A = 2 → 99 % ; A = 3 → 99,9 %")

    d.table_slide("Correspondance %T ↔ A", "Chapitre 1.3 — tableau de lecture",
                  ["%T", "A", "Lumière absorbée", "Interprétation analytique"],
                  [["100 %", "0,000", "0 %", "blanc parfait"],
                   ["79,4 %", "0,100", "20,6 %", "signal faible, erreur relative élevée"],
                   ["63,1 %", "0,200", "36,9 %", "borne inférieure recommandée"],
                   ["36,8 %", "0,434", "63,2 %", "optimum photométrique"],
                   ["15,8 %", "0,800", "84,2 %", "borne supérieure recommandée"],
                   ["10,0 %", "1,000", "90,0 %", "dilution conseillée"],
                   ["1,0 %", "2,000", "99,0 %", "lumière parasite dominante"],
                   ["0,1 %", "3,000", "99,9 %", "hors capacité usuelle"]], 14)

    d.twocol_slide("Chromophores et auxochromes", "Chapitre 1.4",
                   ["C=C, C=O, N=N, NO₂ et cycles aromatiques",
                    "Trp, Tyr, Phe → 280 nm (protéines)",
                    "Bases puriques et pyrimidiques → 260 nm",
                    "Liaison peptidique → 190–220 nm",
                    "Hème (Fe-porphyrine) → bande de Soret 410 nm",
                    "NAD(P)H → 340 nm : suivi enzymatique"],
                   ["Bathochrome : déplacement vers le rouge (conjugaison, solvant polaire sur π→π*)",
                    "Hypsochrome : déplacement vers le bleu (n→π* en solvant protique)",
                    "Hyperchrome : augmentation de ε — fusion de l'ADN, +30 à 40 % à 260 nm",
                    "Hypochrome : diminution de ε — empilement des bases dans l'ADN natif"],
                   "CHROMOPHORES BIOLOGIQUES", "EFFETS SPECTRAUX", LBLUE, NAVY, LAMBER, AMBER, 15)

    d.reflexion_slide(
        "Pourquoi un ADN partiellement dénaturé donne-t-il une concentration surestimée de 20 à 40 % "
        "lors d'un dosage à 260 nm ?",
        ["Que devient l'empilement des bases lors de la dénaturation ?",
         "Comment le couplage des dipôles de transition affecte-t-il ε ?",
         "Dans quel sens varie l'absorbance mesurée ?",
         "Quelle précaution expérimentale en découle pour comparer plusieurs échantillons ?"],
        ["Dans l'ADN natif, l'empilement (stacking) couple les dipôles de transition des bases et ABAISSE "
         "l'absorbance : c'est l'hypochromicité.",
         "La dénaturation supprime ce couplage : ε augmente de 30 à 40 % — effet hyperchrome.",
         "Le facteur de conversion 50 µg/mL est établi pour de l'ADN double brin natif : appliqué à un ADN "
         "dénaturé, il surestime la concentration.",
         "Précaution : tous les échantillons doivent être dans le même état conformationnel et à la même "
         "température."])

    # ------------------------------------------------------------- Beer-Lambert
    d.equation_slide("Loi de Beer-Lambert : démonstration", "Chapitre 2.1",
                     ["dI = −σ·N·I·dx   ⟹   ln(I/I₀) = −σ·N·ℓ",
                      "A = log₁₀(I₀/I) = (σ·N_A / 2,303)·ℓ·c = ε·ℓ·c"],
                     ["σ : section efficace de capture d'une particule absorbante (cm²)",
                      "N : nombre de particules par unité de volume, N = N_A · c",
                      "ε est donc proportionnel à la section efficace moléculaire",
                      "ε dépend de λ, du solvant, du pH et de la température — jamais de c ni de ℓ"],
                     note="Trois conditions de validité : monochromaticité · milieu homogène non diffusant · "
                          "détecteur linéaire")

    d.figure_slide("Linéarité et optimum photométrique", "Chapitre 2.2 — figure 3",
                   "fig03_beer_lambert",
                   "Figure 3 — Atténuation, domaine de linéarité et erreur photométrique",
                   ["(a) L'atténuation dépend du produit ε·ℓ·c",
                    "(b) Zone verte : 0,2 < A < 0,8",
                    "En dessous : bruit du détecteur dominant",
                    "Au-dessus : lumière parasite, saturation, agrégation",
                    "(c) L'erreur relative Δc/c passe par un minimum à A = 0,434",
                    "→ T = 36,8 %, soit 1/e",
                    "→ Δc/c ≈ 1,15 % pour ΔT = 0,5 %"])

    d.equation_slide("Justification du domaine 0,2 < A < 0,8", "Chapitre 2.2 — métrologie",
                     ["Δc/c = ΔA/A = 0,4343 · ΔT / (T · A)",
                      "d(Δc/c)/dA = 0   ⟹   A = 1/ln 10 = 0,4343   (T = 36,8 %)"],
                     ["A < 0,2 : le signal utile devient comparable au bruit du détecteur et à la dérive de "
                      "ligne de base — l'erreur relative atteint 4,9 % à A = 0,05",
                      "A > 0,8 : la lumière parasite plafonne l'absorbance mesurable (0,1 % de stray light "
                      "limite A à 3,0) et les déviations chimiques apparaissent",
                      "Conduite à tenir : diluer si A > 0,8 · concentrer ou allonger ℓ si A < 0,2"],
                     note="Le domaine [0,2 ; 0,8] est celui où l'erreur reste inférieure à environ 1,5 fois "
                          "l'erreur minimale")

    d.table_slide("Erreur photométrique en pratique", "Chapitre 2.2 — ΔT = 0,5 %",
                  ["A", "T (%)", "Δc/c (%)", "Verdict opérationnel"],
                  [["0,050", "89,1", "4,88", "inacceptable — concentrer"],
                   ["0,100", "79,4", "2,74", "médiocre"],
                   ["0,200", "63,1", "1,72", "acceptable — borne basse"],
                   ["0,434", "36,8", "1,15", "optimum photométrique"],
                   ["0,600", "25,1", "1,20", "excellent"],
                   ["0,800", "15,8", "1,37", "acceptable — borne haute"],
                   ["1,000", "10,0", "1,63", "dégradé"],
                   ["1,500", "3,16", "3,05", "mauvais — diluer"],
                   ["2,000", "1,00", "6,51", "non exploitable"]], 14)

    d.twocol_slide("Les trois familles de déviations", "Chapitre 2.3",
                   ["CHIMIQUES (réelles)",
                    "  Dimérisation, agrégation à forte concentration",
                    "  Équilibres acido-basiques (dichromate/chromate)",
                    "  Variation de ε avec la force ionique",
                    "  Remède : tamponner, diluer, force ionique constante",
                    "PHYSIQUES",
                    "  Diffusion Rayleigh en λ⁻⁴, turbidité, bulles",
                    "  Fluorescence de l'échantillon",
                    "  Remède : filtration 0,22 µm, correction à 320 nm"],
                   ["INSTRUMENTALES",
                    "  Lumière polychromatique : SBW trop large",
                    "  Règle : SBW ≤ 1/10 de la largeur à mi-hauteur du pic",
                    "  Lumière parasite (ordres supérieurs, réflexions)",
                    "  Non-linéarité du détecteur",
                    "CORRECTION DE TURBIDITÉ",
                    "  A_corr(λ) = A_mes(λ) − A(320 nm)",
                    "  Valable si la diffusion varie peu sur l'intervalle"],
                   "DÉVIATIONS CHIMIQUES ET PHYSIQUES", "DÉVIATIONS INSTRUMENTALES",
                   LRED, RED, LAMBER, AMBER, 14.5)

    d.equation_slide("Analyse multicomposants", "Chapitre 2.4",
                     ["A(λ₁) = ε_X(λ₁)·ℓ·c_X + ε_Y(λ₁)·ℓ·c_Y",
                      "A(λ₂) = ε_X(λ₂)·ℓ·c_X + ε_Y(λ₂)·ℓ·c_Y",
                      "Warburg-Christian : [Protéine] (mg/mL) = 1,55 × A₂₈₀ − 0,76 × A₂₆₀"],
                     ["Système linéaire n×n résolu par la méthode de Cramer",
                      "Condition : spectres suffisamment distincts (déterminant non voisin de zéro)",
                      "Règle pratique : choisir les longueurs d'onde aux maxima respectifs",
                      "Un système mal conditionné amplifie fortement les erreurs de mesure"])

    # ------------------------------------------------------------ instrumentation
    d.figure_slide("Architecture instrumentale", "Chapitre 3.1 — figure 2",
                   "fig02_architecture",
                   "Figure 2 — Montages monofaisceau et double faisceau")

    d.table_slide("Sources lumineuses", "Chapitre 3.2",
                  ["Source", "Domaine", "Durée de vie", "Caractéristiques"],
                  [["Deutérium D₂", "190–400 nm", "≈ 1 000 h", "spectre continu, fenêtre silice, "
                    "commutation vers 330–350 nm"],
                   ["Halogène tungstène", "330–1 100 nm", "≈ 2 000 h", "corps noir ≈ 3 000 K, cycle halogène"],
                   ["Xénon pulsé", "190–1 100 nm", "> 10⁹ éclairs", "forte intensité, source unique, "
                    "spectrofluorimétrie"],
                   ["LED", "raie étroite", "> 50 000 h", "photomètres dédiés, lecteurs de plaques, terrain"],
                   ["Laser", "monochromatique", "variable", "SPR, DLS, cytométrie en flux"]], 14)

    d.bullets_slide("Monochromateur et résolution", "Chapitre 3.3",
                    ["Montage Czerny-Turner : fente d'entrée → collimateur → réseau → focalisation → "
                     "fente de sortie",
                     "Réseau holographique gravé : 1 200 à 2 400 traits par millimètre",
                     "Relation du réseau : m·λ = d·(sin i + sin θ)",
                     "Bande passante spectrale (SBW) proportionnelle à la largeur de fente",
                     "  Appareil de paillasse : SBW fixe de 2 nm",
                     "  Appareil de recherche : 0,1 à 5 nm réglables",
                     "Compromis : réduire la SBW améliore la résolution mais dégrade le rapport signal/bruit"],
                    17,
                    banner="Un filtre passe-haut est indispensable au-delà de 350 nm : sans lui, le second "
                           "ordre de 300 nm contamine la mesure à 600 nm", bcolor=("red",))

    d.table_slide("Choix de la cuve", "Chapitre 3.4 — matériaux et domaines",
                  ["Matériau", "Transparence", "Volume", "Usage"],
                  [["Quartz Suprasil", "190–2 500 nm", "50 µL – 3,5 mL", "obligatoire en UV, réutilisable"],
                   ["Verre optique", "340–2 500 nm", "1–3,5 mL", "visible uniquement"],
                   ["Polystyrène", "340–800 nm", "1,5–3 mL", "jetable, Bradford et BCA"],
                   ["PMMA acrylique", "285–800 nm", "1,5–3 mL", "jetable, utilisable vers 300 nm"],
                   ["Microcuve quartz", "190–2 500 nm", "5–70 µL", "échantillons précieux"],
                   ["Microplaque PS", "340–800 nm", "100–300 µL", "haut débit, ℓ variable"],
                   ["Microplaque UV-Star®", "220–800 nm", "100–300 µL", "dosage UV en plaque"]], 14,
                  note="En microplaque, ℓ dépend du volume : 200 µL dans un puits de 0,32 cm² → ℓ ≈ 0,62 cm. "
                       "Utiliser la correction automatique de trajet optique (bandes de l'eau 977 / 900 nm).")

    d.table_slide("Plan de contrôle qualité", "Chapitre 3.6 — métrologie de l'instrument",
                  ["Paramètre", "Étalon / méthode", "Critère", "Périodicité"],
                  [["Exactitude en λ", "filtre holmium (241,5 / 287,2 / 361,3 / 536,4 nm)", "± 1 nm",
                    "trimestrielle"],
                   ["Exactitude photométrique", "K₂Cr₂O₇ 60 mg/L, A₂₅₇ = 0,865", "± 1 %", "trimestrielle"],
                   ["Lumière parasite", "NaNO₂ 50 g/L à 340 nm", "A > 2,0", "semestrielle"],
                   ["Bruit et dérive", "balayage à blanc 200–800 nm", "bruit < 0,001 A", "mensuelle"],
                   ["Résolution", "toluène/hexane, A₂₆₉/A₂₆₆", "> 1,5 (SBW 2 nm)", "annuelle"],
                   ["Cuves appariées", "eau ultrapure, mesure croisée", "ΔA < 0,005", "chaque série"]], 13.5)

    d.bullets_slide("Séquence opératoire standard", "Chapitre 3.6 — bonnes pratiques",
                    ["Allumer et stabiliser 15 à 20 min (30 min pour la lampe D₂)",
                     "Sélectionner la longueur d'onde et la bande passante",
                     "Réaliser l'autozéro sur un blanc de matrice STRICTEMENT identique",
                     "Rincer la cuve trois fois avec la solution à mesurer",
                     "Essuyer les faces optiques au papier non pelucheux, vérifier l'absence de bulles",
                     "Orienter la cuve toujours dans le même sens (repère gravé)",
                     "Mesurer en triplicat et éliminer la première lecture"], 17.5,
                    banner="Toute anomalie analytique doit d'abord être recherchée dans la chaîne "
                           "instrumentale avant d'être attribuée à l'échantillon", bcolor=("blue",))

    d.reflexion_slide(
        "Une droite d'étalonnage parfaitement linéaire jusqu'à A = 0,9 se courbe brutalement vers le bas "
        "au-delà. Trois hypothèses, et comment les départager expérimentalement ?",
        ["La courbure est-elle due à l'échantillon ou à l'instrument ?",
         "Que se passe-t-il si vous diluez le point aberrant d'un facteur 2 ?",
         "Que donne un contrôle de lumière parasite au NaNO₂ ?",
         "Quel rôle peut jouer la bande passante spectrale ?"],
        ["Hypothèse 1 — lumière parasite : tester avec NaNO₂ 50 g/L à 340 nm ; si A < 2,0 l'instrument est "
         "en cause.",
         "Hypothèse 2 — déviation chimique (agrégation, équilibre) : diluer le point d'un facteur 2 ; si "
         "2 × A_dilué > A_direct, la déviation est réelle.",
         "Hypothèse 3 — bande passante trop large : réduire la SBW de 2 à 0,5 nm et refaire la mesure ; "
         "une amélioration de la linéarité confirme.",
         "Démarche générale : isoler une variable à la fois, en commençant par l'instrument."])

    d.recap_slide("Récapitulatif — Partie 1",
                  [("PHYSIQUE", ["E = hc/λ, condition de résonance",
                                 "Bandes larges 20–80 nm",
                                 "Chromophores : 260 nm ADN, 280 nm protéines",
                                 "Hyper/hypochromicité de l'ADN"]),
                   ("LOI ET VALIDITÉ", ["A = ε·ℓ·c, absorbance additive",
                                        "Optimum à A = 0,434 (T = 36,8 %)",
                                        "Domaine de travail 0,2 < A < 0,8",
                                        "Déviations : chimiques, instrumentales, physiques"]),
                   ("INSTRUMENT", ["Source · monochromateur · cuve · détecteur",
                                   "Double faisceau = immunité à la dérive",
                                   "Quartz obligatoire sous 340 nm",
                                   "CQ : holmium, dichromate, NaNO₂"])],
                  formule="A = ε · ℓ · c     avec     0,2 < A < 0,8")

    # ====================================================== PARTIE 2
    d.section_slide("PARTIE 2 — CHAPITRES 4 ET 5",
                    "Dosages quantitatifs : acides nucléiques et protéines",
                    ["Absorption des bases nucléiques à 260 nm",
                     "Facteurs de conversion et calcul de concentration",
                     "Ratios A₂₆₀/A₂₈₀ et A₂₆₀/A₂₃₀ : diagnostic des contaminants",
                     "Dosage protéique : A₂₈₀, Bradford, Lowry, BCA",
                     "Étalonnage, régression, limites de détection et de quantification"])

    d.bullets_slide("Pourquoi 260 nm ?", "Chapitre 4.1",
                    ["Bases puriques (A, G) et pyrimidiques (C, T, U) : hétérocycles aromatiques",
                     "Transitions π→π* culminant entre 253 et 271 nm",
                     "La somme pondérée place le maximum de l'ADN et de l'ARN à 260 nm",
                     "Le squelette phosphodiester et le désoxyribose n'absorbent pas au-delà de 230 nm",
                     "ε₂₆₀ des nucléotides : dAMP 15 400 · dGMP 11 500 · dTMP 8 700 · dCMP 7 400 "
                     "L·mol⁻¹·cm⁻¹"], 17,
                    banner="Pour un oligonucléotide de séquence connue, préférer le calcul exact par la "
                           "méthode du plus proche voisin au facteur empirique 33", bcolor=("amber",))

    d.equation_slide("Calcul de concentration", "Chapitre 4.2",
                     ["C (µg/mL) = A₂₆₀ × F × d",
                      "F = 50 (ADN db) · 33 (ADN sb, oligo) · 40 (ARN)"],
                     ["A₂₆₀ : absorbance corrigée de la ligne de base à 320 nm",
                      "F : facteur de conversion pour A = 1 sur un trajet de 1 cm",
                      "d : facteur de dilution appliqué avant la mesure",
                      "Exemple : A₂₆₀ = 0,281, dilution 1/50 → C = 0,281 × 50 × 50 = 702,5 ng/µL"],
                     note="Corriger systématiquement : A_corr = A_mesuré − A₃₂₀")

    d.figure_slide("Spectres et ratios de pureté", "Chapitre 4.3 — figure 5",
                   "fig05_adn",
                   "Figure 5 — Spectres UV et grille d'interprétation des ratios")

    d.table_slide("Interprétation des ratios", "Chapitre 4.3 — diagnostic et conduite à tenir",
                  ["Observation", "Cause probable", "Conséquence", "Action"],
                  [["A₂₆₀/A₂₈₀ ≈ 1,8", "ADN pur", "aucune", "poursuivre"],
                   ["A₂₆₀/A₂₈₀ ≈ 2,0", "ARN pur", "aucune", "poursuivre"],
                   ["A₂₆₀/A₂₈₀ < 1,7", "protéines, phénol", "inhibition PCR et enzymes",
                    "protéinase K, colonne"],
                   ["A₂₆₀/A₂₈₀ > 2,1", "ARN, nucléotides libres", "surestimation", "RNase A puis purification"],
                   ["A₂₆₀/A₂₃₀ = 2,0–2,2", "pas de sels ni solvants", "aucune", "poursuivre"],
                   ["A₂₆₀/A₂₃₀ < 1,8", "guanidine, EDTA, glucides", "inhibition ligases et polymérases",
                    "précipitation, lavage éthanol 70 %"],
                   ["A₃₂₀ > 0,02", "turbidité, particules", "surestimation globale",
                    "centrifugation 12 000 g, filtration"]], 13,
                  note="Les ratios qualifient la PURETÉ, jamais la quantité ni l'intégrité : un ADN "
                       "totalement fragmenté peut afficher un ratio parfait de 1,80.")

    d.table_slide("UV, fluorimétrie ou qPCR ?", "Chapitre 4.5 — comparaison des méthodes",
                  ["Critère", "UV A₂₆₀", "Fluorimétrie", "qPCR"],
                  [["Gamme", "2–15 000 ng/µL", "0,01–120 ng/µL", "10⁻⁵–10² ng/µL"],
                   ["Spécificité", "faible (nucléotides inclus)", "élevée (dsDNA, ssDNA, ARN)",
                    "très élevée (séquence)"],
                   ["Contaminants", "sensible", "peu sensible", "sensible aux inhibiteurs"],
                   ["Info. de pureté", "oui (ratios)", "non", "non"],
                   ["Durée (10 éch.)", "≈ 5 min", "≈ 20 min", "≈ 90 min"],
                   ["Coût / échantillon", "négligeable", "1–2 €", "2–5 €"]], 14,
                  note="Toute quantification destinée au NGS doit être confirmée par fluorimétrie, "
                       "spécifique de l'ADN double brin.")

    d.reflexion_slide(
        "A₂₆₀ = 0,412 · A₂₈₀ = 0,271 · A₂₃₀ = 0,340 · A₃₂₀ = 0,035. Que concluez-vous et que faites-vous ?",
        ["Quelle est la première opération à effectuer sur ces valeurs ?",
         "Calculez les deux ratios APRÈS correction.",
         "Quel type de contaminant chaque ratio révèle-t-il ?",
         "La concentration calculée est-elle fiable ?"],
        ["A₃₂₀ = 0,035 > 0,02 : turbidité anormale → corriger. A₂₆₀ = 0,377 ; A₂₈₀ = 0,236 ; A₂₃₀ = 0,305.",
         "A₂₆₀/A₂₈₀ = 1,60 (< 1,7) → protéines ou phénol résiduel.",
         "A₂₆₀/A₂₃₀ = 1,24 (< 1,8) → sels chaotropiques, EDTA ou glucides.",
         "C apparente = 18,9 µg/mL mais peu fiable : les contaminants absorbent aussi à 260 nm. "
         "Centrifuger, repurifier par précipitation éthanolique, refaire le spectre, confirmer par "
         "fluorimétrie et contrôler l'intégrité sur gel."])

    # --------------------------------------------------------- proteines
    d.equation_slide("Dosage par A₂₈₀ : relation d'Edelhoch", "Chapitre 5.1",
                     ["ε₂₈₀ = n_Trp × 5 500 + n_Tyr × 1 490 + n_Cystine × 125",
                      "A¹%₁cm = ε₂₈₀ × 10 / M"],
                     ["Le tryptophane domine largement la réponse : ε = 5 500 L·mol⁻¹·cm⁻¹",
                      "La tyrosine contribue pour 1 490, la cystine seulement pour 125",
                      "Exemple BSA (66 430 g/mol, 2 Trp, 20 Tyr, 17 S-S) : ε₂₈₀ = 43 824 → A¹%₁cm = 6,6",
                      "Méthode non destructive : l'échantillon est intégralement récupéré"],
                     note="Une protéine dépourvue de Trp et de Tyr est INVISIBLE à 280 nm : le dosage A₂₈₀ "
                          "n'est pas universel et suppose de connaître la séquence")

    d.figure_slide("Comparaison des dosages protéiques", "Chapitre 5.2 à 5.4 — figure 6",
                   "fig06_proteines",
                   "Figure 6 — Gammes, chimies et linéarité de A₂₈₀, Bradford, Lowry et BCA")

    d.twocol_slide("Bradford et Lowry", "Chapitres 5.2 et 5.3",
                   ["Coomassie G-250 : forme cationique rouge (470 nm) → forme anionique bleue (595 nm)",
                    "Liaison aux résidus Arg, Lys, His et aromatiques",
                    "5 min à 20 °C · gamme 20–1 500 µg/mL (micro : 1–25)",
                    "+ rapide, simple, peu coûteux, compatible DTT et EDTA",
                    "− variabilité inter-protéines ±30 %, incompatible détergents, réponse non linéaire"],
                   ["Étape 1 : biuret — Cu²⁺ + liaisons peptidiques → Cu⁺ en milieu alcalin",
                    "Étape 2 : réduction du Folin-Ciocalteu → bleu de molybdène, lu à 750 nm",
                    "40 min en deux étapes chronométrées · gamme 10–1 000 µg/mL",
                    "+ sensibilité, variabilité modérée ±15 %",
                    "− très nombreuses interférences (Tris, EDTA, sucres, thiols), coloration instable"],
                   "BRADFORD (595 nm)", "LOWRY (750 nm)", LBLUE, NAVY, LAMBER, AMBER, 14.5)

    d.bullets_slide("Méthode BCA (Smith, 1985)", "Chapitre 5.4",
                    ["Étape 1 : réaction du biuret — les protéines réduisent Cu²⁺ en Cu⁺ en milieu alcalin",
                     "Étape 2 : 2 BCA + Cu⁺ → chélate pourpre très stable, lu à 562 nm",
                     "Conditions : 30 min à 37 °C (standard) ou 2 h à 37 °C (micro, 0,5–20 µg/mL)",
                     "Avantages :",
                     "  Compatible SDS 5 %, Triton X-100, NP-40, urée 6 M, guanidine 4 M",
                     "  Réponse quasi linéaire, faible variabilité inter-protéines (±10 %)",
                     "Inconvénients :",
                     "  Sensible aux réducteurs (DTT > 1 mM, β-mercaptoéthanol) et aux sucres réducteurs",
                     "  Dépendance thermique : traiter étalons et échantillons rigoureusement à l'identique"],
                    16,
                    banner="Méthode de référence pour les lysats cellulaires en tampon complexe",
                    bcolor=("green",))

    d.table_slide("Tableau décisionnel des dosages protéiques", "Chapitre 5.5",
                  ["Critère", "A₂₈₀", "Bradford", "Lowry", "BCA"],
                  [["λ de lecture", "280 nm", "595 nm", "750 nm", "562 nm"],
                   ["Gamme (µg/mL)", "50–3 000", "20–1 500", "10–1 000", "20–2 000"],
                   ["Durée", "1 min", "10 min", "45 min", "35 min"],
                   ["Échantillon récupérable", "oui", "non", "non", "non"],
                   ["Variabilité", "très élevée", "±30 %", "±15 %", "±10 %"],
                   ["Détergents", "gênants", "interfèrent", "interfèrent", "compatibles"],
                   ["Réducteurs", "sans effet", "compatibles", "interfèrent", "interfèrent"],
                   ["Acides nucléiques", "interfèrent", "peu", "peu", "peu"],
                   ["Usage type", "protéine pure", "criblage rapide", "historique", "lysats complexes"]], 13)

    d.figure_slide("Étalonnage : régression, résidus, LD et LQ", "Chapitre 5.5 — figure 4",
                   "fig04_etalonnage",
                   "Figure 4 — Droite d'étalonnage BSA, analyse des résidus et limites",
                   ["Cinq points minimum encadrant l'inconnu",
                    "Trois répétitions INDÉPENDANTES par point",
                    "R² ≥ 0,995 attendu",
                    "Résidus distribués aléatoirement = modèle valide",
                    "LD = 3,3 × s(y/x) / pente",
                    "LQ = 10 × s(y/x) / pente",
                    "Extrapolation hors gamme : PROSCRITE"])

    d.reflexion_slide(
        "Vous devez doser un lysat contenant 1 % de Triton X-100 et 5 mM de DTT. Quelle méthode, et "
        "pourquoi les trois méthodes classiques échouent-elles telles quelles ?",
        ["Quel effet le Triton a-t-il sur le Coomassie ?",
         "Que fait le DTT au Cu²⁺ ?",
         "Peut-on éliminer les interférents avant le dosage ?",
         "Comment préparer la gamme d'étalons ?"],
        ["Bradford : le Triton se lie au Coomassie → coloration parasite (mais tolère le DTT).",
         "BCA : tolère le Triton jusqu'à 5 % mais le DTT réduit directement le Cu²⁺ → faux positif majeur.",
         "Lowry : cumule les deux interférences.",
         "Solutions : trousse BCA « reducing agent compatible » ; ou précipitation TCA 10 %, reprise en "
         "NaOH 0,1 M puis BCA — c'est l'option la plus robuste ; ou dilution au 1/20 si la protéine reste "
         "dosable. Dans tous les cas : gamme préparée dans le tampon exact (matrix matching) et blanc "
         "matrice sans protéine."])

    d.recap_slide("Récapitulatif — Partie 2",
                  [("ACIDES NUCLÉIQUES", ["A₂₆₀ quantifie · ratios qualifient · A₃₂₀ contrôle",
                                          "F = 50 (dsDNA), 33 (ssDNA), 40 (ARN)",
                                          "A₂₆₀/A₂₈₀ ≈ 1,8 (ADN) et 2,0 (ARN)",
                                          "A₂₆₀/A₂₃₀ = 2,0–2,2"]),
                   ("PROTÉINES", ["A₂₈₀ : non destructif, ε par Edelhoch",
                                  "Bradford : rapide, ±30 %, pas de détergents",
                                  "Lowry : historique, très interférable",
                                  "BCA : lysats complexes, ±10 %"]),
                   ("BONNES PRATIQUES", ["Gamme dans le tampon de l'échantillon",
                                         "Triplicats indépendants",
                                         "R² ≥ 0,995, résidus aléatoires",
                                         "Toujours citer méthode ET étalon"])],
                  formule="« 0,84 mg/mL, BCA, étalon BSA » — les valeurs ne sont pas transposables d'une "
                          "méthode à l'autre")

    # ====================================================== PARTIE 3
    d.section_slide("PARTIE 3 — CHAPITRES 6 ET 7",
                    "Spectrofluorimétrie et FRET",
                    ["Diagramme de Jablonski et règle de Kasha",
                     "Décalage de Stokes et rendement quantique",
                     "Instrumentation en géométrie orthogonale",
                     "Quenching et effet de filtre interne",
                     "Marqueurs fluorescents et transfert d'énergie de Förster"])

    d.figure_slide("Diagramme de Jablonski", "Chapitre 6.1 — figure 7",
                   "fig07_jablonski",
                   "Figure 7 — Diagramme de Jablonski et décalage de Stokes")

    d.equation_slide("Rendement quantique et intensité", "Chapitre 6.2",
                     ["Φ_F = k_r / (k_r + k_nr)        τ = 1 / (k_r + k_nr)",
                      "F ≈ 2,303 · k · Φ_F · I₀ · ε · ℓ · c      si A < 0,05"],
                     ["Φ_F : nombre de photons émis rapporté au nombre de photons absorbés",
                      "τ : durée de vie de l'état excité, de l'ordre de la nanoseconde",
                      "La proportionnalité F ∝ c n'est valable que pour A < 0,05",
                      "Au-delà : effet de filtre interne primaire puis secondaire → courbure puis chute"],
                     note="Une baisse de fluorescence quand la concentration augmente signe un effet de "
                          "filtre interne : DILUER et vérifier la proportionnalité")

    d.twocol_slide("Deux règles fondamentales", "Chapitre 6.1",
                   ["L'émission provient TOUJOURS du niveau vibrationnel le plus bas de S₁",
                    "Quelle que soit la longueur d'onde d'excitation choisie",
                    "Conséquence : le spectre d'émission ne change pas de forme ni de position quand on "
                    "modifie λ_ex",
                    "Seule son INTENSITÉ varie",
                    "Vérification expérimentale simple (TP 3, étape 1)"],
                   ["λ_em > λ_ex : l'émission est toujours décalée vers le rouge",
                    "Origine : énergie perdue par relaxation vibrationnelle avant l'émission",
                    "Δλ = λ_em − λ_ex, ou Δν̄ = 1/λ_ex − 1/λ_em en cm⁻¹",
                    "Un grand décalage facilite la séparation optique par filtres",
                    "Exemples : DAPI 103 nm · FITC 24 nm · EtBr 87 nm"],
                   "RÈGLE DE KASHA", "RÈGLE DE STOKES", LBLUE, NAVY, LAMBER, AMBER, 15)

    d.bullets_slide("Le spectrofluorimètre", "Chapitre 6.3 — architecture",
                    ["Différence clé : détection à 90° du faisceau d'excitation → mesure sur fond noir",
                     "Gain de sensibilité : 100 à 1 000 fois par rapport à l'absorption",
                     "Deux monochromateurs indépendants : excitation et émission",
                     "Source xénon de forte intensité, détecteur photomultiplicateur (gain 10⁶)",
                     "Spectre d'excitation : λ_em fixée, balayage de λ_ex — superposable à l'absorption",
                     "Spectre d'émission : λ_ex fixée, balayage de λ_em — image quasi miroir",
                     "Cuve en quartz à QUATRE faces polies obligatoire",
                     "Fentes réglables 2 à 10 nm : compromis sensibilité / résolution"], 16.5)

    d.table_slide("Mécanismes d'extinction (quenching)", "Chapitre 6.4",
                  ["Mécanisme", "Description", "Loi", "Exploitation"],
                  [["Dynamique (collisionnel)", "collision avec O₂, I⁻, acrylamide",
                    "F₀/F = 1 + K_SV[Q] ; τ₀/τ = F₀/F", "accessibilité au solvant d'un Trp"],
                   ["Statique", "complexe non fluorescent à l'état fondamental",
                    "F₀/F = 1 + K_a[Q] ; τ inchangé", "constante d'association"],
                   ["Photoblanchiment", "destruction photochimique irréversible",
                    "décroissance exponentielle", "à minimiser : obturateur, faible puissance"],
                   ["FRET", "transfert non radiatif vers un accepteur", "E = R₀⁶/(R₀⁶+r⁶)",
                    "mesure de distance"],
                   ["Filtre interne", "atténuation optique de l'échantillon",
                    "F_corr = F × 10^((A_ex+A_em)/2)", "diluer ou corriger"]], 13)

    d.figure_slide("Marqueurs fluorescents usuels", "Chapitre 6.5 — figure 8",
                   "fig08_fluorophores",
                   "Figure 8 — Spectres et caractéristiques des fluorophores usuels")

    d.bullets_slide("Choisir un fluorophore", "Chapitre 6.5 — cinq critères hiérarchisés",
                    ["Compatibilité de λ_ex avec les sources disponibles (laser 488 nm, LED, lampe xénon)",
                     "Brillance = ε × Φ_F : c'est le produit qui compte, pas Φ_F seul",
                     "Photostabilité : Alexa Fluor 488 remplace avantageusement le FITC",
                     "Décalage de Stokes suffisant pour séparer optiquement excitation et émission",
                     "Compatibilité biologique : perméabilité, cytotoxicité, sensibilité au pH",
                     "  DAPI non perméant ↔ Hoechst 33342 perméant (cellules vivantes)",
                     "  SYBR Green I : 25 fois plus brillant que le bromure d'éthidium",
                     "  GFP : chromophore auto-catalytique, marquage génétiquement encodé"], 16.5,
                    banner="Le bromure d'éthidium, fortement mutagène, est aujourd'hui proscrit par la "
                           "plupart des comités d'hygiène et de sécurité", bcolor=("red",))

    d.figure_slide("FRET : théorie de Förster", "Chapitre 7 — figure 9",
                   "fig09_fret",
                   "Figure 9 — Principe, loi en r⁻⁶ et couples donneur/accepteur")

    d.equation_slide("Formalisme du FRET", "Chapitre 7.2",
                     ["E = R₀⁶ / (R₀⁶ + r⁶)",
                      "R₀⁶ = 8,79 × 10⁻⁵ × κ² · n⁻⁴ · Φ_D · J(λ)",
                      "E = 1 − F_DA/F_D = 1 − τ_DA/τ_D"],
                     ["R₀ (rayon de Förster) : distance pour laquelle E = 50 %, typiquement 2 à 9 nm",
                      "κ² : facteur d'orientation, de 0 à 4 ; vaut 2/3 en régime isotrope rapide",
                      "J(λ) : intégrale de recouvrement des spectres donneur/accepteur",
                      "Dépendance en r⁻⁶ : +50 % de distance divise E par plus de dix"],
                     note="« Règle moléculaire du nanomètre » — fenêtre utile 2 à 10 nm")

    d.bullets_slide("Les quatre conditions du FRET", "Chapitre 7.1",
                    ["Recouvrement spectral : l'émission du donneur doit recouvrir l'absorption de "
                     "l'accepteur — quantifié par J(λ)",
                     "Proximité : r < 10 nm, typiquement 2 à 8 nm",
                     "Orientation : les dipôles de transition ne doivent pas être perpendiculaires (κ² ≠ 0)",
                     "Rendement quantique du donneur suffisant et durée de vie compatible",
                     "Transfert NON RADIATIF : aucun photon n'est émis puis réabsorbé",
                     "Mécanisme : couplage dipôle-dipôle entre donneur excité et accepteur"], 17,
                    banner="Un signal FRET prouve une proximité < 10 nm, PAS nécessairement une "
                           "interaction directe : deux protéines peuvent appartenir au même complexe sans "
                           "se toucher", bcolor=("red",))

    d.table_slide("Comment mesurer le FRET ?", "Chapitre 7.3 — modalités expérimentales",
                  ["Méthode", "Principe", "Avantage", "Limite"],
                  [["Ratio d'émission", "I_accepteur / I_donneur", "simple, temps réel, cellules vivantes",
                    "trois corrections de diaphonie"],
                   ["Photoblanchiment accepteur", "restauration de l'émission du donneur",
                    "robuste, peu de contrôles", "destructif, point final"],
                   ["FLIM-FRET", "durée de vie τ_D avec/sans accepteur",
                    "indépendant des concentrations", "instrumentation coûteuse"],
                   ["smFRET", "TIRF sur molécules uniques", "révèle les sous-populations",
                    "préparation exigeante"],
                   ["TR-FRET / HTRF®", "donneur lanthanide, lecture retardée",
                    "élimine l'autofluorescence, HTS", "réactifs coûteux"]], 13)

    d.bullets_slide("Applications du FRET", "Chapitre 7.4 — biochimie-génétique",
                    ["Interactions protéine-protéine in cellulo : fusions CFP/YFP ou EGFP/mCherry",
                     "Biosenseurs conformationnels : caméléons calciques, rapporteurs d'activité kinase",
                     "qPCR TaqMan : sonde FAM (donneur) / BHQ-1 (quencher) hydrolysée par la Taq",
                     "Balises moléculaires : épingle à cheveux maintenant fluorophore et quencher à < 2 nm",
                     "Dosages homogènes TR-FRET : sans lavage, format 384 ou 1 536 puits",
                     "Contrôles indispensables : donneur seul · accepteur seul · fusion D-A (positif) · "
                     "paire non interagissante (négatif) · titration D/A"], 16.5)

    d.reflexion_slide(
        "τ_D = 2,60 ns et τ_DA = 1,45 ns pour un couple CFP/YFP (R₀ = 4,9 nm). Quelle distance sépare les "
        "deux fluorophores ?",
        ["Quelle formule relie E aux durées de vie ?",
         "Comment inverser E = R₀⁶/(R₀⁶ + r⁶) ?",
         "Pourquoi la mesure par durée de vie est-elle plus fiable que par intensité ?"],
        ["E = 1 − τ_DA/τ_D = 1 − 1,45/2,60 = 0,442, soit 44,2 %.",
         "r = R₀ × ((1−E)/E)^(1/6) = 4,9 × (0,558/0,442)^(1/6) = 4,9 × 1,0397 = 5,09 nm.",
         "La mesure par durée de vie (FLIM) est indépendante des concentrations locales, de "
         "l'épaisseur de l'échantillon et de la diaphonie spectrale : c'est la méthode de référence.",
         "À 10 nm, E ne vaudrait que 1,4 % — dans le bruit : d'où la limite communément retenue."])

    d.recap_slide("Récapitulatif — Partie 3",
                  [("FLUORESCENCE", ["Jablonski : absorption 10⁻¹⁵ s, fluorescence 10⁻⁹ s",
                                     "Kasha : émission depuis S₁ v=0",
                                     "Stokes : λ_em > λ_ex",
                                     "Φ_F = k_r/(k_r+k_nr) ; F ∝ c si A < 0,05"]),
                   ("INSTRUMENT ET PIÈGES", ["Détection à 90° → fond noir → ×100 à ×1000",
                                             "Cuve quartz 4 faces polies",
                                             "Effet de filtre interne au-delà de A = 0,05",
                                             "Quenching, photoblanchiment, O₂ dissous"]),
                   ("FRET", ["E = R₀⁶/(R₀⁶+r⁶), fenêtre 2–10 nm",
                             "R₀ : E = 50 %, typiquement 2–9 nm",
                             "4 conditions : J(λ), r, κ², Φ_D",
                             "Contrôles D seul, A seul, fusion, paire négative"])],
                  formule="E = R₀⁶ / (R₀⁶ + r⁶)     ·     E = 1 − τ_DA / τ_D")

    # ====================================================== PARTIE 4
    d.section_slide("PARTIE 4 — CHAPITRES 8 ET 9",
                    "Dichroïsme circulaire, SPR et choix méthodologique",
                    ["Principe du dichroïsme circulaire et ellipticité molaire",
                     "Signatures α-hélice, feuillet β et pelote statistique",
                     "Détermination du Tm et thermodynamique du dépliement",
                     "Résonance plasmonique de surface : kon, koff, KD",
                     "Arbre décisionnel et perspectives instrumentales"])

    d.equation_slide("Dichroïsme circulaire : grandeurs", "Chapitre 8.1",
                     ["ΔA = A_G − A_D = Δε · ℓ · c        θ (mdeg) = 32 982 × ΔA",
                      "[θ]_MRW = θ × MRW / (10 × ℓ × c)      avec MRW ≈ 110 g·mol⁻¹"],
                     ["Une lumière polarisée rectilignement se décompose en composantes circulaires "
                      "gauche et droite",
                      "Un chromophore en environnement chiral les absorbe différemment",
                      "Chromophore sondé dans l'UV lointain : la liaison peptidique (n→π* 220 nm, "
                      "π→π* 190 nm)",
                      "Le couplage excitonique des liaisons peptidiques ordonnées crée la signature"],
                     note="MRW = M/(n_résidus − 1), soit environ 110 g·mol⁻¹ pour une protéine moyenne")

    d.figure_slide("Signatures structurales et Tm", "Chapitre 8.2 et 8.3 — figure 10",
                   "fig10_cd",
                   "Figure 10 — Signatures CD, courbe de fusion et conditions opératoires")

    d.table_slide("Signatures de dichroïsme circulaire", "Chapitre 8.2 — UV lointain",
                  ["Structure", "Minima", "Maximum", "[θ] caractéristique"],
                  [["α-hélice", "208 et 222 nm (doublet)", "191–193 nm",
                    "≈ −33 000 aux deux minima ; +62 000 à 192 nm"],
                   ["Feuillet β antiparallèle", "216–218 nm", "195–198 nm",
                    "≈ −18 000 à 218 nm ; +32 000 à 195 nm"],
                   ["Coude β", "220–230 nm (faible)", "200–205 nm", "variable, faible amplitude"],
                   ["Pelote statistique", "195–200 nm", "220 nm (très faible)", "≈ −38 000 à 197 nm"],
                   ["Polyproline II", "206 nm", "226 nm (faible)", "≈ −20 000 à 206 nm"]], 14,
                  note="Indicateur rapide : [θ]₂₂₂/[θ]₂₀₈ ≈ 1,0 → superhélice (coiled-coil) ; < 0,9 → "
                       "hélices isolées. % hélice ≈ ([θ]₂₂₂ / −33 000) × 100")

    d.equation_slide("Détermination du Tm", "Chapitre 8.3 — thermodynamique",
                     ["f_U = ([θ]_obs − [θ]_N) / ([θ]_U − [θ]_N)",
                      "K = f_U / (1 − f_U)        ΔG° = −RT · ln K",
                      "Au Tm : f_U = 0,5 · K = 1 · ΔG° = 0"],
                     ["Suivi de [θ]₂₂₂ de 20 à 95 °C, rampe de 1 °C/min, cuve de 1 mm scellée",
                      "Normalisation entre les lignes de base native et dépliée",
                      "Ajustement d'une sigmoïde à deux états, puis analyse de van 't Hoff pour ΔH_vH",
                      "Applications : ingénierie de protéines, thermal shift, formulation biopharmaceutique"],
                     note="Vérifier systématiquement la RÉVERSIBILITÉ par un cycle de refroidissement : une "
                          "agrégation invalide l'exploitation thermodynamique")

    d.bullets_slide("Dichroïsme circulaire : pièges opératoires", "Chapitre 8.4",
                    ["Tampons à PROSCRIRE : Tris, HEPES concentré, DTT, imidazole, Cl⁻ > 50 mM, détergents",
                     "Tampon de référence : phosphate de sodium 5 à 20 mM ; utiliser NaF plutôt que NaCl",
                     "Tension du photomultiplicateur (HT) < 600 V sur toute la plage — au-delà, données "
                     "non exploitables",
                     "Purge à l'azote 3 à 5 L/min pendant 20 min avant allumage de la lampe",
                     "Concentration 0,1–0,5 mg/mL en UV lointain, cuve 0,1 à 1 mm",
                     "3 à 5 accumulations, pas de 1 nm, 20 à 50 nm/min",
                     "Déconvolution : CDSSTR, SELCON3 ou CONTIN/LL (serveur DichroWeb)"], 16.5,
                    banner="Le CD donne une composition globale en structures secondaires, JAMAIS une "
                           "structure à résolution atomique", bcolor=("red",))

    d.figure_slide("SPR : dispositif et sensorgramme", "Chapitre 9.1 — figure 11",
                   "fig11_spr",
                   "Figure 11 — Configuration de Kretschmann et titration cinétique")

    d.equation_slide("Modèle cinétique de Langmuir 1:1", "Chapitre 9.2",
                     ["Association : R(t) = R_eq · (1 − e^(−(k_on·C + k_off)·t))",
                      "Dissociation : R(t) = R₀ · e^(−k_off·(t − t₀))",
                      "K_D = k_off / k_on        t₁/₂ = ln 2 / k_off"],
                     ["1 RU ≈ 10⁻⁶ unité d'indice ≈ 1 pg·mm⁻² de matière fixée",
                      "R_max théorique = (M_analyte/M_ligand) × R_ligand × stœchiométrie",
                      "Analyse globale : ajustement simultané de toutes les concentrations",
                      "Qualité : χ² < 10 % de R_max et résidus sans structure systématique"],
                     note="Viser R_max < 100 RU pour éviter la limitation par transport de masse")

    d.table_slide("Ordres de grandeur cinétiques", "Chapitre 9.2 — repères biologiques",
                  ["Système", "k_on (M⁻¹s⁻¹)", "k_off (s⁻¹)", "K_D"],
                  [["Anticorps-antigène (haute affinité)", "10⁵–10⁶", "10⁻⁴–10⁻⁵", "0,1–10 nM"],
                   ["Anticorps IgM (faible affinité)", "10⁴–10⁵", "10⁻²", "0,1–1 µM"],
                   ["Facteur de transcription-ADN", "10⁶–10⁸", "10⁻³–10⁻¹", "1 pM–10 nM"],
                   ["Biotine-streptavidine", "10⁷", "10⁻⁶", "≈ 10⁻¹⁴ M"],
                   ["Enzyme-inhibiteur compétitif", "10⁵–10⁷", "10⁻³–1", "nM–µM"],
                   ["Protéine-protéine transitoire", "10⁵", "10⁻¹–1", "µM"]], 14,
                  note="Trois artefacts classiques : effet de masse (bulk shift) · limitation par transport "
                       "de masse · avidité d'un analyte multivalent")

    d.figure_slide("Arbre décisionnel : analyte → technique", "Chapitre 9.3 — figure 12",
                   "fig12_arbre",
                   "Figure 12 — Du problème analytique à la technique spectrale")

    d.figure_slide("Synthèse critique des méthodes", "Chapitre 9.3 — figure 13",
                   "fig13_synthese",
                   "Figure 13 — Profil comparatif et tableau de synthèse opérationnelle")

    d.bullets_slide("Perspectives instrumentales", "Chapitre 9.4",
                    ["Micro-volume sans cuve : 0,5 à 2 µL, trajets 0,03 à 1 mm, cinq décades sans dilution",
                     "Lecteurs multimodes : absorbance, fluorescence, luminescence, polarisation, TR-FRET, "
                     "format 96 à 1 536 puits",
                     "UHPLC-DAD : colonnes sub-2 µm, 1 000 à 1 500 bar, spectres à 100 Hz, pureté de pic",
                     "Orbitrap : R > 240 000, exactitude < 2 ppm — protéomique",
                     "HR-ICP-MS : métaux traces au sub-ppt, résolution des interférences polyatomiques",
                     "BLI (Octet®) : alternative à la SPR sans microfluidique, format plaque",
                     "Nano-DSF et MST : stabilité et affinités sur quelques microlitres"], 16.5,
                    banner="Ces techniques ne remplacent pas la spectrophotométrie : elles la complètent. "
                           "A₂₆₀ reste le contrôle de première intention avant tout séquençage.",
                    bcolor=("green",))

    d.reflexion_slide(
        "Un sensorgramme montre une dissociation quasi nulle et une régénération impossible. Trois "
        "hypothèses et leurs solutions ?",
        ["Que vaut k_off si la ligne reste plate pendant 240 s ?",
         "Un analyte bivalent se comporte-t-il comme un analyte monovalent ?",
         "Comment tester une liaison non spécifique à la matrice ?"],
        ["Affinité réellement très forte (k_off < 10⁻⁵ s⁻¹, t₁/₂ > 19 h) : passer en titration à "
         "l'équilibre pour estimer K_D.",
         "Artefact d'AVIDITÉ : analyte multivalent fixé sur plusieurs ligands. Solutions : inverser "
         "l'orientation, utiliser un Fab monovalent, réduire la densité (R_max < 50 RU).",
         "Liaison NON SPÉCIFIQUE : ajouter 0,05 % de P20, augmenter la force ionique, bloquer à "
         "l'éthanolamine, soustraire le canal de référence.",
         "Régénération : tester par paliers glycine pH 2,5 → 2,0 → 1,5, NaOH 10–50 mM, NaCl 1–2 M, en "
         "vérifiant > 90 % de capacité conservée. Sinon : cinétique en cycle unique."])

    d.recap_slide("Récapitulatif — Partie 4",
                  [("DICHROÏSME CIRCULAIRE", ["α-hélice : 208 et 222 nm, +192 nm",
                                              "Feuillet β : 217–218 nm",
                                              "Pelote : 197 nm",
                                              "Tm : f_U = 0,5, K = 1, ΔG° = 0",
                                              "Tampon phosphate, HT < 600 V"]),
                   ("SPR", ["1 RU ≈ 1 pg·mm⁻²",
                            "K_D = k_off/k_on",
                            "t₁/₂ = ln2/k_off",
                            "R_max < 100 RU",
                            "Double référence obligatoire"]),
                   ("CHOIX MÉTHODOLOGIQUE", ["Nature de l'analyte ?",
                                             "Grandeur recherchée ?",
                                             "Matrice et interférents ?",
                                             "Exactitude requise ?",
                                             "Méthodes orthogonales = fiabilité"])],
                  formule="Aucune technique n'est universelle — le professionnel choisit, justifie et "
                          "documente")

    # ====================================================== TD / TP
    d.section_slide("TRAVAUX DIRIGÉS ET PRATIQUES",
                    "Mise en application — 18 heures",
                    ["TD : 10 questions de synthèse (20 pts)",
                     "TD : 10 exercices de calcul corrigés (40 pts)",
                     "TD : 20 QCM avec justification (20 pts)",
                     "TP 1 : Beer-Lambert et dosage Bradford",
                     "TP 2 : quantification et qualité d'un ADN génomique",
                     "TP 3 : spectrofluorimétrie, SYBR Green I et FRET"])

    d.table_slide("Barème des travaux dirigés", "Répartition des 80 points",
                  ["Partie", "Décompte", "Total", "Critères"],
                  [[a, c, dd, e] for a, c, dd, e in [
                      ("Questions de synthèse", "10 × 2 pts", "20 pts",
                       "exactitude 50 % · argumentation 30 % · unités SI 20 %"),
                      ("Exercices de calcul", "10 × 4 pts", "40 pts",
                       "formule 1 · application 1,5 · chiffres significatifs 0,5 · interprétation 1"),
                      ("QCM", "20 × 1 pt (−0,25 si faux)", "20 pts", "correction automatisée"),
                      ("Total", "—", "80 pts → /20", "20 % de la note du module")]], 14,
                  note="QCM : 30 minutes, soit 90 secondes par question. Note plancher fixée à 0.")

    for tp in TP:
        d.twocol_slide(f"TP {tp['num']} — {tp['titre'][:58]}",
                       f"{tp['duree']} · 5 binômes",
                       tp["objectifs"],
                       [f"{e.split('—')[0].strip()} : {e.split('—')[1].split('(')[0].strip()}"
                        for e, _ in tp["protocole"]],
                       "OBJECTIFS PÉDAGOGIQUES", "DÉROULÉ DE LA SÉANCE",
                       LBLUE, NAVY, LAMBER, AMBER, 15)

    # QCM d'auto-evaluation (8 items projetes)
    for k in (0, 1, 3, 6, 9, 12, 14, 17):
        q, props, ok, just = QCM[k]
        d.qcm_slide(k + 1, q, props, ok, just)

    # ------------------------------------------------------------ CLOTURE
    d.recap_slide("Synthèse générale du module 3",
                  [("À MAÎTRISER ABSOLUMENT",
                    ["A = ε·ℓ·c et le domaine 0,2 < A < 0,8",
                     "Facteurs 50 / 33 / 40 et les deux ratios",
                     "Choisir entre A₂₈₀, Bradford, Lowry et BCA",
                     "E = R₀⁶/(R₀⁶+r⁶) et la fenêtre 2–10 nm",
                     "Signatures CD 208/222 et 218 nm",
                     "K_D = k_off/k_on"]),
                   ("RÉFLEXES PROFESSIONNELS",
                    ["Blanc de matrice identique à l'échantillon",
                     "Diluer pour rentrer dans le domaine",
                     "Gamme encadrant l'inconnu, triplicats indépendants",
                     "Contrôler A₃₂₀ et la propreté des cuves",
                     "Citer méthode ET étalon dans tout résultat",
                     "Confirmer par une méthode orthogonale"]),
                   ("POUR ALLER PLUS LOIN",
                    ["Skoog, Holler & Crouch (2018)",
                     "Wilson & Walker (2018)",
                     "Lakowicz (2006) — fluorescence",
                     "Greenfield (2006) — CD",
                     "Pace et al. (1995) — ε des protéines",
                     "Bradford (1976), Smith et al. (1985)"])],
                  formule="Mesurer, c'est comparer — et toute mesure sans incertitude n'est pas un résultat")

    s = d._new(NAVY)
    d._textbox(s, MARGIN, 6.0, CONTENT_W, 3.0, ["FIN DU MODULE 3"], 40, "fin",
               PP_ALIGN.CENTER, WHITE, bullet=False)
    d._textbox(s, MARGIN, 9.2, CONTENT_W, 2.0, ["Spectrophotométrie moléculaire"], 24, "fin2",
               PP_ALIGN.CENTER, RGBColor(0xFF, 0xD5, 0x4F), bullet=False)
    d._textbox(s, MARGIN, 11.8, CONTENT_W, 3.6,
               ["Prochaine étape : fascicule de travaux dirigés et préparation du TP 1",
                "Documents disponibles sur le serveur pédagogique :",
                "polycopié de cours · fascicule TD corrigé · fascicule TP · version HTML interactive"],
               16, "fin3", PP_ALIGN.CENTER, RGBColor(0xCF, 0xE2, 0xF3), bullet=False)
    d._footer(s, "Fin de présentation")

    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "M3_Diaporama_Spectrophotometrie.pptx")
    d.save(out)
    print("  Contrôle anti-chevauchement…")
    check_overlaps()
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Génération du diaporama PPTX du Module 3")
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "output"))
    a = ap.parse_args()
    print("[Module 3] Génération du diaporama PowerPoint")
    build(os.path.abspath(a.outdir))
    print("[Module 3] Diaporama terminé.")
