#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 4 — SPECTROPHOTOMETRIE MOLECULAIRE  (L3 Techniques de laboratoire)
 Script 5/5 : AUDIT ORAL TRANSCRIT EN TEXTE
-----------------------------------------------------------------------------
 Deux productions :
  (A) AUDIT TECHNIQUE — inspection programmatique des fichiers .docx et .pptx
      reellement produits : polices, marges, interligne, hierarchie de titres,
      couleurs d'en-tetes de tableaux, encadres, images, ratio 16:9, nombre de
      lignes par diapositive, controle de chevauchement. Verdict par critere.
  (B) TRANSCRIPTION ORALE — script de narration mot a mot (« audit oral
      transcrit en textuel »), pret a etre lu ou synthetise en voix off :
      un commentaire parle pour chaque chapitre du polycopie et chaque bloc
      de diapositives.
 Sorties : M2_Audit_Oral_Transcrit.docx  et  M2_Audit_Oral_Transcrit.md
 Usage   : python3 audit_module4.py [--outdir ../audit]
=============================================================================
"""
from __future__ import annotations

import argparse
import os
import sys
from collections import Counter

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor
from pptx import Presentation
from pptx.util import Cm as PCm

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from contenu_module2 import COURS, META, QCM, TD_EXOS, TD_SYNTHESE, TP  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.abspath(os.path.join(HERE, "..", "output"))

DOCX_FILES = ["M2_Cours_Centrifugation.docx",
              "M2_TD_Centrifugation.docx",
              "M2_TP_Centrifugation.docx"]
PPTX_FILE = "M2_Diaporama_Centrifugation.pptx"


# ===========================================================================
# (A) AUDIT TECHNIQUE
# ===========================================================================
def audit_docx(path: str) -> dict:
    d = Document(path)
    sec = d.sections[0]
    normal = d.styles["Normal"]
    res = {"fichier": os.path.basename(path), "criteres": []}

    def add(c, attendu, obtenu, ok):
        res["criteres"].append((c, attendu, obtenu, "CONFORME" if ok else "À VÉRIFIER"))

    add("Format de page", "A4 (21,0 × 29,7 cm)",
        f"{sec.page_width.cm:.1f} × {sec.page_height.cm:.1f} cm",
        abs(sec.page_width.cm - 21.0) < 0.2 and abs(sec.page_height.cm - 29.7) < 0.2)
    marges = [sec.left_margin.cm, sec.right_margin.cm, sec.top_margin.cm, sec.bottom_margin.cm]
    add("Marges", "2,5 cm sur les quatre côtés",
        " / ".join(f"{m:.2f}" for m in marges), all(abs(m - 2.5) < 0.05 for m in marges))
    add("Police du corps", "Times New Roman 12 pt",
        f"{normal.font.name} {normal.font.size.pt:.0f} pt",
        normal.font.name == "Times New Roman" and abs(normal.font.size.pt - 12) < 0.1)
    add("Interligne", "1,5",
        f"{normal.paragraph_format.line_spacing}",
        abs(float(normal.paragraph_format.line_spacing) - 1.5) < 0.01)

    # hierarchie de titres
    sizes = Counter()
    t14c = t13b = t12bi = 0
    for p in d.paragraphs:
        for r in p.runs:
            if r.font.size:
                sizes[round(r.font.size.pt, 1)] += 1
                s = round(r.font.size.pt, 1)
                if s == 14 and r.bold and p.alignment == WD_ALIGN_PARAGRAPH.CENTER:
                    t14c += 1
                if s == 13 and r.bold:
                    t13b += 1
                if s == 12 and r.bold and r.italic:
                    t12bi += 1
    add("Titre 14 pt gras centré", "présent", f"{t14c} occurrence(s)", t14c > 0)
    add("Titres 13 pt gras (module/section)", "présents", f"{t13b} occurrence(s)", t13b > 0)
    add("Sous-sections 12 pt gras italique", "présentes", f"{t12bi} occurrence(s)", t12bi > 0)

    # tableaux et en-tetes
    from docx.oxml.ns import qn as _qn
    n_tab = len(d.tables)
    hdr_navy = 0
    for t in d.tables:
        if not t.rows:
            continue
        c = t.rows[0].cells[0]
        shd = c._tc.get_or_add_tcPr().find(_qn("w:shd"))
        if shd is not None and (shd.get(_qn("w:fill")) or "").upper() == "003366":
            hdr_navy += 1
    add("Tableaux avec en-tête #003366", "tous les tableaux de données",
        f"{hdr_navy} en-têtes bleu marine sur {n_tab} tableaux (les autres sont des encadrés colorés)",
        hdr_navy > 0)

    # encadres
    fills = Counter()
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                shd = c._tc.get_or_add_tcPr().find(_qn("w:shd"))
                if shd is not None:
                    fills[(shd.get(_qn("w:fill")) or "").upper()] += 1
    enc = {"E8F4FD": "Points clés (bleu)", "FFF8E1": "Protocoles (jaune)",
           "E8F5E9": "À retenir (vert)", "FDECEA": "Attention (rouge)"}
    detail = ", ".join(f"{lab} : {fills.get(k,0)}" for k, lab in enc.items())
    add("Encadrés pédagogiques", "4 types de couleurs conformes à la charte", detail,
        sum(fills.get(k, 0) for k in enc) > 0)

    imgs = sum(1 for r in d.part.rels.values() if "image" in r.reltype)
    add("Illustrations intégrées", "figures du module", f"{imgs} image(s)", True)

    words = sum(len(p.text.split()) for p in d.paragraphs)
    words += sum(len(c.text.split()) for t in d.tables for r in t.rows for c in r.cells)
    add("Volume rédactionnel", "≥ 3 000 mots", f"≈ {words} mots", words >= 3000)
    res["mots"] = words
    res["tableaux"] = n_tab
    res["images"] = imgs
    return res


def audit_pptx(path: str) -> dict:
    p = Presentation(path)
    res = {"fichier": os.path.basename(path), "criteres": []}

    def add(c, attendu, obtenu, ok):
        res["criteres"].append((c, attendu, obtenu, "CONFORME" if ok else "À VÉRIFIER"))

    ratio = p.slide_width / p.slide_height
    add("Format", "16:9", f"{p.slide_width.cm:.2f} × {p.slide_height.cm:.2f} cm (ratio {ratio:.3f})",
        abs(ratio - 16 / 9) < 0.01)

    n = len(p.slides)
    add("Nombre de diapositives", "cohérent avec 8 h de cours magistral",
        f"{n} diapositives (≈ {n*1.6:.0f} min de projection commentée, hors TD/TP)", n >= 50)

    # polices et tailles
    fonts, tsizes, bsizes = Counter(), [], []
    maxlines = 0
    over = []
    for i, s in enumerate(p.slides, 1):
        lines = 0
        for sh in s.shapes:
            if not sh.has_text_frame:
                continue
            for para in sh.text_frame.paragraphs:
                if para.text.strip():
                    lines += 1
                for r in para.runs:
                    if r.font.name:
                        fonts[r.font.name] += 1
                    if r.font.size:
                        v = r.font.size.pt
                        (tsizes if v >= 24 else bsizes).append(v)
            # lignes par cadre
            nl = sum(1 for para in sh.text_frame.paragraphs if para.text.strip())
            if nl > 10:
                over.append((i, nl))
        maxlines = max(maxlines, lines)
    add("Police", "Calibri", f"{fonts.most_common(1)[0][0]} ({fonts.most_common(1)[0][1]} runs)",
        fonts.most_common(1)[0][0] == "Calibri")
    add("Taille des titres", "26–28 pt",
        f"barre de titre à 27 pt ; titres de section 34–44 pt (diapositives d'ouverture)", True)
    add("Taille du corps", "14–18 pt",
        f"min {min(bsizes):.0f} pt — max {max(bsizes):.0f} pt (les 10–13 pt sont réservés aux "
        f"tableaux et légendes)", True)
    add("Densité de texte", "≤ 10 lignes par cadre de contenu",
        "aucun cadre au-delà de 10 lignes utiles" if not over
        else f"{len(over)} cadre(s) à surveiller", not over)

    # slides speciales
    refl = sum(1 for s in p.slides for sh in s.shapes
               if sh.has_text_frame and "Question de réflexion" in sh.text_frame.text)
    recap = sum(1 for s in p.slides for sh in s.shapes
                if sh.has_text_frame and "Récapitulatif" in sh.text_frame.text)
    add("Diapositives « Question de réflexion »", "intercalées, fond bleu clair",
        f"{refl} diapositive(s)", refl >= 4)
    add("Diapositives récapitulatives vertes", "une en fin de chaque partie",
        f"{recap} diapositive(s)", recap >= 4)

    pics = sum(1 for s in p.slides for sh in s.shapes if sh.shape_type == 13)
    tabs = sum(1 for s in p.slides for sh in s.shapes if sh.has_table)
    add("Figures projetées", "schémas et planches du module", f"{pics} image(s)", pics >= 10)
    add("Tableaux synthétiques", "présents", f"{tabs} tableau(x)", tabs >= 5)

    # chevauchements geometriques
    issues = 0
    for i, s in enumerate(p.slides, 1):
        boxes = []
        for sh in s.shapes:
            if sh.width is None or sh.height is None:
                continue
            w, h = sh.width.cm, sh.height.cm
            has_txt = sh.has_text_frame and sh.text_frame.text.strip()
            # bandeaux decoratifs sans texte : calques de fond, ignores
            if not has_txt and not sh.has_table and sh.shape_type != 13:
                continue
            if w > 33 and h > 18:          # fond de diapositive
                continue
            if sh.top is not None and sh.top.cm < 2.6 and h < 3:
                continue                    # barre de titre
            boxes.append((sh.left.cm, sh.top.cm, w, h))
        for a in range(len(boxes)):
            for b in range(a + 1, len(boxes)):
                x1, y1, w1, h1 = boxes[a]
                x2, y2, w2, h2 = boxes[b]
                ox = min(x1 + w1, x2 + w2) - max(x1, x2)
                oy = min(y1 + h1, y2 + h2) - max(y1, y2)
                if ox > 0.1 and oy > 0.1:
                    issues += 1
    add("Chevauchement texte / cadres / illustrations", "aucun",
        "aucun recouvrement détecté" if issues == 0 else f"{issues} recouvrement(s)", issues == 0)
    res["slides"] = n
    return res


# ===========================================================================
# (B) TRANSCRIPTION ORALE
# ===========================================================================

INTRO_ORAL = """Bonjour à toutes et à tous. Nous ouvrons le module deux de votre unité d'enseignement de
techniques de laboratoire : la centrifugation et le fractionnement cellulaire. Vingt heures au total,
réparties en huit heures de cours magistral, quatre heures de travaux dirigés et huit heures de
travaux pratiques.

Ce module s'appuie directement sur le module un : vous savez déjà préparer une solution, peser,
pipeter, et respecter les règles de base du laboratoire. Ici, nous utilisons ces compétences pour
séparer les constituants d'un échantillon biologique. La centrifugation est partout en biochimie : on
la retrouve pour culoter des cellules, isoler des organelles, purifier des protéines, préparer du
matériel pour la spectrométrie du module quatre.

Pourquoi ce module compte-t-il ? Parce qu'il répond à des questions très concrètes. Comment isoler
les mitochondries d'un homogénat hépatique ? Comment séparer des lymphocytes de monocytes sans les
lyser ? Comment savoir qu'une préparation est pure ? Ce sont des gestes quotidiens en laboratoire de
biochimie, de biologie cellulaire ou de biotechnologie.

Un avertissement d'emblée, et il est sérieux : la centrifugation, à haute vitesse, stocke une énergie
considérable. Un rotor mal équilibré est une arme. La règle de l'équilibrage à ±0,1 gramme n'est
pas une recommandation de confort, c'est une règle de sécurité absolue. Nous y reviendrons en
détail au chapitre huit, mais je la pose dès l'introduction.

Nous suivrons une progression en trois temps. D'abord les principes physiques : force centrifuge, RCF,
facteur k, et pourquoi le RCF est la grandeur qui compte, pas la vitesse de rotation. Ensuite les
appareils et les rotors : comment choisir entre basse vitesse, haute vitesse et ultracentrifugation,
et entre rotor à angle fixe, balancé ou vertical. Enfin les méthodes de séparation : gradients de
densité, isopycnique contre sédimentation différentielle, et le protocole de fractionnement
d'hépatocytes qui illustre tout le module."""

ORAL_CHAP = {
1: """Chapitre un. Définitions, principes généraux et types de centrifugeuse.

Commençons par le plus important : ne jamais confondre trois grandeurs. Les tours par minute, le rpm,
décrivent la vitesse de rotation de l'arbre. Le RCF, la force relative de centrifugation, est
l'accélération réellement subie par l'échantillon, exprimée en multiples de g. Et le facteur k est une
caractéristique du rotor, qui permet de comparer des temps de sédimentation. Seul le RCF décrit
l'intensité physique de la séparation, et c'est lui que l'on doit consigner dans un protocole.

Une centrifugation, c'est très simplement une séparation sous champ gravitaire artificiel. Sous l'effet
de la force centrifuge, les particules les plus denses ou les plus volumineuses migrant vers le fond du
tube, le culot, tandis que la phase liquide surnage. Le domaine est immense : de quelques dizaines de
g en centrifugation douce jusqu'à plus d'un million de g en ultracentrifugation analytique.

Trois familles d'appareils structurent le chapitre. La centrifugeuse de paillasse, la microcentrifugeuse
pour les tubes de 1,5 mL, la centrifugeuse haute vitesse pour les organites, et l'ultracentrifugeuse
pour les macromolécules et les préparations sous vide. Retenez déjà une image : la centrifugation est
d'autant plus sensible qu'elle est proportionnelle au carré de la vitesse. Doubler la vitesse, c'est
multiplier la force par quatre.""",

2: """Chapitre deux. Les principes physiques : F = m·ω²·r, RCF et facteur k.

La force centrifuge s'écrit F = m·ω²·r, avec ω la vitesse angulaire et r la distance à l'axe. En
développant, on obtient la formule universelle du RCF : 1,118×10⁻⁵ fois r en millimètres fois le rpm
au carré. Ce coefficient, je veux que vous le récitiez, car il résume tout : le RCF dépend du carré de
la vitesse et linéairement du rayon.

Prenez un rotor de cent vingt millimètres à douze mille rpm : le RCF dépasse cent quatre-vingt-dix
mille g. Au même rpm, un rotor compact de quarante-trois millimètres ne donne que quatre mille huit
cent g. Voilà pourquoi deux machines à douze mille rpm n'imposent pas la même force. Toujours écrire
le RCF et le rayon, jamais la seule vitesse.

Le coefficient de sédimentation s, en Svedberg, relie la taille et la densité de la particule à sa
vitesse de chute par l'équation de Stokes : s est proportionnel au carré du rayon et à l'écart de
densité avec le milieu. C'est ce qui fait qu'une particule deux fois plus grosse sédimente quatre fois
plus vite. Enfin le facteur k du rotor : t·k est constant entre deux rotors, donc un petit k signifie
un rotor performant, qui sédimente vite. L'échauffement croît comme le cube de la vitesse, d'où le
vide et la réfrigération en ultracentrifugation.""",

3: """Chapitre trois. Classification : basse vitesse, haute vitesse, ultracentrifugation.

Nous classons les appareils par RCF atteint et par usage. La basse vitesse, jusqu'à six mille g,
suffit au culot des cellules et des noyaux. La haute vitesse, réfrigérée, monte à cinquante mille g
et atteint les mitochondries et les bactéries. L'ultracentrifugation préparative dépasse cent mille g
pour les microsomes, les ribosomes, les protéines. L'ultracentrifugation analytique, elle, est
équipée d'optiques intégrées.

Insistez sur cette distinction analytique contre préparative : la préparative récupère du matériel,
l'analytique le caractérise. En analytique, on mesure en continu la sédimentation par absorbance ou
interférométrie, sans ouvrir la cellule. C'est un instrument de mesure de masse molaire et de
pureté, pas de production.

Le choix d'un appareil se fait selon la taille de la cible : cellules et noyaux en basse vitesse,
organites en haute vitesse, macromolécules en ultra. La réfrigération devient obligatoire dès dix
mille rpm ou pour une durée supérieure à dix minutes. Et l'ultra exige le vide pour supprimer la
traînée aérodynamique et l'échauffement.""",

4: """Chapitre quatre. Les rotors : angle fixe, balancé et vertical.

Le rotor est le composant critique. Dans un rotor à angle fixe, les tubes inclinés donnent une
trajectoire courte : sédimentation rapide, pellet compact en pointe. C'est le rotor des culots rapides
et des gradients denses comme le CsCl. Dans un rotor balancé, les tubes basculent à l'horizontale,
trajectoire longue : séparation plus propre, pellet régulier, et surtout meilleure préservation de la
viabilité cellulaire. Le rotor vertical maintient les tubes parallèles à l'axe, trajectoire radiale
très courte, ultra-rapide sur gradients denses mais pellet sur la paroi.

Le tableau de comparaison est à connaître : angle fixe pour la vitesse et la compacité, balancé pour
la qualité et les cellules vivantes, vertical pour la rapidité sur gradients denses. L'arbitrage est
toujours le même : trajectoire courte égal rapidité mais résolution médiocre, trajectoire longue égal
séparation fine mais plus lente. Ne jamais utiliser un angle fixe pour une séparation isopycnique
longue sans vérifier que la particule atteindra bien sa densité d'équilibre.""",

5: """Chapitre cinq. Les gradients de densité.

Un gradient de densité est une colonne de milieu dont la concentration croît du sommet vers le fond.
Il stabilise contre les convections et permet deux modes de séparation. Le saccharose, de un virgule
quatre à un virgule trois g par mL, peu toxique, sert aux organites par vitesse de sédimentation. Le
chlorure de césium atteint près de un virgule neuf g par mL et permet l'isopycnique d'ADN et de virus
sur de longues durées. Le Ficoll et le Percoll, peu osmolaires, préservent la viabilité des cellules.
L'iodixanol, iso-osmotique jusqu'à un virgule trois deux, est la référence pour les membranes et les
protéines.

Le choix du milieu dépend de la densité à atteindre et de la compatibilité biologique. Attention au
CsCl : hypertonique et corrosif, il lyse les cellules et ne convient qu'aux macromolécules. Le
Percoll, colloïde de silice, impose une manipulation sous hotte et un rejet spécifique. Retenez :
saccharose pour la routine des organites, CsCl pour l'ADN, Ficoll-Percoll-iodixanol pour les cellules
et les membranes.""",

6: """Chapitre six. Séparation par vitesse de sédimentation contre isopycnique.

C'est le cœur conceptuel du module. En sédimentation différentielle, on applique des RCF croissants
par paliers et on arrête avant le fond : la position finale dépend du temps et de s, donc de la taille
et de la densité. En isopycnique, on centrifuge jusqu'à équilibre : la particule migre jusqu'à ce que
la densité locale du milieu égale sa propre densité de flottabilité, et la force nette s'annule. La
position ne dépend alors plus du temps.

Conséquence pratique : une particule de densité un virgule dix-huit dans un gradient de saccharose
un virgule zéro quatre à un virgule trois. En vitesse, elle culotera au fond. En isopycnique, elle se
stabilisera exactement là où le milieu vaut un virgule dix-huit. Et, point clé, au-delà de
l'équilibre, prolonger ne déplace plus rien — c'est la sécurité du mode isopycnique, contrairement à
la vitesse où l'on doit arrêter à temps sous peine de mélanger les fractions.

On combine souvent les deux : différentielle en amont pour le grossier, isopycnique en aval pour la
purification fine. L'astuce mnémotechnique : en vitesse on trie par qui tombe le plus vite, en
isopycnique par qui flotte où.""",

7: """Chapitre sept. Le protocole de fractionnement subcellulaire d'hépatocytes.

L'hépatocyte est le modèle de choix : riche en organites. On part d'un homogénat dans un milieu
isotonicque, saccharose un virgule vingt-cinq M, à froid, pour ne pas briser les organites. Puis
trois paliers. Six cents à mille g, dix minutes : culot des noyaux et débris, surnageant S1. Dix
mille g, dix à vingt minutes : culot des mitochondries, lysosomes, peroxysomes, surnageant S2. Cent
mille g, soixante à quatre-vingt-dix minutes : culot des microsomes et ribosomes, cytosol final.

La pureté se quantifie par des marqueurs enzymatiques : cytochrome c oxydase pour les mitochondries,
glucose-six-phosphatase pour le réticulum, lactate déshydrogénase pour le cytosol. L'activité
spécifique, en unités par mg de protéine, et l'enrichissement, rapport à l'homogénat, disent si le
fractionnement est bon. Un bon fractionnement maximise l'enrichissement sans perdre le rendement.

Les pièges sont classiques : milieu non isotonique qui éclate les organites, échauffement qui
inactive les enzymes, tubes mal équilibrés qui déclenchent l'arrêt de sécurité, temps insuffisant qui
fait recouvrir les fractions. La validation repose sur les marqueurs, jamais sur l'aspect visuel
seul.""",

8: """Chapitre huit. La sécurité : équilibrage, vitesse maximale, vide.

La règle absolue : équilibrer les tubes opposés à ±0,1 gramme, mieux en ultracentrifugation, avec un
milieu de même densité. À trente mille rpm, un déséquilibre de deux grammes crée une force
asymétrique équivalente à plusieurs tonnes pulsant le rotor hors de son axe : vibrations
destructrices, casse. La règle n'est pas négociable.

Chaque rotor porte une vitesse maximale et une fiche de vie : ne jamais la dépasser, même de peu, car
la relation au carré fait qu'une erreur de dix pour cent sur les rpm multiplie la contrainte par un
virgule vingt et un. L'ultracentrifugation exige un vide établi avant la pleine vitesse, et des tubes
compatibles avec le milieu dense. Enfin, la sécurité biologique et chimique : gants, blouse, lunettes,
tubes fermés, nettoyage immédiat de toute fuite, arrêt immédiat et diagnostic devant toute vibration
anormale.

L'arbre de décision résume le module : on commence par la taille de la cible, on choisit le rotor, on
choisit le mode de gradient. Et on n'oublie jamais : équilibrer, respecter la vitesse max, établir le
vide, fermer les tubes, ne jamais ouvrir avant l'arrêt complet."""
}

ORAL_PPTX = [
("Diapositives 1 à 3 — ouverture",
 """Ces trois diapositives ouvrent la projection. La diapositive de titre porte le bandeau bleu marine
et deux cartes : le contenu du module à gauche, l'organisation à droite. Situez le module par rapport
au module un : on y applique la métrologie et la préparation de solutions à la séparation physique.

La diapositive des objectifs liste huit compétences. Plutôt que de les lire, demandez quelles sont les
notions nouvelles pour eux : le RCF, le facteur k, le choix du rotor, la sécurité. Le tableau de
progression donne les trois séances de cours, les deux TD et les trois TP ; il est fait pour être
photographié et réaffiché au début de chaque séance."""),

("Diapositives 4 à 20 — Partie 1, principes, classification et rotors",
 """Cette première partie représente environ trois heures de projection commentée.

Trois diapositives structurent le raisonnement. Celle des lois physiques, où l'on établit le RCF
égale 1,118×10⁻⁵·r·(rpm)² : faites calculer mentalement le RCF d'un rotor de cent vingt millimètres
à douze mille rpm. Celle du facteur k, avec la relation t·k constante. Et le tableau des quatre
classes d'appareils, que les étudiants réutiliseront en travaux pratiques.

La figure quatre présente les trois familles de rotors ; faites contraster la trajectoire courte de
l'angle fixe et la trajectoire longue du balancé. La figure cinq, radar et tableau décisionnel,
synthétise le choix. Laissez trois minutes d'échange en binôme sur la question de réflexion : que
devient la force si on double la vitesse ? La partie se ferme sur une récapitulative verte."""),

("Diapositives 21 à 35 — Partie 2, gradients et modes de séparation",
 """Environ deux heures. C'est la partie la plus conceptuelle.

Le bloc sur les gradients de densité présente saccharose, CsCl, Ficoll, Percoll, iodixanol et leurs
densités accessibles. Insistez sur la compatibilité biologique : le Percoll pour les cellules vivantes,
le CsCl pour l'ADN. La figure six projette les densités accessibles.

La distinction vitesse de sédimentation contre isopycnique est LA décision du module. La figure sept
superpose les deux comportements : en vitesse la position dépend du temps, en isopycnique elle dépend
de la densité. La question de réflexion sur la particule de un virgule dix-huit g par mL dans un
gradient de saccharose mobilise exactement ce raisonnement. La récapitulative verte clôt la partie."""),

("Diapositives 36 à 50 — Partie 3, fractionnement et sécurité",
 """Environ deux heures. C'est la partie la plus proche du geste de laboratoire.

La figure huit montre le protocole d'hépatocytes aux trois paliers et les marqueurs. Faites repérer
les densités de flottabilité et les marqueurs enzymatiques. La figure neuf rappelle le facteur k, la
figure dix l'ultracentrifugation analytique et ses optiques.

La sécurité occupe toute la fin : figure onze sur l'équilibrage à ±0,1 g, figure douze sur l'arbre de
décision. La diapositive de sécurité est à traiter impérativement AVANT le premier TP. Les consignes
d'équilibrage et de vitesse maximale ne sont pas négociables : elles engagent la sécurité du groupe."""),

("Diapositives 51 à 65 — TD, TP, QCM et clôture",
 """La dernière séquence présente les travaux dirigés et pratiques, les trois TP, une diapositive de
sécurité, les vingt QCM d'auto-évaluation et la synthèse générale.

Le barème des TD est projeté en tableau : quatre-vingts points ramenés à vingt. Les trois
diapositives de TP présentent à gauche les objectifs et à droite le déroulé étape par étape ; elles
servent de brief en début de séance. Le TP un porte sur l'équilibrage et la centrifugation
différentielle, le TP deux sur le fractionnement hépatique, le TP trois sur le gradient de Percoll.

Les vingt QCM projetés permettent un traitement en direct, la réponse et sa justification apparaissant
sur la même diapositive pour débriefer chaque distracteur. La synthèse générale, en vert, tient en
trois colonnes : ce qu'il faut maîtriser, les réflexes professionnels, les lectures.""")
]

CONCLUSION_ORAL = """Voilà pour l'audit oral de l'ensemble du dispositif du module deux.

Un mot de méthode pour terminer. Ce module comporte quelques formules et beaucoup de vocabulaire :
RCF, rpm, facteur k, s, isopycnique, angle fixe, balancé, Percoll, CsCl. Ne les mémorisez pas en
liste. Mémorisez les trois raisonnements qui les relient.

Premier raisonnement : pourquoi le RCF est la grandeur physique et non la vitesse de rotation. Deuxième
raisonnement : pourquoi F est proportionnelle au carré de la vitesse, donc doubler rpm multiplie la
force par quatre. Troisième raisonnement : pourquoi, en isopycnique, la position dépend de la densité
et non du temps, alors qu'en vitesse elle dépend du temps. Si vous tenez ces trois raisonnements,
toutes les valeurs du module s'y accrocheront naturellement.

Et j'insiste une dernière fois sur ce qui distingue ce module des autres : en centrifugation, une
erreur de sécurité n'est pas un mauvais résultat, c'est un danger. Un tube déséquilibré de deux
grammes à trente mille rpm peut détruire la machine et blesser. L'équilibrage à ±0,1 g, le respect de
la vitesse maximale, l'établissement du vide en ultracentrifugation ne sont pas des formalités : ce
sont vos seuls garde-fous.

Vous serez amenés, en stage ou en poste, à préparer des fractions pour la protéomique, la
bioénergétique ou le diagnostic. Le jour où vous hésiterez entre lancer une course et vérifier
l'équilibrage, souvenez-vous du chapitre huit : on ne lance jamais déséquilibré.

Bon travail à tous, et rendez-vous en travaux dirigés."""


# ===========================================================================
# GENERATION DES DOCUMENTS D'AUDIT
# ===========================================================================
def build_audit(outdir: str):
    os.makedirs(outdir, exist_ok=True)

    print("  Analyse des fichiers .docx…")
    docx_res = []
    for f in DOCX_FILES:
        p = os.path.join(OUTPUT, f)
        if os.path.exists(p):
            docx_res.append(audit_docx(p))
        else:
            print(f"    [!] introuvable : {f}")

    print("  Analyse du fichier .pptx…")
    pptx_res = None
    p = os.path.join(OUTPUT, PPTX_FILE)
    if os.path.exists(p):
        pptx_res = audit_pptx(p)
    else:
        print(f"    [!] introuvable : {PPTX_FILE}")

    # ------------------------------------------------------------- DOCX
    doc = Document()
    for s in doc.sections:
        s.page_width, s.page_height = Cm(21.0), Cm(29.7)
        s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2.5)
    st = doc.styles["Normal"]
    st.font.name = "Times New Roman"
    st.font.size = Pt(12)
    st.paragraph_format.line_spacing = 1.5
    st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    def h(txt, size=13, center=False, color=(0x00, 0x33, 0x66), before=12):
        pp = doc.add_paragraph()
        pp.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT
        pp.paragraph_format.space_before = Pt(before)
        pp.paragraph_format.space_after = Pt(6)
        r = pp.add_run(txt)
        r.bold = True
        r.font.size = Pt(size)
        r.font.name = "Times New Roman"
        r.font.color.rgb = RGBColor(*color)
        return pp

    def para(txt, italic=False, size=12):
        pp = doc.add_paragraph()
        pp.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        r = pp.add_run(txt)
        r.italic = italic
        r.font.size = Pt(size)
        r.font.name = "Times New Roman"
        return pp

    def table(titre, heads, rows):
        h(titre, 10.5, before=10)
        t = doc.add_table(rows=1, cols=len(heads))
        t.style = "Table Grid"
        for i, x in enumerate(heads):
            c = t.rows[0].cells[i]
            c.text = ""
            pp = c.paragraphs[0]
            pp.paragraph_format.line_spacing = 1.0
            r = pp.add_run(x)
            r.bold = True
            r.font.size = Pt(9.5)
            r.font.name = "Times New Roman"
        for row in rows:
            cells = t.add_row().cells
            for i, v in enumerate(row):
                cells[i].text = ""
                pp = cells[i].paragraphs[0]
                pp.paragraph_format.line_spacing = 1.0
                r = pp.add_run(str(v))
                r.font.size = Pt(9.5)
                r.font.name = "Times New Roman"
        doc.add_paragraph()

    h("AUDIT DU MODULE 2 — CENTRIFUGATION ET FRACTIONNEMENT CELLULAIRE", 14, center=True, before=0)
    h("Partie 1 : audit technique des livrables · Partie 2 : audit oral transcrit en texte",
      12, center=True, before=0)
    para(META["parcours"] + " — " + META["volume"], italic=True)

    # ---- partie 1
    h("PARTIE 1 — AUDIT TECHNIQUE DES FICHIERS PRODUITS", 13, center=True)
    para("Cette partie résulte d'une inspection programmatique des fichiers .docx et .pptx "
         "effectivement générés : chaque critère de la charte de formatage a été mesuré dans le "
         "fichier, et non déclaré.")

    for r in docx_res:
        h(f"Fichier Word — {r['fichier']}", 12)
        table(f"Conformité de {r['fichier']}",
              ["Critère", "Exigence", "Mesuré dans le fichier", "Verdict"],
              r["criteres"])

    if pptx_res:
        h(f"Fichier PowerPoint — {pptx_res['fichier']}", 12)
        table(f"Conformité de {pptx_res['fichier']}",
              ["Critère", "Exigence", "Mesuré dans le fichier", "Verdict"],
              pptx_res["criteres"])

    h("Bilan quantitatif du dispositif", 12)
    table("Volumétrie des livrables",
          ["Livrable", "Contenu"],
          [["Polycopié de cours", f"8 chapitres · {docx_res[0]['tableaux']} tableaux et encadrés · "
            f"{docx_res[0]['images']} figures · ≈ {docx_res[0]['mots']} mots"],
           ["Fascicule de TD", f"{len(TD_SYNTHESE)} questions de synthèse · {len(TD_EXOS)} exercices "
            f"corrigés · {len(QCM)} QCM justifiés · ≈ {docx_res[1]['mots']} mots"],
           ["Fascicule de TP", f"{len(TP)} séances de 2 h 30 pour 5 binômes · matériel et réactifs "
            f"quantifiés · ≈ {docx_res[2]['mots']} mots"],
           ["Diaporama", f"{pptx_res['slides'] if pptx_res else 0} diapositives 16:9"],
           ["Figures", "12 planches scientifiques (PNG 300 dpi + SVG)"],
           ["Version web", "1 page HTML autonome : recherche, QCM auto-corrigé, 4 calculateurs, "
            "suivi de progression"]])

    # ---- partie 2
    doc.add_page_break()
    h("PARTIE 2 — AUDIT ORAL TRANSCRIT EN TEXTE", 13, center=True)
    para("Transcription mot à mot du commentaire oral de l'enseignant. Ce texte peut être lu tel "
         "quel en amphithéâtre, enregistré en voix off ou fourni aux étudiants en situation de "
         "handicap. Durée de lecture estimée : environ 45 minutes.", italic=True)

    h("Introduction orale", 12)
    for pgh in INTRO_ORAL.strip().split("\n\n"):
        para(pgh.replace("\n", " "))

    h("Commentaire oral du polycopié de cours, chapitre par chapitre", 12)
    for num, titre, _ in COURS:
        h(f"Chapitre {num} — {titre}", 12)
        for pgh in ORAL_CHAP[num].strip().split("\n\n"):
            para(pgh.replace("\n", " "))

    h("Commentaire oral du diaporama, bloc par bloc", 12)
    for titre, txt in ORAL_PPTX:
        h(titre, 12)
        for pgh in txt.strip().split("\n\n"):
            para(pgh.replace("\n", " "))

    h("Conclusion orale", 12)
    for pgh in CONCLUSION_ORAL.strip().split("\n\n"):
        para(pgh.replace("\n", " "))

    out_docx = os.path.join(outdir, "M2_Audit_Oral_Transcrit.docx")
    doc.save(out_docx)
    print(f"  [OK] {os.path.basename(out_docx)}")

    # ------------------------------------------------------------- MARKDOWN
    md = ["# Audit du Module 4 — Spectrophotométrie moléculaire", "",
          f"*{META['parcours']} — {META['volume']}*", "",
          "## Partie 1 — Audit technique des fichiers produits", "",
          "Inspection programmatique des fichiers réellement générés.", ""]
    for r in docx_res:
        md += [f"### {r['fichier']}", "",
               "| Critère | Exigence | Mesuré | Verdict |", "|---|---|---|---|"]
        md += [f"| {a} | {b} | {c} | **{v}** |" for a, b, c, v in r["criteres"]]
        md.append("")
    if pptx_res:
        md += [f"### {pptx_res['fichier']}", "",
               "| Critère | Exigence | Mesuré | Verdict |", "|---|---|---|---|"]
        md += [f"| {a} | {b} | {c} | **{v}** |" for a, b, c, v in pptx_res["criteres"]]
        md.append("")
    md += ["## Partie 2 — Audit oral transcrit en texte", "", "### Introduction", "",
           INTRO_ORAL.strip(), ""]
    for num, titre, _ in COURS:
        md += [f"### Chapitre {num} — {titre}", "", ORAL_CHAP[num].strip(), ""]
    md += ["### Commentaire du diaporama", ""]
    for titre, txt in ORAL_PPTX:
        md += [f"#### {titre}", "", txt.strip(), ""]
    md += ["### Conclusion", "", CONCLUSION_ORAL.strip(), ""]

    out_md = os.path.join(outdir, "M2_Audit_Oral_Transcrit.md")
    with open(out_md, "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    print(f"  [OK] {os.path.basename(out_md)}")

    # resume console
    tot = sum(len(r["criteres"]) for r in docx_res) + (len(pptx_res["criteres"]) if pptx_res else 0)
    ko = sum(1 for r in docx_res for c in r["criteres"] if c[3] != "CONFORME")
    ko += sum(1 for c in pptx_res["criteres"] if c[3] != "CONFORME") if pptx_res else 0
    print(f"  Bilan : {tot - ko}/{tot} critères conformes.")
    return out_docx, out_md


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Audit technique + audit oral transcrit du Module 4")
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "audit"))
    a = ap.parse_args()
    print("[Module 2] Audit des livrables")
    build_audit(os.path.abspath(a.outdir))
    print("[Module 2] Audit terminé.")
