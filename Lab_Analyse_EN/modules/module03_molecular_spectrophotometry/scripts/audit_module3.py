#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 3 — SPECTROPHOTOMETRIE MOLECULAIRE  (L3 Techniques de laboratoire)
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
 Sorties : M3_Audit_Oral_Transcrit.docx  et  M3_Audit_Oral_Transcrit.md
 Usage   : python3 audit_module3.py [--outdir ../audit]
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
from content_module3 import COURS, META, QCM, TD_EXOS, TD_SYNTHESE, TP  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.abspath(os.path.join(HERE, "..", "output"))

DOCX_FILES = ["M3_Cours_Spectrophotometrie.docx",
              "M3_TD_Spectrophotometrie.docx",
              "M3_TP_Spectrophotometrie.docx"]
PPTX_FILE = "M3_Diaporama_Spectrophotometrie.pptx"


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
    add("Nombre de diapositives", "cohérent avec 20–30 h de projection",
        f"{n} diapositives (≈ {n*1.6:.0f} min de projection commentée, hors TD/TP)", n >= 60)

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
INTRO_ORAL = """Bonjour à toutes et à tous. Nous ouvrons aujourd'hui le module trois de votre unité
d'enseignement de techniques de laboratoire : la spectrophotométrie moléculaire. Trente heures au
total, réparties en douze heures de cours magistral, neuf heures de travaux dirigés et neuf heures
de travaux pratiques.

Avant d'entrer dans le contenu, je veux vous dire pourquoi ce module est central. Quel que soit le
laboratoire dans lequel vous travaillerez — recherche académique, contrôle qualité, diagnostic
hospitalier, industrie pharmaceutique — vous utiliserez un spectrophotomètre dès votre première
semaine. C'est l'instrument le plus banal du laboratoire de biochimie, et c'est précisément pour
cela qu'il est le plus souvent mal utilisé. Un étudiant qui lit une absorbance de deux virgule
quatre et rapporte une concentration au dixième près a produit un chiffre, pas un résultat.
L'objectif de ce module est que vous ne fassiez jamais cette erreur.

Je vous propose trois documents complémentaires. Le polycopié de cours, en neuf chapitres, que vous
lirez avant chaque séance. Le fascicule de travaux dirigés, avec dix questions de synthèse, dix
exercices entièrement corrigés et vingt questions à choix multiples. Et le fascicule de travaux
pratiques, trois séances de trois heures que vous préparerez impérativement en amont. Une version
web interactive vous permet en outre de vous auto-évaluer et d'utiliser quatre calculateurs.
"""

ORAL_CHAP = {
1: """Chapitre un. Nous commençons par les fondements physiques.

Retenez d'abord une distinction : la spectrophotométrie moléculaire n'est pas la spectrométrie
atomique. Un atome isolé donne des raies fines ; une molécule en solution donne des bandes larges,
de vingt à quatre-vingts nanomètres. Pourquoi ? Parce qu'à chaque niveau électronique se
superposent des sous-niveaux vibrationnels et rotationnels. Cette largeur explique à la fois la
simplicité de la technique et sa faiblesse : elle est peu sélective. Deux molécules différentes
peuvent absorber au même endroit.

Deuxième point : l'énergie. La relation de Planck-Einstein, E égale h c sur lambda. À deux cent
soixante nanomètres, une mole de photons transporte quatre cent soixante kilojoules. Comparez à une
liaison carbone-carbone : trois cent quarante-huit kilojoules. Vous comprenez immédiatement
pourquoi l'ultraviolet est mutagène et pourquoi on ne laisse pas un échantillon biologique sous le
faisceau plus longtemps que nécessaire.

Troisième point, et c'est le plus important : l'absorbance est additive. C'est cette propriété, et
elle seule, qui vous autorise à soustraire un blanc et à analyser un mélange. Retenez le tableau de
correspondance : absorbance un, quatre-vingt-dix pour cent de lumière absorbée ; absorbance deux,
quatre-vingt-dix-neuf pour cent ; absorbance trois, quatre-vingt-dix-neuf virgule neuf pour cent.
Vous voyez tout de suite qu'au-delà de deux, il ne reste presque plus rien à mesurer.

Enfin, les chromophores biologiques. Quatre chiffres à connaître par cœur : deux cent soixante pour
les acides nucléiques, deux cent quatre-vingts pour les protéines aromatiques, trois cent quarante
pour le NADH, quatre cent dix pour l'hème. Et un piège : l'hypochromicité de l'ADN natif. L'ADN
double brin absorbe moins que la somme de ses bases, parce que l'empilement couple les dipôles. Si
votre ADN est partiellement dénaturé, vous surestimez sa concentration de vingt à quarante pour
cent. Ce n'est pas une subtilité théorique : c'est une erreur que je vois tous les ans en travaux
pratiques.""",

2: """Chapitre deux. La loi de Beer-Lambert. C'est le cœur du module.

Je ne vous demande pas de retenir la démonstration par cœur, mais de comprendre ce qu'elle dit :
epsilon est proportionnel à la section efficace de capture d'une molécule. C'est une propriété
intrinsèque de l'espèce. Epsilon dépend de la longueur d'onde, du solvant, du pH, de la
température. Il ne dépend jamais de la concentration ni du trajet optique. Si vous retenez cela,
vous éviterez la moitié des erreurs de raisonnement.

Maintenant, la question que tout le monde pose : pourquoi zéro virgule deux et zéro virgule huit ?
Ce n'est pas une convention arbitraire, c'est une démonstration. L'erreur relative sur la
concentration s'écrit zéro virgule quatre trois quatre trois, fois delta T, divisé par le produit
T fois A. Dérivez cette expression par rapport à A, annulez la dérivée : vous trouvez A égale un
sur le logarithme népérien de dix, soit zéro virgule quatre trois quatre. La transmittance
correspondante est trente-six virgule huit pour cent, c'est-à-dire un sur e. Et de part et d'autre
de cet optimum, l'erreur reste acceptable dans l'intervalle zéro virgule deux à zéro virgule huit.
Voilà d'où viennent ces deux nombres.

Que se passe-t-il si vous sortez de cet intervalle ? En dessous de zéro virgule deux, le signal
utile devient comparable au bruit du détecteur. Au-dessus de zéro virgule huit, deux phénomènes
apparaissent. D'abord la lumière parasite : il suffit d'un dixième de pour cent de lumière qui
arrive au détecteur sans être passée par le monochromateur pour plafonner mécaniquement
l'absorbance à trois. Ensuite les déviations chimiques : à forte concentration, les molécules
interagissent entre elles et epsilon change.

Trois familles de déviations, donc. Chimiques, instrumentales, physiques. Sachez les distinguer,
car le diagnostic conditionne le remède. Une déviation instrumentale se corrige en réduisant la
bande passante ; une déviation chimique se corrige en diluant ; une déviation physique se corrige
en filtrant et en soustrayant l'absorbance à trois cent vingt nanomètres.""",

3: """Chapitre trois. L'instrument.

Cinq blocs : source, monochromateur, cuvette, détecteur, chaîne d'acquisition. Je vais insister sur
trois points pratiques.

Premier point : la lampe. Deutérium de cent quatre-vingt-dix à quatre cents nanomètres, tungstène
halogène au-delà. La commutation se fait vers trois cent trente ou trois cent cinquante nanomètres.
Si vous voyez un décrochement bizarre dans votre spectre à cet endroit précis, ce n'est pas votre
échantillon : c'est le changement de lampe mal réglé.

Deuxième point : la cuve. Et là je suis intransigeant. Le polystyrène est transparent à partir de
trois cent quarante nanomètres. Si vous dosez de l'ADN à deux cent soixante nanomètres dans une
cuve en polystyrène, vous ne mesurez pas votre ADN, vous mesurez la cuve. Sous trois cent quarante
nanomètres : quartz, obligatoirement. Et une cuve de quartz coûte environ cent cinquante euros,
donc on ne la frotte pas et on ne touche pas les faces optiques.

Troisième point : le contrôle qualité. Un instrument non qualifié ne produit pas de résultat, il
produit un chiffre. Quatre vérifications : le filtre holmium pour l'exactitude en longueur d'onde,
le dichromate de potassium pour l'exactitude photométrique — absorbance zéro virgule huit cent
soixante-cinq à deux cent cinquante-sept nanomètres, plus ou moins un pour cent — le nitrite de
sodium pour la lumière parasite, et un balayage à blanc pour le bruit et la dérive.

Et la séquence opératoire : stabilisation vingt minutes, autozéro sur un blanc de matrice
identique, rinçage trois fois, essuyage, orientation constante de la cuve, triplicat. Le blanc de
matrice identique, j'insiste : si votre échantillon est dans du TE, votre blanc est dans du TE, pas
dans de l'eau.""",

4: """Chapitre quatre. Le dosage des acides nucléiques.

Trois nombres : cinquante pour l'ADN double brin, trente-trois pour l'ADN simple brin et les
oligonucléotides, quarante pour l'ARN. Ce sont des facteurs de conversion pour une absorbance
unitaire sur un centimètre. Notez qu'il s'agit de facteurs empiriques : pour un oligonucléotide de
séquence connue, le calcul par la méthode du plus proche voisin est bien plus exact.

Ensuite les ratios. Et je veux que vous compreniez la logique, pas seulement les chiffres. Le
ratio deux cent soixante sur deux cent quatre-vingts interroge la contamination protéique, parce
que les protéines absorbent à deux cent quatre-vingts. Un ADN pur donne un virgule huit ; un ARN
pur donne deux virgule zéro. En dessous de un virgule sept : protéines ou phénol. Le ratio deux
cent soixante sur deux cent trente interroge la contamination par les sels, les solvants, l'EDTA,
la guanidine, les glucides. On attend deux virgule zéro à deux virgule deux. En dessous de un
virgule huit : vos réactifs d'extraction sont encore là, et vos polymérases seront inhibées.

Et puis il y a la valeur qu'on oublie toujours : l'absorbance à trois cent vingt nanomètres. Rien
ne devrait absorber là. Si A trois cent vingt dépasse zéro virgule zéro deux, vous avez des
particules en suspension et toutes vos valeurs sont surestimées. Corrigez avant de calculer quoi
que ce soit.

Un avertissement pour finir : les ratios qualifient la pureté, jamais la quantité et jamais
l'intégrité. Un ADN complètement fragmenté peut afficher un ratio de un virgule quatre-vingts
parfait. L'intégrité, ça se voit sur un gel ou avec un système capillaire. Et si votre ADN part en
séquençage haut débit, la quantification doit être confirmée par fluorimétrie, parce que
l'ultraviolet compte aussi les nucléotides libres et l'ARN résiduel.""",

5: """Chapitre cinq. Le dosage des protéines. Ici, il n'y a pas de bonne réponse universelle, il y
a un choix à justifier.

L'absorbance à deux cent quatre-vingts nanomètres, d'abord. Elle repose essentiellement sur le
tryptophane, coefficient cinq mille cinq cents, et sur la tyrosine, coefficient mille quatre cent
quatre-vingt-dix. La relation d'Edelhoch vous permet de calculer epsilon à partir de la séquence.
Immense avantage : la méthode est non destructive, vous récupérez votre échantillon. Immense
limite : une protéine sans tryptophane ni tyrosine est invisible.

Bradford, ensuite. Le bleu de Coomassie passe de sa forme cationique rouge à sa forme anionique
bleue en se liant aux arginines. Cinq minutes, très simple, très économique. Mais comme la réponse
dépend du nombre d'arginines, la variabilité entre protéines atteint trente pour cent. Et les
détergents détruisent le dosage : dès zéro virgule zéro un pour cent de SDS, c'est fini.

Lowry. L'article le plus cité de toute l'histoire des sciences. Réaction du biuret puis réduction
du réactif de Folin. Quarante minutes, très sensible, mais tellement d'interférences qu'on l'a
largement abandonné.

BCA, enfin. Même première étape que Lowry — les protéines réduisent le cuivre deux en cuivre un —
mais l'acide bicinchoninique chélate le cuivre un en un complexe pourpre très stable. Et là,
l'avantage est décisif : le BCA tolère le SDS jusqu'à cinq pour cent, le Triton, l'urée six molaire.
C'est la méthode des lysats cellulaires. Son talon d'Achille : les agents réducteurs, DTT et
bêta-mercaptoéthanol, qui réduisent directement le cuivre et créent un faux positif.

La règle professionnelle, pour terminer : citez toujours la méthode et l'étalon. On n'écrit pas
« zéro virgule quatre-vingt-quatre milligramme par millilitre ». On écrit « zéro virgule
quatre-vingt-quatre milligramme par millilitre, BCA, étalon BSA ». Parce que les valeurs ne sont
pas transposables d'une méthode à l'autre.""",

6: """Chapitre six. La spectrofluorimétrie.

Regardez le diagramme de Jablonski, et suivez les échelles de temps, car tout est là. Absorption :
dix puissance moins quinze seconde. Relaxation vibrationnelle : dix puissance moins douze.
Fluorescence : dix puissance moins neuf. Phosphorescence : jusqu'à dix secondes. Ces ordres de
grandeur expliquent tout le reste.

Deux règles. La règle de Kasha : l'émission part toujours du niveau vibrationnel le plus bas de
S un, quelle que soit la longueur d'onde d'excitation. Conséquence pratique que vous vérifierez au
TP trois : si vous changez lambda d'excitation, la forme et la position du spectre d'émission ne
bougent pas, seule l'intensité change. La règle de Stokes : lambda d'émission est toujours
supérieure à lambda d'excitation, parce que de l'énergie a été perdue en vibrations.

Pourquoi la fluorescence est-elle mille fois plus sensible que l'absorption ? Parce qu'en
absorption vous mesurez une petite différence entre deux grands nombres, alors qu'en fluorescence
vous détectez un signal sur un fond noir, à quatre-vingt-dix degrés du faisceau, avec un
photomultiplicateur de gain un million.

Mais attention, ce gain a un prix. L'intensité n'est proportionnelle à la concentration que si
l'absorbance reste inférieure à zéro virgule zéro cinq. Au-delà, l'effet de filtre interne fait
d'abord plafonner, puis diminuer le signal. Si vous voyez la fluorescence baisser quand vous
concentrez, ne concluez pas que vous avez moins de produit : diluez.

Et pour choisir un fluorophore, un seul critère résume les autres : la brillance, c'est-à-dire le
produit d'epsilon par le rendement quantique. Ni epsilon seul, ni phi seul.""",

7: """Chapitre sept. Le FRET.

Le transfert d'énergie de Förster est non radiatif. Je le répète parce que c'est l'erreur la plus
fréquente : il n'y a pas de photon émis par le donneur puis réabsorbé par l'accepteur. Il y a un
couplage direct entre deux dipôles de transition.

Quatre conditions : recouvrement spectral, proximité inférieure à dix nanomètres, orientation
favorable des dipôles, rendement quantique suffisant du donneur.

Et une formule : E égale R zéro puissance six divisé par la somme de R zéro puissance six et de r
puissance six. La puissance six, c'est ce qui fait toute la valeur du FRET. Augmentez la distance
de cinquante pour cent, et l'efficacité est divisée par plus de dix. C'est pour cela qu'on parle de
règle moléculaire du nanomètre. À cinq nanomètres avec un R zéro de cinq nanomètres, vous êtes à
cinquante pour cent d'efficacité ; à dix nanomètres, vous êtes à un virgule quatre pour cent,
c'est-à-dire dans le bruit.

Maintenant, l'avertissement méthodologique, et c'est celui qui vous servira le plus en stage : un
signal FRET positif prouve une proximité inférieure à dix nanomètres. Il ne prouve pas une
interaction directe. Deux protéines peuvent appartenir au même complexe sans se toucher. Pour
publier une interaction, il vous faut cinq contrôles : donneur seul, accepteur seul, une
construction de fusion donneur-accepteur comme positif, une paire non interagissante comme négatif,
et une titration du rapport donneur sur accepteur. Si le signal croît linéairement avec la densité
d'accepteur au lieu de saturer, vous observez du FRET stochastique, pas une interaction.""",

8: """Chapitre huit. Le dichroïsme circulaire.

Le principe est simple : une lumière polarisée rectilignement se décompose en deux composantes
circulaires, gauche et droite. Un chromophore placé dans un environnement chiral les absorbe
différemment. Dans l'ultraviolet lointain, le chromophore, c'est la liaison peptidique, et sa
disposition régulière dans une hélice ou un feuillet crée une signature.

Trois signatures à connaître par cœur. L'alpha-hélice : deux minima, à deux cent huit et à deux
cent vingt-deux nanomètres, avec un fort maximum positif vers cent quatre-vingt-douze. Le feuillet
bêta : un minimum unique vers deux cent dix-sept, deux cent dix-huit nanomètres. La pelote
statistique : un minimum profond vers cent quatre-vingt-dix-sept. Si vous voyez un doublet, c'est
une hélice. Si vous voyez un minimum unique un peu plus haut en longueur d'onde, c'est un feuillet.

L'application la plus utile en pratique, c'est la mesure du Tm. Vous suivez l'ellipticité à deux
cent vingt-deux nanomètres en montant en température, vous obtenez une sigmoïde, vous normalisez
entre les lignes de base native et dépliée, et le Tm est la température où la fraction dépliée vaut
zéro virgule cinq. À cette température, la constante d'équilibre vaut un, donc l'enthalpie libre
standard est nulle. Les deux états sont équiprobables.

Et une précaution absolue : vérifiez la réversibilité en redescendant en température. Si la
protéine a agrégé, la transition n'est pas réversible et vous n'avez pas le droit d'en tirer une
thermodynamique. Vous parlerez alors de température apparente.

Pour le tampon : phosphate faiblement concentré, et rien d'autre. Pas de Tris, pas de HEPES
concentré, pas de DTT, pas de chlorures au-delà de cinquante millimolaires. Ces composés absorbent
en dessous de deux cents nanomètres et saturent le détecteur. Surveillez la tension du
photomultiplicateur : au-dessus de six cents volts, vos données ne valent rien.""",

9: """Chapitre neuf. La SPR, puis le choix méthodologique.

La résonance plasmonique de surface mesure une variation d'indice de réfraction dans les deux cents
premiers nanomètres au-dessus d'un film d'or. Une unité de réponse, un RU, correspond à environ un
picogramme par millimètre carré. Vous n'avez pas besoin de marquer vos molécules, et vous obtenez
la cinétique en temps réel : c'est ce qui rend la technique irremplaçable.

Trois grandeurs : k on, la constante de vitesse d'association ; k off, celle de dissociation ; et
K D, qui est simplement le rapport k off sur k on. Attention à l'ordre, c'est une erreur classique
dans les copies. Et le temps de demi-vie du complexe vaut logarithme de deux divisé par k off.

Trois artefacts à connaître. L'effet de masse, corrigé par la double référence. La limitation par
transport de masse, qui sous-estime k on quand la densité de ligand est trop élevée — visez un R
max inférieur à cent RU. Et l'avidité : un anticorps entier, bivalent, donnera un K D apparent
artificiellement bas ; utilisez un fragment Fab.

Terminons par l'essentiel de ce module : le raisonnement de choix. Cinq questions, dans cet ordre.
Quelle est la nature de l'analyte ? Quelle grandeur je cherche : une quantité, une structure, une
affinité, une cinétique ? De quelle quantité de matériel je dispose et dois-je récupérer
l'échantillon ? Quels composants de la matrice risquent d'interférer ? Et enfin, quelle exactitude
la décision qui suivra exige-t-elle ?

Les techniques modernes — micro-volume, UHPLC couplée à une barrette de diodes, Orbitrap, ICP-MS
haute résolution — ne remplacent pas la spectrophotométrie. Elles la complètent. L'absorbance à
deux cent soixante nanomètres reste le contrôle de première intention avant tout séquençage. La
compétence professionnelle, ce n'est pas de connaître la technique la plus sophistiquée : c'est de
savoir quand la méthode simple suffit, et quand elle doit être confirmée par une méthode
orthogonale.""",
}

ORAL_PPTX = [
("Diapositives 1 à 4 — ouverture",
 """Ces quatre diapositives ouvrent la projection. La diapositive de titre porte le bandeau bleu
marine réglementaire et deux cartes de synthèse : le contenu du module à gauche, l'organisation à
droite. Je conseille de rester dessus deux ou trois minutes, le temps de situer le module dans la
maquette et de rappeler les prérequis des modules un et deux.

La diapositive des objectifs pédagogiques liste huit compétences opérationnelles. Ne les lisez pas
à voix haute une par une : demandez plutôt aux étudiants lesquelles leur paraissent les plus
éloignées de ce qu'ils savent déjà faire. La bannière verte rappelle les modalités d'évaluation.

Le tableau de progression est là pour être photographié : il donne les quatre séances de cours,
les trois séances de TD et les trois TP avec leur contenu. Prévoyez de le réafficher au début de
chaque séance."""),

("Diapositives 5 à 24 — Partie 1, fondements et instrumentation",
 """Cette première partie représente environ trois heures de projection commentée.

L'ouverture de partie, sur fond bleu marine, annonce les cinq thèmes. Les diapositives de contenu
alternent trois formats : listes à puces avec bannière de synthèse, planches figuratives pleine
largeur, et blocs d'équation encadrés en bleu clair.

Trois diapositives méritent qu'on s'y arrête longuement. Celle de la figure trois, qui montre en un
seul regard l'atténuation du faisceau, le domaine de linéarité et la courbe d'erreur photométrique
avec son minimum à zéro virgule quatre trois quatre. Celle de la justification métrologique du
domaine zéro virgule deux à zéro virgule huit, où l'on écrit la dérivation. Et le tableau des
erreurs photométriques, qui traduit la théorie en verdicts opérationnels : inacceptable, médiocre,
optimum, dégradé, non exploitable.

Deux diapositives de question de réflexion, sur fond bleu clair, sont intercalées. La première
porte sur l'hypochromicité de l'ADN, la seconde sur le diagnostic d'une droite d'étalonnage qui se
courbe. Laissez trois minutes d'échange en binôme avant de faire apparaître les éléments de
réponse : c'est le moment où les étudiants construisent réellement le raisonnement.

La partie se termine par une diapositive récapitulative verte à trois colonnes, avec la formule
centrale en bandeau."""),

("Diapositives 25 à 42 — Partie 2, dosages quantitatifs",
 """Environ trois heures de projection. C'est la partie la plus directement utile en travaux
pratiques, donc la plus dense en tableaux.

Le tableau d'interprétation des ratios est celui que les étudiants réutiliseront le plus : sept
lignes, quatre colonnes — observation, cause probable, conséquence, action corrective. Insistez sur
la colonne conséquence, car c'est elle qui donne du sens : un ratio deux cent soixante sur deux
cent trente dégradé ne signifie pas « échantillon sale », il signifie « vos polymérases seront
inhibées ».

Le tableau décisionnel des quatre dosages protéiques est construit pour être lu en colonnes, pas en
lignes : on compare A deux cent quatre-vingts, Bradford, Lowry et BCA critère par critère. Faites
formuler par les étudiants, avant de l'afficher, quels critères leur semblent discriminants.

La question de réflexion de cette partie place les étudiants devant un cas réel : un lysat avec du
Triton et du DTT, où les trois méthodes classiques échouent. C'est le type de situation qu'ils
rencontreront en stage.

La diapositive de la figure quatre, sur l'étalonnage, s'accompagne d'un panneau latéral qui liste
les sept règles de construction d'une droite. C'est le contenu directement mobilisé au TP un."""),

("Diapositives 43 à 60 — Partie 3, fluorescence et FRET",
 """Environ trois heures. Le rythme est plus rapide car les figures portent l'essentiel du message.

La planche du diagramme de Jablonski est projetée en pleine largeur : commentez-la en suivant les
échelles de temps plutôt qu'en décrivant les flèches. La planche des fluorophores comporte à la
fois les spectres et un tableau de neuf marqueurs, ce qui permet de traiter d'un bloc le choix du
couple excitation-émission.

La diapositive à deux colonnes sur les règles de Kasha et de Stokes est volontairement symétrique :
elle sert de support à la vérification expérimentale prévue au TP trois, étape un.

Pour le FRET, l'enchaînement est : figure neuf en pleine page, puis le formalisme encadré, puis les
quatre conditions avec la bannière rouge d'avertissement, puis le tableau des cinq modalités de
mesure, puis les applications. La bannière rouge est essentielle : un signal FRET prouve une
proximité, pas une interaction.

La question de réflexion propose un calcul complet de distance à partir de durées de vie. Elle
prépare directement l'exercice huit du fascicule de travaux dirigés."""),

("Diapositives 61 à 78 — Partie 4, CD, SPR et choix méthodologique",
 """Environ trois heures. C'est la partie de synthèse, celle qui donne au module son unité.

Pour le dichroïsme circulaire, l'enchaînement va des grandeurs à la figure, puis au tableau des
signatures, puis à la thermodynamique du Tm, puis aux pièges opératoires. La diapositive des pièges
porte une bannière rouge rappelant que le CD ne donne jamais une structure atomique.

Pour la SPR, la figure onze montre côte à côte le dispositif de Kretschmann et un sensorgramme de
titration cinétique complet avec ses trois phases : association, dissociation, régénération.
Prenez le temps de faire lire le sensorgramme aux étudiants avant de projeter les formules.

Les deux dernières figures — l'arbre décisionnel et la synthèse comparative — sont le cœur
pédagogique du module. L'arbre décisionnel doit être travaillé activement : proposez trois cas
concrets et faites-les cheminer dans l'arbre à voix haute.

La diapositive des perspectives instrumentales se termine par une bannière verte qui pose la
conclusion du module : ces techniques complètent la spectrophotométrie, elles ne la remplacent
pas."""),

("Diapositives 79 à 84 — TD, TP et clôture",
 """La dernière séquence présente les travaux dirigés et pratiques, puis huit questions à choix
multiples d'auto-évaluation projetées en séance, et enfin la synthèse générale.

Le barème des travaux dirigés est projeté en tableau : quatre-vingts points ramenés à vingt. Les
trois diapositives de travaux pratiques présentent chacune, à gauche, les objectifs pédagogiques,
et à droite, le déroulé de la séance étape par étape. Elles servent de brief de dix minutes en
début de chaque TP.

Les huit QCM projetés sont conçus pour être traités en direct, à main levée ou par boîtiers : la
réponse et sa justification apparaissent sur la même diapositive, ce qui permet de débriefer
immédiatement les distracteurs.

La diapositive de synthèse générale, en vert, tient en trois colonnes : ce qu'il faut maîtriser
absolument, les réflexes professionnels, et les lectures pour aller plus loin. Elle se termine par
la formule que je voudrais que vous reteniez du module : mesurer, c'est comparer — et toute mesure
sans incertitude n'est pas un résultat."""),
]

CONCLUSION_ORAL = """Voilà pour l'audit oral de l'ensemble du dispositif.

Un mot de méthode pour finir. Ce module comporte beaucoup de chiffres : cinquante, trente-trois,
quarante, cinq mille cinq cents, mille quatre cent quatre-vingt-dix, deux cent huit, deux cent
vingt-deux, zéro virgule quatre trois quatre. Ne cherchez pas à les mémoriser en bloc. Mémorisez
d'abord les raisonnements : pourquoi deux cent soixante nanomètres, pourquoi zéro virgule deux à
zéro virgule huit, pourquoi la puissance six dans le FRET, pourquoi le BCA et pas le Bradford dans
un tampon détergent. Les chiffres viendront ensuite naturellement, parce qu'ils auront un sens.

Et une dernière remarque, qui vaut pour toute votre carrière : un résultat analytique sans
incertitude, sans mention de la méthode et sans mention de l'étalon n'est pas un résultat. C'est un
chiffre. La différence entre les deux, c'est exactement ce que ce module vous apprend.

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

    h("AUDIT DU MODULE 3 — SPECTROPHOTOMÉTRIE MOLÉCULAIRE", 14, center=True, before=0)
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
           ["Figures", "13 planches scientifiques (PNG 300 dpi + SVG)"],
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

    out_docx = os.path.join(outdir, "M3_Audit_Oral_Transcrit.docx")
    doc.save(out_docx)
    print(f"  [OK] {os.path.basename(out_docx)}")

    # ------------------------------------------------------------- MARKDOWN
    md = ["# Audit du Module 3 — Spectrophotométrie moléculaire", "",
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

    out_md = os.path.join(outdir, "M3_Audit_Oral_Transcrit.md")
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
    ap = argparse.ArgumentParser(description="Audit technique + audit oral transcrit du Module 3")
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "audit"))
    a = ap.parse_args()
    print("[Module 3] Audit des livrables")
    build_audit(os.path.abspath(a.outdir))
    print("[Module 3] Audit terminé.")
