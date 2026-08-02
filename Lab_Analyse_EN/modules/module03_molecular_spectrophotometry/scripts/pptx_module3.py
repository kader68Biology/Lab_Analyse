#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'\n=============================================================================\n MODULE 3 — MOLECULAR SPECTROPHOTOMETRY  (L3 Laboratory Techniques)\n Script 3/4 : .PPTX SLIDE DECK GENERATOR\n-----------------------------------------------------------------------------\n Required charter :\n   * 16:9 (33.87 x 19.05 cm), white background, navy title bar #003366\n   * Calibri : titles 26-28 pt, body 14-18 pt\n   * Maximum 10 lines per slide\n   * Frames placed on a strict grid : NO overlap\n     (automatic geometric check at the end of generation)\n   * "Discussion question" slides on a light blue background\n   * Green recap slides at the end of each part\n Output : M3_Slides_Spectrophotometry.pptx\n Usage  : python3 pptx_module3.py [--outdir ../output]\n=============================================================================\n'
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
from content_module3 import META, QCM, TP  # noqa: E402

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
        r.text = txt or 'Module 3 — Molecular spectrophotometry · slide '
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
        self._textbox(s, MARGIN, 6.9, CONTENT_W, 1.8, ['MOLECULAR SPECTROPHOTOMETRY'], 30,
                      "st", PP_ALIGN.CENTER, RGBColor(0xFF, 0xD5, 0x4F), bullet=False)
        self._card(s, MARGIN, 10.6, 15.4, 5.6, "MODULE CONTENT",
                   ['UV–visible absorption and the Beer–Lambert law',
                    'Instrument architecture and metrology',
                    'Nucleic acid and protein quantification',
                    'Spectrofluorimetry, FRET',
                    'Circular dichroism, SPR',
                    'Methodological choice and outlook'], LBLUE, NAVY, 18, 14.5, "c1")
        self._card(s, MARGIN + 16.2, 10.6, 15.4, 5.6, "ORGANISATION",
                   [META["volume"], META["semestre"],
                    "9 chapitres · 13 planches figuratives",
                    'Tutorials: 10 syntheses · 10 calculations · 20 MCQ items',
                    'Lab work: 3 sessions of 3 h for 5 pairs',
                    META["evaluation"]], LGREEN, GREEN, 18, 14.5, "c2")
        self._footer(s, 'Title slide')
        return s

    def section_slide(self, numero: str, titre: str, points: list[str]):
        s = self._new(NAVY)
        self._textbox(s, MARGIN, 3.9, CONTENT_W, 2.0, [numero], 24,
                      "num", PP_ALIGN.CENTER, RGBColor(0xFF, 0xD5, 0x4F), bullet=False)
        self._textbox(s, MARGIN, 6.1, CONTENT_W, 3.2, [titre], 34,
                      "tit", PP_ALIGN.CENTER, WHITE, bullet=False)
        self._card(s, 6.0, 10.0, W - 12.0, 6.2, "IN THIS PART",
                   points, WHITE, RGBColor(0xFF, 0xD5, 0x4F), 18, 15.5, "prog")
        self._footer(s, 'Part opening')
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

    def figure_slide(self, titre, sur, key, caption, side_lines=None, side_title="READING THE FIGURE"):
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
        self._titlebar(s, 'Discussion question', 'Discuss in pairs — 3 minutes', NAVY)
        self._banner(s, MARGIN, CONTENT_TOP, CONTENT_W, 3.4, question, WHITE, NAVY, 20)
        y = CONTENT_TOP + 3.8
        hh = (CONTENT_BOTTOM - y) if not reponse else (CONTENT_BOTTOM - y) * 0.45
        self._card(s, MARGIN, y, CONTENT_W, hh, 'POINTS TO CONSIDER', pistes,
                   WHITE, BLUE, 18, 15.5, "pistes")
        if reponse:
            y2 = y + hh + 0.5
            self._card(s, MARGIN, y2, CONTENT_W, CONTENT_BOTTOM - y2, 'ELEMENTS OF AN ANSWER',
                       reponse, LGREEN, GREEN, 18, 15.5, "rep")
        self._footer(s, 'Discussion question')
        return s

    def recap_slide(self, titre, blocs, formule=None):
        s = self._new(LGREEN)
        self._titlebar(s, titre, 'End-of-part summary', GREEN)
        n = len(blocs)
        cw = (CONTENT_W - 0.7 * (n - 1)) / n
        ch = CONTENT_H - (2.1 if formule else 0)
        for i, (t, lines) in enumerate(blocs):
            self._card(s, MARGIN + i * (cw + 0.7), CONTENT_TOP, cw, ch, t, lines,
                       WHITE, GREEN, 17, 14, f"rec{i}")
        if formule:
            self._banner(s, MARGIN, CONTENT_TOP + ch + 0.4, CONTENT_W, 1.7, formule,
                         WHITE, GREEN, 18)
        self._footer(s, 'Part recap')
        return s

    def qcm_slide(self, idx, question, props, ok, just):
        s = self._new()
        self._titlebar(s, ' — self-assessment', 'Exactly one correct answer')
        self._banner(s, MARGIN, CONTENT_TOP, CONTENT_W, 2.2, question, LBLUE, NAVY, 17)
        y = CONTENT_TOP + 2.5
        letters = "ABCDE"
        lines = [f"{letters[j]}.  {p}" for j, p in enumerate(props)]
        self._textbox(s, MARGIN, y, CONTENT_W, 5.6, lines, 15, "props", bullet=False)
        self._banner(s, MARGIN, y + 5.9, CONTENT_W, 1.3,
                     'Answer: ', LGREEN, GREEN, 18)
        self._textbox(s, MARGIN, y + 7.4, CONTENT_W, CONTENT_BOTTOM - (y + 7.4),
                      [just], 14, "just", bullet=False, color=GREY)
        self._footer(s)
        return s

    def save(self, path):
        self.prs.save(path)
        print(f"  [OK] {os.path.basename(path)} — {self.n} slides")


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
                    print(f"  [!] Slide {sl}: overlap {n1} / {n2} "
                          f"({ox:.2f} × {oy:.2f} cm)")
                    issues += 1
    # depassements de cadre
    for sl, name, x, y, w, h in BOXES:
        if x < -0.01 or y < -0.01 or x + w > W + 0.01 or y + h > H + 0.01:
            print(f"  [!] Slide {sl}: {name} extends beyond the slide")
            issues += 1
    print(f"  Geometric check: {len(BOXES)} frames analysed, {issues} anomaly/anomalies.")
    return issues


# ===========================================================================
# CONSTRUCTION DU DIAPORAMA
# ===========================================================================
def build(outdir: str) -> str:
    d = Deck()

    # ------------------------------------------------------------ OUVERTURE
    d.title_slide()

    d.bullets_slide('Learning objectives of the module', 'What you will be able to do at the end of the 30 hours',
                    [o for o in META["objectifs"][:8]], 15,
                    banner='Assessment: tutorial continuous assessment 20% · lab reports 30% · written final exam, 2 h, 50%', bcolor=("green",))

    d.table_slide('Teaching schedule', 'Distribution of the 30 hours',
                  ['Session', "Content", "Support"],
                  [['Session 1 — lecture 3 h', 'Light, transitions, Beer–Lambert, instrumentation', "Chap. 1–2"],
                   ['Session 2 — lecture 3 h', 'UV assays: nucleic acids and proteins', "Chap. 3–4"],
                   ['Session 3 — lecture 3 h', 'Spectrofluorimetry and FRET', "Chap. 5–6"],
                   ['Session 4 — lecture 3 h', 'CD, SPR, methodological choice, outlook', "Chap. 7–9"],
                   ['Tutorials 1 to 3 — 9 h', 'Syntheses, calculations, annotated MCQ', "Fascicule TD"],
                   ["TP 1 — 3 h", 'Beer–Lambert and the Bradford assay', "Fascicule TP"],
                   ["TP 2 — 3 h", 'Quantification and quality of a genomic DNA', "Fascicule TP"],
                   ["TP 3 — 3 h", 'Spectrofluorimetry, SYBR Green I and FRET', "Fascicule TP"]], 14)

    # ====================================================== PARTIE 1
    d.section_slide('PART 1 — CHAPTERS 1 TO 3',
                    'Physical foundations and instrumentation',
                    ['Nature of the radiation and electronic transitions',
                     "Transmittance, absorbance, chromophores",
                     'Beer–Lambert law: derivation and validity',
                     'Chemical, instrumental and physical deviations',
                     'Spectrophotometer architecture and metrology'])

    d.bullets_slide('Definition and positioning', "Section 1.1",
                    ['Measurement of the interaction between UV–visible radiation (190–800 nm) and molecules in solution',
                     'Difference from atomic spectrometry: broad bands of 20 to 80 nm instead of narrow lines',
                     'Origin: coupling of the electronic transitions to vibrational and rotational sublevels',
                     'Three uses in biochemistry and genetics:',
                     '  Quantification — DNA, RNA, proteins, metabolites',
                     '  Kinetic monitoring — enzyme activities, OD₆₀₀, denaturation',
                     '  Structural characterization — circular dichroism, intrinsic fluorescence',
                     'Strengths: non-destructive, fast, inexpensive, automatable in microplates',
                     'Major limitation: low intrinsic selectivity'], 16.5,
                    banner='The first-line tool of the biochemistry laboratory — to be confirmed by an orthogonal method when the stakes are high', bcolor=("amber",))

    d.figure_slide('Electromagnetic spectrum and transitions', "Section 1.2 — figure 1",
                   "fig01_spectre_em",
                   'Figure 1 — Electromagnetic spectrum, electronic transitions and biological chromophores')

    d.equation_slide('Photon energy', "Section 1.2",
                     ["E = h·ν = h·c / λ",
                      "E(260 nm) = N_A·h·c/λ ≈ 4,60 × 10⁵ J·mol⁻¹ = 460 kJ·mol⁻¹"],
                     ['h = 6.626 070 15 × 10⁻³⁴ J·s: the Planck constant, an exact value since the 2019 SI',
                      'c = 2.997 924 58 × 10⁸ m·s⁻¹: the speed of light, an exact value',
                      "N_A = 6,022 140 76 × 10²³ mol⁻¹ : constante d'Avogadro, valeur exacte",
                      'For comparison: a C–C bond ≈ 348 kJ·mol⁻¹ → UV is close to bond energies',
                      'Practical consequence: limit the exposure time of biological samples'],
                     note='No uncertainty on h, c and N_A: uncertainties come only from A, ℓ and ε')

    d.equation_slide('Transmittance and absorbance', "Section 1.3",
                     ["T = I / I₀        A = −log₁₀ T = log₁₀ (I₀/I)",
                      "A_totale(λ) = Σᵢ εᵢ(λ) · ℓ · cᵢ"],
                     ['T is dimensionless and lies between 0 and 1; %T = 100 × T',
                      'A is dimensionless, also called optical density (OD)',
                      'Fundamental property: absorbance is ADDITIVE for independent species',
                      'It is this additivity that allows blank subtraction and multicomponent analysis'],
                     note='A = 1 → 90% of the light absorbed; A = 2 → 99%; A = 3 → 99.9%')

    d.table_slide("Correspondance %T ↔ A", 'Section 1.3 — reading table',
                  ["%T", "A", 'Light absorbed', 'Analytical interpretation'],
                  [["100 %", "0,000", "0 %", "blanc parfait"],
                   ["79,4 %", "0,100", "20,6 %", 'weak signal, high relative error'],
                   ["63,1 %", "0,200", "36,9 %", 'recommended lower bound'],
                   ["36,8 %", "0,434", "63,2 %", 'photometric optimum'],
                   ["15,8 %", "0,800", "84,2 %", 'recommended upper bound'],
                   ["10,0 %", "1,000", "90,0 %", 'dilution advised'],
                   ["1,0 %", "2,000", "99,0 %", 'stray light dominant'],
                   ["0,1 %", "3,000", "99,9 %", 'beyond usual capability']], 14)

    d.twocol_slide('Chromophores and auxochromes', "Section 1.4",
                   ['C=C, C=O, N=N, NO₂ and aromatic rings',
                    'Trp, Tyr, Phe → 280 nm (proteins)',
                    'Purine and pyrimidine bases → 260 nm',
                    "Liaison peptidique → 190–220 nm",
                    'Heme (Fe-porphyrin) → Soret band 410 nm',
                    "NAD(P)H → 340 nm : suivi enzymatique"],
                   ['Bathochromic: red shift (conjugation, polar solvent on π→π*)',
                    'Hypsochromic: blue shift (n→π* in protic solvent)',
                    'Hyperchromic: increase in ε — DNA melting, +30 to 40% at 260 nm',
                    'Hypochromic: decrease in ε — base stacking in native DNA'],
                   "CHROMOPHORES BIOLOGIQUES", "EFFETS SPECTRAUX", LBLUE, NAVY, LAMBER, AMBER, 15)

    d.reflexion_slide(
        'Why does partially denatured DNA give a concentration overestimated by 20 to 40% in a 260 nm assay?',
        ['What happens to base stacking upon denaturation?',
         'How does coupling of the transition dipoles affect ε?',
         'In which direction does the measured absorbance change?',
         'What experimental precaution follows for comparing several samples?'],
        ['In native DNA, base stacking couples the transition dipoles of the bases and LOWERS the absorbance: this is hypochromicity.',
         'Denaturation removes this coupling: ε increases by 30 to 40% — the hyperchromic effect.',
         'The conversion factor 50 µg/mL is established for native double-stranded DNA: applied to denatured DNA, it overestimates the concentration.',
         'Precaution: all samples must be in the same conformational state and at the same temperature.'])

    # ------------------------------------------------------------- Beer-Lambert
    d.equation_slide('Beer–Lambert law: derivation', "Section 2.1",
                     ["dI = −σ·N·I·dx   ⟹   ln(I/I₀) = −σ·N·ℓ",
                      "A = log₁₀(I₀/I) = (σ·N_A / 2,303)·ℓ·c = ε·ℓ·c"],
                     ['σ: capture cross-section of an absorbing particle (cm²)',
                      'N: number of particles per unit volume, N = N_A · c',
                      'ε is therefore proportional to the molecular cross-section',
                      'ε depends on λ, solvent, pH and temperature — never on c or ℓ'],
                     note='Three validity conditions: monochromaticity · homogeneous non-scattering medium · linear detector')

    d.figure_slide('Linearity and photometric optimum', "Section 2.2 — figure 3",
                   "fig03_beer_lambert",
                   'Figure 3 — Attenuation, linear range and photometric error',
                   ['(a) Attenuation depends on the product ε·ℓ·c',
                    "(b) Zone verte : 0,2 < A < 0,8",
                    'Below: detector noise dominant',
                    'Above: stray light, saturation, aggregation',
                    '(c) The relative error Δc/c passes through a minimum at A = 0.434',
                    "→ T = 36,8 %, soit 1/e",
                    '→ Δc/c ≈ 1.15% for ΔT = 0.5%'])

    d.equation_slide('Justification of the 0.2 < A < 0.8 range', 'Section 2.2 — metrology',
                     ["Δc/c = ΔA/A = 0,4343 · ΔT / (T · A)",
                      "d(Δc/c)/dA = 0   ⟹   A = 1/ln 10 = 0,4343   (T = 36,8 %)"],
                     ['A < 0.2: the useful signal becomes comparable to detector noise and baseline drift — the relative error reaches 4.9% at A = 0.05',
                      'A > 0.8: stray light caps the measurable absorbance (0.1% stray light limits A to 3.0) and chemical deviations appear',
                      'Course of action: dilute if A > 0.8 · concentrate or lengthen ℓ if A < 0.2'],
                     note='The range [0.2, 0.8] is where the error stays below about 1.5 times the minimum error')

    d.table_slide('Photometric error in practice', "Section 2.2 — ΔT = 0.5%",
                  ["A", "T (%)", "Δc/c (%)", 'Operational verdict'],
                  [["0,050", "89,1", "4,88", "inacceptable — concentrer"],
                   ["0,100", "79,4", "2,74", 'poor'],
                   ["0,200", "63,1", "1,72", "acceptable — borne basse"],
                   ["0,434", "36,8", "1,15", 'photometric optimum'],
                   ["0,600", "25,1", "1,20", "excellent"],
                   ["0,800", "15,8", "1,37", "acceptable — borne haute"],
                   ["1,000", "10,0", "1,63", 'degraded'],
                   ["1,500", "3,16", "3,05", "mauvais — diluer"],
                   ["2,000", "1,00", "6,51", "non exploitable"]], 14)

    d.twocol_slide('The three families of deviations', "Section 2.3",
                   ['CHEMICAL (true)',
                    '  Dimerization, aggregation at high concentration',
                    '  Acid–base equilibria (dichromate/chromate)',
                    '  Variation of ε with ionic strength',
                    '  Remedy: buffer, dilute, constant ionic strength',
                    "PHYSIQUES",
                    '  Rayleigh scattering in λ⁻⁴, turbidity, bubbles',
                    '  Fluorescence of the sample',
                    '  Remedy: 0.22 µm filtration, correction at 320 nm'],
                   ["INSTRUMENTALES",
                    '  Polychromatic light: SBW too wide',
                    '  Rule: SBW ≤ 1/10 of the peak width at half maximum',
                    '  Stray light (higher orders, reflections)',
                    '  Detector non-linearity',
                    'TURBIDITY CORRECTION',
                    "  A_corr(λ) = A_mes(λ) − A(320 nm)",
                    '  Valid if scattering varies little across the interval'],
                   'CHEMICAL AND PHYSICAL DEVIATIONS', 'INSTRUMENTAL DEVIATIONS',
                   LRED, RED, LAMBER, AMBER, 14.5)

    d.equation_slide("Multicomponent analysis", "Section 2.4",
                     ["A(λ₁) = ε_X(λ₁)·ℓ·c_X + ε_Y(λ₁)·ℓ·c_Y",
                      "A(λ₂) = ε_X(λ₂)·ℓ·c_X + ε_Y(λ₂)·ℓ·c_Y",
                      'Warburg–Christian: [Protein] (mg/mL) = 1.55 × A₂₈₀ − 0.76 × A₂₆₀'],
                     ["n×n linear system solved by Cramer's rule",
                      'Condition: sufficiently distinct spectra (determinant not close to zero)',
                      'Practical rule: choose the wavelengths at the respective maxima',
                      'An ill-conditioned system strongly amplifies measurement errors'])

    # ------------------------------------------------------------ instrumentation
    d.figure_slide("Instrument architecture", "Section 3.1 — figure 2",
                   "fig02_architecture",
                   'Figure 2 — Single-beam and double-beam layouts')

    d.table_slide("Light sources", "Section 3.2",
                  ["Source", "Domaine", 'Lifetime', 'Characteristics'],
                  [['Deuterium D₂', "190–400 nm", "≈ 1 000 h", 'continuum, silica window, switchover around 330–350 nm'],
                   ['Tungsten halogen', "330–1 100 nm", "≈ 2 000 h", 'black body ≈ 3 000 K, halogen cycle'],
                   ['Pulsed xenon', "190–1 100 nm", '> 10⁹ flashes', 'high intensity, single source, spectrofluorimetry'],
                   ["LED", 'narrow line', "> 50 000 h", 'dedicated photometers, plate readers, field use'],
                   ["Laser", "monochromatique", "variable", 'SPR, DLS, flow cytometry']], 14)

    d.bullets_slide('Monochromator and resolution', "Section 3.3",
                    ['Czerny–Turner layout: entrance slit → collimator → grating → focusing → exit slit',
                     'Holographic ruled grating: 1 200 to 2 400 lines per millimetre',
                     'Grating equation: m·λ = d·(sin i + sin θ)',
                     'Spectral bandwidth (SBW) proportional to the slit width',
                     '  Benchtop instrument: fixed SBW of 2 nm',
                     '  Research instrument: 0.1 to 5 nm, adjustable',
                     'Trade-off: reducing the SBW improves resolution but degrades the signal-to-noise ratio'],
                    17,
                    banner='A high-pass filter is essential above 350 nm: without it, the second order of 300 nm contaminates the measurement at 600 nm', bcolor=("red",))

    d.table_slide('Choice of cuvette', 'Section 3.4 — materials and ranges',
                  ['Material', "Transparence", "Volume", "Usage"],
                  [["Quartz Suprasil", "190–2 500 nm", "50 µL – 3,5 mL", 'mandatory in the UV, reusable'],
                   ["Verre optique", "340–2 500 nm", "1–3,5 mL", "visible uniquement"],
                   ['Polystyrene', "340–800 nm", "1,5–3 mL", 'disposable, Bradford and BCA'],
                   ["PMMA acrylique", "285–800 nm", "1,5–3 mL", "jetable, utilisable vers 300 nm"],
                   ["Microcuve quartz", "190–2 500 nm", "5–70 µL", 'precious samples'],
                   ["Microplaque PS", "340–800 nm", "100–300 µL", 'high throughput, variable ℓ'],
                   ["UV-Star® microplate", "220–800 nm", "100–300 µL", "UV assay in plate format"]], 14,
                  note='In a microplate, ℓ depends on the volume: 200 µL in a 0.32 cm² well → ℓ ≈ 0.62 cm. Use the automatic pathlength correction (water bands at 977 / 900 nm).')

    d.table_slide('Quality control plan', 'Section 3.6 — instrument metrology',
                  ['Parameter', 'Standard / method', 'Criterion', 'Frequency'],
                  [["Exactitude en λ", "filtre holmium (241,5 / 287,2 / 361,3 / 536,4 nm)", "± 1 nm",
                    "trimestrielle"],
                   ['Photometric accuracy', "K₂Cr₂O₇ 60 mg/L, A₂₅₇ = 0,865", "± 1 %", "trimestrielle"],
                   ['Stray light', 'NaNO₂ 50 g/L at 340 nm', "A > 2,0", "semestrielle"],
                   ['Noise and drift', 'blank scan 200–800 nm', "bruit < 0,001 A", "mensuelle"],
                   ['Resolution', 'toluene/hexane, A₂₆₉/A₂₆₆', "> 1,5 (SBW 2 nm)", "annuelle"],
                   ['Matched cuvettes', 'ultrapure water, cross measurement', "ΔA < 0,005", 'every run']], 13.5)

    d.bullets_slide('Standard operating sequence', "Section 3.6 — good practice",
                    ['Switch on and stabilize for 15 to 20 min (30 min for the D₂ lamp)',
                     'Select the wavelength and the bandwidth',
                     'Auto-zero on a STRICTLY identical matrix blank',
                     'Rinse the cuvette three times with the solution to be measured',
                     'Wipe the optical faces with lint-free paper, check for bubbles',
                     'Always orient the cuvette the same way (engraved mark)',
                     'Measure in triplicate and discard the first reading'], 17.5,
                    banner='Any analytical anomaly must first be sought in the instrumental chain before being attributed to the sample', bcolor=("blue",))

    d.reflexion_slide(
        'A calibration line that is perfectly linear up to A = 0.9 curves sharply downwards beyond. Three hypotheses, and how would you distinguish them experimentally?',
        ['Is the curvature due to the sample or to the instrument?',
         'What happens if you dilute the outlying point twofold?',
         'What does a NaNO₂ stray-light check give?',
         'What role can the spectral bandwidth play?'],
        ['Hypothesis 1 — stray light: test with NaNO₂ 50 g/L at 340 nm; if A < 2.0 the instrument is at fault.',
         'Hypothesis 2 — chemical deviation (aggregation, equilibrium): dilute the point twofold; if 2 × A_diluted > A_direct, the deviation is real.',
         'Hypothesis 3 — bandwidth too wide: reduce the SBW from 2 to 0.5 nm and repeat the measurement; an improvement in linearity confirms it.',
         'General approach: isolate one variable at a time, starting with the instrument.'])

    d.recap_slide('Recap — Part 1',
                  [("PHYSIQUE", ['E = hc/λ, the resonance condition',
                                 "Bandes larges 20–80 nm",
                                 'Chromophores: 260 nm DNA, 280 nm proteins',
                                 'Hyper/hypochromicity of DNA']),
                   ('LAW AND VALIDITY', ["A = ε·ℓ·c, absorbance additive",
                                        'Optimum at A = 0.434 (T = 36.8%)',
                                        'Working range 0.2 < A < 0.8',
                                        'Deviations: chemical, instrumental, physical']),
                   ("INSTRUMENT", ['Source · monochromator · cuvette · detector',
                                   'Double beam = immunity to drift',
                                   "Quartz obligatoire sous 340 nm",
                                   "CQ : holmium, dichromate, NaNO₂"])],
                  formule='A = ε · ℓ · c     with     0.2 < A < 0.8')

    # ====================================================== PARTIE 2
    d.section_slide("PART 2 — CHAPTERS 4 AND 5",
                    'Quantitative assays: nucleic acids and proteins',
                    ['Absorption of nucleic bases at 260 nm',
                     'Conversion factors and concentration calculation',
                     'A₂₆₀/A₂₈₀ and A₂₆₀/A₂₃₀ ratios: diagnosing contaminants',
                     'Protein assay: A₂₈₀, Bradford, Lowry, BCA',
                     'Calibration, regression, limits of detection and quantification'])

    d.bullets_slide("Why 260 nm?", "Section 4.1",
                    ['Purine (A, G) and pyrimidine (C, T, U) bases: aromatic heterocycles',
                     'π→π* transitions peaking between 253 and 271 nm',
                     'The weighted sum places the maximum of DNA and RNA at 260 nm',
                     'The phosphodiester backbone and deoxyribose do not absorb above 230 nm',
                     'ε₂₆₀ of the nucleotides: dAMP 15 400 · dGMP 11 500 · dTMP 8 700 · dCMP 7 400 L·mol⁻¹·cm⁻¹'], 17,
                    banner='For an oligonucleotide of known sequence, prefer the exact nearest-neighbour calculation to the empirical factor 33', bcolor=("amber",))

    d.equation_slide('Concentration calculation', "Section 4.2",
                     ["C (µg/mL) = A₂₆₀ × F × d",
                      "F = 50 (ADN db) · 33 (ADN sb, oligo) · 40 (ARN)"],
                     ['A₂₆₀: absorbance corrected for the baseline at 320 nm',
                      'F: conversion factor for A = 1 over a 1 cm path',
                      'd: dilution factor applied before the measurement',
                      "Exemple : A₂₆₀ = 0,281, dilution 1/50 → C = 0,281 × 50 × 50 = 702,5 ng/µL"],
                     note='Always correct: A_corr = A_measured − A₃₂₀')

    d.figure_slide('Spectra and purity ratios', "Section 4.3 — figure 5",
                   "fig05_adn",
                   'Figure 5 — UV spectra and ratio interpretation chart')

    d.table_slide('Interpretation of the ratios', 'Section 4.3 — diagnosis and course of action',
                  ["Observation", "Cause probable", 'Consequence', "Action"],
                  [["A₂₆₀/A₂₈₀ ≈ 1,8", "ADN pur", "aucune", "poursuivre"],
                   ["A₂₆₀/A₂₈₀ ≈ 2,0", "ARN pur", "aucune", "poursuivre"],
                   ["A₂₆₀/A₂₈₀ < 1,7", 'proteins, phenol', 'inhibition of PCR and enzymes',
                    'proteinase K, spin column'],
                   ["A₂₆₀/A₂₈₀ > 2,1", 'RNA, free nucleotides', "surestimation", "RNase A puis purification"],
                   ["A₂₆₀/A₂₃₀ = 2,0–2,2", 'no salts or solvents', "aucune", "poursuivre"],
                   ["A₂₆₀/A₂₃₀ < 1,8", "guanidine, EDTA, glucides", 'inhibition of ligases and polymerases',
                    'precipitation, 70% ethanol wash'],
                   ["A₃₂₀ > 0,02", 'turbidity, particles', "surestimation globale",
                    "centrifugation 12 000 g, filtration"]], 13,
                  note='The ratios qualify PURITY, never quantity or integrity: completely fragmented DNA can display a perfect ratio of 1.80.')

    d.table_slide('UV, fluorimetry or qPCR?', 'Section 4.5 — comparison of methods',
                  ['Criterion', "UV A₂₆₀", 'Fluorimetry', "qPCR"],
                  [["Gamme", "2–15 000 ng/µL", "0,01–120 ng/µL", "10⁻⁵–10² ng/µL"],
                   ['Specificity', 'low (free nucleotides included)', 'high (dsDNA, ssDNA, RNA)',
                    'very high (sequence)'],
                   ["Contaminants", "sensible", "peu sensible", 'sensitive to inhibitors'],
                   ['Purity info.', "oui (ratios)", "non", "non"],
                   ['Time (10 samples)', "≈ 5 min", "≈ 20 min", "≈ 90 min"],
                   ['Cost / sample', 'negligible', "1–2 €", "2–5 €"]], 14,
                  note='Any quantification intended for NGS must be confirmed by fluorimetry, which is specific for double-stranded DNA.')

    d.reflexion_slide(
        'A₂₆₀ = 0.412 · A₂₈₀ = 0.271 · A₂₃₀ = 0.340 · A₃₂₀ = 0.035. What do you conclude and what do you do?',
        ['What is the first operation to perform on these values?',
         'Calculate both ratios AFTER correction.',
         'Which type of contaminant does each ratio reveal?',
         'Is the calculated concentration reliable?'],
        ['A₃₂₀ = 0.035 > 0.02: abnormal turbidity → correct. A₂₆₀ = 0.377; A₂₈₀ = 0.236; A₂₃₀ = 0.305.',
         'A₂₆₀/A₂₈₀ = 1.60 (< 1.7) → residual protein or phenol.',
         "A₂₆₀/A₂₃₀ = 1,24 (< 1,8) → sels chaotropiques, EDTA ou glucides.",
         'Apparent C = 18.9 µg/mL but unreliable: the contaminants also absorb at 260 nm. Centrifuge, repurify by ethanol precipitation, record the spectrum again, confirm by fluorimetry and check integrity on a gel.'])

    # --------------------------------------------------------- proteines
    d.equation_slide('A₂₈₀ assay: the Edelhoch relation', "Section 5.1",
                     ["ε₂₈₀ = n_Trp × 5 500 + n_Tyr × 1 490 + n_Cystine × 125",
                      "A¹%₁cm = ε₂₈₀ × 10 / M"],
                     ['Tryptophan dominates the response by far: ε = 5 500 L·mol⁻¹·cm⁻¹',
                      'Tyrosine contributes 1 490, cystine only 125',
                      "Exemple BSA (66 430 g/mol, 2 Trp, 20 Tyr, 17 S-S) : ε₂₈₀ = 43 824 → A¹%₁cm = 6,6",
                      'Non-destructive method: the sample is recovered in full'],
                     note='A protein devoid of Trp and Tyr is INVISIBLE at 280 nm: the A₂₈₀ assay is not universal and presupposes knowledge of the sequence')

    d.figure_slide('Comparison of protein assays', 'Sections 5.2 to 5.4 — figure 6',
                   "fig06_proteines",
                   'Figure 6 — Ranges, chemistries and linearity of A₂₈₀, Bradford, Lowry and BCA')

    d.twocol_slide('Bradford and Lowry', 'Sections 5.2 and 5.3',
                   ["Coomassie G-250 : forme cationique rouge (470 nm) → forme anionique bleue (595 nm)",
                    'Binding to Arg, Lys, His and aromatic residues',
                    '5 min at 20 °C · range 20–1 500 µg/mL (micro: 1–25)',
                    '+ fast, simple, inexpensive, compatible with DTT and EDTA',
                    '− protein-to-protein variability ±30%, incompatible with detergents, non-linear response'],
                   ['Step 1: biuret — Cu²⁺ + peptide bonds → Cu⁺ in alkaline medium',
                    'Step 2: reduction of Folin–Ciocalteu → molybdenum blue, read at 750 nm',
                    '40 min in two timed steps · range 10–1 000 µg/mL',
                    '+ sensitivity, moderate variability ±15%',
                    '− very numerous interferences (Tris, EDTA, sugars, thiols), unstable colour'],
                   "BRADFORD (595 nm)", "LOWRY (750 nm)", LBLUE, NAVY, LAMBER, AMBER, 14.5)

    d.bullets_slide('BCA method (Smith, 1985)', "Section 5.4",
                    ['Step 1: biuret reaction — proteins reduce Cu²⁺ to Cu⁺ in alkaline medium',
                     'Step 2: 2 BCA + Cu⁺ → very stable purple chelate, read at 562 nm',
                     'Conditions: 30 min at 37 °C (standard) or 2 h at 37 °C (micro, 0.5–20 µg/mL)',
                     "Avantages :",
                     '  Compatible with 5% SDS, Triton X-100, NP-40, 6 M urea, 4 M guanidine',
                     '  Near-linear response, low protein-to-protein variability (±10%)',
                     'Drawbacks:',
                     '  Sensitive to reducing agents (DTT > 1 mM, β-mercaptoethanol) and reducing sugars',
                     '  Temperature dependence: treat standards and samples strictly identically'],
                    16,
                    banner='Reference method for cell lysates in complex buffers',
                    bcolor=("green",))

    d.table_slide('Decision table for protein assays', "Section 5.5",
                  ['Criterion', "A₂₈₀", "Bradford", "Lowry", "BCA"],
                  [['Reading λ', "280 nm", "595 nm", "750 nm", "562 nm"],
                   ["Gamme (µg/mL)", "50–3 000", "20–1 500", "10–1 000", "20–2 000"],
                   ['Duration', "1 min", "10 min", "45 min", "35 min"],
                   ['Sample recoverable', "oui", "non", "non", "non"],
                   ['Variability', 'very high', "±30 %", "±15 %", "±10 %"],
                   ['Detergents', 'problematic', 'interfere', 'interfere', "compatibles"],
                   ['Reducing agents', "sans effet", "compatibles", 'interfere', 'interfere'],
                   ['Nucleic acids', 'interfere', "peu", "peu", "peu"],
                   ["Usage type", 'pure protein', "criblage rapide", "historique", "lysats complexes"]], 13)

    d.figure_slide('Calibration: regression, residuals, LOD and LOQ', "Section 5.5 — figure 4",
                   "fig04_etalonnage",
                   'Figure 4 — BSA calibration line, residual analysis and limits',
                   ["Cinq points minimum encadrant l'inconnu",
                    'Three INDEPENDENT replicates per point',
                    "R² ≥ 0,995 attendu",
                    'Randomly distributed residuals = valid model',
                    "LD = 3,3 × s(y/x) / pente",
                    "LQ = 10 × s(y/x) / pente",
                    "Extrapolation hors gamme : PROSCRITE"])

    d.reflexion_slide(
        'You must assay a lysate containing 1% Triton X-100 and 5 mM DTT. Which method, and why do the three classical methods fail as they stand?',
        ['What effect does Triton have on Coomassie?',
         'What does DTT do to Cu²⁺?',
         'Can the interferents be removed before the assay?',
         'How should the standard series be prepared?'],
        ['Bradford: Triton binds Coomassie → spurious colour (but tolerates DTT).',
         'BCA: tolerates Triton up to 5% but DTT directly reduces Cu²⁺ → major false positive.',
         'Lowry: suffers from both interferences.',
         'Solutions: a "reducing agent compatible" BCA kit; or 10% TCA precipitation, resuspension in 0.1 M NaOH then BCA — the most robust option; or a 1/20 dilution if the protein remains measurable. In every case: standards prepared in the exact buffer (matrix matching) and a protein-free matrix blank.'])

    d.recap_slide('Recap — Part 2',
                  [('NUCLEIC ACIDS', ['A₂₆₀ quantifies · ratios qualify · A₃₂₀ controls',
                                          "F = 50 (dsDNA), 33 (ssDNA), 40 (ARN)",
                                          'A₂₆₀/A₂₈₀ ≈ 1.8 (DNA) and 2.0 (RNA)',
                                          "A₂₆₀/A₂₃₀ = 2,0–2,2"]),
                   ('PROTEINS', ['A₂₈₀: non-destructive, ε from Edelhoch',
                                  'Bradford: fast, ±30%, no detergents',
                                  'Lowry: historical, highly prone to interference',
                                  "BCA : lysats complexes, ±10 %"]),
                   ("BONNES PRATIQUES", ['Standard series in the sample buffer',
                                         'Independent triplicates',
                                         'R² ≥ 0.995, random residuals',
                                         'Always state both method AND standard'])],
                  formule='"0.84 mg/mL, BCA, BSA standard" — values are not transferable from one method to another')

    # ====================================================== PARTIE 3
    d.section_slide("PART 3 — CHAPTERS 6 AND 7",
                    'Spectrofluorimetry and FRET',
                    ["Jablonski diagram and Kasha's rule",
                     'Stokes shift and quantum yield',
                     'Instrumentation in orthogonal geometry',
                     'Quenching and the inner filter effect',
                     'Fluorescent labels and Förster resonance energy transfer'])

    d.figure_slide('Jablonski diagram', "Section 6.1 — figure 7",
                   "fig07_jablonski",
                   'Figure 7 — Jablonski diagram and Stokes shift')

    d.equation_slide('Quantum yield and intensity', "Section 6.2",
                     ["Φ_F = k_r / (k_r + k_nr)        τ = 1 / (k_r + k_nr)",
                      "F ≈ 2,303 · k · Φ_F · I₀ · ε · ℓ · c      si A < 0,05"],
                     ['Φ_F: number of photons emitted relative to the number absorbed',
                      'τ: excited-state lifetime, of the order of a nanosecond',
                      'The proportionality F ∝ c holds only for A < 0.05',
                      'Beyond: primary then secondary inner filter effect → curvature then decline'],
                     note='A drop in fluorescence as concentration increases signals an inner filter effect: DILUTE and verify proportionality')

    d.twocol_slide('Two fundamental rules', "Section 6.1",
                   ['Emission ALWAYS originates from the lowest vibrational level of S₁',
                    'Whatever excitation wavelength is chosen',
                    'Consequence: the emission spectrum changes neither shape nor position when λ_ex is modified',
                    'Only its INTENSITY varies',
                    'Simple experimental check (Lab 3, step 1)'],
                   ['λ_em > λ_ex: emission is always red-shifted',
                    'Origin: energy lost by vibrational relaxation before emission',
                    "Δλ = λ_em − λ_ex, ou Δν̄ = 1/λ_ex − 1/λ_em en cm⁻¹",
                    'A large shift makes optical separation by filters easier',
                    "Exemples : DAPI 103 nm · FITC 24 nm · EtBr 87 nm"],
                   "KASHA'S RULE", "STOKES' RULE", LBLUE, NAVY, LAMBER, AMBER, 15)

    d.bullets_slide('The spectrofluorimeter', "Section 6.3 — architecture",
                    ['Key difference: detection at 90° to the excitation beam → measurement against a dark background',
                     'Sensitivity gain: 100 to 1 000 times that of absorption',
                     'Two independent monochromators: excitation and emission',
                     'High-intensity xenon source, photomultiplier detector (gain 10⁶)',
                     'Excitation spectrum: λ_em fixed, λ_ex scanned — superimposable on the absorption',
                     'Emission spectrum: λ_ex fixed, λ_em scanned — a near mirror image',
                     'A quartz cuvette with FOUR polished faces is mandatory',
                     'Adjustable slits, 2 to 10 nm: sensitivity / resolution trade-off'], 16.5)

    d.table_slide('Quenching mechanisms', "Section 6.4",
                  ['Mechanism', "Description", "Loi", "Exploitation"],
                  [["Dynamique (collisionnel)", 'collision with O₂, I⁻, acrylamide',
                    "F₀/F = 1 + K_SV[Q] ; τ₀/τ = F₀/F", 'solvent accessibility of a Trp'],
                   ["Statique", 'non-fluorescent ground-state complex',
                    'F₀/F = 1 + K_a[Q]; τ unchanged', "constante d'association"],
                   ["Photoblanchiment", 'irreversible photochemical destruction',
                    'exponential decay', 'to be minimized: shutter, low power'],
                   ["FRET", 'non-radiative transfer to an acceptor', "E = R₀⁶/(R₀⁶+r⁶)",
                    'distance measurement'],
                   ["Filtre interne", 'optical attenuation by the sample',
                    "F_corr = F × 10^((A_ex+A_em)/2)", "diluer ou corriger"]], 13)

    d.figure_slide("Common fluorescent labels", "Section 6.5 — figure 8",
                   "fig08_fluorophores",
                   'Figure 8 — Spectra and characteristics of common fluorophores')

    d.bullets_slide('Choosing a fluorophore', 'Section 6.5 — five ranked criteria',
                    ['Compatibility of λ_ex with the available sources (488 nm laser, LED, xenon lamp)',
                     'Brightness = ε × Φ_F: it is the product that counts, not Φ_F alone',
                     'Photostability: Alexa Fluor 488 advantageously replaces FITC',
                     'A Stokes shift large enough to separate excitation and emission optically',
                     'Biological compatibility: permeability, cytotoxicity, pH sensitivity',
                     '  DAPI not cell-permeant ↔ Hoechst 33342 permeant (live cells)',
                     '  SYBR Green I: 25 times brighter than ethidium bromide',
                     '  GFP: autocatalytic chromophore, genetically encoded labelling'], 16.5,
                    banner='Ethidium bromide, strongly mutagenic, is now banned by most health and safety committees', bcolor=("red",))

    d.figure_slide('FRET: Förster theory', "Section 7 — figure 9",
                   "fig09_fret",
                   'Figure 9 — Principle, r⁻⁶ law and donor/acceptor pairs')

    d.equation_slide('FRET formalism', "Section 7.2",
                     ["E = R₀⁶ / (R₀⁶ + r⁶)",
                      "R₀⁶ = 8,79 × 10⁻⁵ × κ² · n⁻⁴ · Φ_D · J(λ)",
                      "E = 1 − F_DA/F_D = 1 − τ_DA/τ_D"],
                     ['R₀ (Förster radius): the distance at which E = 50%, typically 2 to 9 nm',
                      'κ²: orientation factor, from 0 to 4; equals 2/3 in the fast isotropic regime',
                      'J(λ): overlap integral of the donor/acceptor spectra',
                      'r⁻⁶ dependence: a 50% increase in distance divides E by more than ten'],
                     note='The "molecular nanometre ruler" — useful window 2 to 10 nm')

    d.bullets_slide('The four conditions for FRET', "Section 7.1",
                    ['Spectral overlap: the donor emission must overlap the acceptor absorption — quantified by J(λ)',
                     'Proximity: r < 10 nm, typically 2 to 8 nm',
                     'Orientation: the transition dipoles must not be perpendicular (κ² ≠ 0)',
                     'Sufficient donor quantum yield and compatible lifetime',
                     'NON-RADIATIVE transfer: no photon is emitted and then re-absorbed',
                     'Mechanism: dipole–dipole coupling between the excited donor and the acceptor'], 17,
                    banner='A FRET signal proves proximity < 10 nm, NOT necessarily a direct interaction: two proteins can belong to the same complex without touching', bcolor=("red",))

    d.table_slide('How is FRET measured?', 'Section 7.3 — experimental approaches',
                  ['Method', "Principe", "Avantage", "Limite"],
                  [['Emission ratio', "I_accepteur / I_donneur", 'simple, real time, live cells',
                    'three bleed-through corrections'],
                   ["Photoblanchiment accepteur", 'recovery of donor emission',
                    'robust, few controls', "destructif, point final"],
                   ["FLIM-FRET", 'lifetime τ_D with/without acceptor',
                    'independent of concentrations', 'expensive instrumentation'],
                   ["smFRET", 'TIRF on single molecules', 'reveals subpopulations',
                    'demanding preparation'],
                   ["TR-FRET / HTRF®", 'lanthanide donor, time-gated readout',
                    'eliminates autofluorescence, HTS', 'expensive reagents']], 13)

    d.bullets_slide('Applications of FRET', 'Section 7.4 — biochemistry and genetics',
                    ['Protein–protein interactions in cellulo: CFP/YFP or EGFP/mCherry fusions',
                     'Conformational biosensors: calcium cameleons, kinase activity reporters',
                     'TaqMan qPCR: FAM (donor) / BHQ-1 (quencher) probe hydrolysed by Taq',
                     'Molecular beacons: hairpin holding fluorophore and quencher < 2 nm apart',
                     'Homogeneous TR-FRET assays: wash-free, 384- or 1 536-well format',
                     'Essential controls: donor alone · acceptor alone · D–A fusion (positive) · non-interacting pair (negative) · D/A titration'], 16.5)

    d.reflexion_slide(
        'τ_D = 2.60 ns and τ_DA = 1.45 ns for a CFP/YFP pair (R₀ = 4.9 nm). What distance separates the two fluorophores?',
        ['Which formula relates E to the lifetimes?',
         "Comment inverser E = R₀⁶/(R₀⁶ + r⁶) ?",
         'Why is lifetime measurement more reliable than intensity measurement?'],
        ["E = 1 − τ_DA/τ_D = 1 − 1,45/2,60 = 0,442, soit 44,2 %.",
         "r = R₀ × ((1−E)/E)^(1/6) = 4,9 × (0,558/0,442)^(1/6) = 4,9 × 1,0397 = 5,09 nm.",
         'Lifetime measurement (FLIM) is independent of local concentrations, sample thickness and spectral bleed-through: it is the reference method.',
         'At 10 nm, E would be only 1.4% — within the noise: hence the commonly accepted limit.'])

    d.recap_slide('Recap — Part 3',
                  [("FLUORESCENCE", ["Jablonski : absorption 10⁻¹⁵ s, fluorescence 10⁻⁹ s",
                                     'Kasha: emission from S₁ v=0',
                                     "Stokes : λ_em > λ_ex",
                                     "Φ_F = k_r/(k_r+k_nr) ; F ∝ c si A < 0,05"]),
                   ('INSTRUMENT AND PITFALLS', ['Detection at 90° → dark background → ×100 to ×1000',
                                             "Cuve quartz 4 faces polies",
                                             'Inner filter effect beyond A = 0.05',
                                             "Quenching, photoblanchiment, O₂ dissous"]),
                   ("FRET", ['E = R₀⁶/(R₀⁶+r⁶), 2–10 nm window',
                             "R₀ : E = 50 %, typiquement 2–9 nm",
                             "4 conditions : J(λ), r, κ², Φ_D",
                             'Controls: D alone, A alone, fusion, negative pair'])],
                  formule="E = R₀⁶ / (R₀⁶ + r⁶)     ·     E = 1 − τ_DA / τ_D")

    # ====================================================== PARTIE 4
    d.section_slide("PART 4 — CHAPTERS 8 AND 9",
                    'Circular dichroism, SPR and methodological choice',
                    ['Principle of circular dichroism and molar ellipticity',
                     'α-helix, β-sheet and random coil signatures',
                     'Determination of the Tm and thermodynamics of unfolding',
                     'Surface plasmon resonance: kon, koff, KD',
                     'Decision tree and instrumental outlook'])

    d.equation_slide('Circular dichroism: quantities', "Section 8.1",
                     ["ΔA = A_G − A_D = Δε · ℓ · c        θ (mdeg) = 32 982 × ΔA",
                      '[θ]_MRW = θ × MRW / (10 × ℓ × c)      with MRW ≈ 110 g·mol⁻¹'],
                     ['Linearly polarized light decomposes into left- and right-handed circular components',
                      'A chromophore in a chiral environment absorbs them differently',
                      'Chromophore probed in the far UV: the peptide bond (n→π* 220 nm, π→π* 190 nm)',
                      'Excitonic coupling of the ordered peptide bonds creates the signature'],
                     note='MRW = M/(n_residues − 1), i.e. about 110 g·mol⁻¹ for an average protein')

    d.figure_slide('Structural signatures and Tm', 'Sections 8.2 and 8.3 — figure 10',
                   "fig10_cd",
                   'Figure 10 — CD signatures, melting curve and operating conditions')

    d.table_slide('Circular dichroism signatures', "Section 8.2 — far UV",
                  ["Structure", "Minima", "Maximum", 'Characteristic [θ]'],
                  [['α-helix', '208 and 222 nm (doublet)', "191–193 nm",
                    '≈ −33 000 at both minima; +62 000 at 192 nm'],
                   ['Antiparallel β-sheet', "216–218 nm", "195–198 nm",
                    '≈ −18 000 at 218 nm; +32 000 at 195 nm'],
                   ["Coude β", "220–230 nm (faible)", "200–205 nm", "variable, faible amplitude"],
                   ["Pelote statistique", "195–200 nm", '220 nm (very weak)', '≈ −38 000 at 197 nm'],
                   ["Polyproline II", "206 nm", "226 nm (faible)", '≈ −20 000 at 206 nm']], 14,
                  note='Quick indicator: [θ]₂₂₂/[θ]₂₀₈ ≈ 1.0 → coiled coil; < 0.9 → isolated helices. % helix ≈ ([θ]₂₂₂ / −33 000) × 100')

    d.equation_slide('Determination of the Tm', "Section 8.3 — thermodynamics",
                     ["f_U = ([θ]_obs − [θ]_N) / ([θ]_U − [θ]_N)",
                      "K = f_U / (1 − f_U)        ΔG° = −RT · ln K",
                      "Au Tm : f_U = 0,5 · K = 1 · ΔG° = 0"],
                     ['[θ]₂₂₂ followed from 20 to 95 °C, 1 °C/min ramp, sealed 1 mm cuvette',
                      'Normalization between the native and unfolded baselines',
                      "Fit of a two-state sigmoid, then van 't Hoff analysis for ΔH_vH",
                      'Applications: protein engineering, thermal shift, biopharmaceutical formulation'],
                     note='Always check REVERSIBILITY with a cooling cycle: aggregation invalidates the thermodynamic treatment')

    d.bullets_slide('Circular dichroism: operational pitfalls', "Section 8.4",
                    ['Buffers to AVOID: Tris, concentrated HEPES, DTT, imidazole, Cl⁻ > 50 mM, detergents',
                     'Reference buffer: 5 to 20 mM sodium phosphate; use NaF rather than NaCl',
                     'Photomultiplier voltage (HT) < 600 V across the whole range — above that, the data are unusable',
                     'Nitrogen purge at 3 to 5 L/min for 20 min before switching on the lamp',
                     'Concentration 0.1–0.5 mg/mL in the far UV, 0.1 to 1 mm cuvette',
                     '3 to 5 accumulations, 1 nm step, 20 to 50 nm/min',
                     'Deconvolution: CDSSTR, SELCON3 or CONTIN/LL (DichroWeb server)'], 16.5,
                    banner='CD gives an overall secondary-structure composition, NEVER an atomic-resolution structure', bcolor=("red",))

    d.figure_slide('SPR: setup and sensorgram', "Section 9.1 — figure 11",
                   "fig11_spr",
                   'Figure 11 — Kretschmann configuration and kinetic titration')

    d.equation_slide('1:1 Langmuir kinetic model', "Section 9.2",
                     ["Association : R(t) = R_eq · (1 − e^(−(k_on·C + k_off)·t))",
                      "Dissociation : R(t) = R₀ · e^(−k_off·(t − t₀))",
                      "K_D = k_off / k_on        t₁/₂ = ln 2 / k_off"],
                     ['1 RU ≈ 10⁻⁶ refractive index unit ≈ 1 pg·mm⁻² of bound material',
                      'Theoretical R_max = (M_analyte/M_ligand) × R_ligand × stoichiometry',
                      'Global analysis: simultaneous fitting of all concentrations',
                      'Quality: χ² < 10% of R_max and residuals without systematic structure'],
                     note='Aim for R_max < 100 RU to avoid mass transport limitation')

    d.table_slide('Kinetic orders of magnitude', 'Section 9.2 — biological benchmarks',
                  ['System', "k_on (M⁻¹s⁻¹)", "k_off (s⁻¹)", "K_D"],
                  [['Antibody–antigen (high affinity)', "10⁵–10⁶", "10⁻⁴–10⁻⁵", "0,1–10 nM"],
                   ['IgM antibody (low affinity)', "10⁴–10⁵", "10⁻²", "0,1–1 µM"],
                   ['Transcription factor–DNA', "10⁶–10⁸", "10⁻³–10⁻¹", "1 pM–10 nM"],
                   ["Biotine-streptavidine", "10⁷", "10⁻⁶", "≈ 10⁻¹⁴ M"],
                   ['Enzyme–competitive inhibitor', "10⁵–10⁷", "10⁻³–1", "nM–µM"],
                   ['Transient protein–protein', "10⁵", "10⁻¹–1", "µM"]], 14,
                  note='Three classic artefacts: bulk shift · mass transport limitation · avidity of a multivalent analyte')

    d.figure_slide('Decision tree: analyte → technique', "Section 9.3 — figure 12",
                   "fig12_arbre",
                   'Figure 12 — From the analytical problem to the spectral technique')

    d.figure_slide('Critical synthesis of the methods', "Section 9.3 — figure 13",
                   "fig13_synthese",
                   'Figure 13 — Comparative profile and operational summary table')

    d.bullets_slide("Instrumental outlook", "Section 9.4",
                    ['Cuvette-free micro-volume: 0.5 to 2 µL, paths 0.03 to 1 mm, five decades without dilution',
                     'Multimode readers: absorbance, fluorescence, luminescence, polarization, TR-FRET, 96- to 1 536-well format',
                     'UHPLC-DAD: sub-2 µm columns, 1 000 to 1 500 bar, spectra at 100 Hz, peak purity',
                     'Orbitrap: R > 240 000, accuracy < 2 ppm — proteomics',
                     'HR-ICP-MS: trace metals at sub-ppt, resolution of polyatomic interferences',
                     'BLI (Octet®): alternative to SPR without microfluidics, plate format',
                     'Nano-DSF and MST: stability and affinities on a few microlitres'], 16.5,
                    banner='These techniques do not replace spectrophotometry: they complement it. A₂₆₀ remains the first-line check before any sequencing.',
                    bcolor=("green",))

    d.reflexion_slide(
        'A sensorgram shows near-zero dissociation and impossible regeneration. Three hypotheses and their solutions?',
        ['What is k_off if the trace stays flat for 240 s?',
         'Does a bivalent analyte behave like a monovalent one?',
         'How can non-specific binding to the matrix be tested?'],
        ['Genuinely very high affinity (k_off < 10⁻⁵ s⁻¹, t₁/₂ > 19 h): switch to equilibrium titration to estimate K_D.',
         'AVIDITY artefact: a multivalent analyte bound to several ligands. Solutions: reverse the orientation, use a monovalent Fab, reduce the density (R_max < 50 RU).',
         'NON-SPECIFIC binding: add 0.05% P20, increase the ionic strength, block with ethanolamine, subtract the reference channel.',
         'Regeneration: test stepwise with glycine pH 2.5 → 2.0 → 1.5, NaOH 10–50 mM, NaCl 1–2 M, checking that > 90% of the capacity is retained. Otherwise: single-cycle kinetics.'])

    d.recap_slide('Recap — Part 4',
                  [("DICHROÏSME CIRCULAIRE", ['α-helix: 208 and 222 nm, +192 nm',
                                              "Feuillet β : 217–218 nm",
                                              "Pelote : 197 nm",
                                              "Tm : f_U = 0,5, K = 1, ΔG° = 0",
                                              "Tampon phosphate, HT < 600 V"]),
                   ("SPR", ["1 RU ≈ 1 pg·mm⁻²",
                            "K_D = k_off/k_on",
                            "t₁/₂ = ln2/k_off",
                            "R_max < 100 RU",
                            'Double referencing is mandatory']),
                   ('METHODOLOGICAL CHOICE', ['Nature of the analyte?',
                                             'Quantity sought?',
                                             'Matrix and interferents?',
                                             "Exactitude requise ?",
                                             'Orthogonal methods = reliability'])],
                  formule='No technique is universal — the professional chooses, justifies and documents')

    # ====================================================== TD / TP
    d.section_slide('TUTORIALS AND LABORATORY WORK',
                    "Mise en application — 18 heures",
                    ['Tutorials: 10 synthesis questions (20 pts)',
                     'Tutorials: 10 worked calculation exercises (40 pts)',
                     'Tutorials: 20 MCQ items with justification (20 pts)',
                     'Lab 1: Beer–Lambert and the Bradford assay',
                     'Lab 2: quantification and quality of a genomic DNA',
                     'Lab 3: spectrofluorimetry, SYBR Green I and FRET'])

    d.table_slide('Tutorial marking scheme', 'Distribution of the 80 points',
                  ["Part", 'Count', "Total", 'Criteria'],
                  [[a, c, dd, e] for a, c, dd, e in [
                      ('Synthesis questions', "10 × 2 pts", "20 pts",
                       'accuracy 50% · argumentation 30% · SI units 20%'),
                      ('Calculation exercises', "10 × 4 pts", "40 pts",
                       'formula 1 · application 1.5 · significant figures 0.5 · interpretation 1'),
                      ("QCM", "20 × 1 pt (−0,25 si faux)", "20 pts", 'automated marking'),
                      ("Total", "—", "80 pts → /20", '20% of the module mark')]], 14,
                  note='MCQ: 30 minutes, i.e. 90 seconds per question. Floor mark set at 0.')

    for tp in TP:
        d.twocol_slide(f"TP {tp['num']} — {tp['titre'][:58]}",
                       ' · 5 pairs',
                       tp["objectifs"],
                       [f"{e.split('—')[0].strip()} : {e.split('—')[1].split('(')[0].strip()}"
                        for e, _ in tp["protocole"]],
                       'LEARNING OBJECTIVES', 'SESSION OUTLINE',
                       LBLUE, NAVY, LAMBER, AMBER, 15)

    # QCM d'auto-evaluation (8 items projetes)
    for k in (0, 1, 3, 6, 9, 12, 14, 17):
        q, props, ok, just = QCM[k]
        d.qcm_slide(k + 1, q, props, ok, just)

    # ------------------------------------------------------------ CLOTURE
    d.recap_slide('Overall summary of module 3',
                  [('MUST BE MASTERED',
                    ['A = ε·ℓ·c and the range 0.2 < A < 0.8',
                     'Factors 50 / 33 / 40 and the two ratios',
                     'Choosing between A₂₈₀, Bradford, Lowry and BCA',
                     'E = R₀⁶/(R₀⁶+r⁶) and the 2–10 nm window',
                     'CD signatures at 208/222 and 218 nm',
                     "K_D = k_off/k_on"]),
                   ('PROFESSIONAL REFLEXES',
                    ['Matrix blank identical to the sample',
                     'Dilute to get back into the range',
                     'Range bracketing the unknown, independent triplicates',
                     'Check A₃₂₀ and the cleanliness of the cuvettes',
                     'State both method AND standard in every result',
                     'Confirm with an orthogonal method']),
                   ("FURTHER READING",
                    ["Skoog, Holler & Crouch (2018)",
                     "Wilson & Walker (2018)",
                     "Lakowicz (2006) — fluorescence",
                     "Greenfield (2006) — CD",
                     'Pace et al. (1995) — ε of proteins',
                     'Bradford (1976), Smith et al. (1985)'])],
                  formule='To measure is to compare — and any measurement without an uncertainty is not a result')

    s = d._new(NAVY)
    d._textbox(s, MARGIN, 6.0, CONTENT_W, 3.0, ["END OF MODULE 3"], 40, "fin",
               PP_ALIGN.CENTER, WHITE, bullet=False)
    d._textbox(s, MARGIN, 9.2, CONTENT_W, 2.0, ['Molecular spectrophotometry'], 24, "fin2",
               PP_ALIGN.CENTER, RGBColor(0xFF, 0xD5, 0x4F), bullet=False)
    d._textbox(s, MARGIN, 11.8, CONTENT_W, 3.6,
               ['Next step: tutorial handbook and preparation for Lab 1',
                'Documents available on the teaching server:',
                'course handbook · tutorial handbook with answers · laboratory manual · interactive HTML version'],
               16, "fin3", PP_ALIGN.CENTER, RGBColor(0xCF, 0xE2, 0xF3), bullet=False)
    d._footer(s, 'End of presentation')

    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "M3_Slides_Spectrophotometry.pptx")
    d.save(out)
    print('  Overlap check…')
    check_overlaps()
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description='Generation of the Module 3 PPTX slide deck')
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "output"))
    a = ap.parse_args()
    print('[Module 3] Generating the PowerPoint slide deck')
    build(os.path.abspath(a.outdir))
    print('[Module 3] Slide deck completed.')
