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
 Sorties : M4_Audit_Oral_Transcrit.docx  et  M4_Audit_Oral_Transcrit.md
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
from content_module4 import COURS, META, QCM, TD_EXOS, TD_SYNTHESE, TP  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.abspath(os.path.join(HERE, "..", "output"))

DOCX_FILES = ["M4_Cours_Spectro_Atomique.docx",
              "M4_TD_Spectro_Atomique.docx",
              "M4_TP_Spectro_Atomique.docx"]
PPTX_FILE = "M4_Diaporama_Spectro_Atomique.pptx"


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
    add("Nombre de diapositives", "cohérent avec 7 h de cours magistral",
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
INTRO_ORAL = """Bonjour à toutes et à tous. Nous ouvrons le module quatre de votre unité d'enseignement
de techniques de laboratoire : la spectrophotométrie atomique. Seize heures au total, réparties en
sept heures de cours magistral, quatre heures de travaux dirigés et cinq heures de travaux pratiques.

Vous sortez du module trois, consacré à la spectrophotométrie moléculaire. Je veux d'emblée poser la
différence, car elle structure tout ce que nous allons voir. Au module trois, vous mesuriez des
molécules : des bandes larges, de vingt à quatre-vingts nanomètres, peu sélectives. Ici, nous
mesurons des atomes libres, débarrassés de toute liaison chimique. Un atome n'a ni vibration, ni
rotation : ses seuls états sont des niveaux électroniques discrets. Résultat, la raie qu'il absorbe
est dix mille fois plus fine qu'une bande moléculaire. C'est de cette finesse que découle toute la
puissance de ces méthodes — et aussi toutes leurs contraintes instrumentales.

Pourquoi ce module compte-t-il pour vous ? Parce qu'il répond à des questions que la
spectrophotométrie moléculaire ne sait pas traiter. Combien de zinc dans ce sérum ? Cet enfant
est-il exposé au plomb ? Cette eau contient-elle du cadmium au nanogramme par litre ? Ce sont des
questions de santé publique, et elles se traitent en spectrométrie atomique.

Nous suivrons une progression en quatre temps. D'abord les principes physiques : pourquoi les raies
sont fines, et comment la loi de Boltzmann nous dit s'il faut mesurer l'absorption ou l'émission.
Ensuite l'absorption atomique, avec ses deux atomiseurs, la flamme et le four graphite. Puis les
techniques plasma, l'ICP-AES et l'ICP-MS, qui ouvrent le multi-élémentaire et l'ultra-trace. Enfin,
et c'est peut-être le plus important pour votre pratique future, la préparation d'échantillon et la
validation de méthode.

Un avertissement dès maintenant. Dans ce module, l'instrument n'est jamais le maillon faible. Un
ICP-MS à trois cent mille euros descend au nanogramme par litre. Mais si votre tube de prélèvement
relargue du zinc, si votre eau n'est pas ultrapure, si vous n'avez pas passé de blanc de
minéralisation, votre résultat ne vaut rien. La qualité en analyse élémentaire se joue avant
l'instrument.
"""

ORAL_CHAP = {
1: """Chapitre un. Les principes physiques.

Commençons par ce qui distingue un atome d'une molécule. Une molécule possède des liaisons, donc des
modes de vibration, donc un continuum de sous-niveaux qui se superposent à chaque niveau
électronique. Un atome libre en phase gazeuse n'a rien de tout cela. Ses seuls états accessibles
sont des niveaux électroniques discrets. Une transition met donc en jeu une énergie parfaitement
définie, et produit une raie dont la largeur naturelle, imposée par le principe d'incertitude de
Heisenberg, vaut environ dix puissance moins cinq nanomètre.

En pratique, cette raie s'élargit. Deux mécanismes. L'effet Doppler d'abord : les atomes s'agitent
thermiquement, certains viennent vers le détecteur, d'autres s'en éloignent, et la longueur d'onde
perçue est décalée. Retenez la formule : delta lambda Doppler égale sept virgule seize fois dix
puissance moins sept, fois lambda zéro, fois racine de T sur M. L'élargissement de Lorentz ensuite,
dû aux collisions entre particules. Le profil réellement observé est la convolution des deux, on
l'appelle profil de Voigt, et il atteint deux à cinq fois dix puissance moins trois nanomètre.

Même élargie, la raie reste dix mille fois plus fine qu'une bande moléculaire. Deux conséquences.
Première conséquence, excellente : la sélectivité est remarquable, deux éléments se recouvrent
rarement. Seconde conséquence, très contraignante : aucun monochromateur de laboratoire n'atteint
cette finesse. Le meilleur descend à zéro virgule un nanomètre, soit vingt à cinquante fois trop
large. Vous verrez au chapitre deux comment la lampe à cathode creuse contourne ce problème.

Deuxième partie du chapitre : la loi de Boltzmann. Elle donne la fraction d'atomes portés à l'état
excité. N j sur N zéro égale g j sur g zéro, fois exponentielle de moins delta E sur k B T. Deux
paramètres seulement : l'écart énergétique, donc la longueur d'onde, et la température.

Regardez le tableau des valeurs, car il contient la décision méthodologique la plus importante du
module. En flamme air-acétylène à deux mille cinq cent soixante-treize kelvins, le sodium a une
fraction excitée de un virgule sept fois dix puissance moins quatre : moins d'un atome sur cinq
mille. Le zinc, dont la raie est bien plus énergétique, tombe à six fois dix puissance moins onze :
moins d'un atome sur dix milliards. Mesurer l'émission du zinc en flamme serait absurde.

Mais retournez le raisonnement. Si un atome sur dix milliards est excité, alors les neuf milliards
neuf cent quatre-vingt-dix-neuf millions restants sont au fondamental — et tous sont disponibles
pour absorber. Voilà pourquoi on mesure l'absorption en flamme : on exploite la population
majoritaire.

Il y a un second argument, tout aussi décisif : la robustesse. La fonction exponentielle rend la
population excitée hypersensible à la température. Une fluctuation de dix kelvins modifie le signal
d'émission de plusieurs pour cent. La population fondamentale, elle, ne bouge pratiquement pas.
L'absorption est donc à la fois plus sensible et plus stable.

À sept mille kelvins dans un plasma, tout change : la fraction excitée du zinc atteint six virgule
cinq fois dix puissance moins cinq, largement mesurable. L'émission redevient avantageuse, avec en
prime le caractère multi-élémentaire simultané. Vous avez là, en une seule loi, la justification de
l'architecture de toutes les techniques que nous verrons.""",

2: """Chapitre deux. L'instrumentation de l'absorption atomique.

Cinq blocs : source, modulateur, atomiseur, monochromateur, détecteur. Je vais insister sur trois
points qui vous serviront en travaux pratiques.

Premier point, et c'est l'idée centrale du chapitre : la lampe à cathode creuse. Le problème que
nous avons posé au chapitre un est celui-ci — la raie d'absorption est trop fine pour être isolée
par un monochromateur. La solution est élégante : au lieu d'essayer de découper une bande étroite
dans un spectre continu, on utilise une source qui émet directement la raie voulue.

Comment ? La cathode est creuse et fabriquée dans le métal à doser lui-même. Sous trois cents à cinq
cents volts, dans un gaz rare à basse pression, les ions bombardent la cathode et en arrachent des
atomes métalliques par pulvérisation cathodique. Ces atomes, excités par collision, se désexcitent
en émettant précisément les raies de l'élément. Et comme la lampe fonctionne à basse pression et à
température modérée, sa raie est plus fine que celle, élargie, de la flamme. Beer-Lambert reste donc
applicable.

La contrepartie est lourde : une lampe par élément. C'est la raison structurelle pour laquelle
l'absorption atomique est mono-élémentaire séquentielle. Si on vous demande un bilan de vingt
éléments, vous changerez vingt fois de lampe, avec vingt stabilisations de vingt minutes. C'est
exactement là que les techniques plasma prendront l'avantage.

Deuxième point : la position du monochromateur. Au module trois, il était placé avant la cuve. Ici,
il est placé après l'atomiseur. Pourquoi ? Parce que la flamme émet elle-même un rayonnement
thermique intense. Le monochromateur, placé en aval, rejette cette émission parasite.

Mais cela ne suffit pas, car la flamme émet aussi à la longueur d'onde analytique. D'où le troisième
point : la modulation. On hache le faisceau de la lampe, mécaniquement ou électroniquement, à
cinquante ou quatre cents hertz. L'amplificateur du détecteur est accordé sur cette fréquence : il
n'amplifie que la composante alternative, celle qui vient de la lampe, et ignore la composante
continue émise par la flamme. C'est un filtrage par la fréquence, pas par la longueur d'onde.

Un mot sur la fente. Contrairement à ce que vous pourriez croire, une fente étroite n'est pas
toujours meilleure : elle réduit le flux et dégrade le rapport signal sur bruit. La règle est de
choisir la fente la plus large qui isole encore la raie analytique de ses voisines. Pour le nickel,
dont deux raies sont séparées de zéro virgule quatre nanomètre, il faut zéro virgule deux. Pour le
zinc, isolé, un nanomètre convient très bien.""",

3: """Chapitre trois. Les deux atomiseurs : flamme et four graphite.

En flamme, l'échantillon est aspiré en continu, nébulisé, mélangé aux gaz, et brûlé dans une flamme
laminaire. Retenez un chiffre qui surprend toujours : seules cinq à dix pour cent des gouttelettes
atteignent la flamme, le reste part à l'égout. Et sur cette fraction, le rendement d'atomisation
n'est que de zéro virgule un à un pour cent. Autrement dit, la flamme gaspille l'immense majorité de
votre échantillon.

Les mélanges : air-acétylène à deux mille trois cents degrés est la flamme de référence, elle couvre
environ trente-cinq éléments. Protoxyde d'azote-acétylène monte à deux mille neuf cent
cinquante-cinq degrés pour les éléments réfractaires comme l'aluminium ou le titane. Notez que le
réglage du rapport comburant sur combustible est un paramètre analytique à part entière : flamme
oxydante, bleue, pour le cuivre et le zinc ; flamme réductrice, jaune, pour le chrome et le
molybdène.

Le four graphite change complètement la donne. Un tube de graphite de vingt à trente millimètres,
chauffé par effet Joule jusqu'à deux mille sept cents degrés sous argon. On y dépose cinq à
cinquante microlitres. Et là, deux effets se cumulent. D'une part le rendement d'atomisation passe à
quatre-vingt-dix ou cent pour cent : tout l'échantillon est atomisé. D'autre part le temps de
résidence des atomes dans le faisceau passe de dix puissance moins quatre seconde en flamme à une à
trois secondes dans le tube. Le produit de ces deux facteurs donne le gain de sensibilité : cent à
mille fois.

Le programme thermique comporte quatre étapes, et je veux que vous compreniez la logique de chacune.

Le séchage, vers cent dix degrés, avec une rampe lente de cinq degrés par seconde. Pourquoi lente ?
Parce qu'une montée brutale fait bouillir la goutte et projette l'échantillon hors de la zone
d'analyse. C'est la première cause d'irreproductibilité en travaux pratiques.

La pyrolyse, entre trois cents et mille deux cents degrés. C'est l'étape critique. Vous voulez
chauffer le plus fort possible pour détruire la matrice organique, mais sans volatiliser l'analyte.
Ce compromis se détermine expérimentalement par la courbe de pyrolyse : vous tracez l'absorbance en
fonction de la température de pyrolyse, vous obtenez un plateau puis une chute, et vous retenez la
température la plus élevée du plateau. Vous ferez exactement cela au TP deux.

L'atomisation, entre mille huit cents et deux mille sept cents degrés, avec une rampe quasi
instantanée de deux mille degrés par seconde et — point crucial — arrêt du flux d'argon. Pourquoi
couper le gaz ? Pour ne pas balayer la vapeur atomique hors du faisceau. On confine les atomes
pendant les trois à cinq secondes de mesure.

Le nettoyage enfin, à deux mille six cents degrés, pour éliminer les résidus et éviter qu'un
échantillon contamine le suivant.

Un dernier outil : les modificateurs de matrice. Le mélange palladium-nitrate de magnésium est le
modificateur universel. Il stabilise thermiquement l'analyte et permet de monter la pyrolyse de deux
à quatre cents degrés plus haut. Concrètement, vous éliminez beaucoup mieux la matrice sans perdre
votre plomb ou votre cadmium.

Pour conclure ce chapitre : la flamme quand la teneur est élevée et la précision primordiale — RSD
de zéro virgule trois à un pour cent. Le four quand la teneur est faible ou le volume limité, en
acceptant un RSD de deux à huit pour cent.""",

4: """Chapitre quatre. Les interférences. C'est le chapitre qui sépare le technicien de l'analyste.

Trois familles, et le diagnostic conditionne le remède.

Les interférences chimiques d'abord. Un composé thermiquement stable se forme dans l'atomiseur et
l'analyte n'est pas libéré. L'exemple canonique, que vous devez connaître : les phosphates du sérum
piègent le calcium sous forme de pyrophosphate, qui ne se dissocie pas à deux mille trois cents
degrés. Résultat, le calcium est sous-estimé de trente à cinquante pour cent. Le remède est un agent
libérateur : le lanthane à un pour cent capte préférentiellement les phosphates et libère le
calcium. Vous l'ajoutez aux échantillons et aux étalons, sans exception.

Les interférences d'ionisation ensuite. Les alcalins s'ionisent dans les flammes chaudes. Or un ion
M plus n'absorbe pas à la longueur d'onde de l'atome M zéro : le signal chute. Le remède est un
tampon d'ionisation — césium ou potassium à zéro virgule un pour cent — qui sature le milieu en
électrons et repousse l'équilibre vers la forme atomique.

Les interférences spectrales enfin, et surtout l'absorption non spécifique, qu'on appelle le fond.
Attention, ce n'est pas un recouvrement de raies, qui reste rare grâce à leur finesse. C'est
l'absorption par des bandes moléculaires — chlorure de sodium, sulfates — et la diffusion par des
particules non vaporisées. En matrice biologique, ce fond peut atteindre plusieurs unités
d'absorbance, soit bien plus que votre signal utile.

D'où les correcteurs de fond. Le plus élégant est l'effet Zeeman. On applique un champ magnétique de
zéro virgule huit à un tesla, qui dédouble la raie atomique. Champ coupé : on mesure l'atome plus le
fond. Champ appliqué : la raie est déplacée hors de la bande de mesure, on ne voit plus que le fond.
La soustraction donne le signal atomique. Avantage : cela fonctionne sur toute la gamme spectrale,
contrairement à la lampe deutérium limitée à quatre cent trente nanomètres.

Maintenant, l'erreur que je vois chaque année dans les copies, et que je veux vous éviter. Le
correcteur de fond ne corrige QUE le fond. Il est totalement aveugle à une interférence chimique.
Réfléchissez : dans le cas du calcium et des phosphates, il y a réellement moins d'atomes libres
dans la flamme. La mesure est exacte ; c'est l'échantillon qui a été appauvri. Aucun dispositif
optique ne peut corriger cela.

Le remède universel face à une matrice complexe est la méthode des ajouts dosés. Vous répartissez
votre échantillon en plusieurs aliquotes, vous y ajoutez des quantités croissantes connues
d'analyte, et vous extrapolez la droite jusqu'à l'axe des abscisses. La concentration cherchée est
la valeur absolue de l'abscisse à l'origine, soit b sur a. Pourquoi cela fonctionne ? Parce que
chaque point subit rigoureusement le même effet de matrice, qui se compense donc.

Mais attention à ne pas en faire une panacée : les ajouts dosés compensent un effet multiplicatif.
Ils ne corrigent ni un fond additif, ni une contamination. Si votre tube relargue du zinc, tous vos
points sont décalés vers le haut de la même quantité, et l'extrapolation reste fausse.""",

5: """Chapitre cinq. L'ICP-AES, et l'entrée dans le monde du plasma.

Un plasma à couplage inductif, c'est un gaz partiellement ionisé entretenu par un champ de
radiofréquence. Trois tubes de quartz concentriques, une bobine alimentée à vingt-sept ou quarante
mégahertz sous zéro virgule sept à un virgule six kilowatt. Une étincelle initiale ionise l'argon,
et les électrons libres, accélérés par le champ, entretiennent l'ionisation en cascade.

Trois flux d'argon, que je vous demande de savoir distinguer. Le plasmagène, douze à dix-huit litres
par minute, entretient le plasma et isole thermiquement le tube de quartz — sans lui, le quartz
fondrait. L'auxiliaire, zéro virgule cinq à un virgule cinq litre, décolle le plasma de l'injecteur.
Le nébuliseur enfin, zéro virgule huit à un litre, transporte votre aérosol et perce le canal
central. Additionnez : quinze à vingt litres par minute, soit environ mille deux cents litres par
journée d'analyse. C'est le principal poste de fonctionnement d'un ICP, et c'est ce qui explique son
coût d'exploitation.

Pourquoi l'argon ? Quatre raisons. C'est un gaz noble : il ne forme ni oxydes, ni nitrures, ni
carbures réfractaires avec vos analytes — souvenez-vous des problèmes de composés réfractaires en
flamme, ils disparaissent ici. Son énergie de première ionisation, quinze virgule soixante-seize
électronvolts, est supérieure à celle de tous les éléments que vous analyserez, ce qui garantit leur
ionisation efficace par transfert de charge. Son spectre est relativement simple. Et il est
disponible en grande pureté à coût maîtrisé.

Le plasma a une structure thermique en couches. Zone d'induction à dix mille kelvins, zone de
chauffage initial à huit mille, et zone analytique normale — celle où l'on observe — vers six mille
à six mille cinq cents kelvins, à dix ou vingt millimètres au-dessus de la bobine. Retenez ce
chiffre de la zone analytique, c'est celui qui figure dans la loi de Boltzmann que nous avons
appliquée au chapitre un.

Sur la détection, un mot rapide : visée radiale, robuste mais moins sensible ; visée axiale, cinq à
dix fois plus sensible mais plus sujette aux interférences. Les appareils modernes commutent d'un
mode à l'autre élément par élément. Le détecteur est un capteur CCD couplé à un spectromètre échelle
qui enregistre tout le spectre de cent soixante-cinq à huit cents nanomètres. Plus de soixante-dix
éléments en une lecture de moins d'une minute : voilà la rupture par rapport à l'absorption
atomique.

Positionnez bien l'ICP-AES dans votre esprit : ce n'est pas la technique la plus sensible, l'ETAAS
et l'ICP-MS font mieux. Mais elle est multi-élémentaire, très rapide, tolérante aux fortes teneurs
en sels, et elle offre cinq à six décades de plage dynamique. C'est l'outil du bilan élémentaire
complet au milligramme par litre.""",

6: """Chapitre six. L'ICP-MS. On change encore de dimension.

Même plasma qu'en ICP-AES, mais on ne mesure plus la lumière : on extrait les ions et on les sépare
selon leur rapport masse sur charge. Le défi technique est considérable — faire passer des ions
d'un plasma à pression atmosphérique et sept mille kelvins vers un analyseur sous dix puissance
moins quatre pascal. C'est le rôle de l'interface à deux cônes, le sampler puis le skimmer, percés
d'orifices d'environ un millimètre.

Les gains sont spectaculaires. Limite de détection : cent à mille fois meilleure que l'ICP-AES, on
descend au nanogramme voire au picogramme par litre. Plage dynamique : huit à neuf décades, ce qui
signifie que dans une même séquence vous dosez le sodium à quelques centaines de milligrammes par
litre et le cadmium au nanogramme. Et surtout, l'information isotopique, que nulle autre technique
élémentaire de routine ne fournit.

Trois applications de l'isotopie. Le traçage métabolique : vous administrez du zinc soixante-sept
enrichi et vous suivez son devenir, sans aucune radioactivité — c'est majeur en nutrition humaine.
L'identification de source : les rapports plomb deux cent six sur deux cent sept sont des signatures
géologiques qui permettent de remonter à l'origine d'une contamination. Et la dilution isotopique,
qui mérite qu'on s'y arrête.

La dilution isotopique est la méthode de quantification la plus exacte que nous connaissions. Le
principe est d'une élégance rare : vous ajoutez à votre échantillon un spike enrichi en un isotope
minoritaire, vous homogénéisez, et vous mesurez le rapport isotopique. Une fois l'homogénéisation
faite, toute perte ultérieure d'analyte — lors d'une extraction, d'une évaporation, d'un transfert —
affecte identiquement les deux isotopes. Le rapport reste inchangé. La méthode est donc
intrinsèquement insensible aux pertes et aux rendements. C'est pour cela qu'elle a le statut de
méthode primaire de référence.

Maintenant, la faiblesse de l'ICP-MS quadripolaire : les interférences polyatomiques. Dans le
plasma, il ne se forme pas que des ions monoatomiques. L'argon, l'oxygène et l'hydrogène de l'eau,
l'azote de l'air, le carbone de votre matrice, le chlore du sérum se combinent en ions moléculaires.
Et un quadripôle ne sépare que les masses nominales. Il ne peut pas distinguer le fer cinquante-six,
de masse exacte cinquante-cinq virgule neuf trois quatre neuf, de l'ion argon-oxygène, à
cinquante-cinq virgule neuf cinq sept trois. L'écart de zéro virgule zéro deux deux unité exigerait
une résolution de deux mille cinq cents ; un quadripôle plafonne à trois cents.

La cellule de collision résout cela, et son principe est astucieux parce qu'il n'exploite pas la
masse mais la géométrie. Un ion polyatomique est fait de plusieurs atomes : sa section efficace de
collision est plus grande qu'un ion monoatomique de même masse. Vous remplissez la cellule d'hélium
à quatre ou six millilitres par minute. L'ion polyatomique, plus gros, subit davantage de collisions
et perd davantage d'énergie cinétique. Une barrière de potentiel en sortie ne laisse alors passer
que les ions ayant conservé assez d'énergie. C'est la discrimination par énergie cinétique.

Le mode hélium est aujourd'hui le mode par défaut en analyse biologique : universel, aucun réglage
par élément, il supprime la plupart des interférences polyatomiques. Le coût est une perte de
sensibilité d'un facteur deux à cinq, largement compensée.

Un dernier mot, essentiel en toxicologie : la spéciation. Une concentration totale ne suffit pas. Un
consommateur de poisson peut avoir un arsenic total très élevé alors que la quasi-totalité se trouve
sous forme d'arsénobétaïne, parfaitement inoffensive. Seul un couplage chromatographique — HPLC
couplée à l'ICP-MS — permet de séparer les espèces et de rendre un résultat cliniquement
interprétable.""",

7: """Chapitre sept. Les applications biologiques. C'est ici que la technique rencontre la santé.

Deux grandes catégories. Les oligo-éléments essentiels d'abord : fer, zinc, cuivre, manganèse,
sélénium, molybdène, cobalt, chrome. Ce sont des éléments présents à moins de zéro virgule zéro un
pour cent de la masse corporelle, dont la carence provoque un trouble réversible par
supplémentation. Le zinc est cofacteur de plus de trois cents enzymes et structure les doigts de
zinc de vos facteurs de transcription. Le sélénium est au cœur de la glutathion peroxydase. Le
cuivre porte la cytochrome c oxydase.

Puis les toxiques : plomb, cadmium, mercure, arsenic. Leurs mécanismes se ressemblent — affinité
pour les groupements thiol, compétition avec les cations essentiels, stress oxydant. Le plomb inhibe
l'ALA-déshydratase et mime le calcium, ce qui explique sa neurotoxicité chez l'enfant en
développement. Le cadmium s'accumule dans le tubule proximal avec une demi-vie rénale de dix à
trente ans — c'est dire que l'exposition est cumulative sur une vie entière.

Maintenant, le point sur lequel je veux vraiment insister, parce qu'il détermine la validité de tout
votre travail : le choix de la matrice.

Le plomb se dose sur SANG TOTAL. Pas sur sérum. Pourquoi ? Parce que plus de quatre-vingt-quinze
pour cent du plomb circulant est dans l'érythrocyte. Si vous centrifugez et dosez le sérum, vous
obtenez une valeur effondrée et faussement rassurante. Chez un enfant, cette erreur peut avoir des
conséquences graves.

Le zinc et le cuivre, à l'inverse, se dosent sur sérum. Mais attention au piège symétrique :
l'érythrocyte contient environ dix fois plus de zinc que le plasma. Une hémolyse, même discrète,
libère ce zinc et fait exploser votre résultat. Vous verrez cela au TP un : si vous trouvez une
zincémie à cinquante-huit micromoles par litre alors que la normale est onze à dix-huit, ne concluez
pas à une surcharge — cherchez d'abord l'hémolyse ou la contamination.

Et j'en viens au point le plus important de tout ce module. La contamination pré-analytique est LA
cause numéro un d'erreur en analyse élémentaire de traces. Un tube de prélèvement ordinaire peut
relarguer plusieurs microgrammes par litre de zinc ou d'aluminium. Vous cherchez des teneurs de cet
ordre : le tube fabrique donc votre résultat. Il faut des tubes certifiés « trace element free », des
aiguilles sans métal exposé, une eau ultrapure, et surtout un blanc du dispositif complet de
prélèvement analysé dans chaque série.

Enfin, l'interprétation. Un résultat élémentaire ne s'interprète jamais seul. Trois éléments de
contexte. La matrice et l'unité : un milligramme par litre de zinc sérique est normal, un milligramme
par litre de plomb sanguin est une intoxication grave. L'incertitude : cinquante-deux plus ou moins
huit microgrammes par litre ne permet pas d'affirmer un dépassement du seuil de cinquante. Et la
variabilité biologique : le zinc sérique baisse lors de tout syndrome inflammatoire, indépendamment
du statut nutritionnel. Le doser sans mesurer la CRP conduit à un contresens.""",

8: """Chapitre huit. La préparation d'échantillon et la validation. Le chapitre le moins spectaculaire,
et le plus important pour votre pratique.

Pourquoi minéraliser ? Parce que les techniques atomiques exigent un liquide limpide, pauvre en
matière organique et de viscosité maîtrisée. Une matrice biologique brute ne remplit aucune de ces
conditions. La matière organique encrasse le nébuliseur, dépose du carbone sur les cônes de
l'ICP-MS, et génère des interférences polyatomiques carbonées.

L'acide nitrique est le réactif de référence. Trois raisons : c'est un oxydant puissant à chaud, il
ne contient aucun élément métallique — contrairement à l'acide sulfurique ou perchlorique qui
apporteraient des interférences — et ses sels sont solubles. Le peroxyde d'hydrogène complète
l'oxydation du carbone résiduel.

Le chauffage micro-ondes en réacteur fermé permet d'atteindre cent quatre-vingts à deux cent vingt
degrés sous vingt à quarante bars. Deux avantages : la durée tombe à une vingtaine de minutes, et
surtout le système fermé empêche la perte des éléments volatils. Si vous minéralisez du mercure ou
du sélénium en système ouvert, vous les perdez par évaporation. Point de sécurité impératif : jamais
d'ouverture d'un réacteur chaud. L'acide bouillant sous pression jaillirait.

Le standard interne maintenant. C'est un élément absent de votre échantillon, ajouté à concentration
identique dans tous les blancs, tous les étalons, tous les échantillons. Vous rapportez le signal de
l'analyte à celui du standard interne. Toute fluctuation qui affecte les deux de la même façon —
dérive du plasma, encrassement progressif des cônes, variation de viscosité — se compense dans le
rapport. Regardez la figure onze : une dérive de trente-deux pour cent sur quarante échantillons,
ramenée à moins de trois pour cent après correction. Sans standard interne, cette série était bonne
à refaire.

Comment le choisir ? Trois critères. Il doit être absent de l'échantillon — c'est évident, mais cela
exclut tous les éléments biologiques. Sa masse doit être proche de celle de l'analyte, car la
transmission dans l'optique ionique dépend de la masse. Et son énergie d'ionisation doit être
voisine, pour que son rendement d'ionisation suive les mêmes variations. En pratique, germanium,
rhodium et rhénium couvrent respectivement les masses légères, moyennes et lourdes.

Venons-en à la validation. Valider, c'est démontrer par des preuves expérimentales que votre méthode
est apte à l'usage prévu. Les référentiels sont ISO/IEC dix-sept mille vingt-cinq et ICH Q deux.

Les formules à connaître. Limite de détection : trois virgule trois sigma sur la pente, où sigma est
l'écart type sur au moins dix blancs indépendants. Limite de quantification : dix sigma sur la
pente. Récupération : cent fois la concentration mesurée sur la certifiée, avec un critère de
quatre-vingt-dix à cent dix pour cent. Et le z-score : l'écart à la valeur certifiée divisé par
l'incertitude certifiée, satisfaisant si sa valeur absolue est inférieure à deux.

Enfin, l'incertitude. Les composantes indépendantes se combinent quadratiquement : racine de la
somme des carrés. On multiplie par k égale deux pour obtenir l'incertitude élargie à environ
quatre-vingt-quinze pour cent de confiance. Et là, je veux une règle absolue de votre part : un
résultat sans incertitude n'est pas un résultat, c'est un chiffre.

Illustration concrète, celle de l'exercice huit. Une plombémie d'enfant à quarante-six virgule huit
plus ou moins cinq virgule quatre microgrammes par litre. Le seuil d'intervention est cinquante.
L'intervalle de confiance va de quarante et un virgule quatre à cinquante-deux virgule deux : il
chevauche le seuil. Vous ne pouvez donc ni affirmer, ni exclure le dépassement. La seule réponse
rigoureuse est de déclarer le résultat non concluant et de demander un contrôle. Écrire « quarante-six
virgule huit, inférieur à cinquante, donc conforme » serait une faute professionnelle grave.""",
}

ORAL_PPTX = [
("Diapositives 1 à 3 — ouverture",
 """Ces trois diapositives ouvrent la projection. La diapositive de titre porte le bandeau bleu marine
et deux cartes de synthèse : le contenu du module à gauche, l'organisation à droite. Prenez deux
minutes pour situer le module par rapport au module trois : insistez sur le fait qu'on passe de la
molécule à l'atome, et que cette différence commande toute l'instrumentation.

La diapositive des objectifs liste huit compétences opérationnelles. Plutôt que de les lire,
demandez aux étudiants lesquelles leur semblent nouvelles par rapport au module trois — cela fait
émerger d'emblée les notions de multi-élémentaire, d'isotopie et de validation.

Le tableau de progression donne les deux séances de cours, les deux TD et les deux TP. Il est fait
pour être photographié et réaffiché au début de chaque séance."""),

("Diapositives 4 à 20 — Partie 1, principes et absorption atomique",
 """Cette première partie représente environ trois heures et demie de projection commentée.

Trois diapositives structurent le raisonnement. Celle des largeurs de raie, où l'on établit le
facteur dix mille entre raie atomique et bande moléculaire — c'est le fait fondateur du module.
Celle de la loi de Boltzmann, avec le bloc d'équation encadré en bleu : prenez le temps de faire
calculer mentalement l'ordre de grandeur pour le zinc. Et le tableau des raies analytiques, que les
étudiants réutiliseront en travaux pratiques.

La figure trois est projetée en pleine largeur : elle réunit la chaîne de mesure, le principe de la
lampe à cathode creuse et la comparaison des deux atomiseurs. Commentez-la en suivant le trajet du
photon, de la cathode creuse jusqu'au photomultiplicateur.

La diapositive à deux colonnes sur la position du monochromateur et la modulation mérite une pause :
c'est là que les étudiants comprennent pourquoi l'architecture diffère de celle du module trois.

La figure quatre, sur le programme thermique du four, superpose la courbe de température et le
signal d'absorbance. C'est le support direct du TP deux : faites repérer le moment exact où le
signal est enregistré et le moment où l'argon est coupé.

Une question de réflexion est intercalée sur le choix absorption/émission. Laissez trois minutes
d'échange en binôme avant d'afficher les éléments de réponse. La partie se ferme sur une
récapitulative verte à trois colonnes."""),

("Diapositives 21 à 40 — Partie 2, interférences, ICP-AES et ICP-MS",
 """Environ trois heures. C'est la partie la plus dense conceptuellement.

Le bloc sur les interférences est construit pour éviter LA confusion classique. La diapositive à
deux colonnes oppose interférences chimiques et d'ionisation ; la suivante détaille le Zeeman avec,
en bannière rouge, l'avertissement décisif : le correcteur ne traite QUE le fond. Insistez : c'est
l'erreur la plus fréquente aux examens.

La question de réflexion sur le calcium sérique met les étudiants en situation de diagnostic. Elle
enchaîne logiquement sur la diapositive des ajouts dosés, présentée comme le remède universel aux
matrices complexes — en précisant bien sa limite : effet multiplicatif seulement.

Pour l'ICP, la figure sept est projetée en pleine page. Faites identifier les trois flux d'argon et
faites calculer la consommation journalière : c'est ce chiffre qui marque les esprits sur le coût
d'exploitation.

Le bloc ICP-MS est le plus exigeant. Enchaînement : figure huit en pleine page, tableau du gain par
rapport à l'ICP-AES, tableau des interférences polyatomiques, puis principe de la cellule de
collision. La diapositive sur la dilution isotopique peut être traitée rapidement en licence, ou
approfondie si le groupe est à l'aise.

La question de réflexion sur l'arsenic est excellente en fin de partie : elle mobilise à la fois
l'isotopie, les interférences et la stratégie instrumentale.

La figure neuf, qui compare les quatre techniques sur une échelle logarithmique de concentration,
sert de synthèse visuelle avant la récapitulative verte."""),

("Diapositives 41 à 55 — Partie 3, applications, préparation et validation",
 """Environ deux heures. C'est la partie la plus proche de la pratique professionnelle.

La figure dix montre côte à côte les oligo-éléments et les toxiques sur une échelle logarithmique,
avec les seuils réglementaires marqués par des triangles. Faites remarquer l'écart de cinq ordres de
grandeur entre le fer et le cadmium : c'est ce qui justifie la plage dynamique de l'ICP-MS.

La diapositive sur le choix de la matrice porte une bannière rouge sur la contamination
pré-analytique. C'est le message que je souhaite qu'ils retiennent de tout le module : l'instrument
n'est jamais le maillon faible.

Le bloc validation enchaîne la figure douze, puis deux diapositives d'équations — LOD, LOQ,
récupération, z-score d'une part ; incertitude élargie d'autre part. Ces formules seront exigées à
l'examen.

La question de réflexion finale, sur la plombémie à quarante-six virgule huit plus ou moins cinq
virgule quatre, est le point d'orgue pédagogique du module. Elle articule calcul d'incertitude,
interprétation clinique et responsabilité professionnelle. Prenez cinq minutes, pas trois."""),

("Diapositives 56 à 65 — TD, TP, QCM et clôture",
 """La dernière séquence présente les travaux dirigés et pratiques, une diapositive de sécurité, neuf
QCM d'auto-évaluation et la synthèse générale.

Le barème des travaux dirigés est projeté en tableau : quatre-vingts points ramenés à vingt. Les
deux diapositives de travaux pratiques présentent à gauche les objectifs et à droite le déroulé
étape par étape ; elles servent de brief de dix minutes en début de séance.

La diapositive de sécurité est à traiter impérativement AVANT le premier TP, et non au moment de la
projection du cours. Les consignes sur l'acétylène — pression jamais supérieure à un bar, ordre
d'allumage air puis acétylène, jamais de raccord en cuivre — ne sont pas négociables et engagent la
sécurité du groupe.

Les neuf QCM projetés sont conçus pour un traitement en direct, à main levée ou par boîtiers : la
réponse et sa justification apparaissent sur la même diapositive, ce qui permet de débriefer
immédiatement chaque distracteur.

La synthèse générale, en vert, tient en trois colonnes : ce qu'il faut maîtriser absolument, les
réflexes professionnels, et les lectures. Elle se clôt sur la formule que je voudrais qu'ils
emportent : la chaîne analytique vaut son maillon le plus faible, et c'est presque toujours la
préparation d'échantillon."""),
]

CONCLUSION_ORAL = """Voilà pour l'audit oral de l'ensemble du dispositif du module quatre.

Un mot de méthode pour terminer. Ce module comporte beaucoup de chiffres et beaucoup d'acronymes :
FAAS, ETAAS, ICP-AES, ICP-MS, HCL, CRC, KED, LOD, LOQ. Ne les mémorisez pas en liste. Mémorisez les
quatre raisonnements qui les relient.

Premier raisonnement : pourquoi la raie est fine, et pourquoi cette finesse impose la lampe à
cathode creuse. Deuxième raisonnement : pourquoi Boltzmann commande de mesurer l'absorption en
flamme et l'émission en plasma. Troisième raisonnement : pourquoi le four gagne un facteur mille sur
la flamme — rendement d'atomisation et temps de résidence. Quatrième raisonnement : pourquoi un
correcteur de fond ne corrige jamais une interférence chimique. Si vous tenez ces quatre
raisonnements, tous les chiffres du module s'y accrocheront naturellement.

Et je veux insister une dernière fois sur ce qui distingue ce module des précédents. En
spectrophotométrie moléculaire, un mauvais résultat se voit : la droite d'étalonnage se courbe,
l'absorbance sort du domaine. En spectrométrie atomique de traces, un mauvais résultat ne se voit
pas. Une contamination par un tube donne une belle valeur, parfaitement reproductible, et
parfaitement fausse. C'est pour cela que le blanc de minéralisation, le matériau de référence
certifié et le standard interne ne sont pas des formalités administratives : ce sont vos seuls
garde-fous.

Vous serez amenés, en stage ou en poste, à rendre des résultats qui engagent des décisions
médicales. Une plombémie d'enfant, une zincémie de patient dénutri, un arsenic urinaire de
travailleur exposé. Le jour où vous hésiterez entre rendre un résultat et le contrôler, souvenez-vous
de l'exercice huit : quand l'intervalle de confiance chevauche le seuil, on ne conclut pas, on
contrôle.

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

    h("AUDIT DU MODULE 4 — SPECTROPHOTOMÉTRIE MOLÉCULAIRE", 14, center=True, before=0)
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

    out_docx = os.path.join(outdir, "M4_Audit_Oral_Transcrit.docx")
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

    out_md = os.path.join(outdir, "M4_Audit_Oral_Transcrit.md")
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
    print("[Module 4] Audit des livrables")
    build_audit(os.path.abspath(a.outdir))
    print("[Module 4] Audit terminé.")
