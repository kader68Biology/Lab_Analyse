#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 5 — TECHNIQUES DE CHROMATOGRAPHIE  (L3 Techniques de laboratoire)
 Script 3/5 : GENERATEUR DE DIAPORAMA .PPTX
-----------------------------------------------------------------------------
 Charte imposee :
   * 16:9 (33,87 x 19,05 cm), fond blanc, barre de titre vert sombre #0d4f3c
   * Calibri : titres 26-28 pt, corps 14-18 pt
   * Maximum 10 lignes par diapositive
   * Cadres positionnes sur une grille stricte : AUCUN chevauchement
     (verification geometrique automatique en fin de generation)
   * Diapositives « Question de reflexion » sur fond bleu clair
   * Diapositives recapitulatives vertes en fin de chaque partie
 Sortie : M5_Diaporama_Chromatographie.pptx
 Usage  : python3 pptx_module5_chroma.py [--outdir ../output]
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
from contenu_module5_chroma import META, QCM, TP  # noqa: E402

# ---------------------------------------------------------------------------
# CHARTE
# ---------------------------------------------------------------------------
NAVY = RGBColor(0x0D, 0x4F, 0x3C)   # vert sombre chromatographie
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BLACK = RGBColor(0x1A, 0x1A, 0x1A)
GREY = RGBColor(0x55, 0x55, 0x55)
LBLUE = RGBColor(0xE8, 0xF1, 0xFA)
LGREEN = RGBColor(0xE8, 0xF5, 0xE9)
GREEN = RGBColor(0x2E, 0x7D, 0x32)
LAMBER = RGBColor(0xFF, 0xF8, 0xE1)
AMBER = RGBColor(0xF9, 0xA8, 0x25)
LRED = RGBColor(0xFB, 0xE9, 0xE9)
RED = RGBColor(0xA0, 0x2C, 0x2C)   # rouge sobre des corriges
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
        r.text = txt or f"Module 5 — Techniques de chromatographie · diapositive {self.n}"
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
                c.fill.fore_color.rgb = RGBColor(0xF2, 0xF8, 0xF5) if i % 2 else WHITE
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
        self._textbox(s, MARGIN, 4.6, CONTENT_W, 2.2, ["MODULE 5"], 44,
                      "m", PP_ALIGN.CENTER, WHITE, bullet=False)
        self._textbox(s, MARGIN, 6.9, CONTENT_W, 1.8, ["TECHNIQUES DE CHROMATOGRAPHIE"], 30,
                      "st", PP_ALIGN.CENTER, RGBColor(0xFF, 0xD5, 0x4F), bullet=False)
        self._card(s, MARGIN, 10.6, 15.4, 5.6, "CONTENU DU MODULE",
                   ["Principes, k', α, N, Rs et van Deemter",
                    "Chromatographie sur couche mince et HPTLC",
                    "HPLC / UHPLC : architecture, phases, modes",
                    "Détecteurs : UV-DAD, fluorescence, RID, ELSD, MS",
                    "Exclusion stérique et chromatographie d'affinité",
                    "CPG, LC-MS/MS et validation ICH Q2(R1)"], LBLUE, NAVY, 18, 14.5, "c1")
        self._card(s, MARGIN + 16.2, 10.6, 15.4, 5.6, "ORGANISATION",
                   [META["volume"], META["semestre"],
                    "9 chapitres · 12 planches figuratives",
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

    d.bullets_slide("Objectifs pédagogiques du module", "Ce que vous saurez faire à l'issue des 20 heures",
                    [o for o in META["objectifs"][:8]], 15,
                    banner="Évaluation : contrôle continu CC1 20 % · comptes rendus de TP 30 % · "
                           "examen final écrit 1 h 30 — 50 %", bcolor=("green",))

    d.table_slide("Progression pédagogique", "Répartition des 20 heures",
                  ["Séance", "Contenu", "Support"],
                  [["Séance 1 — CM 2 h", "Principes, k', α, N, Rs, van Deemter", "Chap. 1"],
                   ["Séance 2 — CM 2 h", "CCM/HPTLC puis architecture HPLC/UHPLC", "Chap. 2–3"],
                   ["Séance 3 — CM 2 h", "Modes HPLC, détecteurs, exclusion stérique", "Chap. 4–5"],
                   ["Séance 4 — CM 2 h", "Affinité, CPG, LC-MS/MS, arbre décisionnel", "Chap. 6–9"],
                   ["TD 1 à 3 — 6 h", "Synthèses, calculs, QCM commentés", "Fascicule TD"],
                   ["TP 1 — 3 h", "CCM : séparation d'acides aminés et de colorants", "Fascicule TP"],
                   ["TP 2 — 3 h", "HPLC-RP : conformité, van Deemter, dosage caféine", "Fascicule TP"],
                   ["TP 3 — 3 h", "IMAC Ni-NTA et contrôle de pureté par SEC", "Fascicule TP"]], 14)

    # ====================================================== PARTIE 1
    d.section_slide("PARTIE 1 — CHAPITRE 1",
                    "Principes et grandeurs fondamentales",
                    ["Principe d'une séparation chromatographique",
                     "Classification des mécanismes de rétention",
                     "Facteur de rétention k', sélectivité α",
                     "Efficacité N, hauteur de plateau H, résolution Rs",
                     "Équation de van Deemter et conformité du système"])

    d.bullets_slide("Définition et positionnement", "Chapitre 1.1",
                    ["Distribution différentielle des solutés entre DEUX phases non miscibles",
                     "  Phase stationnaire — fixe",
                     "  Phase mobile — percole à travers ou le long de la première",
                     "Chaque soluté migre d'autant plus lentement qu'il interagit avec la phase "
                     "stationnaire",
                     "Tswett, 1903 : pigments végétaux sur carbonate de calcium (khrôma + graphein)",
                     "Du métabolite de 100 g·mol⁻¹ à l'anticorps de 150 000 g·mol⁻¹",
                     "Différence avec la spectrophotométrie : la chromatographie SÉPARE avant de "
                     "détecter"], 16.5,
                    banner="Toute chromatographie se définit par le triplet : phase stationnaire · "
                           "phase mobile · mécanisme de rétention", bcolor=("amber",))

    d.figure_slide("Principe d'une séparation", "Chapitre 1.1 — figure 1",
                   "fig01_principe_chromatographie",
                   "Figure 1 — Migration différentielle, chromatogramme et grandeurs fondamentales")

    d.table_slide("Classification par mécanisme de rétention", "Chapitre 1.2",
                  ["Mécanisme", "Base physico-chimique", "Phase stationnaire", "Application"],
                  [["Partage", "solubilité différentielle", "liquide greffé, polysiloxane",
                    "métabolites, acides gras"],
                   ["Adsorption", "interactions de surface", "silice nue, alumine",
                    "lipides, pigments, CCM"],
                   ["Phase inverse", "effet hydrophobe", "C18, C8, phényl",
                    "peptides, médicaments"],
                   ["Échange d'ions", "attraction électrostatique", "SCX, SAX",
                    "protéines, nucléotides"],
                   ["Exclusion stérique", "tamisage moléculaire", "gel poreux calibré",
                    "masse molaire, agrégats"],
                   ["Affinité", "reconnaissance biospécifique", "Ni-NTA, protéine A",
                    "protéines recombinantes"],
                   ["Chirale", "complexes diastéréoisomères", "polysaccharide, cyclodextrine",
                    "énantiomères"],
                   ["HILIC", "partage dans l'eau adsorbée", "silice, amide, zwitterionique",
                    "sucres, nucléosides"]], 13)

    d.equation_slide("Grandeurs de rétention", "Chapitre 1.3",
                     ["t'_R = t_R − t₀        V_R = t_R × F",
                      "k' = (t_R − t₀) / t₀ = K × (V_S/V_M)"],
                     ["t₀ : temps mort, mesuré à l'uracile (RP), au nitrate (IEC), au méthane (CPG)",
                      "k' est INDÉPENDANT du débit et de la longueur de colonne : c'est la grandeur "
                      "de transfert de méthode",
                      "K : constante de distribution thermodynamique · β = V_M/V_S : rapport de phase",
                      "Domaine optimal : 2 ≤ k' ≤ 10"],
                     note="Un k' calculé avec un t₀ erroné est faux : 10 % d'erreur sur t₀ se "
                          "propagent intégralement à k' puis à Rs")

    d.table_slide("Lecture du facteur de rétention", "Chapitre 1.4 — diagnostic et conduite à tenir",
                  ["k'", "Position du pic", "Diagnostic", "Conduite à tenir"],
                  [["< 1", "près du front", "coélution avec la matrice", "réduire la force éluante"],
                   ["1–2", "acceptable bas", "séparation fragile", "vérifier Rs sur la paire critique"],
                   ["2–10", "domaine optimal", "bon compromis", "conserver"],
                   ["10–20", "pic tardif", "pic élargi, analyse longue", "augmenter la force éluante"],
                   ["> 20", "très tardif", "LQ dégradée, dilution", "gradient obligatoire"]], 14.5)

    d.equation_slide("Sélectivité et efficacité", "Chapitres 1.5 et 1.6",
                     ["α = k'₂ / k'₁ ≥ 1        (grandeur THERMODYNAMIQUE)",
                      "N = 5,54 (t_R / w½)²        H = L / N        (grandeurs CINÉTIQUES)"],
                     ["α se modifie par la chimie : phase stationnaire, modificateur, pH, température",
                      "N se modifie par la physique : débit, granulométrie, longueur, viscosité",
                      "α = 1 signifie coélution exacte : AUCUNE augmentation de N ne séparera",
                      "Colonne bien remplie : hauteur réduite h = H/dp comprise entre 2 et 3"],
                     note="Confondre grandeur thermodynamique et grandeur cinétique conduit aux "
                          "mauvais choix d'optimisation")

    d.equation_slide("Résolution : l'équation de Purnell", "Chapitre 1.7 — équation maîtresse",
                     ["Rs = 2 (t_R2 − t_R1) / (w_b1 + w_b2) = 1,18 (t_R2 − t_R1) / (w½₁ + w½₂)",
                      "Rs = (√N / 4) × ((α − 1)/α) × (k' / (1 + k'))"],
                     ["Terme d'EFFICACITÉ en √N : quadrupler N ne double que Rs",
                      "Terme de SÉLECTIVITÉ : très sensible près de α = 1 — le levier le plus puissant",
                      "Terme de RÉTENTION : saturé dès k' ≈ 5, borné par 1",
                      "α de 1,02 à 1,10 → résolution × 4,6, gratuitement"],
                     note="Cible universelle : Rs ≥ 1,5 — séparation à la ligne de base, moins de "
                          "0,1 % de recouvrement")

    d.table_slide("Lecture de la résolution", "Chapitre 1.7 — décision analytique",
                  ["Rs", "Aspect des pics", "Recouvrement", "Décision"],
                  [["0,5", "un seul pic bosselé", "≈ 30 %", "séparation inexistante"],
                   ["0,8", "vallée haute", "≈ 10 %", "intégration non fiable"],
                   ["1,0", "vallée à mi-hauteur", "≈ 2,3 %", "qualitatif seulement"],
                   ["1,5", "retour à la ligne de base", "≈ 0,1 %", "RÉFÉRENCE — quantification fiable"],
                   ["2,0", "nettement séparés", "négligeable", "confortable, marge de vieillissement"],
                   ["> 2,5", "large intervalle vide", "nul", "surqualité : raccourcir l'analyse"]], 14)

    d.reflexion_slide(
        "Une séparation présente Rs = 0,90 avec N = 8 000, α = 1,04 et k' = 2,5. "
        "Faut-il allonger la colonne ou changer la chimie du système ?",
        ["Comment varie Rs avec N ? Et avec α au voisinage de 1 ?",
         "Quelle valeur de N faudrait-il pour atteindre Rs = 1,5 ?",
         "Quelle valeur de α suffirait, à N constant ?",
         "Quel est le coût de chaque stratégie en durée et en pression ?"],
        ["Par l'efficacité : il faut multiplier N par 5,97, soit 90 cm de colonne — durée et "
         "pression × 6, au-delà des capacités d'une HPLC conventionnelle.",
         "Par la sélectivité : il suffit de porter α de 1,04 à 1,10, ce qui s'obtient en changeant "
         "de modificateur (ACN ↔ MeOH), de pH, de température ou de chimie de phase.",
         "Coût : plusieurs milliers d'euros et 6 fois plus de temps d'un côté ; nul ou une colonne "
         "de l'autre, à durée inchangée.",
         "CONCLUSION : on optimise TOUJOURS la sélectivité d'abord, l'efficacité en dernier recours."])

    d.figure_slide("Équation de van Deemter", "Chapitre 1.8 — figure 2",
                   "fig02_van_deemter",
                   "Figure 2 — H = A + B/u + C·u : les trois contributions à l'élargissement",
                   ["A — chemins multiples entre particules",
                    "  A = 2λ·dp, indépendant de u",
                    "B/u — diffusion axiale (Fick)",
                    "  B = 2γ·D_M, domine à faible débit",
                    "C·u — transfert de masse",
                    "  C_M ∝ dp²/D_M, domine à fort débit",
                    "u_opt = √(B/C)",
                    "H_min = A + 2√(B·C)"])

    d.equation_slide("UHPLC : le gain et son prix", "Chapitre 1.8 — conséquences pratiques",
                     ["A ∝ dp     et     C_M ∝ dp²",
                      "Loi de Darcy :  ΔP ∝ η·L·u / dp²"],
                     ["Diviser dp par 2,9 (5 → 1,7 µm) abaisse H_min et APLATIT la branche droite",
                      "On peut alors travailler à 3–4 fois u_opt sans perte d'efficacité",
                      "Colonne raccourcie dans le même rapport : analyse 6 à 10 fois plus rapide",
                      "Prix : la contre-pression est multipliée par (5,0/1,7)² ≈ 8,6"],
                     note="D'où les systèmes 1 000–1 500 bar, les tubulures de faible volume et les "
                          "détecteurs à 40 Hz")

    d.table_slide("Test de conformité du système (SST)", "Chapitre 1.9 — exigence ICH / Ph. Eur.",
                  ["Paramètre", "Critère d'acceptation", "Signification d'un écart"],
                  [["Résolution Rs", "≥ 1,5 (≥ 2,0 recommandé)", "coélution, intégration faussée"],
                   ["Efficacité N", "≥ 2 000 plateaux", "colonne dégradée ou mal montée"],
                   ["Facteur de traînée T", "0,8 ≤ T ≤ 1,5", "silanols libres, volume mort"],
                   ["Répétabilité des aires", "CV ≤ 1,0 % sur n = 6", "injecteur, dégazage, fuite"],
                   ["Répétabilité de tR", "CV ≤ 0,5 %", "pompe instable, four non thermostaté"],
                   ["Rapport S/N à la LQ", "≥ 10", "lampe ou détecteur en fin de vie"]], 14,
                  note="Aucune injection d'échantillon n'est autorisée avant validation du test de "
                       "conformité")

    d.recap_slide("Récapitulatif — Partie 1",
                  [("LES CINQ GRANDEURS",
                    ["k' = (tR − t₀)/t₀ — position",
                     "α = k'₂/k'₁ — discrimination",
                     "N = 5,54 (tR/w½)² — finesse",
                     "Rs — qualité de séparation",
                     "T — symétrie du pic"]),
                   ("LES TROIS LEVIERS",
                    ["Sélectivité α — chimie du système",
                     "  → le plus puissant",
                     "Rétention k' — force éluante",
                     "  → saturé dès k' ≈ 5",
                     "Efficacité N — physique",
                     "  → varie en √N seulement"]),
                   ("LES VALEURS CIBLES",
                    ["2 ≤ k' ≤ 10",
                     "Rs ≥ 1,5",
                     "0,8 ≤ T ≤ 1,5",
                     "N ≥ 2 000",
                     "h = H/dp entre 2 et 3",
                     "CV(aires) ≤ 1 %"])],
                  formule="Rs = (√N/4) · ((α−1)/α) · (k'/(1+k'))  —  l'équation maîtresse de la "
                          "chromatographie")

    # ====================================================== PARTIE 2
    d.section_slide("PARTIE 2 — CHAPITRES 2 ET 3",
                    "CCM, HPLC et UHPLC",
                    ["Chromatographie planaire : principe et rapport frontal",
                     "Phases stationnaires et série éluotropique",
                     "Révélation et HPTLC",
                     "Architecture d'une chaîne HPLC/UHPLC",
                     "Phases greffées, phases mobiles, gradient",
                     "Les six modes de la chromatographie liquide"])

    d.bullets_slide("La CCM : principe et usages", "Chapitre 2.1",
                    ["Chromatographie PLANAIRE : couche de 0,10 à 0,25 mm sur verre, aluminium ou "
                     "polyester",
                     "La phase mobile progresse par CAPILLARITÉ, sans pompe",
                     "Séparation développée et non éluée : les solutés restent sur la plaque",
                     "Quatre usages irremplaçables :",
                     "  Suivi de réaction en synthèse organique",
                     "  Criblage rapide de conditions avant transposition en HPLC",
                     "  Contrôle d'identité des drogues végétales (pharmacopée)",
                     "  Analyse de 10 à 40 échantillons EN PARALLÈLE sur une même plaque"], 16.5,
                    banner="Coût inférieur à 0,50 € par échantillon — aucune colonne ne permet le "
                           "parallélisme de la CCM", bcolor=("green",))

    d.equation_slide("Le rapport frontal Rf", "Chapitre 2.3",
                     ["Rf = d_soluté / d_front        0 ≤ Rf ≤ 1        hRf = 100 × Rf",
                      "k' = (1 − Rf) / Rf        et        Rf = 1 / (1 + k')"],
                     ["Les deux distances se mesurent depuis la ligne de dépôt",
                      "Le Rf N'EST PAS une constante physique : il dépend de la couche, de l'éluant, "
                      "de la saturation de la cuve, de la température et de l'humidité",
                      "Reproductibilité inter-laboratoires : ± 0,05 au mieux",
                      "Une identification par Rf exige TOUJOURS un témoin authentique co-migré"],
                     note="Fenêtre optimale : 0,30 < Rf < 0,50 — exactement l'équivalent du domaine "
                          "2 < k' < 10 en HPLC")

    d.figure_slide("Plaque CCM et exploitation", "Chapitre 2.3 — figure 3",
                   "fig03_ccm_plaque",
                   "Figure 3 — Plaque développée, calcul des Rf et fenêtre optimale")

    d.table_slide("Série éluotropique sur silice", "Chapitre 2.4 — paramètre ε° de Snyder",
                  ["Solvant", "ε°", "Miscible à l'eau", "Usage"],
                  [["n-Hexane / cyclohexane", "0,00–0,04", "non", "diluant apolaire de base"],
                   ["Toluène", "0,22", "non", "composés aromatiques"],
                   ["Dichlorométhane", "0,32", "non", "solvant intermédiaire"],
                   ["Acétate d'éthyle", "0,45", "peu", "modificateur polaire le plus employé"],
                   ["Acétonitrile", "0,50", "oui", "phases inverses"],
                   ["Méthanol", "0,70", "oui", "modificateur très polaire, 1–20 %"],
                   ["Eau", "> 0,73", "—", "phases greffées et cellulose"]], 14,
                  note="Un éluant = diluant apolaire + modificateur polaire + additif (0,1–1 % "
                       "d'acide ou de base) contre la traînée")

    d.table_slide("Révélation en CCM", "Chapitre 2.6",
                  ["Révélateur", "Nature", "Composés révélés", "Aspect"],
                  [["UV 254 nm", "non destructif", "chromophores conjugués",
                    "taches sombres sur fond vert"],
                   ["UV 365 nm", "non destructif", "flavonoïdes, aflatoxines",
                    "taches colorées sur fond noir"],
                   ["Vapeurs d'iode", "réversible", "révélateur universel", "taches brunes"],
                   ["Ninhydrine + 105 °C", "destructif", "acides aminés, amines primaires",
                    "violet (jaune pour la proline)"],
                   ["Vanilline sulfurique", "destructif", "terpènes, stéroïdes, sucres",
                    "taches multicolores"],
                   ["Ac. phosphomolybdique", "destructif", "composés oxydables", "bleu-vert"],
                   ["Dragendorff", "destructif", "alcaloïdes", "taches orangées"]], 13.5,
                  note="Ninhydrine et révélateurs sulfuriques : pulvérisation sous hotte, gants et "
                       "lunettes obligatoires")

    d.twocol_slide("HPTLC : la CCM haute performance", "Chapitre 2.7",
                   ["Granulométrie 5–6 µm au lieu de 10–15 µm",
                    "Couche de 100–200 µm",
                    "Migration limitée à 4–6 cm",
                    "Dépôt automatisé en bandes de 6 mm",
                    "Cuve à saturation contrôlée (ADC)",
                    "Lecture par densitométrie"],
                   ["N : 500–2 000 → 3 000–5 000",
                    "LD : 0,1–1 µg → 1–100 ng par bande",
                    "Jusqu'à 40 pistes en 10 min",
                    "CV de 1 à 3 %, comparable à l'HPLC",
                    "Réponse NON linéaire (Kubelka-Munk)",
                    "  → régression polynomiale de degré 2",
                    "Monographies de la Pharmacopée européenne"],
                   "OPTIMISATIONS APPORTÉES", "GAINS OBTENUS", LBLUE, NAVY, LGREEN, GREEN, 15)

    d.figure_slide("Architecture d'une chaîne HPLC", "Chapitre 3.2 — figure 4",
                   "fig04_hplc_architecture",
                   "Figure 4 — Les sept modules fonctionnels et la transposition vers l'UHPLC")

    d.bullets_slide("Les sept modules d'une chaîne HPLC", "Chapitre 3.2",
                    ["Réservoirs et dégazeur : un tampon aqueux se conserve 48 h au maximum",
                     "Pompe binaire haute pression (faible volume de mélange) ou quaternaire basse "
                     "pression (plus polyvalente)",
                     "Injecteur automatique : vanne 6 voies, CV ≤ 1 %, carry-over ≤ 0,05 %",
                     "Four : la rétention varie de 1 à 3 % par °C — thermostatation à ± 0,1 °C",
                     "Colonne + précolonne de garde (remplacée toutes les 100 à 300 injections)",
                     "Détecteur : cellule de 10 µL en HPLC, 500 nL à 2 µL en UHPLC",
                     "Acquisition : intégration, étalonnage, audit trail (21 CFR Part 11)"], 16,
                    banner="Volume extra-colonne : σ²_tube = π·r⁴·L/(24·D_M) — passer de 0,17 à "
                           "0,25 mm de d.i. multiplie la dispersion par 4,7", bcolor=("red",))

    d.table_slide("Phases stationnaires greffées", "Chapitre 3.4 — sélectivité",
                  ["Phase", "Interactions dominantes", "Applications"],
                  [["C18 (ODS)", "hydrophobes (dispersion)", "phase de référence — 70 % des méthodes"],
                   ["C8", "hydrophobes plus faibles", "composés très apolaires, protéines"],
                   ["C4 / C3", "hydrophobes faibles", "protéines entières, anticorps"],
                   ["Phényl / phényl-hexyle", "π–π et hydrophobes", "aromatiques, isomères de position"],
                   ["Cyano (CN)", "dipôle-dipôle", "phase normale ET inverse"],
                   ["Amino (NH₂)", "liaisons H, échange d'anions", "sucres, HILIC"],
                   ["Zwitterionique", "partage aqueux, électrostatique", "métabolites polaires"],
                   ["Silice hybride BEH", "hydrophobes", "stabilité pH 1–12, UHPLC"]], 13.5,
                  note="Pores : 80–120 Å pour les petites molécules · 300 Å minimum pour les "
                       "protéines · end-capping contre la traînée des bases")

    d.table_slide("Phases mobiles en RP-HPLC", "Chapitre 3.5 — solvants et additifs",
                  ["Constituant", "Caractéristiques", "Précautions"],
                  [["Eau ultrapure type I", "TOC < 5 ppb, filtrée 0,22 µm",
                    "renouveler quotidiennement"],
                   ["Acétonitrile", "éluant fort, η = 0,37 cP, cut-off 190 nm", "toxique, coûteux"],
                   ["Méthanol", "moins éluant, cut-off 205 nm", "η élevée : pression doublée"],
                   ["Tampon phosphate 10–50 mM", "capacité tampon large", "INCOMPATIBLE MS, précipite"],
                   ["Formiate / acétate d'ammonium", "volatil, compatible MS", "capacité limitée"],
                   ["TFA 0,05–0,1 %", "appariement d'ions, peptides", "supprime le signal ESI"],
                   ["Acide formique 0,1 %", "volatil, compatible MS+", "faible capacité tampon"]], 13.5,
                  note="Force éluante en phase inverse : eau < méthanol < acétonitrile < THF")

    d.twocol_slide("Isocratique ou gradient ?", "Chapitre 3.6",
                   ["Composition CONSTANTE",
                    "Simple, robuste, transférable",
                    "Adapté aux k' d'une fenêtre étroite",
                    "Problème du gradient général :",
                    "  les polaires sortent au front",
                    "  les apolaires en pics larges et tardifs",
                    "Pas de rééquilibrage nécessaire"],
                   ["Composition VARIABLE au cours de l'analyse",
                    "Compresse les pics tardifs, améliore la LD",
                    "k* = (t_G × F)/(1,15 × ΔΦ × V_M × S)",
                    "Exige 10 volumes de colonne de rééquilibrage",
                    "Dwell volume : 0,1–0,4 mL (binaire HP)",
                    "  contre 0,8–2 mL (quaternaire BP)",
                    "→ 1re cause d'échec de transfert de méthode"],
                   "MODE ISOCRATIQUE", "MODE GRADIENT", LBLUE, NAVY, LAMBER, AMBER, 14.5)

    d.table_slide("Les six modes de la chromatographie liquide", "Chapitre 3.7 — vue d'ensemble",
                  ["Mode", "Phase stationnaire", "Phase mobile", "Ordre d'élution"],
                  [["Phase inverse (RP)", "C18, C8, phényl (apolaire)", "eau + ACN ou MeOH",
                    "du plus polaire au plus apolaire"],
                   ["Phase normale (NP)", "silice, amino, diol (polaire)", "hexane + IPA",
                    "du plus apolaire au plus polaire"],
                   ["HILIC", "silice, amide, zwitterionique", "ACN 70–95 % + tampon",
                    "du moins au plus polaire"],
                   ["Échange d'ions", "SCX ou SAX", "gradient de sel ou de pH", "selon la charge nette"],
                   ["Exclusion stérique", "gel poreux calibré", "tampon isocratique",
                    "du plus gros au plus petit"],
                   ["Affinité", "ligand biospécifique", "fixation puis élution compétitive",
                    "tout passe sauf la cible"]], 13)

    d.equation_slide("Échange d'ions : la règle du pI", "Chapitre 3.8",
                     ["pH > pI  ⟹  protéine chargée NÉGATIVEMENT  ⟹  échangeuse d'ANIONS (DEAE, Q)",
                      "pH < pI  ⟹  protéine chargée POSITIVEMENT  ⟹  échangeuse de CATIONS (CM, SP)"],
                     ["DEAE et CM : échangeurs faibles · Q et SP/S : échangeurs forts (pH 2–12)",
                      "Élution par gradient croissant de force ionique (0 → 1 M NaCl) ou de pH",
                      "Capacité très élevée : 50 à 150 mg de protéine par mL de gel",
                      "C'est la technique de purification protéique la plus capacitaire"],
                     note="L'échange d'ions occupe la place de « purification intermédiaire » dans le "
                          "triptyque capture — intermédiaire — polissage")

    d.bullets_slide("HILIC : retenir les très polaires", "Chapitre 3.9",
                    ["Problème : sucres, acides aminés, nucléosides ne sont PAS retenus en phase "
                     "inverse — ils sortent au volume mort avec les sels",
                     "Solution : phase stationnaire polaire + phase mobile à 70–95 % d'acétonitrile",
                     "Une couche d'eau nanométrique s'adsorbe : les solutés s'y partagent",
                     "Ordre d'élution INVERSE de la phase inverse : le plus polaire est le plus retenu",
                     "Gain de sensibilité ESI d'un facteur 3 à 10 (meilleure désolvatation)",
                     "Contraintes : équilibrage long (20–30 volumes), échantillon à dissoudre dans "
                     "un solvant au moins aussi organique que la phase mobile"], 16.5,
                    banner="HILIC et phase inverse sont ORTHOGONALES : deux injections couvrent "
                           "l'ensemble du métabolome", bcolor=("green",))

    d.recap_slide("Récapitulatif — Partie 2",
                  [("CCM ET HPTLC",
                    ["Rf = d_soluté/d_front",
                     "k' = (1 − Rf)/Rf",
                     "Fenêtre optimale 0,30–0,50",
                     "Cuve saturée · dépôt < 3 mm",
                     "Témoin authentique obligatoire",
                     "HPTLC : N × 3, LD ÷ 100"]),
                   ("HPLC / UHPLC",
                    ["7 modules, du réservoir à l'acquisition",
                     "C18 = 70 % des méthodes",
                     "Force éluante : eau < MeOH < ACN",
                     "Gradient : 10 volumes de rééquilibrage",
                     "Dwell volume et transfert de méthode",
                     "UHPLC : ÷ 6 en durée, × 8,6 en pression"]),
                   ("CHOISIR LE MODE",
                    ["Chargé ? → échange d'ions",
                     "Très polaire ? → HILIC",
                     "Selon la taille ? → SEC",
                     "Étiqueté ? → affinité",
                     "Énantiomères ? → phase chirale",
                     "Sinon → phase inverse C18"])],
                  formule="Le choix du mode précède toujours l'optimisation des conditions")

    # ====================================================== PARTIE 3
    d.section_slide("PARTIE 3 — CHAPITRES 4 ET 5",
                    "Détecteurs et exclusion stérique",
                    ["Six critères de choix d'un détecteur",
                     "UV-Vis, DAD et contrôle de pureté de pic",
                     "Fluorescence, RID, ELSD et Corona CAD",
                     "Détection par spectrométrie de masse",
                     "SEC : volumes, K_av, calibration en masse",
                     "Masses moyennes, polydispersité, agrégats"])

    d.bullets_slide("Six critères de choix d'un détecteur", "Chapitre 4.1",
                    ["Sensibilité : LD à S/N = 3 · LQ à S/N = 10",
                     "Sélectivité : universel (RID, ELSD) contre sélectif (fluorescence, MRM)",
                     "Linéarité : de 2 décades (RID) à 6 décades (fluorescence)",
                     "Destructif ou non : l'UV et le RID autorisent la collecte en préparative",
                     "Compatibilité gradient : le RID est strictement isocratique",
                     "Fréquence d'acquisition : minimum 20 points par pic",
                     "  → un pic de 1,8 s en UHPLC impose au moins 11 Hz, en pratique 40 Hz"], 16.5,
                    banner="Aucun détecteur n'est universellement supérieur : le choix est un "
                           "compromis hiérarchisé selon le problème posé", bcolor=("amber",))

    d.twocol_slide("UV-Vis et barrette de diodes", "Chapitres 4.2 et 4.3",
                   ["Loi de Beer-Lambert : A = ε·ℓ·c",
                    "Présent sur 70 % des chaînes HPLC",
                    "Domaine 190–700 nm",
                    "LD : 0,1 à 1 ng injecté",
                    "Linéarité sur 3 décades",
                    "Limite : exige un CHROMOPHORE",
                    "  sucres et lipides saturés invisibles"],
                   ["Spectre complet acquis en continu",
                    "Matrice 3D : A = f(temps, λ)",
                    "Identification par bibliothèque spectrale",
                    "  (match factor ≥ 990/1000)",
                    "CONTRÔLE DE PURETÉ DE PIC",
                    "  → preuve de spécificité exigée par l'ICH",
                    "Extraction de λ a posteriori sans réinjection"],
                   "UV-VIS À LONGUEUR D'ONDE VARIABLE", "DAD / BARRETTE DE DIODES",
                   LBLUE, NAVY, LGREEN, GREEN, 14.5)

    d.figure_slide("Le détecteur à barrette de diodes", "Chapitre 4.3 — figure 5",
                   "fig05_dad_3d",
                   "Figure 5 — Matrice 3D, extraction de chromatogrammes et pureté de pic")

    d.table_slide("Synthèse comparative des détecteurs", "Chapitre 4.8",
                  ["Détecteur", "LD typique", "Linéarité", "Gradient", "Indication privilégiée"],
                  [["UV-Vis", "0,1–1 ng", "3 décades", "oui", "usage général, chromophore"],
                   ["DAD", "0,5–2 ng", "3 décades", "oui", "pureté de pic, identification"],
                   ["Fluorescence", "1–100 pg", "4–6 décades", "oui", "traces, matrices complexes"],
                   ["RID", "0,1–1 µg", "2–3 décades", "NON", "sucres, polymères, SEC"],
                   ["ELSD", "10–100 ng", "2 décades (log)", "oui", "lipides, sans chromophore"],
                   ["Corona CAD", "1–10 ng", "3 décades", "oui", "impuretés sans étalon"],
                   ["MS simple quad", "1–50 pg", "3–4 décades", "oui", "confirmation d'identité"],
                   ["MS/MS (MRM)", "0,1–10 pg", "4–5 décades", "oui", "traces en matrice biologique"]],
                  13)

    d.bullets_slide("Règle de choix du détecteur", "Chapitre 4.8 — trois questions",
                    ["1. L'analyte possède-t-il un chromophore ?",
                     "  Non → ELSD, Corona CAD, RID ou MS",
                     "2. La matrice est-elle complexe (plasma, urine, extrait végétal) ?",
                     "  Oui → fluorescence ou MS/MS en MRM",
                     "3. Faut-il PROUVER l'identité ou la pureté ?",
                     "  Oui → DAD (pureté de pic) et/ou MS (masse exacte)"], 17,
                    banner="Un détecteur ne compense JAMAIS une mauvaise séparation : même en MRM, "
                           "une coélution isobare fausse la quantification par effet de matrice",
                    bcolor=("red",))

    d.equation_slide("SEC : volumes et coefficient de partage", "Chapitre 5.2",
                     ["K_av = (V_e − V₀) / (V_t − V₀)        avec  0 ≤ K_av ≤ 1",
                      "log₁₀ M = a − b · V_e        (dans le domaine de fractionnement)"],
                     ["V₀ : volume interstitiel, mesuré au Blue Dextran 2000",
                      "V_t : volume total, mesuré à l'acétone ou au NaN₃",
                      "K_av = 0 : exclusion totale · K_av = 1 : perméation totale",
                      "K_av > 1 : ANOMALIE — interaction électrostatique ou hydrophobe parasite"],
                     note="Les GROSSES molécules sortent les PREMIÈRES : l'ordre d'élution est "
                          "inverse de l'intuition")

    d.figure_slide("Calibration SEC et agrégats", "Chapitre 5.3 — figure 6",
                   "fig06_sec_calibration",
                   "Figure 6 — Droite log M = f(Ve) et quantification des espèces de haut poids "
                   "moléculaire")

    d.equation_slide("Masses moyennes et polydispersité", "Chapitre 5.4",
                     ["M_n = Σhᵢ / Σ(hᵢ/Mᵢ)        M_w = Σ(hᵢ·Mᵢ) / Σhᵢ",
                      "Ð = M_w / M_n ≥ 1"],
                     ["Ð = 1,00 : strictement monodisperse (protéine pure, oligonucléotide)",
                      "1,0 < Ð < 1,1 : anticorps monoclonal de qualité pharmaceutique",
                      "1,5 < Ð < 3 : polysaccharide naturel, dextran commercial",
                      "Ð > 3 : produit de dégradation, hydrolysat"],
                     note="Spécification biopharmaceutique : monomère ≥ 95 %, agrégats (HMWS) ≤ 5 % "
                          "— souvent ≤ 2 % en voie intraveineuse")

    d.twocol_slide("Masse relative et masse absolue", "Chapitre 5.3 — limite fondamentale",
                   ["La SEC mesure un VOLUME HYDRODYNAMIQUE",
                    "La conversion en masse passe par les standards",
                    "Hypothèse implicite : même forme, même densité",
                    "Fibrinogène (340 kDa réels) :",
                    "  forme allongée → apparaît à 700–800 kDa",
                    "Glycoprotéines : surestimation de 30 à 100 %",
                    "→ toujours mentionner la nature des standards"],
                   ["SEC-MALS : diffusion de lumière multi-angles",
                    "  théorie de Zimm, aucune hypothèse de forme",
                    "  donne aussi le rayon de giration",
                    "Ultracentrifugation analytique (AUC)",
                    "Spectrométrie de masse native",
                    "→ ces méthodes donnent une masse ABSOLUE"],
                   "POURQUOI LA MASSE EST RELATIVE", "COMMENT OBTENIR L'ABSOLUE",
                   LRED, RED, LGREEN, GREEN, 14.5)

    d.recap_slide("Récapitulatif — Partie 3",
                  [("CHOISIR SON DÉTECTEUR",
                    ["Chromophore ? Non → ELSD/CAD/MS",
                     "Matrice complexe ? → FLD ou MS/MS",
                     "Prouver la pureté ? → DAD",
                     "RID : jamais en gradient",
                     "20 points minimum par pic"]),
                   ("MAÎTRISER LA SEC",
                    ["Les grosses sortent EN PREMIER",
                     "K_av = (Ve − V₀)/(Vt − V₀)",
                     "log M = a − b·Ve",
                     "Ð = Mw/Mn ≥ 1",
                     "Volume injecté ≤ 2 % du volume",
                     "NaCl 150–300 mM obligatoire"]),
                   ("LES PIÈGES",
                    ["Masse SEC = masse RELATIVE",
                     "Protéine allongée → surestimée × 2",
                     "K_av > 1 → interaction parasite",
                     "Agrégats ≤ 5 % (spécification)",
                     "Effet de matrice en ESI",
                     "Coélution invisible sans DAD"])],
                  formule="Le détecteur voit ce que la colonne lui présente — la séparation reste la "
                          "première ligne de défense")

    # ====================================================== PARTIE 4
    d.section_slide("PARTIE 4 — CHAPITRES 6 À 9",
                    "Affinité, CPG, LC-MS/MS et stratégie analytique",
                    ["IMAC Ni-NTA et étiquettes de purification",
                     "Immunoaffinité et bilan de purification",
                     "CPG : colonnes, injecteurs, détecteurs, dérivatisation",
                     "LC-MS/MS : ESI, triple quadripôle, mode MRM",
                     "Validation ICH Q2(R1)",
                     "Arbre décisionnel et préparation d'échantillon"])

    d.equation_slide("Affinité : la fenêtre d'affinité utile", "Chapitre 6.1",
                     ["P + L ⇌ PL        K_D = [P][L] / [PL]",
                      "Fixation efficace ET élution possible :  K_D ≈ 10⁻⁴ à 10⁻⁸ M"],
                     ["Facteur de purification de 100 à 1 000 EN UNE SEULE ÉTAPE",
                      "Contre 3 à 10 seulement pour un échange d'ions",
                      "Quatre phases : équilibration, chargement, lavage, élution spécifique",
                      "K_D < 10⁻¹⁰ M (avidine-biotine, 10⁻¹⁵) : élution impossible sans dénaturation"],
                     note="L'affinité optimale n'est PAS l'affinité maximale : une interaction trop "
                          "forte interdit l'élution en conditions natives")

    d.figure_slide("IMAC Ni-NTA et His-Tag", "Chapitre 6.2 — figure 7",
                   "fig07_affinite_his_tag",
                   "Figure 7 — Chélation Ni-NTA/His-Tag, chromatogramme et incompatibilités")

    d.table_slide("Étiquettes de purification", "Chapitre 6.3",
                  ["Étiquette", "Taille", "Ligand immobilisé", "Élution"],
                  [["His₆–His₁₀", "0,8–1,4 kDa", "Ni-NTA, Co-TALON", "imidazole 250–500 mM"],
                   ["GST", "26 kDa", "glutathion immobilisé", "glutathion réduit 10–20 mM"],
                   ["MBP", "42 kDa", "amylose réticulé", "maltose 10 mM"],
                   ["FLAG", "1 kDa", "anticorps M1/M2", "peptide FLAG ou EDTA"],
                   ["Strep-tag II", "1 kDa", "Strep-Tactin", "desthiobiotine 2,5 mM"],
                   ["SUMO", "11 kDa", "Ni-NTA", "clivage par la protéase Ulp1"]], 14,
                  note="His-Tag : peu intrusive et compatible avec l'urée 8 M · GST et MBP : "
                       "améliorent la solubilité mais sont volumineuses")

    d.bullets_slide("Les trois incompatibilités de l'IMAC", "Chapitre 6.2 — points de vigilance",
                    ["EDTA et EGTA : log K(Ni-EDTA) = 18,6 contre log K(Ni-NTA) = 11,5",
                     "  → arrachent le nickel, décapent la colonne, protéine perdue",
                     "  → utiliser des inhibiteurs de protéases EDTA-free",
                     "DTT et β-mercaptoéthanol au-delà de 1 mM : réduisent le Ni²⁺",
                     "  → remplacer par le TCEP, compatible jusqu'à 5 mM",
                     "Citrate et glycine concentrés : complexent le métal",
                     "Et un réflexe positif : 10 mM d'imidazole DÈS le tampon de fixation, pour "
                     "bloquer les histidines de surface des contaminants"], 16,
                    banner="Vérifier systématiquement la composition du tampon de lyse AVANT le "
                           "chargement : c'est la première cause d'échec de purification",
                    bcolor=("red",))

    d.table_slide("Bilan de purification d'une enzyme His-Tag", "Chapitre 6.6 — exemple chiffré",
                  ["Étape", "Protéines (mg)", "Activité (U)", "AS (U/mg)", "FP", "Rdt (%)"],
                  [["Lysat clarifié", "425", "3 400", "8,0", "1,0", "100"],
                   ["Précipitation (NH₄)₂SO₄", "168", "3 060", "18,2", "2,3", "90"],
                   ["IMAC Ni-NTA", "14,5", "2 610", "180", "22,5", "77"],
                   ["SEC Superdex 200", "9,8", "2 250", "230", "28,8", "66"],
                   ["Concentration / dialyse", "9,1", "2 120", "233", "29,1", "62"]], 14,
                  note="Le rendement décroît nécessairement, le facteur de purification croît — "
                       "l'IMAC est ici l'étape déterminante (FP de 2,3 à 22,5)")

    d.bullets_slide("La CPG : principe et contrainte", "Chapitre 7.1",
                    ["Phase mobile = GAZ VECTEUR inerte, qui n'interagit pas avec les solutés",
                     "→ toute la sélectivité vient de la phase stationnaire et de la TEMPÉRATURE",
                     "Contrainte structurante : l'analyte doit être VOLATIL et THERMOSTABLE",
                     "  M < 600 g·mol⁻¹ et T_éb < 400 °C",
                     "Gaz vecteurs : hélium (référence), hydrogène (le plus efficace, explosif), "
                     "azote (économique mais lent)",
                     "Colonne capillaire : 15–60 m, 0,10–0,53 mm, film 0,1–5 µm",
                     "Pas de terme A (aucun remplissage) → équation de Golay H = B/u + C·u",
                     "Efficacité : 100 000 plateaux et plus"], 16,
                    banner="Protéines, acides nucléiques et sucres non dérivés sont EXCLUS de la CPG",
                    bcolor=("red",))

    d.table_slide("Phases stationnaires capillaires", "Chapitre 7.2",
                  ["Désignation", "Composition", "Polarité", "Applications"],
                  [["DB-1 / HP-1", "100 % diméthylpolysiloxane", "apolaire", "hydrocarbures, solvants"],
                   ["DB-5 / HP-5MS", "5 % phényl - 95 % méthyl", "faiblement apolaire",
                    "LA PLUS UTILISÉE : pesticides, drogues, GC-MS"],
                   ["DB-17 / HP-50+", "50 % phényl - 50 % méthyl", "moyennement polaire",
                    "stéroïdes, triglycérides"],
                   ["DB-WAX / Carbowax", "polyéthylèneglycol", "polaire",
                    "acides gras, alcools, arômes"],
                   ["SP-2560 / CP-Sil 88", "cyanopropyl 100 %", "très polaire", "isomères cis/trans"],
                   ["Rt-βDEXsm", "β-cyclodextrine", "chirale", "énantiomères volatils, terpènes"]],
                  13.5,
                  note="Règle : « qui se ressemble s'assemble » — phase apolaire pour composés "
                       "apolaires, phase polaire pour composés polaires")

    d.figure_slide("Modes d'injection en CPG", "Chapitre 7.4 — figure 8",
                   "fig08_gc_injecteur",
                   "Figure 8 — Split, splitless et on-column")

    d.table_slide("Détecteurs de CPG", "Chapitre 7.5",
                  ["Détecteur", "Sélectivité", "LD typique", "Linéarité", "Application type"],
                  [["FID", "quasi universel (composés carbonés)", "1–10 pg C·s⁻¹", "7 décades",
                    "référence : hydrocarbures, FAME"],
                   ["TCD", "universel, non destructif", "1–10 ng", "5 décades", "gaz permanents, CO₂"],
                   ["ECD", "halogènes, nitro, peroxydes", "0,01–1 pg", "4 décades",
                    "pesticides organochlorés, PCB"],
                   ["NPD / TSD", "azote et phosphore", "0,1–1 pg", "4 décades",
                    "organophosphorés, médicaments azotés"],
                   ["FPD", "soufre et phosphore", "1–10 pg", "3 décades", "composés soufrés, arômes"],
                   ["MS (EI 70 eV)", "structurale (bibliothèque)", "0,1–10 pg", "5 décades",
                    "identification NIST, toxicologie"]], 13)

    d.table_slide("Dérivatisation en CPG", "Chapitre 7.6 — rendre analysable l'inanalysable",
                  ["Type", "Réactif", "Fonctions visées", "Application"],
                  [["Silylation", "BSTFA + 1 % TMCS, MSTFA", "–OH, –COOH, –NH, –SH",
                    "stéroïdes, sucres, métabolomique"],
                   ["Méthylation", "BF₃/méthanol, TMSH", "–COOH",
                    "esters méthyliques d'acides gras (FAME)"],
                   ["Acylation", "TFAA, PFPA, HFBA", "–OH, –NH₂",
                    "amines, amphétamines ; exalte la réponse ECD"],
                   ["Oximation préalable", "méthoxyamine en pyridine", "cétones et aldéhydes",
                    "stabilise les sucres avant silylation"]], 14,
                  note="Silylation : milieu STRICTEMENT anhydre — la moindre trace d'eau détruit le "
                       "réactif")

    d.equation_slide("Indices de rétention de Kováts", "Chapitre 7.7",
                     ["Isotherme :  I = 100 [ n + (log t'R(x) − log t'R(n)) / "
                      "(log t'R(n+1) − log t'R(n)) ]",
                      "Programmé :  I = 100 [ n + (tR(x) − tR(n)) / (tR(n+1) − tR(n)) ]"],
                     ["Par convention, l'indice d'un n-alcane à n carbones vaut 100 n",
                      "Le temps de rétention brut n'est PAS transférable d'un laboratoire à l'autre",
                      "L'indice de Kováts, lui, l'est : il normalise par une série homologue",
                      "Double critère d'identification : spectre NIST (score ≥ 800) ET indice à ± 10"],
                     note="Exigence réglementaire en toxicologie et en analyse antidopage")

    d.figure_slide("La source électrospray", "Chapitre 8.2 — figure 9",
                   "fig09_esi_source",
                   "Figure 9 — Formation des ions, modes d'ionisation et effet de matrice")

    d.bullets_slide("ESI : ionisation douce à pression atmosphérique", "Chapitre 8.2",
                    ["Capillaire porté à 3–5 kV : le ménisque se déforme en CÔNE DE TAYLOR",
                     "Gouttelettes chargées → évaporation → limite de Rayleigh → explosion "
                     "coulombienne → ions désolvatés",
                     "Ionisation DOUCE : essentiellement l'ion pseudo-moléculaire, peu de "
                     "fragmentation",
                     "Ions MULTICHARGÉS pour les macromolécules :",
                     "  une protéine de 50 000 Da apparaît à m/z 1 000 sous la charge +50",
                     "Mode positif : bases, amines, peptides — 0,1 % d'acide formique",
                     "Mode négatif : acides, phénols, sulfates — acétate d'ammonium",
                     "APCI : alternative pour les composés apolaires et thermostables"], 15.5,
                    banner="Prix Nobel de chimie 2002 attribué à John Fenn pour l'électronébulisation",
                    bcolor=("green",))

    d.figure_slide("Triple quadripôle et mode MRM", "Chapitre 8.3 — figure 10",
                   "fig10_triple_quad",
                   "Figure 10 — Q1-q2-Q3, modes d'acquisition et transitions MRM")

    d.table_slide("Modes d'acquisition du triple quadripôle", "Chapitre 8.3",
                  ["Mode", "Q1", "q2", "Q3", "Usage"],
                  [["Full scan", "balayage", "off", "off", "criblage d'un inconnu"],
                   ["SIM", "fixe", "off", "off", "quantification simple quadripôle"],
                   ["Product ion scan", "fixe", "CID", "balayage", "choix des transitions"],
                   ["MRM / SRM", "fixe", "CID", "fixe", "QUANTIFICATION de référence"],
                   ["Precursor ion scan", "balayage", "CID", "fixe", "familles à fragment commun"],
                   ["Neutral loss scan", "balayage", "CID", "décalé", "glucuronides (−176), sulfates "
                    "(−80)"]], 14,
                  note="La sélectivité du MRM est le PRODUIT de deux sélectivités indépendantes : "
                       "le bruit s'effondre, la LQ descend au pg·mL⁻¹")

    d.table_slide("Validation ICH Q2(R1)", "Chapitre 8.5 — les huit critères",
                  ["Critère", "Protocole", "Acceptation courante"],
                  [["Spécificité", "blancs de matrice, pureté DAD, 2 transitions",
                    "aucun interférent > 20 % de la LQ"],
                   ["Linéarité", "≥ 5 niveaux × 3, sur 80–120 %", "R² ≥ 0,995, résidus aléatoires"],
                   ["Justesse", "9 déterminations sur 3 niveaux", "98–102 % (dosage), 80–120 % (traces)"],
                   ["Répétabilité", "n = 6 à 100 %", "CV ≤ 1 % (dosage), ≤ 15 % (bioanalyse)"],
                   ["Fidélité intermédiaire", "2 jours × 2 opérateurs", "CV ≤ 2 % (dosage)"],
                   ["LD et LQ", "3,3 σ/a et 10 σ/a", "LQ VÉRIFIÉE expérimentalement"],
                   ["Robustesse", "± 2 % ACN, ± 0,2 pH, ± 5 °C", "conformité système maintenue"],
                   ["Stabilité", "t = 0, 24 h, 48 h, gel/dégel", "variation ≤ 2 %"]], 12.5)

    d.equation_slide("Étalonnage interne et effet de matrice", "Chapitre 8.6",
                     ["R = A_analyte / A_étalon interne        R = a · C + b",
                      "MF = réponse en matrice / réponse en solvant"],
                     ["L'étalon interne doit être ajouté DÈS LA PREMIÈRE ÉTAPE de préparation",
                      "Idéal : analogue marqué isotopiquement (SIL-IS) de l'analyte lui-même",
                      "Préférer ¹³C ou ¹⁵N à ²H : les deutérés se séparent partiellement (effet "
                      "isotopique chromatographique)",
                      "Au moins 3 unités de masse d'écart pour éviter le recouvrement isotopique"],
                     note="L'étalon interne marqué est le seul à subir exactement la même "
                          "suppression d'ionisation que l'analyte")

    d.figure_slide("Arbre décisionnel complet", "Chapitre 9.2 — figure 11",
                   "fig11_arbre_decisionnel",
                   "Figure 11 — De l'analyte à la technique séparative et au détecteur")

    d.bullets_slide("Poser correctement le problème analytique", "Chapitre 9.1 — sept questions",
                    ["1. NATURE de l'analyte : petite molécule, peptide, protéine, acide nucléique, "
                     "métal, énantiomère",
                     "2. PROPRIÉTÉS : masse, logP, pKa, pI, volatilité, thermostabilité, chromophore",
                     "3. MATRICE : solution pure, plasma, urine, extrait végétal, aliment, effluent",
                     "4. OBJECTIF : identifier, quantifier, purifier, contrôler, cribler",
                     "5. CONCENTRATION attendue : du pourcentage au pg·mL⁻¹ — commande le détecteur",
                     "6. CONTRAINTES : débit, budget, appareils, exigences réglementaires",
                     "7. NIVEAU DE PREUVE : interne, accrédité ISO 17025, ou expertise judiciaire"],
                    15.5,
                    banner="Le choix d'une technique ne se déduit jamais d'une préférence ni de la "
                           "disponibilité d'un appareil", bcolor=("amber",))

    d.table_slide("Dépannage en HPLC", "Chapitre 9.5 — diagnostic des anomalies",
                  ["Symptôme", "Causes probables", "Correction"],
                  [["Pression croissante", "précolonne colmatée, tampon précipité",
                    "retirer la précolonne, rincer à l'eau puis MeOH"],
                   ["tR qui dérive", "rééquilibrage insuffisant, four instable",
                    "10 volumes de colonne, contrôler le four"],
                   ["Traînée (T > 1,5)", "silanols libres, volume mort, surcharge",
                    "0,1 % d'acide formique, refaire les raccords"],
                   ["Pic dédoublé", "fritté bouché, solvant d'injection trop fort",
                    "inverser et rincer, reprendre dans la phase mobile"],
                   ["Pics fantômes", "eau contaminée, carry-over", "injection à blanc, renouveler l'eau"],
                   ["Ligne de base bruitée", "lampe en fin de vie, bulle", "contrôler la lampe, purger"],
                   ["Aires non répétables", "injecteur, bulles, dégradation en flacon",
                    "vérifier boucle et rotor, dégazer"]], 13)

    d.figure_slide("Synthèse comparative des techniques", "Chapitre 9.6 — figure 12",
                   "fig12_synthese_methodes",
                   "Figure 12 — Profil radar et tableau critique des techniques du module")

    d.reflexion_slide(
        "Doser un pesticide à 0,5 µg·L⁻¹ dans une eau de rivière, en contexte accrédité ISO 17025. "
        "Construisez la stratégie complète.",
        ["La concentration cible impose-t-elle une préconcentration ?",
         "Quels interférents contient une eau de surface ?",
         "Quel étalonnage compense à la fois les pertes et l'effet de matrice ?",
         "Quel niveau de preuve d'identification est exigé ?"],
        ["Préparation : SPE sur cartouche HLB, 500 mL percolés, élution dans 500 µL → facteur de "
         "concentration 1 000. Étalon interne marqué ajouté DÈS le prélèvement.",
         "Séparation et détection : UHPLC C18 100 × 2,1 mm 1,7 µm, gradient eau/ACN + 0,1 % acide "
         "formique, LC-MS/MS en MRM avec deux transitions.",
         "Quantification : étalonnage interne MATRICIEL sur 6 niveaux, préparé dans une eau blanche "
         "ayant subi toute la procédure.",
         "Validation NF T 90-210 : spécificité (6 blancs, rapport des transitions ± 30 %), "
         "linéarité, justesse 70–120 %, CV ≤ 20 % à la LQ, LQ vérifiée. Résultat rendu "
         "C = (0,52 ± 0,09) µg·L⁻¹, k = 2."])

    d.recap_slide("Récapitulatif — Partie 4",
                  [("AFFINITÉ ET CPG",
                    ["Affinité : FP de 100 à 1 000",
                     "IMAC : jamais d'EDTA ni de DTT",
                     "Imidazole 10 mM dès la fixation",
                     "Élution IgG pH 2,5 → neutraliser",
                     "CPG : volatil et thermostable",
                     "Dérivatiser : BSTFA, BF₃/MeOH"]),
                   ("LC-MS/MS",
                    ["ESI : ionisation douce, multichargés",
                     "Effet de matrice → SIL-IS ¹³C/¹⁵N",
                     "MRM : Q1 fixe · CID · Q3 fixe",
                     "DEUX transitions obligatoires",
                     "Rapport quali/quanti ± 20–30 %",
                     "LQ jusqu'au pg·mL⁻¹"]),
                   ("STRATÉGIE ANALYTIQUE",
                    ["7 questions avant tout choix",
                     "60–80 % des erreurs avant injection",
                     "SPE : 5 étapes invariables",
                     "Étalon interne dès la 1re étape",
                     "Validation ICH Q2(R1) : 8 critères",
                     "SST avant chaque série"])],
                  formule="Analyte → technique → détecteur → préparation → étalonnage → validation")

    # ====================================================== TD ET TP
    d.section_slide("TRAVAUX DIRIGÉS ET PRATIQUES",
                    "Mise en application",
                    ["10 questions de synthèse argumentées",
                     "10 exercices de calcul entièrement corrigés",
                     "20 QCM commentés",
                     "3 travaux pratiques de 3 heures",
                     "Grille d'évaluation commune sur 20 points"])

    d.table_slide("Barème des travaux dirigés", "Répartition des 80 points",
                  ["Partie", "Décompte", "Total", "Critères"],
                  [["A — Synthèse", "10 × 2 pts", "20 pts",
                    "exactitude 50 % · structure 30 % · vocabulaire et unités 20 %"],
                   ["B — Calcul", "10 × 4 pts", "40 pts",
                    "formule 1 · application 1,5 · CS 0,5 · interprétation 1"],
                   ["C — QCM", "20 × 1 pt (−0,25)", "20 pts", "correction automatisée"],
                   ["Total", "—", "80 pts → 20", "note de TD comptant pour 20 % du module"]], 14)

    for tp in TP:
        d.twocol_slide(f"TP {tp['num']} — {tp['titre'][:58]}",
                       f"{tp['duree']} · 5 binômes · salle de chromatographie",
                       tp["objectifs"][:5],
                       [e for e, _ in tp["protocole"]],
                       "OBJECTIFS PÉDAGOGIQUES", "DÉROULÉ DE LA SÉANCE",
                       LBLUE, NAVY, LAMBER, AMBER, 15)

    # QCM d'auto-evaluation (8 items projetes)
    for k in (0, 4, 9, 15, 19):
        q, props, ok, just = QCM[k]
        d.qcm_slide(k + 1, q, props, ok, just)

    # ------------------------------------------------------------ CLOTURE
    d.recap_slide("Synthèse générale du module 5",
                  [("À MAÎTRISER ABSOLUMENT",
                    ["k' = (tR − t₀)/t₀ et 2 ≤ k' ≤ 10",
                     "Rs = (√N/4)·((α−1)/α)·(k'/(1+k'))",
                     "H = A + B/u + C·u et u_opt = √(B/C)",
                     "Rf = d_soluté/d_front, fenêtre 0,30–0,50",
                     "K_av = (Ve − V₀)/(Vt − V₀)",
                     "MRM : deux transitions obligatoires"]),
                   ("RÉFLEXES PROFESSIONNELS",
                    ["Mesurer t₀ expérimentalement",
                     "Optimiser α avant N",
                     "Test de conformité avant chaque série",
                     "Étalon interne dès la 1re étape",
                     "Contrôler la pureté de pic en DAD",
                     "Jamais d'EDTA sur une colonne IMAC"]),
                   ("POUR ALLER PLUS LOIN",
                    ["Snyder, Kirkland & Dolan (2010)",
                     "Skoog, Holler & Crouch (2018)",
                     "Rouessac et al. (2016)",
                     "van Deemter et al. (1956)",
                     "Porath et al. (1975) — IMAC",
                     "ICH Q2(R1) — validation"])],
                  formule="Séparer pour mesurer — et prouver que le pic mesuré est bien celui que "
                          "l'on prétend doser")

    s = d._new(NAVY)
    d._textbox(s, MARGIN, 6.0, CONTENT_W, 3.0, ["FIN DU MODULE 5"], 40, "fin",
               PP_ALIGN.CENTER, WHITE, bullet=False)
    d._textbox(s, MARGIN, 9.2, CONTENT_W, 2.0, ["Techniques de chromatographie"], 24, "fin2",
               PP_ALIGN.CENTER, RGBColor(0xFF, 0xD5, 0x4F), bullet=False)
    d._textbox(s, MARGIN, 11.8, CONTENT_W, 3.6,
               ["Prochaine étape : fascicule de travaux dirigés et préparation du TP 1",
                "Documents disponibles sur le serveur pédagogique :",
                "polycopié de cours · fascicule TD corrigé · fascicule TP · version HTML interactive"],
               16, "fin3", PP_ALIGN.CENTER, RGBColor(0xCF, 0xE6, 0xDC), bullet=False)
    d._footer(s, "Fin de présentation")

    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "M5_Diaporama_Chromatographie.pptx")
    d.save(out)
    print("  Contrôle anti-chevauchement…")
    check_overlaps()
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Génération du diaporama PPTX du Module 5")
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "output"))
    a = ap.parse_args()
    print("[Module 5] Génération du diaporama PowerPoint")
    build(os.path.abspath(a.outdir))
    print("[Module 5] Diaporama terminé.")
