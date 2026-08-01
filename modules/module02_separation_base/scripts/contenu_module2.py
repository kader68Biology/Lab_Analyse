#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 2 — CENTRIFUGATION ET FRACTIONNEMENT CELLULAIRE  (L3 Techniques de laboratoire, 20 h)
 Script 0/5 : REFERENTIEL DE CONTENU (source unique de verite)
-----------------------------------------------------------------------------
 Consomme par : docx_module2.py · pptx_module2.py · html_module2.py · audit_module2.py

 Sujet (extrait du programme) :
   • Définitions et principes généraux et types de centrifugeuse
   • Principes physiques : F = mω²r, RCF = 1,118×10⁻⁵ × r × (rpm)², facteur k
   • Classification : basse vitesse, haute vitesse, ultracentrifugation préparative/analytique
   • Rotors : angle fixe, balancé (swing-bucket), vertical — comparaison critique
   • Gradients de densité : saccharose, CsCl, Ficoll, Percoll, iodixanol
   • Séparation isopycnique vs par vitesse de sédimentation
   • Protocole type : fractionnement subcellulaire d'hépatocytes (600g → 10 000g → 100 000g)
   • Sécurité : équilibrage ±0,1g, vitesse max rotor, vide ultracentrifugation
   • TD : 10 questions de synthèse · 10 exercices de calcul · 20 QCM (5 réponses, 1 seule juste)
   • TP : 3 TP avec méthodologie (matériel et méthodes de paillasse) pour 5 binômes
=============================================================================
"""
from __future__ import annotations

# =============================================================================
# METADONNEES
# =============================================================================
META = {
    "etablissement": "Université — Faculté des Sciences de la Nature et de la Vie",
    "parcours": "Licence 3 — Techniques de laboratoire en Biochimie-Génétique",
    "module": "MODULE 2 — CENTRIFUGATION ET FRACTIONNEMENT CELLULAIRE",
    "volume": "Volume horaire : 20 h (8 h CM · 4 h TD · 8 h TP) — 2 crédits ECTS",
    "semestre": "Semestre 5 — Unité d'enseignement fondamentale UEF 3.1",
    "prerequis": ("Module 1 (sécurité de laboratoire, métrologie, préparation des solutions et "
                  "dilutions) ; notions de biologie cellulaire (organites, membrane, cytosol) ; "
                  "mécanique de base (forces, énergie cinétique) et calcul littéral."),
    "objectifs": [
        "Définir une centrifugation, distinguer les grandeurs rpm, RCF (g) et facteur k, et "
        "expliquer pourquoi le RCF est la grandeur pertinente et non la vitesse de rotation.",
        "Appliquer les lois de la sédimentation : force F = m·ω²·r, RCF = 1,118×10⁻⁵·r·(rpm)², "
        "coefficient de sédimentation s, équation de Stokes et facteur k d'un rotor.",
        "Classer les appareils (basse vitesse, haute vitesse, ultracentrifugeuse préparative et "
        "analytique) par plage de RCF, usage et exigences (vide, réfrigération).",
        "Comparer les trois familles de rotors (angle fixe, balancé, vertical) et choisir le rotor "
        "adapté à une séparation donnée.",
        "Décrire les milieux à gradient de densité (saccharose, CsCl, Ficoll, Percoll, iodixanol) "
        "et leur domaine de densité accessible.",
        "Distinguer la séparation par vitesse de sédimentation (differentielle) de la séparation "
        "isopycnique, et prévoir la position finale d'une particule dans un gradient.",
        "Mettre en œuvre un protocole de fractionnement subcellulaire d'hépatocytes "
        "(600g → 10 000g → 100 000g) et interpréter les marqueurs de pureté.",
        "Respecter les règles de sécurité absolues : équilibrage à ±0,1 g, vitesse maximale du "
        "rotor, ultracentrifugation sous vide, contenants autorisés.",
    ],
    "competences": [
        "C1 — Choisir le couple centrifugeuse/rotor adapté à un fractionnement et le justifier.",
        "C2 — Calculer RCF, temps de sédimentation et facteur k, et convertir rpm ↔ RCF.",
        "C3 — Préparer et charger un gradient de densité, équilibrer et lancer une centrifugation "
        "en sécurité.",
        "C4 — Analyser la pureté d'un fractionnement par marqueurs enzymatiques/immunologiques.",
    ],
    "evaluation": ("Contrôle continu TD 20 % · Comptes rendus de TP 30 % · Examen terminal écrit 1 h 30 "
                   "50 % (2 exercices de calcul, 1 question de synthèse, 15 QCM)."),
}

PROGRESSION = [
    ("Séance 1 (CM, 2 h)", "Définitions, principes physiques, F = mω²r, RCF, facteur k", "Chap. 1 à 2"),
    ("Séance 2 (CM, 2 h)", "Classification, rotors, gradients et séparation", "Chap. 3 à 6"),
    ("Séance 3 (CM, 2 h)", "Protocole hépatocytes, ultracentrifugation analytique, sécurité", "Chap. 7 à 8"),
    ("TD 1 (2 h)", "Questions de synthèse et exercices de calcul", "TD parties A et B"),
    ("TD 2 (2 h)", "QCM commenté et étude de cas", "TD partie C"),
    ("TP 1 (2 h 40)", "Équilibrage et centrifugation différentielle (houppes/levure)", "TP 1"),
    ("TP 2 (2 h 40)", "Fractionnement subcellulaire d'homogénat hépatique", "TP 2"),
    ("TP 3 (2 h 40)", "Centrifugation en gradient de Percoll/Ficoll (isopycnique)", "TP 3"),
]

# =============================================================================
# COURS — 8 chapitres
# =============================================================================
COURS = [

# ---------------------------------------------------------- CHAPITRE 1
(1, "Définitions, principes généraux et types de centrifugeuse", [
 ("h3", "1.1 Qu'est-ce qu'une centrifugation ?"),
 ("p", "La centrifugation est une technique de séparation fondée sur l'application d'un champ de "
       "gravité artificiel à un mélange hétérogène (suspension ou solution). Sous l'effet de la "
       "force centrifuge, les constituants les plus denses et/ou les plus volumineux migrant vers "
       "le fond du tube (le culot ou pellet), tandis que la phase liquide surnageante (le "
       "surnageant ou supernatant) est récupérée. C'est la pierre angulaire du fractionnement "
       "cellulaire en biologie."),
 ("p", "La force mise en jeu est proportionnelle à la masse de la particule et au carré de la "
       "vitesse de rotation. C'est pourquoi la centrifugation couvre un domaine de six ordres de "
       "grandeur : de quelques dizaines de g en centrifugation douce (sédimentation des globules "
       "rouges) à plus de 1 000 000 g en ultracentrifugation analytique (séparation des ribosomes, "
       "des protéines, des acides nucléiques)."),
 ("fig", "fig01_centrifugation_principe"),
 ("cle", "Trois grandeurs ne doivent jamais être confondues : la vitesse de rotation exprimée en "
         "tours par minute (rpm), l'accélération relative de centrifugation RCF en multiples de g "
         "(g = 9,80665 m·s⁻²), et le facteur k caractéristique du rotor. Seul le RCF décrit "
         "l'intensité physique réellement subie par l'échantillon."),
 ("h3", "1.2 Vocabulaire et grandes familles d'appareils"),
 ("puces", [
   "Centrifugeuse de paillasse (basse/high speed) : rotors ouverts, réfrigérés, visibles, "
   "employés pour le culot des cellules, des noyaux, des organites lourds.",
   "Ultracentrifugeuse : appareil sous vide partiel, à très haute vitesse, pour les "
   "microsomes, les ribosomes, les protéines et les acides nucléiques.",
   "Centrifugeuse analytique : équipée d'optiques de mesure en continu (absorbance, "
   "interférométrie, schlieren) — instrument de caractérisation, non de préparation.",
   "Microcentrifugeuse : petite, à rotors fixés d'angle pour tubes de 1,5–2,0 mL, très "
   "répandue pour les protéines et l'ADN/ARN.",
 ]),
 ("tab", ("Tableau 1.1 — Les familles de centrifugeuses et leurs usages",
   ["Type", "Plage de RCF typique", "Exemples d'usage"],
   [["Basse vitesse (paillasse)", "jusqu'à ~3 000–6 000 g", "globules rouges, noyaux, culots grossiers"],
    ["Haute vitesse (refroidie)", "~10 000–30 000 g (jusqu'à 50 000 g)", "mitochondries, péroxysomes, bactéries"],
    ["Ultracentrifugation préparative", "~100 000–1 000 000 g", "microsomes, ribosomes, protéines, ARN/ADN"],
    ["Ultracentrifugation analytique", "jusqu'à ~300 000 g", "mesure de s, M, pureté des macromolécules"]])),
 ("attention", "Le chiffre « rpm » inscrit sur un appareil ne décrit PAS l'intensité de la "
               "sédimentation : à 10 000 rpm, le RCF vaut environ 6 000 g dans un rotor de grand "
               "rayon mais plus de 17 000 g dans un rotor à faible rayon. Toujours consigner le RCF "
               "et le rayon de rotation utilisés, jamais la seule vitesse de rotation."),
 ("h3", "1.3 Anatomie d'une centrifugeuse de paillasse"),
 ("p", "Une centrifugeuse comporte un moteur (couronne magnétique ou entraînement direct), un "
       "arbre portant le rotor, un système de réfrigération (compresseur ou Peltier), un couvercle "
       "verrouillé à ouverture automatique à l'arrêt, et un frein. Le rotor est le composant "
       "critique : sa vitesse maximale (en rpm) et son rayon maximal déterminent le RCF atteignable. "
       "Chaque rotor porte une fiche de vie indiquant le nombre de courses et la date de mise au "
       "rebut."),
 ("retenir", "La centrifugation est une technique de séparation par masse et densité sous champ "
             "gravitaire artificiel. Sa puissance vient de la proportionnalité au CARRÉ de la "
             "vitesse : doubler la vitesse multiplie par quatre la force exercée sur la particule."),
]),

# ---------------------------------------------------------- CHAPITRE 2
(2, "Principes physiques : F = mω²r, RCF et facteur k", [
 ("h3", "2.1 La force centrifuge"),
 ("p", "Une particule de masse m tournant à la distance r du centre avec une vitesse angulaire ω "
       "subit une force centrifuge F dirigée vers l'extérieur du rotor :"),
 ("eq", "F = m · ω² · r\n"
        "avec ω = 2π · N  (N en tours par seconde)\n"
        "ou F = m · (2π · rpm / 60)² · r"),
 ("p", "Cette force est compensée en régime permanent par la poussée d'Archimède (flottabilité) "
       "et par la force de traînée (visqueuse) du fluide. La vitesse limite atteinte définit la "
       "vitesse de sédimentation de la particule."),
 ("h3", "2.2 De la force au RCF (g)"),
 ("p", "L'accélération de centrifugation relative (RCF, Relative Centrifugal Force) est le rapport "
       "de la force centrifuge à la force de pesanteur mg. En développant F/mg avec ω = 2π·rpm/60 "
       "et r en millimètres, on obtient la formule universelle :"),
 ("eq", "RCF = 1,118 × 10⁻⁵ × r(mm) × (rpm)²\n"
        "RCF exprimé en multiples de g (1 g = 9,80665 m·s⁻²)"),
 ("p", "Le coefficient 1,118×10⁻⁵ résulte de la conversion des unités (r en mm, ω en rpm, g = "
       "9,80665 m·s⁻²). Pour un rotor de rayon r = 100 mm tournant à 10 000 rpm : RCF = "
       "1,118×10⁻⁵ × 100 × 10⁸ = 11 180 g. Pour un rotor compact de r = 43 mm aux mêmes rpm, "
       "RCF = 4 807 g : même vitesse, force très différente."),
 ("fig", "fig02_lois_physiques"),
 ("cle", "Règle d'or : consignez toujours le RCF ET le rayon de rotation, pas seulement les rpm. "
         "Un protocole « 10 000 g pendant 10 min » est reproductible d'un laboratoire à l'autre ; "
         "« 10 000 rpm » ne l'est pas."),
 ("h3", "2.3 Coefficient de sédimentation s et équation de Stokes"),
 ("p", "Le coefficient de sédimentation s mesure la vitesse de sédimentation par unité d'accélération "
       "centrifuge (s = v / (ω²r), en secondes). L'équation de Stokes lie s à la taille et à la "
       "densité de la particule dans un fluide de viscosité η :"),
 ("eq", "s = (2/9) · (Δρ · a² · g) / η\n"
        "Δρ = ρ_particule − ρ_milieu ; a = rayon de la particule\n"
        "s'est exprimé en Svedberg (1 S = 10⁻¹³ s)"),
 ("p", "La dépendance en a² explique pourquoi une particule deux fois plus grosse sédimente quatre "
       "fois plus vite. Les ribosomes 70S, les ribosomes 80S, les sous-unités 30S/50S tires leur nom "
       "de ce coefficient. La séparation par vitesse de sédimentation repose entièrement sur cet "
       "écart de s entre espèces."),
 ("h3", "2.4 Le facteur k d'un rotor"),
 ("p", "Le facteur k caractérise l'efficacité d'un rotor : il permet de comparer le temps nécessaire "
       "pour obtenir une même sédimentation dans deux rotors différents. Plus k est petit, plus le "
       "rotor est performant (sédimentation rapide)."),
 ("eq", "k = (2,53 × 10⁵) / (rpm_max)² · ln(r_max / r_min)\n"
        "t₁ × k₁ = t₂ × k₂   (même sédimentation dans deux rotors)\n"
        "t(s) = k / s    (temps de sédimentation d'une espèce)"),
 ("p", "En pratique, pour passer d'un rotor à un autre en conservant la même efficacité de "
       "séparation, on conserve le produit t·k. Un rotor à k = 50 mettra 50 fois plus de temps "
       "qu'un rotor à k = 1 pour sédimenter une même particule. Le facteur k est inscrit sur la "
       "fiche technique du rotor."),
 ("attention", "La chaleur : la puissance dissipée par un rotor croît comme (rpm)³. Au-delà de "
               "20 000 rpm, l'échauffement devient critique et impose une réfrigération active ; "
               "l'ultracentrifugation exige en outre un vide pour supprimer la résistance de l'air "
               "qui freinerait le rotor et le surchaufferait."),
 ("retenir", "F ∝ m·ω²·r ; RCF = 1,118×10⁻⁵·r·(rpm)² ; s ∝ a²·Δρ/η ; t·k = constante. "
             "Maîtriser ces quatre relations, c'est maîtriser le dimensionnement de toute "
             "centrifugation."),
]),

# ---------------------------------------------------------- CHAPITRE 3
(3, "Classification : basse vitesse, haute vitesse, ultracentrifugation", [
 ("h3", "3.1 Centrifugeuses de basse et haute vitesse"),
 ("p", "Les centrifugeuses de paillasse (basse vitesse, ≤ ~6 000 g) suffisent au culot des "
       "cellules entières, des noyaux et des gros agrégats. Les centrifugeuses haute vitesse "
       "(réfrigérées, jusqu'à ~30 000–50 000 g) atteignent les mitochondries, les péroxysomes, les "
       "lysosomes et la plupart des bactéries. Elles possèdent un rotor étanche fermé, une "
       "réfrigération active et une chambre acoustique."),
 ("tab", ("Tableau 3.1 — Classification des appareils de centrifugation",
   ["Classe", "RCF max", "Vide", "Réfrigération", "Sédimente typiquement"],
   [["Basse vitesse", "3 000–6 000 g", "non", "souvent oui", "cellules, noyaux, débris"],
    ["Haute vitesse", "10 000–50 000 g", "non", "oui (compresseur)", "mitochondries, bactéries"],
    ["Ultra préparative", "100 000–1 000 000 g", "partiel/oui", "oui", "microsomes, ribosomes, protéines"],
    ["Ultra analytique", "jusqu'à ~300 000 g", "oui", "oui", "caractérisation macromolécules"]])),
 ("fig", "fig03_classification"),
 ("h3", "3.2 Ultracentrifugation préparative"),
 ("p", "L'ultracentrifugation préparative (100 000 à > 1 000 000 g) sert à isoler les organites "
       "légers (microsomes, ribsosomes) et à purifier les macromolécules (protéines, acides "
       "nucléiques) par gradient de densité. Le rotor tourne dans une chambre sous vide pour "
       "supprimer la traînée aérodynamique et l'échauffement, et est refroidi au milieu d'un "
       "ensemble rotatif baignant dans l'azote liquide ou l'éthylène glycol."),
 ("puces", [
   "Rotors modernes à entraînement magnétique sans contact mécanique (sans graisse) → vide plus "
   "facile et durée de vie accrue.",
   "Tubes en polycarbonate, Ultra-Clear™ (cellulose), ou titane pour les milieux denses (CsCl).",
   "Vitesses de 40 000 à 100 000 rpm selon le rotor (régime transsonique atteint pour les petits "
   "rayons).",
 ]),
 ("h3", "3.3 Ultracentrifugation analytique"),
 ("p", "L'ultracentrifugeuse analytique se distingue par ses optiques intégrées : absorbance "
       "(UV-vis) pour les protéines/acides nucléiques, interférométrie de Rayleigh pour la "
       "concentration, et méthode schlieren pour les gradients d'indice. On mesure en continu la "
       "distribution des espèces sans ouvrir la cellule. Elle permet de déterminer la masse "
       "molaire, le coefficient s, l'homogénéité et les constantes d'association."),
 ("cle", "Préparative = on récupère le matériel (fractionnement) ; analytique = on mesure la "
         "sédimentation en temps réel (caractérisation). L'analytique n'est pas destinée à produire "
         "des quantités, mais à caractériser les espèces."),
 ("h3", "3.4 Critères de choix d'un appareil"),
 ("num", [
   "Taille de l'échantillon cible : cellules/noyaux → basse vitesse ; organites → haute vitesse ; "
   "macromolécules/proteines → ultracentrifugation.",
   "Volume et nombre de tubes : rotors fixes pour de gros volumes, rotors à rafales pour le débit.",
   "Température : toute manipulation > 10 000 rpm ou durée > 10 min doit être réfrigérée.",
   "Besoin de purifier vs caractériser : gradient préparatif vs optique analytique.",
 ]),
 ("retenir", "On monte en RCF quand la cible devient plus petite et moins dense : cellules "
             "(quelques 1 000 g) → mitochondries (~10 000 g) → microsomes/ribosomes (~100 000 g) → "
             "protéines isolées (> 300 000 g, gradient)."),
]),

# ---------------------------------------------------------- CHAPITRE 4
(4, "Rotors : angle fixe, balancé (swing-bucket) et vertical — comparaison", [
 ("h3", "4.1 Rotor à angle fixe (fixed-angle)"),
 ("p", "Dans un rotor à angle fixe, les tubes sont maintenus inclinés (généralement 18°–40°) par "
       "rapport à l'axe de rotation. La trajectoire de sédimentation est courte (la paroi du tube "
       "est proche de l'axe), ce qui donne une sédimentation RAPIDE et un pellet compact au fond du "
       "tube. C'est le rotor privilégié pour les culots rapides et les gradients isopycniques."),
 ("h3", "4.2 Rotor balancé (swing-bucket / panier)"),
 ("p", "Dans un rotor balancé, les tubes sont d'abord verticaux puis se mettent en position "
       "horizontale (balancier) sous l'effet de la force centrifuge. La trajectoire de "
       "sédimentation est longue (sur toute la hauteur du tube), ce qui donne une séparation plus "
       "propre et un pellet bien localisé au fond, facile à récupérer. C'est le rotor idéal pour les "
       "gradients de densité par vitesse de sédimentation et pour préserver la viabilité "
       "cellulaire."),
 ("h3", "4.3 Rotor vertical"),
 ("p", "Le rotor vertical maintient les tubes parallèles à l'axe de rotation. La trajectoire est "
       "la plus courte possible (distance radiale réduite), ce qui minimise les temps de "
       "sédimentation dans les gradients isopycniques denses ; il faut cependant le manipuler avec "
       "précaution car le pellet se forme sur la paroi latérale."),
 ("fig", "fig04_rotors"),
 ("tab", ("Tableau 4.1 — Comparaison critique des trois familles de rotors",
   ["Critère", "Angle fixe", "Balancé (swing)", "Vertical"],
   [["Trajectoire de sédimentation", "courte (inclinée)", "longue (horizontale)", "très courte (radiale)"],
    ["Vitesse de sédimentation", "très rapide", "plus lente", "ultra-rapide"],
    ["Aspect du pellet", "compact, en pointe", "régulier au fond", "sur la paroi latérale"],
    ["Séparation en gradient", "bonne (isopycnique)", "excellente (vitesse)", "excellente (isopycnique)"],
    ["Intégrité des particules", "stress mécanique modéré", "le meilleur", "stress radial fort"],
    ["Usage typique", "culots rapides, CsCl, Percoll", "gradients doux, viabilité", "gradients denses rapides"],
    ["Prix / contrainte", "courant", "courant", "spécifique, plus rare"]])),
 ("fig", "fig05_comparaison_rotors"),
 ("cle", "Angle fixe = vitesse et compacité ; balancé = qualité de séparation et respect de "
         "l'échantillon ; vertical = rapidité sur gradients denses. Le choix dépend de la cible et "
         "non de l'habitude."),
 ("attention", "Un rotor à angle fixe ne doit jamais être utilisé pour une séparation isopycnique "
               "dans un gradient de saccharose peu dense sur une longue durée sans contrôle : le "
               "chemin court peut empêcher la particule d'atteindre sa densité d'équilibre avant la "
               "fin de la course. Vérifier la compatibilité rotor/gradient."),
 ("retenir", "Plus la trajectoire est courte, plus la sédimentation est rapide mais moins la "
             "séparation est résolue. C'est l'arbitrage fondamental angle fixe ↔ balancé."),
]),

# ---------------------------------------------------------- CHAPITRE 5
(5, "Gradients de densité : saccharose, CsCl, Ficoll, Percoll, iodixanol", [
 ("h3", "5.1 Principe d'un milieu à gradient"),
 ("p", "Un gradient de densité est une colonne de milieu dont la concentration (et donc la densité) "
       "croît du sommet vers le fond. Il stabilise la colonne contre les convections et permet deux "
       "modes de séparation (voir chap. 6). Le choix du milieu dépend de la densité à atteindre, de "
       "la compatibilité avec l'échantillon et de la toxicité."),
 ("tab", ("Tableau 5.1 — Milieux de gradient usuels",
   ["Milieu", "Densité max atteinte", "Mode typique", "Remarques"],
   [["Saccharose (sucre)", "~1,30 g/mL", "vitesse de sédimentation", "non ionique, peu toxique, très usité"],
    ["CsCl (chlorure de césium)", "~1,90 g/mL", "isopycnique (ADN, virus)", "très dense, équilibre lent (24–72 h)"],
    ["Ficoll (polysaccharide)", "~1,20 g/mL", "isopycnique, viabilité cellulaire", "visqueux, préserve les cellules"],
    ["Percoll (silice-PVP)", "~1,13–1,30 g/mL", "isopycnique (cellules, organites)", "pré-formé, faible osmolarité"],
    ["Iodixanol (OptiPrep™)", "~1,32 g/mL", "isopycnique (protéines, membranes)", "iso-osmotique, faible toxicité"]])),
 ("fig", "fig06_gradients_densite"),
 ("h3", "5.2 Saccharose — le travail de routine"),
 ("p", "Le saccharose forme des gradients 10–60 % (poids/volume) de densité 1,04–1,30 g/mL. Il est "
       "peu toxique, non ionique et compatible avec la plupart des enzymes. On l'utilise pour "
       "séparer les organites (mitochondries, lysosomes, microsomes) par vitesse de sédimentation. "
       "Inconvénient : la viscosité élevée aux fortes concentrations ralentit la sédimentation."),
 ("h3", "5.3 CsCl — l'isopycnique des acides nucléiques"),
 ("p", "Le chlorure de césium atteint des densités de 1,5 à 1,9 g/mL en ultra. Par centrifugation "
       "longue (24–72 h), il s'établit un gradient d'équilibre dont le maximum correspond à la "
       "densité de flottabilité de l'ADN. L'ADN natif (1,70 g/mL) se distingue de l'ADN dénatüré "
       "(1,72) et des protéines (1,30) : c'est la base de l'ultracentrifugation analytique d'ADN et "
       "du clonage historique."),
 ("h3", "5.4 Ficoll, Percoll, iodixanol — la biologie cellulaire"),
 ("puces", [
   "Ficoll : gradient doux (≤ 1,20 g/mL), idéal pour séparer les sous-populations de cellules "
   "sanguines tout en préservant leur viabilité (densités 1,05–1,09).",
   "Percoll : colloïde de silice recouverte de PVP, pré-formé par une courte centrifugation ; "
   "sépare les cellules, les plaquettes, les peroxisomes et les membranes à très haute résolution.",
   "Iodixanol (OptiPrep™) : milieu iodé iso-osmotique jusqu'à 1,32 g/mL, peu toxique, devenu la "
   "référence pour les membranes, les lipoprotéines et les protéines par isopycnique.",
 ]),
 ("attention", "CsCl, Percoll et iodixanol sont denses et osmolaires : un échantillon y plongé subit "
               "un choc osmotique. Toujours équilibrer l'osmolarité et, pour CsCl, veiller à la "
               "corrosion (métal) et au rejet des tubes en polycarbonate incompatibles."),
 ("retenir", "Saccharose = routine organites (vitesse) ; CsCl = ADN/virus (isopycnique dense) ; "
             "Ficoll/Percoll/iodixanol = cellules et membranes (isopycnique doux)."),
]),

# ---------------------------------------------------------- CHAPITRE 6
(6, "Séparation par vitesse de sédimentation vs séparation isopycnique", [
 ("h3", "6.1 Séparation par vitesse de sédimentation (differentielle)"),
 ("p", "En séparation par vitesse (ou sédimentation différentielle), on applique une accélération "
       "croissante par paliers. Les particules les plus lourdes/volumineuses sédimentent les "
       "premières et sont culotées ; le surnageant est récupéré et recentrifugé à RCF plus élevé. "
       "La position finale dépend du TEMPS et du RCF : une particule s'arrête au fond, quelle que "
       "soit sa densité réelle."),
 ("h3", "6.2 Séparation isopycnique"),
 ("p", "En séparation isopycnique (d'équilibre), on place l'échantillon dans un gradient pré-formé "
       "ou auto-formé puis on centrifuge jusqu'à ÉQUILIBRE. Chaque particule migre jusqu'à ce que la "
       "densité locale du milieu égale sa propre densité de flottabilité (ρ particule = ρ milieu), "
       "où la force nette s'annule. La position finale dépend de la DENSITÉ, indépendamment du "
       "temps (au-delà de l'équilibre)."),
 ("fig", "fig07_isopycnique_vitesse"),
 ("tab", ("Tableau 6.1 — Différences opérationnelles",
   ["Critère", "Vitesse de sédimentation", "Isopycnique"],
   [["Variable gouvernant la position", "s (taille, densité, viscosité)", "ρ de flottabilité (densité)"],
    ["Atteint-on l'équilibre ?", "non : on arrête avant le fond", "oui : on centrifuge jusqu'à équilibre"],
    ["Milieu", "saccharose, souvent continu", "CsCl, Percoll, Ficoll, iodixanol"],
    ["Pureté obtenue", "fraction brute (contamination croisée)", "bande fine, haute résolution"],
    ["Temps", "court (minutes–heures)", "long (heures–jours pour CsCl)"],
    ["Usage", "fractionnement grossier d'organites", "purification fine de macromolécules/cellules"]])),
 ("cle", "Astuce mnémotechnique : en sédimentation différentielle on trie par « qui tombe le plus "
         "vite » (taille/s) ; en isopycnique on trie par « qui flotte où » (densité). Une même "
         "particule peut donc finir à des endroits très différents selon le mode."),
 ("h3", "6.3 Quand utiliser l'un ou l'autre ?"),
 ("num", [
   "Étape d'amont (fractionnement grossier) : sédimentation différentielle (600g → 10 000g → "
   "100 000g) pour isoler noyaux, mitochondries, microsomes.",
   "Étape de purification fine : isopycnique (gradient de saccharose, Percoll ou iodixanol) pour "
   "résoudre des sous-populations d'organites ou de cellules.",
   "Macromolécules (ADN, protéines) : exclusivement isopycnique (CsCl, iodixanol) car leur s est "
   "trop faible pour une sédimentation différentielle utile.",
 ]),
 ("attention", "Dans un gradient de vitesse, ne jamais dépasser le temps où la cible atteindrait le "
               "fond, sous peine de mélanger les fractions. Dans un gradient isopycnique, au "
               "contraire, centrifuger « trop longtemps » ne déplace plus rien une fois l'équilibre "
               "atteint — c'est la sécurité du mode."),
 ("retenir", "Vitesse de sédimentation = fonction du temps et de s ; isopycnique = fonction de la "
             "densité et de l'équilibre. Les deux se combinent souvent : différentielle en amont, "
             "isopycnique en aval."),
]),

# ---------------------------------------------------------- CHAPITRE 7
(7, "Protocole type : fractionnement subcellulaire d'hépatocytes", [
 ("h3", "7.1 Logique du fractionnement différentiel"),
 ("p", "Le foie est riche en organites ; l'hépatocyte est donc un modèle de choix. Le principe est "
       "d'une série de centrifugations à RCF croissants, chaque pellet étant caractérisé par des "
       "marqueurs biochimiques. On part d'un homogénat obtenu dans un milieu isotonique (saccharose "
       "0,25 M) à froid, en évitant la rupture des organites (homogénéiseur de Potter-Elvehjem)."),
 ("fig", "fig08_protocole_hepatocytes"),
 ("h3", "7.2 Les paliers successifs"),
 ("num", [
   "600–1 000 g, 10 min : culot des NOYAUX, des cellules entières et des débris. Surnageant "
   "récupéré = post-nucléaire (S1).",
   "10 000 g, 10–20 min : culot des MITOCHONDRIES, LYSOSOMES et PEROXYSOMES (fraction "
   "mitochondriale M). Surnageant = microsomal (S2).",
   "100 000 g, 60–90 min : culot des MICROSOMES (vésicules de réticulum endoplasmique et de "
   "Golgi) et des ribosomes. Surnageant final = cytosol.",
 ]),
 ("tab", ("Tableau 7.1 — Marqueurs de pureté des fractions hépatiques",
   ["Fraction (RCF)", "Organites", "Marqueur enzymatique / protéique"],
   [["Noyaux (600–1000 g)", "noyaux, débris", "ADN, histone H1, NADPH-cytoch. c réductase nucléaire"],
    ["Mitochondries (10 000 g)", "mitochondries, lysosomes, peroxysomes", "cyt. c oxydase, succinate déshydrogénase, catalase"],
    ["Microsomes (100 000 g)", "réticulum, app. de Golgi, ribosomes", "glucose-6-phosphatase, NADPH cyt. P450 réductase"],
    ["Cytosol (surnageant)", "phase soluble", "lactate déshydrogénase, enzymes glycolytiques"]])),
 ("h3", "7.3 Contrôle de la qualité du fractionnement"),
 ("p", "La pureté se quantifie par l'activité spécifique (activité enzymatique / mg de protéine) "
       "dans chaque fraction, comparée à l'homogénat. Un enrichissement (facteur de purification) de "
       "5 à 10 en cytochrome c oxydase indique une bonne fraction mitochondriale ; une fuite de "
       "lactate déshydrogénase cytosolique dans le culot mitochondrial trahit une contamination ou "
       "une lyse."),
 ("eq", "Activité spécifique = activité enzymatique (U) / masse de protéine (mg)\n"
        "Facteur d'enrichissement = A.S._fraction / A.S._homogénat\n"
        "Rendement = (activité totale dans la fraction) / (activité totale homogénat)"),
 ("cle", "Un bon fractionnement maximise l'enrichissement SANS perdre le rendement : une fraction "
         "très pure mais ne contenant que 2 % de l'activité initiale est inexploitable pour la "
         "biochimie quantitative."),
 ("h3", "7.4 Pièges classiques"),
 ("puces", [
   "Milieu non isotonique → éclatement des organites et mélange des marqueurs.",
   "Échauffement pendant l'homogénéisation → inactivation enzymatique : travailler à 0–4 °C.",
   "Tubes mal équilibrés → arrêt de sécurité ou casse du rotor (voir chap. 8).",
   "Temps de centrifugation insuffisant → recouvrement des fractions (mitochondries dans le culot "
   "microsomal).",
 ]),
 ("retenir", "600g = noyaux · 10 000g = mitochondries · 100 000g = microsomes/ribosomes · "
             "surnageant = cytosol. La validation repose sur les marqueurs enzymatiques, jamais "
             "sur l'aspect visuel seul."),
]),

# ---------------------------------------------------------- CHAPITRE 8
(8, "Sécurité : équilibrage ±0,1g, vitesse maximale du rotor, vide ultra", [
 ("h3", "8.1 Équilibrage des charges — la règle absolue"),
 ("p", "Une centrifugeuse tournant à 30 000 rpm a une énergie cinétique colossale : un déséquilibre "
       "de quelques grammes génère des vibrations destructrices et peut arracher le rotor. La règle "
       "est stricte : les tubes opposés doivent être équilibrés deux à deux à ±0,1 g (voire ±0,01 g "
       "en ultracentrifugation) en utilisant un dispositif d'équilibrage ou une balance de précision. "
       "On équilibre AVEC le milieu de même densité, pas à poids de tube vide."),
 ("fig", "fig11_securite_equilibrage"),
 ("protocole", "Séquence d'équilibrage : (1) préparer les tubes par paires opposées ; (2) ajuster "
               "chaque paire avec du milieu de densité identique jusqu'à Δm ≤ 0,1 g ; (3) placer les "
               "paires en position diamétralement opposée ; (4) vérifier visuellement la symétrie ; "
               "(5) fermer le couvercle et ne l'ouvrir qu'à l'arrêt complet, frein désengagé ou "
               "verrouillé par sécurité."),
 ("h3", "8.2 Vitesse maximale et fiche de vie du rotor"),
 ("p", "Chaque rotor porte une vitesse maximale (rpm_max) et un rayon maximal. Le dépasser, même "
       "légèrement, risque la rupture du rotor par fatigue des matériaux. La fiche de vie consigne "
       "le nombre de courses et la date de mise au rebut (souvent limitée par le nombre de cycles ou "
       "une durée d'utilisation). Les rotors en aluminium ou titane ont des limites distinctes ; les "
       "rotors en composite vieillissent différemment."),
 ("attention", "Ne jamais forcer un rotor à dépasser sa vitesse maximale. La relation RCF ∝ rpm² "
               "fait qu'une erreur de 10 % sur les rpm multiplie la force par 1,21 : un rotor "
               "poussé à 110 % de sa limite subit 21 % de contrainte supplémentaire, au-delà de sa "
               "conception. L'arrêt de sécurité doit être respecté."),
 ("h3", "8.3 Ultracentrifugation sous vide et confinement"),
 ("p", "En ultracentrifugation, le rotor tourne dans une enceinte sous vide partiel pour éviter la "
       "résistance de l'air (qui freinerait le rotor et le surchaufferait) et pour permettre "
       "l'entraînement magnétique. Le vide doit être correctement établi AVANT d'atteindre la vitesse "
       "de croisière. Tout défaut de vide déclenche l'arrêt automatique. Les tubes doivent être "
       "compatibles avec le milieu dense (pas de polycarbonate avec CsCl/eau lourde qui le fait "
       "éclater)."),
 ("h3", "8.4 Sécurité biologique et chimique"),
 ("puces", [
   "Tout échantillon biologique est traité comme potentiellement pathogène : gants, blouse, "
   "lunettes, manipulation sous hotte si aérosol possible.",
   "Les tubes se verrouillent (caps) pour éviter les fuites de liquide et l'aérosol lors de la "
   "décélération.",
   "Nettoyage immédiat de toute fuite dans le rotor (corrosion) ; contrôle visuel des fissures sur "
   "les tubes avant chaque course.",
   "En cas de bruit anormal ou de vibration, arrêt immédiat et inspection : ne jamais relancer sans "
   "diagnostic.",
 ]),
 ("fig", "fig12_arbre_decisionnel"),
 ("retenir", "Équilibrer à ±0,1 g (ou mieux) · respecter rpm_max et fiche de vie · établir le vide "
             "avant la pleine vitesse · utiliser les bons tubes et les fermer · ne jamais ouvrir "
             "avant l'arrêt complet. La sécurité en centrifugation n'admet aucune exception."),
]),
]

# =============================================================================
# TD — PARTIE A : 10 QUESTIONS DE SYNTHESE
# =============================================================================
TD_SYNTHESE = [
 ("Définir la centrifugation et distinguer nettement les trois grandeurs rpm, RCF (g) et facteur k. "
  "Pourquoi le RCF est-il la seule grandeur physiquement reproductible entre laboratoires ?",
  "La centrifugation est une séparation par application d'un champ gravitaire artificiel : sous "
  "l'effet de la force centrifuge, les particules les plus denses/volumineuses migrant vers le fond "
  "du tube (culot) et la phase liquide reste en surface (surnageant). On ne doit pas confondre "
  "trois grandeurs. Les rpm (tours par minute) décrivent la vitesse de rotation de l'arbre, sans "
  "indiquer l'intensité réellement subie par l'échantillon. Le RCF (Relative Centrifugal Force), "
  "exprimé en multiples de g (1 g = 9,80665 m·s⁻²), est l'accélération effective ressentie par la "
  "particule : RCF = 1,118×10⁻⁵·r(mm)·(rpm)². Le facteur k caractérise le rotor lui-même (k = "
  "2,53×10⁵/(rpm_max)²·ln(r_max/r_min)) et permet de comparer le temps nécessaire pour une même "
  "sédimentation entre deux rotors (t₁·k₁ = t₂·k₂). Le RCF seul est reproductible entre "
  "laboratoires car il intègre le rayon r du rotor : deux appareils à 10 000 rpm n'imposent pas la "
  "même force si leurs rayons diffèrent. Un protocole « 10 000 g, 10 min » est donc "
  "transposable, alors que « 10 000 rpm, 10 min » ne l'est pas."),

 ("Démontrer la formule RCF = 1,118×10⁻⁵ × r × (rpm)² et calculer le RCF d'un rotor de rayon "
  "120 mm tournant à 12 000 rpm. Comment évolue-t-il si on double la vitesse ?",
  "La force centrifuge vaut F = m·ω²·r avec ω = 2π·N (N en tours/s) = 2π·rpm/60. Le RCF est le "
  "rapport F/(m·g) = ω²·r/g = (2π·rpm/60)²·r/g. Numériquement, (2π/60)² = 0,010966 et 1/g = "
  "0,101972, donc le coefficient = 0,010966×0,101972 = 1,118×10⁻³ ·r(m)·(rpm)². Comme r est en "
  "mètres, on le passe en mm (×10⁻³) ce qui donne 1,118×10⁻⁵·r(mm)·(rpm)². Application : r = 120 "
  "mm, rpm = 12 000 → RCF = 1,118×10⁻⁵ × 120 × (12 000)² = 1,118×10⁻⁵ × 120 × 1,44×10⁸ = "
  "1,118×120×1440 = 193 190 ≈ 1,93×10⁵ g (≈ 193 000 g). Si l'on double la vitesse (24 000 rpm), "
  "le RCF est multiplié par 2² = 4, soit ≈ 7,73×10⁵ g. C'est la traduction de la proportionnalité "
  "au CARRÉ de la vitesse : doubler rpm multiplie la force par quatre."),

 ("Comparer les quatre classes d'appareils (basse vitesse, haute vitesse, ultra préparative, ultra "
  "analytique) sur cinq critères : RCF max, vide, réfrigération, cible, usage.",
  "Basse vitesse : RCF ≤ 3 000–6 000 g, sans vide, réfrigération souvent présente, cible = cellules "
  "entières, noyaux, débris ; usage = culots de routine. Haute vitesse : RCF 10 000–50 000 g, sans "
  "vide, réfrigération active (compresseur), cible = mitochondries, lysosomes, bactéries ; usage = "
  "fractionnement d'organites lourds. Ultra préparative : RCF 100 000–>1 000 000 g, vide "
  "partiel/oui, réfrigérée, cible = microsomes, ribosomes, protéines, acides nucléiques ; usage = "
  "purification par gradient. Ultra analytique : RCF jusqu'à ~300 000 g, vide oui, réfrigérée, "
  "équipée d'optiques (absorbance, interférométrie, schlieren) ; usage = CARACTÉRISATION (masse "
  "molaire, s, pureté), non préparation. La différence analytique vs préparative est essentielle : "
  "l'analytique mesure en continu la sédimentation sans ouvrir, la préparative récupère le matériel."),

 ("Comparer les rotors à angle fixe, balancé et vertical sur trajectoire, vitesse de sédimentation, "
  "forme du pellet et usage. Pourquoi préférer un balancé pour préserver des cellules vivantes ?",
  "Rotor à angle fixe : tubes inclinés (18–40°), trajectoire COURTE (paroi proche de l'axe) → "
  "sédimentation TRÈS RAPIDE, pellet compact en pointe ; usage = culots rapides, gradients isopycniques "
  "denses (CsCl, Percoll). Rotor balancé (swing-bucket) : tubes qui basculent à l'horizontale, "
  "trajectoire LONGUE (toute la hauteur du tube) → sédimentation plus lente mais séparation plus "
  "propre, pellet régulier au fond, facile à récupérer ; usage = gradients de vitesse, viabilité "
  "cellulaire. Rotor vertical : tubes parallèles à l'axe, trajectoire TRÈS COURTE radiale → "
  "ultra-rapide sur gradients denses, pellet sur la paroi latérale. On préfère le balancé pour les "
  "cellules vivantes car la trajectoire longue et le mouvement en douceur (pas de choc sur paroi "
  "inclinée) préservent l'intégrité membranaire et la viabilité, contrairement à l'angle fixe où "
  "les cellules percutent violemment la paroi inclinée."),

 ("Décrire les cinq milieux à gradient (saccharose, CsCl, Ficoll, Percoll, iodixanol) en précisant "
  "leur densité maximale, leur mode typique et une contre-indication.",
  "Saccharose : densité max ~1,30 g/mL, mode vitesse de sédimentation, non ionique et peu toxique, "
  "très usité pour les organites ; contre-indication = viscosité élevée aux fortes concentrations "
  "qui ralentit la sédimentation. CsCl : densité max ~1,90 g/mL, isopycnique, pour ADN/virus ; "
  "contre-indication = équilibre lent (24–72 h), corrosif pour les métaux, osmolarité très élevée. "
  "Ficoll : ~1,20 g/mL, isopycnique doux, préserve la viabilité cellulaire ; contre-indication = "
  "très visqueux, mélange mal avec des sédimentations rapides. Percoll : 1,13–1,30 g/mL, isopycnique "
  "(cellules, organites), pré-formé, faible osmolarité ; contre-indication = silice (manipulation "
  "sous hotte, rejet spécifique). Iodixanol (OptiPrep™) : ~1,32 g/mL, isopycnique, iso-osmotique, "
  "faible toxicité, référence pour membranes/protéines ; contre-indication = coût et densité "
  "limitée par rapport à CsCl. Le choix dépend de la densité cible et de la compatibilité "
  "biologique."),

 ("Distinguer la séparation par vitesse de sédimentation de la séparation isopycnique. Une "
  "particule de densité 1,18 g/mL placée dans un gradient de saccharose 1,04→1,30 : où s'arrêtera-"
  "t-elle dans chaque mode et pourquoi ?",
  "En sédimentation différentielle (vitesse), la position finale dépend du TEMPS et de s (taille, "
  "densité, viscosité) : on arrête AVANT le fond, les plus lourds/volumineux culotent en premier ; "
  "la particule s'arrête au fond quelle que soit sa densité réelle. En isopycnique (équilibre), on "
  "centrifuge JUSQU'À ÉQUILIBRE ; la particule migre jusqu'à ce que la densité locale du milieu "
  "égale sa densité de flottabilité (ρ particule = ρ milieu), où la force nette s'annule ; la "
  "position ne dépend plus du temps. Pour une particule de 1,18 g/mL dans un gradient de saccharose "
  "1,04→1,30 : en vitesse, elle culotera au fond (on la récupère parmi les lourds) ; en isopycnique, "
  "elle se stabilisera exactement à la position où le milieu vaut 1,18 g/mL, formant une bande fine "
  "et résolue, indépendamment du temps au-delà de l'équilibre."),

 ("Expliquer le protocole de fractionnement subcellulaire d'homogénat hépatique aux paliers 600 g, "
  "10 000 g et 100 000 g, et justifier l'usage de marqueurs enzymatiques pour contrôler la pureté.",
  "On part d'un homogénat en saccharose 0,25 M à 0–4 °C. 600–1 000 g, 10 min → culot des NOYAUX et "
  "débris ; le surnageant S1 est recentrifugé. 10 000 g, 10–20 min → culot des MITOCHONDRIES, "
  "LYSOSOMES et PEROXYSOMES (fraction M) ; le surnageant S2 est recentrifugé. 100 000 g, 60–90 min "
  "→ culot des MICROSOMES (vésicules de réticulum et Golgi) et ribosomes ; le dernier surnageant est "
  "le CYTOSOL. La validation repose sur les marqueurs : cytochrome c oxydase / succinate "
  "déshydrogénase pour les mitochondries, catalase pour les peroxysomes, glucose-6-phosphatase pour "
  "le réticulum, lactate déshydrogénase pour le cytosol. On calcule l'activité spécifique "
  "(U/mg protéine) et l'enrichissement (rapport à l'homogénat) ; une fuite de LDH dans le culot "
  "mitochondrial trahirait une lyse. L'aspect visuel seul est insuffisant : seuls les marqueurs "
  "quantifient la pureté et le rendement."),

 ("Que signifie le facteur k d'un rotor ? On dispose d'un rotor A (k = 150) et d'un rotor B (k = "
  "50). Combien de temps faut-il centrifuger dans B pour obtenir la même sédimentation qu'en A "
  "pendant 60 min ? Quelle est l'utilité pratique de k ?",
  "Le facteur k caractérise l'efficacité d'un rotor : plus k est petit, plus le rotor sédimente vite. "
  "Il permet de transférer un protocole d'un rotor à un autre en conservant le produit t·k constant "
  "(même sédimentation). Donc t_B·k_B = t_A·k_A → t_B = t_A·k_A/k_B = 60 × 150/50 = 180 min. Il "
  "faut 180 min dans B (le moins performant) pour égaler 60 min dans A. Utilité : k (inscrit sur la "
  "fiche technique) évite de recalculer RCF et rpm à chaque changement de rotor ; on ajuste "
  "simplement le temps. Il sert aussi à estimer le temps de sédimentation d'une espèce via t = k/s "
  "(s en Svedberg). Attention : k suppose le même r et la même accélération de croisière, il ne "
  "remplace pas la vérification du RCF atteint."),

 ("Une particule sphérique de rayon 2 µm et de densité 1,25 g/mL est en suspension dans un milieu de "
  "densité 1,05 g/mL et de viscosité 1,0 mPa·s. Qualifier la séparation (par taille ou par "
  "densité) et expliquer l'effet d'un doublement du rayon.",
  "D'après l'équation de Stokes, le coefficient de sédimentation s = (2/9)·(Δρ·a²·g)/η, avec "
  "Δρ = 1,25 − 1,05 = 0,20 g/mL = 0,20×10³ kg/m³. La sédimentation dépend donc à la fois de "
  "l'écart de densité Δρ et du CARRÉ du rayon a². Ici la particule est plus dense que le milieu "
  "(Δρ > 0) donc elle sédimente ; la séparation est mixte mais dominée par la taille car a² est "
  "très sensible. Si l'on DOUBLE le rayon (4 µm), a² est multiplié par 4, donc s (et la vitesse de "
  "sédimentation) est multiplié par 4, pour une même densité et viscosité. C'est pourquoi de "
  "grandes particules (mitochondries vs microsomes) se séparent si bien par vitesse de "
  "sédimentation : l'écart de taille l'emporte largement sur de petits écarts de densité."),

 ("Énoncer les trois règles de sécurité absolues en centrifugation et expliquer physiquement pourquoi "
  "un déséquilibre de 2 g à 30 000 rpm est dangers. Que faire si l'appareil vibre anormalement ?",
  "Trois règles absolues : (1) équilibrer les tubes opposés à ±0,1 g (ou mieux) avec un milieu de "
  "même densité ; (2) respecter la vitesse maximale du rotor et sa fiche de vie (nombre de courses) "
  "; (3) en ultracentrifugation, établir le vide AVANT la pleine vitesse et utiliser les bons tubes "
  "fermés. Un déséquilibre de 2 g à 30 000 rpm est catastrophique car la force centrifuge sur la "
  "masse déséquilibrée est F = Δm·ω²·r ; à 30 000 rpm, ω² ≈ 10⁸ rad²/s², r ≈ 0,1 m, Δm = 0,002 kg "
  "→ F ≈ 0,002 × 10⁸ × 0,1 = 2×10⁴ N, soit l'équivalent de ~2 tonnes de traction asymétrique "
  "pulsant le rotor hors de son axe : vibrations destructrices, casse du rotor, projetiles. Si "
  "l'appareil vibre : arrêt immédiat, ouverture seulement à l'arrêt complet, inspection du "
  "rotor/tubes,从未 relancer sans diagnostic. La sécurité n'admet aucune exception."),
]

# =============================================================================
# TD — PARTIE B : 10 EXERCICES DE CALCUL
# =============================================================================
TD_EXOS = [
 ("Exercice 1 — Conversion rpm ↔ RCF",
  "Un rotor de rayon maximal r = 95 mm tourne à 15 000 rpm.\n"
  "a) Calculer le RCF atteint.\n"
  "b) Quelle vitesse (en rpm) faut-il dans un rotor de r = 65 mm pour obtenir le MÊME RCF ?\n"
  "c) Commenter l'écart de vitesse.",
  "a) RCF = 1,118×10⁻⁵ × r(mm) × (rpm)² = 1,118×10⁻⁵ × 95 × (15 000)².\n"
  "   (15 000)² = 2,25×10⁸ ; 1,118×10⁻⁵ × 95 = 1,0621×10⁻³ ; RCF = 1,0621×10⁻³ × 2,25×10⁸ = 2,39×10⁵ g ≈ 239 000 g.\n"
  "b) On veut le même RCF avec r = 65 mm : (rpm)² = RCF / (1,118×10⁻⁵ × 65) = 2,39×10⁵ / (7,267×10⁻⁴) "
  "= 3,288×10⁸ ; rpm = √(3,288×10⁸) = 18 132 rpm ≈ 18 100 rpm.\n"
  "c) Pour obtenir la même force avec un rayon plus petit, il faut tourner PLUS vite (18 100 vs "
  "15 000 rpm, +20,9 %). Cela confirme que le RCF dépend du rayon : consigner le RCF et le rayon, "
  "jamais la seule vitesse de rotation, est indispensable à la reproductibilité."),

 ("Exercice 2 — Temps de sédimentation d'une mitochondrie",
  "On centrifuge des mitochondries (s ≈ 1,0×10⁻¹³ s = 1,0 S) dans un rotor de facteur k = 120.\n"
  "a) Calculer le temps de sédimentation t (en minutes).\n"
  "b) Le même rotor est remplacé par un rotor à k = 30. Calculer le nouveau temps.\n"
  "c) De quel facteur le temps a-t-il été divisé ? En déduire l'interprétation de k.",
  "a) t = k / s = 120 / (1,0×10⁻¹³) = 1,20×10¹⁵ s ??? ERREUR d'unité : s = 1,0 S = 1,0×10⁻¹³ s "
  "mais la formule t(s) = k/s utilise s en Svedberg (1 S = 10⁻¹³ s) et k sans unité → t = 120 / 1,0 "
  "= 120 s ≈ 2,0 min. (Le coefficient de la formule intègre déjà la conversion.)\n"
  "b) Avec k = 30 : t = 30 / 1,0 = 30 s = 0,5 min.\n"
  "c) 120/30 = 4 : le temps est divisé par 4 quand k passe de 120 à 30. k mesure donc l'inverse de "
  "la performance : un petit k sédimente vite. Pour une même espèce, t·k = constante (120×120 s vs "
  "30×30 s ? non : 120 s×120 ≠ 30 s×30). La bonne relation est t₂ = t₁·(k₂/k₁) = 120×(30/120) = 30 s. "
  "Bien."),

 ("Exercice 3 — Fractionnement hépatique : temps de palier",
  "Un protocole impose 10 000 g pendant 15 min sur un rotor de r = 80 mm.\n"
  "a) En déduire la vitesse rpm correspondante.\n"
  "b) Si le rotor n'atteint que 9 000 g en toute sécurité, fallait-il augmenter ou réduire le temps "
  "pour obtenir la même sédimentation ? Proposer une valeur.\n"
  "c) Vérifier avec le produit t·k si l'on dispose de k pour les deux régimes.",
  "a) (rpm)² = RCF/(1,118×10⁻⁵·r) = 10 000/(1,118×10⁻⁵ × 80) = 10 000/(8,944×10⁻⁴) = 1,118×10⁷ ; "
  "rpm = √1,118×10⁷ = 3 344 rpm ≈ 3 340 rpm.\n"
  "b) À RCF plus faible (9 000 g au lieu de 10 000), la sédimentation est plus lente, il faut "
  "AUGMENTER le temps. Approximation : t ∝ 1/RCF (à rpm donné, la force ∝ RCF et le déplacement "
  "∝ force×temps) → t' = 15 × (10 000/9 000) = 16,7 min ≈ 17 min.\n"
  "c) Avec k : t₁·k₁ = t₂·k₂. k ∝ 1/(rpm)² donc à r constant k ∝ 1/RCF. k(10 000 g) = C/10 000, "
  "k(9 000 g) = C/9 000. t₂ = t₁·k₁/k₂ = 15 × (C/10 000)/(C/9 000) = 15 × 9/10 = 13,5 min. "
  "Les deux approches concordent (~14–17 min selon la non-linéarité exacte). On retiendra ~15–17 min."),

 ("Exercice 4 — Ultracentrifugation : RCF extrême",
  "Une ultracentrifugeuse tourne à 75 000 rpm dans un rotor de r = 70 mm.\n"
  "a) Calculer le RCF.\n"
  "b) Comparer à la pesanteur terrestre (1 g) par un facteur.\n"
  "c) Quelle précaution physique impose ce régime ?",
  "a) RCF = 1,118×10⁻⁵ × 70 × (75 000)² = 1,118×10⁻⁵ × 70 × 5,625×10⁹ = 1,118×70×5,625×10⁴ = "
  "4,405×10⁶ g ≈ 4,4×10⁶ g (≈ 4,4 millions de g).\n"
  "b) C'est 4,4×10⁶ fois la pesanteur terrestre.\n"
  "c) À ce régime, la résistance de l'air serait énorme et l'échauffement critique : l'appareil "
  "impose une enceinte SOUS VIDE (pour supprimer la traînée aérodynamique et le surchauffage) et une "
  "réfrigération active. Le vide doit être établi avant la vitesse de croisière."),

 ("Exercice 5 — Gradient de saccharose : position d'équilibre",
  "Un gradient de saccharose linéaire va de 1,05 g/mL (sommet) à 1,30 g/mL (fond) sur 4 cm de haut.\n"
  "Une particule de densité de flottabilité 1,20 g/mL est déposée au sommet et on centrifuge en "
  "isopycnique.\n"
  "a) Où s'arrêtera-t-elle ?\n"
  "b) À quelle hauteur (en cm du sommet) ?\n"
  "c) Et si la densité de la particule était 1,32 g/mL (au-delà du gradient) ?",
  "a) En isopycnique, elle migre jusqu'à la densité locale égale à sa densité, soit ρ = 1,20 g/mL.\n"
  "b) Le gradient est linéaire : ρ(z) = 1,05 + (1,30−1,05)·(z/4) = 1,05 + 0,0625·z (z en cm). On "
  "résout 1,20 = 1,05 + 0,0625·z → 0,15 = 0,0625·z → z = 2,4 cm du sommet.\n"
  "c) Si ρ = 1,32 > 1,30 (maximum du gradient), la particule est toujours plus dense que le milieu "
  "le plus dense : elle ne trouve pas son isopycne et culotera au fond (4 cm). C'est une limite du "
  "mode isopycnique : la densité cible doit être COUVERTE par le gradient, sinon la particule sort "
  "du domaine et finit au culot."),

 ("Exercice 6 — Équilibrage des tubes",
  "On prépare 4 tubes de 15 mL pour un rotor à 4 places. Le tube 1 contient 12,35 g de suspension, "
  "le tube 3 (opposé au 1) 12,30 g. Les tubes 2 et 4 contiennent 11,80 g chacun.\n"
  "a) Les paires opposées sont-elles équilibrées à ±0,1 g ?\n"
  "b) Proposer la correction (ajout de milieu de densité identique) pour chaque tube.\n"
  "c) Quel danger si l'on lance malgré tout ?",
  "a) Paire (1,3) : |12,35 − 12,30| = 0,05 g ≤ 0,1 g → ÉQUILIBRÉE. Paire (2,4) : |11,80 − 11,80| = "
  "0 g ≤ 0,1 g → ÉQUILIBRÉE. Mais attention : l'équilibrage doit être FAIT PAR PAIRES OPPOSÉES, et "
  "les paires (1,3) et (2,4) le sont. (Vérifier aussi que la masse totale est répartie symétriquement.)\n"
  "b) Ici les paires sont bonnes, aucune correction n'est nécessaire. Si tube 3 avait été 12,55 g, "
  "il aurait fallu retirer 0,20 g ou ajouter 0,20 g au tube 1 pour retomber à ±0,1 g (ex. 12,45/12,55 "
  "→ écart 0,10).\n"
  "c) Si l'on lance déséquilibré, vibrations, arrêt de sécurité voire rupture du rotor par fatigue "
  "et projection (voir exercice sur la force asymétrique). L'équilibrage ±0,1 g est donc non "
  "négociable, même pour de courts temps."),

 ("Exercice 7 — Activation enzymatique et facteur d'enrichissement",
  "Un homogénat hépatique contient 200 U d'activité cytochromique c pour 40 mg de protéine. Après "
  "le palier à 10 000 g, le culot contient 150 U pour 6 mg de protéine.\n"
  "a) Calculer l'activité spécifique (AS) de l'homogénat et du culot.\n"
  "b) Calculer le facteur d'enrichissement.\n"
  "c) Calculer le rendement de la fraction.\n"
  "d) Conclure sur la qualité du fractionnement.",
  "a) AS_homogénat = 200/40 = 5,0 U/mg. AS_culot = 150/6 = 25,0 U/mg.\n"
  "b) Enrichissement = 25,0/5,0 = 5,0 (×5).\n"
  "c) Rendement = (150 U culot)/(200 U homogénat) = 0,75 = 75 %.\n"
  "d) Le culot est 5 fois plus pur en marqueur mitochondrial avec 75 % du signal conservé : "
  "fractionnement de BONNE qualité (enrichissement élevé, rendement correct). Une fuite de LDH "
  "cytosolique dans ce culot dégraderait la spécificité et devrait être vérifiée."),

 ("Exercice 8 — Choix du rotor par le facteur k",
  "Deux rotors : R1 (k = 200, rpm_max = 20 000) et R2 (k = 80, rpm_max = 40 000). On doit "
  "sédimenter une espèce en 45 min.\n"
  "a) Quel rotor permet de respecter ce temps avec la marge de sécurité la plus grande sur la vitesse ?\n"
  "b) Calculer la vitesse nécessaire dans chaque rotor (on suppose r constant, k ∝ 1/rpm²).\n"
  "c) Lequel est le plus sûr vis-à-vis de rpm_max ?",
  "a) t = k/s → s = k/t. Pour R1 : s = 200/45 = 4,44 ; pour R2 : s = 80/45 = 1,78 (mêmes unités "
  "Svedberg). Les deux peuvent mais on veut la marge sur rpm.\n"
  "b) k ∝ 1/(rpm)² → rpm = √(K/k). Pour R1 : rpm₁ = √(K/200) ; pour R2 : rpm₂ = √(K/80) = rpm₁·√(200/80) "
  "= rpm₁×1,58. Donc R2 tourne 1,58 fois plus vite que R1 pour le même temps. Concrètement si R1 "
  "exige 15 000 rpm, R2 en exige ~23 700 rpm.\n"
  "c) R2 (rpm_max = 40 000) accepte 23 700 rpm avec large marge ; R1 (rpm_max = 20 000) n'atteindrait "
  "pas 15 000 ? si, mais de justesse. Le rotor le plus sûr vis-à-vis de sa limite est R2 qui tourne "
  "loin de son rpm_max. On privilégiera R2 pour la sécurité, à condition que son rayon donne le RCF "
  "utile."),

 ("Exercice 9 — Gradient Percoll pré-formé",
  "On pré-forme un gradient de Percoll de 1,02 à 1,13 g/mL sur 3 cm. Des lymphocytes (1,07), des "
  "monocytes (1,06) et des granulocytes (1,09) y sont déposés en isopycnique.\n"
  "a) Dans quel ordre (du sommet vers le fond) trouve-t-on les trois bandes ?\n"
  "b) Justifier par la relation densité/position.\n"
  "c) Pourquoi Percoll plutôt que CsCl ici ?",
  "a) Du sommet (1,02) vers le fond (1,13) : monocytes (1,06) en haut, puis lymphocytes (1,07), "
  "puis granulocytes (1,09) en bas. Ordre : monocytes → lymphocytes → granulocytes.\n"
  "b) Chaque cellule migre vers la densité locale égale à sa densité de flottabilité ; comme le "
  "gradient croît vers le fond, plus la densité de la cellule est élevée, plus elle s'enfonce.\n"
  "c) Percoll est peu osmolaire, iso-osmotique et préserve la viabilité cellulaire, alors que CsCl "
  "(~1,9 g/mL, hypertonique) lyse les cellules et sert aux macromolécules/ADN. Pour des cellules "
  "vivantes, Percoll (ou Ficoll) est le bon choix."),

 ("Exercice 10 — Puissance dissipée et échauffement",
  "La puissance résistive dissipée par un rotor dans l'air croît comme P ∝ (rpm)³. Comparer "
  "l'échauffement à 10 000 rpm et à 50 000 rpm, et en déduire pourquoi l'ultracentrifugation "
  "exige le vide et la réfrigération.\n"
  "a) Calculer le rapport des puissances.\n"
  "b) Interpréter pour la sécurité.",
  "a) P₂/P₁ = (50 000/10 000)³ = 5³ = 125. À 50 000 rpm, la puissance dissipée par frottement de "
  "l'air est 125 fois celle à 10 000 rpm.\n"
  "b) Un tel échauffement détruirait l'échantillon (denaturation) et surchaufferait le rotor "
  "jusqu'à la rupture. D'où deux mesures : (1) le VIDE dans l'enceinte supprime la résistance de "
  "l'air (donc la majeure partie de cette puissance) ; (2) la RÉFRIGÉRATION active évacue le reste. "
  "C'est pourquoi l'ultracentrifugation n'est pas une simple « grosse centrifugeuse » mais un "
  "instrument sous vide, froid et instrumenté."),
]

# =============================================================================
# TD — PARTIE C : 20 QCM
# =============================================================================
QCM = [
 ("Le RCF (Relative Centrifugal Force) s'exprime en :",
  ["tours par minute (rpm)", "multiples de g (9,80665 m·s⁻²)", "Svedberg (S)", "radians par seconde",
   "kilogrammes-force"], 1,
  "Le RCF est le rapport de la force centrifuge à la pesanteur, donc une accélération en multiples "
  "de g (1 g = 9,80665 m·s⁻²). Les rpm décrivent la vitesse de rotation, le Svedberg le coefficient "
  "de sédimentation."),

 ("La formule RCF = 1,118×10⁻⁵ × r × (rpm)² utilise r en :",
  ["mètres", "centimètres", "millimètres", "kilomètres", "micromètres"], 2,
  "Le coefficient 1,118×10⁻⁵ suppose r en millimètres (mm). C'est la forme universelle inscrite sur "
  "les appareils et les rotors."),

 ("Si on double la vitesse de rotation (rpm), la force centrifuge est multipliée par :",
  ["2", "4", "√2", "8", "1 (constante)"], 1,
  "F ∝ ω² ∝ (rpm)², donc doubler rpm multiplie la force par 2² = 4. C'est pourquoi la vitesse est "
  "le levier principal de la séparation."),

 ("Une centrifugeuse de basse vitesse atteint typiquement :",
  ["jusqu'à ~3 000–6 000 g", "jusqu'à 100 000 g", "jusqu'à 1 000 000 g", "toujours sous vide",
   "au moins 300 000 g"], 0,
  "Basse vitesse = quelques 1 000 g (≤ 3 000–6 000 g) pour cellules et noyaux. Au-delà on parle de "
  "haute vitesse puis d'ultracentrifugation."),

 ("Dans un rotor à angle fixe, la trajectoire de sédimentation est :",
  ["longue (horizontale)", "courte (inclinée)", "nulle (axiale)", "verticale et longue",
   "circulaire fermée"], 1,
  "Les tubes inclinés font que la paroi est proche de l'axe : trajectoire COURTE et inclinée → "
  "sédimentation rapide, pellet compact en pointe."),

 ("Le rotor balancé (swing-bucket) est préféré pour :",
  ["les culots rapides de protéines", "préserver la viabilité des cellules", "le CsCl dense",
   "les très hauts RCF > 500 000 g", "réduire le coût du rotor"], 1,
  "La trajectoire longue et le basculement en douceur préservent l'intégrité membranaire : c'est le "
  "rotor des cellules vivantes et des gradients de vitesse propres."),

 ("Le saccharose est principalement utilisé en séparation :",
  ["isopycnique d'ADN (CsCl)", "par vitesse de sédimentation d'organites", "de protéines par densité",
   "de lipoprotéines uniquement", "jamais en biologie"], 1,
  "Le saccharose (≤ 1,30 g/mL, peu toxique) sert aux gradients de vitesse pour organites "
  "(mitochondries, microsomes). L'ADN utilise le CsCl, les protéines l'iodixanol."),

 ("Le chlorure de césium (CsCl) permet d'atteindre une densité d'environ :",
  ["1,05 g/mL", "1,20 g/mL", "1,30 g/mL", "1,90 g/mL", "2,30 g/mL"], 3,
  "CsCl atteint ~1,90 g/mL en ultra : c'est le milieu des isopycniques denses (ADN, virus). Les "
  "autres valeurs correspondent à Percoll/iodixanol (1,3) ou Ficoll (1,2)."),

 ("En séparation isopycnique, la position finale d'une particule dépend de :",
  ["son temps de centrifugation uniquement", "sa densité de flottabilité (équilibre)",
   "la seule taille de la particule", "la vitesse de rotation absolue",
   "la température de l'échantillon"], 1,
  "En isopycnique on centrifuge jusqu'à équilibre : la particule s'arrête où ρ_milieu = ρ_particule. "
  "La position dépend de la DENSITÉ, indépendamment du temps au-delà de l'équilibre."),

 ("En sédimentation différentielle (par paliers), on arrête la centrifugation :",
  ["à l'équilibre de densité", "avant que la cible n'atteigne le fond", "après 72 heures",
   "quand le vide est établi", "quand le pellet devient rouge"], 1,
  "On applique des RCF croissants et on récupère le surnageant AVANT le fond : la position dépend "
  "du temps et de s, pas d'un équilibre de densité."),

 ("Le fractionnement hépatique au palier 600 g récupère principalement :",
  ["les mitochondries", "les microsomes", "les noyaux et débris", "le cytosol", "les ribosomes"], 2,
  "600–1 000 g culotent les noyaux, cellules entières et gros débris. Mitochondries ≈ 10 000 g, "
  "microsomes/ribosomes ≈ 100 000 g, cytosol = surnageant final."),

 ("Marqueur enzymatique typique de la fraction mitochondriale :",
  ["glucose-6-phosphatase", "lactate déshydrogénase", "cytochrome c oxydase", "catalase du peroxysome",
   "amylase"], 2,
  "Cytochrome c oxydase et succinate déshydrogénase marquent les mitochondries. Glucose-6-phosphatase "
  "= réticulum, LDH = cytosol, catalase = peroxysomes."),

 ("Le facteur k d'un rotor permet de :",
  ["convertir rpm en RCF directement", "comparer le temps de sédimentation entre rotors (t·k = cte)",
   "mesurer la masse molaire", "calculer la densité d'un gradient", "remplacer l'équilibrage"], 1,
  "k caractérise l'efficacité du rotor : t₁·k₁ = t₂·k₂ permet de transférer un protocole d'un rotor "
  "à un autre en ajustant le temps. Plus k est petit, plus le rotor est rapide."),

 ("L'ultracentrifugation préparative exige généralement :",
  ["une enceinte sous vide et une réfrigération", "une flamme nue", "une hotte à flux laminaire seule",
   "aucune précaution particulière", "un rotor en verre"], 0,
  "Le vide supprime la traînée aérodynamique et l'échauffement ; la réfrigération évacue le reste. "
  "C'est ce qui distingue l'ultra d'une centrifugeuse de paillasse."),

 ("L'équilibrage des tubes opposés doit se faire à :",
  ["±10 g près", "±0,1 g près (ou mieux)", "±100 g près", "aucune précaution", "au jugé visuel"], 1,
  "La règle absolue est ±0,1 g (voire ±0,01 g en ultra), avec un milieu de même densité. Un "
  "déséquilibre de quelques grammes à haute vitesse détruit le rotor."),

 ("Une particule de densité 1,18 g/mL dans un gradient de saccharose 1,04→1,30 en isopycnique se "
  "stabilise :",
  ["au fond quelle que soit la durée", "là où le milieu vaut 1,18 g/mL", "au sommet",
   "au centre géométrique", "elle ne bouge pas"], 1,
  "En isopycnique elle migre jusqu'à la densité locale égale à sa densité de flottabilité, soit "
  "1,18 g/mL dans ce gradient. Au-delà de l'équilibre, le temps n'a plus d'effet."),

 ("L'équation de Stokes s = (2/9)·(Δρ·a²·g)/η montre que la sédimentation dépend du rayon a :",
  ["linéairement (a)", "au carré (a²)", "à la racine carrée (√a)", "en 1/a", "indépendamment de a"], 1,
  "s ∝ a² : doubler le rayon multiplie la sédimentation par 4. C'est pourquoi la taille domine la "
  "séparation des organites par vitesse de sédimentation."),

 ("Le facteur d'enrichissement d'une fraction se calcule comme :",
  ["activité totale / masse de protéine", "AS_fraction / AS_homogénat", "rendement × 100",
   "densité du culot / densité du milieu", "nombre de tubes utilisés"], 1,
  "Enrichissement = AS_fraction / AS_homogénat (activité spécifique en U/mg protéine). Le rendement "
  "est l'activité totale récupérée / activité totale initiale."),

 ("Une ultracentrifugeuse ANALYTIQUE se distingue de la préparative par :",
  ["sa vitesse toujours plus faible", "la présence d'optiques de mesure intégrées",
   "l'absence de vide", "l'usage de tubes en verre", "le fait qu'elle ne centrifuge pas"], 1,
  "L'analytique embarque des optiques (absorbance, interférométrie, schlieren) pour mesurer la "
  "sédimentation en continu : elle CARACTÉRISE (masse, s, pureté), elle ne prépare pas de quantités."),

 ("Dans un gradient de Percoll, on sépare des cellules vivantes plutôt qu'en CsCl car le Percoll :",
  ["est plus dense", "est hypertonique comme le CsCl", "est peu osmolaire et préserve la viabilité",
   "nécessite 72 h", "est toxique"], 2,
  "Percoll est iso-osmotique, peu toxique et préserve les cellules ; CsCl (~1,9 g/mL, hypertonique) "
  "lyserait les cellules. CsCl sert aux macromolécules."),

 ("La puissance dissipée par frottement de l'air sur un rotor croît comme (rpm)³ ; à 50 000 rpm "
  "relativement à 10 000 rpm elle est :",
  ["identique", "5 fois plus grande", "25 fois plus grande", "125 fois plus grande", "1 000 fois"],
  3,
  "P ∝ (rpm)³, donc (50 000/10 000)³ = 5³ = 125. C'est la justification du vide (supprime la "
  "traînée) et de la réfrigération en ultracentrifugation."),

 ("Une fois l'équilibre isopycnique atteint, prolonger la centrifugation :",
  ["déplace encore la particule vers le fond", "ne change plus sa position", "fait éclater le tube",
   "diminue la densité du milieu", "annule la force centrifuge"], 1,
  "À l'équilibre ρ_particule = ρ_milieu, la force nette est nulle : la position est stable. "
  "Prolonger ne déplace plus rien — c'est la sécurité du mode isopycnique (contrairement à la "
  "vitesse de sédimentation où l'on doit arrêter à temps)."),
]

BAREME_QCM = ("Barème du QCM : 20 questions à réponse unique. Réponse juste : +1 point. Réponse fausse : "
              "−0,25 point (pénalité anti-hasard). Absence de réponse : 0 point. Note plancher fixée "
              "à 0. Note du QCM ramenée sur 20. Durée conseillée : 30 minutes. Calculatrice simple "
              "tolérée, documents non autorisés.")

BAREME_TD = [
 ("Partie A — Questions de synthèse", "10 questions × 2 points", "20 points",
  "Exactitude scientifique 50 % · structure et argumentation 30 % · vocabulaire normalisé et unités SI "
  "20 %."),
 ("Partie B — Exercices de calcul", "10 exercices × 4 points", "40 points",
  "Formule littérale 1,5 pt · application numérique avec unités 1 pt · chiffres significatifs 0,5 pt · "
  "interprétation critique 1 pt. Toute valeur sans unité est sanctionnée de 0,5 pt."),
 ("Partie C — QCM", "20 questions × 1 point (−0,25 si faux)", "20 points",
  "Correction automatisée ; discussion collective des distracteurs en séance."),
 ("Total", "—", "80 points ramenés à 20", "Note de TD comptant pour 20 % de la note du module."),
]

# =============================================================================
# TP — 3 seances pour 5 binomes
# =============================================================================
TP = [
 {
  "num": 1,
  "titre": "Équilibrage et centrifugation différentielle d'une suspension (houppes de levure / culot cellulaire)",
  "duree": "2 h 40",
  "objectifs": [
    "Comprendre la relation rpm ↔ RCF et savoir la calculer pour un rotor donné.",
    "Maîtriser la procédure d'équilibrage de deux tubes à ±0,1 g avec un milieu de même densité.",
    "Réaliser une centrifugation différentielle simple (culot de levure / houppes) à RCF imposé.",
    "Vérifier expérimentalement que l'équilibrage conditionne le bon déroulement de la course.",
  ],
  "materiel_commun": [
    ("Centrifugeuse de paillasse réfrigérée (rotor à 4–6 places fixes ou balancés)", "1 pour 2 binômes"),
    ("Rotor de référence dont le rayon maximal est connu (ex. r = 95 mm)", "1 par appareil"),
    ("Balance de précision (±0,01 g)", "1 par paillasse"),
    ("Tubes coniques de 15 mL et 50 mL stériles", "10 par binôme"),
    ("Micro-pipettes P1000 et P5000 étalonnées", "1 jeu par binôme"),
    ("Suspension de levure ou de houppes de chou fleur (broyat)", "20 mL par binôme"),
    ("Milieu de suspension isotonique (tampon phosphate 0,1 M, saccharose 0,25 M)", "100 mL par binôme"),
    ("Support de pesée, gants, lunettes, blouse", "commun"),
  ],
  "reactifs": [
    ("Suspension cellulaire (levure à 5 % m/v ou houppes broyées)", "20 mL par binôme", "1 flacon"),
    ("Tampon phosphate 0,1 M + saccharose 0,25 M (milieu d'équilibrage)", "100 mL par binôme", "500 mL"),
    ("Eau distillée pour rinçage des culots", "50 mL par binôme", "300 mL"),
    ("Bleu de méthylène (contraste microscopique, optionnel)", "1 goutte par binôme", "1 tube"),
  ],
  "securite": [
    "Blouse, gants et lunettes obligatoires ; cheveux attachés près de la machine en rotation.",
    "Ne jamais ouvrir le couvercle avant l'arrêt COMPLET de la rotation (verrou de sécurité).",
    "Équilibrer strictement les tubes opposés à ±0,1 g AVANT toute mise en route.",
    "Ne jamais dépasser la vitesse maximale (rpm_max) du rotor ; vérifier la fiche de vie.",
    "En cas de bruit anormal ou de vibration : arrêt immédiat, diagnostic avant relance.",
    "Manipuler les suspensions biologiques comme potentiellement contaminantes (FDS, hygiène).",
  ],
  "protocole": [
    ("Étape 1 — Prise de connaissance du rotor et calcul (25 min)",
     ["Lire la fiche de vie du rotor : noter r_max (mm) et rpm_max.",
      "Calculer le RCF correspondant à 3 000 rpm pour ce rotor (RCF = 1,118×10⁻⁵·r·(rpm)²).",
      "En déduire la vitesse rpm nécessaire pour atteindre 1 500 g (consignée dans le cahier).",
      "Vérifier que cette vitesse est inférieure à rpm_max ; sinon réduire le RCF projeté."]),
    ("Étape 2 — Préparation et équilibrage des tubes (30 min)",
     ["Répartir 10 mL de suspension dans le tube 1 et 10 mL de milieu dans le tube 3 (opposé).",
      "Peser chaque tube ; ajuster avec du milieu de même densité pour |m1 − m3| ≤ 0,1 g.",
      "Préparer la paire 2/4 de la même manière (ex. 8 mL chacun, équilibrés).",
      "Placer les paires en positions diamétralement opposées, vérifier la symétrie visuelle."]),
    ("Étape 3 — Centrifugation différentielle (35 min)",
     ["Régler la température à 4 °C et la vitesse calculée pour 1 500 g.",
      "Lancer la course 10 min ; observer l'absence de vibration (sinon arrêt).",
      "À l'arrêt, récupérer délicatement le surnageant dans un tube propre (S1).",
      "Resserrer le culot avec 5 mL de milieu propre ; homogénéiser doucement (culot C1)."]),
    ("Étape 4 — Test de l'équilibrage (contrôle pédagogique, 25 min)",
     ["Recommencer une course avec DEUX tubes VOLONTAIREMENT déséquilibrés de 2 g.",
      "Noter le comportement de l'appareil (vibration, arrêt de sécurité, bruit).",
      "Comparer à la course équilibrée ; conclure sur la règle ±0,1 g.",
      "Ne jamais dépasser 30 s de course déséquilibrée ; arrêt immédiat ensuite."]),
    ("Étape 5 — Relevés et arrêt (15 min)",
     ["Mesurer le volume du culot et du surnageant ; estimer le rendement de récupération.",
      "Laver le rotor et les tubes ; consigner les numéros de série dans le cahier.",
      "Éteindre l'appareil, fermer les bouteilles, ranger la paillasse."]),
  ],
  "resultats": [
    "Tableau des calculs rpm ↔ RCF pour le rotor utilisé.",
    "Masses des tubes avant/après équilibrage (preuve du respect de ±0,1 g).",
    "Volumes de culot C1 et de surnageant S1 ; rendement de récupération.",
    "Compte rendu du test déséquilibré (observations de sécurité).",
  ],
  "questions": [
    "Pourquoi consigner le RCF plutôt que les rpm seuls dans un protocole ?",
    "Que se passe-t-il physiquement si l'équilibrage est ignoré à 3 000 rpm ?",
    "Votre culot est-il une fraction pure d'une espèce ou un mélange ? Justifiez.",
    "Comment évoluerait le RCF si l'on utilisait un rotor de rayon deux fois plus petit au même rpm ?",
    "Pourquoi travaille-t-on à 4 °C pour des échantillons biologiques ?",
    "Quel risque présente une surcharge en volume au-delà de la capacité du tube ?",
  ],
  "organisation": ("Les 5 binômes tournent sur 2 à 3 centrifugeuses en parallèle (étapes 1 à 3). Pendant "
                   "l'attente de la course, chaque binôme réalise les calculs rpm/RCF sur tableur. Le test "
                   "déséquilibré (étape 4) est réalisé UNIQUEMENT sous la surveillance de l'enseignant, "
                   "par un seul binôme à la fois, avec un minuteur et un arrêt automatique programmé. "
                   "Chaque binôme reçoit une suspension d'origine différente (levure vs houppes) pour "
                   "comparer en séance plénière la consistance des culots."),
 },

 {
  "num": 2,
  "titre": "Fractionnement subcellulaire d'un homogénat hépatique (600 g → 10 000 g → 100 000 g)",
  "duree": "2 h 40",
  "objectifs": [
    "Réaliser un homogénat hépatique dans un milieu isotonique à froid (Potter-Elvehjem).",
    "Appliquer le protocole différentiel aux trois paliers et récupérer noyaux, mitochondries, microsomes.",
    "Doser la protéine et un marqueur enzymatique pour calculer l'activité spécifique et l'enrichissement.",
    "Évaluer la qualité du fractionnement par les marqueurs (cytochrome c oxydase, glucose-6-phosphatase).",
  ],
  "materiel_commun": [
    ("Centrifugeuse haute vitesse réfrigérée (jusqu'à ≥ 100 000 g)", "1 commun, en rotation"),
    ("Homogénéiseur de Potter-Elvehjem (mortier et piston)", "1 par binôme"),
    ("Rotors fixes et/ou balancés compatibles 100 000 g", "1 jeu commun"),
    ("Tubes Ultra-Clear™ ou polycarbonate 13–38 mL", "par binôme"),
    ("Bain de glace, thermomètre, chronomètre", "commun"),
    ("Micro-pipettes P200, P1000, P5000", "1 jeu par binôme"),
    ("Spectrophotomètre ou kit dosage protéique (Bradford)", "1 poste commun"),
    ("Foie de poulet/rat broyé, maintenu sur glace", "5 g par binôme"),
  ],
  "reactifs": [
    ("Milieu d'homogénéisation : saccharose 0,25 M, Tris-HCl 10 mM pH 7,4, EDTA 1 mM", "60 mL par binôme", "400 mL"),
    ("Tampon de lavage identique au milieu d'homogénéisation", "40 mL par binôme", "250 mL"),
    ("Réactifs de dosage des protéines (Bradford) et de marqueurs enzymatiques", "selon kit", "1 coffret"),
    ("Échantillon témoin d'homogénat total", "2 mL par binôme", "commun"),
    ("Azote liquide (conserver l'homogénat si besoin)", "à disposition", "réservoir"),
  ],
  "securite": [
    "Milieu froid obligatoire (0–4 °C) : port de gants isolants, manip sous glace.",
    "Le broyat hépatique est un composé biologique : gants, blouse, lunettes, pas de pipetage à la bouche.",
    "Respecter rpm_max du rotor à 100 000 g ; vérifier l'absence de fissure sur les tubes avant course.",
    "Tubes fermés (caps) pour éviter fuites et aérosols lors de la décélération.",
    "Nettoyer toute projection sur le rotor (corrosion) ; contrôle visuel systématique.",
    "Ne jamais ouvrir la centrifugeuse avant l'arrêt complet et le déverrouillage thermique.",
  ],
  "protocole": [
    ("Étape 1 — Homogénéisation à froid (30 min)",
     ["Peser 5 g de foie sur glace ; ajouter 15 mL de milieu froid (rapport 1/3 m/v).",
      "Homogénéiser 6–10 coups de piston à la main, doucement, dans le mortier refroidi.",
      "Vérifier au microscope qu'une majorité de cellules est rompue sans fragmentation des noyaux.",
      "Filtrer éventuellement sur gaze ; noter le volume de l'homogénat total H."]),
    ("Étape 2 — Palier noyaux 600 g (30 min)",
     ["Répartir l'homogénat dans des tubes équilibrés à ±0,1 g.",
      "Centrifuger 600 g (calculer les rpm pour le rotor) pendant 10 min à 4 °C.",
      "Récupérer le surnageant S1 (conserver) ; resuspendre le culot N dans 5 mL de milieu.",
      "Conserver N (noyaux) sur glace pour marqueur (ADN/histone)."]),
    ("Étape 3 — Palier mitochondries 10 000 g (35 min)",
     ["Centrifuger S1 à 10 000 g pendant 15 min à 4 °C (tubes équilibrés).",
      "Récupérer le surnageant S2 ; resuspendre le culot M (mitochondries) dans 3 mL.",
      "Conserver M (marqueur : cytochrome c oxydase, succinate déshydrogénase)."]),
    ("Étape 4 — Palier microsomes 100 000 g (45 min)",
     ["Centrifuger S2 à 100 000 g pendant 60 min à 4 °C (ultracentrifugeuse).",
      "Récupérer le cytosol final C (surnageant) ; resuspendre le culot P (microsomes) dans 2 mL.",
      "Conserver P (marqueur : glucose-6-phosphatase, NADPH cyt. P450 réductase)."]),
    ("Étape 5 — Dosage et marqueurs (30 min)",
     ["Dosage de la protéine (Bradford) sur H, N, M, P, C : noter mg/mL.",
      "Mesurer l'activité du marqueur mitochondrial sur H et M (U/mL).",
      "Calculer l'activité spécifique (U/mg) et l'enrichissement de M vs H.",
      "Calculer le rendement de M (activité totale M / activité totale H)."]),
  ],
  "resultats": [
    "Schéma du fractionnement avec volumes et RCF de chaque palier.",
    "Tableau des masses de protéine et activités spécifiques par fraction.",
    "Enrichissement et rendement de la fraction mitochondriale.",
    "Interprétation : pureté estimée, contaminations probables (fuites de LDH cytosolique).",
  ],
  "questions": [
    "Pourquoi le milieu d'homogénéisation est-il isotonique (saccharose 0,25 M) et froid ?",
    "Le culot à 600 g est-il une fraction pure ? Quels contaminants attendre ?",
    "Quel marqueur utiliseriez-vous pour détecter une contamination cytosolique du culot mitochondrial ?",
    "Commentez l'intérêt d'équilibrer les tubes à 100 000 g (énergie en jeu).",
    "Pourquoi 60 min à 100 000 g et seulement 10 min à 600 g ?",
    "Si l'enrichissement mitochondrial est de 1,2 seulement, quelle erreur de protocole suspectez-vous ?",
  ],
  "organisation": ("L'ultracentrifugeuse (100 000 g) étant unique et lente, la séance est organisée en "
                   "ateliers décalés : les binômes 1–2 réalisent l'homogénat et le palier 600 g pendant "
                   "que les binômes 3–5 préparent leurs réactifs et le dosage protéique. Les culots "
                   "intermédiaires (S1, S2) sont conservés sur glace et échangés pour la course commune "
                   "à 100 000 g. Un binôme pilote la machine sous surveillance, les autres exploitent "
                   "leurs données sur tableur projeté. Les marqueurs sont lus en fin de séance sur un "
                   "poste spectrophotométrique partagé, et les résultats compilés en séance plénière."),
 },

 {
  "num": 3,
  "titre": "Centrifugation en gradient de densité (Percoll/Ficoll) — séparation isopycnique de cellules ou membranes",
  "duree": "2 h 40",
  "objectifs": [
    "Pré-former un gradient de Percoll (ou Ficoll) continu et comprendre sa stabilité.",
    "Distinguer expérimentalement séparation isopycnique et par vitesse de sédimentation.",
    "Placer un échantillon cellulaire et prédire la position d'équilibre à partir des densités.",
    "Récupérer les fractions et vérifier la cohérence avec les densités de flottabilité.",
  ],
  "materiel_commun": [
    ("Centrifugeuse haute vitesse réfrigérée (rotor balancé si possible)", "1 pour 2 binômes"),
    ("Tubes à gradient (13–17 mL, adaptés au rotor)", "6 par binôme"),
    ("Gradient maker (ou pipetage en couches)",
 "1 par binôme"),
    ("Micro-pipettes P200, P1000, P5000", "1 jeu par binôme"),
    ("Bain de glace, support vertical, chronomètre", "commun"),
    ("Seringue et aiguille mousse pour la récupération par le fond", "1 par binôme"),
    ("Suspension de cellules ou de membranes (témoins de densités connues)", "par binôme"),
  ],
  "reactifs": [
    ("Percoll™ (colloïde de silice-PVP, densité ~1,13 g/mL)", "15 mL par binôme", "1 flacon"),
    ("Milieu isotonique (PBS ou saccharose 0,25 M)", "100 mL par binôme", "500 mL"),
    ("Ficoll 400 (option gradient doux cellules)", "5 g par binôme", "commun"),
    ("Colorants de fractions (bleu Evans, rouge phénol) pour visualiser les bandes", "quelques gouttes", "commun"),
    ("Échantillons cellulaires témoins (ex. globules rouges lysés, lymphocytes)", "2 mL par binôme", "commun"),
  ],
  "securite": [
    "Percoll contient des particules de silice : manipulation sous hotte, gants, pas d'inhalation.",
    "Déchets de Percoll selon la filière chimique/humide (jamais à l'égout sans accord).",
    "Tubes équilibrés à ±0,1 g avec milieu de même densité (gradient sensible au déséquilibre).",
    "Gradient fragile : manipulation verticale, sans secousse, dépose en douceur sur le fond.",
    "Ne jamais ouvrir la machine avant l'arrêt complet ; respecter rpm_max du rotor balancé.",
    "Échantillons biologiques : précautions standard, déchets en conteneur adapté.",
  ],
  "protocole": [
    ("Étape 1 — Pré-formation du gradient (30 min)",
     ["Préparer une solution mère de Percoll à 90 % dans le milieu isotonique.",
      "Réaliser un gradient continu 10→60 % (densité 1,04→1,13 g/mL) à l'aide du gradient maker.",
      "Vérifier la linéarité par pesée de fractions témoin ou réfractométrie (option).",
      "Laisser reposer 10 min à froid pour stabiliser le gradient (pas de convection)."]),
    ("Étape 2 — Dépose de l'échantillon (20 min)",
     ["Déposer 0,5 mL de suspension cellulaire DOUCEMENT sur le sommet du gradient (pas de mélange).",
      "Ajouter une goutte de colorant témoin sur une rangée pour visualiser les bandes.",
      "Équilibrer les tubes opposés à ±0,1 g avec du milieu de même densité.",
      "Placer les tubes en position verticale/balancée sans secouer."]),
    ("Étape 3 — Centrifugation isopycnique (50 min)",
     ["Régler la température à 4 °C et la vitesse pour ~15 000 g (mode isopycnique, 30–45 min).",
      "Lancer ; observer l'apparition des bandes colorées à des hauteurs distinctes.",
      "NE PAS dépasser le temps d'équilibre (au-delà, plus aucun déplacement).",
      "Arrêter à l'équilibre ; noter les positions des bandes (cm du sommet)."]),
    ("Étape 4 — Récupération et mesure (35 min)",
     ["Percer le fond du tube et collecter des fractions de 0,5 mL (ou pipetage par le haut).",
      "Mesurer la densité de chaque fraction (réfractomètre ou pesée) et noter la couleur.",
      "Relever la position de chaque bande et la densité locale correspondante.",
      "Comparer aux densités de flottabilité théoriques des cellules/membranes déposées."]),
    ("Étape 5 — Bilan et nettoyage (25 min)",
     ["Tracer densité du milieu en fonction de la hauteur (profil du gradient).",
      "Placer chaque bande sur le profil et valider la relation ρ_particule = ρ_milieu.",
      "Rincer abondamment le rotor et les tubes ; éliminer le Percoll selon la filière.",
      "Consigner les numéros de série et les observations dans le cahier."]),
  ],
  "resultats": [
    "Profil de densité du gradient (ρ en fonction de la hauteur, cm).",
    "Positions et densités des bandes récupérées.",
    "Tableau : densité de flottabilité attendue vs densité mesurée à la bande.",
    "Conclusion sur la validité du mode isopycnique et la résolution obtenue.",
  ],
  "questions": [
    "Pourquoi le gradient de Percoll est-il pré-formé avant la course (et non auto-formé ici) ?",
    "Une cellule de densité 1,15 g/mL dans ce gradient (max 1,13) finira où ? Pourquoi ?",
    "En quoi différe-t-on de la séparation par vitesse de sédimentation sur ce même échantillon ?",
    "Quel est l'intérêt de travailler à 4 °C sur des cellules vivantes ?",
    "Pourquoi Percoll plutôt que CsCl pour ces cellules ?",
    "Si deux bandes se superposent, quelle manipulation de gradient proposeriez-vous ?",
  ],
  "organisation": ("Les 5 binômes préparent chacun un gradient (étapes 1–2) avec des échantillons de "
                   "densités différentes (globules rouges, lymphocytes, membranes) pour comparer en "
                   "séance les positions d'équilibre. La centrifugation isopycnique (étape 3) se fait en "
                   "parallèle sur 2 à 3 machines ; les binômes dont la machine tourne exploitent le "
                   "temps de course pour tracer leur profil de densité sur tableur. La récupération "
                   "(étape 4) est mutualisée et les résultats compilés sur une feuille projetée : on "
                   "y vérifie collectivement que chaque bande s'arrête bien à la densité de "
                   "flottabilité annoncée, illustrant la définition même de l'isopycnie."),
 },
]

GRILLE_TP = [
 ("Préparation et connaissance du protocole (interrogation orale d'entrée)", "3 points"),
 ("Respect des consignes de sécurité (équilibrage, vitesse, biologique)", "3 points"),
 ("Maîtrise gestuelle : pipetage, homogénéisation, équilibrage, dépose sur gradient", "3 points"),
 ("Cahier de laboratoire : traçabilité, lots, numéros de série, notation en temps réel", "2 points"),
 ("Qualité des données brutes : calculs rpm/RCF, masses d'équilibrage, profils", "4 points"),
 ("Traitement des données : activité spécifique, enrichissement, densités, unités", "3 points"),
 ("Compte rendu : structure IMRaD, figures légendées, discussion critique", "2 points"),
 ("Total", "20 points"),
]

# =============================================================================
# BIBLIOGRAPHIE — APA 7
# =============================================================================
BIBLIO = [
 "Graham, J. M., & Rickwood, D. (Éds.). (2001). Subcellular fractionation: A practical approach "
 "(2ᵉ éd.). Oxford University Press.",

 "Rickwood, D. (Éd.). (1992). Preparative centrifugation: A practical approach. IRL Press at "
 "Oxford University Press.",

 "Harris, D. C., & Lucy, C. A. (2020). Quantitative chemical analysis (10ᵉ éd.). W. H. Freeman.",

 "Wilson, K., & Walker, J. (Éds.). (2018). Principles and techniques of biochemistry and molecular "
 "biology (8ᵉ éd.). Cambridge University Press.",

 "Voet, D., Voet, J. G., & Pratt, C. W. (2016). Fundamentals of biochemistry: Life at the molecular "
 "level (5ᵉ éd.). John Wiley & Sons.",

 "Alberts, B., Johnson, A., Lewis, J., Raff, M., Roberts, K., & Walter, P. (2014). Molecular "
 "biology of the cell (6ᵉ éd.). Garland Science.",

 "Sambrook, J., & Russell, D. W. (2001). Molecular cloning: A laboratory manual (3ᵉ éd.). Cold "
 "Spring Harbor Laboratory Press.",

 "Lehninger, A. L., Nelson, D. L., & Cox, M. M. (2021). Principles of biochemistry (8ᵉ éd.). "
 "W. H. Freeman.",

 "Price, C. A. (1982). Centrifugation in density gradients. Academic Press.",

 "Birnie, G. D., & Rickwood, D. (Éds.). (1978). Centrifugal separations in molecular and cell "
 "biology. Butterworths.",

 "Scott, D. J., & Winzor, D. J. (2014). Analytical ultracentrifugation: Instrumentation, theory and "
 "protein applications. Springer.",

 "Organisation internationale de normalisation. (2017). ISO/IEC 17025:2017 — Exigences générales "
 "concernant la compétence des laboratoires d'essais et d'étalonnages. ISO.",

 "Agence nationale de sécurité du médicament et des produits de santé. (2018). Bonnes pratiques de "
 "laboratoire — guide de sécurité en laboratoire de biologie. ANSM.",

 "European Centre for Disease Prevention and Control. (2019). Biorisk management in laboratories. "
 "ECDC.",
]

GLOSSAIRE = [
 ("RCF (Relative Centrifugal Force)", "Accélération de centrifugation en multiples de g (1 g = "
  "9,80665 m·s⁻²) ; RCF = 1,118×10⁻⁵·r(mm)·(rpm)²."),
 ("rpm", "Tours par minute : vitesse de rotation de l'arbre, sans indication de la force réellement "
  "subie par l'échantillon."),
 ("Facteur k", "Caractéristique du rotor : t·k = constante entre deux rotors ; plus k est petit, plus "
  "le rotor sédimente vite."),
 ("Coefficient de sédimentation s", "Vitesse de sédimentation par unité d'accélération (Svedberg, "
  "1 S = 10⁻¹³ s) ; s ∝ a²·Δρ/η."),
 ("Sédimentation différentielle", "Séparation par paliers de RCF croissants ; la position dépend du "
  "temps et de s (on arrête avant le fond)."),
 ("Isopycnique", "Séparation à l'équilibre de densité ; la particule s'arrête où ρ_milieu = "
  "ρ_particule, indépendamment du temps."),
 ("Rotor à angle fixe", "Tubes inclinés, trajectoire courte → sédimentation rapide, pellet compact."),
 ("Rotor balancé (swing-bucket)", "Tubes qui basculent à l'horizontale, trajectoire longue → séparation "
  "propre, préserve la viabilité cellulaire."),
 ("Rotor vertical", "Tubes parallèles à l'axe, trajectoire radiale très courte → ultra-rapide sur "
  "gradients denses."),
 ("Gradient de saccharose", "Milieu 1,04–1,30 g/mL, peu toxique, pour la séparation des organites par "
  "vitesse de sédimentation."),
 ("CsCl", "Chlorure de césium, gradient dense ~1,90 g/mL, pour l'isopycnique d'ADN et de virus."),
 ("Percoll", "Colloïde de silice-PVP, 1,13–1,30 g/mL, iso-osmotique, idéal pour cellules et organites "
  "vivants."),
 ("Iodixanol (OptiPrep™)", "Milieu iodé iso-osmotique jusqu'à 1,32 g/mL, faible toxicité, référence pour "
  "membranes et protéines."),
 ("Activité spécifique", "Activité enzymatique par mg de protéine ; base du calcul d'enrichissement "
  "d'une fraction."),
 ("Marqueur enzymatique", "Enzyme caractéristique d'un organite (ex. cytochrome c oxydase pour les "
  "mitochondries) permettant de suivre la pureté d'un fractionnement."),
 ("Ultracentrifugation analytique", "Appareil équipé d'optiques intégrées mesurant la sédimentation en "
  "continu (caractérisation, non préparation)."),
]
