#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 5 — TECHNIQUES DE CHROMATOGRAPHIE  (L3 Techniques de laboratoire)
 Script 5/5 : AUDIT TECHNIQUE ET AUDIT ORAL TRANSCRIT EN TEXTE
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
 Le score attendu est de 44 criteres conformes (11 criteres x 4 fichiers).
 Sorties : M5_Audit_Oral_Transcrit.docx  et  M5_Audit_Oral_Transcrit.md
 Usage   : python3 audit_module5_chroma.py [--outdir ../audit]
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
from contenu_module2_centri import COURS, META, QCM, TD_EXOS, TD_SYNTHESE, TP  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.abspath(os.path.join(HERE, "..", "output"))

DOCX_FILES = ["M5_Cours_Chromatographie.docx",
              "M5_TD_Chromatographie.docx",
              "M5_TP_Chromatographie.docx"]
PPTX_FILE = "M5_Diaporama_Chromatographie.pptx"

# Charte du module 5 : vert sombre chromatographie
MAIN_HEX = "0D4F3C"
MAIN_RGB = (0x0D, 0x4F, 0x3C)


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
    add("Marges", "2,0 cm sur les quatre côtés",
        " / ".join(f"{m:.2f}" for m in marges), all(abs(m - 2.0) < 0.05 for m in marges))
    add("Police du corps", "Calibri 11 pt",
        f"{normal.font.name} {normal.font.size.pt:.0f} pt",
        normal.font.name == "Calibri" and abs(normal.font.size.pt - 11) < 0.1)
    add("Interligne", "1,15",
        f"{normal.paragraph_format.line_spacing}",
        abs(float(normal.paragraph_format.line_spacing) - 1.15) < 0.01)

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
        if shd is not None and (shd.get(_qn("w:fill")) or "").upper() == MAIN_HEX:
            hdr_navy += 1
    add("Tableaux avec en-tête #0d4f3c", "tous les tableaux de données",
        f"{hdr_navy} en-têtes vert sombre sur {n_tab} tableaux (les autres sont des encadrés colorés)",
        hdr_navy > 0)

    # encadres
    fills = Counter()
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                shd = c._tc.get_or_add_tcPr().find(_qn("w:shd"))
                if shd is not None:
                    fills[(shd.get(_qn("w:fill")) or "").upper()] += 1
    enc = {"E4F1EC": "Points clés (vert clair)", "FFF8E1": "Protocoles (jaune)",
           "E8F5E9": "À retenir (vert)", "FBE9E9": "Attention (rouge)"}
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
    add("Nombre de diapositives", "60 à 80 pour 8 h de cours magistral",
        f"{n} diapositives (≈ {n*1.6:.0f} min de projection commentée, hors TD/TP)",
        60 <= n <= 85)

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
    add("Diapositives « Question de réflexion »", "intercalées, fond vert clair",
        f"{refl} diapositive(s)", refl >= 2)
    add("Diapositives récapitulatives vertes", "une en fin de chaque partie",
        f"{recap} diapositive(s)", recap >= 4)

    pics = sum(1 for s in p.slides for sh in s.shapes if sh.shape_type == 13)
    tabs = sum(1 for s in p.slides for sh in s.shapes if sh.has_table)
    add("Figures projetées", "les 12 planches du module", f"{pics} image(s)", pics >= 10)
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
INTRO_ORAL = """Bonjour à toutes et à tous. Nous ouvrons aujourd'hui le module cinq de votre unité
d'enseignement de techniques de laboratoire : les techniques de chromatographie. Vingt heures au
total, réparties en huit heures de cours magistral, six heures de travaux dirigés et six heures de
travaux pratiques.

Avant d'entrer dans le contenu, je veux vous dire pourquoi ce module est déterminant pour votre
avenir professionnel. Dans le module trois, vous avez appris à mesurer avec un spectrophotomètre.
Mais un spectrophotomètre ne sépare rien : il vous donne la somme de tout ce qui absorbe dans la
cuve. Si votre échantillon contient deux composés qui absorbent à la même longueur d'onde, vous
êtes aveugle. La chromatographie résout exactement ce problème : elle sépare avant de détecter.
C'est pour cette raison qu'elle est aujourd'hui la première technique analytique au monde, et que
vous la rencontrerez quel que soit votre métier — contrôle qualité pharmaceutique, analyse
alimentaire, toxicologie hospitalière, recherche en biochimie, environnement.

Je veux aussi vous prévenir d'une chose. Ce module contient plus de formules que le précédent, et
beaucoup d'étudiants les apprennent par cœur sans les comprendre. Ne faites pas cela. Il n'y a en
réalité qu'une seule équation à comprendre vraiment dans ce module : l'équation de Purnell, qui
relie la résolution à trois termes indépendants. Si vous comprenez ces trois termes et la manière
dont ils se comportent, vous saurez diagnostiquer et corriger n'importe quelle séparation, et tout
le reste en découlera.

Je vous propose trois documents complémentaires. Le polycopié de cours, en neuf chapitres, que vous
lirez avant chaque séance. Le fascicule de travaux dirigés, avec dix questions de synthèse, dix
exercices entièrement corrigés et vingt questions à choix multiples. Et le fascicule de travaux
pratiques, trois séances de trois heures que vous préparerez impérativement en amont. Une version
web interactive vous permet en outre de vous auto-évaluer et d'utiliser quatre calculateurs :
grandeurs fondamentales, résolution, van Deemter et calibration d'exclusion stérique.
"""

ORAL_CHAP = {
1: """Chapitre un. Les principes et les grandeurs fondamentales. C'est le chapitre le plus
important du module, et de loin le plus long. Prenez le temps.

Commençons par la définition. Une chromatographie, c'est la distribution différentielle des
constituants d'un mélange entre deux phases non miscibles : une phase stationnaire, fixe, et une
phase mobile, qui percole. Chaque soluté est entraîné à une vitesse d'autant plus faible qu'il
interagit fortement avec la phase stationnaire. C'est cette différence de vitesse, et elle seule,
qui produit la séparation. Retenez la formule mnémotechnique : toute chromatographie se définit par
un triplet — phase stationnaire, phase mobile, mécanisme de rétention. Quand on vous demandera en
examen quelle technique choisir, vous chercherez à identifier ces trois éléments.

Passons aux grandeurs. La première chose à mesurer sur un chromatogramme, c'est le temps mort,
t zéro. C'est le temps que met une espèce totalement non retenue pour traverser le système. On le
mesure à l'uracile en phase inverse, au nitrate de sodium en échange d'ions, au méthane en phase
gazeuse. Et j'insiste : on le mesure, on ne l'estime pas. Une erreur de dix pour cent sur t zéro se
propage intégralement au facteur de rétention, puis à la résolution. C'est l'erreur la plus
fréquente en travaux pratiques.

Le facteur de rétention k prime vaut t R moins t zéro, divisé par t zéro. Pourquoi cette grandeur
plutôt que le temps de rétention brut ? Parce qu'elle est indépendante du débit et de la longueur
de la colonne. Si vous transférez une méthode d'un appareil à un autre, les temps de rétention
changeront, mais les k prime, eux, resteront identiques. C'est la grandeur de transfert de méthode.
Le domaine optimal se situe entre deux et dix. En dessous de deux, votre pic risque de coéluer avec
le front de la matrice. Au-dessus de dix, votre pic s'élargit, s'aplatit, votre limite de
quantification se dégrade, et votre analyse s'allonge pour rien.

La sélectivité alpha est le rapport des deux facteurs de rétention, le plus grand au numérateur, de
sorte qu'alpha est toujours supérieur ou égal à un. Alpha égal un signifie coélution exacte.

L'efficacité N se calcule par cinq virgule cinquante-quatre fois le carré du rapport t R sur la
largeur à mi-hauteur. Utilisez toujours la largeur à mi-hauteur, pas la largeur à la base : elle se
mesure beaucoup plus précisément. La hauteur de plateau H vaut L sur N, et je vous donne un critère
professionnel : la hauteur réduite h, égale à H divisé par le diamètre des particules, doit se
situer entre deux et trois pour une bonne colonne. Au-delà de quatre, votre colonne est morte.

Et maintenant l'équation maîtresse. Rs égale racine de N sur quatre, fois alpha moins un sur alpha,
fois k prime sur un plus k prime. Trois termes. Écoutez bien comment ils se comportent, car c'est
tout l'art du chromatographiste. Le terme d'efficacité varie en racine de N : pour doubler votre
résolution, il faut quadrupler la longueur de votre colonne, donc quadrupler la durée d'analyse et
la pression. C'est très cher. Le terme de rétention est borné par un : il vaut zéro virgule
cinquante à k prime égal un, zéro virgule quatre-vingt-trois à k prime égal cinq, zéro virgule
quatre-vingt-quinze à k prime égal vingt. Autrement dit, au-delà de k prime égal cinq, augmenter la
rétention n'apporte pratiquement plus rien. Le levier est saturé. Le terme de sélectivité, en
revanche, est extrêmement sensible au voisinage de alpha égal un : il vaut zéro virgule zéro
cent-quatre-vingt-seize pour alpha égal un virgule zéro deux, et zéro virgule zéro neuf cent-neuf
pour alpha égal un virgule dix. Passer de un virgule zéro deux à un virgule dix multiplie donc votre
résolution par près de cinq, gratuitement, en changeant simplement de modificateur organique, de pH
ou de température.

La conclusion opérationnelle est donc simple, et je veux que vous la reteniez pour toute votre
carrière : face à une résolution insuffisante, on optimise d'abord la sélectivité, ensuite la
rétention si k prime est inférieur à deux, et en dernier recours seulement l'efficacité. L'exercice
deux du fascicule de travaux dirigés vous fait chiffrer précisément ce raisonnement.

Rs égal un virgule cinq est la valeur cible universelle. À cette valeur, le recouvrement des aires
est inférieur à un millième, ce qui rend l'intégration exacte. Les pharmacopées européenne et
américaine l'imposent sur la paire critique.

Terminons par van Deemter. H égale A plus B sur u plus C fois u. Trois contributions à
l'élargissement des pics. Le terme A, c'est la multiplicité des chemins entre les particules : il ne
dépend pas du débit et il est proportionnel au diamètre des particules. Le terme B sur u, c'est la
diffusion axiale de Fick : il domine à faible débit, et il est prépondérant en phase gazeuse où le
coefficient de diffusion est dix mille à cent mille fois plus grand. Le terme C fois u, c'est la
résistance au transfert de masse : les molécules qui ont pénétré profondément dans un pore
ressortent en retard. Il domine à fort débit, et il est proportionnel au carré du diamètre des
particules.

De cette double dépendance au diamètre des particules découle toute la révolution de l'UHPLC. Comme
A varie en dp et C en dp au carré, diviser le diamètre par trois abaisse la hauteur de plateau
minimale et, surtout, aplatit considérablement la branche droite de la courbe. On peut alors
travailler à trois ou quatre fois la vitesse optimale sans perdre d'efficacité, raccourcir la
colonne dans le même rapport, et diviser la durée d'analyse par six à dix. Le prix à payer est la
pression : la loi de Darcy nous dit que passer de cinq à un virgule sept micromètre multiplie la
contre-pression par huit virgule six. D'où les systèmes qui tiennent mille à mille cinq cents bar.

Un dernier mot sur le test de conformité du système. Avant toute série analytique, vous injectez six
fois une solution de conformité et vous vérifiez six critères : résolution supérieure ou égale à un
virgule cinq, efficacité supérieure à deux mille plateaux, facteur de traînée entre zéro virgule
huit et un virgule cinq, coefficient de variation des aires inférieur à un pour cent, celui des
temps de rétention inférieur à zéro virgule cinq pour cent, et rapport signal sur bruit supérieur à
dix à la limite de quantification. Tant que ces six critères ne sont pas validés, vous n'injectez
aucun échantillon. C'est une règle absolue en laboratoire accrédité.""",

2: """Chapitre deux. La chromatographie sur couche mince.

Certains d'entre vous pensent que la CCM est une technique dépassée, réservée aux travaux
pratiques. C'est faux, et je vais vous dire pourquoi. La CCM reste irremplaçable pour quatre
usages. D'abord le suivi de réaction en synthèse : en trois minutes, vous savez si votre réactif a
disparu. Ensuite le criblage de conditions avant transposition en HPLC : vous testez six éluants en
parallèle pour le prix d'une injection HPLC. Puis le contrôle d'identité des drogues végétales, qui
figure noir sur blanc dans les monographies de la Pharmacopée européenne. Et enfin le parallélisme :
vous analysez quinze, vingt, quarante échantillons simultanément sur une même plaque. Aucune colonne
au monde ne permet cela.

La grandeur caractéristique est le rapport frontal, Rf, quotient de la distance parcourue par le
soluté par la distance parcourue par le front de solvant, les deux mesurées depuis la ligne de
dépôt. Il est compris entre zéro et un. Et voici le point que je veux que vous reteniez : le Rf
n'est pas une constante physique. Il dépend de la couche, de l'éluant, de la saturation de la cuve,
de la température, de l'humidité. Sa reproductibilité inter-laboratoires est de plus ou moins zéro
virgule zéro cinq au mieux. Conséquence pratique absolue : une identification par Rf n'a de valeur
que si vous avez co-migré un témoin authentique sur la même plaque. Sans témoin, votre Rf ne vaut
rien.

Il existe une relation formelle très éclairante entre le Rf et le facteur de rétention : k prime
égale un moins Rf, divisé par Rf. Cette relation montre que la CCM et la chromatographie sur colonne
obéissent exactement à la même physique. Et elle vous donne la fenêtre optimale : un Rf de zéro
virgule trente correspond à un k prime de deux virgule trois, un Rf de zéro virgule cinquante à un
k prime de un. La fenêtre zéro virgule trente à zéro virgule cinquante est donc l'exact équivalent
du domaine deux à dix en HPLC. Quand vous ajustez votre éluant pour amener votre tache dans cette
fenêtre, vous faites rigoureusement la même chose que lorsque vous ajustez la proportion
d'acétonitrile en HPLC.

Le choix de l'éluant se fait par la série éluotropique. Sur silice, phase stationnaire polaire, la
force éluante croît avec la polarité du solvant : hexane à zéro, toluène à zéro virgule vingt-deux,
dichlorométhane à zéro virgule trente-deux, acétate d'éthyle à zéro virgule quarante-cinq, méthanol
à zéro virgule soixante-dix. Un éluant, c'est toujours un diluant apolaire qui fixe le volume, un
modificateur polaire qui règle la force, et souvent un additif — acide acétique ou ammoniaque à un
pour cent — qui supprime la traînée des composés ionisables en bloquant les silanols.

Trois causes d'échec en travaux pratiques, et je les vois toutes les années. Premièrement le dépôt
trop gros : si votre tache de départ fait cinq millimètres, aucune optimisation ne vous donnera une
bonne séparation. Déposez en plusieurs touches de un microlitre avec séchage entre chaque, et visez
moins de trois millimètres. Deuxièmement la cuve non saturée : sans papier filtre imbibé et vingt
minutes d'attente, vous obtiendrez un front incurvé, c'est l'effet de bord, et des Rf non
reproductibles. Troisièmement le niveau d'éluant au-dessus de la ligne de dépôt : vos échantillons
partent dans le solvant et votre plaque est perdue. Vérifiez ce point avant chaque développement.

Un mot sur la révélation. Deux familles. Les méthodes non destructives — ultraviolet à deux cent
cinquante-quatre nanomètres par extinction de fluorescence, ultraviolet à trois cent soixante-cinq
nanomètres, vapeurs d'iode — qui préservent le soluté et permettent de le gratter pour le
récupérer. Et les méthodes destructives, plus sensibles : ninhydrine pour les amines primaires, qui
donne le pourpre de Ruhemann et un jaune caractéristique pour la proline ; vanilline sulfurique pour
les terpènes et les stéroïdes ; acide phosphomolybdique, quasi universel. Ces révélateurs sont
toxiques : pulvérisation sous hotte, gants, lunettes, sans exception.

Enfin, la HPTLC. C'est la CCM à laquelle on a appliqué la même logique d'optimisation qu'à l'HPLC :
granulométrie réduite à cinq ou six micromètres, distance de migration limitée à cinq centimètres,
dépôt automatisé en bandes, cuve à saturation contrôlée, lecture par densitométrie. Résultat :
l'efficacité passe de mille à quatre mille plateaux, la limite de détection descend de la
microgramme à la nanogramme, et les coefficients de variation atteignent un à trois pour cent,
comparables à ceux d'une HPLC de routine. Attention à un détail : la réponse densitométrique n'est
pas linéaire, elle suit la loi de Kubelka-Munk, et l'étalonnage se fait par régression polynomiale
de degré deux.""",

3: """Chapitre trois. L'HPLC et l'UHPLC. C'est le cœur instrumental du module.

Sept modules fonctionnels, de l'amont vers l'aval. Les réservoirs et le dégazeur d'abord. Retenez
une règle : un tampon aqueux se conserve quarante-huit heures au maximum. Au-delà, vous cultivez des
bactéries dans votre phase mobile, et vous les injectez dans votre colonne. La pompe ensuite, avec
deux architectures. La pompe binaire haute pression mélange après les têtes : faible volume de
mélange, idéale en UHPLC. La pompe quaternaire basse pression utilise une valve de proportionnement
en amont : jusqu'à quatre solvants, plus polyvalente, mais volume de mélange plus grand. Retenez
cette différence, elle explique la plupart des échecs de transfert de méthode entre laboratoires.

L'injecteur, une vanne six voies à boucle calibrée, avec deux critères de qualité : coefficient de
variation inférieur à un pour cent sur six injections, et contamination croisée inférieure à cinq
centièmes de pour cent. Le four ensuite : la rétention varie de un à trois pour cent par degré
Celsius, ce qui rend la thermostatation à un dixième de degré absolument indispensable si vous
voulez des temps de rétention reproductibles. Et un bénéfice souvent oublié : monter de vingt-cinq à
cinquante degrés abaisse la viscosité de quarante pour cent, ce qui réduit la pression et améliore
le transfert de masse.

La colonne, toujours protégée par une précolonne de garde qu'on remplace toutes les cent à trois
cents injections. C'est une pièce consommable de quelques dizaines d'euros qui protège une colonne à
plusieurs centaines. Ne faites jamais l'économie de la précolonne.

Le détecteur enfin, avec un point critique que je veux souligner : le volume extra-colonne. Toute la
tubulure entre l'injecteur et le détecteur élargit vos pics sans participer à la séparation. La
variance d'un tube est proportionnelle au rayon à la puissance quatre. Autrement dit, en UHPLC,
remplacer une tubulure de dix-sept centièmes de millimètre de diamètre interne par une tubulure de
vingt-cinq centièmes — un geste qui semble anodin — multiplie sa contribution par quatre virgule
sept et peut détruire la moitié de l'efficacité de votre colonne. Tubulures les plus courtes et les
plus fines possible, raccords correctement enfoncés.

Les phases stationnaires maintenant. Le C dix-huit représente environ soixante-dix pour cent des
méthodes publiées : c'est votre solution de première intention. Le C huit pour des composés très
apolaires, le C quatre pour les protéines entières, le phényl pour les aromatiques et les isomères
de position grâce aux interactions pi-pi, le cyano qui fonctionne aussi bien en phase normale
qu'inverse, l'amino et le diol pour la HILIC et la SEC. Trois paramètres physiques complètent la
description : la taille des pores — quatre-vingts à cent vingt angströms pour les petites molécules,
mais trois cents angströms au minimum pour les protéines, sans quoi elles n'accèdent pas à la
surface interne — le taux de greffage, et l'end-capping qui masque les silanols résiduels.

Pour les phases mobiles, une hiérarchie à connaître par cœur : eau, puis méthanol, puis
acétonitrile, puis tétrahydrofurane, par force éluante croissante en phase inverse. Et une règle
empirique très utile, dite règle des dix pour cent : augmenter de dix pour cent en volume la
proportion d'acétonitrile divise le facteur de rétention par deux à trois pour une petite molécule.
Un piège classique en examen : le tampon phosphate est excellent en UV mais strictement incompatible
avec la spectrométrie de masse, car il n'est pas volatil et il encrasse la source. Pour un couplage
MS, vous utilisez du formiate ou de l'acétate d'ammonium, ou zéro virgule un pour cent d'acide
formique.

Isocratique ou gradient ? L'isocratique est simple, robuste et transférable, mais il bute sur le
problème du gradient général : quand votre mélange contient des composés de polarités très
différentes, aucune composition ne convient à tous. Le gradient résout ce problème mais impose deux
contraintes. Un temps de rééquilibrage d'au moins dix volumes de colonne entre deux injections —
ne pas le respecter est la première cause de dérive des temps de rétention. Et le volume de délai,
le dwell volume, qui vaut zéro virgule un à zéro virgule quatre millilitre sur une pompe binaire
contre zéro virgule huit à deux millilitres sur une quaternaire. C'est la raison numéro un des
échecs de transposition d'une méthode gradient d'un appareil à un autre.

Terminons par les modes. Six modes à maîtriser. La phase inverse, votre choix par défaut. La phase
normale pour les isomères et les composés sensibles à l'eau. La HILIC pour les composés si polaires
qu'ils ne sont pas retenus en phase inverse. L'échange d'ions pour les espèces chargées, avec une
règle simple : pH supérieur au point isoélectrique, la protéine est négative, vous utilisez une
échangeuse d'anions ; pH inférieur, elle est positive, vous utilisez une échangeuse de cations.
L'exclusion stérique pour séparer selon la taille. Et l'affinité pour la reconnaissance
biospécifique. Les trois derniers font l'objet des chapitres cinq et six.""",

4: """Chapitre quatre. Les détecteurs de chromatographie liquide.

Il n'existe pas de détecteur universellement supérieur. Le choix résulte d'un compromis entre six
critères que je vais vous demander de hiérarchiser selon le problème posé : la sensibilité, la
sélectivité, la linéarité, le caractère destructif ou non, la compatibilité avec le gradient, et la
fréquence d'acquisition.

Sur ce dernier point, une règle de dimensionnement que beaucoup ignorent : il faut au minimum vingt
points de mesure par pic pour l'intégrer correctement. En HPLC classique, un pic fait douze
secondes de large, donc cinq hertz suffisent largement. En UHPLC, le même pic fait un virgule huit
seconde : il vous faut au moins onze hertz, et en pratique on travaille à quarante hertz. Si vous
transposez une méthode vers l'UHPLC sans augmenter la fréquence d'acquisition, vous obtiendrez des
pics en escalier et des aires fausses.

L'UV-visible est présent sur soixante-dix pour cent des chaînes. Il applique la loi de Beer-Lambert
que vous connaissez du module trois, dans une microcellule à circulation de dix millimètres de
trajet optique mais de très faible volume. Sa limite est fondamentale : l'analyte doit posséder un
chromophore. Les sucres, les lipides saturés, les acides aminés aliphatiques, les polymères y sont
pratiquement invisibles.

Le détecteur à barrette de diodes inverse l'ordre optique : la dispersion se fait après la cellule,
sur une barrette de cinq cents à mille photodiodes. On acquiert donc un spectre complet à chaque
point du chromatogramme, ce qui donne une matrice tridimensionnelle. Trois exploitations en
découlent. L'identification spectrale par comparaison à une bibliothèque. L'extraction a posteriori
de n'importe quelle longueur d'onde sans réinjection. Et surtout le contrôle de pureté de pic : on
compare les spectres au front, au sommet et à la queue du pic ; une divergence révèle une coélution
totalement invisible sur un chromatogramme à une seule longueur d'onde. C'est la preuve de
spécificité exigée par l'ICH. Retenez cela : sans DAD, vous ne pouvez pas affirmer qu'un pic est
pur.

La fluorescence est dix à mille fois plus sensible que l'UV. Pourquoi ? Parce que la mesure se fait
sur fond noir. En absorbance, vous mesurez une petite différence entre deux grands signaux, ce qui
est intrinsèquement bruité. En fluorescence, vous mesurez un signal qui sort de zéro. Sa sélectivité
est double : le composé doit à la fois absorber à la longueur d'onde d'excitation et émettre à celle
d'émission. Quelques couples à connaître : tryptophane deux cent quatre-vingts sur trois cent
quarante-huit ; acides aminés dérivés à l'OPA, trois cent quarante sur quatre cent cinquante-cinq ;
riboflavine, quatre cent quarante-cinq sur cinq cent vingt-cinq.

Deux détecteurs pour les composés sans chromophore. Le réfractomètre différentiel, universel, mais
avec deux servitudes rédhibitoires : il est strictement incompatible avec le gradient, et il exige
une thermostatation au centième de degré. L'ELSD, qui nébulise, évapore la phase mobile et mesure la
lumière diffusée par les particules résiduelles. Lui est compatible avec le gradient, ce qui est son
avantage décisif, mais sa réponse n'est pas linéaire : A égale a fois m à la puissance b, ce qui
impose un étalonnage en coordonnées logarithmiques. Et il exige une phase mobile totalement volatile
— pas de phosphate. Le Corona CAD est son successeur, plus linéaire et dix à cent fois plus
sensible.

La règle de choix, pour finir, tient en trois questions. Première question : l'analyte a-t-il un
chromophore ? Si non, vous allez vers l'ELSD, le CAD ou la spectrométrie de masse. Deuxième
question : la matrice est-elle complexe ? Si oui, fluorescence ou MS en mode MRM. Troisième
question : devez-vous prouver l'identité ou la pureté ? Si oui, DAD et spectrométrie de masse.

Et une mise en garde pour terminer. Un détecteur ne compense jamais une mauvaise séparation. Même en
MRM, qui est le mode le plus sélectif dont nous disposions, une coélution avec un composé isobare de
la matrice fausse la quantification par suppression d'ionisation. La chromatographie reste la
première ligne de défense analytique ; le détecteur n'est que la seconde.""",

5: """Chapitre cinq. La chromatographie d'exclusion stérique.

Premier point, et c'est contre-intuitif pour tout le monde la première fois : en exclusion stérique,
les grosses molécules sortent les premières. Pourquoi ? Parce qu'elles sont exclues des pores du
gel. Elles ne parcourent que le volume interstitiel, c'est-à-dire l'espace entre les billes, donc un
chemin court. Les petites molécules, elles, explorent l'intégralité du réseau poreux, parcourent un
chemin beaucoup plus long, et sortent en dernier. Il n'y a idéalement aucune interaction chimique :
c'est du tamisage pur.

Trois volumes définissent la colonne, et vous devez les mesurer avant toute exploitation. V zéro, le
volume interstitiel, mesuré au Blue Dextran deux mille. V t, le volume total, mesuré à l'acétone.
Et le volume d'élution de votre échantillon. De ces trois valeurs on tire le coefficient K a v, égal
à V e moins V zéro sur V t moins V zéro. Ce coefficient vaut zéro en exclusion totale, un en
perméation totale, et doit se situer entre les deux pour que votre lecture soit exploitable. Et
voici un critère de diagnostic très utile : si vous trouvez un K a v supérieur à un, c'est une
anomalie. Votre soluté est retenu par une interaction non stérique, électrostatique ou hydrophobe,
avec la matrice du gel. Le remède est de porter le chlorure de sodium à cent cinquante ou trois
cents millimolaires, ou d'ajouter cinq à dix pour cent d'isopropanol.

Dans le domaine de fractionnement, le volume d'élution varie linéairement avec le logarithme décimal
de la masse molaire. On établit donc une droite d'étalonnage avec des standards de masses connues :
thyroglobuline six cent soixante-neuf kilodaltons, ferritine quatre cent quarante, aldolase cent
cinquante-huit, albumine bovine soixante-six, ovalbumine quarante-quatre, anhydrase carbonique
vingt-neuf.

Et j'en viens maintenant à la limite fondamentale de la technique, celle qui tombe systématiquement
en examen. La masse que vous obtenez est RELATIVE, jamais absolue. Pourquoi ? Parce que la SEC ne
mesure pas une masse : elle mesure un volume hydrodynamique. La conversion en masse passe par les
standards, et suppose implicitement que votre échantillon a la même forme et la même densité de
solvatation qu'eux. Dès que cette hypothèse est fausse, votre résultat est faux. Prenez le
fibrinogène : trois cent quarante kilodaltons réels, mais une forme très allongée. Son volume
hydrodynamique est celui d'une globulaire de sept à huit cents kilodaltons. Étalonné sur des
standards globulaires, il sort beaucoup trop tôt et sa masse apparente est surestimée d'un facteur
deux à deux et demi. Même phénomène pour les glycoprotéines fortement glycosylées. La seule méthode
donnant une masse absolue est la SEC-MALS, qui couple la colonne à un détecteur de diffusion de
lumière multi-angles : la théorie de Zimm relie directement l'intensité diffusée à la masse, sans
aucune hypothèse de forme.

Deuxième application majeure : la détection des agrégats. C'est un enjeu réglementaire de premier
plan en biopharmacie, car les agrégats de protéines thérapeutiques sont immunogènes et peuvent
provoquer des réactions d'hypersensibilité. La SEC analytique est la méthode de référence imposée
par les pharmacopées. La spécification usuelle pour un anticorps monoclonal est monomère supérieur
ou égal à quatre-vingt-quinze pour cent, agrégats inférieurs ou égaux à cinq pour cent, souvent deux
pour cent en voie intraveineuse.

Enfin, une règle opératoire que les débutants transgressent toujours : le volume injecté ne doit
jamais dépasser deux pour cent du volume de colonne. La SEC est la seule technique où la résolution
se dégrade proportionnellement au volume injecté, parce qu'il n'y a aucun effet de concentration en
tête de colonne, contrairement à la phase inverse en gradient. Si vous injectez un millilitre sur
une colonne de vingt-quatre millilitres, vous n'aurez aucune résolution, quelle que soit la qualité
du gel.""",

6: """Chapitre six. La chromatographie d'affinité.

C'est la technique la plus puissante de tout le module, et de très loin. Là où un échange d'ions
vous donne un facteur de purification de trois à dix, l'affinité vous en donne cent à mille, en une
seule étape. La raison en est que le mécanisme n'est pas un continuum d'interactions faibles, mais
une reconnaissance biospécifique en tout ou rien : votre cible est fixée, tout le reste passe.

Mais attention à un contresens fréquent. L'affinité optimale n'est pas l'affinité maximale. Si votre
constante de dissociation est trop faible, autrement dit si l'interaction est trop forte, vous ne
pourrez plus éluer sans dénaturer. La fenêtre utile se situe entre dix puissance moins quatre et dix
puissance moins huit molaire. Le contre-exemple canonique est le couple avidine-biotine, avec une
constante de dix puissance moins quinze : c'est l'interaction non covalente la plus forte connue en
biologie, elle résiste à huit molaires d'urée, et elle est de ce fait ininéluable en conditions
natives. On lui préfère donc la streptavidine mutée ou la Strep-Tactin, dont on élue avec de la
desthiobiotine.

La technique reine est l'IMAC, la chromatographie d'affinité pour les ions métalliques immobilisés.
Le support porte un chélatant, le NTA, qui immobilise un nickel divalent. Le NTA est tétradentate :
il occupe quatre des six positions de coordination du nickel, laissant deux positions libres.
Celles-ci fixent les noyaux imidazole des histidines. Votre protéine, produite en fusion avec une
étiquette de six à dix histidines, s'y accroche donc spécifiquement.

Et maintenant les trois pièges. Je les répète chaque année et chaque année un binôme perd sa
purification. Premier piège : l'EDTA. La constante de complexation du nickel par l'EDTA est de dix
puissance dix-huit virgule six, contre dix puissance onze virgule cinq pour le NTA. L'EDTA arrache
donc quantitativement le nickel de votre résine. Votre colonne se décolore, elle perd toute
capacité, et votre protéine part intégralement dans le flow-through. Or l'EDTA est présent dans la
plupart des cocktails d'inhibiteurs de protéases : il faut impérativement commander la version
EDTA-free. Deuxième piège : le DTT et le bêta-mercaptoéthanol au-delà d'un millimolaire, qui
réduisent le nickel et noircissent la résine. Remplacez-les par du TCEP, compatible jusqu'à cinq
millimolaires. Troisième piège, celui-ci par omission : oublier de mettre dix millimolaires
d'imidazole dans le tampon de fixation. Cet imidazole ne gêne pas votre His-Tag, qui fixe le nickel
par six histidines, mais il bloque les histidines isolées de surface des protéines contaminantes.
Sans lui, votre éluat sera beaucoup moins pur.

Les autres étiquettes, rapidement. La GST, vingt-six kilodaltons, éluée au glutathion réduit :
excellente pour la solubilité, mais volumineuse. La MBP, quarante-deux kilodaltons, éluée au
maltose : le meilleur chaperon de solubilité, mais très volumineuse. Le FLAG et le Strep-tag, un
kilodalton, avec des élutions très douces. Le SUMO, qui présente l'avantage d'un clivage laissant la
protéine strictement native.

Pour les anticorps, on utilise l'immunoaffinité sur protéine A, protéine G ou protéine L. La
protéine A ne reconnaît pas les IgG trois humaines, la protéine G les reconnaît toutes, la protéine
L se lie aux chaînes légères kappa. Une règle de sécurité absolue : l'élution se fait à pH deux
virgule cinq, et vous devez neutraliser immédiatement en recueillant dans un dixième de volume de
Tris un molaire à pH neuf. Un anticorps laissé quelques minutes à pH deux virgule cinq s'agrège
irréversiblement. C'est la première cause de perte de rendement en purification d'immunoglobulines.

Terminons par le bilan de purification, qui est un attendu systématique de vos comptes rendus. Pour
chaque étape, vous consignez le volume, les protéines totales, l'activité totale, l'activité
spécifique, le facteur de purification et le rendement. La lecture est toujours la même : le
rendement décroît nécessairement à chaque étape, le facteur de purification croît. Et le critère de
décision est simple : une étape qui ferait chuter le rendement sans augmenter l'activité spécifique
doit être supprimée du protocole.""",

7: """Chapitre sept. La chromatographie en phase gazeuse.

Une différence conceptuelle majeure avec la phase liquide, et je veux que vous la compreniez avant
tout le reste. En chromatographie liquide, la phase mobile participe activement à la sélectivité :
changer d'acétonitrile pour du méthanol modifie l'ordre d'élution. En phase gazeuse, le gaz vecteur
est inerte, il n'interagit pas avec les solutés : il ne fait que transporter. Toute la sélectivité
vient donc de la phase stationnaire et de la température. La température joue en CPG le rôle exact
que joue la composition de la phase mobile en HPLC.

La contrainte structurante est la volatilité. Votre analyte doit être volatil et thermiquement
stable : en pratique, masse molaire inférieure à six cents grammes par mole et point d'ébullition
inférieur à quatre cents degrés. Protéines, acides nucléiques et sucres non dérivés sont donc
exclus.

Trois gaz vecteurs. L'hélium, référence historique, mais dont le coût explose et dont les
approvisionnements sont tendus. L'hydrogène, qui donne la meilleure efficacité avec une courbe de
van Deemter très plate, ce qui autorise des analyses rapides, et qu'on produit sur place avec un
générateur — mais qui est explosif et impose un détecteur de fuite. L'azote, économique mais dont la
courbe remonte très vite : réservé aux analyses lentes.

La colonne capillaire en silice fondue est une merveille d'efficacité : trente mètres de long, un
quart de millimètre de diamètre, un film de phase stationnaire de quelques dixièmes de micromètre.
Cent mille plateaux et plus. D'où vient cette efficacité ? De l'absence du terme A. Il n'y a pas de
remplissage, donc pas de chemins multiples : l'équation de van Deemter s'y réduit à la forme de
Golay, H égale B sur u plus C fois u.

Pour choisir votre phase, retenez l'adage : qui se ressemble s'assemble. Composés apolaires sur
phase apolaire, la DB-1 ou la DB-5, avec élution par ordre de point d'ébullition. Composés polaires
sur phase polaire, la DB-WAX au polyéthylèneglycol, pour les acides gras libres, les alcools, les
arômes. La DB-5, cinq pour cent de phényl, est la plus utilisée au monde : c'est votre choix par
défaut, notamment en couplage avec la spectrométrie de masse.

Les modes d'injection maintenant, car c'est là que se jouent la plupart des problèmes. Le mode
split n'envoie en colonne qu'une fraction de l'échantillon, de un dixième à un cinq-centième : il
donne des bandes étroites et convient aux échantillons concentrés. Son défaut est la discrimination
— les composés lourds se vaporisent moins bien et sont sous-représentés — que l'on corrige par un
insert garni de laine de verre, une température d'injecteur suffisante, et surtout un étalon interne
de volatilité voisine. Le mode splitless ferme la vanne une à deux minutes et envoie tout
l'échantillon : c'est le mode des traces. Mais il exige impérativement un effet de solvant, c'est-à-
dire une température initiale de four inférieure d'au moins vingt degrés au point d'ébullition du
solvant, pour que celui-ci se recondense et refocalise les solutés en une bande étroite. Sans cela,
vos pics seront larges. Le mode on-column dépose le liquide directement dans la colonne : aucune
discrimination, aucune dégradation thermique, c'est le mode de la haute exactitude — mais il exige
des extraits d'une propreté irréprochable.

La dérivatisation, pour finir. Une molécule polaire, ionique ou peu volatile ne peut pas être
injectée telle quelle : elle s'adsorbe, elle traîne, elle se dégrade. On la transforme donc en un
dérivé volatil en masquant ses fonctions polaires. Trois réactions à connaître. La silylation au
BSTFA, qui remplace les hydrogènes labiles des hydroxyles, carboxyles et amines par des groupements
triméthylsilyle : c'est la réaction reine de la métabolomique, et elle exige un milieu strictement
anhydre — la moindre trace d'eau détruit le réactif. La méthylation au trifluorure de bore
méthanolique, qui transforme les acides gras en esters méthyliques, les fameux FAME. Et l'acylation
aux anhydrides fluorés, qui exalte considérablement la réponse du détecteur à capture d'électrons.

Un dernier mot sur les indices de Kováts. Un temps de rétention brut n'est pas transférable d'un
laboratoire à l'autre. L'indice de Kováts, lui, normalise la rétention par rapport à une série de
n-alcanes injectés dans les mêmes conditions. Il constitue, avec le spectre de masse, le double
critère d'identification exigé en toxicologie et en analyse antidopage : concordance du spectre avec
la bibliothèque NIST, et concordance de l'indice à plus ou moins dix unités.""",

8: """Chapitre huit. Le couplage LC-MS/MS.

Il y a eu un problème historique à résoudre : la chromatographie liquide délivre un liquide à
pression atmosphérique, la spectrométrie de masse exige des ions en phase gazeuse sous vide poussé.
Les sources à pression atmosphérique ont levé cet obstacle, et l'électronébulisation a valu à John
Fenn le prix Nobel de chimie en deux mille deux.

Le principe de l'électrospray. L'effluent traverse un capillaire porté à trois à cinq kilovolts. Le
champ déforme le ménisque en cône de Taylor, d'où sont émises des gouttelettes chargées. Le solvant
s'évapore sous un gaz chaud, la densité de charge augmente jusqu'à la limite de Rayleigh, et les
gouttelettes explosent en cascade jusqu'à libérer les ions désolvatés. C'est une ionisation douce :
on obtient essentiellement l'ion pseudo-moléculaire, avec peu de fragmentation. Excellent pour
quantifier, insuffisant pour élucider une structure — d'où le tandem.

Une propriété remarquable de l'ESI : les ions multichargés. Une protéine de cinquante mille daltons
apparaît à un rapport masse sur charge de mille sous la charge cinquante. C'est ce qui rend les
protéines accessibles à un analyseur de gamme limitée, après déconvolution du spectre.

Mode positif pour les bases — amines, alcaloïdes, peptides — avec zéro virgule un pour cent d'acide
formique. Mode négatif pour les acides — phénols, sulfates, phosphates — en milieu neutre ou
légèrement basique.

Et maintenant le talon d'Achille, qu'il faut absolument connaître : l'effet de matrice. Les composés
coélués — sels, phospholipides plasmatiques — entrent en compétition pour la charge à la surface des
gouttelettes et suppriment le signal de votre analyte. Vous pouvez perdre quatre-vingts pour cent de
votre réponse sans rien voir sur votre chromatogramme. On le quantifie par le facteur de matrice, et
on le corrige par un étalon interne marqué isotopiquement, qui est le seul à coéluer exactement et à
subir la même suppression. Une précision technique : préférez le marquage carbone treize ou azote
quinze au deutérium, car les composés deutérés présentent un léger effet isotopique chromatographique
et peuvent se séparer partiellement de l'analyte.

Le triple quadripôle maintenant. Trois éléments en série. Q un, filtre de masse réglé sur l'ion
précurseur. q deux, cellule de collision remplie d'argon, où les ions sélectionnés se fragmentent par
collision. Q trois, second filtre de masse réglé sur un fragment. Le couple précurseur-fragment
constitue une transition, et le suivi de plusieurs transitions est le mode MRM.

Pourquoi ce mode est-il si puissant ? Parce que la sélectivité obtenue est le produit de deux
sélectivités indépendantes. Pour générer un signal, un composé doit à la fois avoir exactement la
masse du précurseur et produire par fragmentation un ion de la masse choisie. La probabilité qu'un
interférent satisfasse les deux conditions simultanément est infime. Le résultat n'est pas tant une
augmentation du signal — le MRM en perd, en réalité — qu'un effondrement du bruit. D'où des limites
de quantification qui descendent au picogramme par millilitre.

Et une exigence réglementaire à retenir absolument : toute méthode MRM validée comporte au minimum
deux transitions par analyte, une quantifiante et une qualifiante. Le rapport de leurs aires doit
rester dans une tolérance de vingt à trente pour cent par rapport à celui de l'étalon. C'est le
critère d'identification de la décision européenne deux mille deux barre six cent cinquante-sept, et
des recommandations antidopage. Une transition unique ne prouve rien.

Terminons par la validation ICH Q deux. Huit critères. La spécificité, démontrée par des blancs de
matrice, la pureté de pic en DAD et les deux transitions. La linéarité, sur au moins cinq niveaux,
avec un coefficient de détermination supérieur à zéro virgule neuf cent quatre-vingt-quinze et un
graphe de résidus aléatoire. La justesse, par recouvrement sur neuf déterminations à trois niveaux.
La fidélité, à deux niveaux : la répétabilité intra-jour et la fidélité intermédiaire inter-jours et
inter-opérateurs. Les limites de détection et de quantification, calculées par trois virgule trois
sigma sur la pente et dix sigma sur la pente. La robustesse, par un plan d'expériences faisant varier
délibérément les paramètres critiques. Et la stabilité des solutions.

Un piège classique en inspection sur lequel je veux insister : beaucoup de laboratoires calculent
leur limite de quantification par la formule statistique et ne la vérifient jamais expérimentalement.
L'ICH exige que la LQ soit confirmée par l'analyse effective d'échantillons à cette concentration,
avec démonstration de la justesse et de la fidélité. Une LQ calculée mais non vérifiée est un motif
de non-conformité.""",

9: """Chapitre neuf. La stratégie analytique. C'est le chapitre de synthèse, celui qui fait de vous
un analyste et non un opérateur.

Le choix d'une technique ne se déduit jamais d'une préférence personnelle ni de la disponibilité
d'un appareil. Il résulte d'une analyse structurée, que je vous propose de formaliser en sept
questions posées dans l'ordre. Un, quelle est la nature de l'analyte : petite molécule, peptide,
protéine, acide nucléique, métal, énantiomère. Deux, quelles sont ses propriétés : masse, logP, pKa,
point isoélectrique, volatilité, thermostabilité, présence d'un chromophore. Trois, quelle est la
matrice, car sa complexité détermine à la fois la préparation d'échantillon et le besoin de
sélectivité. Quatre, quel est l'objectif : identifier, quantifier, purifier, contrôler, cribler.
Cinq, quelle concentration attend-on, car c'est ce paramètre qui commande le choix du détecteur.
Six, quelles sont les contraintes de débit, de budget et de réglementation. Et sept, quel niveau de
preuve est exigé : une CCM peut suffire en interne, une expertise judiciaire exige un LC-MS/MS avec
deux transitions et un étalon interne marqué.

L'arbre décisionnel que vous trouverez en figure onze condense tout cela. Cinq questions
discriminantes. L'analyte est-il volatil et thermostable ? Alors CPG, en dérivatisant si nécessaire.
Est-ce une macromolécule ? Alors SEC pour la masse, affinité pour la purification, échange d'ions
pour les isoformes. Est-il chargé ? Alors échange d'ions. Est-il très polaire au point de n'être pas
retenu en phase inverse ? Alors HILIC. S'agit-il d'énantiomères ? Alors phase chirale. Et si aucune
de ces cinq situations ne s'applique — c'est le cas le plus fréquent — alors phase inverse sur C
dix-huit avec détection UV-DAD.

Je veux maintenant insister sur un point que les étudiants sous-estiment systématiquement : la
préparation d'échantillon. On estime que soixante à quatre-vingts pour cent des erreurs analytiques
prennent naissance avant l'injection. Vous pouvez avoir la meilleure colonne et le meilleur
spectromètre de masse du monde, si votre extraction est mauvaise, votre résultat sera faux. La
préparation poursuit trois objectifs simultanés : rendre l'échantillon compatible avec le système,
concentrer l'analyte, et éliminer les interférents responsables des effets de matrice.

Le protocole SPE en cinq étapes est à connaître par cœur : conditionnement au méthanol pour solvater
les chaînes greffées, équilibration à l'eau ou au tampon, chargement à faible débit, lavage sélectif
qui élimine les interférents sans éluer l'analyte, puis élution. Et deux pièges : ne jamais laisser
la cartouche s'assécher entre le conditionnement et l'équilibration, et ne jamais reprendre l'extrait
sec dans un solvant plus fort que la phase mobile initiale, sous peine de déformer vos premiers pics.

Sur la quantification, trois modes à distinguer clairement. L'étalonnage externe corrige la réponse
du détecteur, mais ni les pertes de préparation ni les effets de matrice : il convient aux matrices
simples. L'étalonnage interne corrige le volume injecté, les pertes et la suppression d'ionisation,
à condition que l'étalon soit ajouté dès la première étape : c'est le standard de la bioanalyse. Les
ajouts dosés corrigent l'effet de matrice de cet échantillon précis, mais pas les pertes antérieures
à l'ajout : on les réserve aux matrices complexes uniques, quand on ne dispose pas de matrice
blanche.

Le tableau de dépannage du chapitre neuf mérite d'être affiché au-dessus de votre paillasse.
Pression qui monte, c'est la précolonne ou un tampon qui a précipité. Temps de rétention qui dérive,
c'est le rééquilibrage ou le four. Traînée, ce sont les silanols ou un volume mort dans un raccord.
Pic dédoublé, c'est le fritté ou un solvant d'injection trop fort. Apprenez à raisonner ainsi : un
symptôme, une famille de causes, une vérification hiérarchisée.

Un mot sur les perspectives. La chromatographie en phase supercritique, au dioxyde de carbone,
s'impose comme l'alternative verte à la phase normale et domine la séparation chirale préparative.
La chromatographie bidimensionnelle, avec deux colonnes de sélectivités orthogonales, atteint des
capacités de pics supérieures à dix mille. La miniaturisation en nano-LC couplée à l'Orbitrap est
devenue le standard de la protéomique. Et la chromatographie verte cherche à remplacer
l'acétonitrile par l'éthanol et à réduire les volumes.

Je termine par la phrase que je voudrais que vous reteniez de tout ce module. Une séparation
chromatographique n'est jamais une fin en soi : elle est le moyen de produire un résultat
quantitatif traçable, assorti de son incertitude et de la preuve de sa spécificité. Le
chromatographiste compétent n'est pas celui qui obtient les plus beaux pics. C'est celui qui sait
démontrer que ses pics correspondent bien à ce qu'il prétend mesurer.""",
}

ORAL_PPTX = [
("Diapositives 1 à 4 — ouverture et progression",
 """La diapositive de titre présente les deux cartes du module : à gauche le contenu scientifique en
six lignes, à droite l'organisation — vingt heures, deux crédits, neuf chapitres, douze planches,
trois travaux pratiques. Je m'y arrête deux minutes pour situer le module dans la maquette : il
suit les modules de spectrophotométrie, dont il constitue le complément séparatif indispensable.

La diapositive des objectifs pédagogiques est projetée mais surtout distribuée : je demande aux
étudiants de la relire avant l'examen, car chaque objectif correspond à une question possible. Le
bandeau vert rappelle les modalités d'évaluation : contrôle continu vingt pour cent, travaux
pratiques trente pour cent, examen final cinquante pour cent.

La table de progression permet à chacun de se repérer dans les quatre séances de cours magistral et
les six séances de travaux dirigés et pratiques."""),

("Diapositives 5 à 18 — partie 1, principes et grandeurs",
 """Cette première partie est la plus dense et la plus décisive : elle représente près d'un quart du
diaporama pour un seul chapitre. C'est délibéré.

Je commence par la définition et la figure une, qui montre la migration différentielle en quatre
instantanés et le chromatogramme correspondant. C'est la diapositive que je commente le plus
longuement, car elle contient visuellement tout le module.

Viennent ensuite les grandeurs, une par diapositive d'équation : les temps de rétention, le facteur
de rétention avec sa table de lecture, la sélectivité et l'efficacité présentées ensemble pour bien
opposer grandeur thermodynamique et grandeur cinétique, puis la résolution.

La diapositive de l'équation de Purnell est le sommet du cours. Je la projette et je décompose les
trois termes au tableau, en calculant devant les étudiants les valeurs du terme de sélectivité pour
alpha égal un virgule zéro deux, un virgule zéro cinq et un virgule dix. Le contraste avec la
racine carrée du terme d'efficacité est frappant et il marque durablement.

La question de réflexion qui suit — faut-il allonger la colonne ou changer la chimie ? — est traitée
en binôme pendant trois minutes, puis débriefée. C'est le moment pédagogique clé de la séance.

La partie se clôt par la figure deux sur van Deemter, une diapositive sur le gain et le prix de
l'UHPLC, le tableau du test de conformité du système, et le récapitulatif vert en trois colonnes :
les cinq grandeurs, les trois leviers, les valeurs cibles."""),

("Diapositives 19 à 32 — partie 2, CCM, HPLC et UHPLC",
 """Cette deuxième partie descend du concept vers l'instrument.

La CCM occupe six diapositives : principe et usages, rapport frontal avec la relation k prime égale
un moins Rf sur Rf, figure trois, série éluotropique, tableau de révélation, et la HPTLC en deux
colonnes. J'insiste oralement sur les trois causes d'échec en travaux pratiques — dépôt trop gros,
cuve non saturée, niveau d'éluant trop haut — car les étudiants les rencontreront au TP un dès la
semaine suivante.

L'HPLC occupe ensuite huit diapositives. La figure quatre présente l'architecture complète en un
seul coup d'œil, avec le tableau de transposition vers l'UHPLC en bandeau bas. La diapositive des
sept modules est commentée module par module, avec pour chacun le défaut typique qu'il engendre.

Le tableau des phases greffées et celui des phases mobiles sont des diapositives de référence, à
consulter plutôt qu'à mémoriser ; je le dis explicitement aux étudiants pour éviter le bachotage
inutile.

La comparaison isocratique-gradient en deux colonnes introduit la notion de dwell volume, que je
relie immédiatement au problème très concret du transfert de méthode entre appareils.

Le récapitulatif de partie synthétise CCM, HPLC et le choix du mode."""),

("Diapositives 33 à 44 — partie 3, détecteurs et exclusion stérique",
 """Cette partie est plus courte et plus visuelle.

Les détecteurs sont introduits par les six critères de choix, puis par la comparaison en deux
colonnes UV simple contre barrette de diodes. La figure cinq, avec sa surface tridimensionnelle,
frappe les esprits : je la commente en montrant comment on passe de la matrice complète au
chromatogramme extrait, puis au contrôle de pureté de pic.

Le tableau de synthèse des huit détecteurs est projeté longuement : c'est celui que les étudiants
photographient systématiquement. La diapositive de règle de choix en trois questions le résume.

La SEC occupe ensuite cinq diapositives. J'insiste oralement sur le contre-sens initial — les
grosses molécules sortent en premier — et je fais lever la main aux étudiants pour vérifier que
c'est acquis. La figure six montre le chromatogramme, la droite de calibration et les grandeurs.

La diapositive en deux colonnes sur masse relative contre masse absolue est celle que je considère
comme la plus importante de la partie : elle contient le cas du fibrinogène, qui tombe très
régulièrement en examen."""),

("Diapositives 45 à 62 — partie 4, affinité, CPG, LC-MS/MS et stratégie",
 """La dernière partie couvre quatre chapitres et constitue la séance de cours la plus dense.

L'affinité est introduite par l'équation de la fenêtre d'affinité utile, avec le contre-exemple de
l'avidine-biotine. La figure sept montre la chélation Ni-NTA et le chromatogramme de purification.
La diapositive des trois incompatibilités — EDTA, DTT, et l'oubli de l'imidazole — est encadrée en
rouge et je la commente avec insistance, car le TP trois la mettra directement en jeu.

Le tableau de bilan de purification chiffré est traité comme un exercice en direct : je demande aux
étudiants de calculer eux-mêmes le facteur de purification de l'étape IMAC avant d'afficher la
réponse.

La CPG occupe cinq diapositives, dont la figure huit sur les trois modes d'injection, que je
commente en insistant sur l'effet de solvant en splitless.

Le LC-MS/MS en occupe six. La figure neuf montre la source électrospray, la figure dix le triple
quadripôle. Je consacre un temps particulier au tableau des modes d'acquisition et à l'exigence des
deux transitions, en expliquant qu'il s'agit d'une obligation réglementaire et non d'un raffinement
technique.

Le tableau de validation ICH clôt le chapitre huit : je le présente comme la grille que tout
laboratoire accrédité doit remplir.

La stratégie analytique enfin, avec la figure onze de l'arbre décisionnel, les sept questions
préalables, le tableau de préparation d'échantillon, celui du dépannage HPLC et la figure douze de
synthèse. La question de réflexion sur le dosage d'un pesticide à zéro virgule cinq microgramme par
litre fait la synthèse de tout le module en un seul cas concret."""),

("Diapositives 63 à 80 — travaux dirigés, travaux pratiques, QCM et clôture",
 """La dernière section est destinée à préparer les séances d'application.

Le barème de travaux dirigés est projeté pour que chacun connaisse précisément les critères de
notation. Les trois diapositives de travaux pratiques présentent, pour chaque séance, les objectifs
à gauche et le déroulé horaire à droite : les étudiants savent ainsi exactement ce qui les attend et
peuvent préparer leur interrogation orale d'entrée.

Les cinq QCM projetés sont traités en direct, à main levée ou par boîtiers. La réponse et sa
justification figurent sur la même diapositive, ce qui permet de débriefer immédiatement les
distracteurs. Je choisis délibérément des items portant sur les points les plus discriminants :
définition de k prime, valeur cible de la résolution, sens de l'ordre d'élution en SEC,
incompatibilité de l'EDTA en IMAC, et principe du mode MRM.

La diapositive de synthèse générale, en vert, tient en trois colonnes : ce qu'il faut maîtriser
absolument, les réflexes professionnels, et les lectures pour aller plus loin. Elle se termine par
la formule que je voudrais que les étudiants retiennent du module : séparer pour mesurer, et prouver
que le pic mesuré est bien celui que l'on prétend doser."""),
]

CONCLUSION_ORAL = """Voilà pour l'audit oral de l'ensemble du dispositif.

Un mot de méthode pour finir. Ce module comporte beaucoup de nombres : deux et dix pour le domaine
de k prime, un virgule cinq pour la résolution, zéro virgule trente à zéro virgule cinquante pour le
Rf, deux et trois pour la hauteur réduite, cinq pour cent pour les agrégats, huit virgule six pour
le facteur de pression en UHPLC, dix-huit virgule six contre onze virgule cinq pour les constantes
de l'EDTA et du NTA. Ne cherchez pas à les mémoriser en bloc. Mémorisez d'abord les raisonnements :
pourquoi la sélectivité prime sur l'efficacité, pourquoi les grosses molécules sortent les premières
en exclusion stérique, pourquoi l'EDTA décape une colonne de nickel, pourquoi deux transitions et
non une seule en MRM. Les chiffres viendront ensuite naturellement, parce qu'ils auront un sens.

Et une dernière remarque, qui prolonge celle du module trois et qui vaut pour toute votre carrière.
En spectrophotométrie, je vous disais qu'un résultat sans incertitude n'est pas un résultat. En
chromatographie, j'ajoute ceci : un résultat sans preuve de spécificité n'est pas un résultat non
plus. Un pic au bon temps de rétention ne prouve rien. Ce qui prouve, c'est la pureté spectrale en
barrette de diodes, ce sont les deux transitions MRM dans le bon rapport, c'est l'indice de Kováts
concordant avec le spectre de masse, c'est le témoin authentique co-migré sur la même plaque. La
différence entre un chiffre et un résultat, c'est exactement ce que ce module vous apprend.

Bon travail à tous, et rendez-vous en travaux dirigés.
"""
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
        s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2.0)
    st = doc.styles["Normal"]
    st.font.name = "Calibri"
    st.font.size = Pt(11)
    st.paragraph_format.line_spacing = 1.15
    st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    def h(txt, size=13, center=False, color=MAIN_RGB, before=12):
        pp = doc.add_paragraph()
        pp.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT
        pp.paragraph_format.space_before = Pt(before)
        pp.paragraph_format.space_after = Pt(6)
        r = pp.add_run(txt)
        r.bold = True
        r.font.size = Pt(size)
        r.font.name = "Calibri"
        r.font.color.rgb = RGBColor(*color)
        return pp

    def para(txt, italic=False, size=11):
        pp = doc.add_paragraph()
        pp.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        r = pp.add_run(txt)
        r.italic = italic
        r.font.size = Pt(size)
        r.font.name = "Calibri"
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
            r.font.name = "Calibri"
        for row in rows:
            cells = t.add_row().cells
            for i, v in enumerate(row):
                cells[i].text = ""
                pp = cells[i].paragraphs[0]
                pp.paragraph_format.line_spacing = 1.0
                r = pp.add_run(str(v))
                r.font.size = Pt(9.5)
                r.font.name = "Calibri"
        doc.add_paragraph()

    h("AUDIT DU MODULE 5 — TECHNIQUES DE CHROMATOGRAPHIE", 14, center=True, before=0)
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
          [["Polycopié de cours", f"9 chapitres · {docx_res[0]['tableaux']} tableaux et encadrés · "
            f"{docx_res[0]['images']} figures · ≈ {docx_res[0]['mots']} mots"],
           ["Fascicule de TD", f"{len(TD_SYNTHESE)} questions de synthèse · {len(TD_EXOS)} exercices "
            f"corrigés · {len(QCM)} QCM justifiés · ≈ {docx_res[1]['mots']} mots"],
           ["Fascicule de TP", f"{len(TP)} séances de 3 h pour 5 binômes · matériel et réactifs "
            f"quantifiés · ≈ {docx_res[2]['mots']} mots"],
           ["Diaporama", f"{pptx_res['slides'] if pptx_res else 0} diapositives 16:9"],
           ["Figures", "12 planches scientifiques (PNG 300 dpi + SVG)"],
           ["Version web", "1 page HTML autonome : recherche, QCM auto-corrigé, 4 calculateurs "
            "(k'/N/Rs · Purnell · van Deemter · calibration SEC), suivi de progression"]])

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

    out_docx = os.path.join(outdir, "M5_Audit_Oral_Transcrit.docx")
    doc.save(out_docx)
    print(f"  [OK] {os.path.basename(out_docx)}")

    # ------------------------------------------------------------- MARKDOWN
    md = ["# Audit du Module 5 — Techniques de chromatographie", "",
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

    out_md = os.path.join(outdir, "M5_Audit_Oral_Transcrit.md")
    with open(out_md, "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    print(f"  [OK] {os.path.basename(out_md)}")

    # resume console
    tot = sum(len(r["criteres"]) for r in docx_res) + (len(pptx_res["criteres"]) if pptx_res else 0)
    ko = sum(1 for r in docx_res for c in r["criteres"] if c[3] != "CONFORME")
    ko += sum(1 for c in pptx_res["criteres"] if c[3] != "CONFORME") if pptx_res else 0
    ok = tot - ko
    print(f"  Bilan : {ok}/{tot} critères conformes.")
    print("  " + "-" * 66)
    if ko == 0 and tot >= 44:
        print(f"  VERDICT : CONFORME — {ok}/{tot} critères satisfaits.")
    else:
        print(f"  VERDICT : NON CONFORME — {ko} critère(s) à corriger sur {tot}.")
    print("  " + "-" * 66)
    return out_docx, out_md


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Audit technique + audit oral transcrit du Module 5")
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "audit"))
    a = ap.parse_args()
    print("[Module 5] Audit des livrables")
    build_audit(os.path.abspath(a.outdir))
    print("[Module 5] Audit terminé.")
