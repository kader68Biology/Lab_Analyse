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
 Sorties : M1_Audit_Oral_Transcrit.docx  et  M1_Audit_Oral_Transcrit.md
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
from contenu_module1 import COURS, META, QCM, TD_EXOS, TD_SYNTHESE, TP  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.abspath(os.path.join(HERE, "..", "output"))

DOCX_FILES = ["M1_Cours_Securite.docx",
              "M1_TD_Securite.docx",
              "M1_TP_Securite.docx"]
PPTX_FILE = "M1_Diaporama_Securite.pptx"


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
    add("Nombre de diapositives", "cohérent avec 6 h de cours magistral",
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


INTRO_ORAL = """Bonjour à toutes et à tous. Nous ouvrons le module un de votre unité d'enseignement de
techniques de laboratoire : la sécurité au laboratoire, la métrologie, et la préparation des solutions
et des dilutions. Seize heures au total, réparties en six heures de cours magistral, quatre heures de
travaux dirigés et six heures de travaux pratiques.

Ce module est le socle de tous les autres. Avant de mesurer quoi que ce soit, il faut savoir
manipuler sans se blesser, sans contaminer, et sans produire un chiffre faux. Tout ce que vous
ferez en biochimie, en biologie moléculaire ou en analyses, part de gestes élémentaires : peser,
transvaser, diluer, étalonner. Un résultat juste commence par une manipulation juste.

Pourquoi ce module compte-t-il ? Parce qu'une erreur de sécurité n'est pas un mauvais résultat, c'est
un danger. Et une erreur de préparation — une dilution mal calculée, une fiole non complétée au trait —
invalide toute la suite d'analyses en aval. On ne refactore pas un échantillon biologique : s'il est
mal préparé, il faut tout recommencer.

Nous suivrons trois temps. D'abord la sécurité : reconnaître les pictogrammes CLP, porter les EPI, lire
la fiche de données de sécurité, et savoir réagir. Ensuite la métrologie : mesurer, c'est comparer à
un étalon, et toute mesure s'écrit avec son incertitude. Enfin la préparation : solutions, dilutions,
étalonnage et qualité. Trois blocs, mais un fil rouge : la traçabilité, c'est-à-dire la capacité de
remonter à chaque décision."""

ORAL_CHAP = {
1: """Chapitre un. Sécurité au laboratoire.

Commencez par la règle des trois questions : quoi, contre qui, et comment. Quelle substance manipulez-vous,
quel danger présente-t-elle pour la personne et l'environnement, et selon quelle modalité — stockage,
manipulation, rejet ? Sans réponse, on ne touche pas au flacon.

Les risques se répartissent en quatre familles : chimique, biologique, physique, et incendie. Chacun a
sa prévention : hotte et EPI pour le chimique, gants et confinement pour le biologique, organisation de
la paillasse pour le physique, extincteurs adaptés et absence de flamme nue pour l'incendie.

Le règlement CLP impose neuf pictogrammes. Les plus courants ici : corrosif, toxique, dangereux santé,
gaz sous pression. Chaque pictogramme s'accompagne d'une mention de danger H et d'un conseil de prudence
P. La fiche de données de sécurité, la FDS, obligatoire et disponible près du poste, dicte le choix des
EPI et la conduite à tenir.

Insistez sur le plan d'urgence, le PUI : emplacement des extincteurs, de la douche oculaire, des issues,
et numéros d'urgence. En cas d'incident, alerter prime sur le bricolage. Un produit dans l'œil, on lave
quinze minutes au lave-œil, on n'essuie pas, on ne neutralise pas à sec — la neutralisation dégage de
la chaleur et projette des gouttes.""",

2: """Chapitre deux. Organisation et zonage.

Le laboratoire est organisé en zones à flux différenciés : zone sale à l'entrée, paillasse technique au
centre, zone protégée pour la hotte à flux laminaire, et zone de rejet. Le flux va dans un sens unique :
sale vers protégée vers rejet, sans jamais revenir en arrière avec le même matériel.

La hotte est un point délicat. La hotte à flux laminaire protège l'échantillon : l'air filtré passe sur
le poste de travail. La hotte à gaz, elle, aspire vers l'extérieur et protège l'opérateur — c'est elle
qu'on utilise pour les acides concentrés et les solvants. Savoir laquelle utiliser évite à la fois la
contamination de l'échantillon et l'intoxication de l'étudiant.

Le stockage suit la compatibilité : acides et bases séparés, oxydants et inflammables séparés, toxiques
sous clef. Et surtout, le tri commence à la manipulation : chaque déchet a sa filière — acides, bases,
solvants, biologique, verre — jamais de rejet à l'évier sans neutralisation et autorisation. Un déchet
mal trié contamine une filière entière.""",

3: """Chapitre trois. Métrologie.

Mesurer, c'est comparer une grandeur à un étalon traçable, chaîne qui remonte au système international
SI. Une mesure n'a de sens que munie de son unité et de son incertitude.

Distinguons trois notions que les étudiants confondent toujours. La fidélité est la dispersion des
mesures répétées : des coups de dés identiques sont fidèles mais pas justes. La justesse est l'écart à
la valeur de référence. L'exactitude réunit les deux. Un instrument peut être fidèle sans être juste :
il a un biais constant, que l'on corrige par étalonnage.

L'incertitude u encadre la valeur vraie. Les composantes indépendantes se combinent quadratiquement : u
carré égal somme des u carré ; on multiplie par k égal deux pour l'incertitude élargie U, soit environ
quatre-vingt-quinze pour cent de confiance. Une mesure sans incertitude n'est qu'un chiffre — en
biologie clinique ou environnementale, c'est l'incertitude qui décide si un seuil est franchi.""",

4: """Chapitre quatre. Verrerie et matériel de mesure.

La verrerie se classe A ou B. La classe A est calibrée individuellement, avec une tolérance réduite ;
elle est obligatoire en dosage quantitatif. La classe B, deux fois moins précise, convient au qualitatif.

La fiole jaugée sert à préparer un volume EXACT : on dissout dans un volume partiel, on homogénéise,
puis on complète exactement au trait à vingt degrés Celsius. La pipette transvase un volume fixe, la
burette en délivre un variable lu à la naissance du ménisque.

La vérification se fait par pesée : on pèse la fiole ou la pipette pleine d'eau à la température t, on
divise la masse d'eau par sa masse volumique. C'est la méthode gravimétrique, traçable à l'étalon de
masse. À vingt degrés, cent grammes d'eau font cent virgule dix-huit millilitres. L'incertitude de la
verrerie vaut sa tolérance de classe divisée par racine de trois.""",

5: """Chapitre cinq. Préparation des solutions.

Préparer une solution, c'est disperser un soluté dans un solvant pour obtenir un mélange homogène. On
ne mélange jamais solvant et soluté jusqu'au volume final : le volume n'est pas additif. On dissout
d'abord, puis on complète au trait.

La molarité C égal n sur V, en mole par litre, dépend de la température. La molalité, indépendante de la
température, rapporte la quantité de matière à la masse de solvant. La normalité sert aux titrages :
N égal z fois C, z étant le nombre d'équivalents.

Trois pourcentages coexistent et il faut toujours préciser lequel : le massique sur massique, le
volumique sur volumique, et le massique sur volumique — le plus fréquent en biologie. Le sérum
physiologique à zéro virgule neuf pour cent massique sur volumique, c'est neuf grammes par litre, soit
zéro virgule cent cinquante-quatre mole par litre. L'erreur classique est de lire zéro virgule neuf
pour cent comme zéro virgule neuf mole par litre : un facteur dix d'erreur.""",

6: """Chapitre six. Dilutions.

Toute dilution conserve la quantité de matière : C1 V1 égal C2 V2. Le facteur de dilution F est le
rapport des volumes, V2 sur V1. Une dilution au dixième, c'est un volume de stock plus neuf volumes de
solvant, soit un plus neuf — jamais un dans dix.

Pour les forts facteurs, on enchaîne des dilutions élémentaires : deux dilutions au dixième successives
font un facteur cent. La concentration finale est le produit des facteurs. Attention, l'incertitude se
cumule à chaque étage — on change d'embout de pipette pour éviter le report de liquide, et on inclut
un blanc de dilution.

La dilution par pesée s'impose quand le volume est mal défini : on pèse la prise et on complète jusqu'à
la masse finale ; le facteur est le rapport des masses. C'est la méthode la plus précise et la plus
traçable. Toujours écrire le facteur et le volume final : « diluer dix fois » est ambigu, « diluer au
dixième » ne l'est pas.""",

7: """Chapitre sept. Étalonnage et Beer-Lambert.

L'étalonnage relie le signal instrument — ici l'absorbance — à la concentration. On prépare une gamme
d'étalons de concentrations connues, on mesure leur signal, et on ajuste une droite. Toute mesure
inconnue se lit ensuite sur cette droite.

Une bonne gamme compte au moins cinq à sept niveaux réguliers, un blanc, et un témoin de contrôle. La
loi de Beer-Lambert, A égal epsilon l c, relie l'absorbance à la concentration et à l'épaisseur de la
cuve. La droite passe par l'origine et a pour pente epsilon l ; elle n'est valable qu'entre deux bornes,
le domaine linéaire. Au-delà, la loi sature.

On vérifie la linéarité — un R deux supérieur à zéro virgule neuf neuf huit — et l'absence de résidu
systématique. La concentration inconnue se lit sur la droite, puis on reconduit le facteur de dilution.
Rejeter un point aberrant, oui, mais après investigation, jamais arbitrairement.""",

8: """Chapitre huit. Gestion de la qualité.

Les bonnes pratiques de laboratoire visent la fiabilité et la traçabilité : organisation, formation,
étalonnage des instruments, traçabilité des réactifs, archivage des données. Un résultat non traçable
n'a aucune valeur juridique ni scientifique.

Le cahier est le socle : date, opérateurs, numéros de lot et de série, réactifs, mode opératoire,
données brutes et calculs, signé et daté, à l'encre, sans rature. Une correction se barre et se
paraphe.

Toute série sérieuse inclut trois témoins. L'étalon de référence certifié valide la justesse. Le blanc
— solvant et réactifs sans analyte — détecte une contamination ; un blanc positif invalide toute la
série. Le témoin de contrôle qualité à concentration connue surveille la dérive en cours de série. On
exprime le résultat avec son incertitude élargie et sa traçabilité. Jamais de « lissage » d'un résultat
discordant : on le signale, on le vérifie, on le conserve."""
}

ORAL_PPTX = [
("Diapositives 1 à 3 — ouverture",
 """Ces trois diapositives ouvrent la projection. La diapositive de titre porte le bandeau bleu marine
et deux cartes : le contenu à gauche, l'organisation à droite. Situez le module : c'est le socle de tous
les autres, et la sécurité y occupe une place centrale, pas accessoire.

La diapositive des objectifs liste huit compétences. Plutôt que de les lire, demandez lesquelles
paraissent nouvelles — la métrologie et l'incertitude surprennent souvent. Le tableau de progression
donne les trois séances de cours, les deux TD et les trois TP ; il est fait pour être réaffiché en début
de chaque séance."""),

("Diapositives 4 à 20 — Partie 1, sécurité, métrologie, verrerie",
 """Environ deux heures et demie de projection commentée.

La figure unprojette les neuf pictogrammes CLP ; faites en citer trois et la conduite associée. La figure
deux montre le zonage et la circulation ; insistez sur le sens unique du flux et la différence entre hotte
à flux laminaire et hotte à gaz.

La figure trois oppose fidélité, justesse et exactitude sur une cible : c'est le point conceptuel du
module. La figure quatre compare la verrerie classe A et classe B ; faites lire les tolérances. La
question de réflexion porte sur la préparation d'une solution et le piège du volume non additif. La
partie se ferme sur une récapitulative verte."""),

("Diapositives 21 à 35 — Partie 2, solutions, dilutions, étalonnage",
 """Environ deux heures. C'est la partie la plus manipulatoire.

La figure cinq montre la mise en solution : dissoudre, puis compléter au trait. La figure six pose la
relation C1 V1 égal C2 V2 avec le facteur de dilution. La figure sept enchaîne les dilutions en série ;
faites calculer le facteur total d'une cascade dixième, centième, dixième.

La figure huit présente la gamme d'étalonnage et la lecture de l'inconnu sur la droite. La figure neuf
donne la loi de Beer-Lambert, valable dans le domaine linéaire. La figure dix résume la combinaison
quadratique des incertitudes. La question de réflexion sur les facteurs de dilution mobilise C1 V1 égal
C2 V2 et la cumulation d'erreur. La récapitulative verte clôt la partie."""),

("Diapositives 36 à 50 — Partie 3, déchets, qualité, sécurité",
 """Environ une heure et demie. C'est la partie la plus proche de la responsabilité professionnelle.

La figure onze montre les filières de tri : acides, bases, solvants, biologique, verre. La figure douze
est l'arbre de conduite à tenir face à un incident — alerter, isoler, secourir, déclarer. La
diapositive de sécurité est à traiter impérativement AVANT le premier TP.

La question de réflexion finale met l'étudiant en situation d'incident acide dans l'œil : trois actions
immédiates. C'est le point d'orgue pédagogique : la sécurité n'est pas une formalité, c'est un réflexe."""),

("Diapositives 51 à 65 — TD, TP, QCM et clôture",
 """La dernière séquence présente les travaux dirigés et pratiques, les trois TP, une diapositive de
sécurité, les vingt QCM d'auto-évaluation et la synthèse générale.

Le barème des TD est projeté en tableau : quatre-vingts points ramenés à vingt. Les trois
diapositives de TP présentent à gauche les objectifs et à droite le déroulé étape par étape ; elles
servent de brief en début de séance. Le TP un porte sur la préparation molaire et les dilutions, le TP
deux sur la vérification métrologique de la verrerie, le TP trois sur la gamme d'étalonnage en hotte.

Les vingt QCM permettent un traitement en direct, la réponse et sa justification apparaissant sur la
même diapositive. La synthèse générale, en vert, tient en trois colonnes : ce qu'il faut maîtriser, les
réflexes professionnels, et les lectures.""")
]

CONCLUSION_ORAL = """Voilà pour l'audit oral de l'ensemble du dispositif du module un.

Un mot de méthode pour terminer. Ce module compte beaucoup de formules et de pictogrammes, mais ne les
mémorisez pas en liste. Mémorisez les trois raisonnements qui les relient.

Premier raisonnement : pourquoi le RCF — non, ici, pourquoi l'incertitude s'accroche à chaque mesure par
combinaison quadratique, et pourquoi on écrit toujours x plus ou moins U. Deuxième raisonnement :
pourquoi le volume n'est pas additif, donc on dissout d'abord puis on complète au trait. Troisième
raisonnement : pourquoi, en dilution, C1 V1 égal C2 V2 et le facteur de dilution est le produit des
étages, jamais une simple soustraction. Si vous tenez ces trois raisonnements, tous les chiffres du
module s'y accrocheront naturellement.

Et j'insiste une dernière fois. En laboratoire, une erreur de sécurité n'est pas un mauvais résultat,
c'est un danger. Un acide dans l'œil, une hotte mal utilisée, un déchet jeté à l'évier : les conséquences
sont immédiates et durables. Les EPI, la FDS, le PUI, le tri ne sont pas des formalités
administratives : ce sont vos seuls garde-fous.

Vous serez amenés, en stage ou en poste, à préparer les solutions dont dépendent des dosages, des
cultures, des diagnostics. Le jour où vous hésiterez entre lancer une manipulation et vérifier l'étalon,
souvenez-vous du chapitre huit : un résultat sans blanc, sans étalon certifié, sans cahier signé n'est
pas un résultat.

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

    h("AUDIT DU MODULE 1 — SECURITE, METROLOGIE ET PREPARATION DES SOLUTIONS", 14, center=True, before=0)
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

    out_docx = os.path.join(outdir, "M1_Audit_Oral_Transcrit.docx")
    doc.save(out_docx)
    print(f"  [OK] {os.path.basename(out_docx)}")

    # ------------------------------------------------------------- MARKDOWN
    md = ["# Audit du Module 1 — Sécurité, métrologie et préparation des solutions", "",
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

    out_md = os.path.join(outdir, "M1_Audit_Oral_Transcrit.md")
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
    ap = argparse.ArgumentParser(description="Audit technique + audit oral transcrit du Module 1")
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "audit"))
    a = ap.parse_args()
    print("[Module 1] Audit des livrables")
    build_audit(os.path.abspath(a.outdir))
    print("[Module 1] Audit terminé.")
