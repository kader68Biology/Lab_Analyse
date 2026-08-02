#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'\n=============================================================================\n MODULE 3 — MOLECULAR SPECTROPHOTOMETRY  (L3 Laboratory Techniques)\n Script 2/4 : .DOCX HANDBOOK GENERATOR (Course, Tutorials, Lab manual)\n-----------------------------------------------------------------------------\n Required charter :\n   * A4, 2.5 cm margins, Times New Roman 12 pt, 1.5 line spacing\n   * Title 14 pt bold centred / Module 13 pt bold uppercase /\n     Section 13 pt bold / Subsection 12 pt bold italic\n   * Tables with thin borders, #003366 headers with white text\n   * Callouts : Key points (#E8F4FD), Protocols (#FFF8E1),\n                Take-home message (#E8F5E9), Caution (#FDECEA)\n Outputs :\n   M3_Course_Spectrophotometry.docx\n   M3_Tutorials_Spectrophotometry.docx\n   M3_LabManual_Spectrophotometry.docx\n Usage : python3 docx_module3.py [--outdir ../output]\n=============================================================================\n'
from __future__ import annotations

import argparse
import os
import sys

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_module3 import (BAREME_QCM, BAREME_TD, BIBLIO, COURS, GLOSSAIRE,  # noqa: E402
                             GRILLE_TP, META, PROGRESSION, QCM, TD_EXOS,
                             TD_SYNTHESE, TP)

# ---------------------------------------------------------------------------
# CONSTANTES DE CHARTE
# ---------------------------------------------------------------------------
FONT = "Times New Roman"
NAVY = "003366"
C_CLE = "E8F4FD"      # Points cles      — bleu
C_PROT = "FFF8E1"     # Protocoles       — jaune
C_RET = "E8F5E9"      # A retenir        — vert
C_ATT = "FDECEA"      # Attention        — rouge clair
C_ALT = "F5F9FC"      # ligne alternee des tableaux

HERE = os.path.dirname(os.path.abspath(__file__))
FIGDIR = os.path.abspath(os.path.join(HERE, "..", "figures"))

FIG_CAPTIONS = {
    "fig01_spectre_em": 'Electromagnetic spectrum, electronic transitions and biological chromophores.',
    "fig02_architecture": 'Instrument architecture of a UV–visible spectrophotometer: single-beam and double-beam layouts.',
    "fig03_beer_lambert": 'Beer–Lambert law: attenuation of the beam, linear range and photometric error.',
    "fig04_etalonnage": 'External calibration: linear regression, residual analysis, limits of detection and quantification.',
    "fig05_adn": 'Nucleic acid quantification: UV spectra and ratio interpretation chart.',
    "fig06_proteines": 'Protein quantification: comparison of A₂₈₀, Bradford, Lowry and BCA.',
    "fig07_jablonski": 'Jablonski diagram and Stokes shift.',
    "fig08_fluorophores": 'Common fluorescent labels in biochemistry and genetics.',
    "fig09_fret": 'FRET: Förster theory and applications to protein–protein interactions.',
    "fig10_cd": 'Circular dichroism: structural signatures and thermal stability.',
    "fig11_spr": 'Surface plasmon resonance: setup and kinetic analysis.',
    "fig12_arbre": 'Decision tree: from the analytical problem to the spectral technique.',
    "fig13_synthese": 'Critical synthesis of molecular spectral methods.',
}


# ===========================================================================
# HELPERS BAS NIVEAU
# ===========================================================================
def _shade(el, color: str) -> None:
    'Applies a background shading to a paragraph or a cell.'
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:color"), "auto")
    sh.set(qn("w:fill"), color)
    el.append(sh)


def _borders(el, color: str = "BFBFBF", sz: int = 4,
             sides=("top", "left", "bottom", "right")) -> None:
    pbd = OxmlElement("w:pBdr")
    for s in sides:
        b = OxmlElement(f"w:{s}")
        b.set(qn("w:val"), "single")
        b.set(qn("w:sz"), str(sz))
        b.set(qn("w:space"), "6")
        b.set(qn("w:color"), color)
        pbd.append(b)
    el.append(pbd)


def _table_borders(table, color: str = "9AA5B1", sz: int = 4) -> None:
    tbl = table._tbl
    pr = tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for s in ("top", "left", "bottom", "right", "insideH", "insideV"):
        b = OxmlElement(f"w:{s}")
        b.set(qn("w:val"), "single")
        b.set(qn("w:sz"), str(sz))
        b.set(qn("w:space"), "0")
        b.set(qn("w:color"), color)
        borders.append(b)
    pr.append(borders)


def _keep_with_next(p) -> None:
    kn = OxmlElement("w:keepNext")
    p._p.get_or_add_pPr().append(kn)


def _repeat_header(row) -> None:
    tr = row._tr
    trPr = tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trPr.append(el)


# ===========================================================================
# CLASSE DE CONSTRUCTION
# ===========================================================================
class PolyBuilder:
    'Builds an A4 document conforming to the module charter.'

    def __init__(self, titre_doc: str, sous_titre: str):
        self.doc = Document()
        self.titre_doc = titre_doc
        self._setup_page()
        self._setup_styles()
        self._header_footer()
        self.n_fig = 0
        self.n_tab = 0

    # ---------------------------------------------------------------- page
    def _setup_page(self):
        for s in self.doc.sections:
            s.page_width, s.page_height = Cm(21.0), Cm(29.7)
            s.left_margin = s.right_margin = Cm(2.5)
            s.top_margin = s.bottom_margin = Cm(2.5)
            s.header_distance = s.footer_distance = Cm(1.25)

    def _setup_styles(self):
        st = self.doc.styles["Normal"]
        st.font.name = FONT
        st.font.size = Pt(12)
        st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        pf = st.paragraph_format
        pf.line_spacing = 1.5
        pf.space_after = Pt(6)
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    def _header_footer(self):
        sec = self.doc.sections[0]
        h = sec.header.paragraphs[0]
        h.text = f"{META['parcours']} — {META['module']}"
        h.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in h.runs:
            r.font.size = Pt(9)
            r.font.name = FONT
            r.font.color.rgb = RGBColor(0x00, 0x33, 0x66)
        _borders(h._p.get_or_add_pPr(), NAVY, 4, ("bottom",))

        f = sec.footer.paragraphs[0]
        f.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = f.add_run(f"{self.titre_doc}   |   page ")
        r.font.size = Pt(9)
        r.font.name = FONT
        self._page_field(f)

    @staticmethod
    def _page_field(p):
        'Inserts a correctly formed Word { PAGE } field.'
        r1 = p.add_run()
        fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), "begin")
        r1._r.append(fc)
        r2 = p.add_run()
        it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = " PAGE "
        r2._r.append(it)
        r3 = p.add_run()
        fc2 = OxmlElement("w:fldChar"); fc2.set(qn("w:fldCharType"), "end")
        r3._r.append(fc2)
        for r in (r1, r2, r3):
            r.font.size = Pt(9)
            r.font.name = FONT

    # -------------------------------------------------------------- titres
    def titre_principal(self, txt: str):
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(10)
        r = p.add_run(txt)
        r.bold = True
        r.font.size = Pt(14)
        r.font.name = FONT
        r.font.color.rgb = RGBColor(0x00, 0x33, 0x66)
        return p

    def titre_module(self, txt: str):
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(10)
        _borders(p._p.get_or_add_pPr(), NAVY, 8, ("top", "bottom"))
        r = p.add_run(txt.upper())
        r.bold = True
        r.font.size = Pt(13)
        r.font.name = FONT
        r.font.color.rgb = RGBColor(0x00, 0x33, 0x66)
        return p

    def section(self, txt: str):
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(txt)
        r.bold = True
        r.font.size = Pt(13)
        r.font.name = FONT
        r.font.color.rgb = RGBColor(0x00, 0x33, 0x66)
        return p

    def sous_section(self, txt: str):
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(txt)
        r.bold = True
        r.italic = True
        r.font.size = Pt(12)
        r.font.name = FONT
        return p

    # --------------------------------------------------------------- corps
    def para(self, txt: str, italic: bool = False, size: int = 12,
             align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold: bool = False):
        p = self.doc.add_paragraph()
        p.alignment = align
        r = p.add_run(txt)
        r.italic = italic
        r.bold = bold
        r.font.size = Pt(size)
        r.font.name = FONT
        return p

    def equation(self, txt: str):
        'Centred equation block, monospace-like, on a neutral background.'
        for line in txt.split("\n"):
            p = self.doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.15
            r = p.add_run(line.strip())
            r.italic = True
            r.bold = True
            r.font.size = Pt(12)
            r.font.name = "Cambria Math"
            r.font.color.rgb = RGBColor(0x00, 0x33, 0x66)
        return p

    def puces(self, items, numerote: bool = False):
        for i, it in enumerate(items, 1):
            p = self.doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.8)
            p.paragraph_format.first_line_indent = Cm(-0.4)
            p.paragraph_format.space_after = Pt(4)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            pref = f"{i}. " if numerote else "• "
            r = p.add_run(pref)
            r.bold = True
            r.font.size = Pt(12)
            r.font.name = FONT
            r2 = p.add_run(it)
            r2.font.size = Pt(12)
            r2.font.name = FONT

    def encadre(self, kind: str, texte: str, titre: str | None = None):
        """kind ∈ {cle, protocole, retenir, attention}"""
        conf = {
            "cle":       (C_CLE, "1F4E79", 'KEY POINTS'),
            "protocole": (C_PROT, "8D6E00", "PROTOCOLE"),
            "retenir":   (C_RET, "1B5E20", 'TAKE-HOME MESSAGE'),
            "attention": (C_ATT, "B71C1C", "CAUTION"),
        }[kind]
        fill, border, deftitle = conf
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        _table_borders(tbl, border, 8)
        cell = tbl.cell(0, 0)
        _shade(cell._tc.get_or_add_tcPr(), fill)
        cell.paragraphs[0].text = ""

        p1 = cell.paragraphs[0]
        p1.paragraph_format.space_after = Pt(3)
        p1.paragraph_format.line_spacing = 1.15
        r = p1.add_run(titre or deftitle)
        r.bold = True
        r.font.size = Pt(11)
        r.font.name = FONT
        r.font.color.rgb = RGBColor.from_string(border)

        p2 = cell.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p2.paragraph_format.line_spacing = 1.3
        p2.paragraph_format.space_after = Pt(2)
        r2 = p2.add_run(texte)
        r2.font.size = Pt(11)
        r2.font.name = FONT
        self.doc.add_paragraph().paragraph_format.space_after = Pt(2)
        return tbl

    def tableau(self, titre: str, entetes, lignes, widths=None, fontsize: float = 10):
        self.n_tab += 1
        cap = self.doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.LEFT
        cap.paragraph_format.space_before = Pt(8)
        cap.paragraph_format.space_after = Pt(3)
        cap.paragraph_format.keep_with_next = True
        r = cap.add_run(titre)
        r.bold = True
        r.font.size = Pt(10.5)
        r.font.name = FONT
        r.font.color.rgb = RGBColor(0x00, 0x33, 0x66)

        t = self.doc.add_table(rows=1, cols=len(entetes))
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        _table_borders(t)
        hdr = t.rows[0]
        _repeat_header(hdr)
        for i, h in enumerate(entetes):
            c = hdr.cells[i]
            _shade(c._tc.get_or_add_tcPr(), NAVY)
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.space_before = Pt(2)
            rr = p.add_run(h)
            rr.bold = True
            rr.font.size = Pt(fontsize)
            rr.font.name = FONT
            rr.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

        for k, ligne in enumerate(lignes):
            row = t.add_row()
            for i, val in enumerate(ligne):
                c = row.cells[i]
                if k % 2 == 1:
                    _shade(c._tc.get_or_add_tcPr(), C_ALT)
                p = c.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT if i else WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.line_spacing = 1.0
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.space_before = Pt(2)
                rr = p.add_run(str(val))
                rr.font.size = Pt(fontsize)
                rr.font.name = FONT
                if i == 0:
                    rr.bold = True
        if widths:
            for row in t.rows:
                for i, w in enumerate(widths):
                    row.cells[i].width = Cm(w)
        self.doc.add_paragraph().paragraph_format.space_after = Pt(2)
        return t

    def figure(self, key: str, width_cm: float = 15.5):
        path = os.path.join(FIGDIR, f"{key}.png")
        if not os.path.exists(path):
            self.para('.png — run figures_module3.py]', italic=True)
            return
        self.n_fig += 1
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
        p.add_run().add_picture(path, width=Cm(width_cm))
        cap = self.doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.paragraph_format.space_after = Pt(10)
        cap.paragraph_format.line_spacing = 1.15
        r = cap.add_run(f"Figure {self.n_fig} — {FIG_CAPTIONS.get(key, '')}")
        r.italic = True
        r.font.size = Pt(10)
        r.font.name = FONT

    def saut_page(self):
        self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def page_garde(self, titre: str, sous_titre: str, mention: str):
        self.doc.add_paragraph().paragraph_format.space_after = Pt(60)
        self.para(META["etablissement"], align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=13)
        self.para(META["parcours"], align=WD_ALIGN_PARAGRAPH.CENTER, size=12)
        self.para(META["semestre"], align=WD_ALIGN_PARAGRAPH.CENTER, italic=True, size=11)
        self.doc.add_paragraph().paragraph_format.space_after = Pt(40)
        self.titre_module(META["module"])
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(titre)
        r.bold = True
        r.font.size = Pt(14)
        r.font.name = FONT
        self.para(sous_titre, align=WD_ALIGN_PARAGRAPH.CENTER, italic=True)
        self.doc.add_paragraph().paragraph_format.space_after = Pt(30)
        self.para(META["volume"], align=WD_ALIGN_PARAGRAPH.CENTER, bold=True)
        self.doc.add_paragraph().paragraph_format.space_after = Pt(40)
        self.encadre("cle", mention, 'ABOUT THIS DOCUMENT')
        self.doc.add_paragraph().paragraph_format.space_after = Pt(30)
        self.para('Teaching document — reproduction permitted for educational purposes.',
                  align=WD_ALIGN_PARAGRAPH.CENTER, italic=True, size=10)
        self.saut_page()

    def save(self, path: str):
        self.doc.save(path)
        print(f"  [OK] {os.path.basename(path)}")


# ===========================================================================
# DOCUMENT 1 — COURS MAGISTRAL
# ===========================================================================
def build_cours(outdir: str) -> str:
    b = PolyBuilder("Lecture course", 'Molecular spectrophotometry')
    b.page_garde(
        'LECTURE COURSE HANDBOOK',
        'UV–visible absorption · Fluorescence · FRET · Circular dichroism · SPR',
        'This handbook covers the 12 hours of lectures of the module. It is structured into nine progressive chapters, illustrated by thirteen figure plates and nineteen summary tables. The coloured callouts mark key points (blue), protocols (yellow), items to memorize (green) and pitfalls to avoid (red). It is complemented by a tutorial handbook and a laboratory manual.')

    # --- objectifs
    b.section('Learning objectives of the module')
    b.para('On completion of this module, the student will be able to:')
    b.puces(META["objectifs"], numerote=True)
    b.sous_section('Target competencies')
    b.puces(META["competences"])
    b.sous_section('Prerequisites')
    b.para(META["prerequis"])
    b.encadre("cle", META["evaluation"], 'ASSESSMENT ARRANGEMENTS')

    b.section('Teaching schedule')
    b.tableau('Table 0.1 — Distribution of teaching hours for the module (30 h)',
              ['Session', "Contenu", "Support"],
              [[a, c, d] for a, c, d in PROGRESSION],
              widths=[4.0, 8.5, 3.5], fontsize=10)
    b.saut_page()

    # --- chapitres
    for num, titre, blocs in COURS:
        b.section(f"Chapter {num} — {titre}")
        for kind, payload in blocs:
            if kind == "h3":
                b.sous_section(payload)
            elif kind == "p":
                b.para(payload)
            elif kind == "eq":
                b.equation(payload)
            elif kind == "puces":
                b.puces(payload)
            elif kind == "num":
                b.puces(payload, numerote=True)
            elif kind == "cle":
                b.encadre("cle", payload)
            elif kind == "protocole":
                b.encadre("protocole", payload)
            elif kind == "retenir":
                b.encadre("retenir", payload)
            elif kind == "attention":
                b.encadre("attention", payload)
            elif kind == "fig":
                b.figure(payload)
            elif kind == "tab":
                t, h, l = payload
                nc = len(h)
                w = {3: [4.5, 6.0, 5.5], 4: [4.0, 4.0, 4.0, 4.0], 5: [3.2, 3.2, 3.2, 3.2, 3.2]}.get(
                    nc, [16.0 / nc] * nc)
                b.tableau(t, h, l, widths=w, fontsize=9.5 if nc >= 4 else 10)
        b.saut_page()

    # --- glossaire
    b.section('Glossary of technical terms')
    b.tableau('Final table — Module glossary', ["Term", 'Definition'],
              [[a, d] for a, d in GLOSSAIRE], widths=[4.5, 11.5], fontsize=10)
    b.saut_page()

    # --- bibliographie
    b.section("Bibliography")
    b.para('References cited and recommended, presented according to APA style (7th edition).', italic=True)
    for ref in BIBLIO:
        p = b.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.left_indent = Cm(1.0)
        p.paragraph_format.first_line_indent = Cm(-1.0)
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.line_spacing = 1.15
        r = p.add_run(ref)
        r.font.size = Pt(11)
        r.font.name = FONT

    out = os.path.join(outdir, "M3_Course_Spectrophotometry.docx")
    b.save(out)
    return out


# ===========================================================================
# DOCUMENT 2 — TRAVAUX DIRIGES
# ===========================================================================
def build_td(outdir: str) -> str:
    b = PolyBuilder('Tutorials', 'Molecular spectrophotometry')
    b.page_garde(
        'TUTORIAL HANDBOOK',
        '10 synthesis questions · 10 calculation exercises · 20 MCQ items',
        'This handbook covers the 9 hours of tutorials. It comprises three parts: synthesis questions calling on scientific reasoning, fully worked calculation exercises with the reasoning set out in detail, and a twenty-item multiple-choice questionnaire. The detailed marking scheme and the answer keys appear at the end of each part.')

    b.section('Overall marking scheme for the tutorial module')
    b.tableau('Table T.1 — Detailed marking scheme',
              ["Partie", 'Count', "Total", 'Marking criteria'],
              [[a, c, d, e] for a, c, d, e in BAREME_TD],
              widths=[4.0, 3.5, 2.0, 6.5], fontsize=9.5)
    b.encadre("cle", BAREME_QCM, 'MCQ MARKING SCHEME')
    b.saut_page()

    # ------------------------------------------------- Partie A : ENONCES
    b.titre_module('Part A — Synthesis questions (statements)')
    b.para('Each question is marked out of 2 points. Expected answer: 15 to 25 structured lines, using standardized vocabulary and SI units.', italic=True)
    for i, (q, _) in enumerate(TD_SYNTHESE, 1):
        b.sous_section(f"Question {i}")
        b.para(q)
    b.saut_page()

    # ------------------------------------------------- Partie B : ENONCES
    b.titre_module('Part B — Calculation exercises (statements)')
    b.para('Each exercise is marked out of 4 points. Every numerical value must be given with its unit and with a number of significant figures consistent with the data.', italic=True)
    for titre, enonce, _ in TD_EXOS:
        b.sous_section(titre)
        for line in enonce.split("\n"):
            b.para(line)
    b.saut_page()

    # ------------------------------------------------- Partie C : QCM
    b.titre_module('Part C — Multiple-choice questionnaire (20 items)')
    b.para('Exactly one option is correct per question. Tick the corresponding letter on the answer grid. Marking scheme: +1 / −0.25 / 0.', italic=True)
    letters = "ABCDE"
    for i, (q, props, _, _) in enumerate(QCM, 1):
        b.sous_section(f"QCM {i}")
        b.para(q)
        for j, pr in enumerate(props):
            p = b.doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1.0)
            p.paragraph_format.first_line_indent = Cm(-0.6)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.2
            r = p.add_run(f"{letters[j]}.  ")
            r.bold = True
            r.font.size = Pt(11)
            r.font.name = FONT
            r2 = p.add_run(pr)
            r2.font.size = Pt(11)
            r2.font.name = FONT
    b.saut_page()

    # grille de reponse
    b.section('Answer grid to be handed in')
    rows = []
    for start in (1, 11):
        rows.append([str(k) for k in range(start, start + 10)])
        rows.append([""] * 10)
    b.tableau('Table T.2 — Answer grid (one letter per box)',
              [f"Q{k}" for k in range(1, 11)],
              [[""] * 10, [str(k) for k in range(11, 21)], [""] * 10],
              widths=[1.6] * 10, fontsize=10)
    b.saut_page()

    # ------------------------------------------------- CORRECTIONS
    b.titre_module('Detailed answer key — Part A')
    for i, (q, rep) in enumerate(TD_SYNTHESE, 1):
        b.sous_section(' — worked answer (2 points)')
        b.para(q, italic=True)
        b.para(rep)
    b.saut_page()

    b.titre_module('Detailed answer key — Part B')
    b.para('Each worked answer sets out the symbolic formula, the annotated numerical application and the critical interpretation of the result.', italic=True)
    for titre, enonce, corr in TD_EXOS:
        b.sous_section(' — worked answer (4 points)')
        b.encadre("protocole", enonce.replace("\n", "  "), 'STATEMENT')
        for line in corr.split("\n"):
            if line.strip().startswith(("a)", "b)", "c)", "d)", "e)")):
                p = b.doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.space_after = Pt(3)
                r = p.add_run(line.strip()[:2] + " ")
                r.bold = True
                r.font.size = Pt(12)
                r.font.name = FONT
                r2 = p.add_run(line.strip()[3:])
                r2.font.size = Pt(12)
                r2.font.name = FONT
            elif "=" in line and len(line.strip()) < 110 and line.startswith("   "):
                b.equation(line)
            else:
                b.para(line)
    b.saut_page()

    b.titre_module('Answer key and justification — Part C (MCQ)')
    b.tableau('Table T.3 — Summary answer key for the MCQ',
              ["N°", 'Answer', "N°", 'Answer', "N°", 'Answer', "N°", 'Answer'],
              [[str(k), letters[QCM[k - 1][2]], str(k + 5), letters[QCM[k + 4][2]],
                str(k + 10), letters[QCM[k + 9][2]], str(k + 15), letters[QCM[k + 14][2]]]
               for k in range(1, 6)],
              widths=[1.4, 2.6] * 4, fontsize=10)
    b.para("")
    for i, (q, props, ok, just) in enumerate(QCM, 1):
        b.sous_section(' — answer ')
        b.para(q, italic=True)
        p = b.doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.6)
        r = p.add_run('Correct answer: ')
        r.bold = True
        r.font.size = Pt(11)
        r.font.name = FONT
        b.para(f"Justification : {just}")

    out = os.path.join(outdir, "M3_Tutorials_Spectrophotometry.docx")
    b.save(out)
    return out


# ===========================================================================
# DOCUMENT 3 — TRAVAUX PRATIQUES
# ===========================================================================
def build_tp(outdir: str) -> str:
    b = PolyBuilder("Travaux pratiques", 'Molecular spectrophotometry')
    b.page_garde(
        "LABORATORY MANUAL",
        '3 sessions of 3 hours — sized for 5 pairs (10 students)',
        'This handbook describes three 3-hour laboratory sessions. Each session states the learning objectives, the bench equipment and the reagents quantified for five pairs, the safety instructions, the step-by-step procedure, the expected results, the report questions and the logistical organization of the session. The common assessment grid appears at the end of the handbook.')

    b.section('General instructions and organization')
    b.puces([
        'Class: 10 students organized into 5 pairs, one bench station per pair.',
        'A closed cotton lab coat, tied-back hair, closed shoes and safety glasses are mandatory from the moment you enter the room.',
        'The laboratory notebook is filled in in real time, in indelible ink: date, operators, batch numbers, instrument serial numbers, observations and anomalies.',
        'Each pair must read the protocol in full before the session; a five-minute oral entry test conditions access to the bench.',
        'Waste is sorted according to the stream indicated in each laboratory session: nothing may be poured down the sink without the instructor’s approval.',
        'The report is submitted in IMRaD format within eight days; it must not exceed six pages excluding appendices.',
    ])
    b.encadre("attention", 'Carrying out any manipulation without having read the safety data sheet (SDS) of the products used is prohibited. The SDSs can be consulted in the room binder and on the teaching server.')
    b.saut_page()

    for tp in TP:
        b.titre_module(f"Lab {tp['num']} — {tp['titre']}")
        b.para('Duration: ',
               italic=True, align=WD_ALIGN_PARAGRAPH.CENTER)

        b.sous_section('1. Learning objectives')
        b.puces(tp["objectifs"], numerote=True)

        b.sous_section('2. Bench equipment')
        b.tableau(f"Table L{tp['num']}.1 — Equipment and allocation",
                  ['Equipment', 'Allocation'],
                  [[a, c] for a, c in tp["materiel_commun"]],
                  widths=[10.5, 5.5], fontsize=10)

        b.sous_section('3. Reagents and solutions')
        b.tableau(f"Table L{tp['num']}.2 — Reagents (quantities for 5 pairs)",
                  ['Reagent / solution', 'Per pair', 'Total to prepare'],
                  [[a, c, d] for a, c, d in tp["reactifs"]],
                  widths=[8.0, 4.0, 4.0], fontsize=9.5)

        b.sous_section('4. Health, safety and waste management')
        for s in tp["securite"]:
            b.encadre("attention", s)

        b.sous_section('5. Procedure')
        for etape, actions in tp["protocole"]:
            p = b.doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(3)
            r = p.add_run(etape)
            r.bold = True
            r.font.size = Pt(12)
            r.font.name = FONT
            r.font.color.rgb = RGBColor(0x8D, 0x6E, 0x00)
            b.encadre("protocole", "\n".join(f"{i}. {a}" for i, a in enumerate(actions, 1)),
                      'BENCH PROCEDURE')

        b.sous_section('6. Expected results and interpretation')
        b.puces(tp["resultats"])

        b.sous_section('7. Report questions')
        b.puces(tp["questions"], numerote=True)

        b.sous_section('8. Organization of the session for 5 pairs')
        b.encadre("cle", tp["organisation"], "LOGISTICS AND STATION ROTATION")
        b.saut_page()

    b.section('Assessment grid common to the three laboratory sessions')
    b.tableau('Table L.F — Marking grid (out of 20 points)',
              ['Criterion assessed', "Points"],
              [[a, c] for a, c in GRILLE_TP], widths=[12.5, 3.5], fontsize=10.5)
    b.encadre("retenir", 'The laboratory mark counts for 30% of the final module mark. A pair absent without justification from a session receives a mark of 0 for that session; a catch-up session is organized at the end of the semester for justified absences.')

    b.section('Laboratory notebook template')
    b.tableau('Table L.G — Standardized laboratory notebook header',
              ["Rubrique", 'Content to be entered'],
              [['Date and times', 'day, start and end time of the session'],
               ['Operators', 'names of both members of the pair, pair number'],
               ["Objectif", 'one sentence describing the purpose of the experiment'],
               ["Appareils", 'type, make, serial number, date of last calibration'],
               ['Reagents', 'name, supplier, batch number, expiry date, concentration'],
               ['Procedure', 'any deviations from the protocol, duly justified'],
               ['Raw data', 'unprocessed values, with units, in indelible ink'],
               ["Observations", "anomalies, aspects visuels, incidents"],
               ["Calculs", 'formulas stated then numerical application'],
               ["Conclusion", 'answer to the objective in two or three sentences'],
               ["Signature", 'of both operators and the instructor’s signature']],
              widths=[4.5, 11.5], fontsize=10)

    out = os.path.join(outdir, "M3_LabManual_Spectrophotometry.docx")
    b.save(out)
    return out


# ===========================================================================
if __name__ == "__main__":
    ap = argparse.ArgumentParser(description='Generation of the Module 3 DOCX handbooks')
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "output"))
    a = ap.parse_args()
    od = os.path.abspath(a.outdir)
    os.makedirs(od, exist_ok=True)
    print('[Module 3] Generating Word documents in ')
    build_cours(od)
    build_td(od)
    build_tp(od)
    print('[Module 3] Word documents completed.')
