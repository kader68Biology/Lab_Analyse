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
from contenu_module2 import BAREME_TD, COURS, META, PROGRESSION, QCM, TP  # noqa: E402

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
        self._textbox(s, MARGIN, 4.6, CONTENT_W, 2.2, ["MODULE 2"], 44,
                      "m", PP_ALIGN.CENTER, WHITE, bullet=False)
        self._textbox(s, MARGIN, 6.9, CONTENT_W, 1.8, ["CENTRIFUGATION ET FRACTIONNEMENT CELLULAIRE"], 27,
                      "st", PP_ALIGN.CENTER, RGBColor(0xFF, 0xD5, 0x4F), bullet=False)
        self._card(s, MARGIN, 10.6, 15.4, 5.6, "CONTENU DU MODULE",
                   ["Définitions et types de centrifugeuses",
                    "Lois physiques : F = mω²r, RCF, facteur k",
                    "Classification et rotors",
                    "Gradients de densité et séparation",
                    "Fractionnement d'hépatocytes",
                    "Sécurité : équilibrage, vide, vitesse max"], LBLUE, NAVY, 18, 14.5, "c1")
        self._card(s, MARGIN + 16.2, 10.6, 15.4, 5.6, "ORGANISATION",
                   [META["volume"], META["semestre"],
                    "8 chapitres · 12 planches figuratives",
                    "TD : 10 synthèses · 10 calculs · 20 QCM",
                    "TP : 3 séances pour 5 binômes",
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

FIGCAP = {
    "fig01_centrifugation_principe": "Figure 1 — Principe de la centrifugation",
    "fig02_lois_physiques": "Figure 2 — Conversion rpm ↔ RCF",
    "fig03_classification": "Figure 3 — Classification des centrifugeuses",
    "fig04_rotors": "Figure 4 — Les trois familles de rotors",
    "fig05_comparaison_rotors": "Figure 5 — Comparaison critique des rotors",
    "fig06_gradients_densite": "Figure 6 — Milieux à gradient de densité",
    "fig07_isopycnique_vitesse": "Figure 7 — Vitesse de sédimentation vs isopycnique",
    "fig08_protocole_hepatocytes": "Figure 8 — Fractionnement d'hépatocytes",
    "fig09_facteur_k": "Figure 9 — Facteur k et temps de sédimentation",
    "fig10_ultracentrifugeuse_analytique": "Figure 10 — Ultracentrifugation analytique",
    "fig11_securite_equilibrage": "Figure 11 — Équilibrage des charges",
    "fig12_arbre_decisionnel": "Figure 12 — Arbre de décision",
}


def _chapter_to_lines(blocs):
    lines, banner = [], None
    for kind, payload in blocs:
        if kind == "p":
            lines.append(payload)
        elif kind == "h3":
            lines.append("\u2192 " + payload)
        elif kind in ("puces", "num"):
            lines.extend(payload)
        elif kind in ("cle", "retenir", "attention") and banner is None:
            banner = payload
    if len(lines) > 9:
        lines = lines[:9]
    return lines, banner


def build(outdir: str) -> str:
    d = Deck()

    # ===================== OUVERTURE =====================
    d.title_slide()
    d.bullets_slide("Objectifs pédagogiques du module", "Ce que vous saurez faire a l'issue des 20 heures",
                    META["objectifs"][:8], 15,
                    banner="Evaluation : controle continu TD 20 % \u00b7 comptes rendus de TP 30 % \u00b7 "
                           "examen terminal ecrit 1 h 30 \u00b7 50 %", bcolor=("green",))
    d.table_slide("Progression pedagogique", "Repartition des 20 heures",
                  ["Seance", "Contenu", "Support"],
                  [[a, c, dd] for a, c, dd in PROGRESSION], 14)

    PARTS = [
        ("PARTIE 1 \u2014 CHAPITRES 1 A 4", "Definitions, lois physiques, classification et rotors",
         [1, 2, 3, 4],
         ["F = m\u03c9\u00b2r, RCF = 1,118\u00d710\u207b\u2075\u00b7r\u00b7(rpm)\u00b2, facteur k",
          "Quatre classes : basse/haute vitesse, ultra prep./analytique",
          "Trois rotors : angle fixe, balance, vertical",
          "Equilibrage et conversion rpm \u2194 RCF"]),
        ("PARTIE 2 \u2014 CHAPITRES 5 A 6", "Gradients de densite et modes de separation",
         [5, 6],
         ["Saccharose, CsCl, Ficoll, Percoll, iodixanol",
          "Vitesse de sedimentation vs isopycnique",
          "Densite de flottabilite = position d'equilibre"]),
        ("PARTIE 3 \u2014 CHAPITRES 7 A 8", "Fractionnement hepatique et securite",
         [7, 8],
         ["Paliers 600g \u2192 10 000g \u2192 100 000g et marqueurs",
          "Securite : \u00b10,1 g, vitesse max, vide ultra",
          "Ultracentrifugation analytique"]),
    ]

    titles = {n: t for n, t, _ in COURS}
    blocmap = {n: b for n, t, b in COURS}

    for part_titre, part_sous, chaps, prog in PARTS:
        d.section_slide(part_titre, part_sous, prog)
        for num in chaps:
            titre, blocs = titles[num], blocmap[num]
            lines, banner = _chapter_to_lines(blocs)
            if banner:
                d.bullets_slide(f"Chapitre {num} \u2014 {titre}", "Points cles",
                                lines, 16, banner=banner,
                                bcolor=("red" if any(w in banner for w in ("jamais", "ne jamais", "proscrite")) else "blue",))
            else:
                d.bullets_slide(f"Chapitre {num} \u2014 {titre}", "A retenir", lines, 16)
            for kind, payload in blocs:
                if kind == "fig":
                    d.figure_slide(titre, f"Chapitre {num} \u2014 {FIGCAP.get(payload, payload)}",
                                  payload, FIGCAP.get(payload, ""))
                elif kind == "eq":
                    d.equation_slide(f"Lois du chapitre {num}", titre, [payload],
                                     ["F \u221d m\u00b7\u03c9\u00b2\u00b7r  \u00b7  RCF = 1,118\u00d710\u207b\u2075\u00b7r\u00b7(rpm)\u00b2  "
                                      "\u00b7  s \u221d a\u00b2\u00b7\u0394\u03c1/\u03b7  \u00b7  t\u00b7k = constante"])
                elif kind == "tab":
                    t, h, r = payload
                    nc = len(h)
                    size = 11.0 if nc >= 4 else 13.0
                    d.table_slide(t, f"Chapitre {num}", h, r, size)
        rec_bloc = [(f"Ch. {n}", [titles[n]]) for n in chaps]
        rec_titre = "Récapitulatif — " + part_titre.split("\u2014")[0].strip()
        d.recap_slide(rec_titre, rec_bloc,
                     formule="RCF et densite : les deux grandeurs qui commandent tout choix de separation")

    # questions de reflexion
    d.reflexion_slide(
        "On double la vitesse de rotation d'un rotor. Que devient la force centrifuge subie par une "
        "particule ? Et le RCF ?",
        ["Rapport a la vitesse angulaire", "Proportionnalite au carre", "Consequence sur le RCF"],
        ["F = m\u00b7\u03c9\u00b2\u00b7r : la force est proportionnelle au CARRE de la vitesse angulaire.",
         "Doubler la vitesse multiplie donc la force (et le RCF) par 2\u00b2 = 4.",
         "Pratique : pour quadrupler la force, on double rpm ; pour la diviser par 4, on diminue rpm de "
         "moitie. C'est le levier principal du fractionnement."])
    d.reflexion_slide(
        "Une particule de densite 1,18 g/mL est placee dans un gradient de saccharose 1,04\u21921,30. "
        "Ou s'arrete-t-elle en sedimentation differentielle, et ou en isopycnique ?",
        ["Sedimentation differentielle : depend du temps", "Isopycnique : depend de la densite",
         "Position d'equilibre"],
        ["En sedimentation differentielle, on arrete avant le fond : elle culote au fond quelle que "
         "soit sa densite.",
         "En isopycnique, on centrifuge jusqu'a equilibre : elle se stabilise ou le milieu vaut 1,18 g/mL.",
         "Les deux modes placent la MEME particule a des endroits tres differents \u2014 c'est toute la "
         "difference entre trier par taille et trier par densite."])
    d.reflexion_slide(
        "Un binaire veut lancer a 30 000 rpm mais deux tubes opposes different de 2 g. Que faire, et pourquoi ?",
        ["Regle de l'equilibrage", "Energie en jeu", "Conduite a tenir"],
        ["L'equilibrage des tubes opposes doit etre fait a \u00b10,1 g (mieux en ultra) avec un milieu de "
         "meme densite.",
         "A 30 000 rpm, un desequilibre de 2 g cree une force asymetrique de l'ordre de 2 tonnes "
         "pulsant le rotor : vibrations destructrices, casse.",
         "Conduite : arret, ajuster/retirer 2 g, verifier la symetrie, puis relancer. Jamais lancer "
         "desequilibre."])

    # ===================== TD / TP =====================
    d.section_slide("TRAVAUX DIRIGES ET PRATIQUES", "Mise en application \u2014 14 heures",
                    ["TD : 10 questions de synthese (20 pts)",
                     "TD : 10 exercices de calcul corriges (40 pts)",
                     "TD : 20 QCM avec justification (20 pts)",
                     "TP 1 : equilibrage et centrifugation differentielle",
                     "TP 2 : fractionnement subcellulaire d'hepatocytes",
                     "TP 3 : gradient de Percoll/Ficoll (isopycnique)"])
    d.table_slide("Bareme des travaux diriges", "Repartition des 80 points",
                  ["Partie", "Decompte", "Total", "Criteres"],
                  [[a, c, dd, e] for a, c, dd, e in BAREME_TD], 14,
                  note="QCM : 30 minutes. Note plancher fixee a 0. Calculatrice simple toleree.")
    for tp in TP:
        d.twocol_slide(f"TP {tp['num']} \u2014 {tp['titre'][:54]}", f"{tp['duree']} \u00b7 5 binomes",
                       tp["objectifs"],
                       [e.split('\u2014')[0].strip() for e, _ in tp["protocole"]],
                       "OBJECTIFS PEDAGOGIQUES", "DEROULE DE LA SEANCE",
                       LBLUE, NAVY, LAMBER, AMBER, 15)

    secu = list(dict.fromkeys([s for tp in TP for s in tp["securite"]]))[:8]
    d.bullets_slide("Securite en salle de centrifugation", "Consignes non negociables",
                    secu, 16, banner="Toute manipulation sans equilibrage a \u00b10,1 g est proscrite.",
                    bcolor=("red",))

    for k in range(len(QCM)):
        q, props, ok, just = QCM[k]
        d.qcm_slide(k + 1, q, props, ok, just)

    d.recap_slide("Synthese generale du module 2",
                  [("A MAITRISER ABSOLUMENT",
                    ["RCF = 1,118\u00d710\u207b\u2075\u00b7r\u00b7(rpm)\u00b2",
                     "F \u221d m\u00b7\u03c9\u00b2\u00b7r (\u00d74 si on double rpm)",
                     "600g noyaux \u00b7 10 000g mito \u00b7 100 000g microsomes",
                     "Isopycnique : \u03c1 particule = \u03c1 milieu",
                     "Equilibrer a \u00b10,1 g \u00b7 respecter rpm_max"]),
                   ("REFLEXES PROFESSIONNELS",
                    ["Consigner le RCF et le rayon, jamais rpm seuls",
                     "Choisir le rotor selon la cible",
                     "Marqueurs enzymatiques pour la purete",
                     "Milieu de gradient adapte a la densite",
                     "Vide avant la pleine vitesse en ultra"]),
                   ("POUR ALLER PLUS LOIN",
                    ["Graham & Rickwood \u2014 Subcellular fractionation",
                     "Rickwood \u2014 Preparative centrifugation",
                     "Price \u2014 Centrifugation in density gradients",
                     "Scott & Winzor \u2014 Analytical ultracentrifugation",
                     "ISO/IEC 17025"])],
                  formule="Trajectoire courte \u2192 rapide mais peu resolue ; trajectoire longue \u2192 propre "
                          "mais lente. C'est l'arbitrage fondamental angle fixe \u2194 balance.")

    s = d._new(NAVY)
    d._textbox(s, MARGIN, 6.0, CONTENT_W, 3.0, ["FIN DU MODULE 2"], 40, "fin",
               PP_ALIGN.CENTER, WHITE, bullet=False)
    d._textbox(s, MARGIN, 9.2, CONTENT_W, 2.0, ["Centrifugation et fractionnement cellulaire"], 24, "fin2",
               PP_ALIGN.CENTER, RGBColor(0xFF, 0xD5, 0x4F), bullet=False)
    d._textbox(s, MARGIN, 11.8, CONTENT_W, 3.6,
               ["Prochaine etape : fascicule de travaux diriges et preparation du TP 1",
                "Documents disponibles sur le serveur pedagogique :",
                "polycopie de cours \u00b7 fascicule TD corrige \u00b7 fascicule TP \u00b7 version HTML interactive"],
               16, "fin3", PP_ALIGN.CENTER, RGBColor(0xCF, 0xE2, 0xF3), bullet=False)
    d._footer(s, "Fin de presentation")

    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "M2_Diaporama_Centrifugation.pptx")
    d.save(out)
    print("  Controle anti-chevauchement\u2026")
    check_overlaps()
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Generation du diaporama PPTX du Module 2")
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "output"))
    a = ap.parse_args()
    print("[Module 2] Generation du diaporama PowerPoint")
    build(os.path.abspath(a.outdir))
    print("[Module 2] Diaporama termine.")
