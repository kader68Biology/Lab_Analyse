#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 2 — TECHNIQUES DE CENTRIFUGATION  (L3 Techniques de laboratoire)
 Script 0/5 : REFERENTIEL DE CONTENU (source unique de verite)
=============================================================================
"""
from __future__ import annotations

META = {
    "etablissement": "Université — Faculté des Sciences de la Nature et de la Vie",
    "parcours": "Licence 3 — Techniques de laboratoire en Biochimie-Génétique",
    "module": "MODULE 2 — TECHNIQUES DE CENTRIFUGATION",
    "volume": "Volume horaire : 20 h (8 h CM · 6 h TD · 6 h TP) — 2 crédits ECTS",
    "semestre": "Semestre 5 — Unité d'enseignement fondamentale UEF 3.1",
    "prerequis": ("Module 1 (Sécurité au laboratoire, métrologie, préparation des solutions et "
                  "dilutions) ; notions de biologie cellulaire (organites), de chimie des solutions "
                  "(densité, viscosité) et de mécanique newtonienne élémentaire."),
    "objectifs": [
        "Définir la sédimentation naturelle et accélérée et situer la centrifugation dans la chaîne analytique biochimique.",
        "Calculer le champ centrifuge F = m·ω²·r, la force centrifuge relative RCF et convertir rpm ↔ RCF en tenant compte de r_min / r_moy / r_max.",
        "Démontrer la constante 1,118 × 10⁻⁵ à partir des lois de la mécanique et appliquer la loi de Stokes et le coefficient de sédimentation s.",
        "Calculer le facteur k d'un rotor et transposer un protocole entre rotors de rayons et k différents.",
        "Classer les centrifugeuses (basse vitesse, haute vitesse, ultracentrifugeuse préparative et analytique) et choisir le type adapté à un objectif donné.",
        "Comparer les géométries de rotors (angle fixe, balancé, vertical, zonal) et justifier le choix en fonction de la résolution et du k-factor.",
        "Construire et exploiter des gradients de densité (discontinus et continus) avec saccharose, CsCl, Ficoll, Percoll et iodixanol.",
        "Distinguer les séparations zonales (rate-zonal, cinétiques) des séparations isopycniques (thermodynamiques) et justifier le choix avec l'arbre décisionnel.",
        "Réaliser un fractionnement subcellulaire en cascade (600 g → 10 000 g → 100 000 g), calculer rendements, enrichissements et puretés à l'aide d'enzymes marqueurs.",
        "Appliquer les règles de sécurité critique : équilibrage à ±0,1 g, dérating, énergie cinétique, compatibilité tubes, confinement des aérosols.",
        "Construire un arbre décisionnel complet reliant la nature de l'échantillon à la technique, au rotor, au gradient et aux conditions opératoires.",
        "Valider un protocole de centrifugation par un bilan quantitatif et discuter les sources de contamination croisée.",
    ],
    "competences": [
        "C1 — Mettre en œuvre une centrifugation (équilibrage, choix du rotor et du gradient) et en vérifier la conformité métrologique.",
        "C2 — Traiter des données de fractionnement (rendement, enrichissement, pureté) et interpréter un bilan de purification subcellulaire.",
        "C3 — Documenter un protocole de centrifugation selon les bonnes pratiques de laboratoire (traçabilité, registre rotor, sécurité).",
        "C4 — Argumenter le choix d'une stratégie de centrifugation (zonale vs isopycnique) et en discuter les limites de manière critique.",
    ],
    "evaluation": ("Contrôle continu CC1 (1 h 30, chapitres 1 à 5) 20 % · Comptes rendus de TP 30 % · "
                   "Examen final écrit (1 h 30, tous chapitres) 50 %."),
}

PROGRESSION = [
    ("Séance 1 (CM, 2 h)", "Définitions, historique, anatomie des centrifugeuses, types d'appareils, "
     "principes physiques (F, RCF, ω, loi de Stokes)", "Chap. 1 et 2"),
    ("Séance 2 (CM, 2 h)", "Classification des techniques, rotors (géométrie, k-factor, dérating), "
     "gradients de densité (nature et mise en œuvre)", "Chap. 3 et 4"),
    ("Séance 3 (CM, 2 h)", "Séparation zonale vs isopycnique, fractionnement subcellulaire, "
     "enzymes marqueurs, bilan de fractionnement", "Chap. 5 et 6"),
    ("Séance 4 (CM, 2 h)", "Applications biochimie-génétique, sécurité critique, arbre décisionnel, "
     "dépannage et perspectives", "Chap. 7 à 9"),
    ("TD 1 (2 h)", "Conversion rpm ↔ RCF, démonstration constante 1,118×10⁻⁵, loi de Stokes, "
     "facteur k et transposition entre rotors", "Chap. 1 à 3"),
    ("TD 2 (2 h)", "Gradients de densité, Meselson-Stahl, coefficient s, non-additivité des S, "
     "bilan de fractionnement subcellulaire", "Chap. 4 à 6"),
    ("TD 3 (2 h)", "Sécurité (énergie cinétique, équilibrage), arbre décisionnel, QCM commenté "
     "et exercices de synthèse", "Chap. 7 à 9"),
    ("TP 1 (3 h)", "Prise en main et métrologie de la centrifugation : équilibrage ±0,01 g, "
     "vérification RCF = f(rpm²), effet durée/RCF sur culottage de levures", "TP 1"),
    ("TP 2 (3 h)", "Fractionnement subcellulaire d'un homogénat de foie : cascade 600 g → 10 000 g → "
     "100 000 g, dosage protéique et enzymes marqueurs, bilan complet", "TP 2"),
    ("TP 3 (3 h)", "Gradient de densité Ficoll 1,077 : isolement des cellules mononucléées du sang, "
     "construction du gradient, contrôle réfractométrique, comptage et viabilité", "TP 3"),
]

COURS = [

(1, "Définitions, principes généraux et types de centrifugeuses", [
 ("h3", "1.1 Sédimentation naturelle et sédimentation accélérée"),
 ("p", "La sédimentation est le mouvement d'une particule sous l'effet de la pesanteur. "
       "En l'absence de tout champ extérieur, la vitesse de sédimentation d'une sphère de diamètre d "
       "et de densité ρ_p dans un liquide de densité ρ_l et de viscosité η est donnée par la loi de Stokes. "
       "Cette vitesse est généralement très faible (quelques µm·min⁻¹ pour des cellules)."),
 ("p", "La centrifugation consiste à soumettre l'échantillon à un champ centrifuge artificiel "
       "beaucoup plus intense que g. Le rapport de ce champ à la pesanteur s'appelle la force centrifuge "
       "relative (RCF) et s'exprime en multiples de g. Une ultracentrifugeuse moderne peut atteindre "
       "plus de 1 000 000 g, ce qui réduit le temps de sédimentation de plusieurs jours à quelques heures."),
 ("cle", "La centrifugation n'est pas une technique de séparation absolue : elle sépare selon la "
         "taille, la forme et la densité des particules."),
 ("h3", "1.2 Place de la centrifugation dans la chaîne analytique"),
 ("p", "La centrifugation intervient à de nombreuses étapes du travail biochimique : "
       "culottage de bactéries après culture, clarification d'un lysat, préparation de plasma ou de "
       "sérum, fractionnement subcellulaire, purification de virus ou de vésicules extracellulaires."),
 ("h3", "1.3 Historique"),
 ("p", "En 1923, Theodor Svedberg construit la première ultracentrifugeuse et mesure "
       "le coefficient de sédimentation des protéines. Il reçoit le prix Nobel de chimie en 1926."),
 ("h3", "1.4 Anatomie d'une centrifugeuse"),
 ("puces", [
   "Moteur électrique (jusqu'à 100 000 tr·min⁻¹ en ultracentrifugation)",
   "Arbre de transmission et système d'étanchéité",
   "Chambre de centrifugation avec blindage (énergie cinétique stockée)",
   "Rotor (fixe ou amovible) portant les tubes",
   "Couvercle de confinement et système de verrouillage",
   "Système de réfrigération et de vide (ultracentrifugeuses)",
 ]),
 ("h3", "1.5 Types de centrifugeuses"),
 ("tab", ("Tableau 1.1 — Classification des centrifugeuses",
   ["Type", "Vitesse max (rpm)", "RCF max (g)", "Applications principales"],
   [["Microcentrifugeuse de paillasse", "14 000–16 000", "16 000–20 000", "Culottage bactérien, mini-preps"],
    ["Centrifugeuse de paillasse réfrigérée", "6 000–8 000", "5 000–8 000", "Plasma, sérum, cultures cellulaires"],
    ["Centrifugeuse haute vitesse", "20 000–25 000", "50 000–60 000", "Fractionnement subcellulaire, organites"],
    ["Ultracentrifugeuse préparative", "80 000–100 000", "500 000–1 000 000", "Purification de virus, ribosomes"],
    ["Ultracentrifugeuse analytique (AUC)", "60 000–70 000", "300 000–500 000", "Masse molaire absolue, oligomérie"]])),
 ("fig", "fig01_principe_sedimentation"),
 ("retenir", "Une centrifugeuse est définie par trois paramètres : vitesse maximale du rotor, "
             "rayon maximal et système de réfrigération/vide."),
]),

(2, "Principes physiques et lois en vigueur", [
 ("h3", "2.1 Champ centrifuge et force centrifuge relative (RCF)"),
 ("p", "Une particule de masse m située à une distance r de l'axe de rotation subit une force "
       "centrifuge F = m · ω² · r, où ω est la vitesse angulaire en rad·s⁻¹."),
 ("eq", "ω = 2πN / 60     (N en tr·min⁻¹)"),
 ("eq", "RCF = (ω² · r) / g = 1,118 × 10⁻⁵ · r · (rpm)²     (r en cm)"),
 ("p", "Démonstration de la constante : (2π/60)² / (9,80665 × 100) = 1,1182 × 10⁻⁵"),
 ("attention", "Lorsque r est exprimé en mm, la constante devient 1,118 × 10⁻⁶."),
 ("eq", "Formule inverse : rpm = √(RCF / (1,118 × 10⁻⁵ · r))"),
 ("h3", "2.2 r_min, r_moy, r_max"),
 ("p", "Le rayon varie selon la position du tube dans le rotor. Le RCF annoncé correspond "
       "généralement à r_max ou r_moy."),
 ("h3", "2.3 Loi de Stokes et vitesse de sédimentation"),
 ("eq", "v = [d² · (ρ_p − ρ_l) · ω² · r] / (18 · η)"),
 ("h3", "2.4 Coefficient de sédimentation s"),
 ("p", "Le coefficient de sédimentation s est défini par s = v / (ω² · r) et s'exprime en "
       "svedberg (1 S = 10⁻¹³ s). Important : les valeurs S ne s'additionnent pas."),
 ("h3", "2.5 Facteur k du rotor"),
 ("eq", "k = ln(r_max / r_min) × 10¹³ / (3 600 · ω²)     (k en heures)"),
 ("eq", "t (h) = k / s     ou     t₂ = t₁ × (k₂ / k₁)"),
 ("h3", "2.6 Équation de Svedberg"),
 ("eq", "M = s · R · T / [D · (1 − v̄ · ρ)]"),
 ("fig", "fig02_rcf_rpm"),
 ("retenir", "Cinq grandeurs gouvernent la sédimentation : RCF, r, s, η et k."),
]),

(3, "Classification des techniques de centrifugation", [
 ("h3", "3.1 Basse vitesse (< 6 000 rpm, < 8 000 g)"),
 ("p", "Utilisée pour le culottage de cellules entières, la préparation de plasma/sérum "
       "(1 500 g / 10 min), la clarification de lysats bactériens."),
 ("h3", "3.2 Haute vitesse (jusqu'à 25 000 rpm, ≈ 60 000 g)"),
 ("p", "Domaine des organites (mitochondries, lysosomes, peroxysomes, noyaux)."),
 ("h3", "3.3 Ultracentrifugation préparative (jusqu'à 100 000 rpm, > 1 000 000 g)"),
 ("p", "Utilisée pour la purification de virus, de vésicules extracellulaires, de ribosomes."),
 ("h3", "3.4 Ultracentrifugation analytique (AUC)"),
 ("p", "L'AUC combine la séparation et l'analyse optique en temps réel (absorbance et interférométrie)."),
 ("tab", ("Tableau 3.1 — Comparaison des domaines de centrifugation",
   ["Domaine", "RCF max", "Applications", "Coût"],
   [["Basse vitesse", "< 8 000 g", "Plasma, sérum, cultures", "Faible"],
    ["Haute vitesse", "60 000 g", "Organites, fractionnement", "Moyen"],
    ["Ultracentrifugation préparative", "> 500 000 g", "Virus, vésicules, ribosomes", "Élevé"],
    ["AUC analytique", "500 000 g", "Masse absolue, oligomérie", "Très élevé"]])),
 ("fig", "fig03_types_centrifugeuses"),
 ("retenir", "Le choix du domaine dépend du RCF requis et de la taille des particules."),
]),

(4, "Rotors : géométrie et comparaison critique", [
 ("h3", "4.1 Rotor à angle fixe (20–45°)"),
 ("p", "Trajet de sédimentation court, culot formé sur la paroi latérale du tube, k-factor faible."),
 ("h3", "4.2 Rotor balancé (swing-bucket)"),
 ("p", "Trajet long, culot formé au fond du tube, meilleure résolution en gradient de densité."),
 ("h3", "4.3 Rotor vertical"),
 ("p", "Trajet le plus court, gradients très rapides, mais réorientation du gradient au démarrage et à l'arrêt."),
 ("h3", "4.4 Paramètres critiques d'un rotor"),
 ("puces", [
   "Capacité (nombre et volume des tubes)",
   "Vitesse maximale gravée sur le rotor (jamais à dépasser)",
   "Facteur k (plus faible = plus efficace)",
   "Dérating obligatoire pour les solutions denses (CsCl ρ > 1,2)",
   "Fatigue mécanique : registre d'utilisation, nombre de cycles, durée de vie",
 ]),
 ("fig", "fig04_rotors"),
 ("attention", "Un rotor d'ultracentrifugeuse emmagasine une énergie cinétique E_c = ½ I ω² "
               "équivalente à plusieurs centaines de kilojoules."),
 ("retenir", "Le choix du rotor résulte d'un compromis entre vitesse de sédimentation (k faible), "
             "résolution (trajet long) et capacité."),
]),

(5, "Gradients de densité : nature et mise en œuvre", [
 ("h3", "5.1 Comparaison critique des milieux de gradient"),
 ("tab", ("Tableau 5.1 — Milieux de gradient de densité",
   ["Milieu", "Plage densité (g·cm⁻³)", "Viscosité", "Osmolarité", "Toxicité"],
   [["Saccharose", "1,00–1,30", "Élevée", "Élevée", "Nulle"],
    ["CsCl", "1,00–1,90", "Faible", "Très élevée", "Modérée"],
    ["Ficoll", "1,00–1,15", "Élevée", "Faible", "Nulle"],
    ["Percoll", "1,00–1,13", "Faible", "Faible", "Nulle"],
    ["Iodixanol (OptiPrep)", "1,00–1,32", "Faible", "Faible", "Nulle"]])),
 ("h3", "5.2 Gradients discontinus et continus"),
 ("p", "Les gradients discontinus (par couches) sont simples à préparer. Les gradients continus "
       "peuvent être formés par un formeur à deux chambres, par la méthode gel/dégel, ou par "
       "autoformation en champ centrifuge (CsCl et Percoll)."),
 ("h3", "5.3 Récolte des fractions"),
 ("puces", [
   "Par le haut (pipetage ou piston)",
   "Par piqûre du fond du tube (aiguille)",
   "Par déplacement du gradient avec un milieu plus dense",
 ]),
 ("fig", "fig06_gradients"),
 ("retenir", "Le choix du milieu de gradient dépend de la densité cible, de la viscosité "
             "souhaitée et de la nécessité de conserver la viabilité cellulaire."),
]),

(6, "Séparation par vitesse de sédimentation vs isopycnique", [
 ("h3", "6.1 Séparation zonale (rate-zonal)"),
 ("p", "La séparation s'effectue selon le coefficient de sédimentation s. Elle est cinétique : "
       "le temps est critique. On arrête la centrifugation avant l'équilibre."),
 ("h3", "6.2 Séparation isopycnique"),
 ("p", "La séparation s'effectue selon la densité flottante ρ. Elle est thermodynamique : "
       "à l'équilibre le temps n'influe plus."),
 ("h3", "6.3 Densités flottantes de référence"),
 ("puces", [
   "ADN natif en CsCl ≈ 1,70 g·cm⁻³",
   "ARN ≈ 1,90 g·cm⁻³",
   "Protéines ≈ 1,30 g·cm⁻³",
 ]),
 ("h3", "6.4 Expérience de Meselson et Stahl (1958)"),
 ("p", "Démonstration historique de la réplication semi-conservative de l'ADN."),
 ("fig", "fig07_zonale_vs_isopycnique"),
 ("fig", "fig10_meselson_stahl"),
 ("retenir", "Zonale = cinétique (temps critique, séparation par s) ; Isopycnique = thermodynamique "
             "(équilibre, séparation par densité flottante)."),
]),

(7, "Fractionnement subcellulaire — protocole de référence", [
 ("h3", "7.1 Homogénéisation"),
 ("p", "L'homogénéisation doit rompre les cellules tout en préservant les organites. "
       "Méthodes : Potter-Elvehjem, Dounce, Waring blender, azote liquide + mortier."),
 ("h3", "7.2 Tampon d'homogénéisation type"),
 ("p", "Saccharose 0,25 M (isotonique), Tris-HCl 10–50 mM pH 7,4, EDTA 1 mM, "
       "inhibiteurs de protéases (cocktail sans EDTA)."),
 ("h3", "7.3 Centrifugation différentielle en cascade (protocole de référence)"),
 ("eq", "600 g / 10 min  →  noyaux et débris cellulaires"),
 ("eq", "10 000 g / 20 min → mitochondries, lysosomes, peroxysomes"),
 ("eq", "100 000 g / 60 min → microsomes et membranes → cytosol"),
 ("h3", "7.4 Enzymes marqueurs et bilan de fractionnement"),
 ("tab", ("Tableau 7.1 — Enzymes marqueurs des compartiments subcellulaires",
   ["Compartiment", "Enzyme marqueur"],
   [["Cytosol", "Lactate déshydrogénase (LDH)"],
    ["Mitochondries", "Succinate déshydrogénase ou Citrate synthase"],
    ["Lysosomes", "Phosphatase acide"],
    ["Peroxysomes", "Catalase"],
    ["Réticulum endoplasmique", "Glucose-6-phosphatase"],
    ["Membrane plasmique", "5′-nucléotidase"]])),
 ("fig", "fig08_fractionnement"),
 ("fig", "fig09_marqueurs_enzymatiques"),
 ("retenir", "Le fractionnement subcellulaire est un art. Chaque étape doit être contrôlée "
             "par dosage protéique et dosage d'au moins deux enzymes marqueurs."),
]),

(8, "Applications en biochimie-génétique et sécurité", [
 ("h3", "8.1 Applications courantes"),
 ("puces", [
   "Culottage bactérien après culture (4 000–6 000 g / 10 min)",
   "Préparation plasmatique et sérique (1 500 g / 10 min)",
   "Séparation des cellules mononucléées sur Ficoll 1,077",
   "Extraction d'ADN plasmidique en gradient CsCl-bromure d'éthidium",
   "Purification de virus et de vésicules extracellulaires",
 ]),
 ("h3", "8.2 Sécurité — chapitre à traiter avec le plus grand sérieux"),
 ("attention", "L'équilibrage des tubes doit être réalisé à ±0,1 g sur une balance de précision. "
               "Disposition symétrique obligatoire. Jamais de tube isolé."),
 ("p", "Vitesse maximale du rotor : jamais dépasser la valeur gravée. Dérating obligatoire "
       "pour les solutions de densité > 1,2."),
 ("eq", "Énergie cinétique stockée : E_c = ½ · I · ω²"),
 ("puces", [
   "Tubes : compatibilité chimique, remplissage minimal obligatoire en ultracentrifugation",
   "Confinement des aérosols pour les échantillons biologiques (godets étanches)",
   "Registre d'utilisation du rotor (nombre de cycles, date, vitesse, milieu)",
 ]),
 ("fig", "fig12_synthese_securite"),
 ("retenir", "La sécurité en centrifugation repose sur trois piliers : équilibrage parfait, "
             "respect de la vitesse maximale et du dérating, et connaissance de l'énergie "
             "cinétique stockée."),
]),

(9, "Arbre décisionnel, dépannage et perspectives", [
 ("h3", "9.1 Arbre décisionnel complet"),
 ("fig", "fig11_arbre_decisionnel"),
 ("p", "Nature de l'échantillon → Objectif → Technique → Rotor → Gradient → Conditions (g, durée, température)."),
 ("h3", "9.2 Guide de dépannage"),
 ("tab", ("Tableau 9.1 — Anomalies courantes et remèdes",
   ["Symptôme", "Cause probable", "Correction"],
   [["Vibrations importantes", "Déséquilibre > 0,2 g", "Pesée à ±0,1 g, disposition symétrique"],
    ["Culot mal formé", "Vitesse insuffisante ou temps trop court", "Augmenter RCF ou durée"],
    ["Gradient perturbé", "Démarrage/arrêt trop rapide", "Programmer accélération/décélération douce"]])),
 ("h3", "9.3 Perspectives"),
 ("puces", [
   "Ultracentrifugation analytique moderne (AUC) avec analyse c(s)",
   "Séparation des vésicules extracellulaires (exosomes) par gradients iodixanol",
   "Alternatives : filtration tangentielle, SEC, tri cellulaire magnétique (MACS)",
 ]),
 ("retenir", "L'arbre décisionnel doit être systématique. Devant un problème, vérifier d'abord "
             "l'équilibrage, puis le rotor, puis le gradient, puis les conditions opératoires."),
]),

]

# TD — PARTIE A
TD_SYNTHESE = [
 ("Expliquer pourquoi les coefficients de sédimentation ne s'additionnent pas. Illustrer "
  "avec l'exemple du ribosome 70 S.",
  "Le coefficient de sédimentation s dépend de la masse, de la forme et de la densité "
  "de la particule, mais aussi de ses interactions avec le solvant (frottement, "
  "hydratation). Lorsque deux sous-unités s'associent pour former un ribosome, la "
  "conformation globale change : la surface exposée au solvant n'est pas la somme des "
  "surfaces individuelles. C'est pourquoi 50 S + 30 S ≠ 70 S."),

 ("Démontrer la constante 1,118 × 10⁻⁵ à partir de F = m·ω²·r et de la définition du g.",
  "F = m · ω² · r     et     RCF = F / (m · g) = ω² · r / g\n"
  "ω = 2πN/60 → ω² = 4π² N² / 3 600\n"
  "RCF = (4π² / 3 600) × (N² r) / g\n"
  "Avec g = 980,665 cm·s⁻² et r en cm :\n"
  "RCF = 1,1182 × 10⁻⁵ · r · (rpm)² (r en cm)."),

 ("Comparer les rotors à angle fixe et balancé pour une séparation isopycnique en gradient "
  "de CsCl. Quel rotor choisir et pourquoi ?",
  "Pour une séparation isopycnique, la résolution dépend de la longueur du trajet de "
  "sédimentation et de la stabilité du gradient. Le rotor balancé (swing-bucket) offre "
  "un trajet long et un culot au fond, ce qui permet une meilleure résolution des bandes. "
  "Conclusion : choisir un rotor balancé pour les gradients isopycniques."),

 ("Un rotor a un facteur k = 45 et une vitesse maximale de 80 000 rpm. Un autre rotor "
  "a k = 120 à la même vitesse. Calculer le temps de sédimentation d'une particule "
  "de s = 80 S sur chacun des deux rotors.",
  "t (h) = k / s\n"
  "Rotor 1 : t₁ = 45 / 80 = 0,5625 h ≈ 34 min\n"
  "Rotor 2 : t₂ = 120 / 80 = 1,50 h = 90 min\n"
  "Le premier rotor est 2,7 fois plus rapide."),

 ("Calculer l'énergie cinétique stockée dans un rotor de moment d'inertie I = 0,25 kg·m² "
  "tournant à 80 000 rpm. Comparer à l'énergie d'une balle de 9 mm.",
  "ω = 2π × 80 000 / 60 = 8 378 rad·s⁻¹\n"
  "E_c = 0,5 · 0,25 · (8 378)² ≈ 8,82 × 10⁶ J ≈ 8,8 MJ\n"
  "Énergie balle = ½ · 0,008 · (350)² ≈ 490 J\n"
  "Le rotor contient l'équivalent de 18 000 balles de 9 mm."),

 ("Un protocole de 100 000 g / 60 min sur un rotor A (k = 45) doit être transposé sur un "
  "rotor B (k = 120). Calculer le nouveau temps.",
  "Temps : t_B = t_A × (k_B / k_A) = 60 × (120/45) = 160 min"),

 ("Pourquoi le dérating est-il obligatoire pour les solutions de CsCl ρ > 1,2 ?",
  "La contrainte mécanique sur le rotor augmente avec la densité du milieu. "
  "Pour ρ = 1,5, la réduction typique est de l'ordre de 15–20 %. "
  "Vitesse autorisée ≈ 70 000 × 0,82 ≈ 57 400 rpm."),

 ("Expliquer le rôle du vide en ultracentrifugation.",
  "Le vide (≈ 10⁻²–10⁻³ mbar) supprime le frottement de l'air sur le rotor, qui "
  "sinon produirait un échauffement considérable (plusieurs dizaines de degrés)."),

 ("Un échantillon de 5 mL doit être centrifugé à 100 000 g pendant 2 h sur un rotor "
  "ayant k = 80. Un autre rotor a k = 35 à la même vitesse maximale. Calculer les "
  "temps de sédimentation respectifs.",
  "t₁ = 80 / s     t₂ = 35 / s     (le rapport t₁/t₂ = 80/35 ≈ 2,29)\n"
  "Le second rotor est 2,3 fois plus rapide."),

 ("Expliquer la différence entre séparation zonale et isopycnique à l'aide de l'expérience "
  "de Meselson et Stahl.",
  "Dans l'expérience de Meselson-Stahl, l'ADN hybride et l'ADN léger ont la même taille "
  "mais des densités différentes : la séparation est isopycnique (thermodynamique, à l'équilibre)."),
]

# TD — PARTIE B
TD_EXOS = [
 ("Exercice 1 — Conversion rpm ↔ RCF avec r_min / r_moy / r_max",
  "Un rotor balancé a r_min = 6,5 cm, r_moy = 8,2 cm, r_max = 9,9 cm.\n"
  "a) Calculer le RCF à 5 000 rpm pour les trois rayons.\n"
  "b) Quelle vitesse (rpm) faut-il pour obtenir 3 000 g à r_moy ?",
  "a) RCF = 1,118e-5 × r × (rpm)²\n"
  "   RCF_min = 1 819 g | RCF_moy = 2 295 g | RCF_max = 2 772 g\n"
  "b) rpm = √(3 000 / (1,118e-5 × 8,2)) ≈ 5 720 rpm"),

 ("Exercice 2 — Démonstration de la constante 1,118 × 10⁻⁵",
  "Démontrer que (2π/60)² / (9,80665 × 100) = 1,1182 × 10⁻⁵ lorsque r est en cm.",
  "ω = 2πN/60 → ω² = 4π² N² / 3 600\n"
  "RCF = (4π² / 3 600) × (N² r) / g\n"
  "Avec g = 980,665 cm·s⁻² :\n"
  "RCF = 1,1182 × 10⁻⁵ · r · (rpm)² (r en cm)."),

 ("Exercice 3 — Transposition d'un protocole entre deux rotors",
  "Protocole de référence : 100 000 g pendant 90 min sur rotor A (r_max = 7,2 cm, k = 45).\n"
  "Rotor B : r_max = 5,8 cm, k = 78.\n"
  "a) Calculer la vitesse (rpm) à programmer sur le rotor B.\n"
  "b) Calculer le temps de sédimentation sur le rotor B.",
  "a) rpm_B = 35 355 × √(7,2/5,8) ≈ 39 400 rpm\n"
  "b) t_B = 90 × (78/45) = 156 min."),

 ("Exercice 4 — Facteur k et temps de sédimentation",
  "Un ribosome 80 S doit être culotté sur un rotor ayant k = 35 à 80 000 rpm.\n"
  "a) Calculer le temps de sédimentation.\n"
  "b) Sur un autre rotor k = 120 à la même vitesse, quel temps faut-il ?",
  "a) t = 35 / 80 = 0,4375 h ≈ 26 min\n"
  "b) t = 120 / 80 = 1,5 h = 90 min"),

 ("Exercice 5 — Loi de Stokes : vitesse de sédimentation",
  "Une bactérie (d = 1,5 µm, ρ_p = 1,08 g·cm⁻³) sédimente dans de l'eau à 20 °C "
  "(ρ_l = 1,00 g·cm⁻³, η = 1,00 cP) à 5 000 g (r_moy = 8 cm).\n"
  "a) Calculer la vitesse de sédimentation v en µm·min⁻¹.",
  "v = [d² (ρ_p − ρ_l) ω² r] / (18 η)\n"
  "v ≈ 13,4 µm·min⁻¹"),

 ("Exercice 6 — Coefficient de sédimentation et non-additivité",
  "Un ribosome 70 S a un coefficient s = 70 × 10⁻¹³ s. Ses sous-unités 50 S et 30 S "
  "ont respectivement s = 50 × 10⁻¹³ s et s = 30 × 10⁻¹³ s.\n"
  "Expliquer pourquoi 50 + 30 ≠ 70.",
  "Le s dépend de la forme et de l'hydratation. L'association compacte du ribosome "
  "réduit la surface de frottement par rapport à deux particules séparées."),

 ("Exercice 7 — Bilan de fractionnement subcellulaire",
  "Homogénat de foie : protéines 850 mg, activité LDH 12 750 U, activité SDH 4 250 U.\n"
  "Fraction 10 000 g : protéines 95 mg, LDH 380 U, SDH 3 040 U.\n"
  "Calculer pour la fraction mitochondriale : rendement, enrichissement et pureté.",
  "Rendement SDH = 71,5 %\n"
  "Enrichissement SDH = 6,4\n"
  "Pureté (contamination cytosol) = 3,0 %"),

 ("Exercice 8 — Préparation d'un gradient de densité",
  "Préparer 50 mL de gradient discontinu de saccharose 20–60 % (p/v) pour des tubes "
  "de 13,5 mL (5 couches de 2,7 mL).",
  "Couche 20 % : 0,583 g | Couche 40 % : 1,272 g | Couche 60 % : 2,089 g"),

 ("Exercice 9 — Énergie cinétique d'un rotor",
  "Rotor d'ultracentrifugeuse : I = 0,18 kg·m², vitesse maximale 100 000 rpm.\n"
  "Calculer E_c en MJ.",
  "E_c ≈ 9,9 MJ"),

 ("Exercice 10 — Équation de Svedberg",
  "Une protéine a s = 4,5 S et D = 6,2 × 10⁻⁷ cm²·s⁻¹ à 20 °C. v̄ = 0,73 cm³·g⁻¹, "
  "ρ = 1,00 g·cm⁻³. Calculer sa masse molaire M.",
  "M ≈ 66 500 g·mol⁻¹ (≈ 66,5 kDa)."),
]

# QCM
QCM = [
 ("Le RCF dépend :",
  ["du rayon considéré (r_min, r_moy ou r_max)", "uniquement de la vitesse du rotor",
   "uniquement de la masse de l'échantillon", "de la viscosité du milieu",
   "de la température uniquement"], 0,
  "Le RCF dépend explicitement du rayon."),

 ("La constante 1,118 × 10⁻⁵ s'applique lorsque r est exprimé en :",
  ["cm", "mm", "m", "µm", "pouces"], 0,
  "Lorsque r est en mm, la constante devient 1,118 × 10⁻⁶."),

 ("Le facteur k d'un rotor permet de :",
  ["calculer le temps de sédimentation t = k/s", "calculer le RCF",
   "mesurer la viscosité", "déterminer la densité du milieu",
   "calculer l'énergie cinétique"], 0,
  "t (h) = k / s."),

 ("En ultracentrifugation, le vide a pour rôle principal de :",
  ["supprimer le frottement de l'air et l'échauffement", "augmenter la vitesse",
   "réduire la consommation électrique", "protéger les échantillons de l'oxygène",
   "faciliter le freinage"], 0,
  "Sans vide, le frottement de l'air chaufferait le rotor."),

 ("Un déséquilibre de 1 g à 20 000 rpm peut :",
  ["détruire le rotor", "augmenter la vitesse", "réduire le temps de sédimentation",
   "améliorer la résolution", "aucun effet"], 0,
  "L'énergie libérée par un rotor déséquilibré est considérable."),

 ("La loi de Stokes indique que la vitesse de sédimentation varie comme :",
  ["le carré du diamètre de la particule", "le diamètre de la particule",
   "la racine carrée du diamètre", "la masse de la particule uniquement",
   "la densité du milieu uniquement"], 0,
  "v ∝ d²."),

 ("Le ribosome 70 S a un coefficient de sédimentation :",
  ["non additif des sous-unités 50 S et 30 S", "égal à 80 S",
   "indépendant de la forme", "indépendant de la température",
   "additif des sous-unités"], 0,
  "50 + 30 ≠ 70."),

 ("Pour une séparation isopycnique, le rotor préféré est :",
  ["balancé (swing-bucket)", "à angle fixe", "vertical",
   "zonal uniquement", "microcentrifugeuse"], 0,
  "Le trajet long et la stabilité du gradient favorisent le rotor balancé."),

 ("Le dérating est obligatoire lorsque la densité du milieu dépasse :",
  ["1,2 g·cm⁻³", "1,0 g·cm⁻³", "1,5 g·cm⁻³", "0,8 g·cm⁻³", "2,0 g·cm⁻³"], 0,
  "Les constructeurs imposent une réduction de vitesse pour les solutions denses."),

 ("L'énergie cinétique d'un rotor est proportionnelle à :",
  ["ω²", "ω", "1/ω", "ω³", "aucune des réponses"], 0,
  "E_c = ½ I ω²."),

 ("En fractionnement subcellulaire, la fraction 10 000 g contient principalement :",
  ["mitochondries, lysosomes, peroxysomes", "noyaux", "microsomes",
   "cytosol", "ribosomes"], 0,
  "600 g = noyaux ; 10 000 g = organites ; 100 000 g = microsomes."),

 ("L'enzyme marqueur des lysosomes est :",
  ["phosphatase acide", "LDH", "catalase", "glucose-6-phosphatase",
   "succinate déshydrogénase"], 0,
  "LDH = cytosol ; SDH = mitochondries ; catalase = peroxysomes."),

 ("La séparation zonale est :",
  ["cinétique (le temps est critique)", "thermodynamique (à l'équilibre)",
   "indépendante de la taille", "indépendante du coefficient s",
   "uniquement isopycnique"], 0,
  "On arrête avant l'équilibre pour séparer selon s."),

 ("La séparation isopycnique est :",
  ["thermodynamique (à l'équilibre)", "cinétique (le temps est critique)",
   "dépendante uniquement de la taille", "dépendante de la viscosité",
   "uniquement zonale"], 0,
  "À l'équilibre, chaque particule atteint sa densité flottante."),

 ("L'ADN natif en CsCl a une densité flottante d'environ :",
  ["1,70 g·cm⁻³", "1,30 g·cm⁻³", "1,90 g·cm⁻³", "1,10 g·cm⁻³", "1,50 g·cm⁻³"], 0,
  "ARN ≈ 1,90 ; protéines ≈ 1,30."),

 ("L'expérience de Meselson et Stahl a démontré :",
  ["la réplication semi-conservative de l'ADN", "la réplication conservative",
   "la réplication dispersive", "l'existence des lysosomes",
   "la structure de l'ARN"], 0,
  "Après une génération en ¹⁴N, tout l'ADN est hybride."),

 ("Le facteur k est d'autant plus faible que :",
  ["le rotor est plus efficace (trajet court)", "la vitesse est faible",
   "le rayon est grand", "la viscosité est élevée",
   "la densité du milieu est faible"], 0,
  "k faible → sédimentation rapide."),

 ("En ultracentrifugation, les tubes doivent être :",
  ["remplis au minimum à 80–100 % de leur volume", "remplis à 50 %",
   "laissés vides", "remplis de gaz inerte uniquement",
   "sans importance"], 0,
  "Un tube insuffisamment rempli s'effondre sous vide."),

 ("Le blindage de la chambre de centrifugation a pour rôle de :",
  ["contenir une éventuelle rupture du rotor", "réduire le bruit",
   "améliorer la réfrigération", "protéger contre les UV",
   "faciliter le nettoyage"], 0,
  "L'énergie cinétique stockée peut atteindre plusieurs MJ."),

 ("Pour transposer un protocole entre deux rotors, on utilise :",
  ["le rapport des facteurs k", "le rapport des vitesses uniquement",
   "le rapport des rayons uniquement", "la même durée",
   "le même RCF uniquement"], 0,
  "t₂ = t₁ × (k₂ / k₁)."),
]

def _melanger_qcm(items, graine: int = 20262):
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
              "fausse : −0,25 point (pénalité anti-hasard). Absence de réponse : 0 point.")

BAREME_TD = [
 ("Partie A — Questions de synthèse", "10 questions × 2 points", "20 points",
  "Exactitude scientifique 50 % · structure et rigueur de l'argumentation 30 % · usage du "
  "vocabulaire de la centrifugation normalisé et des unités SI 20 %."),
 ("Partie B — Exercices de calcul", "10 exercices × 4 points", "40 points",
  "Formule littérale posée 1 pt · application numérique avec unités 1,5 pt · chiffres "
  "significatifs et arrondi 0,5 pt · interprétation critique du résultat 1 pt."),
 ("Partie C — QCM", "20 questions × 1 point (−0,25 si faux)", "20 points",
  "Correction automatisée."),
 ("Total", "—", "80 points ramenés à 20", ""),
]

# TP
TP = [
{
 "num": 1,
 "titre": "Prise en main et métrologie de la centrifugation",
 "duree": "3 heures",
 "objectifs": [
   "Réaliser un équilibrage parfait à ±0,01 g près sur une balance de précision.",
   "Mesurer le rayon effectif d'un rotor et vérifier expérimentalement la relation RCF = f(rpm²).",
   "Étudier l'effet de la durée et du RCF sur le culottage d'une suspension de levures.",
 ],
 "materiel_commun": [
   ("Centrifugeuse de paillasse réfrigérée avec rotor balancé", "1 pour 2 binômes"),
   ("Balance de précision 0,01 g", "1 par binôme"),
   ("Tubes à centrifuger 50 mL", "20 par binôme"),
 ],
 "reactifs": [
   ("Suspension de levures Saccharomyces cerevisiae 10⁸ cellules·mL⁻¹", "50 mL par binôme", "300 mL"),
 ],
 "securite": [
   "Équilibrage obligatoire à ±0,01 g. Pesée des tubes appariés sur la même balance.",
   "Disposition symétrique des tubes dans le rotor (jamais de tube isolé).",
 ],
 "protocole": [
   ("Étape 1 — Équilibrage et métrologie du rotor (30 min)",
    ["Pesée à vide des 6 tubes de 50 mL sur la balance de précision.",
     "Ajustement avec de l'eau distillée pour obtenir des masses identiques à ±0,01 g.",
     "Mesure du rayon effectif (r_moy) avec un calibre."]),
   ("Étape 2 — Courbe de sédimentation des levures (60 min)",
    ["Préparer 6 tubes de 10 mL de suspension de levures diluée à 10⁷ cellules·mL⁻¹.",
     "Centrifuger à 3 000 g pendant 1, 2, 4, 8, 12 et 16 min.",
     "Mesurer A₆₀₀ du surnageant et calculer le pourcentage de sédimentation."]),
 ],
 "resultats": [
   "Tableau des masses des tubes après équilibrage (écart-type ≤ 0,01 g).",
   "Courbe de sédimentation des levures avec t₅₀ et t₉₀ déterminés graphiquement.",
 ],
 "questions": [
   "Pourquoi l'équilibrage doit-il être réalisé à ±0,01 g et non à ±0,1 g ?",
   "Comment la mesure du rayon effectif influe-t-elle sur le RCF calculé ?",
 ],
 "organisation": "Chaque binôme dispose d'un créneau de 45 min sur la centrifugeuse.",
},
{
 "num": 2,
 "titre": "Fractionnement subcellulaire d'un homogénat de foie de rat",
 "duree": "3 heures",
 "objectifs": [
   "Réaliser une homogénéisation douce (Potter-Elvehjem) préservant les organites.",
   "Effectuer une centrifugation différentielle en cascade (600 g → 10 000 g → 100 000 g).",
   "Dosser les protéines totales (BCA) et deux enzymes marqueurs (LDH et SDH).",
 ],
 "materiel_commun": [
   ("Potter-Elvehjem avec pilon en Teflon", "1 par binôme"),
   ("Centrifugeuse haute vitesse avec rotor angle fixe", "1 pour 2 binômes"),
 ],
 "reactifs": [
   ("Foie de rat frais 5 g par binôme", "25 g", "30 g"),
   ("Tampon d'homogénéisation : saccharose 0,25 M, Tris 50 mM pH 7,4, EDTA 1 mM", "100 mL par binôme", "600 mL"),
 ],
 "securite": [
   "Le foie est un matériel biologique potentiellement infectieux : gants, blouse, lunettes.",
 ],
 "protocole": [
   ("Étape 1 — Homogénéisation (30 min)",
    ["Peser 5,0 g de foie et ajouter 20 mL de tampon froid.",
     "Homogénéiser au Potter-Elvehjem (10 coups à vitesse moyenne, glace).",
     "Centrifuger 10 min à 600 g et 4 °C."]),
   ("Étape 2 — Centrifugation différentielle (60 min)",
    ["S1 centrifugé 20 min à 10 000 g → culot P2 (mitochondries).",
     "S2 centrifugé 60 min à 100 000 g → culot P3 (microsomes)."]),
 ],
 "resultats": [
   "Tableau complet des volumes, protéines totales, activités LDH et SDH.",
   "Bilan de fractionnement avec rendements, enrichissements et puretés.",
 ],
 "questions": [
   "Pourquoi le tampon contient-il du saccharose 0,25 M et non de l'eau ?",
   "Pourquoi les inhibiteurs de protéases doivent-ils être sans EDTA ?",
 ],
 "organisation": "La centrifugeuse haute vitesse est partagée par rotation.",
},
{
 "num": 3,
 "titre": "Gradient de densité Ficoll : isolement des cellules mononucléées du sang",
 "duree": "3 heures",
 "objectifs": [
   "Construire un gradient discontinu de Ficoll 1,077.",
   "Centrifuger et récolter les fractions (couche mononucléée).",
   "Contrôler la densité au réfractomètre et compter les cellules.",
 ],
 "materiel_commun": [
   ("Centrifugeuse de paillasse avec rotor balancé", "1 pour 2 binômes"),
   ("Tubes 50 mL coniques", "10 par binôme"),
   ("Réfractomètre Abbe", "1 commune"),
 ],
 "reactifs": [
   ("Ficoll-Paque PLUS (densité 1,077 g·cm⁻³)", "15 mL par binôme", "100 mL"),
   ("Sang total humain 10 mL", "50 mL", "60 mL"),
 ],
 "securite": [
   "Le sang humain est un matériel à risque biologique : port de gants nitrile, blouse, lunettes.",
 ],
 "protocole": [
   ("Étape 1 — Construction du gradient (20 min)",
    ["Dans un tube 50 mL, déposer 15 mL de Ficoll 1,077.",
     "Déposer lentement 10 mL de sang dilué 1:1 en PBS au-dessus du Ficoll."]),
   ("Étape 2 — Centrifugation et récolte (40 min)",
    ["Centrifuger 30 min à 800 g, 20 °C, accélération/décélération douces.",
     "Récolter la couche blanche interphase (cellules mononucléées)."]),
 ],
 "resultats": [
   "Photographie du gradient avant/après centrifugation.",
   "Nombre de cellules mononucléées par mL de sang et viabilité (%).",
 ],
 "questions": [
   "Pourquoi le sang doit-il être dilué avant dépôt sur le Ficoll ?",
   "Pourquoi l'accélération et la décélération doivent-elles être douces ?",
 ],
 "organisation": "Les 5 binômes travaillent en parallèle sur 5 tubes.",
},
]

GRILLE_TP = [
 ("Préparation et connaissance du protocole", "3 points"),
 ("Respect des consignes d'hygiène et de sécurité", "2 points"),
 ("Maîtrise gestuelle : équilibrage, pipetage, chargement de rotor", "3 points"),
 ("Cahier de laboratoire : traçabilité", "2 points"),
 ("Qualité des données brutes", "4 points"),
 ("Traitement des données : calculs de rendements, enrichissements, puretés", "3 points"),
 ("Compte rendu : structure IMRaD, discussion critique", "3 points"),
 ("Total", "20 points"),
]

BIBLIO = [
 "Beckman Coulter. (2023). Rotor safety and use guide. Beckman Coulter, Inc.",
 "de Duve, C. (1975). Exploring cells with a centrifuge. Science, 189(4198), 186-194.",
 "Graham, J. M., & Rickwood, D. (Éds.). (1997). Subcellular fractionation: A practical approach. Oxford University Press.",
 "Meselson, M., & Stahl, F. W. (1958). The replication of DNA in Escherichia coli. PNAS, 44(7), 671-682.",
 "Rickwood, D. (Éd.). (1992). Preparative centrifugation: A practical approach. Oxford University Press.",
 "Schuck, P. (2016). Sedimentation velocity analytical ultracentrifugation. CRC Press.",
 "Svedberg, T., & Pedersen, K. O. (1940). The ultracentrifuge. Oxford University Press.",
 "Wilson, K., & Walker, J. (Éds.). (2018). Principles and techniques of biochemistry and molecular biology (8ᵉ éd.). Cambridge University Press.",
]

GLOSSAIRE = [
 ("Coefficient de sédimentation (s)", "v / (ω² r) ; s'exprime en svedberg (1 S = 10⁻¹³ s). Ne s'additionne pas entre sous-unités."),
 ("Dérating", "Réduction de la vitesse maximale autorisée d'un rotor lorsque la densité du milieu dépasse 1,2 g·cm⁻³."),
 ("Énergie cinétique d'un rotor", "E_c = ½ I ω² ; peut atteindre plusieurs MJ."),
 ("Facteur k", "k = ln(r_max/r_min) × 10¹³ / (3 600 ω²) ; permet de calculer t = k/s."),
 ("Force centrifuge relative (RCF)", "RCF = 1,118 × 10⁻⁵ · r · (rpm)² (r en cm) ; exprimée en multiples de g."),
 ("Gradient isopycnique", "Séparation selon la densité flottante ρ ; thermodynamique, à l'équilibre."),
 ("Gradient zonal (rate-zonal)", "Séparation selon le coefficient s ; cinétique, le temps est critique."),
 ("Loi de Stokes", "v = d²(ρ_p − ρ_l)ω²r / (18η) ; vitesse de sédimentation d'une sphère."),
 ("r_min / r_moy / r_max", "Rayons minimal, moyen et maximal du tube dans le rotor."),
 ("Ultracentrifugation analytique (AUC)", "Technique combinant séparation et analyse optique en temps réel."),
]

print("✅ Contenu Module 2 Centrifugation chargé avec succès")