#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 6 — TECHNIQUES D'ELECTROPHORESE  (L3 Techniques de laboratoire)
 Script 2/5 : GENERATEUR DE POLYCOPIES .DOCX (Cours, TD, TP)
-----------------------------------------------------------------------------
 Charte imposee (module 6) :
   * A4, marges 2,5 cm, Times New Roman 12 pt (corps), interligne 1,5
   * Titre 14 pt gras centre / Module 13 pt gras majuscules /
     Section 13 pt gras / Sous-section 12 pt gras italique
   * Couleur principale : bleu marine #003366
   * Tableaux bordures fines, en-tetes #003366 texte blanc
   * Encadres : Points cles (#E8F4FD), Protocoles (#FFF8E1),
                A retenir (#E8F5E9), Attention (#FBE9E9)
 Sorties :
   M6_Cours_Electrophorese.docx
   M6_TD_Electrophorese.docx
   M6_TP_Electrophorese.docx
 Usage : python3 docx_module6_electro.py [--outdir ../output]
=============================================================================
"""
from __future__ import annotations

import argparse
import os
import sys

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from contenu_module6_electro import (BAREME_QCM, BAREME_TD, BIBLIO, COURS,  # noqa: E402
                                     GLOSSAIRE, GRILLE_TP, META, PROGRESSION, QCM,
                                     TD_EXOS, TD_SYNTHESE, TP)

# ---------------------------------------------------------------------------
# CONSTANTES DE CHARTE
# ---------------------------------------------------------------------------
FONT = "Times New Roman"
FONT_TITRE = "Times New Roman"
NAVY = "003366"       # bleu marine — couleur principale du module
RGB_MAIN = (0x00, 0x33, 0x66)
C_CLE = "E8F4FD"      # Points cles      — bleu clair
C_PROT = "FFF8E1"     # Protocoles       — jaune
C_RET = "E8F5E9"      # A retenir        — vert
C_ATT = "FBE9E9"      # Attention        — rouge clair
C_ALT = "F2F6FA"      # ligne alternee des tableaux

HERE = os.path.dirname(os.path.abspath(__file__))
FIGDIR = os.path.abspath(os.path.join(HERE, "..", "figures"))

FIG_CAPTIONS = {
    "fig01_principe_electrophorese": "Principe de l'électrophorèse : migration différentielle, "
                                     "bilan des forces qE = 6πηrv et mobilité électrophorétique.",
    "fig02_forces_mobilite": "Tamisage moléculaire : régimes d'Ogston, de reptation et de "
                             "reptation orientée, relation de Ferguson et saturation au-delà de "
                             "50 kb.",
    "fig03_appareillage_cuves": "Appareillage : cuve horizontale submarine, cuve verticale, modes "
                                "de régulation du générateur et maîtrise de l'effet Joule.",
    "fig04_agarose_concentration": "Gels d'agarose : domaines de résolution de 0,3 à 3 %, effet de "
                                   "la concentration et comparaison des tampons TAE et TBE.",
    "fig05_sds_page_laemmli": "Système discontinu de Laemmli : action du SDS, mécanisme de "
                              "l'empilement isotachophorétique et droite log M = f(Rf).",
    "fig06_ief_gradient_ph": "Focalisation isoélectrique : gradient de pH immobilisé, "
                             "auto-focalisation au pI et comparaison des trois régimes.",
    "fig07_western_blot": "Western blot : sandwich de transfert, immunodétection indirecte et "
                          "domaine de linéarité du signal ECL.",
    "fig08_2d_page": "Électrophorèse bidimensionnelle : enchaînement IEF puis SDS-PAGE, carte "
                     "protéomique et artefacts caractéristiques.",
    "fig09_capillaire_pfge": "Électrophorèse capillaire et électrophorèse en champ pulsé : "
                             "montage, efficacité et domaines de taille.",
    "fig10_isotachophorese": "Isotachophorèse : zones jointives, champ local auto-ajusté et "
                             "mécanisme auto-correcteur.",
    "fig11_arbre_decisionnel": "Arbre décisionnel : de la nature de l'analyte à la technique "
                               "électrophorétique, au tampon et au mode de révélation.",
    "fig12_synthese_comparative": "Synthèse comparative critique des techniques "
                                  "électrophorétiques.",
}


# ===========================================================================
# HELPERS BAS NIVEAU
# ===========================================================================
def _shade(el, color: str) -> None:
    """Applique une trame de fond a un paragraphe ou une cellule."""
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


def _fixed_layout(table) -> None:
    """Impose une largeur de colonne fixe : evite toute troncature de texte."""
    tblPr = table._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)


def _repeat_header(row) -> None:
    tr = row._tr
    trPr = tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trPr.append(el)


def _cell_margins(table, left=90, right=90, top=50, bottom=50) -> None:
    """Marges internes des cellules, en twips : garantit l'absence de troncature."""
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for side, val in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        e = OxmlElement(f"w:{side}")
        e.set(qn("w:w"), str(val))
        e.set(qn("w:type"), "dxa")
        mar.append(e)
    tblPr.append(mar)


# ===========================================================================
# CLASSE DE CONSTRUCTION
# ===========================================================================
class PolyBuilder:
    """Construit un document A4 conforme a la charte du module 6."""

    # Largeur utile : 21,0 − 2 × 2,5 = 16,0 cm
    UTILE = 16.0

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
            s.header_distance = s.footer_distance = Cm(1.4)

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
            r.font.color.rgb = RGBColor(*RGB_MAIN)
        _borders(h._p.get_or_add_pPr(), NAVY, 4, ("bottom",))

        f = sec.footer.paragraphs[0]
        f.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = f.add_run(f"{self.titre_doc}   |   page ")
        r.font.size = Pt(9)
        r.font.name = FONT
        self._page_field(f)

    @staticmethod
    def _page_field(p):
        """Insere un champ Word { PAGE } correctement forme."""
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
        r.font.name = FONT_TITRE
        r.font.color.rgb = RGBColor(*RGB_MAIN)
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
        r.font.name = FONT_TITRE
        r.font.color.rgb = RGBColor(*RGB_MAIN)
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
        r.font.name = FONT_TITRE
        r.font.color.rgb = RGBColor(*RGB_MAIN)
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
    def para(self, txt: str, italic: bool = False, size: float = 12,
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
        """Bloc d'equation centre sur fond neutre, typographie mathematique."""
        for line in txt.split("\n"):
            p = self.doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.3
            r = p.add_run(line.strip())
            r.italic = True
            r.bold = True
            r.font.size = Pt(12)
            r.font.name = "Cambria Math"
            r.font.color.rgb = RGBColor(*RGB_MAIN)
        return p

    def puces(self, items, numerote: bool = False):
        for i, it in enumerate(items, 1):
            p = self.doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.8)
            p.paragraph_format.first_line_indent = Cm(-0.5)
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
            "cle":       (C_CLE, "1F4E79", "POINTS CLÉS"),
            "protocole": (C_PROT, "8D6E00", "PROTOCOLE"),
            "retenir":   (C_RET, "1B5E20", "À RETENIR"),
            "attention": (C_ATT, "B71C1C", "ATTENTION"),
        }[kind]
        fill, border, deftitle = conf
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        _table_borders(tbl, border, 8)
        _cell_margins(tbl, 130, 130, 80, 80)
        cell = tbl.cell(0, 0)
        cell.width = Cm(self.UTILE)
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
        r2.font.size = Pt(11.5)
        r2.font.name = FONT
        self.doc.add_paragraph().paragraph_format.space_after = Pt(2)
        return tbl

    def tableau(self, titre: str, entetes, lignes, widths=None, fontsize: float = 10):
        """Tableau a largeurs FIXES : la somme des largeurs vaut la largeur utile,
        ce qui garantit qu'aucune colonne ne tronque son contenu."""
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
        r.font.color.rgb = RGBColor(*RGB_MAIN)

        nc = len(entetes)
        if not widths or len(widths) != nc:
            widths = [self.UTILE / nc] * nc
        # normalisation stricte a la largeur utile
        tot = sum(widths)
        widths = [w * self.UTILE / tot for w in widths]

        t = self.doc.add_table(rows=1, cols=nc)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        _table_borders(t)
        _fixed_layout(t)
        _cell_margins(t)
        hdr = t.rows[0]
        _repeat_header(hdr)
        for i, h in enumerate(entetes):
            c = hdr.cells[i]
            c.width = Cm(widths[i])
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
                c.width = Cm(widths[i])
                if k % 2 == 1:
                    _shade(c._tc.get_or_add_tcPr(), C_ALT)
                p = c.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.line_spacing = 1.0
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.space_before = Pt(2)
                rr = p.add_run(str(val))
                rr.font.size = Pt(fontsize)
                rr.font.name = FONT
                if i == 0:
                    rr.bold = True
        self.doc.add_paragraph().paragraph_format.space_after = Pt(2)
        return t

    def figure(self, key: str, width_cm: float = 15.5):
        path = os.path.join(FIGDIR, f"{key}.png")
        if not os.path.exists(path):
            self.para(f"[Figure manquante : {key}.png — exécuter figures_module6_electro.py]",
                      italic=True)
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
        self.doc.add_paragraph().paragraph_format.space_after = Pt(56)
        self.para(META["etablissement"], align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=13)
        self.para(META["parcours"], align=WD_ALIGN_PARAGRAPH.CENTER, size=12)
        self.para(META["semestre"], align=WD_ALIGN_PARAGRAPH.CENTER, italic=True, size=11)
        self.doc.add_paragraph().paragraph_format.space_after = Pt(38)
        self.titre_module(META["module"])
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(titre)
        r.bold = True
        r.font.size = Pt(14)
        r.font.name = FONT
        self.para(sous_titre, align=WD_ALIGN_PARAGRAPH.CENTER, italic=True)
        self.doc.add_paragraph().paragraph_format.space_after = Pt(28)
        self.para(META["volume"], align=WD_ALIGN_PARAGRAPH.CENTER, bold=True)
        self.doc.add_paragraph().paragraph_format.space_after = Pt(36)
        self.encadre("cle", mention, "PRÉSENTATION DU DOCUMENT")
        self.doc.add_paragraph().paragraph_format.space_after = Pt(26)
        self.para("Document pédagogique — reproduction autorisée dans le cadre de l'enseignement.",
                  align=WD_ALIGN_PARAGRAPH.CENTER, italic=True, size=10)
        self.saut_page()

    def save(self, path: str):
        self.doc.save(path)
        print(f"  [OK] {os.path.basename(path)}")


# ===========================================================================
# CALCUL AUTOMATIQUE DES LARGEURS DE COLONNES
# ===========================================================================
def _widths(entetes, lignes, utile: float = 16.0):
    """Repartit la largeur utile proportionnellement au volume de texte de chaque
    colonne, avec un minimum de 1,8 cm : evite les colonnes trop etroites qui
    tronqueraient le texte."""
    nc = len(entetes)
    poids = []
    for i in range(nc):
        longueurs = [len(str(entetes[i]))] + [len(str(l[i])) for l in lignes if i < len(l)]
        # racine carree : attenue l'effet des cellules tres longues
        poids.append(max(4.0, (sum(longueurs) / max(1, len(longueurs))) ** 0.62))
    tot = sum(poids)
    w = [max(1.8, p * utile / tot) for p in poids]
    # renormalisation apres application du plancher
    tot2 = sum(w)
    return [x * utile / tot2 for x in w]


# ===========================================================================
# DOCUMENT 1 — COURS MAGISTRAL
# ===========================================================================
def build_cours(outdir: str) -> str:
    b = PolyBuilder("Cours magistral", "Techniques d'électrophorèse")
    b.page_garde(
        "POLYCOPIÉ DE COURS MAGISTRAL",
        "Principes · Agarose · SDS-PAGE Laemmli · IEF · Western blot · 2D-PAGE · "
        "Capillaire · PFGE",
        "Ce polycopié couvre les 8 heures de cours magistral du module. Il est structuré en huit "
        "chapitres progressifs, illustrés de douze planches figuratives et de plus de quarante "
        "tableaux de synthèse. Les encadrés colorés signalent les points clés (bleu clair), les "
        "protocoles (jaune), les éléments à mémoriser (vert) et les pièges à éviter (rouge). Il "
        "est complété par un fascicule de travaux dirigés et un fascicule de travaux pratiques.")

    b.section("Objectifs pédagogiques du module")
    b.para("À l'issue de ce module, l'étudiant sera capable de :")
    b.puces(META["objectifs"], numerote=True)
    b.sous_section("Compétences visées")
    b.puces(META["competences"])
    b.sous_section("Prérequis")
    b.para(META["prerequis"])
    b.encadre("cle", META["evaluation"], "MODALITÉS D'ÉVALUATION")

    b.section("Progression pédagogique")
    b.tableau("Tableau 0.1 — Répartition horaire du module (20 h)",
              ["Séance", "Contenu", "Support"],
              [[a, c, d] for a, c, d in PROGRESSION],
              widths=[4.0, 8.6, 3.4], fontsize=10)
    b.saut_page()

    # --- chapitres
    for num, titre, blocs in COURS:
        b.section(f"Chapitre {num} — {titre}")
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
            elif kind in ("cle", "protocole", "retenir", "attention"):
                b.encadre(kind, payload)
            elif kind == "fig":
                b.figure(payload)
            elif kind == "tab":
                t, h, l = payload
                b.tableau(t, h, l, widths=_widths(h, l), fontsize=9.5 if len(h) >= 4 else 10)
        b.saut_page()

    # --- glossaire
    b.section("Glossaire des termes techniques")
    b.tableau("Tableau final — Glossaire du module", ["Terme", "Définition"],
              [[a, d] for a, d in GLOSSAIRE], widths=[4.4, 11.6], fontsize=10)
    b.saut_page()

    # --- bibliographie
    b.section("Bibliographie")
    b.para("Références citées et recommandées, présentées selon la norme APA (7ᵉ édition).",
           italic=True)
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

    out = os.path.join(outdir, "M6_Cours_Electrophorese.docx")
    b.save(out)
    return out


# ===========================================================================
# DOCUMENT 2 — TRAVAUX DIRIGES
# ===========================================================================
def build_td(outdir: str) -> str:
    b = PolyBuilder("Travaux dirigés", "Techniques d'électrophorèse")
    b.page_garde(
        "FASCICULE DE TRAVAUX DIRIGÉS",
        "10 questions de synthèse · 10 exercices de calcul · 20 QCM",
        "Ce fascicule couvre les 6 heures de travaux dirigés. Il comprend trois parties : des "
        "questions de synthèse mobilisant le raisonnement scientifique, des exercices de calcul "
        "entièrement corrigés avec le détail du raisonnement, et un questionnaire à choix "
        "multiples de vingt items. Le barème détaillé et les corrections figurent à la fin de "
        "chaque partie.")

    b.section("Barème général du module de travaux dirigés")
    b.tableau("Tableau TD.1 — Barème détaillé",
              ["Partie", "Décompte", "Total", "Critères de notation"],
              [[a, c, d, e] for a, c, d, e in BAREME_TD],
              widths=[3.7, 3.4, 2.1, 6.8], fontsize=9.5)
    b.encadre("cle", BAREME_QCM, "BARÈME DU QCM")
    b.saut_page()

    # ------------------------------------------------- Partie A : ENONCES
    b.titre_module("Partie A — Questions de synthèse (énoncés)")
    b.para("Chaque question est notée sur 2 points. Réponse attendue : 15 à 25 lignes "
           "structurées, avec vocabulaire normalisé et unités SI.", italic=True)
    for i, (q, _) in enumerate(TD_SYNTHESE, 1):
        b.sous_section(f"Question {i}")
        b.para(q)
    b.saut_page()

    # ------------------------------------------------- Partie B : ENONCES
    b.titre_module("Partie B — Exercices de calcul (énoncés)")
    b.para("Chaque exercice est noté sur 4 points. Toute valeur numérique doit être accompagnée "
           "de son unité et d'un nombre de chiffres significatifs cohérent avec les données.",
           italic=True)
    for titre, enonce, _ in TD_EXOS:
        b.sous_section(titre)
        for line in enonce.split("\n"):
            b.para(line)
    b.saut_page()

    # ------------------------------------------------- Partie C : QCM
    b.titre_module("Partie C — Questionnaire à choix multiples (20 items)")
    b.para("Une seule proposition est exacte par question. Cochez la lettre correspondante sur la "
           "grille de réponse. Barème : +1 / −0,25 / 0.", italic=True)
    letters = "ABCDE"
    for i, (q, props, _, _) in enumerate(QCM, 1):
        b.sous_section(f"QCM {i}")
        b.para(q)
        for j, pr in enumerate(props):
            p = b.doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1.0)
            p.paragraph_format.first_line_indent = Cm(-0.7)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.2
            r = p.add_run(f"{letters[j]}.  ")
            r.bold = True
            r.font.size = Pt(12)
            r.font.name = FONT
            r2 = p.add_run(pr)
            r2.font.size = Pt(12)
            r2.font.name = FONT
    b.saut_page()

    # grille de reponse
    b.section("Grille de réponse à rendre")
    b.tableau("Tableau TD.2 — Grille de réponse (une lettre par case)",
              [f"Q{k}" for k in range(1, 11)],
              [[""] * 10, [str(k) for k in range(11, 21)], [""] * 10],
              widths=[1.6] * 10, fontsize=10)
    b.saut_page()

    # ------------------------------------------------- CORRECTIONS
    b.titre_module("Corrigé détaillé — Partie A")
    for i, (q, rep) in enumerate(TD_SYNTHESE, 1):
        b.sous_section(f"Question {i} — corrigé (2 points)")
        b.para(q, italic=True)
        b.para(rep)
    b.saut_page()

    b.titre_module("Corrigé détaillé — Partie B")
    b.para("Chaque correction expose la formule littérale, l'application numérique commentée et "
           "l'interprétation critique du résultat.", italic=True)
    for titre, enonce, corr in TD_EXOS:
        b.sous_section(f"{titre} — corrigé (4 points)")
        b.encadre("protocole", enonce.replace("\n", "  "), "ÉNONCÉ")
        for line in corr.split("\n"):
            s = line.strip()
            if s.startswith(("a)", "b)", "c)", "d)", "e)", "f)")):
                p = b.doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.space_after = Pt(3)
                r = p.add_run(s[:2] + " ")
                r.bold = True
                r.font.size = Pt(12)
                r.font.name = FONT
                r2 = p.add_run(s[3:])
                r2.font.size = Pt(12)
                r2.font.name = FONT
            elif "=" in line and len(s) < 105 and line.startswith("   "):
                b.equation(line)
            else:
                b.para(line)
    b.saut_page()

    b.titre_module("Corrigé et justification — Partie C (QCM)")
    b.tableau("Tableau TD.3 — Corrigé synthétique du QCM",
              ["N°", "Réponse", "N°", "Réponse", "N°", "Réponse", "N°", "Réponse"],
              [[str(k), letters[QCM[k - 1][2]], str(k + 5), letters[QCM[k + 4][2]],
                str(k + 10), letters[QCM[k + 9][2]], str(k + 15), letters[QCM[k + 14][2]]]
               for k in range(1, 6)],
              widths=[1.3, 2.7] * 4, fontsize=10)
    b.para("")
    for i, (q, props, ok, just) in enumerate(QCM, 1):
        b.sous_section(f"QCM {i} — réponse {letters[ok]}")
        b.para(q, italic=True)
        p = b.doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.6)
        r = p.add_run(f"Réponse exacte : {letters[ok]}. {props[ok]}")
        r.bold = True
        r.font.size = Pt(12)
        r.font.name = FONT
        b.para(f"Justification : {just}")

    out = os.path.join(outdir, "M6_TD_Electrophorese.docx")
    b.save(out)
    return out


# ===========================================================================
# DOCUMENT 3 — TRAVAUX PRATIQUES
# ===========================================================================
def build_tp(outdir: str) -> str:
    b = PolyBuilder("Travaux pratiques", "Techniques d'électrophorèse")
    b.page_garde(
        "FASCICULE DE TRAVAUX PRATIQUES",
        "3 séances de 3 heures — dimensionnement pour 5 binômes (10 étudiants)",
        "Ce fascicule décrit trois travaux pratiques de 3 heures. Chaque TP précise les objectifs "
        "pédagogiques, le matériel de paillasse et les réactifs quantifiés pour cinq binômes, les "
        "consignes de sécurité électrique et chimique, le mode opératoire détaillé étape par "
        "étape, les résultats attendus, les questions du compte rendu et l'organisation "
        "logistique de la séance. La grille d'évaluation commune figure en fin de fascicule.")

    b.section("Consignes générales et organisation")
    b.puces([
        "Effectif : 10 étudiants organisés en 5 binômes, un poste de paillasse par binôme.",
        "Blouse en coton fermée, cheveux attachés, chaussures fermées et lunettes de protection "
        "obligatoires dès l'entrée dans la salle.",
        "SÉCURITÉ ÉLECTRIQUE — le générateur doit être arrêté et les câbles débranchés avant "
        "toute intervention sur une cuve. Appliquer la règle de la main unique : garder une main "
        "dans le dos lors de toute manipulation à proximité d'un montage sous tension.",
        "Le cahier de laboratoire est renseigné en temps réel, à l'encre indélébile : date, "
        "opérateurs, plan de charge des puits, paramètres électriques, numéros de lot, "
        "observations et anomalies.",
        "Chaque binôme lit intégralement le protocole avant la séance ; une interrogation orale "
        "d'entrée de cinq minutes conditionne l'accès à la paillasse.",
        "Les déchets sont triés selon la filière indiquée dans chaque TP : intercalants, "
        "acrylamide (CMR), solvants organiques, déchets solides. Aucun rejet à l'évier sans "
        "validation de l'enseignant.",
        "Le compte rendu est rendu au format IMRaD dans les huit jours ; il comporte au maximum "
        "six pages hors annexes et inclut les images brutes non retouchées des gels.",
    ])
    b.encadre("attention", "Toute manipulation réalisée sans avoir pris connaissance de la fiche "
              "de données de sécurité (FDS) des produits utilisés est proscrite. L'acrylamide "
              "(neurotoxine, CMR 1B) et les agents intercalants font l'objet de consignes "
              "renforcées détaillées dans chaque TP. Les FDS sont consultables dans le classeur "
              "de la salle et sur le serveur pédagogique.")
    b.saut_page()

    for tp in TP:
        b.titre_module(f"TP {tp['num']} — {tp['titre']}")
        b.para(f"Durée : {tp['duree']}   |   Effectif : 5 binômes   |   "
               f"Salle d'électrophorèse", italic=True, align=WD_ALIGN_PARAGRAPH.CENTER)

        b.sous_section("1. Objectifs pédagogiques")
        b.puces(tp["objectifs"], numerote=True)

        b.sous_section("2. Matériel de paillasse")
        b.tableau(f"Tableau TP{tp['num']}.1 — Matériel et dotation",
                  ["Équipement", "Dotation"],
                  [[a, c] for a, c in tp["materiel_commun"]],
                  widths=[10.4, 5.6], fontsize=10)

        b.sous_section("3. Réactifs et solutions")
        b.tableau(f"Tableau TP{tp['num']}.2 — Réactifs (quantités pour 5 binômes)",
                  ["Réactif / solution", "Par binôme", "Total à préparer"],
                  [[a, c, d] for a, c, d in tp["reactifs"]],
                  widths=[8.0, 3.9, 4.1], fontsize=9.5)

        b.sous_section("4. Hygiène, sécurité et gestion des déchets")
        for s in tp["securite"]:
            b.encadre("attention", s)

        b.sous_section("5. Mode opératoire de paillasse")
        for etape, actions in tp["protocole"]:
            p = b.doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(etape)
            r.bold = True
            r.font.size = Pt(12)
            r.font.name = FONT
            r.font.color.rgb = RGBColor(0x8D, 0x6E, 0x00)
            b.encadre("protocole", "\n".join(f"{i}. {a}" for i, a in enumerate(actions, 1)),
                      "MODE OPÉRATOIRE")

        b.sous_section("6. Résultats attendus et exploitation")
        b.puces(tp["resultats"])

        b.sous_section("7. Questions du compte rendu")
        b.puces(tp["questions"], numerote=True)

        b.sous_section("8. Organisation de la séance pour 5 binômes")
        b.encadre("cle", tp["organisation"], "LOGISTIQUE ET ROTATION DES POSTES")
        b.saut_page()

    b.section("Grille d'évaluation commune aux trois travaux pratiques")
    b.tableau("Tableau TP.F — Grille de notation (sur 20 points)",
              ["Critère évalué", "Points"],
              [[a, c] for a, c in GRILLE_TP], widths=[12.6, 3.4], fontsize=10.5)
    b.encadre("retenir", "La note de TP compte pour 30 % de la note finale du module. Un binôme "
              "absent sans justificatif à une séance obtient la note de 0 pour cette séance ; une "
              "séance de rattrapage est organisée en fin de semestre pour les absences "
              "justifiées.")

    b.section("Modèle de cahier de laboratoire")
    b.tableau("Tableau TP.G — En-tête normalisé du cahier de laboratoire",
              ["Rubrique", "Contenu à renseigner"],
              [["Date et horaires", "jour, heure de début et de fin de séance"],
               ["Opérateurs", "noms des deux membres du binôme, numéro de binôme"],
               ["Objectif", "une phrase décrivant le but de la manipulation"],
               ["Appareils", "type, marque, numéro de série, date du dernier étalonnage"],
               ["Réactifs", "nom, fournisseur, numéro de lot, date de péremption, concentration"],
               ["Plan de charge", "contenu et quantité déposée dans chaque puits, numéroté"],
               ["Paramètres électriques", "tension, intensité initiale et finale, durée, "
                "puissance calculée"],
               ["Mode opératoire", "écarts éventuels au protocole, dûment justifiés"],
               ["Données brutes", "valeurs non retraitées, avec unités, à l'encre indélébile"],
               ["Observations", "anomalies, aspect des bandes, incidents"],
               ["Calculs", "formules posées puis application numérique"],
               ["Conclusion", "réponse à l'objectif en deux à trois phrases"],
               ["Signature", "des deux opérateurs et visa de l'enseignant"]],
              widths=[4.4, 11.6], fontsize=10)

    out = os.path.join(outdir, "M6_TP_Electrophorese.docx")
    b.save(out)
    return out


# ===========================================================================
if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Génération des polycopiés DOCX du Module 6")
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "output"))
    a = ap.parse_args()
    od = os.path.abspath(a.outdir)
    os.makedirs(od, exist_ok=True)
    print(f"[Module 6] Génération des documents Word dans {od}")
    build_cours(od)
    build_td(od)
    build_tp(od)
    print("[Module 6] Documents Word terminés.")
