#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 6 — TECHNIQUES D'ELECTROPHORESE  (L3 Techniques de laboratoire)
 Script 0/5 : REFERENTIEL DE CONTENU (source unique de verite)
-----------------------------------------------------------------------------
 Ce module ne produit aucun fichier : il expose les structures de donnees
 (cours, TD, TP, QCM, bibliographie) consommees par :
      figures_module6_electro.py — 12 planches scientifiques
      docx_module6_electro.py    — polycopie Cours + TD + TP
      pptx_module6_electro.py    — diaporama de projection 16:9
      html_module6_electro.py    — version web interactive autonome
      audit_module6_electro.py   — audit technique + audit oral transcrit
-----------------------------------------------------------------------------
 Charte du module : bleu marine #003366 (en-tetes de tableaux et barre de
 titre), accent violet electrophorese #6a1b9a, Times New Roman 12 pt,
 interligne 1,5, marges 2,5 cm, corriges en rouge sobre #a02c2c.
=============================================================================
"""
from __future__ import annotations

# =============================================================================
# METADONNEES
# =============================================================================
META = {
    "etablissement": "Université — Faculté des Sciences de la Nature et de la Vie",
    "parcours": "Licence 3 — Techniques de laboratoire en Biochimie-Génétique",
    "module": "MODULE 6 — TECHNIQUES D'ÉLECTROPHORÈSE",
    "volume": "Volume horaire : 20 h (8 h CM · 6 h TD · 6 h TP) — 2 crédits ECTS",
    "semestre": "Semestre 5 — Unité d'enseignement fondamentale UEF 3.1",
    "prerequis": ("Module 1 (Sécurité au laboratoire, métrologie, préparation des solutions et "
                  "dilutions) ; Module 2 (Centrifugation et fractionnement cellulaire) ; Module 3 "
                  "(Spectrophotométrie : dosage des acides nucléiques et des protéines) ; Module 5 "
                  "(Chromatographie : notion de résolution et de séparation). Sont également "
                  "requises les notions d'électrostatique (champ, potentiel, loi d'Ohm), "
                  "d'équilibres acido-basiques (pKa, courbe de titrage, point isoélectrique) et de "
                  "structure des protéines et des acides nucléiques."),
    "objectifs": [
        "Définir l'électrophorèse, énoncer le bilan des forces qui s'exercent sur une particule "
        "chargée en solution et établir l'expression de la vitesse de migration v = qE/f.",
        "Calculer une mobilité électrophorétique μ = v/E = q/(6πηr) et exploiter la mobilité "
        "relative Rf pour identifier une espèce migrante.",
        "Décrire l'appareillage complet d'une électrophorèse — générateur, cuve horizontale ou "
        "verticale, système de refroidissement — et énoncer les règles de sécurité électrique "
        "associées à des tensions de 100 à 3 000 V.",
        "Justifier le rôle du tampon de migration, quantifier l'effet Joule P = U·I = R·I² et "
        "choisir les conditions limitant l'échauffement (tampon, épaisseur de gel, régulation).",
        "Choisir une concentration d'agarose (0,5 % à 3 %) adaptée à la taille des fragments "
        "d'ADN à séparer, et expliquer le mécanisme de tamisage moléculaire.",
        "Comparer les tampons TAE 1× et TBE 0,5× et argumenter le choix de l'un ou de l'autre "
        "selon la finalité analytique ou préparative de la migration.",
        "Mettre en œuvre l'électrophorèse des acides nucléiques (ADN génomique, produits de PCR, "
        "ARN totaux en conditions dénaturantes) et exploiter une droite log M = f(distance).",
        "Extraire les protéines de feuilles et de graines de végétaux et adapter une "
        "électrophorèse sur agarose ou sur polyacrylamide à ces extraits difficiles.",
        "Expliquer le système discontinu de Laemmli : gel de concentration à 4–5 % à pH 6,8 et gel "
        "de résolution à 8–15 % à pH 8,8, et démontrer l'effet d'empilement par isotachophorèse.",
        "Décrire la focalisation isoélectrique, l'isotachophorèse, l'immunoélectrophorèse et situer "
        "ces méthodes par rapport aux techniques planaires (CCM, électrochromatographie).",
        "Concevoir un Western blot complet : transfert en cuve ou semi-sec, choix de la membrane "
        "(nitrocellulose ou PVDF), saturation, immunodétection et révélation ECL.",
        "Interpréter une carte 2D-PAGE combinant focalisation isoélectrique (pI) et SDS-PAGE "
        "(masse molaire) sur bandelettes IPG.",
        "Décrire l'électrophorèse capillaire (CZE, CGE) et l'électrophorèse en champ pulsé (PFGE) "
        "et énoncer leurs domaines d'application respectifs.",
        "Construire un arbre décisionnel reliant la nature de l'analyte au support, au tampon, au "
        "mode de révélation et au mode de détection, et argumenter ce choix de manière critique.",
    ],
    "competences": [
        "C1 — Mettre en œuvre une séparation électrophorétique (agarose, SDS-PAGE, transfert) en "
        "respectant les règles de sécurité électrique et chimique, et en vérifier la conformité "
        "(front de migration, marqueurs de taille, témoins de charge).",
        "C2 — Traiter quantitativement des données électrophorétiques : mobilité relative, droite "
        "d'étalonnage log M = f(Rf), densitométrie, pureté et rendement d'une purification.",
        "C3 — Documenter une analyse électrophorétique selon les bonnes pratiques de laboratoire "
        "(traçabilité des gels, des lots d'anticorps, des temps d'exposition) et produire une "
        "image de gel non retouchée conforme aux exigences éditoriales.",
        "C4 — Argumenter le choix d'une technique électrophorétique et en discuter les limites de "
        "manière critique, notamment la nature relative des masses molaires mesurées.",
    ],
    "evaluation": ("Contrôle continu CC1 (1 h 30, chapitres 1 à 4) 20 % · Comptes rendus de TP 30 % · "
                   "Examen final écrit (1 h 30, tous chapitres) 50 %."),
}

# =============================================================================
# PROGRESSION HORAIRE — 20 h
# =============================================================================
PROGRESSION = [
    ("Séance 1 (CM, 2 h)", "Définitions, bilan des forces, v = qE/f, mobilité μ = q/(6πηr), "
     "appareillage, tampons de migration et effet Joule", "Chap. 1"),
    ("Séance 2 (CM, 2 h)", "Gels d'agarose : concentration 0,5–3 %, tamisage moléculaire, TAE et "
     "TBE — électrophorèse de l'ADN, de l'ARN et des protéines végétales", "Chap. 2 et 3"),
    ("Séance 3 (CM, 2 h)", "SDS-PAGE système Laemmli, focalisation isoélectrique, "
     "isotachophorèse, immunoélectrophorèse, comparaison avec les techniques planaires", "Chap. 4 et 5"),
    ("Séance 4 (CM, 2 h)", "Western blot, 2D-PAGE, électrophorèse capillaire, PFGE et arbre "
     "décisionnel de choix méthodologique", "Chap. 6 à 8"),
    ("TD 1 (2 h)", "Forces, mobilités, champ électrique et effet Joule : questions de synthèse 1 à "
     "4 et exercices de calcul 1 à 4", "Chap. 1 et 2"),
    ("TD 2 (2 h)", "Agarose, acides nucléiques, SDS-PAGE et droites log M = f(Rf) : exercices 5 à 8",
     "Chap. 2 à 4"),
    ("TD 3 (2 h)", "IEF, Western blot, 2D-PAGE, électrophorèse capillaire : exercices 9 et 10, "
     "QCM commenté et arbre décisionnel", "Chap. 5 à 8"),
    ("TP 1 (3 h)", "Électrophorèse sur gel d'agarose : ADN plasmidique, produits de PCR et ARN "
     "totaux — droite d'étalonnage et dimensionnement des fragments", "TP 1"),
    ("TP 2 (3 h)", "Extraction des protéines de feuilles et de graines, dosage et SDS-PAGE "
     "Laemmli : coloration au bleu de Coomassie et détermination des masses molaires", "TP 2"),
    ("TP 3 (3 h)", "Western blot de la grande sous-unité de la Rubisco : transfert semi-sec, "
     "immunodétection, révélation et analyse densitométrique", "TP 3"),
]

# =============================================================================
# COURS — 8 chapitres
# Structure : (numero, titre, [blocs])
#   bloc = ("h3"|"p"|"eq"|"puces"|"num"|"cle"|"attention"|"retenir"|"protocole"
#           |"fig"|"tab", contenu)
#   tab  = (titre, [entetes], [[cellules]])
# =============================================================================
COURS = [

# ---------------------------------------------------------------- CHAPITRE 1
(1, "Définitions, principes physiques, forces électrophorétiques et appareillage", [
 ("h3", "1.1 Définition et positionnement de l'électrophorèse"),
 ("p", "L'électrophorèse désigne l'ensemble des méthodes de séparation fondées sur la migration "
       "différentielle d'espèces chargées placées dans un champ électrique. Une molécule portant "
       "une charge électrique nette non nulle, immergée dans un électrolyte et soumise à une "
       "différence de potentiel, se déplace vers l'électrode de signe opposé à sa propre charge. "
       "Les anions migrent vers l'anode (+), les cations vers la cathode (−). Si deux espèces "
       "présentes dans le même échantillon se déplacent à des vitesses différentes, elles se "
       "séparent : c'est le principe de toute électrophorèse."),
 ("p", "La différence conceptuelle avec la chromatographie, étudiée au module 5, est fondamentale "
       "et doit être comprise dès l'abord. En chromatographie, la séparation résulte d'une "
       "distribution d'équilibre entre deux phases : c'est la thermodynamique du partage qui "
       "commande. En électrophorèse, il n'existe qu'une seule phase, et la séparation résulte "
       "d'une différence de vitesse imposée par une force extérieure : c'est un phénomène "
       "cinétique de transport, non un équilibre. Cette distinction explique que les grandeurs "
       "descriptives soient différentes : on ne parle pas de facteur de rétention mais de "
       "mobilité, non de coefficient de partage mais de rapport charge sur taille."),
 ("p", "Historiquement, la technique naît des travaux d'Arne Tiselius, qui met au point en 1937 "
       "l'électrophorèse à front mobile en solution libre et sépare pour la première fois les "
       "protéines du sérum humain en quatre fractions : albumine, α-, β- et γ-globulines. Ce "
       "travail lui vaut le prix Nobel de chimie en 1948. L'électrophorèse en solution libre "
       "souffrait toutefois d'un défaut rédhibitoire : la convection thermique brassait les "
       "fractions séparées. L'introduction de supports anticonvectifs — papier dans les années "
       "1950, amidon, acétate de cellulose, puis agarose et polyacrylamide dans les années 1960 — "
       "a transformé la technique en un outil analytique de routine. La formulation par Ulrich "
       "Laemmli, en 1970, du système discontinu SDS-PAGE reste à ce jour l'article le plus cité de "
       "toute la littérature biologique."),
 ("cle", "Toute électrophorèse se définit par un quadruplet : (1) la nature de l'espèce migrante "
         "et sa charge, (2) le support anticonvectif et son pouvoir de tamisage, (3) le tampon de "
         "migration et son pH, qui fixe l'état de charge, (4) le régime électrique appliqué "
         "(tension, intensité, puissance). Modifier un seul de ces quatre paramètres modifie le "
         "résultat de la séparation."),

 ("h3", "1.2 Bilan des forces et établissement de la vitesse de migration"),
 ("p", "Considérons une particule sphérique de rayon r, portant une charge électrique nette q, "
       "immergée dans un milieu de viscosité dynamique η et soumise à un champ électrique "
       "uniforme E. Deux forces principales s'exercent sur elle et s'opposent."),
 ("p", "La force motrice est la force électrique, ou force de Coulomb, dirigée selon le champ pour "
       "une charge positive et en sens inverse pour une charge négative. Son module vaut :"),
 ("eq", "F_élec = q · E     [N]     avec q en coulombs (C) et E en volts par mètre (V·m⁻¹)"),
 ("p", "La force résistante est la force de frottement visqueux, qui croît avec la vitesse. Pour "
       "une sphère en régime laminaire, elle obéit à la loi de Stokes :"),
 ("eq", "F_frot = f · v = 6π · η · r · v     [N]\n"
        "f = 6πηr : coefficient de friction (kg·s⁻¹)"),
 ("p", "L'accélération initiale est extrêmement brève : le régime permanent est atteint en moins "
       "d'une microseconde, de sorte que l'on peut considérer que la particule migre en régime "
       "stationnaire pendant toute la durée de l'expérience. L'équilibre des forces s'écrit "
       "F_élec = F_frot, d'où l'on tire immédiatement la vitesse de migration :"),
 ("eq", "q · E = f · v     ⟹     v = q·E / f = q·E / (6πηr)     [m·s⁻¹]"),
 ("p", "Cette relation est l'équation fondamentale de l'électrophorèse. Elle énonce que la vitesse "
       "de migration est proportionnelle à la charge de la particule et au champ appliqué, et "
       "inversement proportionnelle à sa taille et à la viscosité du milieu. Deux espèces de même "
       "charge mais de tailles différentes migreront à des vitesses différentes ; deux espèces de "
       "même taille mais de charges différentes également. En revanche — et c'est le point le plus "
       "important de tout le module — deux espèces présentant le même rapport charge/taille "
       "migreront exactement à la même vitesse et ne seront jamais séparées en solution libre."),
 ("attention", "L'ADN natif est le cas emblématique de ce piège. Le squelette phosphodiester porte "
               "une charge négative par nucléotide, et la masse par nucléotide est constante "
               "(≈ 330 g·mol⁻¹). Le rapport charge/masse de l'ADN est donc rigoureusement "
               "indépendant de sa longueur. En solution libre, un fragment de 100 pb et un "
               "fragment de 10 000 pb migrent à la même vitesse : aucune séparation n'est "
               "possible. C'est uniquement le tamisage par le gel qui rend l'électrophorèse de "
               "l'ADN possible. Retenez cette phrase : en solution libre l'ADN ne se sépare pas, "
               "c'est le gel qui sépare."),

 ("h3", "1.3 La mobilité électrophorétique"),
 ("p", "La vitesse v dépend du champ appliqué, donc des conditions expérimentales, ce qui la rend "
       "impropre à la caractérisation d'une espèce. On définit pour cela une grandeur intrinsèque, "
       "la mobilité électrophorétique μ, comme la vitesse rapportée au champ :"),
 ("eq", "μ = v / E = q / (6πηr) = q / f     [m²·V⁻¹·s⁻¹]"),
 ("p", "La mobilité est une caractéristique de l'espèce dans un milieu donné, à température et "
       "pH fixés. Elle est indépendante de la tension appliquée et de la longueur du support. Elle "
       "joue en électrophorèse le rôle que joue le facteur de rétention k' en chromatographie : "
       "c'est la grandeur de transfert de méthode. Son unité SI est le m²·V⁻¹·s⁻¹, mais la "
       "littérature emploie très majoritairement le cm²·V⁻¹·s⁻¹ ; le facteur de conversion est "
       "1 m²·V⁻¹·s⁻¹ = 10⁴ cm²·V⁻¹·s⁻¹. Les valeurs usuelles pour les biomolécules se situent "
       "entre 10⁻⁹ et 10⁻⁸ m²·V⁻¹·s⁻¹, soit 10⁻⁵ à 10⁻⁴ cm²·V⁻¹·s⁻¹."),
 ("tab", ("Tableau 1.1 — Mobilités électrophorétiques de référence à 25 °C en solution libre",
   ["Espèce", "Milieu", "μ (10⁻⁹ m²·V⁻¹·s⁻¹)", "μ (10⁻⁵ cm²·V⁻¹·s⁻¹)", "Observation"],
   [["Ion H₃O⁺", "eau, dilution infinie", "362", "3 620", "mécanisme de Grotthuss, exceptionnel"],
    ["Ion OH⁻", "eau, dilution infinie", "205", "2 050", "mécanisme de Grotthuss"],
    ["Ion Na⁺", "eau, dilution infinie", "51,9", "519", "cation fortement hydraté"],
    ["Ion Cl⁻", "eau, dilution infinie", "79,1", "791", "anion peu hydraté"],
    ["Glycine (pH 9,5)", "tampon borate", "≈ 15", "≈ 150", "anion, faible masse"],
    ["Sérum-albumine bovine", "tampon barbital pH 8,6", "≈ 6,0", "≈ 60", "protéine globulaire 66 kDa"],
    ["γ-globulines", "tampon barbital pH 8,6", "≈ 1,0", "≈ 10", "fraction la plus lente du sérum"],
    ["ADN double brin (libre)", "TAE, pH 8,3", "≈ 30", "≈ 300", "indépendante de la longueur"],
    ["Complexe SDS-protéine", "Tris-glycine pH 8,3", "≈ 20 à 60", "≈ 200 à 600", "dépend du tamisage seul"]])),
 ("p", "Ces valeurs sont des ordres de grandeur en solution libre. Dès qu'un gel est introduit, la "
       "mobilité observée chute de un à deux ordres de grandeur et devient fonction de la taille : "
       "c'est précisément l'effet recherché."),
 ("h3", "1.4 Mobilité relative et rapport frontal Rf"),
 ("p", "En pratique de laboratoire, on ne mesure jamais une mobilité absolue : la mesure exigerait "
       "de connaître exactement le champ local, la température réelle du gel et la durée effective "
       "de migration, trois grandeurs difficiles à maîtriser. On lui préfère la mobilité relative, "
       "ou rapport frontal Rf, définie comme le rapport de la distance parcourue par la bande "
       "d'intérêt à la distance parcourue par un marqueur de front, généralement le bleu de "
       "bromophénol :"),
 ("eq", "Rf = d_bande / d_front     (grandeur sans dimension, 0 < Rf < 1)"),
 ("p", "Le Rf est reproductible d'un gel à l'autre pour un même système, à condition que la "
       "composition du gel, le tampon et la température soient conservés. Il constitue la base de "
       "toute détermination de masse molaire par électrophorèse : on établit une droite "
       "d'étalonnage log M = f(Rf) à partir de marqueurs de masses connues, puis on y interpole le "
       "Rf de l'échantillon inconnu. Ce point sera développé au chapitre 4."),
 ("fig", "fig01_principe_electrophorese"),

 ("h3", "1.5 Facteurs influençant la mobilité"),
 ("p", "Cinq familles de facteurs commandent la mobilité observée. Il est indispensable de savoir "
       "les hiérarchiser pour diagnostiquer une migration anormale."),
 ("num", ["Facteurs liés à la molécule : la charge nette q, qui dépend du pH ; la taille et la "
          "masse molaire, à travers le rayon de Stokes r ; la forme, une molécule allongée "
          "présentant un coefficient de friction supérieur à celui d'une sphère de même masse (le "
          "rapport f/f₀, dit facteur de forme, vaut 1,0 pour une sphère parfaite, 1,2 à 1,3 pour "
          "une protéine globulaire typique et peut dépasser 2 pour une protéine fibrillaire).",
          "Facteurs liés au tampon : le pH, qui fixe l'état d'ionisation et donc q ; la force "
          "ionique I, qui comprime la double couche électrique et diminue la mobilité effective "
          "tout en assurant la conductivité ; la nature des ions, qui détermine la conductivité "
          "et donc le dégagement de chaleur.",
          "Facteurs liés au support : la nature du polymère (agarose ou polyacrylamide), sa "
          "concentration, qui détermine la taille moyenne des pores et donc l'intensité du "
          "tamisage, et l'homogénéité du gel.",
          "Facteurs liés au régime électrique : l'intensité du champ E = U/L, la durée de la "
          "migration et le mode de régulation (tension constante, intensité constante ou "
          "puissance constante).",
          "Facteurs thermiques : la température, qui agit sur la viscosité η selon une loi de type "
          "Arrhenius. La viscosité de l'eau diminue d'environ 2,5 % par degré au voisinage de "
          "25 °C, de sorte qu'un échauffement de 10 °C accroît la mobilité d'environ 25 %. Toute "
          "hétérogénéité thermique dans le gel produit donc une déformation des bandes."]),
 ("h3", "1.6 Effet du pH : charge nette et point isoélectrique"),
 ("p", "Pour une protéine, la charge nette résulte de la somme algébrique des charges portées par "
       "les groupements ionisables : fonctions carboxyliques des chaînes latérales d'aspartate et "
       "de glutamate et carboxyle C-terminal (chargés négativement au-dessus de leur pKa), "
       "fonctions amine de la lysine, guanidinium de l'arginine, imidazole de l'histidine et amine "
       "N-terminale (chargés positivement en dessous de leur pKa). Il existe une valeur de pH pour "
       "laquelle la somme algébrique des charges s'annule : c'est le point isoélectrique, noté pI."),
 ("eq", "pH < pI  ⟹  q > 0  ⟹  migration vers la cathode (−)\n"
        "pH = pI  ⟹  q = 0  ⟹  aucune migration ; solubilité minimale\n"
        "pH > pI  ⟹  q < 0  ⟹  migration vers l'anode (+)"),
 ("p", "Cette relation est le fondement de la focalisation isoélectrique (chapitre 5) et explique "
       "le choix du tampon de migration. En électrophorèse de zone des protéines sériques, on "
       "travaille classiquement à pH 8,6 en tampon barbital ou Tris : à ce pH, très supérieur au "
       "pI de la plupart des protéines sériques (4,7 pour l'albumine, 6 à 7,5 pour les "
       "γ-globulines), toutes les protéines sont chargées négativement et migrent vers l'anode, "
       "l'albumine la plus rapidement car c'est elle qui présente le plus fort excès de charge "
       "négative rapporté à sa taille."),
 ("tab", ("Tableau 1.2 — Points isoélectriques de protéines de référence",
   ["Protéine", "Origine", "M (kDa)", "pI", "Comportement à pH 8,6"],
   [["Pepsine", "estomac de porc", "35", "≈ 1,0", "très fortement anionique, migration rapide"],
    ["Sérum-albumine", "sérum bovin (BSA)", "66,4", "4,7", "anionique, fraction la plus rapide"],
    ["Ovalbumine", "blanc d'œuf", "45", "4,6", "anionique"],
    ["β-lactoglobuline", "lait bovin", "18,4", "5,2", "anionique"],
    ["Rubisco (holoenzyme)", "feuille de plante en C3", "≈ 550", "6,0–6,3", "faiblement anionique"],
    ["Hémoglobine A", "érythrocyte humain", "64,5", "6,8", "faiblement anionique"],
    ["Myoglobine", "muscle de cheval", "17,0", "7,0", "quasi neutre, migration très lente"],
    ["Ribonucléase A", "pancréas bovin", "13,7", "9,6", "cationique, migre vers la cathode"],
    ["Cytochrome c", "cœur de cheval", "12,4", "10,2", "cationique"],
    ["Lysozyme", "blanc d'œuf", "14,3", "11,0", "fortement cationique"]])),
 ("h3", "1.7 Appareillage : générateur, cuves et refroidissement"),
 ("p", "Un dispositif d'électrophorèse comporte quatre éléments. Le générateur de courant continu "
       "stabilisé délivre une tension réglable de 10 à 300 V pour les appareils de paillasse, "
       "jusqu'à 3 000 V pour la focalisation isoélectrique et 30 000 V pour l'électrophorèse "
       "capillaire. Il permet de réguler soit la tension, soit l'intensité, soit la puissance, et "
       "comporte obligatoirement une sécurité coupant l'alimentation à l'ouverture du couvercle. "
       "La cuve contient le tampon de migration et les deux électrodes de platine ; elle est "
       "horizontale pour les gels d'agarose (submarine gel, le gel étant immergé sous 2 à 5 mm de "
       "tampon) et verticale pour les gels de polyacrylamide coulés entre deux plaques de verre. "
       "Le support est le gel lui-même. Le système de refroidissement, enfin, va de la simple "
       "migration en chambre froide à 4 °C jusqu'à la platine Peltier thermostatée."),
 ("tab", ("Tableau 1.3 — Comparaison des deux géométries de cuve",
   ["Critère", "Cuve horizontale (submarine)", "Cuve verticale"],
   [["Support type", "gel d'agarose 0,5–3 %", "gel de polyacrylamide 4–20 %"],
    ["Analyte typique", "ADN, ARN", "protéines (SDS-PAGE, natif, IEF)"],
    ["Position du gel", "immergé sous 2–5 mm de tampon", "entre deux plaques de verre, 0,75–1,5 mm"],
    ["Coulage", "dans un moule ouvert, peigne posé", "entre plaques, peigne inséré"],
    ["Tension usuelle", "5–10 V·cm⁻¹ (80–120 V)", "100–200 V, ou 25 mA constants"],
    ["Durée usuelle", "30 min à 2 h", "45 min à 4 h"],
    ["Refroidissement", "rarement nécessaire", "recommandé au-delà de 200 V"],
    ["Résolution", "moyenne (2 % en taille)", "élevée (< 1 kDa sur un gel gradient)"],
    ["Toxicité du support", "faible (agarose inerte)", "élevée (acrylamide monomère neurotoxique)"]])),
 ("fig", "fig03_appareillage_cuves"),
 ("h3", "1.8 Le tampon de migration : trois fonctions indissociables"),
 ("p", "Le tampon de migration n'est pas un simple véhicule. Il assure simultanément trois "
       "fonctions dont aucune n'est facultative. Premièrement, il maintient le pH constant : "
       "l'électrolyse de l'eau produit en effet des protons à l'anode (2 H₂O → O₂ + 4 H⁺ + 4 e⁻) "
       "et des ions hydroxyde à la cathode (2 H₂O + 2 e⁻ → H₂ + 2 OH⁻). Sans pouvoir tampon, le pH "
       "dériverait aux deux extrémités, modifiant la charge des analytes en cours de migration. "
       "Deuxièmement, il assure la conductivité électrique du circuit : sans ions mobiles, aucun "
       "courant ne circule et aucune migration n'a lieu. Troisièmement, il fixe la force ionique, "
       "qui conditionne l'épaisseur de la double couche électrique autour des macromolécules et "
       "donc la mobilité effective."),
 ("p", "Le choix de la force ionique procède d'un compromis délicat. Une force ionique élevée "
       "améliore la finesse des bandes — les zones sont mieux confinées — mais accroît la "
       "conductivité, donc l'intensité, donc l'effet Joule. Une force ionique faible limite "
       "l'échauffement mais provoque un étalement des bandes et une chute du pouvoir tampon. Les "
       "valeurs usuelles se situent entre 0,01 et 0,10 mol·L⁻¹."),
 ("tab", ("Tableau 1.4 — Tampons d'électrophorèse usuels",
   ["Tampon", "Composition (1×)", "pH", "Application", "Particularité"],
   [["TAE 1×", "Tris 40 mM, acétate 20 mM, EDTA 1 mM", "8,3",
     "ADN double brin, gels préparatifs", "faible pouvoir tampon, épuisement rapide"],
    ["TBE 0,5×", "Tris 45 mM, borate 45 mM, EDTA 1 mM", "8,3",
     "petits fragments, gels analytiques", "fort pouvoir tampon, borate inhibe les ligases"],
    ["MOPS 1× (dénaturant)", "MOPS 20 mM, acétate 5 mM, EDTA 1 mM", "7,0",
     "ARN sur agarose-formaldéhyde", "pH neutre, protège l'ARN de l'hydrolyse alcaline"],
    ["Tris-glycine (Laemmli)", "Tris 25 mM, glycine 192 mM, SDS 0,1 %", "8,3",
     "SDS-PAGE dénaturante", "système discontinu, effet d'empilement"],
    ["Tris-tricine", "Tris 100 mM, tricine 100 mM, SDS 0,1 %", "8,25",
     "peptides < 20 kDa", "meilleure résolution dans les basses masses"],
    ["Barbital (véronal)", "barbital sodique 50 mM", "8,6",
     "protéines sériques sur acétate de cellulose", "tampon historique, produit contrôlé"],
    ["Tris-borate-EDTA 1×", "Tris 89 mM, borate 89 mM, EDTA 2 mM", "8,3",
     "PAGE natif des acides nucléiques", "conductivité élevée"],
    ["Transfert Towbin", "Tris 25 mM, glycine 192 mM, méthanol 20 %", "8,3",
     "Western blot en cuve", "le méthanol fixe les protéines sur la membrane"]])),
 ("h3", "1.9 Effet Joule : le facteur limitant de toute électrophorèse"),
 ("p", "Le passage du courant dans un conducteur ohmique dissipe une puissance thermique donnée "
       "par la loi de Joule. C'est la contrainte physique qui limite en pratique toutes les "
       "électrophorèses, et la cause première des artefacts de migration."),
 ("eq", "P = U · I = R · I² = U² / R     [W]\n"
        "avec U en volts (V), I en ampères (A) et R en ohms (Ω)\n"
        "Champ électrique :  E = U / L     [V·m⁻¹]  —  en pratique  V·cm⁻¹"),
 ("p", "La chaleur produite est évacuée par les faces du gel. Le bilan thermique est donc "
       "défavorable aux gels épais : la production de chaleur est proportionnelle au volume, "
       "tandis que l'évacuation est proportionnelle à la surface. Doubler l'épaisseur d'un gel "
       "double la production de chaleur sans améliorer l'évacuation : la température centrale "
       "augmente fortement. C'est la raison pour laquelle les gels de polyacrylamide sont coulés "
       "en épaisseurs de 0,75 à 1,5 mm et les capillaires en diamètres de 25 à 100 µm."),
 ("p", "Les conséquences de l'échauffement sont au nombre de quatre. Le sourire des bandes "
       "(smiling) : la température est plus élevée au centre du gel qu'aux bords, donc la "
       "viscosité y est plus faible et la migration plus rapide ; les bandes se déforment en arc. "
       "L'élargissement des bandes par accroissement de la diffusion. La dénaturation thermique "
       "des complexes non covalents, en électrophorèse native ou en gel-retard. Enfin, dans les "
       "cas extrêmes, la fonte du gel d'agarose ou l'ébullition locale du tampon."),
 ("tab", ("Tableau 1.5 — Régimes électriques et modes de régulation",
   ["Mode", "Grandeur régulée", "Évolution en cours de migration", "Recommandé pour"],
   [["Tension constante", "U fixée", "R augmente lentement, donc I et P diminuent",
     "gels d'agarose, migrations courtes"],
    ["Intensité constante", "I fixée", "R augmente, donc U et P augmentent — risque thermique",
     "SDS-PAGE (durée reproductible)"],
    ["Puissance constante", "P fixée", "U et I s'ajustent, chaleur constante",
     "IEF et 2D-PAGE, gels longs"],
    ["Volt-heures cumulés", "∫U·dt fixée", "arrêt à un nombre de V·h atteint",
     "focalisation isoélectrique sur strips IPG"]])),
 ("protocole", "Cinq règles pratiques pour maîtriser l'effet Joule. (1) Ne jamais dépasser "
               "10 V·cm⁻¹ sur un gel d'agarose standard : au-delà, les bandes s'élargissent et le "
               "gel peut fondre. (2) Diluer le tampon TBE à 0,5× plutôt que 1× : la conductivité "
               "est divisée par deux à pouvoir tampon suffisant. (3) Couler des gels de "
               "polyacrylamide fins, 0,75 mm plutôt que 1,5 mm, chaque fois que la charge le "
               "permet. (4) Migrer en chambre froide à 4 °C toute électrophorèse native ou de "
               "gel-retard, où l'intégrité des complexes est en jeu. (5) Vérifier la formation "
               "régulière de bulles aux électrodes : leur absence signale un circuit ouvert, leur "
               "excès une intensité trop élevée."),
 ("attention", "SÉCURITÉ ÉLECTRIQUE. Une cuve d'électrophorèse est un conducteur liquide sous "
               "tension. À 100 V dans un tampon salin, le courant traversant un corps humain peut "
               "dépasser le seuil de fibrillation ventriculaire (30 mA en courant continu). "
               "Trois règles absolues : couper le générateur AVANT toute manipulation de la cuve ; "
               "ne jamais utiliser une cuve fissurée ou dont le couvercle de sécurité est "
               "défectueux ; ne jamais avoir les mains humides à proximité du montage. La règle "
               "professionnelle est celle de la main unique : garder une main dans le dos pendant "
               "toute manipulation à proximité du montage, afin d'éviter qu'un courant traverse "
               "le thorax d'une main à l'autre."),
 ("h3", "1.10 Électro-osmose : un flux parasite à connaître"),
 ("p", "Lorsque le support porte des charges fixes — groupements sulfate résiduels de l'agarose, "
       "silanolates de la paroi d'un capillaire de silice — les contre-ions mobiles de la solution "
       "forment une double couche électrique à l'interface. Sous l'action du champ, cette couche "
       "mobile entraîne l'ensemble du liquide : c'est le flux électro-osmotique (FEO). Dans un gel "
       "d'agarose classique, le FEO est dirigé vers la cathode et s'oppose donc à la migration "
       "anodique de l'ADN, réduisant la mobilité apparente de 5 à 15 %. On emploie pour cette "
       "raison des agaroses dits « à faible électro-endosmose » (low EEO), dont les groupements "
       "sulfate ont été éliminés par traitement chimique."),
 ("p", "En électrophorèse capillaire, au contraire, le FEO est mis à profit : il est si intense "
       "qu'il entraîne l'ensemble des solutés — anions, cations et espèces neutres — vers le "
       "détecteur, ce qui permet de les analyser dans une même injection. Ce point sera repris au "
       "chapitre 7."),
 ("eq", "μ_apparente = μ_électrophorétique + μ_électro-osmotique\n"
        "μ_EOF = ε · ζ / η     (équation de Helmholtz-Smoluchowski)\n"
        "ε : permittivité du milieu ; ζ : potentiel zêta de la paroi ; η : viscosité"),
 ("retenir", "Les cinq relations à maîtriser au terme de ce chapitre : la force électrique "
             "F = qE ; la force de friction F = 6πηr·v ; la vitesse d'équilibre v = qE/(6πηr) ; la "
             "mobilité μ = v/E = q/(6πηr) ; la puissance dissipée P = U·I = R·I². Toute la suite "
             "du module n'est qu'une déclinaison de ces cinq relations selon la nature du support "
             "et celle de l'analyte."),
]),

# ---------------------------------------------------------------- CHAPITRE 2
(2, "Électrophorèse en gel d'agarose : concentration, tamisage moléculaire, TAE et TBE", [
 ("h3", "2.1 L'agarose : origine, structure et propriétés"),
 ("p", "L'agarose est un polysaccharide linéaire extrait des parois cellulaires d'algues rouges "
       "des genres Gelidium et Gracilaria. Il constitue la fraction neutre de l'agar-agar, dont on "
       "a éliminé l'agaropectine, chargée. Sa structure répétitive est un disaccharide, "
       "l'agarobiose, formé de D-galactose et de 3,6-anhydro-L-galactose liés en alternance."),
 ("p", "Chauffé au-delà de 85 °C dans un tampon aqueux, l'agarose se dissout en pelotes "
       "statistiques. Au refroidissement, vers 35–40 °C, les chaînes s'associent en doubles "
       "hélices, puis ces hélices s'agrègent en faisceaux qui forment un réseau tridimensionnel "
       "emprisonnant le solvant : c'est la gélification, purement physique et donc réversible. "
       "Cette réversibilité est un atout majeur : un gel d'agarose peut être refondu, et une bande "
       "d'ADN peut être découpée puis récupérée par simple fusion du fragment de gel."),
 ("p", "L'hystérésis entre température de fusion (≈ 85 °C) et température de gélification "
       "(≈ 36 °C) est considérable, ce qui laisse une large fenêtre de coulage. Les agaroses dits "
       "« bas point de fusion » (LMP, low melting point), obtenus par hydroxyéthylation, gélifient "
       "vers 26 °C et fondent vers 65 °C : ils permettent de récupérer un fragment d'ADN sans le "
       "dénaturer et d'effectuer des réactions enzymatiques directement dans le gel fondu."),
 ("tab", ("Tableau 2.1 — Propriétés comparées de l'agarose et du polyacrylamide",
   ["Critère", "Agarose", "Polyacrylamide"],
   [["Nature chimique", "polysaccharide naturel", "polymère synthétique réticulé"],
    ["Gélification", "physique, thermoréversible", "chimique, covalente, irréversible"],
    ["Concentration usuelle", "0,5 à 3 % (m/v)", "4 à 20 % (m/v)"],
    ["Taille de pore", "100 à 500 nm", "5 à 100 nm"],
    ["Domaine de séparation ADN", "100 pb à 50 kb", "5 à 1 000 pb"],
    ["Domaine de séparation protéines", "> 500 kDa (usage rare)", "5 à 500 kDa"],
    ["Toxicité", "aucune", "acrylamide monomère neurotoxique et CMR"],
    ["Préparation", "10 min au four à micro-ondes", "30 à 60 min de polymérisation"],
    ["Récupération de l'analyte", "aisée (fusion, colonne)", "difficile (électroélution, diffusion)"],
    ["Capacité de charge", "élevée (jusqu'à 1 µg/puits)", "modérée"],
    ["Résolution", "moyenne", "élevée"]])),
 ("h3", "2.2 Le tamisage moléculaire : mécanismes de migration dans un gel"),
 ("p", "Le gel se comporte comme un tamis tridimensionnel dont les pores retardent d'autant plus "
       "une molécule que celle-ci est volumineuse. Trois régimes de migration se succèdent selon "
       "le rapport entre la taille de la molécule et celle des pores."),
 ("num", ["Régime de Ogston (molécule ≪ pore). La molécule conserve sa conformation en pelote et "
          "se faufile dans les pores accessibles. La mobilité relative décroît exponentiellement "
          "avec la concentration du gel selon la relation de Ferguson : log μ = log μ₀ − K_R·T, où "
          "T est la concentration totale du gel et K_R le coefficient de retard, proportionnel au "
          "carré du rayon de la molécule.",
          "Régime de reptation (molécule ≫ pore). La molécule ne peut plus passer transversalement ; "
          "elle se déforme en un serpent qui progresse dans un tube virtuel formé par les fibres "
          "du gel, en s'engageant par une extrémité. La mobilité devient inversement "
          "proportionnelle à la longueur : μ ∝ 1/N. Ce régime, décrit par de Gennes puis Lumpkin "
          "et Zimm, est celui de l'ADN de taille moyenne dans l'agarose.",
          "Régime de reptation orientée avec étirement (molécule très grande, champ élevé). "
          "Au-delà d'environ 20 à 50 kb, la molécule s'aligne complètement sur le champ, se "
          "comporte comme une aiguille et sa mobilité redevient indépendante de sa longueur : la "
          "séparation cesse. C'est cette saturation qui a rendu nécessaire l'invention de "
          "l'électrophorèse en champ pulsé (PFGE, chapitre 7)."]),
 ("eq", "Relation de Ferguson :  log μ = log μ₀ − K_R · T\n"
        "μ₀ : mobilité en solution libre (extrapolation à T = 0)\n"
        "K_R : coefficient de retard, croissant avec la taille de la molécule\n"
        "T : concentration totale du gel (% m/v)"),
 ("p", "Le tracé de Ferguson — log μ en fonction de la concentration du gel — est un outil de "
       "diagnostic élégant. Deux espèces de même charge et de tailles différentes donnent deux "
       "droites de pentes différentes qui se croisent : il existe une concentration de gel pour "
       "laquelle elles coélueront, et de part et d'autre de laquelle l'ordre de migration "
       "s'inverse. Deux espèces de même taille et de charges différentes donnent deux droites "
       "parallèles. Cette analyse permet de distinguer un effet de charge d'un effet de taille."),
 ("fig", "fig02_forces_mobilite"),
 ("h3", "2.3 Choix de la concentration d'agarose"),
 ("p", "La concentration d'agarose détermine la taille moyenne des pores et donc la fenêtre de "
       "séparation. Le choix se fait exclusivement en fonction de la taille des fragments à "
       "résoudre. Un gel trop dilué ne retient pas les petits fragments, qui migrent groupés en "
       "bas du gel ; un gel trop concentré immobilise les grands fragments, qui restent bloqués "
       "dans le puits ou juste en dessous."),
 ("tab", ("Tableau 2.2 — Choix de la concentration d'agarose selon la taille des fragments d'ADN",
   ["Agarose (% m/v)", "Domaine de résolution optimal", "Application typique", "Remarque"],
   [["0,3 %", "5 à 60 kb", "ADN génomique non digéré, grands cosmides",
     "gel très fragile, coulage sur support renforcé"],
    ["0,5 %", "1 à 30 kb", "digestions de BAC, ADN génomique",
     "manipulation délicate, migration lente"],
    ["0,7 %", "0,8 à 12 kb", "digestions de plasmides, cartographie de restriction",
     "concentration passe-partout la plus utilisée"],
    ["1,0 %", "0,5 à 10 kb", "produits de PCR courants, contrôle de clonage",
     "meilleur compromis résolution / robustesse"],
    ["1,2 %", "0,4 à 7 kb", "produits de PCR de 500 à 3 000 pb", "gel maniable"],
    ["1,5 %", "0,2 à 3 kb", "PCR courtes, RFLP, génotypage",
     "concentration standard des travaux pratiques"],
    ["2,0 %", "0,1 à 2 kb", "petits amplicons, marqueurs microsatellites", "temps de fusion allongé"],
    ["3,0 %", "0,05 à 1 kb", "différenciation d'allèles proches (±10 pb)",
     "préférer un agarose haute résolution ou un gel de polyacrylamide"]])),
 ("p", "Une règle pratique retient que le produit « concentration × taille » est approximativement "
       "constant dans la zone de bonne résolution : la limite basse de résolution en kilobases est "
       "de l'ordre de 0,5/T et la limite haute de l'ordre de 10/T, avec T exprimé en pourcentage. "
       "Ainsi, pour T = 1,0 %, on résout de 0,5 à 10 kb ; pour T = 2,0 %, de 0,25 à 5 kb, mais avec "
       "une bien meilleure séparation dans les basses tailles."),
 ("cle", "La règle opérationnelle est simple : viser une concentration telle que le fragment "
         "d'intérêt migre entre le tiers et les deux tiers de la longueur du gel. En dehors de "
         "cette fenêtre, la mesure de la taille est peu fiable, car la droite log M = f(distance) "
         "n'est linéaire que dans ce domaine intermédiaire."),
 ("h3", "2.4 Protocole de préparation d'un gel d'agarose en TAE 1×"),
 ("protocole", "Gel d'agarose 1,0 % en TAE 1× (plateau 10 × 7 cm, volume 50 mL). "
               "(1) Préparer le TAE 1× par dilution au 1/50 d'une solution mère TAE 50× "
               "(Tris base 242 g, acide acétique glacial 57,1 mL, EDTA 0,5 M pH 8,0 100 mL, eau "
               "qsp 1 L). Vérifier le pH : 8,3 ± 0,1. "
               "(2) Peser 0,50 g d'agarose de biologie moléculaire dans une fiole d'Erlenmeyer de "
               "250 mL, ajouter 50 mL de TAE 1× et agiter par rotation. "
               "(3) Chauffer au four à micro-ondes à puissance moyenne, par séquences de 30 s "
               "entrecoupées d'agitations, jusqu'à dissolution TOTALE : aucun grain ni fibrille "
               "translucide ne doit subsister en regardant la fiole à contre-jour. La solution "
               "doit être limpide. "
               "(4) Compenser l'évaporation en réajustant la masse à celle mesurée avant chauffage "
               "avec de l'eau ultrapure. "
               "(5) Laisser refroidir jusqu'à 55–60 °C (la fiole doit pouvoir être tenue en main "
               "quelques secondes) avant d'ajouter l'agent intercalant. "
               "(6) Ajouter 2,5 µL de GelRed 10 000× (ou 2,5 µL de BET à 10 mg·mL⁻¹, sous hotte et "
               "avec double paire de gants), homogénéiser sans former de bulles. "
               "(7) Couler dans le plateau bordé, insérer le peigne à 1 mm du fond, éliminer les "
               "bulles avec une pointe de cône. "
               "(8) Laisser polymériser 30 à 45 min à température ambiante, jusqu'à ce que le gel "
               "soit uniformément opalescent. "
               "(9) Retirer le peigne délicatement en le tirant verticalement, placer le plateau "
               "dans la cuve et recouvrir de TAE 1× jusqu'à 3 à 5 mm au-dessus du gel."),
 ("h3", "2.5 TAE ou TBE : un choix argumenté"),
 ("p", "Le choix entre TAE et TBE est l'une des décisions les plus fréquentes et les plus mal "
       "comprises du laboratoire de biologie moléculaire. Les deux tampons ont le même pH nominal "
       "(8,3) et contiennent tous deux du Tris et de l'EDTA ; ils diffèrent par l'anion, acétate "
       "dans le premier, borate dans le second, et ce seul changement a des conséquences majeures."),
 ("tab", ("Tableau 2.3 — TAE contre TBE : comparaison critique",
   ["Critère", "TAE 1×", "TBE 0,5×"],
   [["Composition", "Tris 40 mM · acétate 20 mM · EDTA 1 mM", "Tris 45 mM · borate 45 mM · EDTA 1 mM"],
    ["pH", "8,3", "8,3"],
    ["Pouvoir tampon", "faible — s'épuise en 2 h de migration", "élevé — tient plus de 6 h"],
    ["Conductivité", "faible : moins de chaleur produite", "élevée : échauffement plus rapide"],
    ["Vitesse de migration de l'ADN", "plus rapide (≈ +10 %)", "plus lente"],
    ["Résolution des grands fragments (> 12 kb)", "meilleure", "médiocre"],
    ["Résolution des petits fragments (< 1 kb)", "médiocre", "excellente"],
    ["Récupération enzymatique du fragment", "excellente", "mauvaise : le borate inhibe ligases et polymérases"],
    ["Recirculation du tampon", "nécessaire au-delà de 1 h", "non nécessaire"],
    ["Coût", "faible", "modéré (acide borique)"],
    ["Indication", "gels préparatifs, grands fragments, clonage", "gels analytiques, petits fragments, PAGE"]])),
 ("attention", "Ne jamais mélanger TAE et TBE dans un même montage. Le gel doit être coulé dans le "
               "MÊME tampon que celui de la cuve, à la même concentration. Un gel coulé en TAE et "
               "migré en TBE — ou l'inverse — produit un front de migration déformé, des bandes "
               "obliques et des tailles apparentes fausses, par formation d'une discontinuité de "
               "conductivité à l'interface gel/tampon."),
 ("h3", "2.6 Le tampon de charge et les colorants de front"),
 ("p", "L'échantillon est mélangé avant dépôt à un tampon de charge (loading buffer) qui remplit "
       "trois fonctions. Le glycérol ou le Ficoll (6 à 30 % final) augmente la densité de "
       "l'échantillon afin qu'il tombe au fond du puits au lieu de diffuser dans le tampon. Les "
       "colorants anioniques de front rendent le dépôt visible et permettent de suivre l'avancée "
       "de la migration. L'EDTA chélate le magnésium et arrête les nucléases éventuelles."),
 ("tab", ("Tableau 2.4 — Colorants de front et leur migration apparente",
   ["Colorant", "Couleur", "Migration en agarose 1 %", "Migration en agarose 2 %", "Remarque"],
   [["Bleu de bromophénol", "bleu-violet", "≈ 300 pb", "≈ 150 pb", "colorant de référence pour le Rf"],
    ["Xylène cyanol FF", "bleu-cyan", "≈ 4 000 pb", "≈ 750 pb", "utile pour les grands fragments"],
    ["Orange G", "orange", "≈ 50 pb", "≈ 30 pb", "migre devant tous les fragments, n'en masque aucun"],
    ["Rouge de crésol", "rose-rouge", "≈ 125 pb", "≈ 60 pb", "compatible avec la PCR directe"]])),
 ("p", "Le choix du colorant n'est pas anodin : un colorant qui comigre avec le fragment d'intérêt "
       "en masque la fluorescence et peut fausser une quantification densitométrique. Pour un "
       "amplicon de 300 pb sur gel à 1 %, on évitera le bleu de bromophénol et on préférera "
       "l'orange G."),
 ("h3", "2.7 Révélation des acides nucléiques"),
 ("p", "Les acides nucléiques sont incolores : leur révélation repose sur des agents "
       "intercalants ou liants qui deviennent fortement fluorescents une fois insérés entre les "
       "paires de bases, le rendement quantique augmentant d'un facteur 20 à 1 000."),
 ("tab", ("Tableau 2.5 — Agents de révélation des acides nucléiques",
   ["Agent", "λ exc / λ ém (nm)", "Sensibilité", "Toxicité", "Remarque"],
   [["Bromure d'éthidium (BET)", "300 et 520 / 590", "1 à 5 ng par bande",
     "mutagène avéré (test d'Ames)", "historique, décroissant, gestion en filière dédiée"],
    ["GelRed / GelGreen", "290 et 520 / 595", "0,5 à 1 ng", "non mutagène (Ames négatif)",
     "molécule dimérique ne traversant pas les membranes"],
    ["SYBR Safe", "280 et 502 / 530", "1 à 2 ng", "faible", "visualisable en lumière bleue, sans UV"],
    ["SYBR Gold", "300 et 495 / 537", "0,02 à 0,1 ng", "faible",
     "le plus sensible ; coloration après migration"],
    ["Bleu de méthylène", "visible, 665 nm (abs.)", "50 à 100 ng", "nulle",
     "coloration visible sans UV, adapté aux TP d'enseignement"],
    ["Nitrate d'argent", "densité optique", "0,1 à 1 ng", "modérée",
     "réservé au polyacrylamide, coloration irréversible"]])),
 ("attention", "Le bromure d'éthidium est un intercalant mutagène. Son usage impose : gants "
               "nitrile doublés, blouse fermée, manipulation exclusive sur la paillasse dédiée "
               "signalée, collecte de tous les déchets (gels, tampons, cônes, gants) dans la "
               "filière « déchets mutagènes ». Ne jamais rincer un gel au BET à l'évier. Les "
               "alternatives non mutagènes (GelRed, SYBR Safe) sont aujourd'hui préférées dans "
               "l'enseignement et n'exigent qu'une gestion de déchets chimiques ordinaire. Le "
               "rayonnement UV 254 nm est par ailleurs kératogène et cancérogène cutané : port "
               "d'un écran facial anti-UV obligatoire, ou utilisation d'un transilluminateur à "
               "lumière bleue (470 nm)."),
 ("h3", "2.8 Anomalies de migration en gel d'agarose : diagnostic"),
 ("tab", ("Tableau 2.6 — Diagnostic des anomalies en électrophorèse d'agarose",
   ["Anomalie observée", "Cause probable", "Correction"],
   [["Bandes en sourire (smiling)", "échauffement central, tension trop élevée",
     "réduire à ≤ 5 V·cm⁻¹, migrer à 4 °C, diluer le tampon"],
    ["Bandes en trainée verticale", "surcharge d'ADN, ADN dégradé ou partiellement digéré",
     "diviser la charge par 5, vérifier l'intégrité, prolonger la digestion"],
    ["Bandes floues et diffuses", "gel trop vieux, migration trop longue, agarose mal dissous",
     "gel frais, arrêt à 2/3 du parcours, dissolution complète"],
    ["ADN bloqué dans le puits", "ADN génomique de très haute masse, protéines résiduelles",
     "traiter à la protéinase K, diluer, employer la PFGE"],
    ["Bandes obliques", "gel coulé sur plan non horizontal, électrodes déséquilibrées",
     "utiliser un niveau à bulle, vérifier les connexions"],
    ["Migration inversée", "polarité inversée (rouge/noir)",
     "l'ADN migre TOUJOURS vers l'anode rouge (+)"],
    ["Aucune migration", "circuit ouvert, tampon absent ou trop dilué",
     "vérifier les bulles aux électrodes, refaire le tampon"],
    ["Front de migration très lent", "tampon épuisé (TAE après 2 h), conductivité effondrée",
     "renouveler ou recirculer le tampon, passer en TBE"],
    ["Bande supplémentaire inattendue", "conformères plasmidiques (surenroulé, circulaire, linéaire)",
     "linéariser par une enzyme à site unique pour confirmer"]])),
 ("retenir", "Un gel d'agarose se juge sur quatre critères avant toute interprétation : puits "
             "nets et non déchirés, front de migration rectiligne, marqueur de taille lisible sur "
             "toute sa gamme, et absence de saturation du signal sur les bandes intenses. Un gel "
             "qui échoue à l'un de ces quatre critères ne doit pas être exploité "
             "quantitativement — il doit être refait."),
]),

# ---------------------------------------------------------------- CHAPITRE 3
(3, "Électrophorèse des acides nucléiques et des protéines végétales sur agarose", [
 ("h3", "3.1 Électrophorèse de l'ADN double brin"),
 ("p", "L'ADN double brin en solution est un polyanion de charge linéique constante : chaque "
       "nucléotide porte un groupement phosphate déprotoné au pH de travail (pKa ≈ 1), soit une "
       "charge élémentaire négative pour environ 330 g·mol⁻¹ de masse. Le rapport charge/masse est "
       "donc rigoureusement indépendant de la longueur du fragment, ce qui rend toute séparation "
       "impossible en solution libre. C'est le tamisage par le réseau d'agarose, et lui seul, qui "
       "introduit la dépendance à la taille."),
 ("p", "Dans le domaine de bonne résolution du gel, la distance de migration varie linéairement "
       "avec le logarithme décimal de la taille du fragment. Cette relation empirique est la base "
       "de toute détermination de taille par électrophorèse :"),
 ("eq", "log₁₀(M) = a − b · d        ou, sous forme normalisée :\n"
        "log₁₀(M) = a' − b' · Rf     avec Rf = d_fragment / d_front\n"
        "M : taille en paires de bases ; d : distance de migration ; a, b : constantes du gel"),
 ("p", "La droite d'étalonnage se construit à partir d'un marqueur de taille (échelle ou ladder) "
       "déposé dans un puits du même gel. Il est impératif que le marqueur et l'échantillon "
       "migrent sur le même gel : la relation dépend de la concentration d'agarose, du tampon, de "
       "la tension et de la température, et n'est pas transposable d'un gel à un autre."),
 ("tab", ("Tableau 3.1 — Marqueurs de taille usuels pour l'ADN",
   ["Marqueur", "Gamme", "Nombre de bandes", "Bandes de référence", "Emploi"],
   [["Échelle 100 pb", "100 – 1 500 pb", "11 à 14", "500 pb intensifiée",
     "produits de PCR courts, génotypage"],
    ["Échelle 1 kb", "250 pb – 10 kb", "13", "1 000 et 3 000 pb intensifiées",
     "clonage, digestions plasmidiques"],
    ["Échelle 1 kb Plus", "100 pb – 15 kb", "20", "1 000 et 5 000 pb", "usage universel"],
    ["λ / HindIII", "125 pb – 23 130 pb", "8", "23 130 · 9 416 · 6 557",
     "grands fragments, référence historique"],
    ["λ / EcoRI+HindIII", "125 pb – 21 226 pb", "13", "21 226 · 5 148", "gamme large"],
    ["φX174 / HaeIII", "72 – 1 353 pb", "11", "1 078 · 872", "petits fragments, PAGE"],
    ["Marqueur PFGE (λ concatémères)", "48,5 – 1 000 kb", "≈ 20", "multiples de 48,5 kb",
     "champ pulsé, chromosomes"]])),
 ("h3", "3.2 Conformères plasmidiques : une source classique d'erreur"),
 ("p", "Un plasmide circulaire non digéré ne donne jamais une bande unique. Il coexiste sous "
       "plusieurs formes topologiques dont les compacités, donc les mobilités, diffèrent "
       "fortement. L'ordre de migration usuel, du plus rapide au plus lent, est le suivant : forme "
       "superenroulée (form I, très compacte, migration rapide et souvent apparemment « plus "
       "petite » que sa taille réelle), forme linéaire (form III, obtenue par coupure des deux "
       "brins), forme circulaire relâchée (form II, ouverte sur un brin, très encombrante, "
       "migration lente), enfin formes multimériques et concatémères."),
 ("attention", "Une erreur classique consiste à estimer la taille d'un plasmide non digéré en "
               "l'interpolant sur une échelle d'ADN linéaire. C'est une faute méthodologique : la "
               "droite log M = f(d) n'est valable que pour des fragments LINÉAIRES double brin. "
               "Un plasmide superenroulé de 5 kb peut apparaître à 3 kb sur l'échelle. Pour "
               "déterminer la taille réelle d'un plasmide, il faut impérativement le linéariser "
               "par une enzyme de restriction coupant en un site unique."),
 ("h3", "3.3 Électrophorèse de l'ARN en conditions dénaturantes"),
 ("p", "L'ARN est simple brin et forme spontanément des structures secondaires intramoléculaires "
       "— tiges-boucles, épingles à cheveux — dont la compacité varie d'une molécule à l'autre. "
       "Migré en conditions natives, un ARN donne donc une mobilité qui reflète autant sa "
       "structure que sa longueur : la taille apparente est fausse. Il faut par conséquent "
       "dénaturer l'ARN et le maintenir dénaturé pendant toute la migration."),
 ("p", "Le système de référence est le gel d'agarose-formaldéhyde en tampon MOPS. Le formaldéhyde "
       "(2,2 M dans le gel) forme des adduits réversibles avec les fonctions amine des bases et "
       "empêche l'appariement. Le tampon MOPS est utilisé à pH 7,0 et non 8,3, car l'ARN "
       "s'hydrolyse rapidement en milieu alcalin : l'hydroxyle en position 2' du ribose attaque la "
       "liaison phosphodiester en catalyse intramoléculaire, ce qui n'est pas possible pour l'ADN, "
       "dépourvu de cet hydroxyle. Le glyoxal-DMSO constitue une alternative sans formaldéhyde."),
 ("tab", ("Tableau 3.2 — Contrôle de l'intégrité des ARN totaux",
   ["Observation sur gel", "Interprétation", "Décision"],
   [["Deux bandes nettes 28S et 18S, rapport 28S/18S ≈ 2,0", "ARN intact, qualité optimale",
     "utilisable pour RT-qPCR et séquençage d'ARN"],
    ["Rapport 28S/18S entre 1,5 et 2,0", "légère dégradation, acceptable",
     "utilisable pour RT-qPCR ciblée"],
    ["Rapport < 1,0, trainée sous les bandes", "dégradation marquée par les RNases",
     "à rejeter, refaire l'extraction"],
    ["Trainée continue sans bandes", "dégradation totale",
     "vérifier la décontamination du matériel"],
    ["Bande de haut poids moléculaire au-dessus de 28S", "contamination par l'ADN génomique",
     "traiter à la DNase I sans RNase"],
    ["Bandes 25S et 18S (végétaux)", "profil normal chez les plantes",
     "attention : rapport attendu ≈ 1,5 à 2,0"],
    ["Bandes supplémentaires à 1,5 et 1,9 kb (végétaux)", "ARN ribosomiques chloroplastiques 16S et 23S",
     "normal sur extrait foliaire, ne pas confondre avec une dégradation"]])),
 ("protocole", "Prévention de la dégradation par les RNases. (1) Réserver une paillasse, un jeu de "
               "micropipettes et une série de cônes filtres exclusivement à l'ARN. (2) Porter "
               "systématiquement des gants, changés fréquemment : les RNases cutanées sont "
               "extrêmement stables et actives. (3) Traiter la verrerie 4 h à 180 °C ou décontaminer "
               "le matériel avec une solution commerciale anti-RNases. (4) Utiliser une eau traitée "
               "au DEPC 0,1 % puis autoclavée, ou une eau certifiée sans nucléase. (5) Travailler "
               "dans la glace, minimiser les temps de manipulation. (6) Conserver les ARN à −80 °C, "
               "en aliquotes, et éviter les cycles de congélation-décongélation."),
 ("h3", "3.4 Extraction des protéines végétales : une matrice difficile"),
 ("p", "L'analyse électrophorétique des protéines végétales pose des difficultés spécifiques que "
       "ne connaît pas l'analyste travaillant sur matrice animale ou bactérienne. Cinq obstacles "
       "doivent être surmontés."),
 ("num", ["La paroi cellulosique, rigide, impose une lyse mécanique énergique : broyage dans "
          "l'azote liquide au mortier, ou broyeur à billes. Un broyage insuffisant est la première "
          "cause de faible rendement.",
          "La vacuole occupe jusqu'à 90 % du volume cellulaire et libère, lors de la lyse, un "
          "contenu acide (pH 5 à 5,5) riche en protéases et en composés phénoliques. Le tampon "
          "d'extraction doit avoir un pouvoir tampon élevé pour imposer son pH.",
          "Les composés phénoliques et les tanins, oxydés par les polyphénol-oxydases libérées "
          "lors du broyage, forment des quinones qui se lient de façon covalente aux protéines et "
          "provoquent des traînées verticales sur le gel ainsi qu'un brunissement de l'extrait. On "
          "les neutralise par la polyvinylpolypyrrolidone (PVPP, 1 à 2 % m/v), qui les adsorbe, et "
          "par des antioxydants réducteurs (2-mercaptoéthanol, DTT, ascorbate).",
          "La richesse en polysaccharides pariétaux et en amidon (particulièrement dans les "
          "graines) augmente la viscosité et perturbe le dépôt : la précipitation "
          "acétone/TCA permet de s'en affranchir.",
          "La domination écrasante de la Rubisco dans les extraits foliaires : cette enzyme "
          "représente à elle seule 30 à 60 % des protéines solubles de la feuille, et ses deux "
          "sous-unités (grande sous-unité LSU 55 kDa, petite sous-unité SSU 14 kDa) saturent le "
          "gel et masquent les protéines minoritaires. Des kits de déplétion existent, mais ils "
          "entraînent une perte non spécifique."]),
 ("protocole", "Extraction TCA-acétone des protéines foliaires (méthode de référence). "
               "(1) Broyer 1 g de feuilles fraîches dans un mortier refroidi à l'azote liquide, "
               "jusqu'à obtention d'une poudre fine ; ne jamais laisser décongeler. "
               "(2) Transférer la poudre dans 10 mL d'acétone à −20 °C contenant 10 % (m/v) de TCA "
               "et 0,07 % (v/v) de 2-mercaptoéthanol. Vortexer. "
               "(3) Précipiter une nuit à −20 °C. "
               "(4) Centrifuger 15 min à 15 000 g et 4 °C ; éliminer le surnageant coloré. "
               "(5) Laver le culot trois fois avec de l'acétone à −20 °C contenant 0,07 % de "
               "2-mercaptoéthanol, en resuspendant à chaque lavage. Le culot doit passer du vert "
               "au blanc cassé. "
               "(6) Sécher le culot sous vide ou à l'air 10 min : ne pas surdessécher, un culot "
               "trop sec est difficile à resolubiliser. "
               "(7) Reprendre dans 200 à 500 µL de tampon de solubilisation (urée 7 M, thiourée "
               "2 M, CHAPS 4 %, DTT 40 mM, Tris 30 mM pH 8,5) sous agitation 1 h à température "
               "ambiante — jamais au-delà de 30 °C, la carbamylation par l'isocyanate issu de "
               "l'urée modifierait les protéines. "
               "(8) Centrifuger 10 min à 15 000 g et prélever le surnageant. "
               "(9) Doser par la méthode de Bradford ou par un dosage compatible avec les "
               "détergents (BCA modifié, 2-D Quant)."),
 ("tab", ("Tableau 3.3 — Tampons d'extraction selon le matériel végétal",
   ["Matériel", "Difficulté dominante", "Tampon recommandé", "Additifs indispensables"],
   [["Feuille jeune (épinard, pois)", "Rubisco, chlorophylle", "Tris-HCl 50 mM pH 7,5",
     "PVPP 2 %, DTT 5 mM, PMSF 1 mM"],
    ["Feuille âgée / arbre", "phénols, tanins abondants", "TCA-acétone",
     "PVPP 5 %, ascorbate 10 mM, 2-ME 0,07 %"],
    ["Graine oléagineuse (colza)", "lipides", "extraction préalable à l'hexane puis TCA-acétone",
     "délipidation obligatoire"],
    ["Graine amylacée (blé, maïs)", "amidon, gluténines insolubles",
     "extraction séquentielle d'Osborne", "SDS 2 % + urée 6 M pour les gluténines"],
    ["Légumineuse (pois, soja)", "globulines majoritaires", "tampon phosphate 50 mM pH 7,6 + NaCl 0,5 M",
     "inhibiteurs de protéases"],
    ["Racine / tubercule", "amidon, faible teneur protéique", "phénol saturé pH 8,0",
     "précipitation à l'acétate d'ammonium méthanolique"],
    ["Fruit mûr", "acidité, pectines, sucres", "TCA-acétone", "PVPP, tampon fortement tamponnant"]])),
 ("h3", "3.5 Électrophorèse des protéines végétales sur agarose"),
 ("p", "L'agarose est un support marginal mais légitime pour les protéines dans trois situations "
       "précises. Premièrement, l'analyse des très grands complexes protéiques (au-delà de "
       "500 kDa), que le polyacrylamide ne laisse pas entrer : c'est le cas de l'holoenzyme "
       "Rubisco (550 kDa), des phycobilisomes ou des complexes photosynthétiques. On emploie alors "
       "un agarose à 0,5 à 1,5 % en tampon Tris-glycine. Deuxièmement, l'immunoélectrophorèse et "
       "l'immunodiffusion, où la grande taille des pores permet la diffusion des "
       "immunoglobulines et la formation d'arcs de précipitation. Troisièmement, "
       "l'électrophorèse préparative, où la récupération aisée du produit après fusion du gel "
       "constitue un avantage décisif."),
 ("tab", ("Tableau 3.4 — Séparation de protéines végétales sur agarose : conditions",
   ["Application", "Agarose", "Tampon", "Régime", "Révélation"],
   [["Holoenzyme Rubisco native", "0,8 %", "Tris-glycine pH 8,3", "3 V·cm⁻¹, 4 °C, 3 h",
     "Coomassie R-250 ou activité carboxylase"],
    ["Complexes photosynthétiques (BN-like)", "1,0 %", "BisTris pH 7,0 + bleu de Coomassie G",
     "2 V·cm⁻¹, 4 °C, 4 h", "bandes vertes visibles sans coloration"],
    ["Isoenzymes (estérases, peroxydases)", "1,2 %", "Tris-citrate pH 8,0", "4 V·cm⁻¹, 4 °C, 2 h",
     "coloration d'activité en zymogramme"],
    ["Globulines de graines (natif)", "1,0 %", "barbital pH 8,6", "5 V·cm⁻¹, 90 min",
     "amidoschwarz 10B"],
    ["Immunoélectrophorèse d'extrait foliaire", "1,0 %", "barbital pH 8,6", "5 V·cm⁻¹, 60 min puis diffusion 24 h",
     "arcs de précipitation, Coomassie"]])),
 ("cle", "Le choix agarose contre polyacrylamide pour les protéines se tranche sur la masse "
         "molaire. En dessous de 500 kDa, le polyacrylamide donne une résolution incomparablement "
         "meilleure et doit être préféré sans hésitation. Au-dessus de 500 kDa, ou lorsque la "
         "récupération de l'échantillon natif est nécessaire, l'agarose est le seul support "
         "praticable."),
 ("fig", "fig04_agarose_concentration"),
 ("puces", ["Vérifier que le gel est coulé dans le MÊME tampon que celui de la cuve, à la \
même concentration : une discontinuité de conductivité déforme le front.",
 "Ne jamais dépasser 10 V·cm⁻¹ sur un gel d'agarose standard ni 5 V·cm⁻¹ sur un gel à faible \
concentration, plus fragile.",
 "Déposer le marqueur de taille dans DEUX puits, l'un à chaque extrémité du gel, afin de détecter \
toute distorsion transversale et d'interpoler chaque échantillon sur le marqueur le plus proche.",
 "Charger 20 à 200 ng d'ADN par puits : au-delà, la bande traîne et la quantification est faussée.",
 "Arrêter la migration lorsque le front a parcouru les deux tiers du gel : au-delà, les petits \
fragments sortent du gel et les grands se compriment."]),
 ("h3", "3.6 Quantification par densitométrie"),
 ("p", "L'intensité de fluorescence d'une bande est, dans une gamme limitée, proportionnelle à la "
       "quantité d'acide nucléique. Une quantification densitométrique est donc possible, à cinq "
       "conditions strictes : image acquise en format brut 16 bits non compressé, absence totale "
       "de pixels saturés, correction du bruit de fond par la méthode de la bande roulante, "
       "présence d'une gamme d'étalonnage sur le même gel, et intégration de l'aire de la bande et "
       "non de son pic maximal."),
 ("attention", "L'intégrité scientifique impose des règles strictes sur les images de gels. Toute "
               "modification (contraste, luminosité) doit être appliquée uniformément à l'image "
               "entière ; le découpage-recollage de pistes non contiguës doit être signalé par un "
               "trait de séparation visible et mentionné en légende ; l'effacement d'une bande "
               "gênante ou l'ajustement local du contraste constituent une falsification. Les "
               "images brutes doivent être conservées et fournies sur demande de l'éditeur."),
 ("retenir", "L'électrophorèse en agarose est une méthode de dimensionnement relative et non "
             "absolue. La taille lue est une taille APPARENTE : elle suppose que l'analyte a la "
             "même relation charge/conformation/taille que les marqueurs. Cette hypothèse est "
             "vérifiée pour l'ADN double brin linéaire, approximative pour l'ARN dénaturé et "
             "fausse pour l'ADN circulaire ou pour une protéine native."),
]),

# ---------------------------------------------------------------- CHAPITRE 4
(4, "SDS-PAGE : le système discontinu de Laemmli", [
 ("h3", "4.1 Le polyacrylamide : chimie de la polymérisation"),
 ("p", "Le gel de polyacrylamide résulte de la copolymérisation de deux monomères : l'acrylamide "
       "(CH₂=CH–CO–NH₂), qui forme les chaînes linéaires, et le N,N'-méthylène-bis-acrylamide, ou "
       "bis-acrylamide, qui porte deux fonctions vinyliques et assure la réticulation entre "
       "chaînes. Il s'agit d'une polymérisation radicalaire en chaîne, amorcée par le persulfate "
       "d'ammonium (APS), qui se dissocie en radicaux sulfate, et catalysée par le "
       "N,N,N',N'-tétraméthyléthylènediamine (TEMED), qui accélère la formation de ces radicaux."),
 ("p", "Deux paramètres caractérisent complètement un gel de polyacrylamide et doivent toujours "
       "être précisés dans une publication ou un cahier de laboratoire :"),
 ("eq", "%T = (masse acrylamide + masse bis-acrylamide) / volume total × 100     [% m/v]\n"
        "%C = masse bis-acrylamide / (masse acrylamide + masse bis-acrylamide) × 100     [%]"),
 ("p", "Le paramètre %T commande la taille moyenne des pores : plus il est élevé, plus les pores "
       "sont petits et plus le tamisage est sévère. Le paramètre %C, généralement fixé à 2,6 % "
       "(rapport acrylamide/bis de 37,5:1), présente un minimum de taille de pore vers 5 % : "
       "au-delà, la réticulation excessive crée des zones denses et des zones lâches, et la taille "
       "de pore réaugmente paradoxalement."),
 ("attention", "TOXICITÉ DE L'ACRYLAMIDE. Le monomère d'acrylamide est une neurotoxine cumulative "
               "(neuropathie périphérique), classé cancérogène de catégorie 1B et mutagène de "
               "catégorie 1B au sens du règlement CLP. Il est absorbé par voie cutanée. Le "
               "polymère, lui, est inerte, mais un gel contient toujours 0,1 à 0,5 % de monomère "
               "résiduel non polymérisé. Règles impératives : privilégier les solutions "
               "commerciales prêtes à l'emploi plutôt que la poudre ; en cas de pesée de poudre, "
               "travailler sous hotte avec masque FFP3 ; double paire de gants nitrile pour toute "
               "manipulation, y compris des gels polymérisés ; élimination en filière de déchets "
               "chimiques CMR ; ne jamais manipuler un gel à mains nues."),
 ("tab", ("Tableau 4.1 — Choix du pourcentage de polyacrylamide (%T) pour la SDS-PAGE",
   ["%T du gel de résolution", "Domaine de séparation", "Application typique"],
   [["6 %", "60 – 400 kDa", "très grandes protéines, myosine, spectrine"],
    ["8 %", "40 – 200 kDa", "protéines de haute masse, immunoglobulines entières"],
    ["10 %", "20 – 120 kDa", "usage général, le plus courant"],
    ["12 %", "12 – 70 kDa", "protéines de masse moyenne, sous-unités de la Rubisco"],
    ["15 %", "8 – 50 kDa", "petites protéines, sous-unité SSU, histones"],
    ["18 %", "5 – 30 kDa", "peptides, insuline, lysozyme"],
    ["4–15 % (gradient)", "5 – 250 kDa", "échantillon de composition inconnue, cartographie large"],
    ["Tris-tricine 16,5 %", "1 – 20 kDa", "peptides et petites protéines, résolution optimale"]])),
 ("h3", "4.2 Le dodécylsulfate de sodium : linéarisation et charge uniforme"),
 ("p", "Le dodécylsulfate de sodium (SDS) est un détergent anionique constitué d'une chaîne "
       "hydrocarbonée de douze carbones terminée par un groupement sulfate. C'est lui qui rend "
       "possible la détermination des masses molaires par électrophorèse, et il le fait par un "
       "triple effet."),
 ("num", ["Il dénature la protéine : les chaînes hydrophobes s'insèrent dans le cœur hydrophobe et "
          "détruisent la structure tertiaire et quaternaire. Combiné au chauffage à 95 °C et à un "
          "réducteur des ponts disulfure, il déplie complètement la chaîne polypeptidique.",
          "Il confère une charge négative proportionnelle à la masse : le SDS se fixe dans un "
          "rapport constant, remarquablement reproductible, d'environ 1,4 g de SDS par gramme de "
          "protéine, soit approximativement une molécule de SDS pour deux résidus d'acides aminés. "
          "La charge intrinsèque de la protéine devient négligeable devant celle apportée par le "
          "détergent : toutes les protéines acquièrent le même rapport charge/masse.",
          "Il impose une conformation commune : le complexe SDS-protéine adopte une forme de "
          "bâtonnet allongé (ou de collier de perles selon les modèles) dont la longueur est "
          "proportionnelle au nombre de résidus. Le coefficient de friction devient lui aussi une "
          "fonction simple de la masse."]),
 ("p", "La conséquence de ces trois effets est capitale : le rapport charge/masse étant devenu "
       "identique pour toutes les protéines, la mobilité en solution libre serait identique pour "
       "toutes. C'est donc, comme pour l'ADN, le seul tamisage du gel qui sépare — et il sépare "
       "selon la masse molaire, indépendamment de la charge et de la forme natives. D'où la "
       "relation fondamentale :"),
 ("eq", "log₁₀(M) = a − b · Rf     avec Rf = d_protéine / d_front (bleu de bromophénol)\n"
        "Domaine de linéarité : 0,15 < Rf < 0,85 environ"),
 ("h3", "4.3 Le principe du système discontinu de Laemmli"),
 ("p", "Le système publié par Ulrich Laemmli en 1970 dans Nature est dit discontinu à trois "
       "titres : discontinuité de concentration du gel, discontinuité de pH, et discontinuité de "
       "nature des ions. Cette triple discontinuité produit l'effet d'empilement (stacking) qui "
       "concentre l'échantillon en une bande extrêmement fine avant qu'il n'entre dans le gel de "
       "résolution. C'est ce qui donne à la SDS-PAGE sa résolution exceptionnelle, y compris "
       "lorsque l'échantillon est déposé dans un volume important."),
 ("tab", ("Tableau 4.2 — Les deux gels du système de Laemmli",
   ["Caractéristique", "Gel de concentration (stacking)", "Gel de résolution (running)"],
   [["Concentration %T", "4 à 5 %", "8 à 15 % (ou gradient 4–15 %)"],
    ["Tampon", "Tris-HCl 0,125 M", "Tris-HCl 0,375 M"],
    ["pH", "6,8", "8,8"],
    ["Hauteur", "1 à 1,5 cm au-dessus des puits", "5 à 8 cm"],
    ["Taille de pore", "grande : aucun tamisage", "petite : tamisage sélectif"],
    ["Rôle", "empiler l'échantillon en une bande fine", "séparer selon la masse molaire"],
    ["État de la glycine", "essentiellement zwitterionique, peu mobile", "anionique, très mobile"],
    ["Durée de traversée", "10 à 15 min", "45 min à 3 h"]])),
 ("h3", "4.4 Mécanisme de l'empilement : une isotachophorèse transitoire"),
 ("p", "Le mécanisme repose sur le comportement de la glycine, ampholyte dont le pKa de la "
       "fonction amine vaut 9,6 et celui de la fonction carboxylique 2,35. Suivons le trajet des "
       "ions dans le système."),
 ("p", "Dans le tampon de cuve (Tris-glycine pH 8,3), la glycine est majoritairement sous forme "
       "anionique. Lorsqu'elle pénètre dans le gel de concentration, dont le pH est de 6,8, "
       "l'équilibre acido-basique bascule : à pH 6,8, très inférieur au pKa de 9,6, la glycine "
       "est essentiellement zwitterionique, de charge nette quasi nulle, et sa mobilité "
       "effective s'effondre. Elle devient l'ion traînant (trailing ion)."),
 ("p", "L'ion chlorure, apporté par le Tris-HCl du gel de concentration, est totalement dissocié "
       "et de mobilité très élevée quel que soit le pH : c'est l'ion meneur (leading ion). Les "
       "complexes SDS-protéine, de mobilité intermédiaire entre celle du chlorure et celle de la "
       "glycine zwitterionique, se trouvent pris en sandwich entre les deux."),
 ("eq", "μ_chlorure  >  μ_complexes SDS-protéine  >  μ_glycine (pH 6,8)\n"
        "Condition d'isotachophorèse : toutes les zones migrent à la même vitesse v\n"
        "v = μ₁·E₁ = μ₂·E₂ = μ₃·E₃  ⟹  E est d'autant plus fort que μ est faible"),
 ("p", "Il s'établit alors un régime d'isotachophorèse. Puisque la conservation du courant impose "
       "à toutes les zones de migrer à la même vitesse, et que la vitesse est le produit de la "
       "mobilité par le champ local, le champ électrique s'auto-ajuste : il devient très intense "
       "dans la zone de faible mobilité (derrière, là où est la glycine) et faible dans la zone de "
       "forte mobilité (devant, là où est le chlorure). Une protéine qui prend du retard se "
       "retrouve dans le champ intense et est accélérée ; une protéine qui prend de l'avance entre "
       "dans le champ faible et est ralentie. Le système est auto-correcteur : toutes les "
       "protéines se rassemblent en un disque de quelques dizaines de micromètres d'épaisseur."),
 ("p", "À l'entrée dans le gel de résolution, deux événements simultanés mettent fin à "
       "l'isotachophorèse. Le pH passe à 8,8, ce qui reprotone… ou plus exactement déprotone la "
       "glycine : à pH 8,8, proche du pKa de 9,6, une fraction notable de la glycine devient "
       "anionique, sa mobilité augmente brutalement, elle dépasse les protéines et cesse de les "
       "contraindre. Simultanément, la chute de taille de pore freine les protéines selon leur "
       "masse. Le tamisage prend le relais de l'empilement : la séparation commence."),
 ("fig", "fig05_sds_page_laemmli"),
 ("cle", "L'effet d'empilement est ce qui distingue le système de Laemmli d'une simple PAGE "
         "continue. Sans lui, une bande déposée dans 20 µL de tampon de charge sur 1 cm de hauteur "
         "de puits donnerait une bande finale de 1 cm de large : aucune résolution. Avec lui, la "
         "même quantité donne une bande de 0,5 mm. C'est un gain de résolution d'un facteur 20, "
         "obtenu sans aucun matériel supplémentaire, par la seule chimie du système."),
 ("h3", "4.5 Préparation de l'échantillon : le tampon de charge de Laemmli"),
 ("tab", ("Tableau 4.3 — Tampon de charge de Laemmli 4× : composition et rôle de chaque constituant",
   ["Constituant", "Concentration finale (1×)", "Rôle"],
   [["Tris-HCl pH 6,8", "62,5 mM", "impose le pH du gel de concentration au dépôt"],
    ["SDS", "2 % (m/v)", "dénature et confère la charge négative proportionnelle à la masse"],
    ["Glycérol", "10 % (v/v)", "alourdit l'échantillon pour qu'il tombe au fond du puits"],
    ["2-mercaptoéthanol ou DTT", "5 % (v/v) ou 100 mM", "réduit les ponts disulfure intra- et intercaténaires"],
    ["Bleu de bromophénol", "0,01 % (m/v)", "colorant de front, permet le calcul du Rf"]])),
 ("p", "L'échantillon additionné de tampon de charge est chauffé 5 min à 95 °C (ou 10 min à 70 °C "
       "pour les protéines membranaires, sensibles à l'agrégation par chauffage brutal). Cette "
       "étape achève la dénaturation et la réduction. Un échantillon non chauffé donne des bandes "
       "de masse apparente supérieure, correspondant à des complexes incomplètement dissociés."),
 ("tab", ("Tableau 4.4 — Conditions réductrices et non réductrices : effets comparés",
   ["Protéine", "Structure", "M apparente réduite", "M apparente non réduite", "Interprétation"],
   [["Immunoglobuline G", "2 chaînes lourdes + 2 légères", "50 kDa (H) et 25 kDa (L)", "≈ 150 kDa",
     "les ponts disulfure maintiennent l'assemblage"],
    ["Insuline", "chaînes A et B liées", "3,4 et 2,3 kDa", "5,7 kDa", "deux ponts interchaînes"],
    ["Albumine sérique", "monomère à 17 ponts internes", "66 kDa", "≈ 60 kDa (plus compacte, plus rapide)",
     "les ponts internes empêchent le dépliement complet"],
    ["Lysozyme", "monomère à 4 ponts internes", "14,3 kDa", "≈ 13 kDa", "même phénomène"],
    ["Rubisco (holoenzyme)", "8 LSU + 8 SSU non covalentes", "55 et 14 kDa", "55 et 14 kDa",
     "assemblage non covalent : le SDS suffit à le dissocier"]])),
 ("attention", "Ne jamais chauffer un échantillon en tampon de Laemmli au-delà de 95 °C ni "
               "au-delà de 10 min : la protéine risque une hydrolyse partielle des liaisons "
               "Asp-Pro et une carbamylation si le tampon contient de l'urée. Pour les protéines "
               "membranaires polytopiques (transporteurs, récepteurs), le chauffage à 95 °C "
               "provoque une agrégation irréversible qui bloque l'échantillon dans le puits : "
               "chauffer alors 10 min à 37 °C seulement."),
 ("h3", "4.6 Protocole de coulage et de migration"),
 ("protocole", "SDS-PAGE Laemmli, gel de résolution 12 %, format mini (8 × 7 cm, 0,75 mm). "
               "(1) Assembler les plaques de verre et vérifier l'étanchéité à l'eau distillée, "
               "puis vider et sécher. "
               "(2) Préparer 5 mL de gel de résolution 12 % : eau 1,6 mL, acrylamide/bis 30 % "
               "(37,5:1) 2,0 mL, Tris-HCl 1,5 M pH 8,8 1,3 mL, SDS 10 % 50 µL, APS 10 % 50 µL, "
               "TEMED 2 µL. Ajouter APS et TEMED en DERNIER, juste avant de couler : la "
               "polymérisation démarre immédiatement. "
               "(3) Couler entre les plaques jusqu'à 1 cm sous le futur bas des puits. Superposer "
               "délicatement 200 µL d'isopropanol saturé en eau ou de butanol : cela chasse "
               "l'oxygène, inhibiteur de la polymérisation radicalaire, et donne une interface "
               "parfaitement plane. "
               "(4) Laisser polymériser 30 min. Une ligne de démarcation nette apparaît à "
               "l'interface. Rincer abondamment l'alcool à l'eau distillée et sécher au papier "
               "absorbant. "
               "(5) Préparer 2 mL de gel de concentration 5 % : eau 1,4 mL, acrylamide/bis 30 % "
               "0,33 mL, Tris-HCl 0,5 M pH 6,8 0,25 mL, SDS 10 % 20 µL, APS 10 % 20 µL, TEMED 2 µL. "
               "(6) Couler par-dessus et insérer immédiatement le peigne sans emprisonner de "
               "bulles. Laisser polymériser 20 à 30 min. "
               "(7) Monter le gel dans la cuve, remplir de tampon de migration Tris-glycine-SDS 1× "
               "(Tris 25 mM, glycine 192 mM, SDS 0,1 %, pH 8,3 sans ajustement). "
               "(8) Retirer le peigne sous tampon et rincer chaque puits à la seringue pour "
               "éliminer l'acrylamide non polymérisé. "
               "(9) Déposer 10 à 20 µL par puits (5 à 30 µg de protéines totales) et 5 µL de "
               "marqueur de masse préteint. "
               "(10) Migrer à 80 V pendant la traversée du gel de concentration (environ 15 min), "
               "puis à 120 V jusqu'à ce que le front de bleu atteigne 0,5 cm du bas — au total 60 à "
               "90 min."),
 ("h3", "4.7 Coloration et détection des protéines"),
 ("tab", ("Tableau 4.5 — Méthodes de coloration des protéines en gel",
   ["Méthode", "Sensibilité", "Durée", "Linéarité", "Compatible MS", "Remarque"],
   [["Coomassie R-250 classique", "50 – 100 ng", "2 – 4 h", "10 – 100 µg", "oui après décoloration",
     "méthode de référence, décoloration longue"],
    ["Coomassie G-250 colloïdal", "10 – 30 ng", "1 – 2 h", "bonne sur 2 décades", "excellente",
     "pas de décoloration, fond très propre"],
    ["Nitrate d'argent classique", "0,5 – 1 ng", "2 – 3 h", "mauvaise (< 1 décade)", "non (glutaraldéhyde)",
     "très sensible mais peu quantitatif"],
    ["Argent compatible MS", "1 – 5 ng", "2 h", "mauvaise", "oui", "sans glutaraldéhyde ni formaldéhyde"],
    ["SYPRO Ruby", "1 – 2 ng", "3 h à une nuit", "excellente (3 décades)", "oui",
     "fluorescent, coûteux, exige un imageur"],
    ["Stain-Free (trihalo)", "5 – 10 ng", "5 min", "bonne", "oui",
     "activation UV du tryptophane, aucune coloration"],
    ["Rouge Ponceau S (membrane)", "200 – 500 ng", "5 min", "faible", "oui",
     "réversible, contrôle du transfert uniquement"],
    ["Bleu de Coomassie sur membrane", "50 ng", "10 min", "faible", "non", "irréversible sur PVDF"]])),
 ("h3", "4.8 Détermination de la masse molaire : la droite d'étalonnage"),
 ("p", "La construction de la droite log M = f(Rf) est l'exercice quantitatif central de ce "
       "chapitre. Elle suppose de mesurer, sur le gel photographié, la distance de migration de "
       "chaque bande du marqueur et celle du front de bleu de bromophénol, puis de calculer les Rf "
       "correspondants et de porter log₁₀(M) en ordonnée en fonction du Rf en abscisse."),
 ("p", "Trois précautions conditionnent la validité du résultat. La régression doit être limitée "
       "au domaine linéaire, soit approximativement 0,15 < Rf < 0,85 : les points extrêmes "
       "s'écartent systématiquement de la droite, par exclusion en haut de gel et par compression "
       "près du front. Le coefficient de détermination doit être supérieur à 0,99 ; en dessous, la "
       "gamme est mal choisie ou une bande a été mal identifiée. Enfin, la masse de l'inconnu doit "
       "être INTERPOLÉE et jamais extrapolée hors de la gamme des marqueurs."),
 ("tab", ("Tableau 4.6 — Sources d'écart entre masse apparente et masse théorique",
   ["Phénomène", "Effet sur la masse apparente", "Exemple", "Diagnostic"],
   [["Glycosylation", "surestimation de 10 à 50 %", "glycoprotéines membranaires",
     "traiter à la PNGase F : la bande descend"],
    ["Phosphorylation multiple", "surestimation de 1 à 5 kDa", "protéines de signalisation",
     "traiter à la phosphatase alcaline"],
    ["Forte proportion de résidus acides", "surestimation", "protéines très acides",
     "comparer à la masse déduite de la séquence"],
    ["Forte proportion de résidus basiques", "sous-estimation", "histones, protamines",
     "employer un gel Tris-tricine"],
    ["Domaines transmembranaires hydrophobes", "sous-estimation de 10 à 20 %", "transporteurs",
     "fixation anormale du SDS"],
    ["Ponts disulfure non réduits", "sous-estimation (protéine compacte)", "albumine, lysozyme",
     "comparer réduit / non réduit"],
    ["Protéolyse partielle", "bandes multiples plus légères", "extraits végétaux",
     "ajouter des inhibiteurs de protéases"],
    ["Agrégation", "bande piégée dans le puits", "protéines membranaires surchauffées",
     "chauffer à 37 °C au lieu de 95 °C"]])),
 ("h3", "4.9 Variantes de la PAGE"),
 ("tab", ("Tableau 4.7 — Variantes de l'électrophorèse en polyacrylamide",
   ["Variante", "Conditions", "Information obtenue", "Application"],
   [["SDS-PAGE réductrice", "SDS + DTT, 95 °C", "masse des chaînes polypeptidiques",
     "analyse de routine, Western blot"],
    ["SDS-PAGE non réductrice", "SDS sans réducteur", "masse des assemblages liés par disulfures",
     "anticorps, protéines à ponts"],
    ["PAGE native", "sans SDS ni réducteur", "charge, taille et forme natives",
     "activité enzymatique, isoenzymes"],
    ["Blue-Native PAGE", "bleu de Coomassie G comme donneur de charge", "complexes membranaires intacts",
     "chaîne respiratoire, photosystèmes"],
    ["Tris-tricine", "tampon tricine, gel 16,5 %", "peptides de 1 à 20 kDa", "peptidomique"],
    ["Gel gradient 4–20 %", "gradient de porosité", "large gamme de masses en une migration",
     "échantillon inconnu"],
    ["Zymogramme", "substrat copolymérisé dans le gel", "activité enzymatique in situ",
     "protéases, amylases, peroxydases"],
    ["Urée-PAGE dénaturante", "urée 7 M, sans SDS", "séparation d'ARN et d'oligonucléotides",
     "séquençage, structure d'ARN"],
    ["Gel-retard (EMSA)", "PAGE native 5 %, 4 °C", "interaction protéine-ADN",
     "facteurs de transcription"]])),
 ("retenir", "La SDS-PAGE mesure une masse molaire APPARENTE, pas une masse exacte. L'incertitude "
             "usuelle est de ±5 à 10 %, et peut atteindre 50 % pour une protéine fortement "
             "glycosylée. Une masse déterminée par SDS-PAGE ne prouve jamais l'identité d'une "
             "protéine : elle constitue une présomption, qui doit être confirmée par "
             "immunodétection (Western blot) ou par spectrométrie de masse."),
]),

# ---------------------------------------------------------------- CHAPITRE 5
(5, "Focalisation isoélectrique, isotachophorèse, immunoélectrophorèse et techniques planaires", [
 ("h3", "5.1 La focalisation isoélectrique : principe"),
 ("p", "La focalisation isoélectrique (IEF, isoelectric focusing) est la seule technique "
       "électrophorétique dont le mécanisme est convergent : au lieu de séparer des zones qui "
       "s'éloignent les unes des autres et s'élargissent par diffusion, elle concentre chaque "
       "espèce en une bande dont la finesse augmente avec le temps. C'est une technique "
       "d'équilibre, et non de transport."),
 ("p", "Le principe repose sur l'établissement, dans le gel, d'un gradient de pH stable et continu "
       "entre l'anode (milieu acide) et la cathode (milieu basique). Une protéine déposée en un "
       "point quelconque de ce gradient se trouve dans un milieu dont le pH diffère généralement "
       "de son pI. Si le pH local est supérieur à son pI, la protéine est chargée négativement et "
       "migre vers l'anode, donc vers les pH plus acides ; sa charge diminue progressivement. Si "
       "le pH local est inférieur à son pI, elle est chargée positivement et migre vers la "
       "cathode, donc vers les pH plus basiques. Dans les deux cas, la protéine se dirige vers la "
       "position où pH = pI, où sa charge nette s'annule et où la force électrique cesse."),
 ("eq", "Position d'équilibre : pH(x) = pI  ⟹  q = 0  ⟹  v = 0\n"
        "Auto-focalisation : toute molécule qui diffuse hors de sa bande se recharge\n"
        "et est immédiatement ramenée à sa position d'équilibre."),
 ("p", "Ce caractère auto-correcteur explique la résolution exceptionnelle de la technique : les "
       "gradients immobilisés modernes permettent de distinguer des protéines dont les pI diffèrent "
       "de 0,01 unité seulement, ce qui suffit à séparer des isoformes ne différant que par un "
       "unique groupement phosphate."),
 ("h3", "5.2 Ampholytes porteurs et gradients immobilisés (IPG)"),
 ("p", "Deux technologies produisent le gradient de pH. La première, historique, emploie des "
       "ampholytes porteurs (carrier ampholytes) : ce sont des mélanges de plusieurs centaines de "
       "petits oligoamino-oligoacides de pI échelonnés, qui se répartissent eux-mêmes sous l'action "
       "du champ pour former le gradient. Ces gradients sont simples à mettre en œuvre mais "
       "instables : ils dérivent lentement vers la cathode (cathodic drift), ce qui limite la durée "
       "de focalisation et la reproductibilité."),
 ("p", "La seconde technologie, aujourd'hui dominante, est celle des gradients de pH immobilisés "
       "(IPG, immobilized pH gradient). Des monomères acrylamido portant des fonctions acides ou "
       "basiques faibles (Immobilines) sont copolymérisés au polyacrylamide selon un gradient "
       "contrôlé : le gradient de pH est donc fixé de façon covalente dans la matrice. Il ne dérive "
       "pas, ce qui autorise des focalisations de plusieurs dizaines de milliers de volts-heures. "
       "Les bandelettes IPG (strips) sont commercialisées déshydratées, en longueurs de 7, 11, 13, "
       "18 ou 24 cm, et en gammes de pH larges (3–10) ou étroites (4–7, 6–11, 4,5–5,5)."),
 ("tab", ("Tableau 5.1 — Choix d'une bandelette IPG",
   ["Gamme de pH", "Longueur", "Résolution en pI", "Application", "Charge protéique"],
   [["3 – 10 linéaire", "7 cm", "≈ 0,1 unité", "mise au point rapide, criblage", "50 – 150 µg"],
    ["3 – 10 non linéaire", "18 cm", "≈ 0,05 unité", "carte protéomique globale", "300 – 500 µg"],
    ["4 – 7 linéaire", "18 cm", "≈ 0,02 unité", "protéome soluble majoritaire", "300 – 800 µg"],
    ["6 – 11 linéaire", "18 cm", "≈ 0,03 unité", "protéines basiques, ribosomales", "200 – 400 µg"],
    ["4,5 – 5,5 (zoom)", "24 cm", "≈ 0,005 unité", "séparation d'isoformes phosphorylées", "1 – 2 mg"],
    ["3 – 11 non linéaire", "24 cm", "≈ 0,04 unité", "cartographie préparative", "1 – 3 mg"]])),
 ("h3", "5.3 Mise en œuvre pratique de l'IEF"),
 ("protocole", "Focalisation isoélectrique sur bandelette IPG 7 cm, gamme 3–10. "
               "(1) Réhydrater la bandelette 12 à 16 h à 20 °C dans 125 µL de tampon de "
               "réhydratation (urée 7 M, thiourée 2 M, CHAPS 2 %, DTT 20 mM, ampholytes 0,5 %, "
               "traces de bleu de bromophénol) contenant l'échantillon (50 à 100 µg de protéines). "
               "Recouvrir d'huile minérale pour éviter l'évaporation et la cristallisation de "
               "l'urée. "
               "(2) Placer la bandelette, gel vers le bas, sur les électrodes de la platine de "
               "focalisation, avec un papier-mèche humidifié à chaque extrémité. "
               "(3) Recouvrir d'huile minérale. "
               "(4) Appliquer le programme échelonné : 250 V pendant 30 min en pente linéaire "
               "(élimination des sels) ; 500 V pendant 30 min ; montée en gradient jusqu'à "
               "4 000 V en 1 h ; palier à 4 000 V jusqu'à cumuler 10 000 à 20 000 V·h. Limiter "
               "l'intensité à 50 µA par bandelette. "
               "(5) À l'issue, équilibrer la bandelette 15 min dans un tampon SDS contenant du DTT "
               "(1 %), puis 15 min dans le même tampon contenant de l'iodoacétamide (2,5 %) pour "
               "alkyler les cystéines et éviter les traînées verticales lors de la seconde "
               "dimension. "
               "(6) Déposer la bandelette au sommet du gel de SDS-PAGE et la sceller à l'agarose "
               "0,5 % contenant du bleu de bromophénol."),
 ("attention", "Trois pièges classiques en IEF. Premièrement, les sels : une concentration "
               "supérieure à 10 mM en NaCl provoque un courant excessif, un échauffement local et "
               "des brûlures du gel ; il faut dessaler l'échantillon (précipitation TCA-acétone, "
               "colonne de dessalage). Deuxièmement, l'urée ne doit jamais être chauffée au-delà "
               "de 30 °C : elle se décompose en isocyanate qui carbamyle les fonctions amine, "
               "modifiant le pI et créant des chaînes d'artefacts horizontaux caractéristiques. "
               "Troisièmement, la focalisation doit être menée jusqu'à un nombre de volts-heures "
               "suffisant : une focalisation incomplète donne des bandes floues et des positions "
               "de pI fausses."),
 ("h3", "5.4 L'isotachophorèse"),
 ("p", "L'isotachophorèse (du grec isos, égal, et tachos, vitesse) est une technique dans laquelle "
       "toutes les zones migrent, à l'équilibre, exactement à la même vitesse. Elle exige un "
       "système discontinu comportant un électrolyte meneur, de mobilité supérieure à celle de "
       "tous les analytes, et un électrolyte terminal, de mobilité inférieure à celle de tous les "
       "analytes."),
 ("p", "Le régime stationnaire est remarquable : les analytes se rangent en zones contiguës, "
       "strictement ordonnées par mobilité décroissante, sans espace ni recouvrement entre elles. "
       "Il n'y a pas de pics séparés par une ligne de base, mais un train de zones jointives. La "
       "longueur de chaque zone est proportionnelle à la quantité de l'analyte correspondant : "
       "l'isotachophorèse est donc quantitative par la longueur, non par la hauteur."),
 ("eq", "Régime stationnaire :  v = μ_L·E_L = μ_i·E_i = μ_T·E_T\n"
        "avec  μ_L > μ_1 > μ_2 > … > μ_n > μ_T\n"
        "Fonction régulatrice de Kohlrausch : la concentration de chaque zone est\n"
        "imposée par celle de l'électrolyte meneur, indépendamment de l'échantillon."),
 ("p", "Cette dernière propriété — l'ajustement automatique de la concentration à celle de l'ion "
       "meneur, décrit par la fonction régulatrice de Kohlrausch — a une conséquence pratique "
       "considérable : un échantillon dilué est automatiquement CONCENTRÉ jusqu'à la concentration "
       "imposée par le meneur. L'isotachophorèse est ainsi utilisée comme étape de préconcentration "
       "en amont d'une électrophorèse capillaire de zone, avec des facteurs de concentration de 10 "
       "à 1 000. Et, comme on l'a vu au chapitre 4, c'est exactement ce mécanisme qui opère de "
       "façon transitoire dans le gel de concentration de Laemmli."),
 ("tab", ("Tableau 5.2 — Comparaison des trois régimes électrophorétiques",
   ["Critère", "Électrophorèse de zone", "Isotachophorèse", "Focalisation isoélectrique"],
   [["Tampon", "unique et homogène", "discontinu (meneur + terminal)", "gradient de pH"],
    ["Nature du processus", "transport cinétique", "transport à vitesse commune", "équilibre"],
    ["Aspect du résultat", "zones séparées par du tampon", "zones jointives", "bandes fines focalisées"],
    ["Évolution avec le temps", "élargissement par diffusion", "état stationnaire stable", "affinement continu"],
    ["Grandeur mesurée", "mobilité ou Rf", "longueur de zone", "pI"],
    ["Quantification", "aire du pic", "longueur de la zone", "intensité de la bande"],
    ["Effet de concentration", "aucun (dilution)", "concentration automatique", "concentration au pI"],
    ["Application typique", "SDS-PAGE, agarose", "préconcentration, ions inorganiques", "protéomique, isoformes"]])),
 ("fig", "fig10_isotachophorese"),
 ("h3", "5.5 L'immunoélectrophorèse"),
 ("p", "L'immunoélectrophorèse combine la résolution d'une séparation électrophorétique avec la "
       "spécificité d'une reconnaissance antigène-anticorps. Toutes ses variantes reposent sur le "
       "même phénomène : lorsque antigène et anticorps diffusent l'un vers l'autre et se "
       "rencontrent dans des proportions proches de l'équivalence, ils forment un réseau "
       "tridimensionnel insoluble qui précipite et devient visible sous forme d'un arc ou d'un pic."),
 ("tab", ("Tableau 5.3 — Les variantes de l'immunoélectrophorèse",
   ["Technique", "Principe", "Résultat", "Application"],
   [["Immunodiffusion double (Ouchterlony)", "diffusion passive antigène/anticorps en agarose",
     "arcs de précipitation ; identité, non-identité, identité partielle",
     "comparaison qualitative d'antigènes"],
    ["Immunoélectrophorèse de Grabar-Williams", "électrophorèse puis diffusion depuis une rigole",
     "arcs elliptiques", "analyse des protéines sériques, historique"],
    ["Immunoélectrophorèse en fusée (Laurell)",
     "migration de l'antigène dans un gel contenant l'anticorps",
     "pics en fusée dont la HAUTEUR est proportionnelle à la concentration",
     "dosage quantitatif d'une protéine"],
    ["Immunoélectrophorèse croisée (2D)", "1ʳᵉ dimension classique, 2ᵈᵉ dans un gel à anticorps",
     "pics dont l'AIRE est proportionnelle à la quantité", "profil complexe, dosage multiple"],
    ["Immunofixation", "électrophorèse puis dépôt d'antisérums spécifiques",
     "bande fixée puis colorée", "typage des immunoglobulines monoclonales"],
    ["Contre-immunoélectrophorèse", "antigène et anticorps migrent l'un vers l'autre",
     "ligne de précipitation en 30 à 60 min", "diagnostic rapide, sérologie"]])),
 ("p", "La technique de Laurell mérite une mention particulière car elle est parfaitement "
       "quantitative : la hauteur du pic en fusée est linéairement proportionnelle à la "
       "concentration d'antigène déposée, sur deux décades environ. Elle a longtemps constitué la "
       "méthode de référence de dosage des protéines sériques spécifiques avant l'avènement des "
       "immunodosages néphélémétriques et ELISA. Elle reste utilisée en immunochimie végétale et "
       "dans les laboratoires disposant de peu de moyens instrumentaux."),
 ("h3", "5.6 Situation par rapport aux techniques planaires : CCM et électrochromatographie"),
 ("p", "La chromatographie sur couche mince (CCM), étudiée au module 5, partage avec "
       "l'électrophorèse en gel le caractère planaire du support et le mode d'expression des "
       "résultats par un rapport frontal Rf. Il est important de bien situer les deux techniques "
       "l'une par rapport à l'autre, car elles sont souvent confondues par les étudiants."),
 ("tab", ("Tableau 5.4 — CCM et électrophorèse planaire : comparaison",
   ["Critère", "Chromatographie sur couche mince (CCM)", "Électrophorèse en gel"],
   [["Force motrice", "capillarité de la phase mobile", "champ électrique appliqué"],
    ["Mécanisme de séparation", "partage ou adsorption entre deux phases", "différence de mobilité"],
    ["Grandeur de séparation", "polarité, affinité pour la phase stationnaire", "rapport charge/taille"],
    ["Analytes typiques", "petites molécules (< 1 000 Da)", "macromolécules chargées"],
    ["Support", "silice, alumine, cellulose, RP-18", "agarose, polyacrylamide, acétate de cellulose"],
    ["Expression du résultat", "Rf = d_soluté / d_front de solvant", "Rf = d_bande / d_front de colorant"],
    ["Durée", "20 à 45 min", "30 min à 4 h"],
    ["Espèces neutres", "séparées normalement", "non séparées (charge nulle)"],
    ["Domaine d'application", "métabolites, pigments, lipides, acides aminés", "protéines, ADN, ARN"]])),
 ("p", "Deux techniques hybrides méritent d'être connues. L'électrophorèse sur papier ou sur "
       "couche mince de cellulose, historiquement utilisée pour la séparation des acides aminés "
       "et des nucléotides, combine un support planaire de CCM et une force motrice électrique. "
       "L'électrochromatographie capillaire (CEC), plus moderne, remplit un capillaire d'une phase "
       "stationnaire chromatographique et utilise le flux électro-osmotique comme pompe : elle "
       "cumule ainsi la sélectivité chromatographique et l'efficacité électrophorétique, atteignant "
       "des efficacités de plusieurs centaines de milliers de plateaux théoriques."),
 ("p", "Une application classique combinant les deux principes est la carte peptidique "
       "bidimensionnelle (fingerprint) : un hydrolysat trypsique est séparé par électrophorèse sur "
       "plaque de cellulose dans une direction, puis par chromatographie ascendante dans la "
       "direction perpendiculaire. C'est par cette méthode que Vernon Ingram démontra en 1956 que "
       "l'hémoglobine S ne diffère de l'hémoglobine A que par un seul peptide — donc par une seule "
       "substitution d'acide aminé, le glutamate 6 remplacé par une valine. Ce fut la première "
       "démonstration qu'une maladie génétique humaine résulte d'une mutation ponctuelle."),
 ("fig", "fig06_ief_gradient_ph"),
 ("cle", "Trois techniques, trois logiques. L'électrophorèse de zone sépare par la vitesse et "
         "produit des zones qui s'écartent. L'isotachophorèse impose une vitesse commune et produit "
         "des zones jointives dont la longueur mesure la quantité. La focalisation isoélectrique "
         "annule la vitesse à une position déterminée par le pI et produit des bandes qui "
         "s'affinent. Savoir à laquelle de ces trois logiques on a affaire est la clé de "
         "l'interprétation de tout profil électrophorétique."),
 ("retenir", "La focalisation isoélectrique est la seule technique séparative dont la résolution "
             "s'améliore avec le temps, parce qu'elle repose sur un équilibre auto-correcteur et "
             "non sur un transport. C'est aussi la seule qui donne accès à une grandeur "
             "physico-chimique intrinsèque de la protéine, son pI, indépendante du support et "
             "comparable d'un laboratoire à l'autre."),
]),

# ---------------------------------------------------------------- CHAPITRE 6
(6, "Le Western blot : transfert, membranes et immunodétection", [
 ("h3", "6.1 Principe et place du Western blot"),
 ("p", "Le Western blot, ou immunoempreinte, décrit indépendamment par Towbin en 1979 et Burnette "
       "en 1981, consiste à transférer électriquement les protéines séparées sur un gel de "
       "polyacrylamide vers une membrane solide, puis à révéler une protéine cible par un "
       "anticorps spécifique. Il combine ainsi la résolution en masse molaire de la SDS-PAGE et la "
       "spécificité de la reconnaissance immunologique."),
 ("p", "Le nom provient d'un jeu de mots : Edwin Southern ayant nommé « Southern blot » sa méthode "
       "de transfert d'ADN (1975), les techniques dérivées ont reçu par plaisanterie les noms des "
       "autres points cardinaux — Northern blot pour l'ARN, Western blot pour les protéines, et "
       "Southwestern blot pour les interactions protéine-ADN."),
 ("p", "La question du transfert se pose parce qu'un gel de polyacrylamide est un très mauvais "
       "support d'immunodétection : les anticorps, macromolécules de 150 kDa, y diffusent "
       "extrêmement mal, et le gel est fragile et difficile à manipuler. Le transfert sur une "
       "membrane, où les protéines sont immobilisées en surface et directement accessibles, résout "
       "ces deux difficultés."),
 ("tab", ("Tableau 6.1 — La famille des techniques de transfert (blots)",
   ["Technique", "Analyte séparé", "Support de séparation", "Sonde de détection", "Année"],
   [["Southern blot", "ADN", "agarose", "sonde nucléique marquée", "1975"],
    ["Northern blot", "ARN", "agarose dénaturant", "sonde nucléique marquée", "1977"],
    ["Western blot", "protéines", "polyacrylamide-SDS", "anticorps", "1979"],
    ["Southwestern blot", "protéines liant l'ADN", "polyacrylamide", "sonde ADN marquée", "1980"],
    ["Far-Western blot", "protéines", "polyacrylamide", "protéine partenaire marquée", "1990"],
    ["Dot blot / slot blot", "aucun (dépôt direct)", "aucun", "anticorps ou sonde", "—"],
    ["Eastern blot", "modifications post-traductionnelles", "polyacrylamide", "lectines, réactifs chimiques", "2009"]])),
 ("h3", "6.2 Le transfert : modalités et paramètres"),
 ("p", "Le transfert repose sur le même principe électrophorétique que la séparation : les "
       "complexes SDS-protéine, chargés négativement, migrent perpendiculairement au plan du gel, "
       "vers l'anode, et rencontrent la membrane placée sur leur trajet, où ils s'adsorbent. "
       "L'empilement, appelé sandwich, doit donc être monté dans un ordre rigoureux : du côté "
       "cathodique, l'éponge, le papier Whatman, le GEL ; puis la MEMBRANE ; puis le papier "
       "Whatman, l'éponge, du côté anodique. Une inversion de la membrane et du gel est l'erreur "
       "la plus fréquente et la plus coûteuse : les protéines partent dans le tampon."),
 ("tab", ("Tableau 6.2 — Modalités de transfert : comparaison critique",
   ["Critère", "Transfert en cuve (tank, humide)", "Transfert semi-sec", "Transfert rapide (cassette)"],
   [["Tampon", "1 à 4 L de Towbin", "20 à 50 mL, papiers imbibés", "tampon propriétaire, 5 mL"],
    ["Champ appliqué", "faible (≈ 3 V·cm⁻¹)", "élevé (≈ 15 V·cm⁻¹)", "très élevé"],
    ["Durée", "1 h à 100 V, ou une nuit à 30 V", "15 à 45 min", "3 à 10 min"],
    ["Refroidissement", "indispensable (pain de glace)", "non nécessaire", "intégré"],
    ["Efficacité sur > 150 kDa", "excellente", "médiocre", "bonne"],
    ["Efficacité sur < 20 kDa", "risque de traversée de la membrane", "bonne", "bonne"],
    ["Consommation de tampon", "élevée", "faible", "très faible"],
    ["Reproductibilité", "excellente", "bonne", "excellente"],
    ["Coût par transfert", "faible", "faible", "élevé (consommables propriétaires)"],
    ["Indication", "grandes protéines, quantification", "routine, haut débit", "urgence, débit élevé"]])),
 ("p", "Le tampon de Towbin (Tris 25 mM, glycine 192 mM, méthanol 20 %, pH 8,3) est le tampon de "
       "référence. Le méthanol y remplit deux fonctions : il élimine le SDS des complexes, ce qui "
       "restaure partiellement la structure et améliore l'adsorption sur la nitrocellulose, et il "
       "prévient le gonflement du gel. Mais il ralentit aussi le transfert et peut précipiter les "
       "grandes protéines dans le gel. La règle pratique est donc : pour des protéines de plus de "
       "100 kDa, réduire le méthanol à 10 % et ajouter 0,05 à 0,1 % de SDS au tampon, ce qui "
       "facilite l'élution hors du gel ; pour des protéines de moins de 20 kDa, augmenter le "
       "méthanol à 20 % et employer une membrane de porosité 0,2 µm pour éviter la traversée."),
 ("h3", "6.3 Choix de la membrane"),
 ("tab", ("Tableau 6.3 — Nitrocellulose contre PVDF",
   ["Critère", "Nitrocellulose", "PVDF (fluorure de polyvinylidène)"],
   [["Mécanisme de fixation", "hydrophobe et électrostatique", "hydrophobe forte"],
    ["Capacité de fixation", "80 – 100 µg·cm⁻²", "150 – 200 µg·cm⁻²"],
    ["Prémouillage", "eau ou tampon directement", "méthanol 100 % OBLIGATOIRE puis tampon"],
    ["Résistance mécanique", "fragile, cassante à sec", "robuste, souple"],
    ["Fond non spécifique", "faible", "un peu plus élevé"],
    ["Réhybridation (stripping)", "1 à 2 fois maximum", "3 à 5 fois possible"],
    ["Compatibilité séquençage N-terminal", "non", "oui (Edman)"],
    ["Compatibilité ECL", "excellente", "excellente"],
    ["Compatibilité fluorescence", "moyenne (autofluorescence)", "excellente (version low-fluorescence)"],
    ["Porosité usuelle", "0,45 µm (0,2 µm pour < 20 kDa)", "0,45 µm (0,2 µm pour < 20 kDa)"],
    ["Coût", "faible", "modéré"]])),
 ("attention", "Une membrane PVDF doit IMPÉRATIVEMENT être activée par immersion 30 secondes dans "
               "le méthanol pur avant tout contact avec un tampon aqueux : le PVDF est fortement "
               "hydrophobe et l'eau ne le mouille pas. Une membrane PVDF non activée reste sèche, "
               "flotte, et aucune protéine ne s'y fixe. Elle ne doit ensuite plus jamais sécher "
               "avant la fin de la détection : une membrane PVDF séchée en cours de protocole "
               "perd sa réactivité et doit être réactivée au méthanol."),
 ("h3", "6.4 Contrôle du transfert et saturation"),
 ("p", "Avant toute immunodétection, il est indispensable de vérifier que le transfert a eu lieu, "
       "et qu'il a été uniforme sur toute la surface. Deux contrôles se pratiquent. La coloration "
       "réversible au rouge Ponceau S (0,1 % dans l'acide acétique 5 %), qui révèle en une minute "
       "l'ensemble des protéines transférées et se décolore par simple rinçage en TBS ; elle "
       "permet aussi de vérifier l'égalité de charge entre pistes et de photographier la membrane "
       "avant détection, image que les revues exigent de plus en plus. La coloration du gel "
       "résiduel au bleu de Coomassie, qui doit montrer un gel pratiquement vide si le transfert "
       "a été complet."),
 ("p", "La saturation (blocking) consiste à occuper tous les sites d'adsorption libres de la "
       "membrane par une protéine inerte, afin d'empêcher les anticorps de s'y fixer de façon non "
       "spécifique. Le choix de l'agent saturant est loin d'être indifférent."),
 ("tab", ("Tableau 6.4 — Agents de saturation",
   ["Agent saturant", "Concentration", "Avantages", "Contre-indication majeure"],
   [["Lait écrémé en poudre", "5 % (m/v) en TBS-T", "peu coûteux, très efficace",
     "contient de la phosphatase et de la biotine : PROSCRIT pour les phosphoprotéines "
     "et les systèmes streptavidine-biotine"],
    ["Sérum-albumine bovine (BSA)", "3 à 5 % (m/v)", "compatible phospho-anticorps",
     "coûteux ; certaines préparations contiennent des IgG bovines"],
    ["Sérum normal de l'espèce du 2ᵈ anticorps", "5 % (v/v)", "réduit fortement le fond",
     "coût, disponibilité"],
    ["Caséine purifiée", "0,5 à 1 %", "efficace, sans phosphatase", "coût"],
    ["Agents commerciaux sans protéine", "prêt à l'emploi", "compatible avec tous les systèmes",
     "coût élevé"],
    ["Tween 20 seul", "0,1 à 0,3 %", "simple", "saturation insuffisante seule"]])),
 ("attention", "Le lait écrémé contient de la caséine, une phosphoprotéine, ainsi que de la "
               "phosphatase alcaline endogène et de la biotine. Utiliser du lait pour saturer une "
               "membrane que l'on veut sonder avec un anticorps anti-phosphotyrosine ou "
               "anti-phosphosérine conduit à un fond massif et à une perte de signal. Pour toute "
               "détection de phosphoprotéine, la saturation se fait en BSA 5 % — sans exception. "
               "De même, le lait est incompatible avec toute détection reposant sur le couple "
               "streptavidine-biotine."),
 ("cle", "Trois règles de saturation à retenir. (1) Le lait écrémé à 5 % est l'agent par \
défaut, peu coûteux et très efficace. (2) Il est PROSCRIT pour les phosphoprotéines (caséine et \
phosphatase endogène) et pour les systèmes streptavidine-biotine (biotine du lait) : on emploie \
alors la BSA à 5 %. (3) L'agent saturant doit être le MÊME dans le tampon de saturation et dans \
les tampons de dilution des anticorps, faute de quoi une désaturation partielle se produit lors \
du changement de milieu."),
 ("h3", "6.5 L'immunodétection"),
 ("p", "La détection est indirecte dans la quasi-totalité des protocoles : un anticorps primaire "
       "reconnaît spécifiquement l'antigène, puis un anticorps secondaire, dirigé contre les "
       "immunoglobulines de l'espèce du primaire et couplé à une enzyme, se fixe sur le primaire. "
       "Cette architecture apporte une amplification, car plusieurs secondaires se fixent sur "
       "chaque primaire, et une grande souplesse, un même secondaire servant pour tous les "
       "primaires d'une même espèce."),
 ("tab", ("Tableau 6.5 — Anticorps primaires : monoclonaux et polyclonaux",
   ["Critère", "Anticorps monoclonal", "Anticorps polyclonal"],
   [["Origine", "hybridome, clone unique", "sérum d'animal immunisé"],
    ["Épitope reconnu", "un seul", "plusieurs sur le même antigène"],
    ["Spécificité", "très élevée", "bonne, mais réactions croisées possibles"],
    ["Sensibilité", "modérée (un site par molécule)", "élevée (plusieurs sites par molécule)"],
    ["Reproductibilité entre lots", "excellente", "variable d'un lot à l'autre"],
    ["Sensibilité à la dénaturation", "forte (épitope conformationnel possible)", "faible"],
    ["Emploi en Western", "excellent si l'épitope est linéaire", "très adapté (SDS dénature)"],
    ["Coût", "élevé", "modéré"],
    ["Dilution usuelle", "1/500 à 1/2 000", "1/1 000 à 1/10 000"]])),
 ("protocole", "Immunodétection en chimioluminescence (ECL). "
               "(1) Saturer la membrane 1 h à température ambiante sous agitation douce dans "
               "TBS-T (Tris 20 mM pH 7,6, NaCl 150 mM, Tween 20 0,1 %) additionné de lait 5 % ou "
               "de BSA 5 % selon la cible. "
               "(2) Incuber avec l'anticorps primaire dilué dans le tampon de saturation : 1 h à "
               "température ambiante ou, préférentiellement, une nuit à 4 °C sous agitation — "
               "l'incubation longue à froid améliore nettement le rapport signal/bruit. "
               "(3) Laver trois fois 10 min en TBS-T sous agitation vigoureuse. Ne jamais écourter "
               "les lavages : c'est la première cause de fond élevé. "
               "(4) Incuber 1 h à température ambiante avec l'anticorps secondaire couplé à la "
               "peroxydase de raifort (HRP), dilué au 1/5 000 à 1/20 000. "
               "(5) Laver quatre fois 10 min en TBS-T, puis une fois en TBS sans Tween. "
               "(6) Égoutter la membrane sans la sécher, déposer le substrat ECL (mélange "
               "extemporané luminol + peroxyde), incuber exactement 1 à 5 min selon le kit. "
               "(7) Acquérir l'image sur imageur numérique CCD en effectuant une série de temps "
               "d'exposition croissants (5 s, 15 s, 30 s, 1 min, 3 min) afin de disposer d'au "
               "moins une image non saturée exploitable quantitativement."),
 ("tab", ("Tableau 6.6 — Systèmes de révélation",
   ["Système", "Enzyme / marqueur", "Substrat", "Sensibilité", "Domaine linéaire"],
   [["ECL standard", "peroxydase (HRP)", "luminol + H₂O₂", "1 – 10 pg", "1 à 1,5 décade"],
    ["ECL haute sensibilité", "peroxydase (HRP)", "luminol amélioré", "0,05 – 0,5 pg", "1 décade"],
    ["Chromogène DAB", "peroxydase (HRP)", "diaminobenzidine", "0,5 – 1 ng", "très faible"],
    ["Chromogène BCIP/NBT", "phosphatase alcaline", "BCIP + NBT", "0,1 – 0,5 ng", "faible"],
    ["Fluorescence infrarouge", "fluorophore (IRDye)", "aucun", "10 – 50 pg", "3 à 4 décades"],
    ["Radioactivité", "¹²⁵I", "aucun", "1 – 10 pg", "3 décades"]])),
 ("p", "La détection en fluorescence infrarouge présente un avantage décisif pour la "
       "quantification : son domaine de linéarité couvre trois à quatre décades, contre une seule "
       "pour l'ECL, et elle permet le multiplexage — détection simultanée de la cible et du "
       "contrôle de charge avec deux fluorophores de longueurs d'onde distinctes, sur la même "
       "membrane et sans stripping."),
 ("h3", "6.6 Quantification et contrôles de charge"),
 ("p", "Un Western blot n'est quantitatif qu'à des conditions strictes, trop souvent négligées. "
       "Le signal doit se situer dans le domaine linéaire du système de détection, ce qui exige "
       "d'établir une courbe de charge croissante (5, 10, 20, 40 µg) et de vérifier que la réponse "
       "est proportionnelle. Aucun pixel ne doit être saturé. Le signal doit être normalisé par un "
       "contrôle de charge."),
 ("tab", ("Tableau 6.7 — Contrôles de charge : choix et limites",
   ["Contrôle", "M (kDa)", "Avantage", "Limite"],
   [["β-actine", "42", "très abondante, anticorps universels",
     "varie selon le tissu, le traitement et la confluence"],
    ["GAPDH", "36", "abondante, peu coûteuse",
     "induite par l'hypoxie, le glucose et certains cancers"],
    ["α-tubuline", "50", "stable dans de nombreux modèles", "varie au cours du cycle cellulaire"],
    ["Histone H3", "17", "contrôle de fraction nucléaire", "inadaptée aux extraits totaux"],
    ["Rubisco LSU (végétaux)", "55", "extrêmement abondante en feuille",
     "varie fortement avec l'éclairement et l'âge de la feuille"],
    ["Protéine totale (Stain-Free, Ponceau)", "—",
     "reflète la charge réelle, recommandé par les revues", "exige un imageur adapté"]])),
 ("attention", "Le contrôle de charge doit être révélé sur la MÊME membrane et à partir de la MÊME "
               "migration que la cible. Utiliser un gel parallèle est une faute méthodologique, "
               "car les deux gels n'ont ni la même efficacité de transfert ni le même dépôt réel. "
               "Par ailleurs, aucune protéine de ménage n'est universellement invariante : la "
               "tendance actuelle des revues est d'exiger une normalisation sur la protéine totale "
               "(Stain-Free ou Ponceau numérisé), plus robuste."),
 ("tab", ("Tableau 6.8 — Diagnostic des anomalies de Western blot",
   ["Anomalie", "Cause probable", "Correction"],
   [["Aucun signal", "transfert inversé, anticorps inactif, protéine absente",
     "vérifier le Ponceau, tester un contrôle positif, refaire l'aliquote d'anticorps"],
    ["Fond général intense", "saturation insuffisante, lavages écourtés, secondaire trop concentré",
     "saturer 2 h, laver 4 × 10 min, diluer le secondaire au 1/20 000"],
    ["Taches noires ponctuelles", "bulles d'air, agrégats de lait, membrane touchée aux doigts",
     "filtrer le lait, chasser les bulles au rouleau, manipuler à la pince"],
    ["Bandes multiples inattendues", "protéolyse, isoformes, épissage alternatif, réaction croisée",
     "inhibiteurs de protéases, contrôle par extinction (siRNA/KO)"],
    ["Bandes blanches au centre d'un signal", "saturation du signal ECL (effet de trou)",
     "réduire le temps d'exposition et la quantité de primaire"],
    ["Signal aux bords seulement", "sandwich mal serré, bulles au centre",
     "remonter le sandwich, passer le rouleau"],
    ["Bande à la masse attendue mais très faible", "protéine peu abondante, transfert partiel",
     "charger davantage, enrichir la fraction, ECL haute sensibilité"],
    ["Zone claire en forme de bulle", "bulle d'air pendant le transfert", "rouler soigneusement le sandwich"],
    ["Signal dans toutes les pistes y compris le blanc", "contamination de l'anticorps secondaire",
     "renouveler le secondaire, tester le secondaire seul"]])),
 ("fig", "fig07_western_blot"),
 ("retenir", "Un Western blot valide exige quatre éléments, et l'absence d'un seul suffit à "
             "invalider la conclusion : (1) un marqueur de masse préteint visible sur l'image "
             "finale ; (2) un contrôle de charge sur la même membrane ; (3) un contrôle négatif de "
             "spécificité (secondaire seul, ou mieux, échantillon invalidé pour le gène) ; (4) une "
             "image non saturée acquise en série de temps d'exposition. Le reste — la beauté de la "
             "bande — n'est que cosmétique."),
]),

# ---------------------------------------------------------------- CHAPITRE 7
(7, "2D-PAGE, électrophorèse capillaire et électrophorèse en champ pulsé", [
 ("h3", "7.1 L'électrophorèse bidimensionnelle : principe de l'orthogonalité"),
 ("p", "L'électrophorèse bidimensionnelle, introduite par Patrick O'Farrell et Joachim Klose en "
       "1975, combine deux séparations fondées sur des propriétés physiquement indépendantes : la "
       "focalisation isoélectrique, qui sépare selon le point isoélectrique, puis la SDS-PAGE, qui "
       "sépare selon la masse molaire. Ces deux propriétés ne sont pas corrélées : deux protéines "
       "de même pI ont en général des masses différentes, et réciproquement."),
 ("p", "La capacité de pics d'un système bidimensionnel orthogonal est le produit des capacités "
       "des deux dimensions, et non leur somme. Si la première dimension résout 100 positions et "
       "la seconde également 100, le système résout théoriquement 10 000 taches. En pratique, une "
       "carte 2D bien conduite révèle 1 500 à 3 000 taches sur un extrait cellulaire complexe : la "
       "corrélation résiduelle entre pI et masse et le recouvrement partiel réduisent la capacité "
       "théorique, mais le gain reste considérable."),
 ("eq", "Capacité de pics d'un système orthogonal :  n_2D = n₁ × n₂\n"
        "Première dimension  : IEF sur bandelette IPG   →  pI  (3 à 11)\n"
        "Seconde dimension   : SDS-PAGE                 →  M   (10 à 250 kDa)"),
 ("h3", "7.2 Mise en œuvre de la 2D-PAGE"),
 ("protocole", "Enchaînement complet d'une 2D-PAGE. "
               "(1) Préparer l'échantillon en tampon dénaturant compatible avec l'IEF (urée 7 M, "
               "thiourée 2 M, CHAPS 4 %, DTT 40 mM, ampholytes 0,5 %) ; dessaler impérativement. "
               "(2) Réhydrater la bandelette IPG avec l'échantillon, 12 à 16 h. "
               "(3) Focaliser selon un programme échelonné jusqu'à 20 000 à 60 000 V·h selon la "
               "longueur de la bandelette. "
               "(4) Équilibrer la bandelette : 15 min en tampon SDS-DTT (réduction), puis 15 min "
               "en tampon SDS-iodoacétamide (alkylation irréversible des cystéines). "
               "(5) Déposer la bandelette au sommet du gel de SDS-PAGE, la sceller à l'agarose "
               "0,5 % additionné de bleu de bromophénol, et migrer la seconde dimension. "
               "(6) Colorer au Coomassie colloïdal, au SYPRO Ruby ou à l'argent compatible MS. "
               "(7) Numériser à haute résolution (300 à 600 dpi, 16 bits) et analyser les images "
               "par un logiciel d'appariement de taches. "
               "(8) Exciser les taches d'intérêt, les digérer à la trypsine en gel et les "
               "identifier par spectrométrie de masse MALDI-TOF ou LC-MS/MS."),
 ("tab", ("Tableau 7.1 — Artefacts caractéristiques d'une carte 2D",
   ["Artefact", "Aspect sur la carte", "Cause", "Correction"],
   [["Traînées verticales", "queues sous les taches", "réduction/alkylation incomplète, protéines mal solubilisées",
     "équilibrer 2 × 15 min, augmenter le DTT"],
    ["Traînées horizontales", "étalement selon l'axe du pI", "focalisation incomplète, excès de sels",
     "prolonger les V·h, dessaler l'échantillon"],
    ["Chaînes régulières de taches", "série horizontale espacée régulièrement", "carbamylation par l'urée chauffée",
     "ne jamais dépasser 30 °C, urée fraîche"],
    ["Taches allongées verticalement", "en haut du gel", "protéines de haute masse mal entrées",
     "gel gradient, équilibrage prolongé"],
    ["Perte des protéines basiques", "zone pH > 9 vide", "dérive cathodique, mauvaise solubilité",
     "bandelette 6–11, méthode de la coupelle (cup loading)"],
    ["Perte des protéines membranaires", "sous-représentation", "insolubilité en tampon IEF",
     "détergents zwitterioniques ASB-14, ou approche gel-free"],
    ["Domination d'une protéine", "tache géante saturant la zone", "Rubisco dans les extraits foliaires",
     "déplétion préalable, gamme de pH étroite"]])),
 ("p", "La 2D-PAGE souffre de trois limites structurelles qu'il faut connaître : elle sous-"
       "représente les protéines membranaires hydrophobes, insolubles dans les tampons d'IEF ; "
       "elle échoue sur les protéines très basiques (pI > 10) et très grandes (> 250 kDa) ; et sa "
       "gamme dynamique est limitée à trois ou quatre décades, alors que l'abondance des protéines "
       "d'une cellule s'étend sur sept décades. Ces limites expliquent que la protéomique "
       "quantitative moderne lui préfère largement les approches sans gel (shotgun LC-MS/MS). La "
       "2D-PAGE conserve néanmoins un domaine où elle demeure irremplaçable : la visualisation "
       "directe des isoformes et des variants post-traductionnels, qui apparaissent sous forme de "
       "chapelets horizontaux de taches de même masse et de pI décalés."),
 ("fig", "fig08_2d_page"),
 ("cle", "La 2D-PAGE n'est pas la juxtaposition de deux techniques mais leur produit. \
Sa puissance vient de l'ORTHOGONALITÉ des deux dimensions : le pI et la masse molaire sont des \
propriétés physiquement indépendantes, de sorte que les capacités de pics se multiplient au lieu \
de s'additionner. Toute perte d'orthogonalité — deux dimensions séparant selon la même propriété \
— ferait retomber la capacité au niveau d'une dimension unique."),
 ("h3", "7.3 L'électrophorèse capillaire : principe"),
 ("p", "L'électrophorèse capillaire (CE) se pratique dans un tube de silice fondue de 25 à 100 µm "
       "de diamètre interne et de 30 à 100 cm de longueur, revêtu extérieurement de polyimide pour "
       "la résistance mécanique. Ce diamètre minuscule change tout : le rapport surface/volume est "
       "considérable, l'évacuation de la chaleur est excellente, et il devient possible d'appliquer "
       "des champs de 200 à 600 V·cm⁻¹, soit vingt à cent fois plus qu'en gel, sans échauffement "
       "notable. Il en résulte des séparations très rapides (2 à 30 min) et des efficacités "
       "atteignant plusieurs centaines de milliers de plateaux théoriques."),
 ("p", "Le flux électro-osmotique joue en CE un rôle central. La paroi de silice porte, au-dessus "
       "de pH 3, des groupements silanolate ionisés qui attirent une couche de cations. Sous "
       "l'action du champ, cette couche migre vers la cathode et entraîne l'ensemble du liquide "
       "par viscosité. Le profil d'écoulement qui en résulte est plat — et non parabolique comme "
       "en écoulement sous pression — ce qui explique la très faible dispersion et donc "
       "l'efficacité exceptionnelle."),
 ("eq", "Efficacité en électrophorèse capillaire :\n"
        "N = μ_app · V / (2 · D)     avec D coefficient de diffusion du soluté\n"
        "Vitesse apparente :  v_app = (μ_ep + μ_eof) · E\n"
        "Temps de migration :  t_m = L_eff · L_tot / [(μ_ep + μ_eof) · V]"),
 ("p", "Le flux électro-osmotique étant généralement plus intense que la mobilité "
       "électrophorétique des solutés, tous les analytes sont entraînés vers la cathode, quel que "
       "soit le signe de leur charge. L'ordre de sortie est donc : cations en premier (leur "
       "mobilité s'ajoute au FEO), puis espèces neutres (entraînées par le seul FEO, toutes "
       "ensemble et donc non séparées), puis anions (dont la mobilité s'oppose au FEO). Une "
       "injection unique permet donc d'analyser les trois familles."),
 ("tab", ("Tableau 7.2 — Modes de l'électrophorèse capillaire",
   ["Mode", "Sigle", "Principe", "Application typique"],
   [["Électrophorèse capillaire de zone", "CZE", "mobilité en solution libre",
     "ions inorganiques, acides organiques, peptides"],
    ["Électrophorèse capillaire sur gel", "CGE", "tamisage par un polymère (linéaire, non réticulé)",
     "séquençage d'ADN, fragments, contrôle de biomédicaments"],
    ["Chromatographie électrocinétique micellaire", "MEKC", "partage avec des micelles de SDS",
     "molécules neutres, médicaments"],
    ["Focalisation isoélectrique capillaire", "cIEF", "gradient de pH dans le capillaire",
     "détermination du pI, isoformes d'anticorps"],
    ["Isotachophorèse capillaire", "cITP", "électrolytes meneur et terminal",
     "préconcentration en ligne"],
    ["Électrochromatographie capillaire", "CEC", "phase stationnaire + FEO comme pompe",
     "sélectivité chromatographique et haute efficacité"]])),
 ("p", "L'électrophorèse capillaire sur gel (CGE) constitue l'application la plus lourde de "
       "conséquences de toute l'histoire de la technique : c'est elle qui, en capillaires "
       "multiplexés de 96 voies remplis d'un polymère linéaire, a permis le séquençage du génome "
       "humain par la méthode de Sanger. Aujourd'hui encore, la CGE-SDS remplace progressivement "
       "la SDS-PAGE dans le contrôle qualité des anticorps thérapeutiques, car elle est "
       "automatisable, quantitative sur trois décades et bien plus reproductible qu'un gel."),
 ("tab", ("Tableau 7.3 — Électrophorèse capillaire contre électrophorèse en gel",
   ["Critère", "Électrophorèse en gel", "Électrophorèse capillaire"],
   [["Champ appliqué", "5 – 20 V·cm⁻¹", "200 – 600 V·cm⁻¹"],
    ["Évacuation de la chaleur", "difficile (gel épais)", "excellente (rapport S/V élevé)"],
    ["Durée d'analyse", "30 min à 4 h", "2 à 30 min"],
    ["Efficacité (plateaux)", "10³ à 10⁴", "10⁵ à 10⁶"],
    ["Volume injecté", "5 – 50 µL", "1 – 50 nL"],
    ["Détection", "coloration après migration", "en ligne : UV, LIF, MS, conductimétrie"],
    ["Quantification", "densitométrie, 1 à 2 décades", "aire du pic, 3 à 4 décades"],
    ["Automatisation", "faible", "totale (passeur, 96 échantillons)"],
    ["Analyse en parallèle", "10 à 20 pistes simultanées", "1 à 96 capillaires selon l'appareil"],
    ["Caractère préparatif", "possible (excision de bande)", "quasi impossible (quantités nanomolaires)"],
    ["Coût d'investissement", "1 à 5 k€", "40 à 120 k€"]])),
 ("h3", "7.4 L'électrophorèse en champ pulsé (PFGE)"),
 ("p", "Au-delà d'environ 20 à 50 kb, l'ADN entre en régime de reptation orientée : la molécule "
       "s'aligne complètement sur le champ, progresse comme une aiguille dans le réseau et sa "
       "mobilité cesse de dépendre de sa longueur. Toutes les grandes molécules migrent à la même "
       "vitesse et forment une bande unique dite de compression. C'est la limite fondamentale de "
       "l'électrophorèse en champ constant."),
 ("p", "David Schwartz et Charles Cantor lèvent cet obstacle en 1984 en introduisant "
       "l'électrophorèse en champ pulsé (PFGE, pulsed-field gel electrophoresis). Le principe est "
       "d'alterner périodiquement la direction du champ électrique. À chaque changement "
       "d'orientation, la molécule doit se réorienter avant de pouvoir progresser à nouveau, et le "
       "temps de réorientation croît fortement avec la longueur. Les petites molécules se "
       "réorientent presque instantanément et perdent peu de temps ; les grandes perdent une "
       "fraction importante de chaque cycle. La séparation par la taille est ainsi restaurée."),
 ("eq", "Temps de réorientation :  t_r ∝ L^α   avec α ≈ 1,5 à 2\n"
        "Règle empirique : le temps de pulsation doit être du même ordre de grandeur\n"
        "que le temps de réorientation des molécules que l'on veut résoudre.\n"
        "Exemple : 5 à 15 s pour 50–500 kb ; 60 à 120 s pour 1–5 Mb."),
 ("tab", ("Tableau 7.4 — Géométries de champ pulsé",
   ["Système", "Configuration", "Angle de réorientation", "Qualité des pistes"],
   [["OFAGE", "champs orthogonaux alternés", "variable selon la position", "pistes courbes, obsolète"],
    ["FIGE", "inversion du champ à 180°", "180°", "pistes droites, résolution limitée"],
    ["CHEF", "hexagone de 24 électrodes (contour-clamped homogeneous electric field)",
     "120° (ajustable 90–150°)", "pistes parfaitement droites — standard actuel"],
    ["TAFE / RGE", "champs transversaux ou rotation du gel", "variable", "usage spécialisé"]])),
 ("p", "La PFGE exige une préparation particulière de l'échantillon : un ADN de plusieurs "
       "mégabases est fragmenté par le simple cisaillement hydrodynamique lors du pipetage. On "
       "inclut donc les cellules intactes dans des blocs (plugs) d'agarose bas point de fusion, "
       "puis on y réalise in situ la lyse, la digestion des protéines par la protéinase K et la "
       "digestion par une enzyme de restriction à sites rares (NotI, SfiI, XbaI). Le bloc est "
       "ensuite déposé directement dans le puits. Une migration typique dure 20 à 48 h."),
 ("tab", ("Tableau 7.5 — Applications de la PFGE",
   ["Application", "Domaine de taille", "Enzyme typique", "Durée", "Intérêt"],
   [["Caryotype de levure", "200 kb – 2,2 Mb", "aucune (chromosomes entiers)", "24 h",
     "identification d'espèces, contrôle de souche"],
    ["Typage épidémiologique bactérien", "20 – 700 kb", "XbaI, SmaI, NotI", "20 – 24 h",
     "référence historique pour Salmonella, Listeria, E. coli"],
    ["Cartographie physique de génome", "100 kb – 5 Mb", "NotI, SfiI", "36 – 48 h",
     "assemblage de génomes"],
    ["Contrôle d'intégrité d'ADN génomique", "> 50 kb", "aucune", "16 h",
     "qualification d'ADN pour séquençage de longs fragments"],
    ["Détection des cassures double brin", "0,2 – 5 Mb", "aucune", "24 h",
     "radiobiologie, génotoxicologie"]])),
 ("p", "Il faut noter que la PFGE, longtemps considérée comme l'étalon-or du typage bactérien, "
       "est aujourd'hui progressivement remplacée par le séquençage de génome entier (WGS), plus "
       "discriminant, plus rapide et interopérable entre laboratoires. Elle conserve toutefois sa "
       "place pour le contrôle d'intégrité des ADN de très haute masse, notamment en amont des "
       "technologies de séquençage à longues lectures."),
 ("fig", "fig09_capillaire_pfge"),
 ("attention", "En électrophorèse capillaire, l'échantillon injecté représente 1 à \
50 nL, soit un millionième du volume déposé dans un puits de gel. Toute poussière, toute bulle et \
toute microparticule bouche irrémédiablement le capillaire. L'échantillon doit être centrifugé \
10 min à 15 000 g ou filtré à 0,22 µm avant injection, et les flacons doivent être exempts de \
fibres. Un capillaire bouché est le plus souvent définitivement perdu."),
 ("retenir", "Les trois techniques de ce chapitre repoussent chacune une limite de "
             "l'électrophorèse classique : la 2D-PAGE lève la limite de capacité de pics en "
             "combinant deux dimensions orthogonales ; l'électrophorèse capillaire lève la limite "
             "thermique en réduisant les dimensions transversales ; la PFGE lève la limite de "
             "taille en alternant la direction du champ. Dans les trois cas, la solution vient "
             "d'une compréhension fine de la physique du phénomène limitant."),
]),

# ---------------------------------------------------------------- CHAPITRE 8
(8, "Stratégie analytique : arbre décisionnel, comparaison critique et perspectives", [
 ("h3", "8.1 Poser correctement le problème avant de choisir la technique"),
 ("p", "Le choix d'une technique électrophorétique ne s'improvise pas et ne se déduit pas de "
       "l'habitude du laboratoire. Il procède d'une analyse méthodique de la question posée. Sept "
       "questions doivent recevoir une réponse explicite avant toute manipulation."),
 ("num", ["Quelle est la nature chimique de l'analyte ? Acide nucléique, protéine, peptide, "
          "complexe, petite molécule chargée ? La réponse détermine immédiatement la famille de "
          "supports envisageables.",
          "Quelle est sa taille attendue, et quelle est l'étendue de la gamme à couvrir ? Un "
          "fragment de 200 pb et un chromosome de 2 Mb n'appellent pas la même technique.",
          "Quelle propriété veut-on mesurer : la taille, la charge, le point isoélectrique, "
          "l'identité, la quantité, l'activité enzymatique, ou l'intégrité ?",
          "L'analyte doit-il rester natif et fonctionnel, ou peut-il être dénaturé ? Cette "
          "question tranche entre PAGE native et SDS-PAGE, et conditionne toute la préparation.",
          "La finalité est-elle analytique ou préparative ? Faut-il récupérer l'analyte après "
          "migration ?",
          "Quelle sensibilité est requise ? Le nanogramme suffit-il, ou faut-il descendre au "
          "picogramme, ce qui impose l'immunodétection ou la fluorescence ?",
          "Quelles sont les contraintes de débit, de coût et d'équipement disponible ? Une carte "
          "2D-PAGE mobilise deux jours de travail ; un gel d'agarose, une heure."]),
 ("fig", "fig11_arbre_decisionnel"),
 ("h3", "8.2 L'arbre décisionnel : de l'analyte à la technique"),
 ("tab", ("Tableau 8.1 — Arbre décisionnel synthétique",
   ["Analyte et question posée", "Technique recommandée", "Support et conditions", "Révélation"],
   [["ADN, fragments 0,1 – 20 kb, taille", "agarose horizontale", "0,7 à 2 % en TAE ou TBE",
     "GelRed, SYBR Safe"],
    ["ADN, fragments 5 – 1 000 pb, haute résolution", "PAGE native", "polyacrylamide 6 à 12 % en TBE",
     "SYBR Gold, nitrate d'argent"],
    ["ADN, 50 kb – 5 Mb", "PFGE en configuration CHEF", "agarose 1 %, blocs, pulses 5–120 s",
     "GelRed après migration"],
    ["ARN totaux, intégrité", "agarose dénaturant", "1,2 % agarose-formaldéhyde, MOPS pH 7",
     "GelRed ou bleu de méthylène"],
    ["ARN, oligonucléotides < 500 nt", "urée-PAGE dénaturante", "polyacrylamide 6 à 20 %, urée 7 M",
     "SYBR Gold"],
    ["Protéines, masse molaire", "SDS-PAGE Laemmli", "polyacrylamide 8 à 15 %, Tris-glycine",
     "Coomassie, argent, Stain-Free"],
    ["Peptides < 20 kDa", "Tris-tricine SDS-PAGE", "polyacrylamide 16,5 %", "Coomassie colloïdal"],
    ["Protéines, identification spécifique", "SDS-PAGE puis Western blot", "PVDF ou nitrocellulose",
     "ECL ou fluorescence IR"],
    ["Protéines, point isoélectrique", "IEF sur bandelette IPG", "gradient 3–10 ou zoom",
     "Coomassie colloïdal"],
    ["Protéines, isoformes et carte globale", "2D-PAGE (IEF puis SDS-PAGE)", "IPG puis gel 12 %",
     "SYPRO Ruby, argent compatible MS"],
    ["Complexes protéiques natifs", "Blue-Native PAGE", "gradient 4–16 %, BisTris pH 7",
     "Coomassie G, activité en gel"],
    ["Activité enzymatique", "zymogramme", "substrat copolymérisé dans le gel",
     "coloration négative ou d'activité"],
    ["Interaction protéine-ADN", "gel-retard EMSA", "PAGE native 5 % en TBE 0,5×, 4 °C",
     "marquage fluorescent ou radioactif"],
    ["Analyse rapide, automatisée, quantitative", "électrophorèse capillaire (CGE-SDS)",
     "capillaire 50 µm, polymère linéaire", "UV 214 nm ou LIF"],
    ["Petits ions et acides organiques", "CZE", "capillaire nu, tampon borate", "UV indirect, conductimétrie"]])),
 ("h3", "8.3 Préparation de l'échantillon : l'étape la plus déterminante"),
 ("p", "L'expérience montre que la grande majorité des échecs en électrophorèse ne provient pas de "
       "la migration elle-même mais de la préparation de l'échantillon. Cinq points méritent une "
       "attention particulière."),
 ("tab", ("Tableau 8.2 — Préparation de l'échantillon : points critiques",
   ["Point critique", "Risque encouru", "Bonne pratique"],
   [["Concentration en sels", "courant excessif, bandes déformées, brûlure en IEF",
     "dessaler par précipitation TCA-acétone ou colonne ; < 10 mM en IEF"],
    ["Protéolyse", "bandes multiples, perte de la cible",
     "travailler dans la glace, cocktail d'inhibiteurs, PMSF 1 mM extemporané"],
    ["Activité nucléasique", "dégradation de l'ARN, traînée sur gel",
     "matériel dédié, eau sans nucléase, gants changés fréquemment"],
    ["Charge protéique excessive", "traînée verticale, saturation, distorsion",
     "doser systématiquement, charger 10 à 30 µg par piste en mini-gel"],
    ["Viscosité (ADN génomique libéré)", "dépôt impossible, échantillon filant",
     "sonication brève, ou traitement à la benzonase"],
    ["Insolubilité (protéines membranaires)", "agrégation, blocage dans le puits",
     "détergents zwitterioniques, chauffage à 37 °C au lieu de 95 °C"],
    ["Composés phénoliques (végétaux)", "brunissement, traînées, adduits covalents",
     "PVPP 2 %, ascorbate, TCA-acétone à froid"]])),
 ("h3", "8.4 Comparaison critique des techniques du module"),
 ("tab", ("Tableau 8.3 — Synthèse comparative critique",
   ["Technique", "Résolution", "Sensibilité", "Durée", "Avantage décisif", "Limite majeure"],
   [["Agarose (ADN)", "2 – 5 % en taille", "1 – 10 ng", "30 min – 2 h",
     "simplicité, coût, récupération aisée", "résolution médiocre < 200 pb"],
    ["PAGE native (ADN)", "1 pb sur 100", "0,1 – 1 ng", "1 – 3 h", "très haute résolution",
     "gamme de taille étroite"],
    ["SDS-PAGE", "1 – 5 kDa", "10 – 100 ng", "1 – 3 h", "standard universel, peu coûteux",
     "masse apparente seulement, faible débit"],
    ["Western blot", "identique à la SDS-PAGE", "1 – 10 pg", "2 jours",
     "spécificité immunologique, très sensible", "semi-quantitatif, dépend de l'anticorps"],
    ["IEF", "0,01 unité de pI", "10 – 50 ng", "4 – 20 h", "grandeur intrinsèque (pI)",
     "sensible aux sels, mise en œuvre exigeante"],
    ["2D-PAGE", "1 500 – 3 000 taches", "1 – 10 ng", "2 – 3 jours",
     "visualisation directe des isoformes", "biais membranaires, faible reproductibilité"],
    ["Électrophorèse capillaire", "10⁵ – 10⁶ plateaux", "10⁻¹⁵ – 10⁻¹⁸ mol", "2 – 30 min",
     "rapidité, automatisation, quantification", "investissement, non préparative"],
    ["PFGE", "50 kb sur 1 Mb", "10 – 50 ng", "20 – 48 h", "seule technique au-delà de 50 kb",
     "durée, complexité de préparation"],
    ["Immunoélectrophorèse", "faible", "1 – 10 µg", "2 – 24 h", "spécificité, quantification (Laurell)",
     "sensibilité faible, consommation d'antisérum"]])),
 ("fig", "fig12_synthese_comparative"),
 ("h3", "8.5 Assurance qualité et validation d'une méthode électrophorétique"),
 ("p", "Une analyse électrophorétique conduite dans un cadre réglementé — contrôle qualité "
       "pharmaceutique, expertise judiciaire, diagnostic — doit satisfaire des exigences de "
       "validation analogues à celles de l'ICH Q2(R1) étudiées au module 5, adaptées au caractère "
       "semi-quantitatif de la technique."),
 ("tab", ("Tableau 8.4 — Critères de validation d'une méthode électrophorétique",
   ["Critère", "Vérification pratique", "Acceptabilité usuelle"],
   [["Spécificité", "témoin négatif, extinction du gène, peptide compétiteur",
     "bande unique à la masse attendue"],
    ["Linéarité", "gamme de charge croissante (5 à 40 µg)", "r² ≥ 0,98 sur au moins une décade"],
    ["Limite de détection", "dilution en série jusqu'à extinction", "S/B ≥ 3"],
    ["Limite de quantification", "dilution en série", "S/B ≥ 10, CV ≤ 20 %"],
    ["Répétabilité intra-gel", "triplicats sur le même gel", "CV ≤ 10 %"],
    ["Fidélité intermédiaire", "3 gels, 3 jours, 2 opérateurs", "CV ≤ 20 %"],
    ["Justesse", "ajouts dosés d'antigène recombinant", "recouvrement 80 – 120 %"],
    ["Robustesse", "variation du %T, du temps de transfert, du lot d'anticorps",
     "signal maintenu dans ± 15 %"],
    ["Conformité du système", "marqueur de masse, contrôle de charge, témoin positif",
     "présents sur chaque gel"]])),
 ("h3", "8.6 Perspectives et évolutions techniques"),
 ("puces", ["Microsystèmes et laboratoires sur puce (lab-on-a-chip). Les puces microfluidiques "
            "commerciales réalisent en 30 minutes, sur 1 µL d'échantillon, l'équivalent d'un gel "
            "d'agarose ou d'une SDS-PAGE, avec une quantification automatique et un rapport "
            "d'intégrité (RIN pour l'ARN) calculé algorithmiquement. Elles ont remplacé le gel "
            "d'agarose pour le contrôle qualité en amont du séquençage.",
            "Western blot capillaire automatisé (Simple Western). La séparation, le transfert, "
            "l'immunodétection et la quantification se déroulent dans un capillaire, sans "
            "intervention humaine, avec une gamme dynamique de trois décades et une reproductibilité "
            "inaccessible au blot manuel.",
            "Électrophorèse capillaire couplée à la spectrométrie de masse (CE-MS). Le couplage par "
            "interface sans jonction (sheathless) atteint des sensibilités de l'ordre de "
            "l'attomole et s'impose progressivement en protéomique des échantillons limités "
            "(cellule unique, biopsie).",
            "Séquençage par nanopore. Bien que ce ne soit pas une électrophorèse au sens classique, "
            "le principe repose sur l'électromigration d'un brin d'ADN à travers un pore protéique "
            "sous champ électrique, la lecture se faisant sur les variations du courant ionique. "
            "C'est l'aboutissement conceptuel de l'électromigration en canal unique.",
            "Protéomique sans gel (shotgun). La digestion trypsique suivie de LC-MS/MS identifie "
            "aujourd'hui plus de 10 000 protéines en une expérience, contre 2 000 taches pour une "
            "carte 2D. La 2D-PAGE se replie sur la caractérisation ciblée des isoformes.",
            "Chimie plus sûre. Les gels précoulés en cassette réduisent l'exposition à "
            "l'acrylamide ; les intercalants non mutagènes remplacent le bromure d'éthidium ; les "
            "transilluminateurs à lumière bleue suppriment l'exposition aux UV. Cette évolution "
            "est nette et doit être adoptée dans l'enseignement.",
            "Électrophorèse préparative en flux continu et électroélution automatisée, qui "
            "réintroduisent une dimension préparative que la miniaturisation avait fait perdre."]),
 ("cle", "Malgré cinquante ans d'existence et la concurrence des techniques sans gel, "
         "l'électrophorèse reste la technique la plus pratiquée au monde en biologie moléculaire. "
         "La raison en est simple : aucune autre méthode n'offre un rapport information/coût "
         "comparable. Un gel d'agarose coûte quelques dizaines de centimes et répond en une heure "
         "à la question « mon amplicon a-t-il la bonne taille ? ». Aucune technologie ne l'a "
         "remplacée sur ce terrain."),
 ("h3", "8.7 Conclusion du module"),
 ("p", "Toute analyse électrophorétique se ramène à cinq décisions successives, dont aucune n'est "
       "réversible une fois la migration lancée : (1) identifier la propriété physique qui "
       "distingue les espèces à séparer — charge, taille, pI ou combinaison ; (2) choisir le "
       "support et sa porosité en conséquence ; (3) fixer le tampon et son pH, qui déterminent "
       "l'état de charge des analytes ; (4) définir le régime électrique compatible avec "
       "l'évacuation de la chaleur ; (5) choisir un mode de révélation dont la sensibilité et la "
       "linéarité correspondent à l'usage prévu du résultat."),
 ("retenir", "Une bande sur un gel n'est jamais une preuve d'identité : c'est une observation de "
             "mobilité. Elle établit qu'une espèce présente une certaine mobilité dans un système "
             "donné — rien de plus. L'identité se démontre par un moyen orthogonal : "
             "immunodétection, séquençage, spectrométrie de masse, digestion enzymatique "
             "diagnostique. Le biochimiste compétent n'est pas celui qui obtient les plus belles "
             "bandes, mais celui qui sait exactement ce que sa bande prouve — et ce qu'elle ne "
             "prouve pas."),
]),
]

# =============================================================================
# TD — PARTIE A : 10 questions de synthese avec corrige
# =============================================================================
TD_SYNTHESE = [
 ("À partir de la relation v = qE/(6πηr), démontrer qu'il est impossible de séparer les fragments "
  "d'ADN double brin en solution libre, et expliquer par quel mécanisme le gel d'agarose rend cette "
  "séparation possible. Chiffrer le raisonnement.",
  "La démonstration se conduit en trois temps. Premier temps : établir l'invariance du rapport "
  "charge/masse de l'ADN. Le squelette phosphodiester porte exactement un groupement phosphate par "
  "nucléotide, dont le premier pKa vaut environ 1 : à pH 8,3, tous les phosphates sont déprotonés et "
  "portent une charge élémentaire négative. La masse moyenne d'un nucléotide dans un duplex vaut "
  "environ 330 g·mol⁻¹, soit 660 g·mol⁻¹ par paire de bases pour deux charges. Un fragment de N "
  "paires de bases porte donc une charge q = 2N·e et présente une masse M = 660·N g·mol⁻¹. Le "
  "rapport q/M vaut 2e/660, soit une constante rigoureusement indépendante de N. Deuxième temps : en "
  "déduire l'invariance de la mobilité. Le coefficient de friction d'une pelote statistique varie "
  "comme le rayon de giration, lui-même proportionnel à N^ν avec ν ≈ 0,6 en bon solvant. La charge "
  "croît comme N. Le rapport q/f croît donc comme N^(1−0,6) = N^0,4, ce qui laisserait prévoir une "
  "légère dépendance ; mais l'effet de l'écrantage électrostatique par les contre-ions condensés "
  "(condensation de Manning) réduit la charge effective dans la même proportion que la friction "
  "augmente, et la mobilité en solution libre devient effectivement indépendante de la longueur "
  "au-delà d'environ 400 pb. La mesure expérimentale confirme μ ≈ 3,0 × 10⁻⁸ m²·V⁻¹·s⁻¹ pour tous "
  "les fragments de 400 pb à plusieurs mégabases. Conclusion : en solution libre, un fragment de "
  "100 pb et un fragment de 10 000 pb migrent à la même vitesse et ne se séparent jamais. Troisième "
  "temps : le rôle du gel. Le réseau d'agarose introduit une contrainte stérique qui dépend de la "
  "taille. Selon le rapport entre le rayon de la molécule et celui des pores, trois régimes se "
  "succèdent. En régime d'Ogston, la molécule reste globulaire et le retard obéit à la relation de "
  "Ferguson log μ = log μ₀ − K_R·T, où le coefficient de retard K_R croît comme le carré du rayon. "
  "En régime de reptation, la molécule se déforme en serpent progressant dans un tube virtuel et la "
  "mobilité devient inversement proportionnelle à la longueur : μ ∝ 1/N. C'est ce régime qui produit "
  "la relation empirique log M = a − b·d exploitée pour dimensionner les fragments. Au-delà de "
  "20 à 50 kb, un troisième régime apparaît, celui de la reptation orientée avec étirement : la "
  "molécule s'aligne complètement sur le champ et sa mobilité redevient indépendante de N ; la "
  "séparation cesse, d'où la nécessité de la PFGE. Conclusion générale : l'électrophorèse de l'ADN "
  "n'est pas une électrophorèse au sens strict, c'est une chromatographie d'exclusion à force "
  "motrice électrique. Le champ ne fait qu'imposer le mouvement ; c'est le gel qui discrimine."),

 ("Expliquer en détail le mécanisme de l'effet d'empilement dans le système discontinu de Laemmli. "
  "Quantifier le gain de résolution obtenu et indiquer ce qui met fin à l'empilement.",
  "Le système de Laemmli est discontinu à trois égards : discontinuité de porosité (4–5 % contre "
  "8–15 %), discontinuité de pH (6,8 contre 8,8) et discontinuité ionique (chlorure dans le gel, "
  "glycine dans la cuve). C'est la conjonction de ces trois discontinuités qui produit "
  "l'empilement. Le mécanisme repose sur le comportement acido-basique de la glycine, dont le pKa de "
  "la fonction amine vaut 9,6. Dans le tampon de cuve à pH 8,3, une fraction notable de la glycine "
  "est anionique ; en pénétrant dans le gel de concentration à pH 6,8, très inférieur à 9,6, elle "
  "bascule en forme zwitterionique de charge nette pratiquement nulle. Sa mobilité effective "
  "s'effondre : elle devient l'ion traînant. L'ion chlorure, totalement dissocié et de mobilité "
  "élevée à tout pH, est l'ion meneur. Les complexes SDS-protéine ont une mobilité intermédiaire et "
  "se trouvent pris entre les deux. Il s'établit alors un régime transitoire d'isotachophorèse. La "
  "conservation du courant impose à toutes les zones de migrer à la même vitesse : v = μ_L·E_L = "
  "μ_p·E_p = μ_T·E_T. Comme μ_L > μ_p > μ_T, il vient nécessairement E_L < E_p < E_T. Le champ "
  "s'auto-organise en un gradient croissant de l'avant vers l'arrière. Ce gradient est "
  "auto-correcteur : une protéine qui prend du retard entre dans la zone de champ intense et est "
  "accélérée ; une protéine qui prend de l'avance entre dans la zone de champ faible et est "
  "ralentie. Toutes convergent vers un disque de quelques dizaines de micromètres. Quantification du "
  "gain : un dépôt de 20 µL dans un puits de 5 mm de large et 1 mm d'épaisseur occupe une hauteur "
  "initiale d'environ 4 mm. Sans empilement, chaque protéine entrerait dans le gel de résolution "
  "sur une hauteur de 4 mm et donnerait une bande finale d'au moins cette largeur. Avec empilement, "
  "elle entre sur une hauteur d'environ 0,05 à 0,1 mm et donne une bande finale de 0,3 à 0,5 mm "
  "après élargissement diffusif. Le gain est donc d'un facteur 10 à 20 sur la largeur des bandes, "
  "donc d'un facteur comparable sur la résolution. C'est un gain considérable obtenu sans aucun "
  "matériel supplémentaire, par la seule chimie du système — d'où le succès universel de la méthode. "
  "Fin de l'empilement : deux événements simultanés y mettent un terme à l'entrée du gel de "
  "résolution. D'une part, le pH passe à 8,8 ; la glycine, proche de son pKa de 9,6, se déprotone "
  "en proportion notable, sa mobilité augmente brutalement, elle dépasse les protéines et cesse de "
  "les contraindre par l'arrière. D'autre part, la chute de la taille des pores freine les protéines "
  "d'autant plus qu'elles sont grosses. Le tamisage relaie l'isotachophorèse : la séparation par la "
  "masse commence. Le système est donc élégant en ceci qu'un unique changement de pH commute d'un "
  "régime de concentration à un régime de séparation."),

 ("Un étudiant obtient un gel d'agarose sur lequel toutes les bandes sont incurvées en arc, plus "
  "avancées au centre du gel qu'aux extrémités. Diagnostiquer et proposer une démarche corrective "
  "complète et hiérarchisée.",
  "Diagnostic. Ce profil caractéristique est appelé « sourire » (smiling). Il traduit un gradient "
  "thermique transversal dans le gel. La chaleur est produite en volume par effet Joule "
  "(P = R·I²) et évacuée par les faces ; le centre du gel, plus éloigné des surfaces d'échange, "
  "atteint une température supérieure à celle des bords. Or la viscosité de l'eau diminue d'environ "
  "2,5 % par degré au voisinage de 25 °C et la mobilité est inversement proportionnelle à la "
  "viscosité : un écart de 8 °C entre le centre et les bords produit donc un écart de mobilité "
  "d'environ 20 %, largement suffisant pour incurver visiblement le front. La conséquence pratique "
  "est grave : les Rf mesurés dans les pistes centrales et dans les pistes latérales ne sont pas "
  "comparables, de sorte que l'interpolation d'une taille inconnue sur un marqueur déposé en piste "
  "latérale est faussée. Démarche corrective hiérarchisée. Premièrement, réduire le champ "
  "électrique, qui est la cause première. La puissance dissipée varie comme le carré de la tension "
  "à résistance constante : passer de 10 à 5 V·cm⁻¹ divise la puissance par quatre. Sur un gel de "
  "10 cm entre électrodes, cela signifie 50 V au lieu de 100 V, au prix d'un doublement de la durée. "
  "Deuxièmement, réduire la conductivité du tampon : utiliser du TBE 0,5× au lieu de 1×, ou du TAE "
  "1× dont la conductivité est intrinsèquement plus faible. À tension égale, l'intensité diminue et "
  "la puissance avec elle. Troisièmement, améliorer l'évacuation thermique : couler un gel plus mince "
  "(5 mm au lieu de 8 mm), augmenter le volume de tampon dans la cuve, migrer en chambre froide à "
  "4 °C, ou recirculer le tampon à la pompe péristaltique. Quatrièmement, vérifier que le gel a été "
  "coulé sur un plan parfaitement horizontal — un gel d'épaisseur non uniforme présente une "
  "résistance non uniforme et produit le même effet. Cinquièmement, mesure de bon sens souvent "
  "oubliée : déposer le marqueur de taille dans DEUX puits, l'un à gauche et l'autre à droite du "
  "gel, ce qui permet de détecter immédiatement toute distorsion et, le cas échéant, d'interpoler "
  "chaque échantillon sur le marqueur le plus proche. Enfin, si le sourire persiste malgré ces "
  "mesures, suspecter un défaut d'appareil : électrodes de platine partiellement rompues ou "
  "oxydées, produisant un champ non uniforme. Vérifier la continuité au multimètre."),

 ("Comparer les tampons TAE et TBE. Pour chacune des trois situations suivantes, indiquer le tampon "
  "à retenir et justifier : (a) migration préparative de 3 h d'un fragment de 15 kb destiné à un "
  "clonage ; (b) analyse rapide d'amplicons de 150 à 400 pb ; (c) gel de polyacrylamide natif pour "
  "un gel-retard.",
  "Comparaison générale. Les deux tampons ont le même pH nominal (8,3) et contiennent Tris et EDTA ; "
  "ils diffèrent par l'anion. Le TAE (Tris-acétate-EDTA) contient de l'acétate, base faible dont le "
  "pKa de 4,75 est très éloigné du pH de travail : le pouvoir tampon est donc faible et le tampon "
  "s'épuise en environ deux heures de migration, avec acidification anodique et alcalinisation "
  "cathodique. En contrepartie, sa conductivité est faible, ce qui limite l'effet Joule, et la "
  "mobilité de l'ADN y est supérieure d'environ 10 %. Le TBE (Tris-borate-EDTA) contient du borate, "
  "dont le pKa de 9,24 est proche du pH de travail : le pouvoir tampon est élevé et la migration "
  "peut durer six heures ou plus sans recirculation. Sa conductivité est en revanche plus élevée, "
  "donc l'échauffement plus rapide. Deux propriétés spécifiques du borate sont déterminantes : il "
  "forme des complexes avec les diols cis, notamment avec les résidus glucidiques, ce qui rigidifie "
  "le réseau et améliore la résolution des petits fragments ; et il inhibe fortement les ligases, "
  "les polymérases et de nombreuses enzymes de restriction, ce qui compromet toute utilisation "
  "enzymatique ultérieure du fragment purifié. (a) Migration préparative de 3 h d'un fragment de "
  "15 kb destiné à un clonage : le TAE s'impose sans discussion, et ce pour deux raisons "
  "convergentes. D'une part, la résolution des grands fragments est nettement meilleure en TAE "
  "qu'en TBE, où les grandes tailles sont comprimées. D'autre part et surtout, la finalité est un "
  "clonage : le fragment sera digéré et ligaturé après purification, et toute trace de borate "
  "résiduelle inhiberait la ligase. Comme la migration dure 3 h, il faudra en revanche prévoir une "
  "recirculation du tampon ou son renouvellement à mi-parcours pour compenser l'épuisement du "
  "pouvoir tampon. (b) Analyse rapide d'amplicons de 150 à 400 pb : le TBE 0,5× est le choix "
  "rationnel. Sa capacité à résoudre les petits fragments est très supérieure, ce qui permettra de "
  "distinguer nettement un amplicon de 150 pb d'un de 200 pb ; la migration étant courte, "
  "l'inconvénient thermique est négligeable ; et la finalité étant purement analytique, l'inhibition "
  "enzymatique est sans conséquence. On associera un gel à 2 % d'agarose. (c) Gel de polyacrylamide "
  "natif pour un gel-retard : le TBE 0,5× est le tampon standard et pratiquement obligatoire. Le "
  "gel-retard (EMSA) exige une migration longue à 4 °C, sous champ modéré, avec une stabilité de pH "
  "irréprochable — car toute dérive de pH dissocierait les complexes protéine-ADN étudiés. Seul le "
  "TBE offre ce pouvoir tampon. L'inhibition enzymatique par le borate est ici sans objet, puisque "
  "l'on n'utilise pas le produit après migration. On note en outre que le TAE n'est pratiquement "
  "jamais employé en PAGE, faute de pouvoir tampon suffisant. Conclusion synthétique : TAE pour "
  "grand, préparatif et enzymatique ; TBE pour petit, analytique et long."),

 ("Expliquer pourquoi la SDS-PAGE fournit une masse molaire dite « apparente » et non absolue. "
  "Illustrer par le cas d'une glycoprotéine membranaire et par celui d'une immunoglobuline, puis "
  "indiquer comment lever l'ambiguïté.",
  "La SDS-PAGE ne mesure pas une masse : elle mesure une mobilité, qu'elle convertit en masse par "
  "l'intermédiaire d'une droite d'étalonnage construite sur des protéines de référence. Cette "
  "conversion repose sur une hypothèse forte, souvent implicite : que l'analyte se comporte "
  "exactement comme les marqueurs, c'est-à-dire qu'il fixe le SDS dans le même rapport de 1,4 g par "
  "gramme et adopte la même conformation en bâtonnet. Chaque fois que cette hypothèse est mise en "
  "défaut, la masse lue s'écarte de la masse vraie. Premier exemple : la glycoprotéine membranaire. "
  "Les chaînes glycanniques, très hydrophiles, ne fixent pas de SDS ; elles ajoutent donc de la "
  "masse et du volume hydrodynamique sans ajouter de charge. Le rapport charge/masse du complexe "
  "diminue, la migration est ralentie et la masse apparente surestimée — de 10 % pour une "
  "glycosylation modeste, jusqu'à 50 % voire davantage pour une mucine fortement O-glycosylée. Un "
  "récepteur de 60 kDa de masse polypeptidique peut ainsi apparaître à 90 kDa. À l'inverse, les "
  "domaines transmembranaires très hydrophobes fixent un excès de SDS, ce qui augmente la charge "
  "relative et conduit à une sous-estimation de 10 à 20 %. Une protéine membranaire cumulant les "
  "deux effets peut donc migrer de façon totalement imprévisible. La démonstration expérimentale "
  "est simple : un traitement par la PNGase F, qui clive les N-glycanes, fait descendre la bande "
  "d'une valeur correspondant à la masse des glycanes retirés ; c'est le test diagnostique de la "
  "glycosylation. Deuxième exemple : l'immunoglobuline G. Sa masse réelle est d'environ 150 kDa, "
  "correspondant à l'assemblage de deux chaînes lourdes de 50 kDa et de deux chaînes légères de "
  "25 kDa, maintenues par des ponts disulfure intercaténaires. En conditions réductrices, ces ponts "
  "sont rompus et l'on observe deux bandes, à 50 et 25 kDa : aucune ne correspond à la masse de la "
  "molécule entière. En conditions non réductrices, on observe une bande unique vers 150 kDa, mais "
  "sa position est peu fiable car la molécule, encore partiellement structurée, ne se comporte pas "
  "comme un bâtonnet. Le cas de l'albumine est symétrique : ses dix-sept ponts disulfure internes "
  "l'empêchent, en l'absence de réducteur, de se déplier complètement ; elle reste plus compacte, "
  "migre plus vite et apparaît vers 60 kDa au lieu de 66. Comment lever l'ambiguïté ? Cinq moyens, "
  "par ordre de puissance croissante. Comparer systématiquement les profils réduit et non réduit, "
  "ce qui révèle immédiatement les assemblages covalents. Traiter par la PNGase F ou la "
  "phosphatase alcaline, ce qui identifie les modifications post-traductionnelles. Comparer la "
  "masse apparente à la masse théorique déduite de la séquence. Confirmer l'identité par Western "
  "blot avec un anticorps validé. Enfin et surtout, recourir à la spectrométrie de masse, seule "
  "méthode donnant une masse absolue au dalton près et permettant de localiser les modifications. "
  "Conclusion : la SDS-PAGE est un excellent outil de tri et de contrôle, mais elle ne constitue "
  "jamais à elle seule une preuve d'identité ni une mesure exacte de masse."),

 ("Décrire le principe de la focalisation isoélectrique et expliquer pourquoi, contrairement à "
  "toutes les autres techniques électrophorétiques, sa résolution s'améliore avec le temps de "
  "migration. Discuter les contraintes de mise en œuvre.",
  "Principe. La focalisation isoélectrique s'exerce dans un gradient de pH stable établi entre "
  "l'anode, en milieu acide, et la cathode, en milieu basique. Une protéine placée en un point de ce "
  "gradient se trouve à un pH généralement différent de son pI. Si le pH local est supérieur au pI, "
  "la protéine est chargée négativement et migre vers l'anode, c'est-à-dire vers les pH décroissants ; "
  "sa charge diminue au fur et à mesure de sa progression. Si le pH local est inférieur au pI, elle "
  "est chargée positivement et migre vers la cathode, donc vers les pH croissants. Dans les deux "
  "cas, le mouvement cesse exactement à la position où pH = pI, car la charge nette y est nulle et "
  "la force électrique avec elle. Nature du processus. Il s'agit d'un processus d'ÉQUILIBRE et non "
  "de transport, et c'est là toute la différence avec l'électrophorèse de zone. En électrophorèse "
  "de zone, la position d'une bande dépend du temps ; la diffusion élargit continûment la bande et "
  "aucune force ne s'y oppose, de sorte que la résolution se dégrade inexorablement. En focalisation "
  "isoélectrique, la position d'équilibre est fixée par le gradient et ne dépend pas du temps ; "
  "surtout, la diffusion est immédiatement contrée. Une molécule qui diffuse vers l'anode entre dans "
  "un milieu plus acide que son pI, acquiert une charge positive et est ramenée vers la cathode, "
  "donc vers sa position d'équilibre. Une molécule qui diffuse vers la cathode acquiert une charge "
  "négative et est ramenée vers l'anode. Le système est auto-correcteur : la bande s'affine jusqu'à "
  "ce que la force de rappel électrique équilibre exactement le flux diffusif, ce qui définit une "
  "largeur stationnaire d'autant plus faible que le champ est élevé et que la pente du gradient est "
  "raide. C'est pourquoi la résolution s'améliore avec le temps, jusqu'à un plateau, et pourquoi on "
  "quantifie la focalisation en volts-heures cumulés et non en durée. L'expression de la résolution "
  "en pI le montre : Δ(pI) proportionnel à la racine carrée du produit D × (d(pH)/dx) divisé par "
  "E × (−dq/d(pH)). On améliore donc la résolution en augmentant le champ, en réduisant la pente du "
  "gradient (bandelettes zoom sur une unité de pH) ou en allongeant la bandelette. Contraintes. "
  "Elles sont réelles et expliquent que l'IEF soit réputée délicate. Les sels doivent être éliminés "
  "sous 10 mM, faute de quoi le courant devient excessif, l'échauffement local brûle le gel et la "
  "focalisation ne peut aboutir ; d'où l'obligation d'une précipitation TCA-acétone ou d'un "
  "dessalage. Les protéines doivent rester solubles à leur pI, où précisément leur solubilité est "
  "minimale : on emploie pour cela des chaotropes (urée 7 M, thiourée 2 M) et des détergents "
  "zwitterioniques (CHAPS 2 à 4 %) qui ne portent pas de charge nette et ne perturbent donc pas le "
  "gradient — le SDS est rigoureusement proscrit. L'urée ne doit jamais être chauffée au-delà de "
  "30 °C, sous peine de libérer de l'isocyanate qui carbamyle les fonctions amine, décale les pI et "
  "engendre des chaînes horizontales d'artefacts. Les protéines très basiques (pI > 10) et très "
  "hydrophobes restent mal couvertes. Enfin, le temps de mise en œuvre est long : réhydratation "
  "d'une nuit, focalisation de plusieurs heures, équilibrage. Conclusion : l'IEF est la seule "
  "technique donnant accès à une constante physico-chimique intrinsèque de la protéine, le pI, "
  "comparable d'un laboratoire à l'autre — un statut qu'aucune masse apparente de SDS-PAGE ne "
  "possède."),

 ("Un Western blot présente un fond intense et diffus sur toute la membrane, ainsi que plusieurs "
  "bandes non attendues. Conduire un diagnostic complet et proposer un plan d'optimisation "
  "expérimental hiérarchisé.",
  "Il faut d'abord distinguer les deux problèmes, dont les causes sont indépendantes : le fond "
  "diffus relève de la fixation non spécifique des anticorps sur la membrane, tandis que les bandes "
  "supplémentaires relèvent de la spécificité de la reconnaissance. Diagnostic du fond diffus. Cinq "
  "causes possibles, à explorer dans cet ordre. Saturation insuffisante : durée trop courte, agent "
  "inadapté, ou membrane partiellement asséchée pendant la saturation. Anticorps secondaire trop "
  "concentré : c'est la cause la plus fréquente, et la plus facile à corriger. Lavages insuffisants "
  "en nombre, en durée ou en agitation. Concentration de Tween 20 trop faible dans le tampon de "
  "lavage. Enfin, une membrane manipulée à mains nues, les protéines cutanées créant des zones de "
  "fixation. Diagnostic des bandes supplémentaires. Cinq causes également. Protéolyse de la cible "
  "pendant la préparation, qui produit des bandes de masse inférieure à celle attendue — signature "
  "caractéristique : les bandes parasites sont toujours plus légères. Existence réelle d'isoformes "
  "ou de variants d'épissage, auquel cas les bandes sont reproductibles et biologiquement "
  "significatives. Modifications post-traductionnelles décalant la masse (phosphorylation, "
  "ubiquitinylation, qui produit un chapelet régulier espacé de 8,5 kDa). Réaction croisée de "
  "l'anticorps primaire avec une protéine homologue. Enfin, fixation non spécifique du secondaire "
  "seul, ce qui se teste immédiatement. Plan d'optimisation hiérarchisé. Étape 1, expériences de "
  "contrôle indispensables avant toute optimisation : révéler une piste avec le secondaire seul, "
  "sans primaire — si les bandes persistent, le coupable est le secondaire ; et charger un contrôle "
  "négatif biologique, idéalement un extrait de cellules invalidées pour le gène ou traitées par "
  "siRNA — la disparition de la bande principale et non des autres identifie sans ambiguïté la "
  "bande spécifique. Étape 2, optimisation de la saturation : porter la saturation à 2 h à "
  "température ambiante ou une nuit à 4 °C ; substituer la BSA 5 % au lait, ou inversement ; "
  "envisager le sérum normal de l'espèce du secondaire à 5 %. Étape 3, titrage des anticorps : "
  "réaliser un test en damier (checkerboard) en croisant trois dilutions du primaire (1/500, 1/2 000, "
  "1/5 000) et trois du secondaire (1/5 000, 1/20 000, 1/50 000), et retenir le couple offrant le "
  "meilleur rapport signal/bruit — et non le signal le plus intense. Étape 4, renforcement des "
  "lavages : passer à quatre lavages de 10 min sous agitation vigoureuse, porter le Tween à 0,2 %, "
  "ajouter 0,5 M de NaCl au tampon de lavage pour rompre les interactions ioniques faibles. Étape 5, "
  "amélioration de la préparation de l'échantillon : cocktail complet d'inhibiteurs de protéases "
  "ajouté extemporanément, travail constant dans la glace, PMSF 1 mM. Étape 6, réduction du temps "
  "d'exposition et acquisition d'une série de temps croissants, un fond apparent étant souvent le "
  "simple résultat d'une surexposition. Étape 7, en dernier recours, changer d'anticorps primaire "
  "pour un clone validé sur un modèle d'invalidation génique. Conclusion : la règle d'or est de ne "
  "modifier qu'un seul paramètre à la fois et de conserver une piste de référence identique à "
  "chaque essai, faute de quoi l'optimisation devient ininterprétable."),

 ("Justifier le choix d'une concentration d'agarose pour chacune des situations suivantes, en "
  "chiffrant : (a) vérifier une digestion de plasmide donnant des fragments de 1,2 et 4,8 kb ; "
  "(b) distinguer deux allèles microsatellites de 180 et 195 pb ; (c) contrôler l'intégrité d'un ADN "
  "génomique de haut poids moléculaire.",
  "Le principe directeur est unique : choisir la concentration telle que les fragments d'intérêt "
  "migrent entre le tiers et les deux tiers de la longueur du gel, domaine où la relation "
  "log M = a − b·d est linéaire et où la séparation entre deux tailles voisines est maximale. "
  "(a) Fragments de 1,2 et 4,8 kb. Ces deux tailles diffèrent d'un facteur 4, ce qui correspond à un "
  "écart de log₁₀ de 0,60 — un écart considérable qui ne pose aucune difficulté de résolution. Le "
  "problème est de faire tenir les deux fragments dans la fenêtre de linéarité du même gel. Un gel "
  "à 0,7 % résout de 0,8 à 12 kb : les deux fragments s'y trouvent confortablement, le fragment de "
  "4,8 kb migrant vers le tiers supérieur et celui de 1,2 kb vers les deux tiers. Un gel à 1,0 % "
  "(0,5 à 10 kb) conviendrait également et présenterait l'avantage d'une meilleure tenue mécanique. "
  "Un gel à 1,5 % serait en revanche déconseillé : le fragment de 4,8 kb, proche de la limite haute "
  "de résolution, migrerait peu et sa taille serait mal estimée. Réponse : 0,8 à 1,0 % d'agarose, "
  "en TAE si l'on souhaite ensuite récupérer un des fragments pour un sous-clonage. (b) Allèles "
  "microsatellites de 180 et 195 pb. L'écart est ici de 15 pb sur 180, soit 8 % en taille et 0,035 "
  "en log₁₀ : c'est un cas de résolution difficile. Un gel d'agarose ordinaire, même à 3 %, ne "
  "résoudra pas de façon fiable un tel écart, sa résolution pratique étant de l'ordre de 5 à 10 % en "
  "taille dans les basses tailles. Trois solutions par ordre de qualité croissante. D'abord un "
  "agarose haute résolution de type MetaPhor à 3 ou 4 % en TBE 1×, migré lentement à 3 à 4 V·cm⁻¹ "
  "et à 4 °C : ces agaroses à porosité fine résolvent des écarts de 2 %, ce qui suffit tout juste. "
  "Ensuite, et c'est la réponse orthodoxe, un gel de polyacrylamide natif à 8 à 10 % en TBE 0,5×, "
  "qui résout aisément une paire de bases sur cent. Enfin, la solution de référence en génotypage "
  "réel : l'électrophorèse capillaire sur séquenceur avec amorces marquées par un fluorophore, qui "
  "résout la paire de bases unique et donne une taille au dixième de paire de bases près. Réponse : "
  "l'agarose n'est pas le bon support ; on retiendra la PAGE 10 % ou, mieux, la CGE. (c) Intégrité "
  "d'un ADN génomique de haut poids moléculaire. L'ADN génomique intact dépasse 50 kb, souvent "
  "plusieurs centaines de kilobases. Il faut donc un gel très lâche : 0,3 à 0,5 % d'agarose en TAE, "
  "migré très lentement, à 1 à 2 V·cm⁻¹, pendant plusieurs heures. On attend une bande unique et "
  "compacte au sommet du gel, juste sous le puits. Une traînée descendante signe une dégradation par "
  "cisaillement mécanique ou par les nucléases. Attention toutefois : au-delà de 50 kb, la "
  "séparation par la taille cesse et l'on ne peut plus dimensionner ; le gel ne fournit qu'un test "
  "qualitatif d'intégrité, pas une mesure. Si une véritable évaluation des tailles est nécessaire "
  "— par exemple pour qualifier un ADN destiné au séquençage à longues lectures — il faut recourir à "
  "la PFGE en configuration CHEF avec des temps de pulsation de 5 à 60 s, ou à un système "
  "microfluidique dédié. Réponse : 0,4 % d'agarose à 1,5 V·cm⁻¹ pour un contrôle qualitatif, PFGE "
  "pour une mesure."),

 ("Comparer l'électrophorèse en gel et l'électrophorèse capillaire du point de vue de la gestion de "
  "l'effet Joule. Montrer que c'est cette différence qui explique l'essentiel des écarts de "
  "performance entre les deux techniques.",
  "L'effet Joule est le facteur limitant commun aux deux techniques : la puissance dissipée vaut "
  "P = R·I², et la chaleur produite doit être évacuée sous peine de gradients thermiques, "
  "d'élargissement des bandes et de dénaturation. Toute la différence tient à la géométrie. En gel "
  "plan, la chaleur est produite dans un volume et évacuée par deux faces. Considérons un gel de "
  "10 cm × 8 cm × 0,1 cm : son volume est de 8 cm³ et sa surface d'échange utile d'environ 160 cm², "
  "soit un rapport surface/volume de 20 cm⁻¹. Dans un capillaire de 50 µm de diamètre interne et de "
  "50 cm de longueur, le volume est de π·(25×10⁻⁴)²·50 ≈ 9,8 × 10⁻⁴ cm³, soit environ 1 µL, et la "
  "surface latérale de π·50×10⁻⁴·50 ≈ 0,79 cm², soit un rapport surface/volume d'environ 800 cm⁻¹ — "
  "quarante fois supérieur. En outre, la distance maximale que la chaleur doit parcourir pour "
  "atteindre la paroi est de 25 µm dans le capillaire contre 500 µm dans le gel : le gradient "
  "thermique interne est vingt fois plus faible. Conséquence directe : le capillaire tolère des "
  "champs de 200 à 600 V·cm⁻¹ là où le gel plafonne à 5 à 20 V·cm⁻¹, soit un facteur 30 à 50. Toutes "
  "les différences de performance en découlent. Premièrement la durée : la vitesse de migration "
  "étant proportionnelle au champ, une séparation qui exige deux heures en gel s'accomplit en trois "
  "à cinq minutes en capillaire. Deuxièmement l'efficacité : en électrophorèse capillaire, la seule "
  "source d'élargissement en régime idéal est la diffusion longitudinale, et le nombre de plateaux "
  "vaut N = μ·V/(2D). Comme N est proportionnel à la tension appliquée, augmenter V de 200 V à "
  "20 000 V multiplie N par cent : on passe de 10³–10⁴ plateaux en gel à 10⁵–10⁶ en capillaire. "
  "Troisièmement le profil d'écoulement : le flux électro-osmotique présente un profil plat, "
  "contrairement au profil parabolique d'un écoulement sous pression, ce qui supprime une source "
  "majeure de dispersion. Quatrièmement la détection : le capillaire autorise une détection en ligne "
  "et en temps réel (UV, fluorescence induite par laser, spectrométrie de masse), ce qui donne un "
  "signal quantitatif sur trois à quatre décades, contre une à deux pour la densitométrie d'un gel "
  "coloré. En contrepartie, trois limites structurelles. La quantité analysée est de l'ordre du "
  "nanolitre, ce qui interdit tout usage préparatif et exige une sensibilité de détection très "
  "élevée. Le trajet optique de détection est égal au diamètre du capillaire, soit 50 µm au lieu du "
  "centimètre d'une cuve spectrophotométrique, ce qui dégrade la limite de détection en absorbance "
  "d'un facteur 200 — d'où le recours fréquent à la fluorescence induite par laser. Enfin le "
  "parallélisme : un gel accueille vingt pistes simultanément pour un coût dérisoire, tandis qu'un "
  "appareil capillaire analyse un échantillon à la fois, sauf systèmes multicapillaires coûteux. "
  "Conclusion : la miniaturisation transversale, en résolvant le problème thermique, transforme une "
  "technique lente et semi-quantitative en une technique rapide et quantitative — mais lui fait "
  "perdre son caractère préparatif et sa simplicité. Les deux approches sont complémentaires, non "
  "concurrentes."),

 ("Un laboratoire de biochimie végétale souhaite comparer le protéome foliaire de deux variétés de "
  "blé soumises à un stress hydrique. Proposer une stratégie analytique électrophorétique complète, "
  "de l'extraction à l'identification, en justifiant chaque choix et en discutant les limites.",
  "Étape 1 — Échantillonnage et prélèvement. Le protéome foliaire varie fortement avec l'âge de la "
  "feuille, l'heure de la journée et la position sur la plante. Il faut donc standardiser : même "
  "rang foliaire, même heure de prélèvement, minimum de cinq répétitions biologiques indépendantes "
  "par condition — cinq est un minimum statistique pour la 2D-PAGE, dont la variabilité "
  "technique est élevée. Congélation immédiate dans l'azote liquide et conservation à −80 °C. "
  "Étape 2 — Extraction. La feuille de blé cumule les difficultés : paroi cellulosique, vacuole "
  "acide riche en protéases, composés phénoliques, et surtout domination écrasante de la Rubisco, "
  "qui représente 30 à 50 % des protéines solubles. La méthode de choix est la précipitation "
  "TCA-acétone : broyage à l'azote liquide, précipitation en acétone à −20 °C contenant 10 % de TCA "
  "et 0,07 % de 2-mercaptoéthanol, lavages successifs à l'acétone froide jusqu'à blanchiment du "
  "culot, séchage bref, reprise en tampon urée 7 M / thiourée 2 M / CHAPS 4 % / DTT 40 mM. Cette "
  "méthode inactive les protéases dès la première seconde et élimine phénols, pigments et "
  "polysaccharides. Envisager une déplétion de la Rubisco (précipitation au PEG, ou kit "
  "commercial), en gardant à l'esprit qu'elle entraîne une perte non spécifique et doit être "
  "appliquée identiquement à toutes les conditions. Étape 3 — Dosage. Bradford est incompatible avec "
  "les fortes concentrations de détergents et d'urée ; on emploiera un dosage compatible (2-D Quant, "
  "BCA modifié), avec une gamme d'étalonnage réalisée dans le même tampon. Étape 4 — Première "
  "dimension. Bandelettes IPG de 18 cm, gamme 4–7 linéaire : la majorité du protéome foliaire "
  "soluble se situe dans cette fenêtre, et une gamme étroite offre une bien meilleure résolution "
  "qu'une gamme 3–10. Charge de 300 à 500 µg pour une coloration au Coomassie colloïdal. "
  "Réhydratation passive d'une nuit puis focalisation échelonnée jusqu'à 60 000 V·h, intensité "
  "limitée à 50 µA par bandelette. Étape 5 — Équilibrage et seconde dimension. Réduction 15 min au "
  "DTT puis alkylation 15 min à l'iodoacétamide — cette double étape est indispensable pour éviter "
  "les traînées verticales. SDS-PAGE 12,5 % en format 20 × 20 cm, migration lente et thermostatée à "
  "20 °C. Toutes les bandelettes d'une même expérience doivent migrer simultanément dans la même "
  "cuve multi-gels afin de limiter la variabilité inter-gels. Étape 6 — Révélation. Coomassie "
  "colloïdal G-250 si l'on charge 300 µg et que l'on souhaite un domaine linéaire correct et une "
  "compatibilité totale avec la spectrométrie de masse. Le SYPRO Ruby offre une meilleure "
  "sensibilité et une gamme dynamique de trois décades, mais exige un imageur à fluorescence. Le "
  "nitrate d'argent est déconseillé pour une étude quantitative, sa gamme linéaire étant "
  "inférieure à une décade. Alternative supérieure si le budget le permet : la 2D-DIGE, qui marque "
  "les deux conditions avec deux fluorophores Cy3 et Cy5 et un standard interne commun en Cy2, puis "
  "les fait comigrer sur le MÊME gel — ce qui élimine radicalement la variabilité inter-gels, la "
  "principale faiblesse de la 2D-PAGE classique. Étape 7 — Analyse d'images. Numérisation à 300 dpi "
  "en 16 bits, détection et appariement des taches par logiciel, normalisation sur le volume total "
  "des taches, test statistique approprié (test t apparié ou ANOVA avec correction du taux de "
  "fausses découvertes, la multiplicité des tests étant considérable avec 2 000 taches). Retenir les "
  "taches présentant un rapport d'abondance supérieur à 1,5 ou 2 avec une p-valeur ajustée "
  "inférieure à 0,05. Étape 8 — Identification. Excision des taches d'intérêt, digestion trypsique "
  "en gel, identification par MALDI-TOF/TOF ou nanoLC-MS/MS, interrogation d'une base de données "
  "spécifique de Triticum aestivum. Étape 9 — Validation. Confirmer les variations les plus "
  "significatives par Western blot sur les extraits d'origine avec des anticorps validés, en "
  "normalisant sur la protéine totale (Stain-Free) plutôt que sur une protéine de ménage, dont "
  "l'invariance n'est pas garantie sous stress hydrique. Limites à discuter honnêtement. La "
  "2D-PAGE sous-représente les protéines membranaires, invisibilise les protéines très basiques et "
  "très grandes, et ne couvre que trois à quatre décades d'abondance alors que le protéome en "
  "couvre sept : les protéines régulatrices peu abondantes, souvent les plus intéressantes "
  "biologiquement, échappent à l'analyse. Une approche shotgun par nanoLC-MS/MS avec marquage "
  "isobare (TMT) identifierait cinq à dix fois plus de protéines. La 2D-PAGE conserve néanmoins un "
  "avantage propre et décisif dans ce contexte : elle visualise directement les isoformes et les "
  "modifications post-traductionnelles sous forme de chapelets horizontaux, information que la "
  "protéomique shotgun ne fournit pas aisément. La stratégie idéale combine les deux approches."),
]

# =============================================================================
# TD — PARTIE B : 10 exercices de calcul entierement corriges
# =============================================================================
TD_EXOS = [
 ("Exercice 1 — Force électrique, force de friction et vitesse de migration",
  "Une protéine globulaire assimilée à une sphère de rayon de Stokes r = 3,5 nm porte, au pH de "
  "travail, une charge nette de −3 charges élémentaires. Elle migre dans un tampon de viscosité "
  "dynamique η = 1,002 × 10⁻³ Pa·s (eau à 20 °C). La cuve mesure 10,0 cm entre électrodes et le "
  "générateur délivre 120 V.\n"
  "Données : e = 1,602 × 10⁻¹⁹ C.\n"
  "a) Calculer le champ électrique E en V·m⁻¹ et en V·cm⁻¹.\n"
  "b) Calculer la force électrique s'exerçant sur la protéine.\n"
  "c) Calculer le coefficient de friction f = 6πηr.\n"
  "d) En déduire la vitesse de migration en régime permanent, en m·s⁻¹ puis en cm·h⁻¹.\n"
  "e) Calculer la mobilité électrophorétique et la comparer aux valeurs du tableau 1.1.\n"
  "f) Quelle distance la protéine aura-t-elle parcourue au bout de 45 minutes ?",
  "a) Le champ est le quotient de la tension par la distance inter-électrodes :\n"
  "   E = U/L = 120 / 0,100 = 1 200 V·m⁻¹, soit 12,0 V·cm⁻¹.\n"
  "   Cette valeur se situe en haut de la fourchette usuelle (5 à 10 V·cm⁻¹) : l'échauffement "
  "devra être surveillé.\n"
  "b) F_élec = q·E = 3 × 1,602 × 10⁻¹⁹ × 1 200 = 4,806 × 10⁻¹⁹ × 1 200\n"
  "          = 5,77 × 10⁻¹⁶ N.\n"
  "   C'est une force minuscule à l'échelle macroscopique, mais considérable rapportée à la masse "
  "de la molécule.\n"
  "c) f = 6π·η·r = 6 × 3,1416 × 1,002 × 10⁻³ × 3,5 × 10⁻⁹\n"
  "     = 18,850 × 1,002 × 10⁻³ × 3,5 × 10⁻⁹ = 6,61 × 10⁻¹¹ kg·s⁻¹.\n"
  "d) À l'équilibre des forces, v = F_élec / f = q·E / (6πηr) :\n"
  "   v = 5,77 × 10⁻¹⁶ / 6,61 × 10⁻¹¹ = 8,73 × 10⁻⁶ m·s⁻¹.\n"
  "   Conversion : 8,73 × 10⁻⁶ × 100 × 3 600 = 3,14 cm·h⁻¹.\n"
  "   Cette valeur est très réaliste : les protéines migrent typiquement de 2 à 5 cm par heure "
  "en électrophorèse de zone.\n"
  "e) μ = v/E = 8,73 × 10⁻⁶ / 1 200 = 7,27 × 10⁻⁹ m²·V⁻¹·s⁻¹,\n"
  "   soit 7,27 × 10⁻⁵ cm²·V⁻¹·s⁻¹.\n"
  "   On peut vérifier directement par μ = q/f = 4,806 × 10⁻¹⁹ / 6,61 × 10⁻¹¹ = 7,27 × 10⁻⁹ "
  "m²·V⁻¹·s⁻¹ : la mobilité ne dépend effectivement pas du champ.\n"
  "   Comparaison : le tableau 1.1 donne ≈ 6,0 × 10⁻⁹ m²·V⁻¹·s⁻¹ pour la sérum-albumine bovine. "
  "Notre valeur est du même ordre de grandeur, ce qui est cohérent : la BSA a un rayon voisin "
  "(3,5 nm) mais une charge nette plus élevée à pH 8,6, ce qui devrait donner une mobilité "
  "supérieure ; l'écart s'explique par l'écrantage ionique, non pris en compte dans le modèle de "
  "Stokes idéal, qui réduit la charge effective.\n"
  "f) d = v × t = 8,73 × 10⁻⁶ × 45 × 60 = 8,73 × 10⁻⁶ × 2 700 = 2,36 × 10⁻² m = 2,36 cm.\n"
  "   Interprétation : sur un gel de 8 cm de long, la protéine aurait parcouru 30 % du trajet en "
  "45 min ; une migration de 2 h l'amènerait aux deux tiers du gel, ce qui est la fenêtre "
  "optimale."),

 ("Exercice 2 — Effet Joule et dimensionnement d'une migration",
  "Une électrophorèse sur gel d'agarose est conduite dans une cuve de 12,0 cm entre électrodes, "
  "en tampon TBE 0,5×. Le générateur est réglé à tension constante U = 150 V et l'ampèremètre "
  "indique I = 45 mA.\n"
  "a) Calculer le champ électrique appliqué. Est-il conforme aux recommandations ?\n"
  "b) Calculer la résistance du circuit et la puissance dissipée par effet Joule.\n"
  "c) Calculer l'énergie thermique produite pendant une migration de 1 h. En supposant que "
  "l'intégralité de cette énergie soit absorbée par 1,0 L de tampon (capacité thermique massique "
  "c = 4,185 kJ·kg⁻¹·K⁻¹, masse volumique 1,0 kg·L⁻¹) et qu'il n'y ait aucune perte, calculer "
  "l'élévation de température.\n"
  "d) L'opérateur remplace le TBE 0,5× par du TBE 1×, ce qui double la conductivité. À tension "
  "constante, que deviennent l'intensité et la puissance ? Conclure.\n"
  "e) Proposer trois mesures concrètes pour ramener la puissance dissipée sous 4 W tout en "
  "conservant une durée de migration acceptable.",
  "a) E = U/L = 150 / 12,0 = 12,5 V·cm⁻¹.\n"
  "   Cette valeur dépasse la recommandation usuelle de 5 à 10 V·cm⁻¹ pour un gel d'agarose. Un "
  "sourire des bandes est à craindre.\n"
  "b) Loi d'Ohm : R = U/I = 150 / 0,045 = 3 333 Ω ≈ 3,33 kΩ.\n"
  "   Puissance : P = U·I = 150 × 0,045 = 6,75 W.\n"
  "   Vérification par P = R·I² = 3 333 × (0,045)² = 3 333 × 2,025 × 10⁻³ = 6,75 W. Cohérent.\n"
  "c) Énergie : W = P·t = 6,75 × 3 600 = 24 300 J = 24,3 kJ.\n"
  "   Élévation de température : ΔT = W / (m·c) = 24 300 / (1,0 × 4 185) = 5,81 K.\n"
  "   Le tampon s'échaufferait donc de près de 6 °C en une heure en l'absence totale de perte. En "
  "pratique, une partie de la chaleur est évacuée par les parois de la cuve et par évaporation, "
  "mais l'élévation reste de plusieurs degrés — suffisante pour modifier la viscosité d'environ "
  "15 % et donc les mobilités.\n"
  "d) À tension constante, doubler la conductivité revient à diviser la résistance par deux :\n"
  "   R' = 1 667 Ω, donc I' = U/R' = 150 / 1 667 = 0,090 A = 90 mA,\n"
  "   et P' = U·I' = 150 × 0,090 = 13,5 W.\n"
  "   La puissance dissipée DOUBLE. Conclusion : à tension égale, passer de TBE 0,5× à TBE 1× "
  "double l'échauffement sans améliorer en rien la séparation. C'est précisément la raison pour "
  "laquelle le TBE est presque toujours utilisé à 0,5× en électrophorèse d'agarose.\n"
  "e) Trois mesures, par ordre d'efficacité décroissante :\n"
  "   • Réduire la tension à 100 V. La puissance varie comme U² à résistance constante : "
  "P = U²/R = (100)²/3 333 = 3,0 W. On passe donc de 6,75 W à 3,0 W, soit une réduction de 56 %. "
  "Le champ devient 8,3 V·cm⁻¹, conforme. La durée est allongée d'environ 50 %.\n"
  "   • Diluer davantage le tampon (TBE 0,25×) ou passer au TAE 1×, dont la conductivité est "
  "intrinsèquement plus faible : la résistance augmente et, à tension constante, P = U²/R "
  "diminue proportionnellement.\n"
  "   • Migrer en chambre froide à 4 °C, ou disposer un pain de glace dans la cuve, ce qui "
  "n'agit pas sur la puissance produite mais améliore son évacuation et maintient la température "
  "du gel dans un domaine acceptable.\n"
  "   Mesure complémentaire : couler un gel plus mince (5 mm au lieu de 8 mm) réduit le volume "
  "chauffé à surface d'échange constante."),

 ("Exercice 3 — Droite d'étalonnage en SDS-PAGE et détermination de deux masses inconnues",
  "Une SDS-PAGE sur gel de résolution à 12 % est réalisée avec un marqueur de masse. Les "
  "distances de migration mesurées depuis le bas du gel de concentration sont les suivantes ; le "
  "front de bleu de bromophénol a parcouru 62,0 mm.\n"
  "Marqueur (kDa)     : 116 · 66,2 · 45 · 35 · 25 · 18,4 · 14,4\n"
  "Distance (mm)      : 11,4 · 22,7 · 30,9 · 36,3 · 42,8 · 49,6 · 54,2\n"
  "Deux protéines inconnues X1 et X2 ont migré respectivement de 22,0 mm et 44,5 mm.\n"
  "a) Calculer les rapports frontaux Rf des sept marqueurs.\n"
  "b) Établir la droite d'étalonnage log₁₀(M) = a + b·Rf. On pourra utiliser les deux points "
  "extrêmes du domaine linéaire, ou une régression complète.\n"
  "c) Déterminer les masses molaires apparentes de X1 et de X2.\n"
  "d) Sachant que X1 est supposée être la sérum-albumine (66,2 kDa) et X2 l'anhydrase carbonique "
  "(29,0 kDa), commenter les écarts.\n"
  "e) Quel domaine de Rf faut-il retenir pour la régression, et pourquoi ?",
  "a) Rf = d / d_front, avec d_front = 62,0 mm :\n"
  "   116 kDa   : Rf = 11,4/62,0 = 0,184\n"
  "   66,2 kDa  : Rf = 22,7/62,0 = 0,366\n"
  "   45 kDa    : Rf = 30,9/62,0 = 0,498\n"
  "   35 kDa    : Rf = 36,3/62,0 = 0,585\n"
  "   25 kDa    : Rf = 42,8/62,0 = 0,690\n"
  "   18,4 kDa  : Rf = 49,6/62,0 = 0,800\n"
  "   14,4 kDa  : Rf = 54,2/62,0 = 0,874\n"
  "b) Logarithmes décimaux des masses : 2,064 · 1,821 · 1,653 · 1,544 · 1,398 · 1,265 · 1,158.\n"
  "   Calcul par les deux points extrêmes (116 et 14,4 kDa) :\n"
  "   pente b = (1,158 − 2,064) / (0,874 − 0,184) = −0,906 / 0,690 = −1,313\n"
  "   ordonnée a = 2,064 − (−1,313 × 0,184) = 2,064 + 0,242 = 2,306\n"
  "   Régression linéaire complète sur les sept points : b = −1,305 ; a = 2,303 ; r² = 0,9998.\n"
  "   Les deux méthodes concordent à moins de 1 %. On retient log₁₀(M) = 2,303 − 1,305·Rf.\n"
  "   Le coefficient de détermination r² = 0,9998 est excellent (critère : r² ≥ 0,99).\n"
  "c) Protéine X1 : Rf = 22,0/62,0 = 0,355\n"
  "   log₁₀(M) = 2,303 − 1,305 × 0,355 = 2,303 − 0,463 = 1,840\n"
  "   M = 10^1,840 = 69,2 kDa.\n"
  "   Protéine X2 : Rf = 44,5/62,0 = 0,718\n"
  "   log₁₀(M) = 2,303 − 1,305 × 0,718 = 2,303 − 0,937 = 1,366\n"
  "   M = 10^1,366 = 23,3 kDa.\n"
  "d) Comparaison aux valeurs attendues :\n"
  "   X1 : 69,2 kDa mesurés contre 66,2 kDa attendus, soit un écart de +4,5 %. Cet écart est "
  "parfaitement dans l'incertitude usuelle de la SDS-PAGE (±5 à 10 %). L'identification est "
  "compatible.\n"
  "   X2 : 23,3 kDa mesurés contre 29,0 kDa attendus, soit un écart de −19,7 %. Cet écart dépasse "
  "nettement l'incertitude usuelle et doit être discuté. Trois hypothèses : l'anhydrase carbonique "
  "est connue pour migrer légèrement plus vite que sa masse théorique en raison de sa forte "
  "compacité ; il pourrait s'agir d'une forme protéolysée ; ou l'identification est simplement "
  "fausse et il s'agit d'une autre protéine. La conclusion prudente est que l'identification de "
  "X2 n'est PAS établie par ce seul résultat et doit être confirmée par Western blot ou "
  "spectrométrie de masse.\n"
  "e) Le domaine de linéarité utile est approximativement 0,15 < Rf < 0,85. En dessous de 0,15, "
  "les protéines sont partiellement exclues du gel et le point s'écarte de la droite vers le "
  "haut. Au-dessus de 0,85, les protéines se rapprochent du front et subissent une compression "
  "qui écrase la relation. Nos marqueurs couvrent 0,184 à 0,874 : les deux extrêmes sont juste "
  "aux limites, mais r² reste excellent. Les deux inconnues (Rf = 0,355 et 0,718) sont "
  "confortablement à l'intérieur du domaine : les valeurs sont bien INTERPOLÉES et non "
  "extrapolées, ce qui est une condition de validité absolue."),

 ("Exercice 4 — Dimensionnement de fragments d'ADN sur gel d'agarose",
  "Un gel d'agarose à 1,0 % en TAE 1× est chargé avec une échelle de 1 kb et trois produits de "
  "PCR. Le front de bleu de bromophénol a parcouru 70,0 mm.\n"
  "Échelle (pb)   : 10 000 · 8 000 · 6 000 · 5 000 · 4 000 · 3 000 · 2 000 · 1 500 · 1 000 · 500\n"
  "Distance (mm)  :    9,0 ·  11,7 ·  15,6 ·  17,8 ·  20,9 ·  24,4 ·  29,9 ·   33,4 ·   38,8 · 47,6\n"
  "Amplicons : A à 19,5 mm ; B à 26,8 mm ; C à 41,2 mm.\n"
  "a) Établir la droite log₁₀(taille) = a + b·Rf par régression sur l'échelle.\n"
  "b) Déterminer la taille des trois amplicons.\n"
  "c) Les amorces ont été conçues pour donner des produits de 4 500, 2 500 et 850 pb. Conclure "
  "sur la conformité de la PCR.\n"
  "d) Une bande supplémentaire est observée à 52,0 mm dans la piste C. Quelle est sa taille et "
  "quelle en est l'origine la plus probable ?\n"
  "e) L'opérateur souhaite désormais séparer nettement deux amplicons de 300 et 400 pb. Le gel à "
  "1,0 % convient-il ? Justifier et proposer une solution.",
  "a) Rf de l'échelle (d/70,0) et logarithmes des tailles :\n"
  "   10 000 pb : Rf = 0,129 ; log = 4,000\n"
  "    8 000 pb : Rf = 0,167 ; log = 3,903\n"
  "    6 000 pb : Rf = 0,223 ; log = 3,778\n"
  "    5 000 pb : Rf = 0,254 ; log = 3,699\n"
  "    4 000 pb : Rf = 0,299 ; log = 3,602\n"
  "    3 000 pb : Rf = 0,349 ; log = 3,477\n"
  "    2 000 pb : Rf = 0,427 ; log = 3,301\n"
  "    1 500 pb : Rf = 0,477 ; log = 3,176\n"
  "    1 000 pb : Rf = 0,554 ; log = 3,000\n"
  "      500 pb : Rf = 0,680 ; log = 2,699\n"
  "   Régression linéaire : log₁₀(taille) = 4,300 − 2,351·Rf, avec r² = 0,9999.\n"
  "   La qualité de l'ajustement est remarquable, ce qui valide l'exploitation quantitative.\n"
  "b) Amplicon A : Rf = 19,5/70,0 = 0,279\n"
  "   log = 4,300 − 2,351 × 0,279 = 4,300 − 0,656 = 3,644  ⟹  M = 4 410 pb ≈ 4,4 kb\n"
  "   Amplicon B : Rf = 26,8/70,0 = 0,383\n"
  "   log = 4,300 − 2,351 × 0,383 = 4,300 − 0,900 = 3,400  ⟹  M = 2 510 pb ≈ 2,5 kb\n"
  "   Amplicon C : Rf = 41,2/70,0 = 0,589\n"
  "   log = 4,300 − 2,351 × 0,589 = 4,300 − 1,384 = 2,916  ⟹  M = 824 pb ≈ 0,82 kb\n"
  "c) Comparaison aux tailles attendues :\n"
  "   A : 4 410 pb mesurés contre 4 500 attendus, écart de −2,0 %.\n"
  "   B : 2 510 pb mesurés contre 2 500 attendus, écart de +0,4 %.\n"
  "   C : 824 pb mesurés contre 850 attendus, écart de −3,1 %.\n"
  "   Les trois écarts sont inférieurs à 5 %, ce qui correspond exactement à l'incertitude "
  "attendue d'un dimensionnement sur gel d'agarose. Les trois PCR sont conformes. On notera "
  "qu'une taille lue sur gel doit toujours être arrondie à deux chiffres significatifs : "
  "annoncer « 4 410 pb » suggérerait une précision que la méthode ne possède pas ; on écrira "
  "« ≈ 4,4 kb ».\n"
  "d) Bande à 52,0 mm : Rf = 52,0/70,0 = 0,743\n"
  "   log = 4,300 − 2,351 × 0,743 = 4,300 − 1,747 = 2,553  ⟹  M ≈ 357 pb.\n"
  "   Une bande de faible taille et non attendue dans une piste de PCR correspond typiquement à "
  "un produit d'amplification non spécifique, résultant d'une hybridation partielle des amorces "
  "sur une séquence apparentée. Une hypothèse alternative, à écarter par la taille, serait celle "
  "des dimères d'amorces, qui apparaissent en dessous de 100 pb. Corrections possibles : élever "
  "la température d'hybridation de 2 à 4 °C, réduire la concentration en amorces et en Mg²⁺, ou "
  "adopter une PCR à démarrage à chaud (hot-start).\n"
  "e) Le gel à 1,0 % ne convient pas. Son domaine de résolution optimal est 0,5 à 10 kb ; à "
  "300 et 400 pb, on est en dessous de la limite basse. Le calcul le confirme : pour 400 pb, "
  "Rf = (4,300 − 2,602)/2,351 = 0,722 ; pour 300 pb, Rf = (4,300 − 2,477)/2,351 = 0,775. L'écart "
  "de Rf n'est que de 0,053, soit 3,7 mm sur ce gel — insuffisant pour une séparation nette, "
  "d'autant que les bandes s'élargissent près du front. Solution : couler un gel à 2,0 % "
  "d'agarose en TBE 0,5×, dont le domaine optimal est 0,1 à 2 kb, et migrer plus lentement "
  "(5 V·cm⁻¹). Sur un tel gel, l'écart de Rf entre 300 et 400 pb dépasse 0,10, soit plus de 7 mm : "
  "la séparation est nette."),

 ("Exercice 5 — Analyse de Ferguson : distinguer un effet de charge d'un effet de taille",
  "Deux protéines A et B sont analysées en PAGE native à cinq concentrations de gel différentes. "
  "Les mobilités mesurées (en 10⁻⁵ cm²·V⁻¹·s⁻¹) sont les suivantes :\n"
  "%T          :  5,0  ·  7,5  · 10,0 · 12,5 · 15,0\n"
  "Protéine A  : 3,16 · 2,05 · 1,33 · 0,87 · 0,56\n"
  "Protéine B  : 4,73 · 3,76 · 2,99 · 2,37 · 1,88\n"
  "a) Rappeler la relation de Ferguson et indiquer la représentation graphique appropriée.\n"
  "b) Déterminer pour chaque protéine le coefficient de retard K_R et la mobilité libre μ₀.\n"
  "c) Comparer les deux protéines en termes de charge et de taille. Conclure.\n"
  "d) Existe-t-il une concentration de gel pour laquelle les deux protéines coéluent ?\n"
  "e) Estimer le rapport des rayons hydrodynamiques puis des masses molaires des deux protéines, "
  "en admettant K_R ∝ r² et une densité constante.",
  "a) Relation de Ferguson : log μ = log μ₀ − K_R · T, où T est la concentration totale du gel en "
  "pourcentage, μ₀ la mobilité extrapolée à concentration nulle (donc en solution libre) et K_R "
  "le coefficient de retard. La représentation appropriée est le tracé de log₁₀(μ) en ordonnée "
  "en fonction de T en abscisse : on doit obtenir une droite de pente −K_R et d'ordonnée à "
  "l'origine log μ₀.\n"
  "b) Logarithmes des mobilités (en unités de 10⁻⁵ cm²·V⁻¹·s⁻¹) :\n"
  "   Protéine A : 0,500 · 0,312 · 0,124 · −0,060 · −0,252\n"
  "   Protéine B : 0,675 · 0,575 · 0,476 · 0,375 · 0,274\n"
  "   Régression pour A : pente = −0,0750 par unité de %T, ordonnée = 0,875\n"
  "     ⟹ K_R(A) = 0,0750 ; μ₀(A) = 10^0,875 = 7,49 × 10⁻⁵ cm²·V⁻¹·s⁻¹ ; r² = 0,99998\n"
  "   Régression pour B : pente = −0,0401 par unité de %T, ordonnée = 0,876\n"
  "     ⟹ K_R(B) = 0,0401 ; μ₀(B) = 10^0,876 = 7,51 × 10⁻⁵ cm²·V⁻¹·s⁻¹ ; r² = 0,99999\n"
  "c) Interprétation. Les deux mobilités libres μ₀ sont pratiquement identiques (7,49 et "
  "7,51 × 10⁻⁵ cm²·V⁻¹·s⁻¹, écart de 0,3 %). Or μ₀ = q/f₀ caractérise le rapport charge/friction "
  "en solution libre. Les deux protéines ont donc le même rapport charge/taille en solution "
  "libre — comme deux fragments d'ADN. En revanche, les coefficients de retard diffèrent d'un "
  "facteur 1,87 : K_R(A)/K_R(B) = 0,0750/0,0401 = 1,87. Or K_R croît avec la taille de la "
  "molécule. Conclusion : les deux protéines diffèrent par la TAILLE et non par la charge "
  "spécifique. La protéine A est la plus grosse — c'est elle qui est la plus freinée par le gel, "
  "et sa mobilité chute le plus vite avec la concentration. Ce résultat est exactement celui "
  "qu'on attend de deux formes oligomériques de la même protéine, par exemple un monomère (B) et "
  "un dimère ou trimère (A), qui ont bien le même rapport charge/masse.\n"
  "d) Coélution. Deux droites de Ferguson se coupent au point où log μ_A = log μ_B, soit :\n"
  "   0,875 − 0,0750·T = 0,876 − 0,0401·T  ⟹  −0,0349·T = 0,001  ⟹  T = −0,03 %.\n"
  "   L'intersection est à concentration négative, donc physiquement inaccessible. En conséquence, "
  "les deux protéines ne coéluent JAMAIS dans un gel réel : l'ordre de migration est le même à "
  "toutes les concentrations, B toujours plus rapide que A. C'est la signature caractéristique de "
  "deux espèces différant uniquement par la taille. À l'inverse, deux protéines de tailles "
  "identiques mais de charges différentes donneraient deux droites PARALLÈLES qui ne se "
  "couperaient pas non plus, mais avec des μ₀ différents. Et deux protéines différant à la fois "
  "par la charge et par la taille donneraient un croisement à une concentration positive : c'est "
  "le seul cas où l'ordre d'élution s'inverse selon %T.\n"
  "e) Rapport des rayons. En admettant K_R ∝ r² :\n"
  "   r_A / r_B = √(K_R(A)/K_R(B)) = √1,87 = 1,37.\n"
  "   Rapport des masses. Pour des particules de même densité et de forme comparable, M ∝ r³ :\n"
  "   M_A / M_B = (1,37)³ = 2,56.\n"
  "   Interprétation : la protéine A est environ 2,6 fois plus lourde que la protéine B. Compte "
  "tenu de l'incertitude de la méthode (le modèle K_R ∝ r² est approximatif et la forme n'est "
  "pas rigoureusement sphérique), une valeur de 2,56 est parfaitement compatible avec un rapport "
  "entier de 2 ou 3. L'hypothèse la plus vraisemblable est que A est le TRIMÈRE de B, ou son "
  "dimère si l'assemblage est nettement non sphérique. Une confirmation par SDS-PAGE — qui "
  "donnerait une bande unique pour les deux échantillons — ou par chromatographie d'exclusion "
  "stérique s'impose."),

 ("Exercice 6 — Dosage de Bradford et charge d'un gel de SDS-PAGE",
  "Des protéines totales sont extraites de 0,50 g de feuilles fraîches d'épinard par la méthode "
  "TCA-acétone, puis reprises dans 1,00 mL de tampon de solubilisation. Un dosage de Bradford "
  "est réalisé sur l'extrait dilué au 1/100.\n"
  "Gamme BSA (µg·mL⁻¹) : 0 · 2,5 · 5,0 · 10,0 · 15,0 · 20,0\n"
  "A₅₉₅                : 0,000 · 0,128 · 0,251 · 0,498 · 0,742 · 0,981\n"
  "L'extrait dilué donne A₅₉₅ = 0,612.\n"
  "a) Établir la droite d'étalonnage et vérifier sa qualité.\n"
  "b) Calculer la concentration en protéines de l'extrait dilué, puis de l'extrait brut.\n"
  "c) Calculer la quantité totale de protéines extraites et le rendement en mg par gramme de "
  "matière fraîche. Commenter.\n"
  "d) Calculer le volume d'extrait à prélever pour déposer 15 µg par puits, et composer le dépôt "
  "avec du tampon de charge de Laemmli 4×, le volume total du puits étant de 20 µL.\n"
  "e) Le puits peut recevoir au maximum 30 µg. Que se passerait-il si l'on déposait 60 µg ?",
  "a) Régression linéaire A₅₉₅ = a·C + b sur les six points :\n"
  "   pente a = 0,04903 mL·µg⁻¹ ; ordonnée b = 0,00434 ; r² = 0,9999.\n"
  "   Le coefficient de détermination est excellent et l'ordonnée à l'origine est pratiquement "
  "nulle (0,004), ce qui confirme un bon blanc réactif. La gamme est exploitable.\n"
  "b) Concentration de l'extrait dilué :\n"
  "   C_dilué = (A − b)/a = (0,612 − 0,00434)/0,04903 = 0,6077/0,04903 = 12,39 µg·mL⁻¹.\n"
  "   Cette valeur se situe bien à l'intérieur de la gamme (2,5 à 20 µg·mL⁻¹) : l'interpolation "
  "est licite.\n"
  "   Concentration de l'extrait brut : C = 12,39 × 100 = 1 239 µg·mL⁻¹ = 1,24 mg·mL⁻¹.\n"
  "c) Quantité totale dans 1,00 mL : m = 1,24 mg.\n"
  "   Rendement : 1,24 mg / 0,50 g = 2,48 mg de protéines par gramme de matière fraîche.\n"
  "   Commentaire : une feuille d'épinard contient typiquement 2 à 5 mg de protéines solubles par "
  "gramme de matière fraîche (soit 10 à 25 % de la matière sèche). Le rendement de 2,48 mg·g⁻¹ "
  "est donc correct mais dans la partie basse de la fourchette, ce qui est attendu pour une "
  "extraction TCA-acétone : cette méthode privilégie la PURETÉ (élimination des phénols, des "
  "pigments et des polysaccharides) au détriment du rendement, avec des pertes typiques de 20 à "
  "40 %. Une extraction directe en tampon Tris donnerait davantage de protéines mais un extrait "
  "brun et chargé en interférents, impropre à l'IEF.\n"
  "d) Volume d'extrait pour 15 µg :\n"
  "   V = 15 µg / 1,239 µg·µL⁻¹ = 12,1 µL.\n"
  "   Composition du dépôt de 20 µL :\n"
  "   – extrait : 12,1 µL\n"
  "   – tampon de charge Laemmli 4× : 20/4 = 5,0 µL (pour être à 1× final)\n"
  "   – eau ultrapure : 20 − 12,1 − 5,0 = 2,9 µL\n"
  "   Chauffer 5 min à 95 °C, centrifuger brièvement, déposer la totalité.\n"
  "e) Une surcharge à 60 µg, soit le double du maximum, produirait plusieurs effets délétères et "
  "cumulatifs. La bande majoritaire — ici la grande sous-unité de la Rubisco à 55 kDa, qui "
  "représente 30 à 50 % du protéome foliaire — saturerait localement le gel : les protéines ne "
  "pourraient plus entrer normalement dans le réseau, ce qui produit une traînée verticale "
  "caractéristique et un élargissement en « U » de la bande. Les bandes voisines seraient "
  "déformées et masquées. La coloration saturerait, rendant impossible toute quantification "
  "densitométrique — la relation intensité/quantité n'étant linéaire que jusqu'à environ 5 µg par "
  "bande individuelle. Enfin, l'excès de protéines augmenterait localement la conductivité et "
  "déformerait le front de migration dans la piste et les pistes voisines. Conclusion pratique : "
  "en cas de doute, il vaut toujours mieux sous-charger et exposer plus longtemps que "
  "surcharger."),

 ("Exercice 7 — Gradient de pH en focalisation isoélectrique",
  "Une focalisation isoélectrique est réalisée sur une bandelette IPG linéaire de 18,0 cm, de "
  "gamme pH 3,0 à 10,0. Trois protéines se focalisent respectivement à 4,5 cm, 9,2 cm et 13,6 cm "
  "de l'extrémité anodique.\n"
  "a) Calculer la pente du gradient de pH en unités de pH par centimètre.\n"
  "b) Déterminer le point isoélectrique de chacune des trois protéines.\n"
  "c) Quelle différence minimale de pI peut-on résoudre si le pouvoir de résolution spatial du "
  "système est de 1,0 mm ?\n"
  "d) On souhaite séparer deux isoformes de pI 5,10 et 5,14. Le système convient-il ? Proposer "
  "une alternative en la chiffrant.\n"
  "e) La bandelette est focalisée à 4 000 V pendant 5 h après une montée en gradient. Calculer "
  "le nombre de volts-heures cumulés pendant le palier et le champ électrique moyen.",
  "a) Pente du gradient :\n"
  "   Δ(pH)/Δx = (10,0 − 3,0)/18,0 = 7,0/18,0 = 0,389 unité de pH par centimètre.\n"
  "   Soit 0,0389 unité de pH par millimètre.\n"
  "b) Le pI se lit directement sur le gradient, l'anode correspondant à pH 3,0 :\n"
  "   pI = 3,0 + 0,389 × d\n"
  "   Protéine 1 : pI = 3,0 + 0,389 × 4,5 = 3,0 + 1,75 = 4,75\n"
  "   Protéine 2 : pI = 3,0 + 0,389 × 9,2 = 3,0 + 3,58 = 6,58\n"
  "   Protéine 3 : pI = 3,0 + 0,389 × 13,6 = 3,0 + 5,29 = 8,29\n"
  "   Ces valeurs sont réalistes : la protéine 1 pourrait être une albumine (pI ≈ 4,7), la 2 une "
  "hémoglobine (pI ≈ 6,8) et la 3 une protéine basique.\n"
  "c) Résolution en pI pour 1,0 mm de résolution spatiale :\n"
  "   Δ(pI)_min = 0,389 × 0,10 cm = 0,039 unité de pH.\n"
  "   On ne peut donc pas distinguer deux protéines dont les pI diffèrent de moins de "
  "0,04 unité sur cette bandelette.\n"
  "d) Deux isoformes de pI 5,10 et 5,14 diffèrent de 0,04 unité, soit exactement la limite de "
  "résolution calculée. Elles se focaliseraient à 1,0 mm l'une de l'autre : la séparation serait "
  "au mieux marginale, et en pratique les deux bandes apparaîtraient confondues ou à peine "
  "épaulées. Le système ne convient donc pas. Alternative : employer une bandelette « zoom » de "
  "gamme étroite, par exemple pH 4,5 à 5,5, et de longueur 24 cm. La pente devient :\n"
  "   (5,5 − 4,5)/24,0 = 0,0417 unité de pH par centimètre, soit 0,00417 par millimètre.\n"
  "   Deux isoformes distantes de 0,04 unité seraient alors séparées de :\n"
  "   0,04 / 0,0417 = 0,96 cm, soit près de 10 mm.\n"
  "   L'écart est multiplié par près de 10 : la séparation devient parfaitement nette. C'est "
  "exactement l'usage des bandelettes zoom, indispensables pour l'étude des isoformes "
  "phosphorylées, chaque groupement phosphate décalant le pI d'environ 0,05 à 0,1 unité.\n"
  "e) Volts-heures du palier : 4 000 V × 5 h = 20 000 V·h.\n"
  "   Cette valeur est typique pour une bandelette de 18 cm en gamme large (recommandation : "
  "20 000 à 60 000 V·h ; on est ici dans la partie basse, une focalisation plus longue pourrait "
  "affiner encore les bandes).\n"
  "   Champ électrique moyen : E = U/L = 4 000 / 18,0 = 222 V·cm⁻¹.\n"
  "   Ce champ est considérable, vingt fois supérieur à celui d'une électrophorèse d'agarose. Il "
  "n'est supportable que parce que la bandelette est très mince (0,5 mm), que le tampon est très "
  "peu conducteur (les ampholytes sont zwitterioniques et l'échantillon a été dessalé) et que "
  "l'intensité est limitée à 50 µA par bandelette. À 50 µA et 4 000 V, la puissance dissipée "
  "n'est que de P = 4 000 × 50 × 10⁻⁶ = 0,20 W — négligeable. C'est la limitation en intensité, "
  "et non en tension, qui protège la bandelette."),

 ("Exercice 8 — Quantification d'un Western blot et contrôle de charge",
  "Un Western blot est réalisé sur des extraits de plantules soumises à un stress hydrique. La "
  "cible (une déshydrine de 26 kDa) et le contrôle de charge (β-actine, 42 kDa) sont quantifiés "
  "par densitométrie (unités arbitraires d'intensité intégrée) :\n"
  "Témoin       : cible 12 450 · actine 38 200\n"
  "Stress 6 h   : cible 28 900 · actine 41 100\n"
  "Stress 24 h  : cible 45 300 · actine 36 500\n"
  "a) Calculer les rapports cible/actine et les valeurs normalisées par rapport au témoin.\n"
  "b) Comparer avec les rapports bruts non normalisés. Quel serait l'écart d'interprétation ?\n"
  "c) Une gamme de charge croissante donne, pour la cible : 2,5 µg → 3 100 ; 5 µg → 6 250 ; "
  "10 µg → 12 400 ; 20 µg → 24 100 ; 40 µg → 31 500. Déterminer le domaine de linéarité.\n"
  "d) Les valeurs de la question (a) ont été obtenues avec 20 µg par piste. Le résultat est-il "
  "quantitativement valide ?\n"
  "e) Formuler trois critiques méthodologiques et proposer les corrections.",
  "a) Rapports cible/actine :\n"
  "   Témoin      : 12 450/38 200 = 0,3259\n"
  "   Stress 6 h  : 28 900/41 100 = 0,7032\n"
  "   Stress 24 h : 45 300/36 500 = 1,2411\n"
  "   Normalisation par le témoin (posé à 1,00) :\n"
  "   Témoin      : 1,00\n"
  "   Stress 6 h  : 0,7032/0,3259 = 2,16\n"
  "   Stress 24 h : 1,2411/0,3259 = 3,81\n"
  "   L'accumulation de la déshydrine est donc multipliée par 2,2 après 6 h de stress et par 3,8 "
  "après 24 h.\n"
  "b) Rapports bruts (sans normalisation) :\n"
  "   Stress 6 h  : 28 900/12 450 = 2,32\n"
  "   Stress 24 h : 45 300/12 450 = 3,64\n"
  "   Écart d'interprétation : 2,32 contre 2,16 (soit +7 %) et 3,64 contre 3,81 (soit −4 %). Les "
  "écarts sont ici modestes parce que le signal d'actine varie peu (36 500 à 41 100, soit ±6 %), "
  "ce qui indique un dépôt homogène. Mais l'exercice illustre le principe : la normalisation "
  "corrige les inégalités de charge et de transfert. Si l'actine avait varié d'un facteur 2 — ce "
  "qui arrive couramment —, la conclusion aurait été radicalement changée. La normalisation n'est "
  "jamais facultative.\n"
  "c) Régression sur les quatre premiers points (2,5 à 20 µg) :\n"
  "   I = 1 197 × m + 237, avec r² = 0,9998. La linéarité est excellente.\n"
  "   Valeur prédite à 40 µg : 1 197 × 40 + 237 = 48 100.\n"
  "   Valeur mesurée à 40 µg : 31 500, soit un écart de −35 %.\n"
  "   Le point à 40 µg s'écarte donc très fortement de la droite : le signal SATURE. Si l'on "
  "inclut ce point, r² tombe à 0,926. Conclusion : le domaine de linéarité s'étend de 2,5 à "
  "20 µg par piste ; au-delà, la réponse n'est plus proportionnelle. La saturation en ECL est un "
  "phénomène classique, dû à l'épuisement local du substrat luminol et à la saturation du "
  "capteur.\n"
  "d) Les valeurs de la question (a) ont été obtenues à 20 µg, qui est la borne SUPÉRIEURE du "
  "domaine linéaire. Le résultat est donc à la limite de validité. Plus précisément : le témoin "
  "(12 450) et le stress 6 h (28 900) sont dans le domaine, mais la valeur du stress 24 h "
  "(45 300) DÉPASSE le signal maximal observé dans la gamme (31 500 à 40 µg) : ce point est "
  "certainement saturé. Conséquence : le facteur 3,81 est SOUS-ESTIMÉ ; l'induction réelle est "
  "supérieure. Il faut refaire l'expérience en chargeant 5 µg pour les échantillons stressés, ou "
  "en réduisant le temps d'exposition, ou en diluant l'anticorps primaire.\n"
  "e) Trois critiques méthodologiques et leurs corrections :\n"
  "   • Critique 1 — Aucune réplication biologique n'est mentionnée. Un blot unique ne permet "
  "aucune conclusion statistique. Correction : réaliser au minimum trois répétitions biologiques "
  "indépendantes, présenter la moyenne et l'écart-type, et appliquer un test statistique "
  "approprié.\n"
  "   • Critique 2 — La β-actine est un contrôle de charge discutable sous stress hydrique : son "
  "expression est connue pour varier avec le stress abiotique chez les végétaux. Correction : "
  "normaliser sur la protéine totale (coloration Stain-Free ou Ponceau numérisé avant "
  "immunodétection), méthode aujourd'hui recommandée par la plupart des revues, ou valider "
  "explicitement l'invariance de l'actine dans les conditions étudiées.\n"
  "   • Critique 3 — Le point de saturation démontre que la gamme dynamique de l'ECL (une à une "
  "décade et demie) est insuffisante pour couvrir un facteur d'induction de 4 aux charges "
  "utilisées. Correction : passer à une détection en fluorescence infrarouge, dont la gamme "
  "linéaire couvre trois à quatre décades et qui permet en outre le multiplexage cible/contrôle "
  "sur la même membrane, sans stripping."),

 ("Exercice 9 — Électrophorèse capillaire : mobilités et efficacité",
  "Une électrophorèse capillaire de zone est réalisée dans un capillaire de silice de longueur "
  "totale L_tot = 60,0 cm, de longueur effective (jusqu'au détecteur) L_eff = 50,0 cm, sous une "
  "tension de 25,0 kV. Un marqueur neutre (oxyde de mésityle) est détecté à 2,50 min. Un cation "
  "est détecté à 1,90 min et un anion à 3,60 min.\n"
  "a) Calculer le champ électrique appliqué.\n"
  "b) Calculer la mobilité électro-osmotique.\n"
  "c) Calculer les mobilités apparentes puis les mobilités électrophorétiques propres du cation "
  "et de l'anion. Commenter les signes.\n"
  "d) Calculer l'efficacité N pour le cation, en admettant un coefficient de diffusion "
  "D = 7,0 × 10⁻⁶ cm²·s⁻¹. Comparer à une SDS-PAGE (N ≈ 10³ à 10⁴).\n"
  "e) Expliquer pourquoi l'anion est détecté malgré une mobilité propre dirigée vers l'anode.",
  "a) E = U / L_tot = 25 000 / 60,0 = 417 V·cm⁻¹.\n"
  "   Ce champ est trente à quatre-vingts fois supérieur à celui d'une électrophorèse en gel : "
  "c'est ce qui explique la rapidité de la technique. Il n'est supportable que grâce au très "
  "faible diamètre du capillaire, qui assure une évacuation thermique excellente.\n"
  "b) Le marqueur neutre ne porte aucune charge : sa mobilité électrophorétique propre est nulle "
  "et il n'est entraîné que par le flux électro-osmotique. Sa vitesse est donc la vitesse du FEO :\n"
  "   μ_eof = L_eff · L_tot / (U · t_eof) = (50,0 × 60,0) / (25 000 × 150)\n"
  "         = 3 000 / 3 750 000 = 8,00 × 10⁻⁴ cm²·V⁻¹·s⁻¹.\n"
  "   Attention à la formule : le produit L_eff × L_tot au numérateur provient de ce que la "
  "vitesse est L_eff/t tandis que le champ est U/L_tot.\n"
  "c) Cation, t = 1,90 min = 114 s :\n"
  "   μ_app = (50,0 × 60,0)/(25 000 × 114) = 3 000/2 850 000 = 1,053 × 10⁻³ cm²·V⁻¹·s⁻¹\n"
  "   μ_ep = μ_app − μ_eof = 1,053 × 10⁻³ − 8,00 × 10⁻⁴ = +2,53 × 10⁻⁴ cm²·V⁻¹·s⁻¹\n"
  "   Anion, t = 3,60 min = 216 s :\n"
  "   μ_app = 3 000/(25 000 × 216) = 3 000/5 400 000 = 5,556 × 10⁻⁴ cm²·V⁻¹·s⁻¹\n"
  "   μ_ep = 5,556 × 10⁻⁴ − 8,00 × 10⁻⁴ = −2,44 × 10⁻⁴ cm²·V⁻¹·s⁻¹\n"
  "   Commentaire sur les signes : la mobilité du cation est POSITIVE, ce qui signifie qu'elle "
  "s'ajoute au flux électro-osmotique et accélère la détection (1,90 min contre 2,50 min pour le "
  "neutre). Celle de l'anion est NÉGATIVE : elle s'oppose au flux et retarde la détection "
  "(3,60 min). Les deux valeurs absolues sont voisines (2,5 × 10⁻⁴), ce qui suggère deux ions de "
  "charges opposées mais de tailles comparables.\n"
  "d) Efficacité pour le cation. En régime idéal, la seule source de dispersion est la diffusion "
  "longitudinale, et l'on montre que :\n"
  "   N = μ_app · U / (2·D) × (L_eff/L_tot)\n"
  "   N = (1,053 × 10⁻³ × 25 000) / (2 × 7,0 × 10⁻⁶) × (50/60)\n"
  "   N = 26,33 / 1,40 × 10⁻⁵ × 0,833 = 1,88 × 10⁶ × 0,833 = 1,57 × 10⁶ plateaux.\n"
  "   Comparaison : une SDS-PAGE atteint 10³ à 10⁴ plateaux théoriques ; l'électrophorèse "
  "capillaire en atteint ici plus d'un million et demi, soit un gain de deux à trois ordres de "
  "grandeur. Deux raisons à cela : d'une part N est proportionnel à la tension appliquée, ici "
  "25 000 V contre 200 V en gel ; d'autre part le profil d'écoulement électro-osmotique est plat, "
  "et non parabolique, ce qui supprime la dispersion hydrodynamique. En pratique, l'efficacité "
  "réelle est inférieure (typiquement 10⁵ à 5 × 10⁵) en raison de l'injection de volume fini, de "
  "l'adsorption pariétale et de la dispersion thermique.\n"
  "e) L'anion est détecté parce que le flux électro-osmotique DOMINE sa mobilité propre. En "
  "valeur absolue, μ_eof = 8,00 × 10⁻⁴ contre |μ_ep| = 2,44 × 10⁻⁴ : le flux est 3,3 fois plus "
  "intense. L'anion « nage à contre-courant » mais est emporté par le courant global vers la "
  "cathode, où se trouve le détecteur. C'est la propriété la plus remarquable de "
  "l'électrophorèse capillaire en capillaire de silice nue : une injection unique permet "
  "d'analyser simultanément les cations (les plus rapides), les espèces neutres (au temps du "
  "FEO, mais non séparées entre elles) et les anions (les plus lents). Si l'on souhaitait "
  "inverser cet ordre, ou analyser des anions très mobiles qui sortiraient par l'anode, on "
  "inverserait le FEO en revêtant la paroi d'un polymère cationique."),

 ("Exercice 10 — Bilan de purification suivi par SDS-PAGE et densitométrie",
  "Une enzyme est purifiée à partir d'un extrait de germes de blé. À chaque étape, la "
  "concentration en protéines est dosée, l'activité enzymatique mesurée et la pureté estimée par "
  "densitométrie du gel de SDS-PAGE coloré au Coomassie.\n"
  "Étape 1 — Extrait brut              : 480 mg de protéines ; 9 600 U ; pureté 18 %\n"
  "Étape 2 — Précipitation (NH₄)₂SO₄   : 165 mg ; 7 900 U ; pureté 42 %\n"
  "Étape 3 — Échange d'ions            :  38 mg ; 6 100 U ; pureté 78 %\n"
  "Étape 4 — Exclusion stérique        : 12,5 mg ; 4 550 U ; pureté 96 %\n"
  "a) Calculer l'activité spécifique à chaque étape.\n"
  "b) Calculer le rendement et le facteur de purification cumulés.\n"
  "c) Vérifier la cohérence entre le facteur de purification et la pureté densitométrique.\n"
  "d) Quelle étape est la plus efficace ? Laquelle est la plus coûteuse en rendement ?\n"
  "e) Le gel de l'étape 4 montre, outre la bande majoritaire à 48 kDa, deux bandes mineures à "
  "96 kDa et 24 kDa. Proposer deux hypothèses et le moyen de trancher.",
  "a) Activité spécifique AS = activité totale / masse de protéines :\n"
  "   Étape 1 : 9 600/480 = 20,0 U·mg⁻¹\n"
  "   Étape 2 : 7 900/165 = 47,9 U·mg⁻¹\n"
  "   Étape 3 : 6 100/38 = 160,5 U·mg⁻¹\n"
  "   Étape 4 : 4 550/12,5 = 364,0 U·mg⁻¹\n"
  "b) Rendement = activité de l'étape / activité initiale × 100 :\n"
  "   Étape 1 : 100 %\n"
  "   Étape 2 : 7 900/9 600 = 82,3 %\n"
  "   Étape 3 : 6 100/9 600 = 63,5 %\n"
  "   Étape 4 : 4 550/9 600 = 47,4 %\n"
  "   Facteur de purification = AS de l'étape / AS initiale :\n"
  "   Étape 1 : 1,00 ×\n"
  "   Étape 2 : 47,9/20,0 = 2,39 ×\n"
  "   Étape 3 : 160,5/20,0 = 8,03 ×\n"
  "   Étape 4 : 364,0/20,0 = 18,2 ×\n"
  "   Bilan : on récupère 47 % de l'activité initiale avec une enzyme 18 fois plus pure. C'est un "
  "excellent résultat pour une purification en trois étapes.\n"
  "c) Cohérence avec la densitométrie. Si l'extrait brut contient 18 % d'enzyme et le produit "
  "final 96 %, le facteur d'enrichissement en masse vaut 96/18 = 5,33. Or le facteur de "
  "purification calculé sur l'activité spécifique est de 18,2. Les deux valeurs diffèrent d'un "
  "facteur 3,4 : il y a donc une incohérence APPARENTE qu'il faut savoir interpréter.\n"
  "   Trois explications possibles, non exclusives. Premièrement, la densitométrie au Coomassie "
  "surestime systématiquement la pureté d'un extrait brut : les centaines de protéines mineures "
  "présentes forment un fond diffus mal intégré, tandis que la ou les bandes majoritaires "
  "dominent l'image ; une pureté « estimée à 18 % » sur un extrait brut est en réalité une "
  "estimation très grossière, la valeur vraie étant probablement de 5 %. Avec 5 %, le facteur "
  "d'enrichissement deviendrait 96/5 = 19,2 — parfaitement cohérent avec 18,2. Deuxièmement, "
  "l'enzyme peut avoir été activée au cours de la purification, par élimination d'un inhibiteur "
  "endogène ou par dissociation d'un complexe inhibiteur, ce qui augmenterait l'AS au-delà du "
  "simple enrichissement. Troisièmement, la bande attribuée à l'enzyme dans l'extrait brut peut "
  "en réalité comigrer avec une protéine abondante différente, ce qui gonflerait artificiellement "
  "la pureté initiale. Conclusion méthodologique : le facteur de purification calculé sur "
  "l'activité spécifique est la grandeur FIABLE ; la densitométrie n'est qu'un indicateur "
  "qualitatif, particulièrement peu fiable sur les extraits complexes.\n"
  "d) Efficacité des étapes, mesurée par le gain de facteur de purification rapporté à la perte "
  "de rendement :\n"
  "   Étape 2 : FP × 2,39 pour 17,7 % de perte → 0,135 point de FP par point de perte\n"
  "   Étape 3 : FP × 3,36 (de 2,39 à 8,03) pour 18,8 % de perte supplémentaire → 0,179\n"
  "   Étape 4 : FP × 2,27 (de 8,03 à 18,2) pour 16,1 % de perte supplémentaire → 0,141\n"
  "   L'étape 3 (échange d'ions) est donc la plus efficace : elle apporte le plus fort gain de "
  "pureté pour un coût en rendement comparable aux autres. C'est cohérent avec la pratique : "
  "l'échange d'ions est réputé pour son excellent rapport résolution/capacité. Toutes les étapes "
  "coûtent entre 16 et 19 % de rendement ; aucune n'est anormalement destructrice. On notera que "
  "l'étape 4 (exclusion stérique) porte la pureté de 78 à 96 %, ce qui est son rôle classique "
  "d'étape de polissage — coûteuse en rendement mais indispensable pour éliminer les agrégats et "
  "les derniers contaminants.\n"
  "e) Bandes mineures à 96 kDa et 24 kDa, la bande principale étant à 48 kDa. Deux hypothèses "
  "s'imposent immédiatement, car 96 = 2 × 48 et 24 = 48/2.\n"
  "   Hypothèse 1 — Dimère et fragment protéolytique. La bande à 96 kDa serait un dimère de "
  "l'enzyme incomplètement dissocié, la bande à 24 kDa un produit de protéolyse. Test : chauffer "
  "l'échantillon plus longtemps et augmenter la concentration de réducteur ; si la bande à 96 kDa "
  "disparaît au profit de celle à 48 kDa, il s'agit bien d'un dimère lié par des ponts "
  "disulfure. Pour la protéolyse, refaire la purification avec un cocktail complet d'inhibiteurs "
  "de protéases et vérifier si la bande à 24 kDa diminue.\n"
  "   Hypothèse 2 — Contaminants indépendants. Il pourrait s'agir de deux protéines distinctes "
  "copurifiées par coïncidence de propriétés. Test : les exciser et les identifier par "
  "spectrométrie de masse après digestion trypsique en gel — c'est la méthode décisive.\n"
  "   Moyen de trancher le plus direct : réaliser un Western blot avec un anticorps dirigé contre "
  "l'enzyme. Si les trois bandes sont reconnues, elles dérivent toutes de l'enzyme (dimère, "
  "monomère, fragment). Si seule la bande à 48 kDa est reconnue, les deux autres sont des "
  "contaminants. Un contrôle complémentaire consiste à comparer les profils réduit et non "
  "réduit."),
]

# =============================================================================
# TD — PARTIE C : QCM, 20 questions a 5 propositions
# =============================================================================
QCM = [
 ("La vitesse de migration d'une particule chargée en électrophorèse, en régime permanent, est "
  "donnée par :",
  ["v = qE/(6πηr)", "v = 6πηr/(qE)", "v = qE·6πηr", "v = q/(E·6πηr)", "v = E/(q·6πηr)"], 0,
  "L'équilibre entre la force électrique F = qE et la force de friction de Stokes F = 6πηr·v "
  "donne immédiatement v = qE/(6πηr). La vitesse croît avec la charge et le champ, et décroît "
  "avec la taille et la viscosité."),

 ("La mobilité électrophorétique μ est définie par :",
  ["μ = v/E", "μ = v·E", "μ = E/v", "μ = v/q", "μ = q·E"], 0,
  "La mobilité est la vitesse rapportée au champ appliqué : μ = v/E = q/(6πηr). C'est une "
  "grandeur intrinsèque de l'espèce dans un milieu donné, indépendante de la tension et de la "
  "longueur du support. Son unité SI est le m²·V⁻¹·s⁻¹."),

 ("En solution libre, deux fragments d'ADN double brin de 200 pb et de 5 000 pb :",
  ["migrent à la même vitesse car leur rapport charge/masse est identique",
   "se séparent nettement, le plus petit migrant le plus vite",
   "se séparent, le plus grand migrant le plus vite",
   "ne migrent pas du tout car l'ADN est globalement neutre",
   "migrent en sens opposés selon leur taille"], 0,
  "Le squelette phosphodiester porte une charge négative par nucléotide, pour une masse constante "
  "d'environ 330 g·mol⁻¹ : le rapport charge/masse est rigoureusement indépendant de la longueur. "
  "C'est le tamisage par le gel, et lui seul, qui rend la séparation possible."),

 ("La puissance dissipée par effet Joule dans une cuve d'électrophorèse vaut :",
  ["P = U·I = R·I²", "P = U/I", "P = U·I²", "P = I/R", "P = U²·R"], 0,
  "La loi de Joule s'écrit P = U·I ; combinée à la loi d'Ohm U = R·I, elle donne également "
  "P = R·I² = U²/R. C'est cette dissipation thermique qui limite en pratique toutes les "
  "électrophorèses et provoque le sourire des bandes."),

 ("Une protéine dont le point isoélectrique vaut 5,2 est placée dans un tampon à pH 8,6. Elle :",
  ["porte une charge nette négative et migre vers l'anode",
   "porte une charge nette positive et migre vers la cathode",
   "porte une charge nette nulle et ne migre pas",
   "précipite systématiquement dans ces conditions",
   "migre vers la cathode puis change de sens"], 0,
  "Lorsque le pH du milieu est supérieur au pI, les fonctions acides sont déprotonées et les "
  "fonctions basiques peu protonées : la charge nette est négative et la protéine migre vers "
  "l'anode, l'électrode positive. C'est la règle générale de l'électrophorèse de zone des "
  "protéines à pH 8,6."),

 ("Pour séparer des fragments d'ADN de 100 à 800 pb, la concentration d'agarose la plus adaptée "
  "est :",
  ["2,0 %", "0,3 %", "0,5 %", "0,7 %", "5,0 %"], 0,
  "Un gel à 2,0 % résout de façon optimale la gamme 0,1 à 2 kb. Les gels très dilués (0,3 à "
  "0,7 %) sont réservés aux grands fragments et laisseraient les petits fragments migrer groupés "
  "près du front. Une concentration de 5 % est impraticable en agarose ordinaire."),

 ("La différence essentielle entre le tampon TAE et le tampon TBE est que :",
  ["le TBE a un pouvoir tampon plus élevé mais son borate inhibe les enzymes",
   "le TAE a un pouvoir tampon plus élevé que le TBE",
   "le TAE se conserve moins longtemps que le TBE",
   "le TBE fait migrer l'ADN plus vite que le TAE",
   "le TAE contient du borate et le TBE de l'acétate"], 0,
  "Le pKa du borate (9,24) est proche du pH de travail, d'où un pouvoir tampon élevé permettant "
  "des migrations longues. Mais le borate forme des complexes avec les diols cis et inhibe "
  "ligases et polymérases : il est proscrit lorsque le fragment doit être récupéré pour un "
  "clonage. On préfère alors le TAE."),

 ("Dans le système de Laemmli, le gel de concentration a pour caractéristiques :",
  ["4 à 5 % de polyacrylamide à pH 6,8", "12 à 15 % de polyacrylamide à pH 8,8",
   "4 à 5 % de polyacrylamide à pH 8,8", "12 à 15 % de polyacrylamide à pH 6,8",
   "1 % d'agarose à pH 8,3"], 0,
  "Le gel de concentration est très peu réticulé (4 à 5 %) pour n'exercer aucun tamisage, et son "
  "pH de 6,8 est essentiel : il maintient la glycine sous forme zwitterionique de faible "
  "mobilité, condition nécessaire à l'effet d'empilement isotachophorétique."),

 ("L'effet d'empilement (stacking) dans le système de Laemmli résulte de :",
  ["une isotachophorèse transitoire entre l'ion chlorure meneur et la glycine traînante",
   "la simple différence de porosité entre les deux gels",
   "l'action du SDS sur les protéines",
   "la présence de glycérol dans le tampon de charge",
   "un gradient de température dans le gel"], 0,
  "À pH 6,8, la glycine est zwitterionique et de très faible mobilité (ion traînant) tandis que "
  "le chlorure est très mobile (ion meneur). Les protéines, de mobilité intermédiaire, sont "
  "prises entre les deux et le champ s'auto-ajuste pour les rassembler en un disque de quelques "
  "dizaines de micromètres."),

 ("Le SDS se fixe sur les protéines dénaturées dans un rapport massique d'environ :",
  ["1,4 g de SDS par gramme de protéine", "0,1 g de SDS par gramme de protéine",
   "10 g de SDS par gramme de protéine", "1 molécule de SDS par protéine",
   "un rapport variable selon la charge de la protéine"], 0,
  "Ce rapport de 1,4 g·g⁻¹, soit environ une molécule de SDS pour deux résidus d'acides aminés, "
  "est remarquablement constant. Il masque la charge intrinsèque et confère à toutes les "
  "protéines le même rapport charge/masse : la séparation ne dépend plus alors que du tamisage, "
  "donc de la masse molaire."),

 ("Dans une SDS-PAGE, la relation exploitée pour déterminer une masse molaire est :",
  ["log₁₀(M) = a − b·Rf", "M = a − b·Rf", "M = a·Rf²", "Rf = a·M + b", "log₁₀(Rf) = a − b·M"], 0,
  "La distance de migration varie linéairement avec le logarithme décimal de la masse dans le "
  "domaine de linéarité, approximativement 0,15 < Rf < 0,85. La masse de l'inconnu doit être "
  "interpolée, jamais extrapolée hors de la gamme des marqueurs."),

 ("En focalisation isoélectrique, une protéine cesse de migrer lorsque :",
  ["le pH local devient égal à son point isoélectrique",
   "elle atteint le fond du gel", "sa charge devient maximale",
   "le champ électrique est coupé uniquement",
   "elle rencontre le front de bleu de bromophénol"], 0,
  "Au pH égal au pI, la charge nette de la protéine s'annule et la force électrique disparaît. Le "
  "processus est auto-correcteur : toute molécule qui diffuse hors de sa bande se recharge et est "
  "ramenée à sa position d'équilibre. C'est pourquoi la résolution s'améliore avec le temps."),

 ("L'urée employée dans les tampons de focalisation isoélectrique ne doit jamais être chauffée "
  "au-delà de 30 °C car :",
  ["elle libère de l'isocyanate qui carbamyle les protéines et décale leur pI",
   "elle précipiterait immédiatement", "elle deviendrait un détergent ionique",
   "elle dissoudrait le gel de polyacrylamide", "elle ferait varier le pH de plusieurs unités"], 0,
  "La décomposition thermique de l'urée produit du cyanate, qui réagit avec les fonctions amine "
  "libres pour former des dérivés carbamylés. Le pI est alors décalé et l'on observe sur la carte "
  "2D des chaînes horizontales d'artefacts régulièrement espacées, caractéristiques."),

 ("Lors du montage d'un sandwich de transfert pour un Western blot, la membrane doit être placée :",
  ["du côté anodique par rapport au gel", "du côté cathodique par rapport au gel",
   "au-dessus du papier Whatman côté cathode", "entre les deux éponges sans contact avec le gel",
   "peu importe, le transfert est bidirectionnel"], 0,
  "Les complexes SDS-protéine sont chargés négativement et migrent vers l'anode. La membrane doit "
  "donc se trouver sur leur trajet, c'est-à-dire du côté anodique du gel. Une inversion envoie "
  "les protéines dans le tampon : c'est l'erreur la plus coûteuse du protocole."),

 ("Une membrane de PVDF doit obligatoirement être prémouillée dans :",
  ["le méthanol pur pendant 30 secondes", "l'eau distillée pendant 10 minutes",
   "le tampon de transfert froid uniquement", "une solution de lait 5 %",
   "l'acide acétique 5 %"], 0,
  "Le PVDF est fortement hydrophobe et n'est pas mouillé par l'eau. Sans activation au méthanol, "
  "la membrane flotte et aucune protéine ne s'y fixe. Elle ne doit ensuite plus jamais sécher "
  "avant la fin de la détection, sous peine de devoir être réactivée."),

 ("La saturation d'une membrane par du lait écrémé à 5 % est PROSCRITE lorsque l'on recherche :",
  ["une phosphoprotéine avec un anticorps anti-phospho",
   "une protéine de haute masse molaire", "une protéine membranaire",
   "une protéine végétale", "une protéine peu abondante"], 0,
  "Le lait contient de la caséine, qui est une phosphoprotéine, ainsi que de la phosphatase "
  "alcaline endogène et de la biotine. Il produit un fond massif avec les anticorps anti-phospho "
  "et est incompatible avec les systèmes streptavidine-biotine. On sature alors en BSA 5 %."),

 ("En électrophorèse bidimensionnelle, l'ordre des deux dimensions est :",
  ["focalisation isoélectrique puis SDS-PAGE", "SDS-PAGE puis focalisation isoélectrique",
   "deux SDS-PAGE de pourcentages différents", "chromatographie puis SDS-PAGE",
   "focalisation isoélectrique puis électrophorèse d'agarose"], 0,
  "La première dimension sépare selon le pI sur bandelette IPG, la seconde selon la masse molaire "
  "en SDS-PAGE. L'ordre inverse est impossible : le SDS, détergent anionique, détruirait le "
  "gradient de pH et masquerait la charge propre des protéines."),

 ("L'électrophorèse capillaire autorise des champs de 200 à 600 V·cm⁻¹ parce que :",
  ["le rapport surface/volume élevé du capillaire évacue très efficacement la chaleur",
   "le tampon employé ne conduit pas le courant",
   "la silice est un isolant électrique parfait",
   "les tensions élevées ne produisent pas d'effet Joule",
   "le capillaire est systématiquement plongé dans l'azote liquide"], 0,
  "Un capillaire de 50 µm de diamètre présente un rapport surface/volume environ quarante fois "
  "supérieur à celui d'un gel plan, et la chaleur ne parcourt que 25 µm pour atteindre la paroi. "
  "L'évacuation thermique est donc excellente, ce qui autorise des champs trente à cinquante fois "
  "plus intenses et des efficacités de 10⁵ à 10⁶ plateaux."),

 ("L'électrophorèse en champ pulsé (PFGE) est nécessaire au-delà d'environ 50 kb parce que :",
  ["en champ constant les grandes molécules s'orientent et migrent toutes à la même vitesse",
   "les grandes molécules d'ADN ne sont plus chargées",
   "l'agarose fond au contact des grandes molécules",
   "les grands fragments migrent vers la cathode",
   "le bromure d'éthidium ne s'intercale plus au-delà de 50 kb"], 0,
  "Au-delà de 20 à 50 kb, l'ADN entre en régime de reptation orientée : la molécule s'aligne "
  "complètement sur le champ, progresse comme une aiguille et sa mobilité cesse de dépendre de sa "
  "longueur. L'alternance périodique de direction impose une réorientation dont la durée croît "
  "avec la taille, ce qui restaure la séparation."),

 ("Dans un extrait protéique de feuille, la protéine très largement majoritaire est :",
  ["la grande sous-unité de la Rubisco (≈ 55 kDa)", "la β-actine (42 kDa)",
   "la sérum-albumine (66 kDa)", "le lysozyme (14 kDa)", "la GAPDH (36 kDa)"], 0,
  "La Rubisco représente 30 à 60 % des protéines solubles d'une feuille, ce qui en fait la "
  "protéine la plus abondante de la biosphère. Sa grande sous-unité (LSU, 55 kDa) et sa petite "
  "sous-unité (SSU, 14 kDa) saturent le gel et masquent les protéines minoritaires — d'où le "
  "recours fréquent à une déplétion préalable en protéomique végétale."),
]

# -----------------------------------------------------------------------------
# Les propositions sont redigees ci-dessus avec la reponse exacte en premiere
# position, pour la lisibilite de la source. On applique ici une permutation
# DETERMINISTE (graine fixe) afin que la bonne reponse ne soit pas toujours la
# proposition A dans les documents produits. Le resultat est donc stable d'une
# execution a l'autre : les corriges imprimes restent valides.
# -----------------------------------------------------------------------------
def _melanger_qcm(items, graine: int = 20266):
    """Permute les propositions de chaque QCM et met a jour l'index correct."""
    import random
    rng = random.Random(graine)
    sortie = []
    for question, props, ok, just in items:
        bonne = props[ok]
        melange = list(props)
        rng.shuffle(melange)
        sortie.append((question, melange, melange.index(bonne), just))
    return sortie


QCM = _melanger_qcm(QCM)

BAREME_QCM = ("Barème du QCM : 20 questions à réponse unique. Réponse juste : +1 point. Réponse "
              "fausse : −0,25 point (pénalité anti-hasard). Absence de réponse : 0 point. Note "
              "plancher fixée à 0. Note du QCM ramenée sur 20. Durée conseillée : 30 minutes, soit "
              "90 secondes par question. Documents et calculatrice programmable non autorisés ; "
              "calculatrice simple tolérée.")

BAREME_TD = [
 ("Partie A — Questions de synthèse", "10 questions × 2 points", "20 points",
  "Exactitude scientifique 50 % · structure et rigueur de l'argumentation 30 % · usage du "
  "vocabulaire électrophorétique normalisé et des unités SI 20 %."),
 ("Partie B — Exercices de calcul", "10 exercices × 4 points", "40 points",
  "Formule littérale posée 1 pt · application numérique avec unités 1,5 pt · chiffres "
  "significatifs et arrondi 0,5 pt · interprétation critique du résultat 1 pt. Toute valeur "
  "numérique sans unité est sanctionnée de 0,5 pt."),
 ("Partie C — QCM", "20 questions × 1 point (−0,25 si faux)", "20 points",
  "Correction automatisée ; discussion collective des distracteurs en séance."),
 ("Total", "—", "80 points ramenés à 20",
  "Note de TD comptant pour 20 % de la note du module (contrôle continu CC1)."),
]

# =============================================================================
# TP — 3 seances de 3 h dimensionnees pour 5 binomes (10 etudiants)
# =============================================================================
TP = [
{
 "num": 1,
 "titre": "Électrophorèse sur gel d'agarose : ADN plasmidique, produits de PCR et ARN totaux",
 "duree": "3 heures",
 "objectifs": [
   "Préparer un gel d'agarose de concentration adaptée à la gamme de tailles à séparer et monter "
   "correctement une cuve horizontale de type submarine.",
   "Déposer des échantillons additionnés de tampon de charge et conduire une migration à un champ "
   "électrique maîtrisé, en respectant les règles de sécurité électrique.",
   "Construire une droite d'étalonnage log₁₀(taille) = f(Rf) à partir d'une échelle de masse "
   "moléculaire et en déduire la taille d'amplicons inconnus.",
   "Identifier les conformères d'un plasmide non digéré et démontrer expérimentalement la "
   "nécessité de la linéarisation pour toute détermination de taille.",
   "Évaluer l'intégrité d'une préparation d'ARN totaux et calculer le rapport 28S/18S (ou 25S/18S "
   "chez les végétaux).",
   "Diagnostiquer les anomalies de migration observées et en proposer la correction.",
 ],
 "materiel_commun": [
   ("Cuve horizontale d'électrophorèse avec plateau et peignes 8 à 12 dents", "1 par binôme"),
   ("Générateur de courant continu 300 V / 400 mA avec couvercle de sécurité", "1 pour 2 binômes"),
   ("Micropipettes P2, P20, P200, P1000 étalonnées + cônes filtres", "1 jeu par binôme"),
   ("Fiole d'Erlenmeyer 250 mL en verre borosilicaté", "2 par binôme"),
   ("Four à micro-ondes 800 W", "1 commun à la salle"),
   ("Balance de précision 0,01 g", "1 pour 2 binômes"),
   ("Éprouvettes graduées 50 et 100 mL", "2 par binôme"),
   ("Portoirs et microtubes 1,5 mL stériles", "1 portoir + 20 tubes par binôme"),
   ("Gants nitrile jetables (taille au choix)", "1 boîte par binôme"),
   ("Transilluminateur à lumière bleue 470 nm avec écran orange, ou table UV 312 nm avec "
    "écran facial anti-UV", "1 pour 5 binômes, en salle de révélation"),
   ("Système d'imagerie de gels avec caméra CCD et logiciel de densitométrie", "1 commun"),
   ("Règle graduée au millimètre et calculatrice scientifique", "1 par binôme"),
   ("Bain-marie ou bloc chauffant à 65 °C", "1 pour 2 binômes"),
   ("Microcentrifugeuse de paillasse 13 000 g", "1 pour 2 binômes"),
   ("Chronomètre", "1 par binôme"),
 ],
 "reactifs": [
   ("Agarose de biologie moléculaire (low EEO)", "1,5 g par binôme", "10 g"),
   ("Tampon TAE 50× (Tris base 242 g·L⁻¹, acide acétique 57,1 mL·L⁻¹, EDTA 0,5 M pH 8,0 "
    "100 mL·L⁻¹)", "20 mL par binôme", "150 mL"),
   ("Tampon TBE 10× (Tris 890 mM, acide borique 890 mM, EDTA 20 mM, pH 8,3)", "15 mL par binôme",
    "100 mL"),
   ("GelRed 10 000× dans le DMSO (agent intercalant non mutagène)", "10 µL par binôme", "60 µL"),
   ("Tampon de charge 6× (bleu de bromophénol 0,25 %, xylène cyanol 0,25 %, glycérol 30 %, "
    "EDTA 10 mM)", "50 µL par binôme", "400 µL"),
   ("Échelle d'ADN 1 kb (0,5 µg·µL⁻¹, 13 bandes de 250 pb à 10 kb)", "12 µL par binôme", "80 µL"),
   ("Échelle d'ADN 100 pb (0,5 µg·µL⁻¹)", "8 µL par binôme", "50 µL"),
   ("Plasmide pUC19 non digéré (100 ng·µL⁻¹)", "10 µL par binôme", "60 µL"),
   ("Plasmide pUC19 linéarisé par EcoRI (100 ng·µL⁻¹)", "10 µL par binôme", "60 µL"),
   ("Digestion pUC19 par HindIII + PstI (100 ng·µL⁻¹)", "10 µL par binôme", "60 µL"),
   ("Produits de PCR inconnus codés P1 à P5 (50 ng·µL⁻¹, tailles comprises entre 350 et 4 500 pb)",
    "15 µL par binôme", "5 flacons de 20 µL codés"),
   ("ARN totaux d'épinard, préparation intacte (500 ng·µL⁻¹, en tampon sans nucléase)",
    "8 µL par binôme", "50 µL"),
   ("ARN totaux d'épinard, préparation partiellement dégradée (500 ng·µL⁻¹)", "8 µL par binôme",
    "50 µL"),
   ("Tampon de charge ARN dénaturant (formamide 95 %, EDTA 0,5 mM, bleu de bromophénol)",
    "30 µL par binôme", "200 µL"),
   ("Eau ultrapure exempte de nucléase (type I)", "50 mL par binôme", "500 mL"),
   ("Solution de décontamination RNase (commerciale)", "5 mL par binôme", "50 mL"),
 ],
 "securite": [
   "SÉCURITÉ ÉLECTRIQUE — Le générateur délivre jusqu'à 300 V dans un liquide conducteur. Le "
   "couvercle de la cuve doit être en place et verrouillé AVANT tout branchement. Le générateur "
   "doit être arrêté et les câbles débranchés AVANT toute intervention sur la cuve, y compris le "
   "simple ajout de tampon. Appliquer la règle de la main unique : garder une main dans le dos "
   "lors de toute manipulation à proximité du montage sous tension.",
   "AGENT INTERCALANT — Le GelRed est un agent liant l'ADN, non mutagène au test d'Ames mais à "
   "manipuler avec gants nitrile. Si le bromure d'éthidium est employé en remplacement, il est "
   "mutagène avéré : double paire de gants, paillasse dédiée signalée, collecte intégrale des "
   "déchets (gels, tampons, cônes, gants) en filière « déchets mutagènes ». Aucun rejet à l'évier.",
   "RAYONNEMENT ULTRAVIOLET — Le rayonnement UV 254 à 312 nm est kératogène (kératoconjonctivite "
   "aiguë) et cancérogène cutané. Ne jamais regarder directement la source ni exposer la peau. "
   "Utiliser impérativement l'écran de protection ou un écran facial anti-UV homologué. Préférer, "
   "lorsqu'il est disponible, le transilluminateur à lumière bleue 470 nm, sans risque.",
   "AGAROSE FONDU — La solution d'agarose sort du four à micro-ondes à plus de 90 °C et peut "
   "entrer en surébullition brutale (bumping) : porter des gants isolants, agiter par mouvements "
   "circulaires en tenant la fiole par le col et jamais par le fond, ne jamais chauffer la fiole "
   "bouchée, et ne jamais se pencher au-dessus de l'ouverture.",
   "ACIDE BORIQUE (TBE) — L'acide borique est classé toxique pour la reproduction (catégorie 1B). "
   "Manipuler la solution mère 10× avec gants ; la pesée de la poudre est réservée à l'enseignant, "
   "sous hotte.",
   "RNases — Les ribonucléases cutanées sont extrêmement stables et actives. Le port de gants est "
   "obligatoire et permanent pour toute manipulation d'ARN ; les gants sont changés dès qu'ils ont "
   "touché une surface non décontaminée. Utiliser exclusivement les cônes filtres et l'eau sans "
   "nucléase du poste ARN.",
   "DÉCHETS — Les gels et tampons contenant l'agent intercalant sont collectés dans le conteneur "
   "identifié « déchets ADN / intercalants ». Les cônes et microtubes vont dans le conteneur "
   "« déchets solides de biologie moléculaire ». Aucun gel ne doit être jeté avec les ordures "
   "ménagères.",
 ],
 "protocole": [
   ("Étape 1 — Préparation des tampons et coulage des gels (35 min)",
    ["Préparer 500 mL de TAE 1× par dilution au 1/50 de la solution mère TAE 50× dans de l'eau "
     "ultrapure : prélever 10 mL de TAE 50× à l'éprouvette et compléter à 500 mL. Homogénéiser par "
     "retournements. Vérifier le pH au papier indicateur : 8,3 ± 0,2.",
     "Gel A (analyse d'ADN, 1,0 %) : peser 0,50 g d'agarose dans une fiole de 250 mL, ajouter "
     "50 mL de TAE 1×, agiter par rotation.",
     "Gel B (analyse d'ARN, 1,2 %) : peser 0,60 g d'agarose dans une seconde fiole, ajouter 50 mL "
     "de TAE 1× préparé avec de l'eau sans nucléase.",
     "Chauffer chaque fiole au four à micro-ondes à puissance moyenne, par séquences de 30 s "
     "entrecoupées d'agitations circulaires, jusqu'à dissolution TOTALE. Contrôler à contre-jour : "
     "aucun grain ni fibrille translucide ne doit subsister. Compter environ 2 min au total.",
     "Compenser l'évaporation : peser la fiole après chauffage et rétablir la masse initiale avec "
     "de l'eau ultrapure chaude.",
     "Laisser refroidir jusqu'à 55–60 °C ; la fiole doit pouvoir être tenue quelques secondes en "
     "main gantée. Cette étape est indispensable : verser un agarose trop chaud déforme le plateau "
     "et dégrade l'intercalant.",
     "Ajouter 2,5 µL de GelRed 10 000× dans chaque fiole, homogénéiser par rotation lente SANS "
     "créer de bulles.",
     "Sceller les extrémités du plateau (ruban adhésif ou cales), poser le peigne à 1 mm du fond "
     "et couler l'agarose. Éliminer immédiatement les bulles éventuelles à l'aide d'une pointe de "
     "cône propre.",
     "Laisser prendre 30 min à température ambiante, sans déplacer le plateau. Le gel est prêt "
     "lorsqu'il est uniformément opalescent et ferme au toucher (avec un gant).",
     "Retirer le peigne en le tirant VERTICALEMENT et lentement, pour ne pas déchirer les puits. "
     "Retirer les cales, placer le plateau dans la cuve, orientation des puits du côté CATHODE "
     "(noir) — l'ADN migre vers l'anode rouge.",
     "Recouvrir de TAE 1× jusqu'à 3 à 5 mm au-dessus de la surface du gel. Vérifier que les puits "
     "sont totalement immergés."]),
   ("Étape 2 — Préparation et dépôt des échantillons d'ADN (30 min)",
    ["Établir le plan de charge du gel A sur le cahier de laboratoire AVANT toute manipulation. "
     "Piste 1 : échelle 1 kb (5 µL). Piste 2 : pUC19 non digéré. Piste 3 : pUC19 linéarisé EcoRI. "
     "Piste 4 : pUC19 digéré HindIII + PstI. Pistes 5 à 7 : trois produits de PCR inconnus. "
     "Piste 8 : échelle 100 pb. Un plan de charge non écrit est la première cause de résultats "
     "ininterprétables.",
     "Pour chaque échantillon d'ADN : dans un microtube, mélanger 5 µL d'échantillon et 1 µL de "
     "tampon de charge 6×. Homogénéiser par aspiration-refoulement doux, sans vortexer, puis "
     "centrifuger 3 s pour rassembler le liquide au fond.",
     "Préparer l'échelle : 5 µL d'échelle 1 kb prête à l'emploi (déjà additionnée de tampon de "
     "charge par le fournisseur), et de même pour l'échelle 100 pb.",
     "Technique de dépôt : régler la P20 sur le volume exact, prélever sans bulle, positionner la "
     "pointe du cône JUSTE au-dessus du puits — 1 à 2 mm — sans jamais toucher le fond ni les "
     "parois. Appuyer LENTEMENT et régulièrement sur le piston, en s'appuyant les coudes sur la "
     "paillasse pour stabiliser la main. La colonne colorée doit descendre et s'étaler au fond du "
     "puits. Relâcher le piston seulement APRÈS avoir retiré le cône du puits, sinon l'échantillon "
     "est réaspiré.",
     "En cas de perforation d'un puits, ne pas insister : noter l'incident au cahier et utiliser "
     "le puits suivant.",
     "Refermer le couvercle de la cuve en respectant le code couleur (rouge sur rouge, noir sur "
     "noir), puis brancher au générateur."]),
   ("Étape 3 — Migration du gel d'ADN et préparation du gel d'ARN (45 min)",
    ["Régler le générateur à 100 V. La distance entre électrodes étant d'environ 15 cm sur les "
     "cuves de la salle, le champ est de 100/15 = 6,7 V·cm⁻¹, conforme à la recommandation de 5 à "
     "10 V·cm⁻¹.",
     "Mettre sous tension et VÉRIFIER IMMÉDIATEMENT la formation de fines bulles aux deux "
     "électrodes : leur absence signale un circuit ouvert (mauvais contact, tampon insuffisant). "
     "Noter l'intensité affichée au cahier de laboratoire : elle doit se situer entre 40 et 80 mA "
     "en TAE 1×.",
     "Calculer et noter la puissance dissipée P = U × I. Elle doit rester inférieure à 8 W.",
     "Laisser migrer 40 à 50 min, jusqu'à ce que le front de bleu de bromophénol ait parcouru les "
     "deux tiers du gel. Ne jamais ouvrir la cuve pendant la migration.",
     "Pendant la migration, préparer les échantillons d'ARN sur le poste dédié, avec des gants "
     "neufs et des cônes filtres. Dans deux microtubes : 4 µL d'ARN (intact ou dégradé) + 10 µL de "
     "tampon de charge formamide.",
     "Dénaturer 5 min à 65 °C au bloc chauffant, puis refroidir IMMÉDIATEMENT dans la glace "
     "pendant 2 min. Le refroidissement brutal empêche la renaturation des structures secondaires. "
     "Centrifuger 3 s.",
     "Charger le gel B avec les deux échantillons d'ARN et migrer à 80 V pendant 30 min.",
     "Profiter du temps de migration pour tracer sur le cahier le plan de charge définitif, "
     "reporter les valeurs de tension et d'intensité, et préparer le tableau de mesure des "
     "distances."]),
   ("Étape 4 — Révélation, imagerie et documentation (25 min)",
    ["Couper le générateur, débrancher les câbles, PUIS seulement ouvrir la cuve.",
     "Retirer le plateau en l'inclinant pour égoutter, puis faire glisser délicatement le gel sur "
     "le plateau du transilluminateur. Le gel est fragile : le manipuler à plat, avec des gants, "
     "sans jamais le soulever par un coin.",
     "Allumer le transilluminateur à lumière bleue et observer à travers l'écran orange. Si l'on "
     "emploie une table UV, mettre l'écran facial anti-UV et limiter l'exposition à moins d'une "
     "minute.",
     "Acquérir l'image sur le système d'imagerie en format BRUT 16 bits non compressé (TIFF), en "
     "réalisant une série de temps d'exposition croissants. Retenir l'image la plus intense NE "
     "PRÉSENTANT AUCUN PIXEL SATURÉ : le logiciel signale la saturation par une surbrillance.",
     "Inclure impérativement dans le champ de l'image une règle graduée ou un repère d'échelle.",
     "Enregistrer l'image sous un nom explicite comportant la date, le numéro de binôme et la "
     "nature du gel. Conserver l'image brute : elle constitue la donnée primaire et ne doit jamais "
     "être écrasée par une version retouchée.",
     "Répéter l'opération pour le gel d'ARN."]),
   ("Étape 5 — Exploitation quantitative (30 min)",
    ["Sur l'image imprimée ou à l'écran, mesurer au millimètre près, depuis le bord inférieur du "
     "puits jusqu'au centre de chaque bande : la distance de migration de chaque bande de "
     "l'échelle, celle du front de bleu de bromophénol, et celle de chaque bande inconnue.",
     "Calculer les rapports frontaux Rf = d_bande / d_front pour toutes les bandes.",
     "Reporter log₁₀(taille en pb) en ordonnée en fonction du Rf en abscisse pour les bandes de "
     "l'échelle. Tracer la droite de régression et calculer le coefficient de détermination r². "
     "Un r² inférieur à 0,99 impose de revoir les mesures ou de restreindre le domaine à "
     "0,15 < Rf < 0,85.",
     "Interpoler la taille des trois produits de PCR inconnus. Arrondir à deux chiffres "
     "significatifs et exprimer en kb ou en pb selon l'ordre de grandeur.",
     "Comparer les trois pistes de pUC19 : non digéré, linéarisé et doublement digéré. Identifier "
     "les conformères sur la piste non digérée en s'appuyant sur la position de la forme linéaire "
     "de 2 686 pb, connue.",
     "Sur le gel d'ARN, mesurer par densitométrie l'intensité intégrée des bandes 25S et 18S et "
     "calculer le rapport. Comparer les deux préparations."]),
   ("Étape 6 — Nettoyage et rangement (15 min)",
    ["Éliminer les gels dans le conteneur « déchets ADN / intercalants ».",
     "Récupérer le tampon de migration dans le bidon prévu ; il peut être réutilisé deux fois au "
     "maximum pour des gels d'enseignement, à condition d'être identifié et daté.",
     "Rincer les cuves, plateaux et peignes à l'eau distillée, puis les laisser sécher retournés "
     "sur du papier absorbant. Ne jamais utiliser de détergent abrasif sur les cuves en "
     "polycarbonate : elles se fissureraient.",
     "Éliminer cônes et microtubes dans le conteneur de déchets solides.",
     "Décontaminer la paillasse et les micropipettes du poste ARN avec la solution anti-RNases.",
     "Reporter au cahier de laboratoire les incidents éventuels et faire viser la page par "
     "l'enseignant avant de quitter la salle."]),
 ],
 "resultats": [
   "Une image de gel d'ADN en format brut, non retouchée, montrant huit pistes lisibles avec une "
   "échelle de taille exploitable sur toute sa gamme et un front de migration rectiligne.",
   "Un tableau complet des distances de migration, des Rf et des logarithmes des tailles pour "
   "toutes les bandes de l'échelle.",
   "Une droite d'étalonnage log₁₀(taille) = a + b·Rf avec son équation, son coefficient de "
   "détermination r² et son domaine de validité explicitement indiqué.",
   "La taille interpolée des trois produits de PCR inconnus, exprimée avec deux chiffres "
   "significatifs et assortie d'une incertitude estimée.",
   "L'identification argumentée des trois conformères du plasmide pUC19 non digéré, en référence "
   "à la position de la forme linéaire de 2 686 pb.",
   "Une image du gel d'ARN et le calcul du rapport 25S/18S pour les deux préparations, avec une "
   "conclusion motivée sur leur qualité respective.",
   "Un relevé des paramètres électriques (tension, intensité, puissance calculée) et de la durée "
   "de migration.",
 ],
 "questions": [
   "Rappeler pourquoi l'ADN double brin ne peut pas être séparé selon sa taille en solution libre, "
   "et expliquer le rôle exact du gel d'agarose.",
   "Établir l'équation de votre droite d'étalonnage et discuter la valeur de r². Le domaine de "
   "linéarité observé correspond-il à celui annoncé dans le cours ?",
   "Donner la taille des trois amplicons inconnus. Estimer l'incertitude sur ces valeurs et "
   "justifier votre estimation.",
   "Sur la piste de pUC19 non digéré, combien de bandes observez-vous ? Les identifier et "
   "expliquer pourquoi la forme superenroulée migre plus vite que la forme linéaire de même masse.",
   "Un camarade affirme avoir mesuré la taille de pUC19 non digéré en l'interpolant sur "
   "l'échelle : il trouve 1 900 pb. Expliquer pourquoi cette valeur est fausse et quelle est la "
   "démarche correcte.",
   "La digestion HindIII + PstI de pUC19 devait produire deux fragments. Combien en observez-vous ? "
   "La somme de leurs tailles correspond-elle à celle du plasmide ? Commenter.",
   "Calculer le champ électrique appliqué et la puissance dissipée. Estimer l'énergie thermique "
   "produite pendant toute la migration et l'élévation de température qui en résulterait si le "
   "tampon (volume mesuré) l'absorbait intégralement.",
   "Comparer les deux préparations d'ARN. Calculer les rapports 25S/18S et conclure sur leur "
   "qualité. Laquelle utiliseriez-vous pour une RT-qPCR ? Justifier.",
   "Vous observez sur votre gel une bande supplémentaire près du front, en dessous de 100 pb, dans "
   "les pistes de PCR. Quelles sont les deux hypothèses possibles et comment trancher ?",
   "Vous devez maintenant séparer deux amplicons de 280 et 320 pb. Le protocole de ce TP "
   "convient-il ? Proposer et justifier chiffrement un protocole modifié.",
 ],
 "organisation": ("La séance repose sur un parallélisme complet : chaque binôme dispose de sa "
                  "propre cuve et coule ses deux gels, de sorte que les dix étudiants travaillent "
                  "simultanément sans attente. Les seuls équipements partagés sont le four à "
                  "micro-ondes, la balance et le poste de révélation. Pour éviter la file "
                  "d'attente au micro-ondes, l'enseignant impose un ordre de passage par numéro de "
                  "binôme (2 min chacun, soit 10 min au total pour les cinq binômes) : pendant "
                  "l'attente, les binômes préparent leur plan de charge et leurs échantillons. "
                  "Chaque binôme reçoit un produit de PCR inconnu différent, codé P1 à P5, ce qui "
                  "permet une mise en commun instructive en fin de séance : les cinq binômes "
                  "reportent leurs résultats sur un tableau commun et l'enseignant révèle les "
                  "tailles réelles, ce qui donne une estimation collective de la justesse de la "
                  "méthode. La révélation, opération courte (3 min par gel), se fait par rotation "
                  "de binômes accompagnés à la salle d'imagerie pendant que les autres exploitent "
                  "leurs mesures. Chronologie indicative : 0 h 00 accueil, consignes de sécurité et "
                  "interrogation orale d'entrée (10 min) ; 0 h 10 préparation des tampons et "
                  "coulage (35 min) ; 0 h 45 dépôt (30 min) ; 1 h 15 migration ADN et préparation "
                  "ARN (45 min) ; 2 h 00 révélation et imagerie par rotation (25 min) ; 2 h 25 "
                  "exploitation quantitative et mise en commun (20 min) ; 2 h 45 nettoyage et "
                  "rangement (15 min)."),
},

{
 "num": 2,
 "titre": "Extraction des protéines de feuilles et de graines et SDS-PAGE selon Laemmli",
 "duree": "3 heures",
 "objectifs": [
   "Extraire les protéines totales de feuilles et de graines de végétaux en maîtrisant les "
   "difficultés propres à ces matrices : paroi, composés phénoliques, protéases, amidon.",
   "Doser une solution protéique par la méthode de Bradford et exploiter une droite d'étalonnage.",
   "Couler un gel discontinu de Laemmli comportant un gel de résolution à 12 % et un gel de "
   "concentration à 5 %, en respectant les règles de manipulation de l'acrylamide.",
   "Conduire une SDS-PAGE et observer expérimentalement l'effet d'empilement.",
   "Colorer le gel au bleu de Coomassie, construire une droite log₁₀(M) = f(Rf) et déterminer la "
   "masse molaire apparente des bandes majoritaires.",
   "Comparer les profils protéiques d'une feuille et d'une graine et interpréter les différences "
   "en termes de fonction biologique.",
 ],
 "materiel_commun": [
   ("Système d'électrophorèse verticale mini-gel (8 × 7 cm) complet : cuve, support de coulage, "
    "plaques de verre, espaceurs 0,75 mm, peignes 10 dents", "1 par binôme"),
   ("Générateur 300 V / 400 mA avec sécurité", "1 pour 2 binômes"),
   ("Mortier et pilon en porcelaine, refroidis", "1 par binôme"),
   ("Bac à azote liquide et cuillère de transfert", "1 commun, manipulé par l'enseignant"),
   ("Microcentrifugeuse réfrigérée 15 000 g à 4 °C", "1 pour 2 binômes"),
   ("Spectrophotomètre UV-visible avec cuves de 1 cm", "1 pour 2 binômes"),
   ("Bloc chauffant ou bain-marie à 95 °C", "1 pour 2 binômes"),
   ("Vortex de paillasse", "1 par binôme"),
   ("Micropipettes P10, P20, P200, P1000 + cônes", "1 jeu par binôme"),
   ("Cônes à charger à bout effilé (gel loading tips)", "20 par binôme"),
   ("Agitateur à bascule pour la coloration", "1 pour 5 binômes"),
   ("Boîtes de coloration en plastique avec couvercle", "2 par binôme"),
   ("Scanner à plat ou système d'imagerie de gels", "1 commun"),
   ("Réfrigérateur ou bac à glace pilée", "1 par binôme"),
   ("Balance de précision 0,001 g", "1 pour 2 binômes"),
   ("Règle graduée et calculatrice", "1 par binôme"),
 ],
 "reactifs": [
   ("Solution d'acrylamide/bis-acrylamide 30 % (37,5:1), prête à l'emploi", "8 mL par binôme",
    "50 mL — MANIPULATION AVEC GANTS OBLIGATOIRE"),
   ("Tris-HCl 1,5 M pH 8,8", "5 mL par binôme", "30 mL"),
   ("Tris-HCl 0,5 M pH 6,8", "3 mL par binôme", "20 mL"),
   ("SDS 10 % (m/v) en solution aqueuse", "2 mL par binôme", "15 mL"),
   ("Persulfate d'ammonium (APS) 10 % (m/v), préparé extemporanément", "300 µL par binôme",
    "2 mL — à préparer le jour même"),
   ("TEMED pur", "30 µL par binôme", "500 µL — sous hotte"),
   ("Isopropanol saturé en eau", "2 mL par binôme", "15 mL"),
   ("Tampon de migration Tris-glycine-SDS 10× (Tris 250 mM, glycine 1,92 M, SDS 1 %)",
    "60 mL par binôme", "400 mL"),
   ("Tampon de charge Laemmli 4× (Tris-HCl 250 mM pH 6,8, SDS 8 %, glycérol 40 %, "
    "2-mercaptoéthanol 20 %, bleu de bromophénol 0,04 %)", "100 µL par binôme", "700 µL"),
   ("Tampon d'extraction foliaire (Tris-HCl 50 mM pH 7,5, NaCl 150 mM, EDTA 1 mM, "
    "2-mercaptoéthanol 5 mM, PVPP 2 % m/v, cocktail d'inhibiteurs de protéases)",
    "10 mL par binôme", "70 mL — préparé le jour même"),
   ("Tampon d'extraction de graines (phosphate 50 mM pH 7,6, NaCl 0,5 M, EDTA 1 mM, "
    "inhibiteurs de protéases)", "10 mL par binôme", "70 mL"),
   ("Feuilles fraîches d'épinard (ou de pois), lavées et essorées", "2 g par binôme", "15 g"),
   ("Graines de pois sèches, préalablement broyées en farine fine", "1 g par binôme", "10 g"),
   ("Réactif de Bradford prêt à l'emploi (Bleu de Coomassie G-250 acide)", "12 mL par binôme",
    "80 mL"),
   ("Solution étalon de BSA à 100 µg·mL⁻¹", "3 mL par binôme", "25 mL"),
   ("Marqueur de masse moléculaire préteint, 10 à 250 kDa", "10 µL par binôme", "70 µL"),
   ("Marqueur de masse non teint (phosphorylase b, BSA, ovalbumine, anhydrase carbonique, "
    "inhibiteur trypsique, lysozyme)", "10 µL par binôme", "70 µL"),
   ("Solution de coloration Coomassie R-250 (0,1 % dans méthanol 40 % / acide acétique 10 %)",
    "60 mL par binôme", "400 mL"),
   ("Solution de décoloration (méthanol 30 % / acide acétique 10 %)", "200 mL par binôme", "1,5 L"),
   ("Eau ultrapure type I", "200 mL par binôme", "2 L"),
   ("Azote liquide", "—", "5 L, distribué par l'enseignant"),
 ],
 "securite": [
   "ACRYLAMIDE — Le monomère d'acrylamide est une NEUROTOXINE cumulative, classée cancérogène "
   "1B et mutagène 1B. Il est absorbé par voie cutanée. Double paire de gants nitrile "
   "obligatoire pour toute manipulation de la solution 30 %, des gels non polymérisés ET des gels "
   "polymérisés, qui contiennent toujours du monomère résiduel. Manipuler la solution sous hotte "
   "ou à défaut sur une paillasse ventilée. En cas de contact cutané, rincer abondamment 15 min "
   "et prévenir immédiatement l'enseignant. Aucun pipetage à la bouche, jamais.",
   "TEMED — Liquide volatil, inflammable, à odeur ammoniacale très irritante pour les voies "
   "respiratoires et les yeux. Prélèvement exclusivement sous hotte, flacon refermé immédiatement.",
   "PERSULFATE D'AMMONIUM — Oxydant fort, irritant cutané et respiratoire. La solution à 10 % doit "
   "être préparée extemporanément : au-delà de 24 h, elle perd son activité et le gel ne "
   "polymérise plus.",
   "2-MERCAPTOÉTHANOL — Toxique par inhalation et par contact, odeur nauséabonde extrêmement "
   "tenace. Prélèvement obligatoirement sous hotte. Le tampon de charge en contient 20 % : les "
   "tubes doivent être ouverts sous hotte, y compris après chauffage.",
   "AZOTE LIQUIDE — Risque de brûlure cryogénique et d'asphyxie en espace confiné. La "
   "distribution est assurée exclusivement par l'enseignant, avec gants cryogéniques et écran "
   "facial. Ne jamais fermer hermétiquement un récipient contenant de l'azote liquide. Ne jamais "
   "plonger les doigts, même gantés.",
   "MÉTHANOL ET ACIDE ACÉTIQUE — Les solutions de coloration et de décoloration contiennent 30 à "
   "40 % de méthanol (toxique, atteinte du nerf optique) et 10 % d'acide acétique (corrosif). "
   "Manipuler sous hotte avec gants et lunettes de protection. Les boîtes de coloration restent "
   "couvertes.",
   "SÉCURITÉ ÉLECTRIQUE — Générateur arrêté et câbles débranchés avant toute manipulation de la "
   "cuve. Couvercle en place avant mise sous tension.",
   "DÉCHETS — Gels de polyacrylamide, solutions d'acrylamide résiduelles, cônes et gants souillés "
   "sont collectés dans le conteneur « déchets CMR — acrylamide ». Les solutions de coloration et "
   "de décoloration sont récupérées dans le bidon « solvants organiques ». Aucun rejet à l'évier.",
 ],
 "protocole": [
   ("Étape 1 — Coulage du gel discontinu de Laemmli (40 min)",
    ["Avec des gants nitrile, assembler les deux plaques de verre avec les espaceurs de 0,75 mm et "
     "les verrouiller dans le support de coulage. Contrôler l'étanchéité en remplissant d'eau "
     "distillée : aucune fuite ne doit apparaître en 2 min. Vider et sécher soigneusement au "
     "papier absorbant, y compris entre les plaques.",
     "Préparer le gel de RÉSOLUTION à 12 %, pour un volume de 5,0 mL, dans un tube à essai de "
     "15 mL : eau ultrapure 1,60 mL ; acrylamide/bis 30 % 2,00 mL ; Tris-HCl 1,5 M pH 8,8 "
     "1,30 mL ; SDS 10 % 50 µL. Mélanger doucement par retournements SANS créer de bulles — les "
     "bulles d'oxygène inhibent la polymérisation radicalaire.",
     "Ajouter en DERNIER, et seulement au moment de couler : APS 10 % 50 µL puis TEMED 2 µL. "
     "Mélanger 3 s par retournement. La polymérisation commence immédiatement : on dispose de 3 à "
     "4 min.",
     "Couler à la pipette de 1 mL, en laissant couler le long d'un espaceur pour éviter les "
     "bulles, jusqu'à 1,0 cm sous le futur bas des dents du peigne.",
     "Superposer immédiatement et délicatement 300 µL d'isopropanol saturé en eau, en le laissant "
     "couler le long de la plaque. Cette couche chasse l'oxygène et donne une interface "
     "parfaitement plane, condition d'un front de migration droit.",
     "Laisser polymériser 30 min sans déplacer le support. Une ligne de démarcation nette "
     "apparaît à l'interface : c'est le signe de la polymérisation complète. Conserver quelques "
     "gouttes du mélange dans le tube pour vérifier la prise.",
     "Rincer abondamment l'isopropanol à l'eau distillée (trois fois) et absorber le résidu avec "
     "un coin de papier filtre sans toucher la surface du gel.",
     "Préparer le gel de CONCENTRATION à 5 %, volume 2,0 mL : eau 1,40 mL ; acrylamide/bis 30 % "
     "0,33 mL ; Tris-HCl 0,5 M pH 6,8 0,25 mL ; SDS 10 % 20 µL ; puis APS 10 % 20 µL et TEMED "
     "2 µL en dernier.",
     "Couler par-dessus le gel de résolution jusqu'au ras des plaques et insérer immédiatement le "
     "peigne d'un mouvement régulier et incliné, pour ne pas emprisonner de bulle sous les dents. "
     "Compléter si nécessaire.",
     "Laisser polymériser 20 à 25 min."]),
   ("Étape 2 — Extraction des protéines foliaires (30 min, en parallèle)",
    ["Pendant la polymérisation, procéder à l'extraction. Refroidir le mortier en y versant un peu "
     "d'azote liquide (opération réalisée par l'enseignant) et attendre l'évaporation.",
     "Peser 1,0 g de feuilles fraîches, les déposer dans le mortier et verser de l'azote liquide "
     "jusqu'à immersion. Broyer énergiquement au pilon dès que l'azote a cessé de bouillonner, "
     "jusqu'à obtention d'une poudre FINE et homogène, de couleur vert clair. Ajouter de l'azote "
     "si la poudre commence à décongeler : le matériel ne doit JAMAIS décongeler avant l'ajout du "
     "tampon, sous peine d'activation immédiate des protéases et des polyphénol-oxydases.",
     "Transférer rapidement la poudre dans un tube de 15 mL préalablement refroidi et contenant "
     "5,0 mL de tampon d'extraction foliaire glacé. Vortexer 30 s.",
     "Incuber 15 min dans la glace, en vortexant 10 s toutes les 5 min.",
     "Centrifuger 15 min à 15 000 g et 4 °C.",
     "Prélever délicatement le surnageant à la P1000, sans reprendre le culot ni la couche "
     "lipidique verte de surface, et le transférer dans un microtube propre maintenu dans la "
     "glace. Noter le volume récupéré.",
     "Procéder de même pour la graine : peser 0,5 g de farine de pois, ajouter 5,0 mL de tampon "
     "d'extraction de graines, vortexer 1 min, agiter 20 min dans la glace, centrifuger 15 min à "
     "15 000 g et 4 °C, prélever le surnageant."]),
   ("Étape 3 — Dosage de Bradford (25 min)",
    ["Préparer la gamme d'étalonnage en microtubes, en double, à partir de la solution de BSA à "
     "100 µg·mL⁻¹ : 0 ; 2,5 ; 5,0 ; 10,0 ; 15,0 ; 20,0 µg·mL⁻¹, dans un volume final de 100 µL "
     "d'eau ultrapure. Le point à 0 constitue le blanc.",
     "Diluer les extraits au 1/100 dans l'eau ultrapure : 5 µL d'extrait dans 495 µL d'eau, "
     "vortexer, puis 100 µL de cette dilution pour le dosage.",
     "Ajouter 1,0 mL de réactif de Bradford à chaque tube (gamme et échantillons), vortexer "
     "immédiatement 3 s.",
     "Incuber exactement 10 min à température ambiante, à l'abri de la lumière. Le respect du "
     "temps est important : la coloration continue d'évoluer lentement au-delà.",
     "Lire l'absorbance à 595 nm contre le blanc, dans des cuves de 1 cm. Lire tous les tubes dans "
     "les 10 min qui suivent, dans le même ordre que l'incubation.",
     "Tracer la droite d'étalonnage A₅₉₅ = f(C), vérifier r² ≥ 0,99, puis calculer la concentration "
     "des deux extraits en tenant compte du facteur de dilution.",
     "En déduire le volume d'extrait correspondant à 15 µg de protéines."]),
   ("Étape 4 — Préparation des échantillons et dépôt (20 min)",
    ["Dans un microtube, mélanger le volume d'extrait correspondant à 15 µg de protéines, le quart "
     "du volume final en tampon de charge Laemmli 4×, et compléter à 20 µL avec de l'eau "
     "ultrapure. Exemple : 12 µL d'extrait + 5 µL de tampon 4× + 3 µL d'eau.",
     "Chauffer 5 min à 95 °C au bloc chauffant, couvercles des tubes verrouillés par un porte-"
     "tubes ou percés d'une aiguille pour éviter l'éjection.",
     "Refroidir 1 min et centrifuger 10 s pour rassembler la condensation.",
     "Retirer le peigne du gel VERTICALEMENT et lentement. Monter le gel dans la cuve, remplir la "
     "chambre interne puis externe de tampon Tris-glycine-SDS 1×, en vérifiant que les puits sont "
     "immergés et que le tampon de la chambre interne est en contact avec l'électrode.",
     "Rincer chaque puits à la seringue ou à la P200 avec du tampon de migration, pour éliminer "
     "l'acrylamide non polymérisé et les débris : cette étape simple améliore nettement la netteté "
     "des bandes.",
     "Déposer à l'aide de cônes à bout effilé, en descendant lentement dans le puits : piste 1 "
     "marqueur préteint (5 µL), piste 2 marqueur non teint (10 µL), pistes 3 et 4 extrait foliaire "
     "(15 et 30 µg pour observer l'effet de charge), pistes 5 et 6 extrait de graine (15 et "
     "30 µg), piste 7 mélange des deux extraits, piste 8 vide (contrôle de contamination "
     "inter-puits).",
     "Refermer le couvercle en respectant le code couleur."]),
   ("Étape 5 — Migration (60 min)",
    ["Régler à 80 V et laisser migrer environ 15 min : observer et NOTER le moment où le front de "
     "bleu de bromophénol, initialement étalé dans le puits, se rassemble en une ligne fine et "
     "nette à l'interface des deux gels. C'est l'observation directe de l'effet d'empilement, à "
     "documenter par une photographie.",
     "Dès que le front a franchi l'interface, porter la tension à 120 V.",
     "Noter l'intensité et calculer la puissance dissipée. Elle doit rester inférieure à 5 W en "
     "mini-gel.",
     "Poursuivre jusqu'à ce que le front de bleu atteigne 0,5 cm du bord inférieur du gel : "
     "compter 45 à 60 min au total.",
     "Pendant la migration, exploiter les résultats du dosage de Bradford et préparer le tableau "
     "de mesure des distances de migration."]),
   ("Étape 6 — Coloration, décoloration et exploitation (25 min de manipulation, coloration "
    "poursuivie hors séance)",
    ["Couper le générateur, débrancher, démonter la cuve.",
     "Séparer les deux plaques de verre en glissant un espaceur comme un levier, à plat sur la "
     "paillasse. Le gel doit rester sur une seule plaque.",
     "Découper un coin du gel en biais pour repérer sans ambiguïté l'orientation des pistes, puis "
     "faire glisser le gel dans une boîte de coloration contenant 40 mL de solution de Coomassie "
     "R-250. Manipuler le gel avec des gants et en le soutenant à plat : il est très fragile.",
     "Agiter doucement 20 à 30 min sur l'agitateur à bascule, boîte fermée, sous hotte.",
     "Rincer à l'eau distillée puis décolorer dans 100 mL de solution de décoloration, sous "
     "agitation, en renouvelant la solution deux à trois fois. Un morceau de papier absorbant ou "
     "une éponge placés dans la boîte adsorbent le colorant libéré et accélèrent la décoloration. "
     "Compter 1 à 2 h, la fin de la décoloration se faisant hors séance.",
     "Le fond doit devenir translucide, les bandes bleu foncé.",
     "Numériser le gel sur scanner à plat en incluant une règle graduée, en résolution 300 dpi et "
     "en format non compressé.",
     "Mesurer les distances de migration de toutes les bandes du marqueur non teint et du front de "
     "bleu, calculer les Rf, tracer log₁₀(M) = f(Rf), vérifier r² et interpoler la masse des "
     "bandes majoritaires des deux extraits."]),
 ],
 "resultats": [
   "Une photographie ou un croquis daté du gel au moment de l'empilement, montrant la "
   "concentration du front de bleu en une ligne fine à l'interface des deux gels.",
   "La droite d'étalonnage de Bradford avec son équation et son r², et la concentration en "
   "protéines des deux extraits exprimée en mg·mL⁻¹ puis en mg par gramme de matière fraîche.",
   "Une image numérisée du gel coloré, non retouchée, montrant huit pistes lisibles avec un "
   "marqueur exploitable.",
   "Un tableau des distances de migration, des Rf et des logarithmes des masses pour les bandes du "
   "marqueur non teint.",
   "La droite log₁₀(M) = a + b·Rf avec son équation, son r² et son domaine de validité.",
   "La masse molaire apparente des trois à cinq bandes majoritaires de chaque extrait, avec une "
   "proposition d'identification argumentée.",
   "Une comparaison qualitative et quantitative des deux profils protéiques (feuille et graine), "
   "avec le nombre de bandes distinctes dénombrées dans chaque piste.",
 ],
 "questions": [
   "Expliquer précisément le rôle de chacun des cinq constituants du tampon de charge de Laemmli. "
   "Que se passerait-il si l'on omettait le 2-mercaptoéthanol ?",
   "Décrire l'observation faite au moment du passage du front à l'interface des deux gels. "
   "Expliquer le mécanisme physico-chimique correspondant en précisant le rôle du pH 6,8 et de la "
   "glycine.",
   "Pourquoi ajoute-t-on l'APS et le TEMED en dernier ? Que se passerait-il si l'on utilisait une "
   "solution d'APS préparée la semaine précédente ?",
   "Pourquoi superpose-t-on de l'isopropanol sur le gel de résolution avant polymérisation ? Quel "
   "défaut observerait-on si l'on omettait cette étape ?",
   "Établir la droite d'étalonnage log₁₀(M) = f(Rf) et donner la masse apparente des bandes "
   "majoritaires de l'extrait foliaire. Quelle est la bande la plus intense ? À quelle protéine "
   "correspond-elle vraisemblablement, et pourquoi domine-t-elle ?",
   "Comparer les profils de la feuille et de la graine. Combien de bandes distinctes comptez-vous "
   "dans chaque piste ? Interpréter les différences en termes de fonction biologique du tissu.",
   "Les pistes chargées à 30 µg présentent-elles plus d'information que celles chargées à 15 µg ? "
   "Décrire les effets de la surcharge observés le cas échéant.",
   "Calculer le rendement d'extraction en mg de protéines par gramme de matière fraîche pour "
   "chaque matériel. Commenter l'écart entre feuille et graine.",
   "Pourquoi le tampon d'extraction foliaire contient-il de la PVPP et du 2-mercaptoéthanol ? "
   "Quel serait l'aspect de l'extrait sans ces additifs ?",
   "La masse molaire déterminée par SDS-PAGE est dite « apparente ». Citer trois causes d'écart "
   "entre masse apparente et masse théorique et indiquer, pour chacune, un moyen expérimental de "
   "la mettre en évidence.",
 ],
 "organisation": ("La séance est dense et exige un enchaînement rigoureux : la polymérisation du "
                  "gel de résolution (30 min) et celle du gel de concentration (25 min) constituent "
                  "des temps morts qu'il faut impérativement mettre à profit pour l'extraction et "
                  "le dosage. L'enseignant impose donc le déroulement suivant, écrit au tableau : "
                  "on coule d'abord, on extrait pendant la polymérisation, on dose pendant la "
                  "polymérisation du gel de concentration. Chaque binôme dispose de son propre "
                  "système d'électrophorèse verticale, de sorte qu'il n'y a aucune attente sur "
                  "l'équipement critique. Les équipements partagés sont la centrifugeuse "
                  "réfrigérée (1 pour 2 binômes, cycles de 15 min : l'enseignant organise deux "
                  "vagues), le spectrophotomètre (1 pour 2 binômes, 5 min par binôme) et le bac "
                  "d'azote liquide, dont la distribution est assurée exclusivement par "
                  "l'enseignant, binôme par binôme, en 2 min chacun. Pour gagner du temps, la "
                  "farine de pois est préparée à l'avance et les solutions mères sont fournies "
                  "prêtes à l'emploi. La coloration est lancée en fin de séance et la décoloration "
                  "se poursuit une nuit sous agitation ; les gels sont numérisés par l'enseignant "
                  "le lendemain et les images mises à disposition des binômes sur le serveur "
                  "pédagogique, l'exploitation quantitative étant réalisée dans le compte rendu. "
                  "Chronologie : 0 h 00 sécurité acrylamide et interrogation d'entrée (10 min) ; "
                  "0 h 10 coulage du gel de résolution (20 min) ; 0 h 30 extraction pendant la "
                  "polymérisation (30 min) ; 1 h 00 coulage du gel de concentration (10 min) ; "
                  "1 h 10 dosage de Bradford (25 min) ; 1 h 35 préparation des échantillons et "
                  "dépôt (20 min) ; 1 h 55 migration avec observation de l'empilement (60 min, "
                  "mise en commun et exploitation du dosage pendant ce temps) ; 2 h 55 coloration "
                  "et rangement."),
},

{
 "num": 3,
 "titre": "Western blot de la grande sous-unité de la Rubisco : transfert semi-sec et immunodétection",
 "duree": "3 heures",
 "objectifs": [
   "Monter correctement un sandwich de transfert semi-sec et justifier l'ordre des couches par le "
   "sens de migration des complexes SDS-protéine.",
   "Contrôler l'efficacité et l'uniformité du transfert par une coloration réversible au rouge "
   "Ponceau S.",
   "Conduire une immunodétection indirecte complète : saturation, anticorps primaire, lavages, "
   "anticorps secondaire couplé à la peroxydase, révélation.",
   "Acquérir une image en série de temps d'exposition croissants et sélectionner l'image "
   "exploitable quantitativement.",
   "Quantifier le signal par densitométrie, le normaliser sur un contrôle de charge et discuter la "
   "validité de la quantification.",
   "Diagnostiquer les artefacts observés (fond, bandes non spécifiques, saturation) et proposer "
   "des corrections argumentées.",
 ],
 "materiel_commun": [
   ("Appareil de transfert semi-sec avec plaques de graphite", "1 pour 2 binômes"),
   ("Générateur 300 V / 400 mA", "1 pour 2 binômes"),
   ("Gels de SDS-PAGE 12 % précoulés, ou gels produits lors du TP 2", "2 par binôme"),
   ("Membranes de nitrocellulose 0,45 µm, format 7 × 9 cm", "2 par binôme"),
   ("Membranes de PVDF 0,45 µm, format 7 × 9 cm", "1 par binôme"),
   ("Papier Whatman 3MM découpé au format", "12 feuilles par binôme"),
   ("Rouleau lisseur en verre ou en plastique", "1 par binôme"),
   ("Pinces plates à bouts arrondis, sans dents", "2 par binôme"),
   ("Boîtes d'incubation en plastique à couvercle (ou sachets thermoscellables)", "3 par binôme"),
   ("Agitateur à bascule ou à mouvement orbital", "1 pour 2 binômes"),
   ("Micropipettes P20, P200, P1000 + cônes", "1 jeu par binôme"),
   ("Éprouvettes graduées 50 et 250 mL", "2 par binôme"),
   ("Imageur de gels et de membranes avec caméra CCD refroidie et logiciel de densitométrie",
    "1 commun à la salle"),
   ("Chronomètre", "1 par binôme"),
   ("Ciseaux et règle", "1 par binôme"),
   ("Réfrigérateur à 4 °C", "1 commun"),
 ],
 "reactifs": [
   ("Tampon de transfert semi-sec (Tris 48 mM, glycine 39 mM, SDS 0,037 %, méthanol 20 %, pH 9,2)",
    "150 mL par binôme", "1,0 L — préparé le jour même"),
   ("Méthanol pur (activation du PVDF)", "20 mL par binôme", "150 mL"),
   ("TBS 10× (Tris 200 mM pH 7,6, NaCl 1,5 M)", "60 mL par binôme", "400 mL"),
   ("Tween 20 pur", "2 mL par binôme", "15 mL"),
   ("Lait écrémé en poudre", "10 g par binôme", "70 g"),
   ("Sérum-albumine bovine (BSA) fraction V", "3 g par binôme", "20 g"),
   ("Rouge Ponceau S 0,1 % dans l'acide acétique 5 %", "30 mL par binôme", "200 mL"),
   ("Anticorps primaire anti-RbcL (lapin polyclonal, dilution de travail 1/5 000)",
    "12 µL par binôme", "80 µL"),
   ("Anticorps primaire anti-actine végétale (souris monoclonal, 1/2 000) — contrôle de charge",
    "12 µL par binôme", "80 µL"),
   ("Anticorps secondaire anti-IgG de lapin couplé HRP (1/10 000)", "6 µL par binôme", "50 µL"),
   ("Anticorps secondaire anti-IgG de souris couplé HRP (1/10 000)", "6 µL par binôme", "50 µL"),
   ("Substrat ECL en deux flacons (luminol amélioré + solution de peroxyde)", "4 mL par binôme",
    "30 mL — mélangé extemporanément"),
   ("Extraits protéiques de feuilles : témoin, stress hydrique 6 h, stress hydrique 24 h "
    "(1 mg·mL⁻¹)", "40 µL de chaque par binôme", "3 × 250 µL"),
   ("Marqueur de masse préteint 10–250 kDa", "10 µL par binôme", "70 µL"),
   ("Tampon de charge Laemmli 4×", "60 µL par binôme", "400 µL"),
   ("Tampon de migration Tris-glycine-SDS 1×", "500 mL par binôme", "3,5 L"),
   ("Eau ultrapure type I", "500 mL par binôme", "4 L"),
 ],
 "securite": [
   "MÉTHANOL — Le tampon de transfert contient 20 % de méthanol et l'activation du PVDF exige du "
   "méthanol pur. Le méthanol est toxique par ingestion, inhalation et contact cutané, avec "
   "atteinte spécifique du nerf optique. Manipulation sous hotte, gants nitrile, lunettes de "
   "protection. Récipients refermés immédiatement après usage.",
   "ACRYLAMIDE — Les gels de polyacrylamide manipulés lors du démontage contiennent du monomère "
   "résiduel : gants nitrile obligatoires pour toute manipulation de gel, y compris polymérisé.",
   "SÉCURITÉ ÉLECTRIQUE — L'appareil de transfert semi-sec fonctionne sous 15 à 25 V mais délivre "
   "des intensités élevées (jusqu'à 400 mA). Ne jamais ouvrir l'appareil sous tension. Vérifier "
   "l'absence de contact direct entre les deux plaques de graphite (court-circuit) avant mise sous "
   "tension.",
   "ANTICORPS ET PRODUITS BIOLOGIQUES — Les antisérums sont d'origine animale et peuvent contenir "
   "des conservateurs (azoture de sodium, toxique et formant des azotures métalliques explosifs "
   "avec le cuivre et le plomb des canalisations). Ne jamais rejeter les solutions d'anticorps à "
   "l'évier : les collecter dans le bidon dédié.",
   "SUBSTRAT ECL — Le mélange luminol/peroxyde est irritant. Il se prépare extemporanément et ne "
   "se conserve pas. Gants et lunettes ; le mélange usagé est collecté en déchets chimiques.",
   "ROUGE PONCEAU — Solution acide (acide acétique 5 %) : gants et lunettes. La solution peut être "
   "réutilisée plusieurs fois et doit être récupérée dans son flacon d'origine.",
   "MANIPULATION DES MEMBRANES — Les membranes ne doivent JAMAIS être touchées avec les doigts, "
   "même gantés : les protéines cutanées et les traces de talc créent des artefacts de fond. "
   "Utiliser exclusivement des pinces plates à bouts arrondis et manipuler par les bords.",
   "DÉCHETS — Gels et membranes en conteneur « déchets CMR — acrylamide » ; solutions de transfert "
   "méthanoliques en bidon « solvants organiques » ; solutions d'anticorps en bidon dédié ; "
   "tampons TBS-T aqueux non toxiques à l'évier avec rinçage abondant.",
 ],
 "protocole": [
   ("Étape 1 — Migration SDS-PAGE et préparation du matériel de transfert (55 min)",
    ["Préparer les trois échantillons (témoin, stress 6 h, stress 24 h) : 15 µL d'extrait à "
     "1 mg·mL⁻¹ + 5 µL de tampon de charge Laemmli 4×, chauffer 5 min à 95 °C, refroidir, "
     "centrifuger.",
     "Charger DEUX gels identiques en double exemplaire : gel 1 destiné au transfert, gel 2 "
     "destiné à la coloration au Coomassie comme contrôle de l'efficacité du transfert. Plan de "
     "charge : piste 1 marqueur préteint, pistes 2 à 4 les trois conditions à 15 µg, pistes 5 à 7 "
     "les trois conditions à 5 µg (gamme de charge réduite pour l'analyse de linéarité), piste 8 "
     "vide.",
     "Migrer à 120 V pendant 50 min, jusqu'à 0,5 cm du bas.",
     "Pendant la migration, préparer 1,0 L de tampon de transfert semi-sec et le placer au "
     "réfrigérateur.",
     "Découper 6 feuilles de papier Whatman et une membrane de nitrocellulose exactement aux "
     "dimensions du gel de résolution, plus 1 mm de marge. Découper un coin en biais sur la "
     "membrane pour repérer l'orientation.",
     "Préparer 500 mL de TBS-T (TBS 1× additionné de 0,1 % de Tween 20) et 100 mL de tampon de "
     "saturation (TBS-T + lait écrémé 5 %) ainsi que 50 mL de TBS-T + BSA 5 %.",
     "Équilibrer le papier Whatman et la membrane de nitrocellulose dans le tampon de transfert "
     "pendant 10 min. Pour la membrane de PVDF (à comparer), activer 30 s dans le méthanol pur, "
     "rincer 2 min à l'eau, puis équilibrer 5 min dans le tampon de transfert."]),
   ("Étape 2 — Montage du sandwich et transfert semi-sec (35 min)",
    ["Couper le générateur et démonter la cuve. Séparer les plaques de verre et récupérer le gel "
     "1. Éliminer au scalpel le gel de concentration, inutile et source de fond.",
     "Équilibrer le gel 5 à 10 min dans le tampon de transfert, sous agitation douce : cette étape "
     "élimine l'excès de SDS et de sels et évite le gonflement du gel pendant le transfert.",
     "Monter le sandwich SUR LA PLAQUE ANODIQUE (plaque inférieure, borne rouge +), en respectant "
     "rigoureusement l'ordre suivant, de bas en haut : 3 feuilles de papier Whatman imbibées → "
     "MEMBRANE → GEL → 3 feuilles de papier Whatman imbibées. Retenir la règle : la membrane est "
     "TOUJOURS du côté anode, car les protéines chargées négativement y migrent.",
     "Après chaque couche, passer le rouleau lisseur en partant du centre vers les bords pour "
     "chasser toutes les bulles d'air. Une bulle laisse une zone circulaire dépourvue de signal, "
     "artefact immédiatement reconnaissable et irrattrapable.",
     "Vérifier qu'aucun papier ne dépasse et ne crée de pont entre les deux plaques de graphite : "
     "un court-circuit ferait passer le courant à côté du gel et le transfert échouerait.",
     "Fermer l'appareil, brancher en respectant les polarités et transférer 30 min à 15 V "
     "(ou selon les indications du constructeur, typiquement 1 à 2 mA·cm⁻² de membrane).",
     "Noter l'intensité au début et à la fin du transfert."]),
   ("Étape 3 — Contrôle du transfert au rouge Ponceau (10 min)",
    ["Ouvrir l'appareil, démonter le sandwich à la pince en repérant bien l'orientation de la "
     "membrane grâce au coin coupé.",
     "Immerger la membrane 2 min dans le rouge Ponceau S sous agitation douce.",
     "Rincer à l'eau distillée jusqu'à ce que les bandes rouges apparaissent nettement sur fond "
     "clair, soit 3 à 4 rinçages brefs.",
     "PHOTOGRAPHIER OU SCANNER LA MEMBRANE À CE STADE : cette image constitue le contrôle "
     "d'égalité de charge et d'uniformité du transfert. Elle est aujourd'hui exigée par la plupart "
     "des revues scientifiques et doit figurer dans le compte rendu.",
     "Examiner et noter : la présence de bandes dans toutes les pistes, leur netteté, l'absence de "
     "zones blanches (bulles), la position du marqueur préteint.",
     "Décolorer par lavages successifs en TBS-T jusqu'à disparition complète du rouge, soit 5 à "
     "10 min.",
     "Colorer en parallèle le gel transféré au bleu de Coomassie : un gel presque vide atteste "
     "d'un transfert complet ; des bandes résiduelles intenses, notamment aux masses élevées, "
     "signalent un transfert partiel."]),
   ("Étape 4 — Saturation et anticorps primaire (70 min)",
    ["Saturer la membrane 45 min à température ambiante sous agitation douce dans 25 mL de TBS-T "
     "+ lait 5 %. La membrane doit être totalement immergée et libre de flotter ; elle ne doit "
     "jamais sécher.",
     "Éliminer le tampon de saturation. Ne pas rincer : passer directement à l'anticorps primaire.",
     "Diluer l'anticorps primaire anti-RbcL au 1/5 000 dans 10 mL de TBS-T + lait 5 % (soit 2 µL "
     "d'anticorps). Verser sur la membrane dans une boîte de petite taille ou, mieux, dans un "
     "sachet thermoscellé, ce qui réduit fortement le volume nécessaire.",
     "Incuber 45 min à température ambiante sous agitation. Note pédagogique : en pratique de "
     "recherche, une incubation d'une nuit à 4 °C donne un bien meilleur rapport signal/bruit ; "
     "la durée est ici réduite pour tenir dans la séance.",
     "Pendant l'incubation, exploiter l'image du Ponceau et préparer le tableau de mesure "
     "densitométrique.",
     "Laver TROIS fois 5 min avec 25 mL de TBS-T sous agitation vigoureuse. Ne jamais écourter les "
     "lavages : c'est la première cause de fond élevé."]),
   ("Étape 5 — Anticorps secondaire et révélation ECL (35 min)",
    ["Diluer l'anticorps secondaire anti-lapin-HRP au 1/10 000 dans 10 mL de TBS-T + lait 5 % "
     "(soit 1 µL). Incuber 30 min à température ambiante sous agitation.",
     "Laver QUATRE fois 5 min en TBS-T, puis une fois 2 min en TBS sans Tween — le Tween résiduel "
     "peut atténuer le signal ECL.",
     "Préparer le substrat ECL extemporanément en mélangeant à volumes égaux les deux flacons "
     "(1 mL + 1 mL suffisent pour une membrane de 7 × 9 cm). Le mélange ne se conserve pas.",
     "Égoutter la membrane sur un coin de papier absorbant SANS la laisser sécher, la poser à plat "
     "sur un film transparent propre, protéines vers le haut, et répartir uniformément le substrat "
     "sur toute la surface à la pipette.",
     "Incuber exactement 2 min, puis égoutter l'excès et recouvrir d'une seconde feuille de film "
     "transparent en chassant les bulles.",
     "Placer immédiatement dans l'imageur et acquérir une SÉRIE de temps d'exposition croissants : "
     "5 s, 15 s, 30 s, 1 min, 2 min, 5 min. Conserver toutes les images.",
     "Retenir pour la quantification l'image la plus intense NE PRÉSENTANT AUCUN PIXEL SATURÉ. "
     "Le logiciel signale la saturation ; en son absence, examiner le profil de la bande la plus "
     "intense : un sommet aplati indique la saturation."]),
   ("Étape 6 — Densitométrie, exploitation et rangement (25 min)",
    ["Ouvrir l'image non saturée dans le logiciel de densitométrie (ImageJ ou équivalent).",
     "Définir pour chaque bande une région d'intérêt rectangulaire de dimensions IDENTIQUES pour "
     "toutes les pistes : la surface de mesure doit être constante, sinon les intensités intégrées "
     "ne sont pas comparables.",
     "Soustraire le bruit de fond par la méthode de la bande roulante (rolling ball) ou en "
     "mesurant une zone vide de même surface immédiatement au-dessus ou en dessous de chaque bande.",
     "Reporter les intensités intégrées de la bande cible (RbcL, 55 kDa) et du contrôle de charge "
     "pour les trois conditions.",
     "Calculer les rapports cible/contrôle puis les valeurs normalisées par rapport au témoin posé "
     "à 1,00.",
     "Comparer les valeurs obtenues à 15 µg et à 5 µg : si le rapport des signaux n'est pas voisin "
     "de 3, le domaine de linéarité est dépassé et la quantification à 15 µg n'est pas valide.",
     "Éliminer les déchets selon les filières indiquées, rincer le matériel, décontaminer la "
     "paillasse et faire viser le cahier de laboratoire."]),
 ],
 "resultats": [
   "Une image scannée de la membrane colorée au rouge Ponceau, attestant de l'uniformité du "
   "transfert et de l'égalité de charge entre pistes.",
   "Une image du gel transféré coloré au Coomassie, permettant d'évaluer la fraction de protéines "
   "restée dans le gel.",
   "Une série complète d'images ECL à temps d'exposition croissants, avec identification explicite "
   "de l'image retenue pour la quantification et justification de ce choix.",
   "Un tableau des intensités intégrées brutes, des intensités corrigées du fond, des rapports "
   "cible/contrôle et des valeurs normalisées.",
   "Un graphique en barres présentant l'accumulation relative de la Rubisco dans les trois "
   "conditions.",
   "Une comparaison des signaux obtenus à 15 µg et à 5 µg, avec conclusion sur la validité de la "
   "quantification.",
   "Un relevé des artefacts observés (bulles, fond, bandes non spécifiques) avec leur "
   "interprétation.",
 ],
 "questions": [
   "Justifier l'ordre des couches du sandwich de transfert. Que se passerait-il si la membrane "
   "était placée du côté cathodique ? L'expérience serait-elle récupérable ?",
   "Quel est le rôle du méthanol dans le tampon de transfert ? Pourquoi en réduit-on la "
   "concentration pour les protéines de masse supérieure à 100 kDa ?",
   "À quoi sert la coloration au rouge Ponceau et pourquoi est-elle réversible ? Quelle "
   "information apporte-t-elle que l'image ECL finale ne donne pas ?",
   "Comparer nitrocellulose et PVDF sur cinq critères. Pour quelle raison précise le PVDF "
   "doit-il être activé au méthanol ?",
   "Vous devez détecter une protéine phosphorylée avec un anticorps anti-phosphosérine. Le lait "
   "écrémé convient-il comme agent saturant ? Justifier précisément.",
   "Établir la courbe de réponse à partir des pistes chargées à 5 et 15 µg. Le signal est-il "
   "proportionnel à la quantité déposée ? Que concluez-vous sur la validité de votre "
   "quantification ?",
   "Calculer les rapports cible/contrôle de charge normalisés pour les trois conditions. Que "
   "seraient devenues vos conclusions sans normalisation ? Chiffrer l'écart.",
   "Une bande supplémentaire est observée à environ 110 kDa dans toutes les pistes. Proposer trois "
   "hypothèses et, pour chacune, une expérience permettant de la tester.",
   "Le fond de votre membrane est-il acceptable ? Si non, citer quatre causes possibles par ordre "
   "de probabilité décroissante et la correction associée à chacune.",
   "Un Western blot est-il une méthode quantitative ? Énumérer les cinq conditions qui doivent "
   "être réunies pour qu'une quantification soit défendable dans une publication, et indiquer "
   "lesquelles sont satisfaites dans votre expérience.",
 ],
 "organisation": ("Cette séance combine des opérations courtes et des incubations longues et "
                  "incompressibles : elle exige donc une planification écrite au tableau dès "
                  "l'accueil. Chaque binôme travaille en autonomie sur sa propre membrane ; "
                  "l'appareil de transfert semi-sec, partagé entre deux binômes, accepte deux "
                  "sandwichs superposés séparés par une feuille de film de dialyse, ce qui évite "
                  "toute attente. Les temps d'incubation (45 min de saturation, 45 min de primaire, "
                  "30 min de secondaire) sont mis à profit pour trois activités encadrées : "
                  "l'exploitation de l'image du rouge Ponceau, une séance de diagnostic sur "
                  "banque d'images de blots défectueux fournie par l'enseignant (fond, bulles, "
                  "saturation, transfert inversé), et la préparation du tableau densitométrique. "
                  "La révélation ECL est l'étape critique : le signal décroît en quelques minutes, "
                  "les binômes passent donc à l'imageur en rotation stricte de 5 min chacun, selon "
                  "un ordre tiré au sort et affiché, chaque binôme préparant son substrat "
                  "seulement deux minutes avant son créneau. Un gel de secours transféré par "
                  "l'enseignant la veille est conservé au réfrigérateur : il permet à un binôme "
                  "ayant raté son transfert de poursuivre l'immunodétection et de ne pas perdre la "
                  "séance. Chronologie : 0 h 00 accueil, consignes et interrogation d'entrée "
                  "(10 min) ; 0 h 10 SDS-PAGE et préparation du matériel de transfert (55 min) ; "
                  "1 h 05 montage et transfert semi-sec (35 min) ; 1 h 40 contrôle Ponceau "
                  "(10 min) ; 1 h 50 saturation et primaire, avec travaux dirigés intercalés "
                  "(70 min) ; 3 h 00 secondaire et révélation par rotation — cette dernière phase "
                  "déborde légèrement et l'enseignant prévoit 20 min de battement."),
},
]

# =============================================================================
# GRILLE D'EVALUATION DES TP
# =============================================================================
GRILLE_TP = [
 ("Préparation et connaissance du protocole (interrogation orale d'entrée)", "3 points"),
 ("Respect des consignes de sécurité électrique et chimique, port des EPI", "3 points"),
 ("Maîtrise gestuelle : pipetage, dépôt dans les puits, manipulation des gels et membranes",
  "3 points"),
 ("Tenue du cahier de laboratoire en temps réel : plan de charge, paramètres, incidents",
  "2 points"),
 ("Qualité des résultats expérimentaux (netteté des bandes, absence d'artefacts évitables)",
  "3 points"),
 ("Exploitation quantitative : droites d'étalonnage, calculs, unités, chiffres significatifs",
  "3 points"),
 ("Analyse critique et réponses aux questions du compte rendu", "2 points"),
 ("Rangement, tri des déchets et remise en état du poste", "1 point"),
]

# =============================================================================
# BIBLIOGRAPHIE — norme APA (7e edition)
# =============================================================================
BIBLIO = [
 "Alberts, B., Heald, R., Johnson, A., Morgan, D., Raff, M., Roberts, K., & Walter, P. (2022). "
 "Molecular biology of the cell (7ᵉ éd.). W. W. Norton & Company.",

 "Berg, J. M., Tymoczko, J. L., Gatto, G. J., & Stryer, L. (2019). Biochemistry (9ᵉ éd.). "
 "W. H. Freeman.",

 "Bjellqvist, B., Ek, K., Righetti, P. G., Gianazza, E., Görg, A., Westermeier, R., & Postel, W. "
 "(1982). Isoelectric focusing in immobilized pH gradients: Principle, methodology and some "
 "applications. Journal of Biochemical and Biophysical Methods, 6(4), 317-339. "
 "https://doi.org/10.1016/0165-022X(82)90013-6",

 "Bradford, M. M. (1976). A rapid and sensitive method for the quantitation of microgram "
 "quantities of protein utilizing the principle of protein-dye binding. Analytical Biochemistry, "
 "72(1-2), 248-254. https://doi.org/10.1016/0003-2697(76)90527-3",

 "Burnette, W. N. (1981). « Western blotting »: Electrophoretic transfer of proteins from "
 "sodium dodecyl sulfate-polyacrylamide gels to unmodified nitrocellulose and radiographic "
 "detection with antibody and radioiodinated protein A. Analytical Biochemistry, 112(2), 195-203. "
 "https://doi.org/10.1016/0003-2697(81)90281-5",

 "de Duve, C. (1975). Exploring cells with a centrifuge. Science, 189(4198), 186-194. "
 "https://doi.org/10.1126/science.1138375",

 "Ferguson, K. A. (1964). Starch-gel electrophoresis — Application to the classification of "
 "pituitary proteins and polypeptides. Metabolism, 13(10), 985-1002. "
 "https://doi.org/10.1016/S0026-0495(64)80018-4",

 "Folch, J., Lees, M., & Sloane Stanley, G. H. (1957). A simple method for the isolation and "
 "purification of total lipides from animal tissues. Journal of Biological Chemistry, 226(1), "
 "497-509. https://doi.org/10.1016/S0021-9258(18)64849-5",

 "Görg, A., Weiss, W., & Dunn, M. J. (2004). Current two-dimensional electrophoresis technology "
 "for proteomics. Proteomics, 4(12), 3665-3685. https://doi.org/10.1002/pmic.200401031",

 "Harris, D. C., & Lucy, C. A. (2020). Quantitative chemical analysis (10ᵉ éd.). W. H. Freeman.",

 "Ingram, V. M. (1957). Gene mutations in human haemoglobin: The chemical difference between "
 "normal and sickle cell haemoglobin. Nature, 180(4581), 326-328. "
 "https://doi.org/10.1038/180326a0",

 "Jorgenson, J. W., & Lukacs, K. D. (1981). Zone electrophoresis in open-tubular glass capillaries. "
 "Analytical Chemistry, 53(8), 1298-1302. https://doi.org/10.1021/ac00231a037",

 "Laemmli, U. K. (1970). Cleavage of structural proteins during the assembly of the head of "
 "bacteriophage T4. Nature, 227(5259), 680-685. https://doi.org/10.1038/227680a0",

 "Laurell, C.-B. (1966). Quantitative estimation of proteins by electrophoresis in agarose gel "
 "containing antibodies. Analytical Biochemistry, 15(1), 45-52. "
 "https://doi.org/10.1016/0003-2697(66)90246-6",

 "Lumpkin, O. J., Déjardin, P., & Zimm, B. H. (1985). Theory of gel electrophoresis of DNA. "
 "Biopolymers, 24(8), 1573-1593. https://doi.org/10.1002/bip.360240812",

 "Nelson, D. L., & Cox, M. M. (2021). Lehninger principles of biochemistry (8ᵉ éd.). "
 "W. H. Freeman.",

 "O'Farrell, P. H. (1975). High resolution two-dimensional electrophoresis of proteins. Journal "
 "of Biological Chemistry, 250(10), 4007-4021. https://doi.org/10.1016/S0021-9258(19)41496-8",

 "Rouessac, F., Rouessac, A., Cruché, D., Duverger-Arfuso, C., & Martel, A. (2016). Analyse "
 "chimique : Méthodes et techniques instrumentales (9ᵉ éd.). Dunod.",

 "Sambrook, J., & Russell, D. W. (2012). Molecular cloning: A laboratory manual (4ᵉ éd.). "
 "Cold Spring Harbor Laboratory Press.",

 "Schwartz, D. C., & Cantor, C. R. (1984). Separation of yeast chromosome-sized DNAs by pulsed "
 "field gradient gel electrophoresis. Cell, 37(1), 67-75. "
 "https://doi.org/10.1016/0092-8674(84)90301-5",

 "Schägger, H., & von Jagow, G. (1987). Tricine-sodium dodecyl sulfate-polyacrylamide gel "
 "electrophoresis for the separation of proteins in the range from 1 to 100 kDa. Analytical "
 "Biochemistry, 166(2), 368-379. https://doi.org/10.1016/0003-2697(87)90587-2",

 "Skoog, D. A., Holler, F. J., & Crouch, S. R. (2018). Principles of instrumental analysis "
 "(7ᵉ éd.). Cengage Learning.",

 "Southern, E. M. (1975). Detection of specific sequences among DNA fragments separated by gel "
 "electrophoresis. Journal of Molecular Biology, 98(3), 503-517. "
 "https://doi.org/10.1016/S0022-2836(75)80083-0",

 "Tiselius, A. (1937). A new apparatus for electrophoretic analysis of colloidal mixtures. "
 "Transactions of the Faraday Society, 33, 524-531. https://doi.org/10.1039/TF9373300524",

 "Towbin, H., Staehelin, T., & Gordon, J. (1979). Electrophoretic transfer of proteins from "
 "polyacrylamide gels to nitrocellulose sheets: Procedure and some applications. Proceedings of "
 "the National Academy of Sciences, 76(9), 4350-4354. https://doi.org/10.1073/pnas.76.9.4350",

 "Voet, D., Voet, J. G., & Pratt, C. W. (2016). Fundamentals of biochemistry: Life at the "
 "molecular level (5ᵉ éd.). John Wiley & Sons.",

 "Wang, W., Vignani, R., Scali, M., & Cresti, M. (2006). A universal and rapid protocol for "
 "protein extraction from recalcitrant plant tissues for proteomic analysis. Electrophoresis, "
 "27(13), 2782-2786. https://doi.org/10.1002/elps.200500722",

 "Westermeier, R. (2016). Electrophoresis in practice: A guide to methods and applications of "
 "DNA and protein separations (5ᵉ éd.). Wiley-VCH. https://doi.org/10.1002/9783527695188",

 "Wilson, K., & Walker, J. (Éds.). (2018). Principles and techniques of biochemistry and "
 "molecular biology (8ᵉ éd.). Cambridge University Press.",
]

# =============================================================================
# GLOSSAIRE
# =============================================================================
GLOSSAIRE = [
 ("Ampholyte porteur", "Petit oligoamino-oligoacide de faible masse utilisé en mélange pour "
  "établir un gradient de pH en focalisation isoélectrique ; sujet à la dérive cathodique, il "
  "est aujourd'hui largement supplanté par les gradients immobilisés."),
 ("Agarose", "Polysaccharide linéaire extrait d'algues rouges, formé d'unités d'agarobiose ; "
  "gélifie physiquement vers 36 °C et fond vers 85 °C, formant un réseau de pores de 100 à "
  "500 nm."),
 ("Blue-Native PAGE", "Variante de PAGE native dans laquelle le bleu de Coomassie G-250 apporte "
  "les charges négatives sans dénaturer, permettant d'analyser des complexes membranaires "
  "intacts."),
 ("Carbamylation", "Réaction parasite entre l'isocyanate issu de la décomposition thermique de "
  "l'urée et les fonctions amine des protéines ; elle décale le pI et produit des chaînes "
  "d'artefacts horizontaux sur les cartes 2D."),
 ("CHEF", "Contour-Clamped Homogeneous Electric Field : géométrie de PFGE à 24 électrodes "
  "disposées en hexagone, produisant des champs homogènes à 120° et des pistes parfaitement "
  "droites."),
 ("Effet Joule", "Dissipation d'énergie thermique lors du passage du courant, P = U·I = R·I² ; "
  "facteur limitant de toute électrophorèse, responsable du sourire des bandes."),
 ("Électro-osmose (FEO)", "Entraînement global du liquide par la migration des contre-ions de la "
  "double couche électrique le long d'une paroi chargée ; parasite en gel d'agarose, mis à profit "
  "comme pompe en électrophorèse capillaire."),
 ("Empilement (stacking)", "Concentration des analytes en une bande très fine à l'interface des "
  "deux gels du système de Laemmli, résultant d'une isotachophorèse transitoire entre l'ion "
  "chlorure meneur et la glycine traînante."),
 ("Ferguson (relation de)", "log μ = log μ₀ − K_R·T, reliant la mobilité à la concentration du "
  "gel ; son tracé permet de distinguer un effet de charge d'un effet de taille."),
 ("Focalisation isoélectrique (IEF)", "Technique d'équilibre séparant les protéines selon leur "
  "point isoélectrique dans un gradient de pH ; seule technique électrophorétique dont la "
  "résolution s'améliore avec le temps."),
 ("IPG (gradient de pH immobilisé)", "Gradient de pH fixé de façon covalente dans une matrice de "
  "polyacrylamide par copolymérisation d'Immobilines ; ne dérive pas et permet des focalisations "
  "de plusieurs dizaines de milliers de volts-heures."),
 ("Isotachophorèse", "Régime électrophorétique dans lequel toutes les zones migrent à la même "
  "vitesse, ordonnées par mobilité décroissante et jointives ; la longueur de chaque zone mesure "
  "la quantité de l'analyte."),
 ("Laemmli (système de)", "Système discontinu de SDS-PAGE associant un gel de concentration à "
  "4–5 % et pH 6,8 et un gel de résolution à 8–15 % et pH 8,8 ; publié en 1970, c'est l'article le "
  "plus cité de la littérature biologique."),
 ("Mobilité électrophorétique (μ)", "Vitesse rapportée au champ appliqué : μ = v/E = q/(6πηr) ; "
  "grandeur intrinsèque de l'espèce, exprimée en m²·V⁻¹·s⁻¹."),
 ("PFGE", "Pulsed-Field Gel Electrophoresis : électrophorèse à direction de champ alternée, seule "
  "technique en gel capable de séparer des molécules d'ADN de 50 kb à 10 Mb."),
 ("Point isoélectrique (pI)", "Valeur de pH pour laquelle la charge nette d'un ampholyte s'annule ; "
  "à ce pH la protéine ne migre plus et sa solubilité est minimale."),
 ("Ponceau S (rouge)", "Colorant réversible des protéines sur membrane, utilisé pour contrôler "
  "l'efficacité et l'uniformité d'un transfert avant immunodétection."),
 ("Rapport frontal (Rf)", "Rapport de la distance de migration d'une bande à celle du front de "
  "colorant ; grandeur sans dimension servant de base aux droites d'étalonnage log M = f(Rf)."),
 ("Reptation", "Régime de migration dans lequel une macromolécule plus grande que les pores du "
  "gel progresse en serpent dans un tube virtuel ; la mobilité y est inversement proportionnelle à "
  "la longueur."),
 ("SDS", "Dodécylsulfate de sodium, détergent anionique se fixant à raison de 1,4 g par gramme de "
  "protéine, ce qui uniformise le rapport charge/masse et permet la séparation par la seule masse "
  "molaire."),
 ("Stain-Free", "Technologie de gels contenant un composé trihalogéné qui, activé par un flash UV, "
  "réagit avec les tryptophanes et rend les protéines fluorescentes sans coloration ; permet une "
  "normalisation sur la protéine totale."),
 ("TAE / TBE", "Tampons Tris-acétate-EDTA et Tris-borate-EDTA, tous deux à pH 8,3 ; le TAE, de "
  "faible conductivité, convient aux grands fragments et aux usages préparatifs, le TBE, de fort "
  "pouvoir tampon, aux petits fragments et aux migrations longues."),
 ("%T et %C", "Paramètres définissant un gel de polyacrylamide : %T est la concentration totale "
  "en monomères (acrylamide + bis), %C la proportion de bis-acrylamide dans ce total ; %T commande "
  "la taille des pores."),
 ("Western blot", "Transfert électrique des protéines d'un gel vers une membrane suivi d'une "
  "immunodétection ; combine résolution en masse et spécificité immunologique."),
 ("Zymogramme", "Gel dans lequel un substrat a été copolymérisé, permettant de révéler in situ "
  "l'activité enzymatique après migration en conditions natives ou semi-dénaturantes."),
]
