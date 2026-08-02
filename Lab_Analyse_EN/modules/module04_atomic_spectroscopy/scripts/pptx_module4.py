#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 4 — SPECTROPHOTOMETRIE MOLECULAIRE  (L3 Techniques de laboratoire)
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
 Sortie : M4_Diaporama_Spectrophotometrie.pptx
 Usage  : python3 pptx_module4.py [--outdir ../output]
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
from content_module4 import META, QCM, TP  # noqa: E402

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
        r.text = txt or f"Module 4 — Spectrophotométrie atomique · diapositive {self.n}"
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
        self._textbox(s, MARGIN, 4.6, CONTENT_W, 2.2, ["MODULE 4"], 44,
                      "m", PP_ALIGN.CENTER, WHITE, bullet=False)
        self._textbox(s, MARGIN, 6.9, CONTENT_W, 1.8, ["SPECTROPHOTOMÉTRIE ATOMIQUE"], 30,
                      "st", PP_ALIGN.CENTER, RGBColor(0xFF, 0xD5, 0x4F), bullet=False)
        self._card(s, MARGIN, 10.6, 15.4, 5.6, "CONTENU DU MODULE",
                   ["Raies atomiques et loi de Boltzmann",
                    "Absorption atomique : FAAS et ETAAS",
                    "Interférences et correction du fond",
                    "ICP-AES : émission plasma multi-élémentaire",
                    "ICP-MS : ultra-traces et isotopie",
                    "Oligo-éléments, toxicologie et validation"], LBLUE, NAVY, 18, 14.5, "c1")
        self._card(s, MARGIN + 16.2, 10.6, 15.4, 5.6, "ORGANISATION",
                   [META["volume"], META["semestre"],
                    "8 chapitres · 12 planches figuratives",
                    "TD : 8 synthèses · 8 calculs · 20 QCM",
                    "TP : 2 séances de 2 h 30 pour 5 binômes",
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

    # ============================================================== OUVERTURE
    d.title_slide()

    d.bullets_slide("Objectifs pédagogiques du module", "Ce que vous saurez faire à l'issue des 16 heures",
                    [o for o in META["objectifs"][:8]], 15,
                    banner="Évaluation : contrôle continu TD 20 % · comptes rendus de TP 30 % · "
                           "examen terminal écrit 1 h 30 · 50 %", bcolor=("green",))

    d.table_slide("Progression pédagogique", "Répartition des 16 heures",
                  ["Séance", "Contenu", "Support"],
                  [["Séance 1 — CM 3 h 30", "Principes atomiques, Boltzmann, SAA, flamme et four",
                    "Chap. 1–3"],
                   ["Séance 2 — CM 3 h 30", "Interférences, ICP-AES, ICP-MS, applications, validation",
                    "Chap. 4–8"],
                   ["TD 1 — 2 h", "Questions de synthèse et exercices de calcul", "Parties A et B"],
                   ["TD 2 — 2 h", "QCM commenté et étude de cas toxicologique", "Partie C"],
                   ["TP 1 — 2 h 30", "Zinc sérique par FAAS : étalonnage et ajouts dosés", "Fascicule TP"],
                   ["TP 2 — 2 h 30", "Plombémie par ETAAS : programme thermique et validation",
                    "Fascicule TP"]], 14)

    # ============================================================== PARTIE 1
    d.section_slide("PARTIE 1 — CHAPITRES 1 À 3",
                    "Principes atomiques et absorption atomique",
                    ["Raies spectrales fines et origine de la sélectivité",
                     "Loi de Boltzmann : absorption ou émission ?",
                     "Lampe à cathode creuse et chaîne de mesure",
                     "Atomisation par flamme air-acétylène (2 300 °C)",
                     "Four graphite (2 700 °C) et programme thermique"])

    d.bullets_slide("De la molécule à l'atome", "Chapitre 1.1",
                    ["Un atome libre en phase gazeuse n'a NI liaison, NI vibration, NI rotation",
                     "Seuls états accessibles : niveaux électroniques DISCRETS",
                     "Conséquence : raie fine, largeur naturelle ≈ 10⁻⁵ nm",
                     "Élargissements en pratique :",
                     "  Doppler (agitation thermique) : Δλ = 7,16 × 10⁻⁷ · λ₀ · √(T/M)",
                     "  Lorentz (collisions) : ≈ 1 × 10⁻³ nm",
                     "  Profil observé = convolution des deux = profil de Voigt (2–5 × 10⁻³ nm)",
                     "À comparer aux bandes moléculaires : 20 à 80 nm de largeur"], 16.5,
                    banner="Une raie atomique est environ 10 000 fois plus fine qu'une bande "
                           "moléculaire : c'est le fondement de la sélectivité", bcolor=("amber",))

    d.figure_slide("Spectres atomiques et moléculaires", "Chapitre 1.1 — figure 1",
                   "fig01_atomique_vs_moleculaire",
                   "Figure 1 — Niveaux discrets, niveaux moléculaires et largeur de raie comparée")

    d.equation_slide("Énergie de transition atomique", "Chapitre 1.1",
                     ["ΔE = E_j − E_i = h·ν = h·c / λ",
                      "Δλ_Doppler = 7,16 × 10⁻⁷ · λ₀ · √(T/M)"],
                     ["h = 6,626 070 15 × 10⁻³⁴ J·s (valeur exacte depuis le SI 2019)",
                      "La transition met en jeu une énergie parfaitement définie entre deux termes "
                      "spectraux",
                      "La raie de résonance relie l'état fondamental au premier niveau excité : c'est "
                      "la plus intense et la plus utilisée en analyse",
                      "Sa force d'oscillateur est maximale et l'état fondamental est le plus peuplé"],
                     note="Exemple : Zn 213,9 nm → ΔE = 5,80 eV · Na 589,0 nm → ΔE = 2,10 eV")

    d.table_slide("Raies analytiques des éléments biologiques", "Chapitre 1.2",
                  ["Élément", "Raie principale", "Raie secondaire", "Sensibilité"],
                  [["Zinc (Zn)", "213,9 nm", "307,6 nm", "élevée"],
                   ["Fer (Fe)", "248,3 nm", "372,0 nm", "élevée"],
                   ["Cuivre (Cu)", "324,8 nm", "327,4 nm", "élevée"],
                   ["Manganèse (Mn)", "279,5 nm", "403,1 nm", "élevée"],
                   ["Plomb (Pb)", "283,3 nm", "217,0 nm", "moyenne"],
                   ["Cadmium (Cd)", "228,8 nm", "326,1 nm", "très élevée"],
                   ["Sélénium (Se)", "196,0 nm", "204,0 nm", "faible (UV lointain)"],
                   ["Sodium (Na)", "589,0 nm", "589,6 nm", "très élevée (doublet D)"]], 14,
                  note="Sous 200 nm (Se 196,0 · As 193,7) l'oxygène de l'air absorbe : purge à l'azote "
                       "obligatoire, d'où la préférence pour la génération d'hydrures ou l'ICP-MS.")

    d.equation_slide("Loi de Boltzmann : absorption ou émission ?", "Chapitre 1.3",
                     ["N_j / N₀ = (g_j / g₀) · exp(−ΔE / k_B·T)",
                      "k_B = 1,380 649 × 10⁻²³ J·K⁻¹ = 8,617 × 10⁻⁵ eV·K⁻¹"],
                     ["Deux paramètres gouvernent la fraction excitée : ΔE (donc λ) et la température",
                      "En flamme à 2 573 K : Na 1,7 × 10⁻⁴ · Zn 6,0 × 10⁻¹¹",
                      "Plus de 99,99 % des atomes restent au FONDAMENTAL, donc disponibles pour absorber",
                      "L'exponentielle rend l'émission très sensible à T : +10 K → plusieurs % de "
                      "variation du signal"],
                     note="En source froide on mesure l'ABSORPTION · en plasma à 7 000 K l'ÉMISSION "
                          "redevient exploitable et devient multi-élémentaire")

    d.figure_slide("Élargissement et peuplement thermique", "Chapitre 1.3 — figure 2",
                   "fig02_raies_boltzmann",
                   "Figure 2 — Mécanismes d'élargissement et loi de Boltzmann selon la source")

    d.reflexion_slide(
        "Pourquoi mesure-t-on l'ABSORPTION en flamme mais l'ÉMISSION en plasma ? Illustrez par le zinc.",
        ["Quelle fraction d'atomes est excitée à 2 573 K pour ΔE = 5,80 eV ?",
         "Cette population est-elle mesurable ?",
         "Quelle population reste disponible pour absorber ?",
         "Que change une température de 7 000 K ?"],
        ["En flamme, Zn excité : 6 × 10⁻¹¹, soit moins d'un atome sur dix milliards → émission "
         "inexploitable.",
         "En revanche 99,999 999 99 % des atomes sont au fondamental → l'absorption exploite la "
         "population MAJORITAIRE.",
         "Argument supplémentaire : la robustesse. L'exponentielle rend l'émission hypersensible aux "
         "fluctuations de température, pas l'absorption.",
         "À 7 000 K la fraction excitée du Zn atteint 6,5 × 10⁻⁵ : l'émission devient mesurable, avec "
         "en prime le caractère multi-élémentaire simultané."])

    # ------------------------------------------------------------ instrumentation
    d.figure_slide("Instrumentation de l'absorption atomique", "Chapitre 2 — figure 3",
                   "fig03_architecture_aas",
                   "Figure 3 — Chaîne de mesure, lampe à cathode creuse et atomiseurs")

    d.bullets_slide("La lampe à cathode creuse", "Chapitre 2.2",
                    ["Cathode creuse fabriquée dans le MÉTAL À DOSER, anode de tungstène, Ne ou Ar "
                     "à 300 Pa",
                     "Sous 300–500 V : ionisation du gaz → pulvérisation cathodique → atomes excités",
                     "La lampe émet exactement la raie que l'atome doit absorber",
                     "Basse pression et température modérée → raie plus FINE que celle de l'atomiseur",
                     "Servitudes pratiques :",
                     "  Une lampe par élément → méthode mono-élémentaire séquentielle",
                     "  Courant 5–20 mA : trop fort = auto-absorption, trop faible = bruit",
                     "  Stabilisation 15 à 30 min · durée de vie ≈ 5 000 mA·h",
                     "  EDL (sans électrode) : 4 à 10 fois plus intenses pour As, Se, Sb, Hg"], 16,
                    banner="Sans source de raies, Beer-Lambert ne s'appliquerait pas : aucun "
                           "monochromateur n'atteint la finesse d'une raie atomique", bcolor=("blue",))

    d.twocol_slide("Deux architectures particulières", "Chapitre 2.1 et 2.3",
                   ["Le monochromateur est placé APRÈS l'atomiseur",
                    "Objectif : rejeter l'intense émission propre de la flamme",
                    "En spectrophotométrie moléculaire, il est placé AVANT la cuve",
                    "Fente réglable 0,2 à 2 nm",
                    "On choisit la fente la plus LARGE isolant encore la raie",
                    "  Ni 232,0 / 231,6 nm → fente 0,2 nm obligatoire",
                    "  Zn 213,9 nm isolé → fente 1 nm suffisante"],
                   ["L'atomiseur émet lui-même un rayonnement thermique intense",
                    "Solution : moduler le faisceau de la lampe",
                    "  Chopper mécanique, ou alimentation pulsée 50–400 Hz",
                    "L'amplificateur est accordé sur cette fréquence",
                    "Seule la composante ALTERNATIVE (lampe) est amplifiée",
                    "La composante continue (flamme) est éliminée",
                    "Détecteur : photomultiplicateur, gain ≈ 10⁶"],
                   "POSITION DU MONOCHROMATEUR", "MODULATION DU SIGNAL",
                   LBLUE, NAVY, LAMBER, AMBER, 14.5)

    d.table_slide("Mélanges de flamme", "Chapitre 3.1",
                  ["Mélange", "Température", "Vitesse de combustion", "Usage"],
                  [["Air – propane", "1 925 °C", "0,45 m/s", "alcalins uniquement (Na, K)"],
                   ["Air – acétylène", "2 300 °C", "1,60 m/s", "flamme de référence, ≈ 35 éléments"],
                   ["N₂O – acétylène", "2 955 °C", "2,85 m/s", "réfractaires (Al, Si, Ti, V, B, Ca)"],
                   ["Air – hydrogène", "2 045 °C", "3,20 m/s", "transparente en UV lointain (As, Se)"]],
                  14.5,
                  note="Le rapport comburant/combustible est un paramètre analytique : flamme oxydante "
                       "(bleue) pour Cu et Zn · flamme réductrice (jaune) pour Cr et Mo.")

    d.figure_slide("Four graphite : programme thermique", "Chapitre 3.3 — figure 4",
                   "fig04_four_graphite",
                   "Figure 4 — Programme thermique et enregistrement du pic d'absorbance")

    d.bullets_slide("Les quatre étapes du programme thermique", "Chapitre 3.3",
                    ["SÉCHAGE 110–130 °C, rampe lente 5 °C/s : évaporation du solvant",
                     "  Rampe trop rapide → ébullition → projection hors zone d'analyse",
                     "PYROLYSE 300–1 200 °C : destruction de la matrice organique",
                     "  Étape CRITIQUE : chauffer au maximum sans volatiliser l'analyte",
                     "ATOMISATION 1 800–2 700 °C, rampe 2 000 °C/s, argon COUPÉ",
                     "  C'est ici que le signal est enregistré (3 à 5 s)",
                     "NETTOYAGE 2 500–2 700 °C : prévention de l'effet mémoire"], 17,
                    banner="La température de pyrolyse optimale se détermine par la COURBE DE "
                           "PYROLYSE : on retient la plus haute température du plateau",
                    bcolor=("amber",))

    d.table_slide("Modificateurs de matrice", "Chapitre 3.4",
                  ["Modificateur", "Analytes concernés", "Effet obtenu"],
                  [["Pd(NO₃)₂ + Mg(NO₃)₂", "Pb, Cd, As, Se, Sb, Tl — universel",
                    "stabilise l'analyte jusqu'à 1 000–1 200 °C"],
                   ["Mg(NO₃)₂ seul", "Al, Cr, Mn, Fe", "élève la pyrolyse de 200 à 300 °C"],
                   ["NH₄H₂PO₄", "Cd, Pb", "forme un phosphate thermostable"],
                   ["Ni(NO₃)₂", "As, Se", "forme arséniures et séléniures stables"],
                   ["Triton X-100 0,1 %", "matrices biologiques visqueuses", "améliore l'étalement"],
                   ["Acide ascorbique", "matrices salines", "réduit le fond"]], 14)

    d.figure_slide("FAAS ou ETAAS ?", "Chapitre 3 — figure 5",
                   "fig05_faas_vs_etaas",
                   "Figure 5 — Profils comparés, limites de détection et tableau décisionnel")

    d.recap_slide("Récapitulatif — Partie 1",
                  [("PRINCIPES", ["Raie atomique ≈ 10⁻⁵ nm (naturelle)",
                                  "Voigt observé : 2–5 × 10⁻³ nm",
                                  "Boltzmann : N_j/N₀ = (g_j/g₀)e^(−ΔE/kT)",
                                  "Flamme → absorption · plasma → émission"]),
                   ("INSTRUMENT", ["HCL : une lampe par élément",
                                   "Monochromateur APRÈS l'atomiseur",
                                   "Modulation du faisceau obligatoire",
                                   "PMT, gain 10⁶"]),
                   ("ATOMISATION", ["FAAS 2 300 °C · rendement 0,1–1 %",
                                    "ETAAS 2 700 °C · rendement 90–100 %",
                                    "Gain de sensibilité ×100 à ×1000",
                                    "Précision : FAAS 0,3–1 % · ETAAS 2–8 %"])],
                  formule="Flamme = teneurs élevées et précision  ·  Four = traces et microvolumes")

    # ============================================================== PARTIE 2
    d.section_slide("PARTIE 2 — CHAPITRES 4 À 6",
                    "Interférences, ICP-AES et ICP-MS",
                    ["Interférences spectrales, chimiques et physiques",
                     "Correction du fond : deutérium et effet Zeeman",
                     "Méthode des ajouts dosés",
                     "Plasma d'argon et analyse multi-élémentaire",
                     "ICP-MS : ultra-traces, isotopie et cellule de collision"])

    d.figure_slide("Interférences et correction du fond", "Chapitre 4 — figure 6",
                   "fig06_interferences",
                   "Figure 6 — Typologie des interférences et stratégies de correction")

    d.twocol_slide("Interférences chimiques et d'ionisation", "Chapitres 4.2 et 4.3",
                   ["Formation de composés thermiquement stables",
                    "Exemple canonique : PO₄³⁻ + Ca²⁺ → pyrophosphate",
                    "Non dissocié à 2 300 °C → signal abaissé de 30 à 50 %",
                    "REMÈDES :",
                    "  Agent libérateur : La³⁺ ou Sr²⁺ à 1 % capte les phosphates",
                    "  Agent protecteur : EDTA, 8-hydroxyquinoléine",
                    "  Flamme plus chaude : N₂O-C₂H₂ à 2 955 °C"],
                   ["Les alcalins s'ionisent dans les flammes chaudes",
                    "Or M⁺ n'absorbe PAS à la longueur d'onde de M⁰",
                    "M ⇌ M⁺ + e⁻ : le signal chute, de façon non linéaire",
                    "REMÈDE :",
                    "  Tampon d'ionisation : Cs ou K à 0,1–0,2 %",
                    "  Sature le milieu en électrons",
                    "  Déplace l'équilibre vers M⁰",
                    "  À ajouter aux échantillons ET aux étalons"],
                   "INTERFÉRENCES CHIMIQUES", "INTERFÉRENCES D'IONISATION",
                   LAMBER, AMBER, LBLUE, NAVY, 14)

    d.equation_slide("Correction du fond par effet Zeeman", "Chapitre 4.4",
                     ["A_atomique = A(champ OFF) − A(champ ON)"],
                     ["Un champ de 0,8 à 1 T dédouble la raie atomique (composantes π et σ)",
                      "Champ coupé : on mesure l'atome + le fond",
                      "Champ appliqué : la raie est déplacée hors bande, on mesure le fond seul",
                      "Valable sur TOUTE la gamme spectrale, jusqu'à environ 2 unités de fond",
                      "Coût : perte de sensibilité de 10 à 20 %",
                      "Alternative : lampe D₂, limitée à 190–430 nm et au fond non structuré"],
                     note="ATTENTION : le correcteur ne traite QUE l'absorption non spécifique. Une "
                          "interférence chimique ou d'ionisation n'est PAS corrigée.")

    d.equation_slide("La méthode des ajouts dosés", "Chapitre 4.5",
                     ["C_échantillon = | x_intercept | = b / a",
                      "a = pente de la droite    ·    b = ordonnée à l'origine"],
                     ["Principe : ajouter des quantités croissantes connues d'analyte à l'échantillon "
                      "lui-même, puis extrapoler à l'axe des abscisses",
                      "Avantage décisif : chaque point subit le MÊME effet de matrice, qui se compense",
                      "Conditions : réponse linéaire sur tout le domaine, variation de volume < 5 %",
                      "Limite : ne corrige PAS un fond additif ni une contamination",
                      "Coût : 4 à 5 mesures par échantillon au lieu d'une"],
                     note="Indispensable pour les matrices complexes et non reproductibles : sérum, "
                          "sang total, urine, digestat de tissu")

    d.reflexion_slide(
        "Un calcium sérique donne des valeurs systématiquement basses de 35 %. Diagnostic et conduite "
        "à tenir ?",
        ["S'agit-il d'un problème optique ou chimique ?",
         "Le correcteur Zeeman peut-il aider ?",
         "Comment confirmer expérimentalement un effet de matrice ?",
         "Quels sont les deux remèdes possibles ?"],
        ["Diagnostic : interférence CHIMIQUE des phosphates sériques formant un pyrophosphate "
         "réfractaire non dissocié à 2 300 °C.",
         "Le Zeeman est INEFFICACE : il ne corrige que l'absorption non spécifique. Ici il y a "
         "réellement moins d'atomes libres.",
         "Confirmation : comparer étalonnage externe et ajouts dosés. Si les pentes diffèrent, l'effet "
         "de matrice est établi.",
         "Remèdes : (1) lanthane 1 % comme agent libérateur, ajouté partout ; (2) flamme N₂O-C₂H₂ à "
         "2 955 °C + tampon au césium. Valider ensuite sur un matériau de référence certifié "
         "(récupération 90–110 %)."])

    # ------------------------------------------------------------ ICP
    d.figure_slide("La torche à plasma d'argon", "Chapitre 5.1 — figure 7",
                   "fig07_icp_torche",
                   "Figure 7 — Torche ICP, zones thermiques et devenir de l'échantillon")

    d.table_slide("Les trois flux d'argon", "Chapitre 5.1",
                  ["Flux", "Débit", "Fonction"],
                  [["Plasmagène (extérieur)", "12–18 L/min",
                    "entretient le plasma et isole thermiquement le tube de quartz"],
                   ["Auxiliaire (intermédiaire)", "0,5–1,5 L/min",
                    "décolle le plasma de l'injecteur, évite le dépôt de carbone"],
                   ["Nébuliseur (central)", "0,8–1,0 L/min",
                    "transporte l'aérosol et perce le canal central du plasma"]], 15,
                  note="Consommation totale 15–20 L/min, soit ≈ 1 200 L par journée d'analyse : c'est "
                       "le principal poste de fonctionnement d'un ICP.")

    d.bullets_slide("Pourquoi l'argon ?", "Chapitre 5.2",
                    ["Gaz NOBLE : ne forme ni oxydes, ni nitrures, ni carbures réfractaires",
                     "Énergie de première ionisation 15,76 eV, supérieure à celle de tous les analytes",
                     "  → ionisation efficace par transfert de charge",
                     "Spectre d'émission relativement simple → peu de recouvrements",
                     "Disponible en pureté 99,999 % à coût maîtrisé",
                     "Structure thermique en couches :",
                     "  Zone d'induction 10 000 K · chauffage initial 8 000 K",
                     "  Zone analytique normale (NAZ) 6 000–6 500 K → c'est là qu'on observe"], 16.5,
                    banner="Contrainte majeure : 15 à 20 L/min de consommation d'argon",
                    bcolor=("red",))

    d.figure_slide("ICP-MS : architecture et cellule de collision", "Chapitre 6 — figure 8",
                   "fig08_icp_ms",
                   "Figure 8 — Chaîne instrumentale et principe de la cellule CRC")

    d.table_slide("Ce que l'ICP-MS apporte face à l'ICP-AES", "Chapitre 6.2",
                  ["Critère", "ICP-AES", "ICP-MS", "Gain"],
                  [["Limite de détection", "0,1–10 µg/L", "0,001–0,1 µg/L", "facteur 100 à 1 000"],
                   ["Plage dynamique", "5–6 décades", "8–9 décades", "+3 décades"],
                   ["Information isotopique", "aucune", "abondances mesurées", "traçage, dilution isot."],
                   ["Spectre", "milliers de raies", "≈ 80 masses", "interprétation simplifiée"],
                   ["Volume d'échantillon", "2–5 mL", "0,5–2 mL", "économie de matériel"],
                   ["Tolérance aux sels", "bonne", "limitée à ≈ 0,2 %", "désavantage"]], 14)

    d.table_slide("Interférences polyatomiques critiques", "Chapitre 6.4",
                  ["Analyte", "Interférent", "Origine", "Solution"],
                  [["⁵⁶Fe⁺", "⁴⁰Ar¹⁶O⁺", "argon + oxygène de l'eau", "cellule He (KED) ou mode H₂"],
                   ["⁷⁵As⁺", "⁴⁰Ar³⁵Cl⁺", "argon + chlorure (sérum)", "cellule He ; ICP-MS/MS en O₂"],
                   ["⁵²Cr⁺", "⁴⁰Ar¹²C⁺", "argon + carbone organique", "cellule He ; minéralisation poussée"],
                   ["⁸⁰Se⁺", "⁴⁰Ar₂⁺", "dimère d'argon", "mode H₂ ; ou passer sur ⁷⁸Se"],
                   ["⁶⁴Zn⁺", "³²S¹⁶O₂⁺", "soufre des protéines", "passer sur ⁶⁶Zn"],
                   ["⁵⁹Co⁺", "⁴³Ca¹⁶O⁺", "calcium osseux", "cellule He"]], 14,
                  note="Un quadripôle ne sépare que les masses NOMINALES : ⁵⁶Fe⁺ (55,9349) et ⁴⁰Ar¹⁶O⁺ "
                       "(55,9573) exigeraient une résolution de 2 500, contre 300 accessibles.")

    d.bullets_slide("La cellule de collision/réaction (CRC)", "Chapitre 6.4",
                    ["Principe : exploiter une différence PHYSIQUE, pas une différence de masse",
                     "L'ion polyatomique a une section efficace de collision plus GRANDE",
                     "Mode collision (He 4–6 mL/min) :",
                     "  L'interférent subit plus de collisions et perd plus d'énergie cinétique",
                     "  Une barrière de potentiel en sortie ne laisse passer que les ions rapides (KED)",
                     "Mode réaction (H₂, NH₃, O₂) :",
                     "  Transformation chimique de l'interférent, ou déplacement de l'analyte",
                     "Coût : perte de sensibilité d'un facteur 2 à 5, largement compensée"], 16.5,
                    banner="Le mode hélium avec KED est le mode par défaut en analyse biologique : "
                           "universel et sans réglage par élément", bcolor=("green",))

    d.equation_slide("Analyse isotopique et dilution isotopique", "Chapitre 6.3",
                     ["C_x = C_s · (m_s/m_x) · (M_x/M_s) · (A_s − B_s·R) / (B_x·R − A_x)"],
                     ["L'ICP-MS est la SEULE technique élémentaire de routine donnant l'isotopie",
                      "Traçage métabolique : administrer ⁶⁷Zn enrichi, sans radioactivité",
                      "Origine d'une contamination : rapports ²⁰⁶Pb/²⁰⁷Pb",
                      "Dilution isotopique : après homogénéisation du spike, toute perte affecte "
                      "identiquement les deux isotopes → le rapport reste inchangé"],
                     note="La dilution isotopique est insensible aux pertes et aux rendements : c'est "
                          "une méthode PRIMAIRE de référence")

    d.reflexion_slide(
        "Comment doser le ⁷⁵As dans un sérum, sachant que l'arsenic est monoisotopique et le sérum "
        "riche en chlorure ?",
        ["Quel interférent se forme à la masse 75 ?",
         "Peut-on changer d'isotope ?",
         "Quelles sont les trois stratégies possibles ?"],
        ["L'interférent est ⁴⁰Ar³⁵Cl⁺, formé à partir de l'argon du plasma et du chlorure très abondant "
         "dans le sérum.",
         "Impossible de changer d'isotope : l'arsenic est monoisotopique (100 % de ⁷⁵As).",
         "Stratégie 1 — mode hélium avec discrimination cinétique (KED) : simple et universel.",
         "Stratégie 2 — correction mathématique fondée sur le ³⁷Cl (équation d'interférence) : "
         "économique mais moins robuste.",
         "Stratégie 3 — ICP-MS/MS en mode oxygène : l'arsenic est déplacé vers ⁷⁵As¹⁶O⁺ à la masse 91, "
         "où aucun interférent n'existe. C'est la référence actuelle."])

    d.figure_slide("Les quatre techniques comparées", "Chapitres 3 à 6 — figure 9",
                   "fig09_comparaison",
                   "Figure 9 — Domaines de concentration et performances de FAAS, ETAAS, ICP-AES, ICP-MS")

    d.recap_slide("Récapitulatif — Partie 2",
                  [("INTERFÉRENCES", ["Chimiques → libérateur (La 1 %)",
                                      "Ionisation → tampon (Cs, K)",
                                      "Fond → Zeeman ou D₂",
                                      "Matrice → ajouts dosés",
                                      "Le Zeeman ne corrige QUE le fond"]),
                   ("ICP-AES", ["Plasma Ar 6 000–6 500 K (NAZ)",
                                "3 flux : 12–18 · 0,5–1,5 · 0,8–1,0 L/min",
                                "> 70 éléments simultanés",
                                "5 à 6 décades · LOD 0,1–10 µg/L",
                                "30 à 60 échantillons/h"]),
                   ("ICP-MS", ["LOD 0,001–0,1 µg/L (ppt–ppq)",
                               "8 à 9 décades",
                               "Isotopie : traçage, dilution isotopique",
                               "Interférences polyatomiques → cellule He",
                               "Spéciation par HPLC-ICP-MS"])],
                  formule="ICP-AES pour le bilan multi-élémentaire  ·  ICP-MS pour les ultra-traces et "
                          "l'isotopie")

    # ============================================================== PARTIE 3
    d.section_slide("PARTIE 3 — CHAPITRES 7 ET 8",
                    "Applications biologiques, préparation et validation",
                    ["Oligo-éléments essentiels : Zn, Fe, Cu, Mn, Se",
                     "Toxicologie : Pb, Cd, Hg, As",
                     "Choix de la matrice biologique",
                     "Minéralisation HNO₃/H₂O₂ et standard interne",
                     "Validation : LOD, LOQ, linéarité, fidélité, justesse"])

    d.figure_slide("Oligo-éléments et métaux toxiques", "Chapitre 7 — figure 10",
                   "fig10_applications",
                   "Figure 10 — Concentrations physiologiques, rôles biologiques et techniques")

    d.table_slide("Oligo-éléments essentiels", "Chapitre 7.1",
                  ["Élément", "Référence (sérum)", "Rôle majeur", "Pathologie"],
                  [["Fer (Fe)", "10–30 µmol/L", "hémoglobine, cytochromes, Fe-S",
                    "anémie ferriprive · hémochromatose"],
                   ["Zinc (Zn)", "11–18 µmol/L", "> 300 enzymes, doigts de zinc",
                    "retard de croissance, acrodermatite"],
                   ["Cuivre (Cu)", "11–24 µmol/L", "cytochrome c oxydase, SOD",
                    "Wilson · Menkes"],
                   ["Manganèse (Mn)", "4–15 µg/L (sang)", "SOD mitochondriale, arginase",
                    "manganisme du soudeur"],
                   ["Sélénium (Se)", "60–150 µg/L", "glutathion peroxydase",
                    "maladie de Keshan · sélénose"],
                   ["Molybdène (Mo)", "0,3–2,0 µg/L", "xanthine et sulfite oxydases",
                    "déficit du cofacteur à Mo"]], 13.5)

    d.table_slide("Métaux toxiques et valeurs limites", "Chapitre 7.2",
                  ["Élément", "Mécanisme", "Biomarqueur", "Valeur limite"],
                  [["Plomb (Pb)", "inhibe l'ALA-déshydratase ; mime Ca²⁺ ; neurotoxique",
                    "plombémie (sang total)", "enfant : 50 µg/L (intervention)"],
                   ["Cadmium (Cd)", "néphrotoxique (t½ rénal 10–30 ans)", "cadmiurie",
                    "5 µg/g de créatinine"],
                   ["Mercure (Hg)", "affinité thiol ; MeHg franchit la BHE", "sang, cheveux, urine",
                    "10 µg/L (sang)"],
                   ["Arsenic (As)", "inhibe la pyruvate déshydrogénase ; cancérogène",
                    "As urinaire inorganique", "35 µg/g de créatinine"],
                   ["Aluminium (Al)", "encéphalopathie du dialysé", "aluminium sérique",
                    "< 60 µg/L (dialysé)"]], 13)

    d.bullets_slide("Choisir la matrice biologique", "Chapitre 7.3",
                    ["SANG TOTAL : exposition récente, compartiment circulant",
                     "  Obligatoire pour le plomb, à plus de 95 % érythrocytaire",
                     "SÉRUM ou PLASMA : éléments extracellulaires (Cu, Se, Zn)",
                     "  Piège : l'hémolyse fausse massivement le zinc",
                     "URINE : excrétion et exposition chronique",
                     "  Normaliser par la créatinine urinaire",
                     "CHEVEUX et ONGLES : intégration sur plusieurs mois",
                     "  Contamination externe difficile à écarter"], 17,
                    banner="LA cause n°1 d'erreur : la CONTAMINATION PRÉ-ANALYTIQUE. Tubes certifiés "
                           "« trace element free » obligatoires + blanc du dispositif de prélèvement",
                    bcolor=("red",))

    d.figure_slide("Préparation et standard interne", "Chapitre 8 — figure 11",
                   "fig11_preparation",
                   "Figure 11 — Minéralisation HNO₃/H₂O₂, standards internes et correction de dérive")

    d.bullets_slide("Pourquoi et comment minéraliser ?", "Chapitre 8.1 et 8.2",
                    ["Exigences des techniques atomiques : liquide, limpide, pauvre en matière "
                     "organique et en sels",
                     "HNO₃ : oxydant puissant, SANS élément métallique, sels solubles",
                     "H₂O₂ : complète l'oxydation du carbone résiduel",
                     "  Le carbone génèrerait ArC⁺ sur ⁵²Cr et des dépôts sur les cônes",
                     "Micro-ondes en réacteur fermé : 180–220 °C sous 20–40 bar, 20 min",
                     "  Le système fermé évite la perte de Hg, As, Se volatils",
                     "Refroidissement complet AVANT ouverture (sécurité impérative)",
                     "Dilution finale à HNO₃ 2 % : optimum pour l'ICP-MS"], 16.5,
                    banner="Blanc de minéralisation + matériau de référence certifié dans CHAQUE série",
                    bcolor=("amber",))

    d.table_slide("Choisir le standard interne", "Chapitre 8.3",
                  ["Standard interne", "m/z", "Analytes couverts", "Justification"],
                  [["Scandium ⁴⁵Sc", "45", "Li, Be, B, Na, Mg, Al", "masse légère, absent du vivant"],
                   ["Germanium ⁷⁴Ge", "74", "V, Cr, Mn, Fe, Co, Ni, Cu, Zn",
                    "masse moyenne, non biologique"],
                   ["Yttrium ⁸⁹Y", "89", "As, Se, Rb, Sr", "monoisotopique"],
                   ["Rhodium ¹⁰³Rh", "103", "Mo, Ag, Cd, Sn, Sb", "monoisotopique, stable en HNO₃"],
                   ["Rhénium ¹⁸⁵Re", "185", "Ba, W, Hg, Tl, Pb, U", "masse lourde"]], 14,
                  note="Règle : masse et énergie d'ionisation proches de l'analyte · absent de "
                       "l'échantillon · aucune interférence isobarique. En pratique 3 à 4 SI par méthode.")

    d.figure_slide("Validation analytique", "Chapitre 8.4 — figure 12",
                   "fig12_validation",
                   "Figure 12 — LOD, LOQ, linéarité, justesse et fidélité")

    d.equation_slide("Les formules de la validation", "Chapitre 8.4",
                     ["LOD = 3,3 · s_blanc / a        LOQ = 10 · s_blanc / a",
                      "Récupération (%) = 100 × (C_dopé − C_non dopé) / C_ajouté",
                      "z-score = (C_mesurée − C_certifiée) / σ_certifiée      | z | < 2"],
                     ["s_blanc : écart type sur au moins 10 blancs INDÉPENDANTS",
                      "a : pente de la droite d'étalonnage",
                      "Linéarité : R² ≥ 0,9995 sur 6 à 8 niveaux, résidus < ± 15 %",
                      "Fidélité : RSD ≤ 5 % (ICP-MS) et ≤ 10 % (ETAAS)",
                      "Justesse : récupération 90–110 % sur matériau de référence certifié"])

    d.equation_slide("Incertitude élargie et expression du résultat", "Chapitre 8.5",
                     ["u_c = √( u²_étalonnage + u²_répétabilité + u²_justesse + u²_dilution )",
                      "U = k · u_c        avec k = 2  (≈ 95 % de confiance)"],
                     ["Les composantes indépendantes se combinent QUADRATIQUEMENT",
                      "Un résultat sans incertitude n'est pas un résultat : c'est un chiffre",
                      "Exemple de rédaction normalisée :",
                      "  Pb = (42,6 ± 5,1) µg/L (k = 2) · ETAAS Zeeman · NF EN ISO 17294-2"],
                     note="Si l'intervalle de confiance CHEVAUCHE le seuil réglementaire, on ne peut "
                          "pas conclure : il faut confirmer sur un nouveau prélèvement")

    d.reflexion_slide(
        "Une plombémie d'enfant donne 46,8 ± 5,4 µg/L (k = 2). Le seuil d'intervention est de 50 µg/L. "
        "Que concluez-vous ?",
        ["Quel est l'intervalle de confiance du résultat ?",
         "Cet intervalle contient-il le seuil ?",
         "Peut-on affirmer la conformité ?",
         "Quelle conduite à tenir ?"],
        ["Intervalle : 41,4 à 52,2 µg/L. Il CHEVAUCHE le seuil de 50 µg/L.",
         "On ne peut donc NI affirmer, NI exclure le dépassement : le résultat est statistiquement "
         "non concluant.",
         "Rapporter « 46,8 µg/L, inférieur au seuil, donc conforme » serait une faute grave, "
         "particulièrement en pédiatrie.",
         "Conduite à tenir : déclarer le résultat non concluant et demander un contrôle sur un nouveau "
         "prélèvement, idéalement par une méthode différente (ICP-MS).",
         "Amélioration : la répétabilité contribue à 48 % de la variance. Passer de 2 à 5 réplicats "
         "diviserait cette composante par 1,58."])

    # ============================================================== TD / TP
    d.section_slide("TRAVAUX DIRIGÉS ET PRATIQUES",
                    "Mise en application — 9 heures",
                    ["TD : 8 questions de synthèse (20 pts)",
                     "TD : 8 exercices de calcul corrigés (40 pts)",
                     "TD : 20 QCM avec justification (20 pts)",
                     "TP 1 : zinc sérique par FAAS, étalonnage et ajouts dosés",
                     "TP 2 : plombémie par ETAAS, programme thermique et validation"])

    d.table_slide("Barème des travaux dirigés", "Répartition des 80 points",
                  ["Partie", "Décompte", "Total", "Critères"],
                  [[a, c, dd, e] for a, c, dd, e in [
                      ("Questions de synthèse", "8 × 2,5 pts", "20 pts",
                       "exactitude 50 % · argumentation 30 % · unités SI 20 %"),
                      ("Exercices de calcul", "8 × 5 pts", "40 pts",
                       "formule 1,5 · application 2 · chiffres significatifs 0,5 · interprétation 1"),
                      ("QCM", "20 × 1 pt (−0,25 si faux)", "20 pts", "correction automatisée"),
                      ("Total", "—", "80 pts → /20", "20 % de la note du module")]], 14,
                  note="QCM : 30 minutes. Note plancher fixée à 0. Calculatrice simple tolérée.")

    for tp in TP:
        d.twocol_slide(f"TP {tp['num']} — {tp['titre'][:56]}",
                       f"{tp['duree']} · 5 binômes",
                       tp["objectifs"],
                       [f"{e.split('—')[0].strip()} : {e.split('—')[1].split('(')[0].strip()}"
                        for e, _ in tp["protocole"]],
                       "OBJECTIFS PÉDAGOGIQUES", "DÉROULÉ DE LA SÉANCE",
                       LBLUE, NAVY, LAMBER, AMBER, 15)

    d.bullets_slide("Sécurité en salle de spectrométrie atomique", "Consignes non négociables",
                    ["ACÉTYLÈNE : pression de sortie JAMAIS supérieure à 1 bar (décomposition explosive)",
                     "Allumage : AIR d'abord, puis acétylène. Extinction : acétylène d'abord, puis air",
                     "Jamais de raccord en cuivre pur (formation d'acétylure explosif)",
                     "Vérifier le piège à liquide et l'évacuation avant chaque allumage",
                     "HNO₃ 65 % : corrosif et oxydant, sous hotte, toujours l'acide dans l'eau",
                     "Four graphite à 2 700 °C : circulation d'eau vérifiée, pas d'ouverture à chaud",
                     "Échantillons sanguins : précautions standard, déchets en conteneur DASRI",
                     "Plomb et sels de palladium : toxiques pour la reproduction, double gantage"], 16,
                    banner="Toute manipulation sans consultation préalable de la fiche de données de "
                           "sécurité est proscrite", bcolor=("red",))

    # QCM projetes
    for k in (0, 1, 3, 6, 7, 12, 14, 16, 18):
        q, props, ok, just = QCM[k]
        d.qcm_slide(k + 1, q, props, ok, just)

    # ============================================================== CLOTURE
    d.recap_slide("Synthèse générale du module 4",
                  [("À MAÎTRISER ABSOLUMENT",
                    ["Raie fine ≈ 10⁻⁵ nm → sélectivité",
                     "Boltzmann : flamme → absorption",
                     "FAAS 2 300 °C · ETAAS 2 700 °C",
                     "K_D des interférences : Zeeman ≠ chimique",
                     "LOD = 3,3σ/a · LOQ = 10σ/a",
                     "| z | < 2 et récupération 90–110 %"]),
                   ("RÉFLEXES PROFESSIONNELS",
                    ["Tubes certifiés sans métaux",
                     "Blanc de minéralisation dans chaque série",
                     "Matériau de référence certifié systématique",
                     "Standard interne pour la dérive",
                     "Ajouts dosés si matrice complexe",
                     "Toujours rapporter l'incertitude élargie"]),
                   ("POUR ALLER PLUS LOIN",
                    ["Welz & Sperling (1999) — AAS",
                     "Thomas (2013) — Practical guide to ICP-MS",
                     "Skoog, Holler & Crouch (2018)",
                     "ISO/IEC 17025 · ICH Q2(R2)",
                     "NF EN ISO 17294-2",
                     "Taylor et al. (2019) — ASU clinique"])],
                  formule="La chaîne analytique vaut son maillon le plus faible : c'est presque toujours "
                          "la préparation d'échantillon")

    s = d._new(NAVY)
    d._textbox(s, MARGIN, 6.0, CONTENT_W, 3.0, ["FIN DU MODULE 4"], 40, "fin",
               PP_ALIGN.CENTER, WHITE, bullet=False)
    d._textbox(s, MARGIN, 9.2, CONTENT_W, 2.0, ["Spectrophotométrie atomique"], 24, "fin2",
               PP_ALIGN.CENTER, RGBColor(0xFF, 0xD5, 0x4F), bullet=False)
    d._textbox(s, MARGIN, 11.8, CONTENT_W, 3.6,
               ["Prochaine étape : fascicule de travaux dirigés et préparation du TP 1",
                "Documents disponibles sur le serveur pédagogique :",
                "polycopié de cours · fascicule TD corrigé · fascicule TP · version HTML interactive"],
               16, "fin3", PP_ALIGN.CENTER, RGBColor(0xCF, 0xE2, 0xF3), bullet=False)
    d._footer(s, "Fin de présentation")

    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "M4_Diaporama_Spectro_Atomique.pptx")
    d.save(out)
    print("  Contrôle anti-chevauchement…")
    check_overlaps()
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Génération du diaporama PPTX du Module 4")
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "output"))
    a = ap.parse_args()
    print("[Module 4] Génération du diaporama PowerPoint")
    build(os.path.abspath(a.outdir))
    print("[Module 4] Diaporama terminé.")
