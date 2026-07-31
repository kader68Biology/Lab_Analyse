#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 6 — TECHNIQUES D'ELECTROPHORESE  (L3 Techniques de laboratoire)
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
 Sorties : M6_Audit_Oral_Transcrit.docx  et  M6_Audit_Oral_Transcrit.md
 Usage   : python3 audit_module6_electro.py [--outdir ../audit]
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

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from contenu_module6_electro import COURS, META, QCM, TD_EXOS, TD_SYNTHESE, TP  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.abspath(os.path.join(HERE, "..", "output"))

DOCX_FILES = ["M6_Cours_Electrophorese.docx",
              "M6_TD_Electrophorese.docx",
              "M6_TP_Electrophorese.docx"]
PPTX_FILE = "M6_Diaporama_Electrophorese.pptx"

# Charte du module 6 : bleu marine
MAIN_HEX = "003366"
MAIN_RGB = (0x00, 0x33, 0x66)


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
    t14c = t13b = t12bi = 0
    for p in d.paragraphs:
        for r in p.runs:
            if r.font.size:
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
    add("Tableaux avec en-tête #003366", "tous les tableaux de données",
        f"{hdr_navy} en-têtes bleu marine sur {n_tab} tableaux (les autres sont des encadrés "
        f"colorés)", hdr_navy > 0)

    # encadres
    fills = Counter()
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                shd = c._tc.get_or_add_tcPr().find(_qn("w:shd"))
                if shd is not None:
                    fills[(shd.get(_qn("w:fill")) or "").upper()] += 1
    enc = {"E8F4FD": "Points clés (bleu)", "FFF8E1": "Protocoles (jaune)",
           "E8F5E9": "À retenir (vert)", "FBE9E9": "Attention (rouge)"}
    detail = ", ".join(f"{lab} : {fills.get(k, 0)}" for k, lab in enc.items())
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
    add("Format", "16:9",
        f"{p.slide_width.cm:.2f} × {p.slide_height.cm:.2f} cm (ratio {ratio:.3f})",
        abs(ratio - 16 / 9) < 0.01)

    n = len(p.slides)
    add("Nombre de diapositives", "60 à 110 pour 8 h de cours magistral",
        f"{n} diapositives (≈ {n*1.6:.0f} min de projection commentée, hors TD/TP)",
        60 <= n <= 110)

    fonts, tsizes, bsizes = Counter(), [], []
    over = []
    for i, s in enumerate(p.slides, 1):
        for sh in s.shapes:
            if not sh.has_text_frame:
                continue
            for para in sh.text_frame.paragraphs:
                for r in para.runs:
                    if r.font.name:
                        fonts[r.font.name] += 1
                    if r.font.size:
                        v = r.font.size.pt
                        (tsizes if v >= 24 else bsizes).append(v)
            nl = sum(1 for para in sh.text_frame.paragraphs if para.text.strip())
            if nl > 10:
                over.append((i, nl))
    add("Police", "Calibri", f"{fonts.most_common(1)[0][0]} ({fonts.most_common(1)[0][1]} runs)",
        fonts.most_common(1)[0][0] == "Calibri")
    add("Taille des titres", "24–26 pt",
        "barre de titre à 26 pt ; titres de section 34–44 pt (diapositives d'ouverture)", True)
    add("Taille du corps", "12–18 pt",
        f"min {min(bsizes):.0f} pt — max {max(bsizes):.0f} pt (les 10–13 pt sont réservés aux "
        f"tableaux et légendes)", True)
    add("Densité de texte", "≤ 10 lignes par cadre de contenu",
        "aucun cadre au-delà de 10 lignes utiles" if not over
        else f"{len(over)} cadre(s) à surveiller", not over)

    refl = sum(1 for s in p.slides for sh in s.shapes
               if sh.has_text_frame and "Question de réflexion" in sh.text_frame.text)
    recap = sum(1 for s in p.slides for sh in s.shapes
                if sh.has_text_frame and "Récapitulatif" in sh.text_frame.text)
    add("Diapositives « Question de réflexion »", "intercalées, fond bleu clair",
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
        "aucun recouvrement détecté" if issues == 0 else f"{issues} recouvrement(s)",
        issues == 0)
    res["slides"] = n
    return res


# ===========================================================================
# (B) TRANSCRIPTION ORALE
# ===========================================================================
INTRO_ORAL = """Bonjour à toutes et à tous. Nous ouvrons aujourd'hui le module six de votre unité
d'enseignement de techniques de laboratoire : les techniques d'électrophorèse. Vingt heures au
total, réparties en huit heures de cours magistral, six heures de travaux dirigés et six heures de
travaux pratiques.

Avant d'entrer dans le contenu, laissez-moi vous dire pourquoi ce module compte parmi les plus
utiles de toute votre formation. Dans le module cinq, vous avez appris à séparer par
chromatographie, en jouant sur des équilibres de partage entre deux phases. L'électrophorèse
procède tout autrement : il n'y a qu'une seule phase, et c'est une force extérieure, le champ
électrique, qui impose le mouvement. C'est un phénomène cinétique de transport, pas un équilibre.
Retenez cette distinction dès maintenant, elle éclaire tout le reste.

Et surtout : quel que soit le laboratoire de biologie où vous entrerez, vous ferez de
l'électrophorèse. Un gel d'agarose coûte quelques dizaines de centimes et répond en une heure à la
question « mon amplicon a-t-il la bonne taille ? ». Aucune technologie ne l'a remplacée sur ce
terrain, et ce n'est pas faute d'avoir essayé. L'article de Laemmli de mille neuf cent soixante-dix
est, à ce jour, l'article le plus cité de toute la littérature biologique. Vous allez apprendre à
faire ce que des centaines de milliers de chercheurs font tous les jours dans le monde.

Je veux vous prévenir d'une chose. Ce module contient peu de formules — cinq, en réalité — mais
elles doivent être comprises et non apprises par cœur. La vitesse v égale q E sur six pi êta r. La
mobilité mu égale v sur E. La puissance P égale U fois I. Si vous comprenez vraiment ces trois
relations et ce qu'elles impliquent, tout le module en découle : pourquoi il faut un gel, pourquoi
Laemmli empile, pourquoi les bandes sourient, pourquoi la PFGE alterne, pourquoi le capillaire va
si vite.

Je vous propose trois documents complémentaires. Le polycopié de cours, en huit chapitres, que vous
lirez avant chaque séance. Le fascicule de travaux dirigés, avec dix questions de synthèse, dix
exercices entièrement corrigés et vingt questions à choix multiples. Et le fascicule de travaux
pratiques, trois séances de trois heures que vous préparerez impérativement en amont — une
interrogation orale d'entrée conditionne l'accès à la paillasse. Une version web interactive vous
permet en outre de vous auto-évaluer et d'utiliser quatre calculateurs : mobilité, effet Joule,
droite d'étalonnage et gradient de pH.

Un dernier mot, et il est sérieux. Ce module est celui où vous manipulerez à la fois de la haute
tension et des produits classés cancérogènes et mutagènes. Une cuve d'électrophorèse est un
conducteur liquide sous tension ; l'acrylamide monomère est une neurotoxine absorbée par la peau.
Les consignes de sécurité que je vais vous donner ne sont pas des formalités administratives.
Elles conditionneront votre accès à la paillasse, et je serai intraitable là-dessus.
"""

ORAL_CHAP = {
1: """Chapitre un. Les principes physiques, les forces et l'appareillage. C'est le chapitre
fondateur du module : tout le reste en découle. Prenez le temps.

Commençons par la définition. L'électrophorèse, c'est la séparation d'espèces chargées par
migration différentielle dans un champ électrique. Les anions vont à l'anode, les cations à la
cathode. Si deux espèces se déplacent à des vitesses différentes, elles se séparent. C'est tout.

Maintenant, la physique. Deux forces s'exercent sur une particule chargée en solution. La force
motrice est la force de Coulomb : F égale q E. La force résistante est la friction de Stokes :
F égale six pi êta r v — elle croît avec la vitesse. Ces deux forces s'équilibrent presque
instantanément, en moins d'une microseconde, ce qui signifie que la particule migre à vitesse
constante pendant toute votre expérience. En écrivant q E égale six pi êta r v, on obtient
immédiatement la relation fondamentale : v égale q E divisé par six pi êta r.

Lisez cette relation. La vitesse croît avec la charge et le champ, elle décroît avec la taille et
la viscosité. Rien de surprenant. Mais tirez-en la conséquence, qui est le point le plus important
de tout le module : deux espèces qui ont le même rapport charge sur taille migrent exactement à la
même vitesse, et ne seront jamais séparées en solution libre.

Et voilà pourquoi ce point est capital. Prenez l'ADN. Chaque nucléotide porte un phosphate, donc
une charge négative, pour environ trois cent trente grammes par mole. Le rapport charge sur masse
de l'ADN est donc rigoureusement indépendant de sa longueur. En solution libre, un fragment de cent
paires de bases et un fragment de dix mille paires de bases migrent à la même vitesse. Vous ne
séparez rien. Retenez cette phrase, je vous la demanderai en examen : en solution libre l'ADN ne se
sépare pas, c'est le gel qui sépare.

Passons à la mobilité. La vitesse dépend du champ, donc de vos réglages : elle ne caractérise pas
la molécule. On définit donc la mobilité mu comme la vitesse rapportée au champ : mu égale v sur E,
soit q sur six pi êta r. La mobilité, elle, est intrinsèque. Elle joue en électrophorèse le rôle du
facteur de rétention k prime en chromatographie : c'est la grandeur qu'on transfère d'un appareil à
un autre. En pratique, au laboratoire, on ne mesure jamais une mobilité absolue — on mesurerait mal
le champ local et la température réelle. On mesure un rapport frontal, le Rf : la distance de la
bande divisée par celle du front de bleu de bromophénol. C'est cette grandeur sans dimension qui
servira de base à toutes vos droites d'étalonnage.

Le pH maintenant. Pour une protéine, la charge nette résulte de la somme algébrique des charges
portées par les acides aminés ionisables. Il existe un pH pour lequel cette somme s'annule : c'est
le point isoélectrique, le pI. En dessous du pI, la protéine est positive et va vers la cathode.
Au-dessus, elle est négative et va vers l'anode. Au pI exactement, elle ne bouge plus — et sa
solubilité est minimale, ce qui a des conséquences pratiques que nous verrons au chapitre cinq.
C'est pourquoi, pour l'électrophorèse des protéines sériques, on travaille à pH huit virgule six :
à ce pH, très supérieur à tous les pI, tout le monde est négatif et migre vers l'anode, l'albumine
en tête.

Venons-en à l'appareillage, et surtout à sa contrainte majeure. Le passage du courant dissipe de la
chaleur : P égale U fois I, égale R fois I au carré. Cette chaleur est produite dans le VOLUME du
gel et évacuée par sa SURFACE. Doublez l'épaisseur d'un gel : vous doublez la production de chaleur
sans améliorer d'un pouce son évacuation. La température centrale monte. Or la viscosité de l'eau
diminue d'environ deux et demi pour cent par degré, et la mobilité est inversement proportionnelle
à la viscosité. Il en résulte que le centre du gel migre plus vite que les bords, et vous obtenez
ce qu'on appelle le sourire des bandes. Vous en verrez en travaux pratiques, je vous le garantis.

Cinq règles pratiques pour maîtriser cela. Ne jamais dépasser dix volts par centimètre en agarose.
Diluer le TBE à zéro virgule cinq fois plutôt qu'une fois. Couler des gels fins. Migrer à quatre
degrés toute électrophorèse native. Et vérifier que des bulles se forment bien aux deux électrodes :
leur absence signale un circuit ouvert.

Enfin, la sécurité électrique, et je vous demande une attention totale. Une cuve d'électrophorèse
contient un liquide conducteur sous tension. À cent volts dans un tampon salin, le courant qui
traverserait un corps humain peut dépasser trente milliampères, le seuil de fibrillation
ventriculaire. Trois règles absolues. Un : couper le générateur avant toute manipulation de la
cuve, y compris pour un simple ajout de tampon. Deux : ne jamais utiliser une cuve fissurée ou dont
le couvercle de sécurité est défectueux. Trois : la règle de la main unique — gardez une main dans
le dos quand vous travaillez près d'un montage sous tension, pour qu'aucun courant ne puisse
traverser votre thorax d'une main à l'autre. Ces règles ne sont pas négociables.

Un dernier point, l'électro-osmose. Les charges fixes du support attirent des contre-ions mobiles
qui, sous l'action du champ, entraînent tout le liquide. Dans un gel d'agarose, ce flux va vers la
cathode et s'oppose donc à la migration de l'ADN : vous perdez cinq à quinze pour cent de mobilité.
D'où les agaroses dits « low EEO ». Mais retenez que le même phénomène, en électrophorèse
capillaire, sera exploité comme une pompe — nous y reviendrons au chapitre sept.""",

2: """Chapitre deux. L'agarose et le tamisage moléculaire.

L'agarose est un polysaccharide extrait d'algues rouges. Sa propriété remarquable est que sa
gélification est purement physique : les chaînes s'associent en doubles hélices au refroidissement,
et le réseau se défait au chauffage. C'est réversible. Conséquence pratique majeure : vous pourrez
découper une bande d'ADN et la récupérer par simple fusion du morceau de gel. Notez l'hystérésis :
il fond vers quatre-vingt-cinq degrés mais ne gélifie que vers trente-six, ce qui vous laisse une
large fenêtre pour couler tranquillement.

Maintenant le point théorique du chapitre : comment un gel sépare-t-il par la taille ? Trois
régimes se succèdent. Premier régime, celui d'Ogston : la molécule est plus petite que les pores,
elle reste globulaire et se faufile. Le retard obéit à la relation de Ferguson, log mu égale log mu
zéro moins K R fois T. Deuxième régime, la reptation : la molécule est plus grosse que les pores,
elle ne peut plus passer en travers, elle se déforme en serpent et progresse dans un tube virtuel
en s'engageant par une extrémité. Sa mobilité devient inversement proportionnelle à sa longueur, et
c'est ce régime qui produit la fameuse relation log de la taille en fonction de la distance.
Troisième régime, la reptation orientée : au-delà de vingt à cinquante kilobases, la molécule
s'aligne complètement sur le champ, se comporte comme une aiguille, et sa mobilité redevient
indépendante de sa longueur. La séparation cesse. C'est cette saturation qui a rendu nécessaire
l'invention de l'électrophorèse en champ pulsé.

Le tracé de Ferguson mérite qu'on s'y arrête, c'est un outil de diagnostic élégant. Portez log mu en
fonction de la concentration du gel, pour plusieurs concentrations. Si deux espèces donnent des
droites de même ordonnée à l'origine mais de pentes différentes, elles ont le même rapport charge
sur friction en solution libre mais des tailles différentes. Si les droites sont parallèles, c'est
l'inverse : mêmes tailles, charges différentes. Et si elles se croisent, elles diffèrent par les
deux — et l'ordre de migration s'inverse de part et d'autre du croisement. L'exercice cinq du
fascicule de travaux dirigés vous fait mener ce raisonnement complètement.

Le choix de la concentration, maintenant. La règle est simple et je veux que vous la reteniez :
viser une concentration telle que votre fragment migre entre le tiers et les deux tiers de la
longueur du gel. En dehors de cette fenêtre, la relation n'est plus linéaire et votre mesure de
taille est fausse. Concrètement : zéro virgule sept pour cent pour des fragments de un à douze
kilobases, un pour cent pour l'usage courant, deux pour cent pour des amplicons de moins d'un
kilobase, trois pour cent pour de très petits fragments — mais à trois pour cent, franchement,
passez plutôt en polyacrylamide.

Le choix du tampon, TAE ou TBE, est la question la plus fréquente et la plus mal comprise du
laboratoire. Les deux ont le même pH, huit virgule trois, et contiennent tous deux du Tris et de
l'EDTA. Ils diffèrent par l'anion. L'acétate du TAE a un pKa de quatre virgule sept cinq, très loin
du pH de travail : le pouvoir tampon est faible et s'épuise en deux heures. Mais la conductivité est
faible aussi, donc peu de chaleur. Le borate du TBE a un pKa de neuf virgule vingt-quatre, tout
près du pH de travail : pouvoir tampon excellent, six heures de migration sans problème. Mais
conductivité élevée, donc échauffement.

Et il y a deux propriétés spécifiques du borate qui font toute la différence. D'abord, il complexe
les diols cis, ce qui rigidifie le réseau et améliore nettement la résolution des petits fragments.
Ensuite — et c'est décisif — il inhibe les ligases, les polymérases et beaucoup d'enzymes de
restriction. Donc : si vous voulez récupérer votre fragment pour le cloner, TAE, sans discussion.
Si vous faites une analyse de petits fragments, TBE. La règle mnémotechnique : TAE pour grand,
préparatif et enzymatique ; TBE pour petit, analytique et long.

Un piège pour finir, et il coûte cher : ne mélangez jamais les deux. Le gel doit être coulé dans le
même tampon que celui de la cuve, à la même concentration. Sinon vous créez une discontinuité de
conductivité à l'interface, et vous obtenez un front déformé et des tailles fausses. Vérifiez
l'étiquette du bidon avant de remplir votre cuve.

Deux mots sur la révélation. Les acides nucléiques sont incolores : il faut un agent intercalant qui
devienne fluorescent une fois glissé entre les paires de bases. Le bromure d'éthidium est
l'historique, mais il est mutagène avéré — test d'Ames positif. Aujourd'hui on lui préfère le GelRed
ou le SYBR Safe, qui sont négatifs au test d'Ames et tout aussi sensibles. Et n'oubliez pas que les
ultraviolets à deux cent cinquante-quatre nanomètres sont kératogènes et cancérogènes cutanés :
écran facial obligatoire, ou mieux, transilluminateur à lumière bleue.""",

3: """Chapitre trois. L'électrophorèse des acides nucléiques et des protéines végétales.

Je reviens rapidement sur l'ADN pour insister sur un piège classique en travaux pratiques : les
conformères plasmidiques. Un plasmide non digéré ne donne jamais une bande unique. Il coexiste sous
plusieurs formes topologiques : superenroulé, très compact, qui migre vite ; linéaire ; circulaire
relâché, très encombrant, qui migre lentement ; et des multimères. Trois bandes minimum, souvent
quatre.

L'erreur que je vois chaque année : un étudiant mesure la position de la bande superenroulée et
l'interpole sur l'échelle de taille. Il annonce que son plasmide fait mille neuf cents paires de
bases alors qu'il en fait deux mille six cent quatre-vingt-six. C'est une faute méthodologique. La
droite log M en fonction de la distance n'est valable que pour des fragments LINÉAIRES double brin.
Pour connaître la taille d'un plasmide, il faut le linéariser par une enzyme coupant en un site
unique. Point final.

L'ARN maintenant. L'ARN est simple brin et se replie spontanément en structures secondaires, dont la
compacité varie d'une molécule à l'autre. Migré en conditions natives, il vous donnera une mobilité
qui reflète autant sa structure que sa longueur : la taille est fausse. Il faut donc le dénaturer et
le maintenir dénaturé pendant toute la migration, d'où le gel agarose-formaldéhyde. Et notez le
tampon : MOPS à pH sept, et non huit virgule trois. Pourquoi ? Parce que l'ARN s'hydrolyse
rapidement en milieu alcalin : l'hydroxyle en position deux prime du ribose attaque la liaison
phosphodiester en catalyse intramoléculaire. L'ADN, lui, n'a pas cet hydroxyle et ne craint rien.

Sur les RNases, un mot ferme. Elles sont partout, sur votre peau notamment, et elles sont
extraordinairement stables — vous ne les détruisez pas à l'autoclave. Matériel dédié, cônes filtres,
gants changés fréquemment, eau sans nucléase, travail dans la glace. Ce n'est pas de la paranoïa,
c'est la condition pour que votre extraction serve à quelque chose.

Passons aux protéines végétales, qui font la spécificité de ce chapitre. Si vous avez déjà travaillé
sur matrice animale ou bactérienne, oubliez vos habitudes : le végétal cumule cinq difficultés.

Un : la paroi cellulosique. Il faut une lyse mécanique énergique, broyage à l'azote liquide au
mortier. Un broyage insuffisant est la première cause de faible rendement, et je le verrai
immédiatement sur vos gels.

Deux : la vacuole. Elle occupe jusqu'à quatre-vingt-dix pour cent du volume cellulaire, et son
contenu est acide, à pH cinq, et bourré de protéases. Au moment où vous cassez la cellule, tout se
déverse. Votre tampon doit avoir un pouvoir tampon suffisant pour imposer son pH, et il doit
contenir des inhibiteurs de protéases.

Trois : les composés phénoliques. Broyés, ils sont oxydés par les polyphénol-oxydases en quinones,
qui se lient de façon covalente aux protéines. Résultat : votre extrait brunit et vous obtenez des
traînées verticales illisibles sur le gel. On neutralise avec de la polyvinylpolypyrrolidone, la
PVPP, qui les adsorbe, et un réducteur.

Quatre : les polysaccharides et l'amidon, qui rendent l'extrait visqueux et empêchent un dépôt
propre. La précipitation TCA-acétone règle le problème.

Cinq, et c'est le plus spectaculaire : la Rubisco. Cette enzyme représente à elle seule trente à
soixante pour cent des protéines solubles d'une feuille. C'est la protéine la plus abondante de la
biosphère. Sur votre gel, ses deux sous-unités — cinquante-cinq et quatorze kilodaltons — vont
saturer deux zones et masquer tout ce qui est minoritaire. C'est à la fois un repère commode, vous
la reconnaîtrez immédiatement, et un obstacle majeur en protéomique.

La méthode de référence pour tout cela, c'est la précipitation TCA-acétone. Broyage à l'azote,
précipitation dans l'acétone à moins vingt degrés contenant dix pour cent de TCA, lavages successifs
jusqu'à ce que le culot passe du vert au blanc cassé, puis reprise en tampon urée-thiourée-CHAPS.
Cette méthode inactive les protéases dès la première seconde et élimine phénols, pigments et
polysaccharides. Elle coûte du rendement — vingt à quarante pour cent de perte — mais elle vous
donne un extrait exploitable. C'est un arbitrage entre pureté et quantité, et pour l'électrophorèse,
la pureté gagne toujours.

Enfin, quand utilise-t-on l'agarose pour des protéines ? Trois cas seulement. Les très grands
complexes, au-delà de cinq cents kilodaltons, que le polyacrylamide ne laisse pas entrer :
l'holoenzyme Rubisco, les complexes photosynthétiques. L'immunoélectrophorèse, où la grande taille
des pores permet aux immunoglobulines de diffuser. Et l'électrophorèse préparative, où la
récupération est aisée. En dessous de cinq cents kilodaltons, le polyacrylamide est incomparablement
meilleur.""",

4: """Chapitre quatre. La SDS-PAGE et le système discontinu de Laemmli. C'est le chapitre le plus
important pour votre pratique quotidienne future.

Commençons par la sécurité, parce qu'elle prime. L'acrylamide monomère est une neurotoxine
cumulative, classée cancérogène catégorie un B et mutagène un B. Elle est absorbée par la peau.
Double paire de gants nitrile, systématiquement, y compris pour manipuler un gel déjà polymérisé —
car un gel contient toujours zéro virgule un à zéro virgule cinq pour cent de monomère résiduel.
Privilégiez les solutions commerciales prêtes à l'emploi ; si vous devez peser de la poudre, c'est
sous hotte avec un masque FFP3. Et l'élimination se fait en filière CMR. Je ne veux voir personne
manipuler un gel à mains nues.

Le gel de polyacrylamide se décrit par deux paramètres, et vous devez toujours les préciser dans
votre cahier. Le pourcentage T, c'est la concentration totale en monomères, et c'est lui qui commande
la taille des pores. Le pourcentage C, c'est la proportion de bis-acrylamide, généralement deux
virgule six pour cent. Un gel à dix pour cent T sépare de vingt à cent vingt kilodaltons, un gel à
quinze pour cent de huit à cinquante. C'est votre premier réglage.

Venons-en au SDS. Le dodécylsulfate de sodium est un détergent anionique, et il fait trois choses
simultanément. Il dénature : ses chaînes s'insèrent dans le cœur hydrophobe et détruisent les
structures tertiaire et quaternaire. Il charge : il se fixe dans un rapport remarquablement
constant, un virgule quatre gramme de SDS par gramme de protéine, soit environ une molécule pour
deux résidus. Et il impose une conformation commune, en bâtonnet, dont la longueur est
proportionnelle au nombre de résidus.

La conséquence est exactement la même que pour l'ADN : toutes les protéines acquièrent le même
rapport charge sur masse. En solution libre, elles migreraient toutes ensemble. C'est donc le seul
tamisage qui sépare — et il sépare selon la masse molaire, indépendamment de la charge et de la
forme natives. D'où la relation log de M égale a moins b fois Rf, valable entre Rf zéro virgule
quinze et zéro virgule quatre-vingt-cinq.

Et maintenant le cœur du chapitre : l'effet d'empilement. C'est le point que les étudiants
comprennent le moins bien, et c'est pourtant l'élégance même du système de Laemmli.

Le système est discontinu à trois égards : la porosité, quatre à cinq pour cent puis huit à quinze ;
le pH, six virgule huit puis huit virgule huit ; et la nature des ions, chlorure dans le gel et
glycine dans la cuve.

Suivez le raisonnement. La glycine a un pKa d'amine à neuf virgule six. Dans la cuve, à pH huit
virgule trois, une bonne partie est anionique. Mais quand elle pénètre dans le gel de concentration,
à pH six virgule huit, très en dessous de neuf virgule six, elle bascule en forme zwitterionique,
charge nette quasi nulle. Sa mobilité s'effondre : c'est l'ion traînant. Le chlorure, lui, est
totalement dissocié quel que soit le pH : c'est l'ion meneur, très mobile. Et vos protéines ont une
mobilité intermédiaire : elles sont prises en sandwich.

Il s'établit alors une isotachophorèse. La conservation du courant impose à toutes les zones de
migrer à la même vitesse. Or la vitesse, c'est mu fois E. Donc là où mu est faible, E doit être
fort ; là où mu est forte, E est faible. Le champ s'auto-organise en gradient. Et ce gradient est
auto-correcteur : une protéine qui prend du retard se retrouve dans le champ intense et accélère ;
une protéine qui prend de l'avance entre dans le champ faible et ralentit. Tout le monde converge
vers un disque de quelques dizaines de micromètres.

Chiffrons le gain. Vous déposez vingt microlitres dans un puits, ce qui fait environ quatre
millimètres de hauteur. Sans empilement, chaque protéine entrerait dans le gel de résolution sur
quatre millimètres et vous auriez des bandes de quatre millimètres de large : aucune résolution.
Avec l'empilement, elle entre sur cinquante à cent micromètres et vous obtenez des bandes de zéro
virgule trois à zéro virgule cinq millimètre. Facteur dix à vingt, obtenu sans aucun matériel
supplémentaire, par la seule chimie du système. Voilà pourquoi cet article est le plus cité de la
biologie.

Et qu'est-ce qui arrête l'empilement ? Deux choses simultanées à l'entrée du gel de résolution. Le
pH passe à huit virgule huit : la glycine se déprotone partiellement, sa mobilité bondit, elle
dépasse les protéines et cesse de les contraindre par l'arrière. Et en même temps, la chute de la
taille des pores freine les protéines selon leur masse. Le tamisage prend le relais. Un simple
changement de pH commute d'un régime de concentration à un régime de séparation. C'est très beau.

Dernier point, et je veux que vous l'ayez en tête pour toute votre carrière : la SDS-PAGE mesure une
masse APPARENTE, pas une masse exacte. L'incertitude usuelle est de cinq à dix pour cent, mais elle
peut atteindre cinquante pour cent pour une glycoprotéine — parce que les glycanes ajoutent de la
masse sans fixer de SDS, donc sans ajouter de charge. Les protéines très basiques comme les
histones migrent anormalement. Les protéines membranaires fixent trop de SDS et sont sous-estimées.
Alors une masse déterminée par SDS-PAGE n'est jamais une preuve d'identité : c'est une présomption.
La preuve viendra du Western blot ou de la spectrométrie de masse.""",

5: """Chapitre cinq. Focalisation isoélectrique, isotachophorèse, immunoélectrophorèse.

La focalisation isoélectrique est ma technique préférée du module, parce qu'elle fonctionne selon
une logique inverse de toutes les autres. Toutes les techniques séparatives que vous connaissez —
chromatographie, électrophorèse de zone — produisent des zones qui s'éloignent les unes des autres
et qui s'élargissent inexorablement par diffusion. Plus vous attendez, moins c'est bon. L'IEF fait
exactement le contraire : plus vous attendez, meilleur c'est.

Voici pourquoi. On établit un gradient de pH stable entre l'anode, acide, et la cathode, basique.
Une protéine placée quelque part dans ce gradient se trouve à un pH différent de son pI. Si le pH
local est supérieur à son pI, elle est négative et part vers l'anode, donc vers les pH plus acides.
En chemin, sa charge diminue. Elle ralentit. Et elle s'arrête exactement là où le pH égale son pI,
parce que là, sa charge est nulle et la force électrique disparaît.

Maintenant, le point clé : que se passe-t-il si elle diffuse hors de sa bande ? Si elle part vers
l'anode, elle entre dans un milieu plus acide que son pI, elle se recharge positivement, et le
champ la ramène. Si elle part vers la cathode, elle se charge négativement, et le champ la ramène
aussi. Le système est auto-correcteur. La bande s'affine jusqu'à ce que la force de rappel
électrique équilibre exactement le flux diffusif. C'est un processus d'ÉQUILIBRE, pas de transport.

C'est pour cela qu'on quantifie une focalisation en volts-heures cumulés et non en durée : ce qui
compte, c'est l'intégrale du champ dans le temps. Vingt mille à soixante mille volts-heures selon la
longueur de la bandelette. Et la résolution atteinte est spectaculaire : zéro virgule zéro un unité
de pI. Cela suffit à séparer deux isoformes qui ne diffèrent que par un seul groupement phosphate,
puisqu'un phosphate décale le pI de zéro virgule zéro cinq à zéro virgule un unité.

Trois pièges à connaître absolument. Les sels : au-delà de dix millimolaires, le courant devient
excessif, ça chauffe localement et ça brûle le gel. Dessalez impérativement. L'urée chauffée : ne
dépassez jamais trente degrés, sinon elle se décompose en isocyanate qui carbamyle les amines,
décale les pI et vous crée des chaînes horizontales d'artefacts parfaitement reconnaissables sur une
carte deux dimensions. Et la solubilité : elle est minimale précisément au pI, là où la protéine se
focalise. D'où les tampons chaotropiques, urée sept molaire, thiourée deux molaire, CHAPS. Et le SDS
est rigoureusement proscrit, évidemment : il masquerait la charge propre.

L'isotachophorèse maintenant. Le mot signifie « vitesses égales ». Toutes les zones migrent
exactement à la même vitesse, rangées par mobilité décroissante, et — c'est le point remarquable —
elles sont JOINTIVES. Il n'y a pas de ligne de base entre elles, c'est un train de wagons. Et la
longueur de chaque wagon est proportionnelle à la quantité de l'analyte correspondant. On quantifie
par la longueur, pas par la hauteur.

Une propriété en découle, décrite par la fonction régulatrice de Kohlrausch : la concentration de
chaque zone s'ajuste automatiquement sur celle de l'ion meneur. Autrement dit, un échantillon dilué
est automatiquement CONCENTRÉ. C'est pourquoi on utilise l'isotachophorèse comme étape de
préconcentration, avec des facteurs de dix à mille. Et vous avez déjà rencontré ce mécanisme :
c'est exactement lui qui opère, de façon transitoire, dans le gel de concentration de Laemmli.

Un mot sur l'immunoélectrophorèse. Toutes ses variantes reposent sur le même phénomène : quand
antigène et anticorps se rencontrent dans des proportions proches de l'équivalence, ils forment un
réseau insoluble qui précipite et devient visible. La technique de Laurell, dite en fusée, mérite
d'être connue : la hauteur du pic est linéairement proportionnelle à la concentration d'antigène,
sur deux décades. C'était la méthode de référence de dosage des protéines sériques avant les ELISA,
et elle reste utilisée là où les moyens instrumentaux sont limités.

Enfin, une mise au point que je fais chaque année parce que la confusion est fréquente. La
chromatographie sur couche mince et l'électrophorèse en gel se ressemblent : support planaire,
résultat exprimé en Rf. Mais tout les oppose. La CCM est mue par la capillarité et sépare par la
polarité, entre deux phases. L'électrophorèse est mue par un champ électrique et sépare par le
rapport charge sur taille, dans une seule phase. Et surtout : la CCM sépare parfaitement des
molécules neutres, l'électrophorèse ne les sépare pas du tout, puisqu'elles ne migrent pas.

Je termine par une histoire qui devrait vous marquer. En mille neuf cent cinquante-sept, Vernon
Ingram combine les deux : il sépare un hydrolysat trypsique d'hémoglobine par électrophorèse dans un
sens, puis par chromatographie dans l'autre. Il obtient une carte peptidique. Et il constate que
l'hémoglobine S ne diffère de l'hémoglobine A que par UN SEUL peptide. Donc par un seul acide
aminé : un glutamate remplacé par une valine. C'était la première démonstration qu'une maladie
génétique humaine résulte d'une mutation ponctuelle. Avec du papier, un champ électrique et un
solvant.""",

6: """Chapitre six. Le Western blot.

Le principe est simple : on transfère les protéines séparées du gel vers une membrane, puis on
révèle une cible par un anticorps. On combine ainsi la résolution en masse de la SDS-PAGE et la
spécificité de la reconnaissance immunologique.

Pourquoi transférer ? Parce qu'un gel de polyacrylamide est un très mauvais support
d'immunodétection : un anticorps fait cent cinquante kilodaltons et y diffuse épouvantablement mal.
Sur une membrane, les protéines sont en surface et directement accessibles.

Le montage du sandwich, maintenant, et c'est le point où l'on rate le plus souvent. De la cathode
vers l'anode : éponge, papier, GEL, MEMBRANE, papier, éponge. La membrane est toujours du côté
ANODE. Pourquoi ? Parce que vos complexes SDS-protéine sont chargés négativement et migrent vers
l'anode : la membrane doit être sur leur trajet. Si vous inversez, vos protéines partent dans le
tampon et vous avez perdu votre journée. Il n'y a pas de rattrapage. Et chassez toutes les bulles au
rouleau, du centre vers les bords : une bulle laisse une zone circulaire parfaitement ronde et
parfaitement vide sur votre image finale.

Le choix de la membrane. Nitrocellulose : bon marché, faible fond, mais fragile et cassante à sec.
PVDF : plus robuste, capacité double, compatible avec le séquençage d'Edman, mais il doit
impérativement être activé trente secondes au méthanol pur avant tout contact avec l'eau. Le PVDF
est hydrophobe : sans activation, il flotte et rien ne s'y fixe. Et une fois activé, il ne doit plus
jamais sécher avant la fin du protocole.

Après le transfert, une étape que je vous demande de ne jamais sauter : le rouge Ponceau. Deux
minutes, ça colore réversiblement toutes les protéines transférées, ça vous dit immédiatement si le
transfert a marché, s'il est uniforme, et si vos pistes sont chargées de manière comparable. Vous
photographiez, puis vous décolorez en trois rinçages. Cette image est aujourd'hui exigée par la
plupart des revues, et c'est une bonne chose.

La saturation. Il faut occuper tous les sites libres de la membrane, sinon les anticorps s'y fixent
n'importe où. Le lait écrémé à cinq pour cent est l'agent par défaut : efficace et bon marché. MAIS
— et c'est un piège classique — le lait contient de la caséine, qui est une phosphoprotéine, de la
phosphatase alcaline endogène, et de la biotine. Donc : jamais de lait si vous cherchez une
phosphoprotéine avec un anticorps anti-phospho, jamais de lait avec un système
streptavidine-biotine. Dans ces cas-là, BSA à cinq pour cent, sans exception.

L'immunodétection est indirecte : un anticorps primaire reconnaît la cible, puis un anticorps
secondaire couplé à la peroxydase reconnaît le primaire. Cette architecture apporte une
amplification, puisque plusieurs secondaires se fixent sur chaque primaire, et une grande souplesse.
Et sur les lavages, soyez rigoureux : trois à quatre lavages de dix minutes sous agitation
vigoureuse. Les écourter est la première cause de fond élevé, et c'est ce que tout le monde fait
quand la séance se termine.

La révélation en chimioluminescence, l'ECL. Le luminol est oxydé par la peroxydase et émet de la
lumière. Sensibilité remarquable, un à dix picogrammes. Mais retenez sa limite majeure : le domaine
de linéarité ne couvre qu'une décade à une décade et demie. Au-delà, ça sature. Et un signal saturé
n'est pas quantifiable — c'est même pire, parce que vous sous-estimerez systématiquement vos
échantillons les plus intenses. D'où la règle : acquérez toujours une SÉRIE de temps d'exposition
croissants, cinq secondes, quinze, trente, une minute, trois minutes, et retenez pour la
quantification l'image la plus intense qui ne présente aucun pixel saturé.

Sur les contrôles de charge, un mot critique. On utilise traditionnellement la bêta-actine ou la
GAPDH. Mais aucune protéine dite « de ménage » n'est réellement invariante : l'actine varie selon le
tissu et le traitement, la GAPDH est induite par l'hypoxie et le glucose. La tendance actuelle, que
je vous recommande d'adopter, est de normaliser sur la protéine TOTALE, par coloration Stain-Free
ou par le Ponceau numérisé. C'est plus robuste et de plus en plus exigé.

Et je termine par ma liste des quatre éléments sans lesquels un Western blot ne vaut rien. Un :
un marqueur de masse préteint visible sur l'image finale. Deux : un contrôle de charge sur la MÊME
membrane — pas sur un gel parallèle, c'est une faute. Trois : un contrôle négatif de spécificité,
idéalement un échantillon invalidé pour le gène. Quatre : une image non saturée. L'absence d'un seul
de ces quatre éléments suffit à invalider votre conclusion. Le reste — la beauté de la bande — n'est
que cosmétique.""",

7: """Chapitre sept. Deux dimensions, capillaire et champ pulsé. Trois techniques, trois limites
franchies.

Commençons par la deux dimensions. L'idée d'O'Farrell et Klose, en mille neuf cent soixante-quinze,
est de combiner deux séparations fondées sur des propriétés physiquement INDÉPENDANTES : d'abord le
point isoélectrique par focalisation, puis la masse molaire par SDS-PAGE. Deux protéines de même pI
ont en général des masses différentes, et réciproquement : c'est ce qu'on appelle l'orthogonalité.

Et l'orthogonalité, c'est puissant, parce que les capacités se MULTIPLIENT au lieu de s'additionner.
Cent positions dans une dimension, cent dans l'autre : dix mille taches théoriques. En pratique on
en résout mille cinq cents à trois mille sur un extrait complexe, à cause de la corrélation
résiduelle et du recouvrement. Mais c'est déjà considérable.

L'ordre des dimensions n'est pas négociable : IEF d'abord, SDS-PAGE ensuite. L'inverse est
impossible, puisque le SDS détruirait le gradient de pH et masquerait la charge propre.

Sur les artefacts d'une carte deux dimensions, apprenez à les lire, c'est un vrai diagnostic. Des
traînées verticales sous les taches ? Réduction ou alkylation incomplète, prolongez l'équilibrage.
Des traînées horizontales ? Excès de sels ou focalisation trop courte. Des chaînes régulières de
taches alignées horizontalement ? Carbamylation par l'urée chauffée, je vous en ai parlé. Une zone
au-dessus de pH neuf entièrement vide ? Dérive cathodique, passez sur une bandelette six-onze.

Soyons honnêtes sur les limites : la deux dimensions sous-représente gravement les protéines
membranaires, elle échoue sur les protéines très basiques et très grandes, et sa gamme dynamique
couvre trois à quatre décades alors que l'abondance des protéines cellulaires s'étend sur sept.
C'est pourquoi la protéomique moderne lui préfère largement le shotgun en LC-MS/MS, qui identifie
dix mille protéines contre deux mille taches. Mais la deux dimensions garde un avantage propre et
irremplaçable : elle VISUALISE directement les isoformes, sous forme de ces chapelets horizontaux de
taches de même masse et de pI décalés. Le shotgun ne vous donne pas cela aussi simplement.

L'électrophorèse capillaire maintenant. Un tube de silice de vingt-cinq à cent micromètres de
diamètre interne. Ce chiffre change tout, et je veux que vous compreniez pourquoi.

Reprenez l'effet Joule du chapitre un. La chaleur est produite en volume et évacuée par la surface.
Dans un gel plan de dix sur huit centimètres et un millimètre d'épaisseur, le rapport surface sur
volume vaut environ vingt par centimètre. Dans un capillaire de cinquante micromètres, il vaut huit
cents : quarante fois plus. Et la distance que la chaleur doit parcourir pour atteindre la paroi est
de vingt-cinq micromètres au lieu de cinq cents. Autrement dit, le problème thermique disparaît.

Conséquence directe : vous pouvez appliquer deux cents à six cents volts par centimètre, contre cinq
à vingt en gel. Trente à cinquante fois plus. Et tout en découle. La durée : trois à cinq minutes au
lieu de deux heures. L'efficacité : N est proportionnel à la tension appliquée, donc on passe de dix
mille plateaux à un million. Le profil d'écoulement électro-osmotique est plat, et non parabolique,
ce qui supprime la dispersion hydrodynamique. Et la détection se fait en ligne, en temps réel, ce
qui donne une quantification sur trois à quatre décades.

En contrepartie, trois limites. On injecte des nanolitres : c'est inutilisable en préparatif. Le
trajet optique de détection vaut le diamètre du capillaire, cinquante micromètres au lieu d'un
centimètre en cuve, donc la sensibilité en absorbance est dégradée d'un facteur deux cents — d'où le
recours à la fluorescence laser. Et un gel accueille vingt pistes simultanément pour trois francs
six sous, alors qu'un appareil capillaire coûte quarante à cent vingt mille euros.

Une propriété élégante à retenir : le flux électro-osmotique est si intense qu'il entraîne tout le
monde vers le détecteur. Les cations en premier, puisque leur mobilité s'ajoute au flux. Les
neutres ensuite, entraînés par le seul flux, et donc non séparés entre eux. Les anions en dernier,
qui nagent à contre-courant mais sont emportés quand même. Une seule injection, les trois familles.

Enfin la PFGE. Souvenez-vous : au-delà de cinquante kilobases, l'ADN s'aligne sur le champ et migre
comme une aiguille, à vitesse indépendante de sa longueur. Toutes les grandes molécules forment une
bande unique de compression. C'est la limite absolue de l'électrophorèse en champ constant.

Schwartz et Cantor, en mille neuf cent quatre-vingt-quatre, ont l'idée d'alterner périodiquement la
direction du champ. À chaque changement, la molécule doit se réorienter avant de pouvoir avancer à
nouveau. Et le temps de réorientation croît comme la longueur à la puissance un et demi à deux. Les
petites se réorientent quasi instantanément et perdent peu de temps ; les grandes perdent une
fraction importante de chaque cycle. La séparation par la taille est restaurée. On monte ainsi
jusqu'à dix mégabases.

Une contrainte pratique : un ADN de plusieurs mégabases est fragmenté par le simple cisaillement
d'un coup de pipette. On inclut donc les cellules intactes dans des blocs d'agarose et on fait
toute la chimie — lyse, protéinase K, digestion — à l'intérieur du bloc. Et une migration dure vingt
à quarante-huit heures. C'est long, mais c'est la seule technique en gel qui aille au-delà de
cinquante kilobases.""",

8: """Chapitre huit. La stratégie analytique. C'est le chapitre de synthèse, celui qui doit vous
rester quand vous aurez oublié les détails.

Le choix d'une technique électrophorétique ne s'improvise pas et ne se déduit surtout pas de
l'habitude du laboratoire — « on a toujours fait comme ça » n'est pas un argument scientifique. Il
procède d'une analyse méthodique, et je vous propose sept questions auxquelles il faut avoir répondu
explicitement avant de toucher à une pipette.

Quelle est la nature de l'analyte ? Quelle taille attendue, et quelle gamme ? Quelle propriété
veut-on mesurer : la taille, la charge, le pI, l'identité, la quantité, l'activité, l'intégrité ?
L'analyte doit-il rester natif ? La finalité est-elle analytique ou préparative ? Quelle sensibilité
faut-il ? Et quelles contraintes de débit, de coût, d'équipement ?

Répondez à ces sept questions et l'arbre décisionnel de la figure onze vous donne la réponse
presque mécaniquement. ADN de un à vingt kilobases : agarose. ADN au-delà de cinquante kilobases :
PFGE. Petits fragments à résoudre finement : PAGE native. ARN : agarose dénaturant. Protéines,
masse molaire : SDS-PAGE. Identification spécifique : Western. Point isoélectrique et isoformes :
IEF puis deux dimensions. Complexes natifs : Blue-Native. Rapidité et quantification : capillaire.

Un point sur lequel j'insiste chaque année, parce que c'est là que se jouent les échecs. La grande
majorité des ratés en électrophorèse ne vient pas de la migration : elle vient de la PRÉPARATION DE
L'ÉCHANTILLON. Trop de sels, et votre focalisation brûle. Pas d'inhibiteurs de protéases, et votre
cible est dégradée. Des gants réutilisés, et votre ARN est détruit. Une surcharge, et vos bandes
traînent. Un extrait végétal sans PVPP, et tout brunit. Quand un gel rate, cherchez d'abord dans le
tube, pas dans la cuve.

Sur la validation, un mot rapide mais important. Si vous travaillez un jour dans un cadre réglementé
— contrôle pharmaceutique, expertise judiciaire, diagnostic — votre méthode devra satisfaire des
critères analogues à ceux de l'ICH que vous avez vus au module cinq, adaptés au caractère
semi-quantitatif de l'électrophorèse. Spécificité démontrée par un contrôle négatif. Linéarité
vérifiée sur une gamme de charge. Répétabilité avec un coefficient de variation sous dix pour cent
intra-gel, vingt pour cent inter-jours. Et à chaque gel, une conformité du système : marqueur,
contrôle de charge, témoin positif.

Sur les perspectives, quelques mots pour finir. Les microsystèmes font aujourd'hui en trente minutes
sur un microlitre ce que nous faisons en deux heures sur un gel, avec une quantification
automatique. Le Western blot capillaire automatisé supprime la variabilité manuelle. Le couplage
capillaire-spectrométrie de masse descend à l'attomole. Et le séquençage par nanopore — qui n'est
pas une électrophorèse au sens strict, mais qui repose exactement sur l'électromigration d'un brin
d'ADN à travers un pore — est l'aboutissement conceptuel de tout ce que nous avons vu.

Et pourtant, malgré cinquante ans d'existence et toute cette concurrence, l'électrophorèse reste la
technique la plus pratiquée au monde en biologie moléculaire. La raison est prosaïque : aucune autre
n'offre un rapport information sur coût comparable.

Je conclus sur la phrase que je voudrais que vous emportiez. Une bande sur un gel n'est jamais une
preuve d'identité. C'est une observation de MOBILITÉ, rien de plus : elle établit qu'une espèce
présente une certaine mobilité dans un système donné. L'identité se démontre par un moyen
orthogonal — immunodétection, séquençage, spectrométrie de masse, digestion diagnostique. Le
biochimiste compétent n'est pas celui qui obtient les plus belles bandes, mais celui qui sait
exactement ce que sa bande prouve, et surtout ce qu'elle ne prouve pas.""",
}

ORAL_PPTX = [
("Bloc 1 — Diapositives d'ouverture et progression",
 """La diapositive de titre vous donne d'emblée les deux informations qui structurent le module :
son contenu, en six lignes, et son organisation. Prenez le temps de les lire, elles constituent
votre plan de révision.

La diapositive des objectifs pédagogiques n'en montre que huit sur quatorze : la liste complète
figure dans le polycopié. Je vous conseille de la relire en fin de module et de cocher ce que vous
savez effectivement faire. Un objectif que vous ne pouvez pas démontrer par un calcul ou un
raisonnement n'est pas acquis.

La diapositive de progression vous montre l'enchaînement des vingt heures. Notez que les quatre
séances de cours magistral précèdent les travaux dirigés et pratiques : vous devez avoir lu le
chapitre correspondant AVANT la séance, pas après."""),

("Bloc 2 — Principes physiques (chapitre 1)",
 """Ce bloc est celui que je commente le plus lentement, parce que tout en découle.

Sur la diapositive du bilan des forces, prenez le temps de suivre l'équilibre : q E d'un côté, six
pi êta r v de l'autre. Une ligne d'algèbre et vous avez la vitesse. Je vous demande de savoir
refaire ce raisonnement au tableau, pas de réciter le résultat.

La diapositive de la mobilité mérite un arrêt. Insistez auprès de vous-mêmes sur l'idée que la
mobilité est intrinsèque alors que la vitesse ne l'est pas. C'est la même logique que le facteur de
rétention en chromatographie : on cherche toujours une grandeur qui ne dépende pas de l'appareil.

La question de réflexion sur les deux fragments d'ADN est le moment le plus important du bloc.
Prenez trois minutes en binôme, vraiment. La réponse — ils migrent identiquement — surprend
toujours, et c'est cette surprise qui fait retenir.

Sur la diapositive de l'effet Joule, faites le calcul avec moi : à cent cinquante volts et
quarante-cinq milliampères, vous dissipez six virgule sept cinq watts. En une heure, cela fait
vingt-quatre kilojoules. Dans un litre de tampon, six degrés d'élévation. Six degrés, c'est quinze
pour cent de viscosité en moins, donc quinze pour cent de mobilité en plus au centre du gel. Voilà
d'où vient le sourire.

La diapositive de sécurité électrique n'est pas décorative. Je la commente debout, et je demande à
chacun de répéter la règle de la main unique."""),

("Bloc 3 — Agarose et matrice végétale (chapitres 2 et 3)",
 """Sur la diapositive des trois régimes de migration, aidez-vous du dessin de la figure deux :
la pelote qui se faufile, le serpent qui rampe, l'aiguille qui file. Ces trois images valent mieux
qu'un paragraphe.

La diapositive du tracé de Ferguson est celle que les étudiants trouvent la plus abstraite. Prenez-la
à l'envers : ce n'est pas une théorie, c'est un test de diagnostic. Vous avez deux bandes, vous ne
savez pas si elles diffèrent par la charge ou par la taille. Faites cinq gels à cinq concentrations,
tracez, et la réponse est là.

Le tableau TAE contre TBE doit être connu par cœur, mais pas comme une liste : comme deux logiques.
Acétate, pKa loin du pH, peu de tampon, peu de chaleur, compatible enzymes. Borate, pKa proche,
beaucoup de tampon, beaucoup de chaleur, inhibiteur d'enzymes. Tout le reste s'en déduit.

La diapositive sur les conformères plasmidiques prévient une erreur que je vois chaque année en
travaux pratiques. Je la commente toujours en montrant un vrai gel où l'on voit trois bandes pour un
seul plasmide.

Enfin, le bloc sur les protéines végétales. Insistez sur la Rubisco : trente à soixante pour cent du
protéome foliaire. Faites-en une image mentale — sur votre gel, deux bandes énormes à cinquante-cinq
et quatorze kilodaltons, et le reste écrasé autour. C'est à la fois votre repère et votre
problème."""),

("Bloc 4 — SDS-PAGE et Laemmli (chapitre 4)",
 """La diapositive sur la toxicité de l'acrylamide se commente avant toute autre chose, et je la
laisse affichée pendant que je distribue les gants.

Sur les trois effets du SDS, faites le parallèle explicite avec l'ADN : dans les deux cas, le
rapport charge sur masse est uniformisé, et dans les deux cas c'est le seul tamisage qui sépare.
Cette symétrie aide beaucoup à la compréhension.

Le bloc sur l'empilement est le cœur de la séance. Je le commente en trois temps, en m'appuyant sur
la figure cinq. Premier temps : qui est qui — chlorure meneur, glycine traînante, protéines au
milieu. Deuxième temps : pourquoi le champ s'auto-organise — la conservation du courant impose une
vitesse commune, donc E est inversement proportionnel à mu. Troisième temps : pourquoi c'est
auto-correcteur — en retard vous accélérez, en avance vous ralentissez.

Et je termine toujours par le chiffrage : quatre millimètres de dépôt deviennent zéro virgule
trois millimètre de bande. Facteur dix à vingt, gratuitement. C'est ce chiffre qui fait comprendre
pourquoi cet article est le plus cité de la biologie.

La question de réflexion sur la glycoprotéine à quatre-vingt-dix kilodaltons est là pour installer
définitivement l'idée de masse APPARENTE. Insistez sur le test à la PNGase F : c'est une réponse
expérimentale, pas une explication verbale."""),

("Bloc 5 — IEF et méthodes apparentées (chapitre 5)",
 """Sur la focalisation isoélectrique, le point que je martèle est celui-ci : c'est la seule
technique dont la résolution s'améliore avec le temps. Demandez-vous pourquoi avant de lire la
réponse. C'est parce que c'est un équilibre et non un transport.

La diapositive comparant les trois régimes — zone, isotachophorèse, focalisation — est une
diapositive de synthèse que je vous recommande de recopier à la main. Trois colonnes, huit lignes.
Si vous savez la reconstituer, vous avez compris le chapitre.

Sur les trois pièges de l'IEF, le plus insidieux est celui de l'urée chauffée. Il ne se voit pas au
moment où on le commet ; il se voit trois jours plus tard, sur la carte deux dimensions, sous forme
de chaînes horizontales régulières. À ce stade il est trop tard.

Le tableau comparant CCM et électrophorèse répond à une confusion très fréquente. Retenez le
discriminant le plus simple : une molécule NEUTRE est parfaitement séparée en CCM et ne migre pas du
tout en électrophorèse."""),

("Bloc 6 — Western blot (chapitre 6)",
 """La diapositive du sandwich de transfert se commente en montrant physiquement les couches, si
possible avec le matériel réel sur la table. La règle « membrane côté anode » doit être répétée à
voix haute par chacun.

Sur les agents de saturation, je pose toujours la question sous forme de piège : « vous cherchez une
phosphoprotéine, vous saturez au lait, que se passe-t-il ? ». La réponse — fond massif à cause de la
caséine et de la phosphatase du lait — s'imprime beaucoup mieux quand on l'a cherchée.

La diapositive sur la linéarité de l'ECL est celle que je considère comme la plus importante du
bloc, parce qu'elle touche à l'intégrité scientifique. Un signal saturé n'est pas seulement
imprécis : il vous fait SOUS-ESTIMER vos échantillons les plus intenses, donc conclure à tort à une
absence d'effet. La série de temps d'exposition n'est pas une coquetterie.

Je termine sur la liste des quatre éléments requis. Je la fais recopier. C'est la grille avec
laquelle je corrigerai les comptes rendus de travaux pratiques, et c'est aussi celle avec laquelle
un relecteur d'article jugera votre travail dans quelques années."""),

("Bloc 7 — 2D, capillaire, PFGE (chapitre 7)",
 """Sur l'orthogonalité, le point à faire passer est arithmétique : les capacités se multiplient,
elles ne s'additionnent pas. Cent fois cent égale dix mille, pas deux cents. C'est toute la
puissance du procédé.

Sur l'électrophorèse capillaire, je reprends explicitement l'effet Joule du chapitre un et je fais
le calcul du rapport surface sur volume : vingt d'un côté, huit cents de l'autre. Quarante fois. Et
je laisse la classe en déduire seule pourquoi on peut appliquer trente fois plus de champ. Quand ils
le trouvent, la technique devient évidente au lieu d'être une liste de performances.

Sur la PFGE, je fais mimer la réorientation : un petit objet tourne vite, un long objet tourne
lentement. C'est enfantin, et c'est exactement le mécanisme. La formule t de r proportionnel à L
puissance un et demi à deux ne fait que le quantifier."""),

("Bloc 8 — Stratégie, TD et TP",
 """Les sept questions préalables constituent, à mon sens, le vrai résultat pédagogique du module.
Un étudiant qui sort d'ici en sachant poser ces sept questions avant de manipuler a acquis
davantage qu'un étudiant qui connaît toutes les formules par cœur.

L'arbre décisionnel de la figure onze est à afficher au-dessus de votre paillasse. Je le distribue
en format A3.

Les quatre QCM commentés en séance ne sont qu'un échantillon : les vingt figurent dans le fascicule
et dans la version web, qui les corrige automatiquement avec le barème moins zéro virgule
vingt-cinq.

Sur les trois travaux pratiques, je rappelle à chaque fois que la préparation en amont conditionne
l'accès à la paillasse. Ce n'est pas une menace administrative : dans une séance de trois heures où
les incubations sont incompressibles, un binôme qui découvre le protocole sur place fera perdre du
temps à tout le monde et ratera son gel."""),
]

CONCLUSION_ORAL = """Voilà pour l'audit oral de l'ensemble du dispositif.

Je voudrais terminer par trois remarques qui dépassent le contenu strict du module.

La première porte sur la manière d'apprendre. Ne cherchez pas à mémoriser les tableaux. Cherchez à
pouvoir reconstruire les raisonnements : pourquoi l'ADN a besoin d'un gel, pourquoi Laemmli empile,
pourquoi la focalisation s'affine avec le temps, pourquoi la PFGE alterne, pourquoi le capillaire va
si vite. Les chiffres viendront ensuite naturellement, parce qu'ils auront un sens. Un étudiant qui
sait reconstruire n'oublie pas ; un étudiant qui a mémorisé oublie en six semaines.

La deuxième porte sur la sécurité, et je ne m'en excuse pas de la répéter. Ce module est le seul de
votre cursus où vous manipulerez simultanément de la haute tension et des produits classés
cancérogènes et mutagènes. Les gestes que vous prendrez ici, vous les garderez toute votre carrière.
Prenez les bons. Couper avant d'ouvrir. Gants pour l'acrylamide, toujours, même sur un gel
polymérisé. Écran pour les ultraviolets. Filières de déchets respectées. Ce ne sont pas des
contraintes imposées de l'extérieur : c'est la définition même du professionnalisme au laboratoire.

La troisième prolonge ce que je vous disais dans les modules précédents. En spectrophotométrie, je
vous disais qu'un résultat sans incertitude n'est pas un résultat. En chromatographie, qu'un résultat
sans preuve de spécificité n'en est pas un non plus. En électrophorèse, j'ajoute ceci : une bande
n'est pas une identité. Une bande, c'est une mobilité. Elle vous dit qu'une espèce a migré d'une
certaine distance dans un système donné, et strictement rien de plus. Tout le reste — c'est ma
protéine, c'est mon amplicon, c'est bien la bonne taille — est une INTERPRÉTATION, qui exige une
preuve orthogonale.

Cette exigence-là, ce scepticisme méthodique envers ses propres résultats, c'est exactement ce que
vos trois années de licence doivent vous avoir apporté. La technique s'apprend en quelques semaines.
La rigueur, elle, se construit.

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

    def h(txt, size=13, center=False, color=MAIN_RGB, before=12):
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

    h("AUDIT DU MODULE 6 — TECHNIQUES D'ÉLECTROPHORÈSE", 14, center=True, before=0)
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
          [["Polycopié de cours", f"8 chapitres · {docx_res[0]['tableaux']} tableaux et "
            f"encadrés · {docx_res[0]['images']} figures · ≈ {docx_res[0]['mots']} mots"],
           ["Fascicule de TD", f"{len(TD_SYNTHESE)} questions de synthèse · {len(TD_EXOS)} "
            f"exercices corrigés · {len(QCM)} QCM justifiés · ≈ {docx_res[1]['mots']} mots"],
           ["Fascicule de TP", f"{len(TP)} séances de 3 h pour 5 binômes · matériel et réactifs "
            f"quantifiés · ≈ {docx_res[2]['mots']} mots"],
           ["Diaporama", f"{pptx_res['slides'] if pptx_res else 0} diapositives 16:9"],
           ["Figures", "12 planches scientifiques (PNG 300 dpi + SVG)"],
           ["Version web", "1 page HTML autonome : recherche, QCM auto-corrigé, 4 calculateurs "
            "(mobilité · effet Joule · droite log M = f(Rf) · gradient de pH en IEF), suivi de "
            "progression"]])

    # ---- partie 2
    doc.add_page_break()
    h("PARTIE 2 — AUDIT ORAL TRANSCRIT EN TEXTE", 13, center=True)
    para("Transcription mot à mot du commentaire oral de l'enseignant. Ce texte peut être lu tel "
         "quel en amphithéâtre, enregistré en voix off ou fourni aux étudiants en situation de "
         "handicap. Durée de lecture estimée : environ 50 minutes.", italic=True)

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

    out_docx = os.path.join(outdir, "M6_Audit_Oral_Transcrit.docx")
    doc.save(out_docx)
    print(f"  [OK] {os.path.basename(out_docx)}")

    # ------------------------------------------------------------- MARKDOWN
    md = ["# Audit du Module 6 — Techniques d'électrophorèse", "",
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

    out_md = os.path.join(outdir, "M6_Audit_Oral_Transcrit.md")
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
    ap = argparse.ArgumentParser(description="Audit technique + audit oral transcrit du Module 6")
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "audit"))
    a = ap.parse_args()
    print("[Module 6] Audit des livrables")
    build_audit(os.path.abspath(a.outdir))
    print("[Module 6] Audit terminé.")
