#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 2 — TECHNIQUES DE CENTRIFUGATION  (L3 Techniques de laboratoire)
 Script 0/5 : REFERENTIEL DE CONTENU (source unique de verite)
-----------------------------------------------------------------------------
 Ce module ne produit aucun fichier : il expose les structures de donnees
 (cours, TD, TP, QCM, bibliographie) consommees par :
      figures_module2_centri.py — 12 planches scientifiques
      docx_module2_centri.py    — polycopie Cours + TD + TP
      pptx_module2_centri.py    — diaporama de projection 16:9
      html_module2_centri.py    — version web interactive autonome
      audit_module2_centri.py   — audit technique + audit oral transcrit
-----------------------------------------------------------------------------
 Charte du module : en-tete bleu centrifugation #1a3d6d, Calibri, interligne 1,15,
 marges 2,0 cm, corriges en rouge sobre #a02c2c.
=============================================================================
"""
from __future__ import annotations

# =============================================================================
# METADONNEES
# =============================================================================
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

# =============================================================================
# PROGRESSION HORAIRE — 20 h
# =============================================================================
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

# =============================================================================
# COURS — 9 chapitres
# Structure : (numero, titre, [blocs])
#   bloc = ("h3"|"p"|"eq"|"puces"|"num"|"cle"|"attention"|"retenir"|"protocole"
#           |"fig"|"tab", contenu)
#   tab  = (titre, [entetes], [[cellules]])
# =============================================================================
COURS = [

# ---------------------------------------------------------------- CHAPITRE 1
(1, "Définitions, principes généraux et types de centrifugeuses", [
 ("h3", "1.1 Sédimentation naturelle et sédimentation accélérée"),
 ("p", "La sédimentation est le mouvement d'une particule sous l'effet de la pesanteur. "
       "En l'absence de tout champ extérieur, la vitesse de sédimentation d'une sphère de diamètre d "
       "et de densité ρ_p dans un liquide de densité ρ_l et de viscosité η est donnée par la loi de Stokes "
       "(voir chapitre 2). Cette vitesse est généralement très faible (quelques µm·min⁻¹ pour des cellules)."),
 ("p", "La centrifugation consiste à soumettre l'échantillon à un champ centrifuge artificiel "
       "beaucoup plus intense que g. Le rapport de ce champ à la pesanteur s'appelle la force centrifuge "
       "relative (RCF) et s'exprime en multiples de g. Une ultracentrifugeuse moderne peut atteindre "
       "plus de 1 000 000 g, ce qui réduit le temps de sédimentation de plusieurs jours à quelques heures."),
 ("cle", "La centrifugation n'est pas une technique de séparation absolue : elle sépare selon la "
         "taille, la forme et la densité des particules. Deux particules de même densité mais de "
         "tailles différentes sédimenteront à des vitesses différentes ; deux particules de même "
         "taille mais de densités différentes également."),
 ("h3", "1.2 Place de la centrifugation dans la chaîne analytique"),
 ("p", "La centrifugation intervient à de nombreuses étapes du travail biochimique : "
       "culottage de bactéries après culture, clarification d'un lysat, préparation de plasma ou de "
       "sérum, fractionnement subcellulaire, purification de virus ou de vésicules extracellulaires, "
       "concentration par ultrafiltration centrifuge, et analyse de l'agrégation protéique par "
       "ultracentrifugation analytique (AUC)."),
 ("h3", "1.3 Historique"),
 ("p", "En 1923, Theodor Svedberg (1884-1971) construit la première ultracentrifugeuse et mesure "
       "le coefficient de sédimentation des protéines. Il reçoit le prix Nobel de chimie en 1926. "
       "En 1947, Albert Claude, Christian de Duve et George Palade utilisent la centrifugation "
       "différentielle pour fractionner le cytoplasme et découvrent les lysosomes et les peroxysomes "
       "(Nobel 1974 pour de Duve)."),
 ("h3", "1.4 Anatomie d'une centrifugeuse"),
 ("puces", [
   "Moteur électrique (jusqu'à 100 000 tr·min⁻¹ en ultracentrifugation)",
   "Arbre de transmission et système d'étanchéité",
   "Chambre de centrifugation avec blindage (énergie cinétique stockée)",
   "Rotor (fixe ou amovible) portant les tubes",
   "Couvercle de confinement et système de verrouillage",
   "Système de réfrigération (jusqu'à −20 °C ou −80 °C en ultracentrifugation)",
   "Système de vide (ultracentrifugeuses uniquement, pour supprimer le frottement de l'air)",
   "Électronique de commande et capteurs de déséquilibre",
 ]),
 ("h3", "1.5 Types de centrifugeuses"),
 ("tab", ("Tableau 1.1 — Classification des centrifugeuses",
   ["Type", "Vitesse max (rpm)", "RCF max (g)", "Volume typique", "Applications principales"],
   [["Microcentrifugeuse de paillasse", "14 000–16 000", "16 000–20 000", "0,2–2 mL", "Culottage bactérien, mini-preps"],
    ["Centrifugeuse de paillasse réfrigérée", "6 000–8 000", "5 000–8 000", "15–50 mL", "Plasma, sérum, cultures cellulaires"],
    ["Centrifugeuse de sol grande capacité", "4 000–6 000", "4 000–6 000", "250–1 000 mL", "Récolte de biomasse, clarification"],
    ["Centrifugeuse haute vitesse", "20 000–25 000", "50 000–60 000", "10–50 mL", "Fractionnement subcellulaire, organites"],
    ["Ultracentrifugeuse préparative", "80 000–100 000", "500 000–1 000 000", "0,2–40 mL", "Purification de virus, vésicules, ribosomes"],
    ["Ultracentrifugeuse analytique (AUC)", "60 000–70 000", "300 000–500 000", "0,1–1 mL", "Masse molaire absolue, oligomérie, agrégats"],
    ["Centrifugeuse à flux continu", "10 000–20 000", "20 000–40 000", "plusieurs litres", "Production industrielle, récolte continue"],
    ["Cytocentrifugeuse", "1 000–2 000", "100–500", "0,1–1 mL", "Cytologie, étalement de cellules"]])),

 ("fig", "fig01_principe_sedimentation"),
 ("retenir", "Une centrifugeuse est définie par trois paramètres : vitesse maximale du rotor, "
             "rayon maximal et système de réfrigération/vide. Le choix du type dépend du RCF "
             "requis et du volume à traiter."),
]),

# ---------------------------------------------------------------- CHAPITRE 2
(2, "Principes physiques et lois en vigueur", [
 ("h3", "2.1 Champ centrifuge et force centrifuge relative (RCF)"),
 ("p", "Une particule de masse m située à une distance r de l'axe de rotation subit une force "
       "centrifuge F = m · ω² · r, où ω est la vitesse angulaire en rad·s⁻¹."),
 ("eq", "ω = 2πN / 60     (N en tr·min⁻¹)"),
 ("p", "La force centrifuge relative (RCF) est le rapport F / (m·g) :"),
 ("eq", "RCF = (ω² · r) / g = 1,118 × 10⁻⁵ · r · (rpm)²     (r en cm)"),
 ("p", "Démonstration de la constante :"),
 ("eq", "(2π/60)² / (9,80665 × 100) = (0,010472)² / 980,665 ≈ 1,1182 × 10⁻⁵"),
 ("attention", "Lorsque r est exprimé en mm, la constante devient 1,118 × 10⁻⁶. "
               "Toujours vérifier l'unité du rayon dans la notice du rotor."),
 ("eq", "Formule inverse : rpm = √(RCF / (1,118 × 10⁻⁵ · r))"),
 ("h3", "2.2 r_min, r_moy, r_max et leur incidence"),
 ("p", "Le rayon varie selon la position du tube dans le rotor. Les constructeurs indiquent "
       "généralement trois valeurs : r_min (fond du tube le plus proche de l'axe), r_moy "
       "(milieu du tube) et r_max (fond du tube le plus éloigné). Le RCF annoncé correspond "
       "le plus souvent à r_max ou r_moy ; il faut toujours le préciser dans un protocole."),
 ("h3", "2.3 Loi de Stokes et vitesse de sédimentation"),
 ("eq", "v = [d² · (ρ_p − ρ_l) · ω² · r] / (18 · η)"),
 ("p", "La vitesse de sédimentation augmente avec le carré du diamètre, la différence de densité "
       "et le champ centrifuge ; elle diminue avec la viscosité du milieu. La température agit "
       "principalement via η (l'eau passe de 1,00 cP à 20 °C à 0,65 cP à 40 °C)."),
 ("h3", "2.4 Coefficient de sédimentation s"),
 ("p", "Le coefficient de sédimentation s est défini par s = v / (ω² · r) et s'exprime en "
       "svedberg (1 S = 10⁻¹³ s). Il dépend de la masse, de la forme et de la densité de la "
       "particule. Important : les valeurs S ne s'additionnent pas. Le ribosome 70 S = 50 S + 30 S "
       "n'est pas la somme arithmétique des sous-unités ; c'est une conséquence de la conformation "
       "et de l'interaction."),
 ("h3", "2.5 Facteur k du rotor"),
 ("eq", "k = ln(r_max / r_min) × 10¹³ / (3 600 · ω²)     (k en heures)"),
 ("eq", "t (h) = k / s     ou     t₂ = t₁ × (k₂ / k₁)"),
 ("p", "Le facteur k permet de comparer des rotors différents et de transposer les temps de "
       "sédimentation. Plus k est faible, plus le rotor est efficace pour culotter rapidement."),
 ("h3", "2.6 Équation de Svedberg"),
 ("eq", "M = s · R · T / [D · (1 − v̄ · ρ)]"),
 ("p", "où D est le coefficient de diffusion, v̄ le volume spécifique partiel et ρ la densité "
       "du solvant. Cette équation permet de déterminer une masse molaire absolue à partir de "
       "s et D mesurés par ultracentrifugation analytique."),
 ("fig", "fig02_rcf_rpm"),
 ("retenir", "Cinq grandeurs gouvernent la sédimentation : RCF (champ), r (rayon), s (coefficient "
             "de sédimentation), η (viscosité) et k (facteur du rotor). Toute transposition de "
             "protocole passe par le calcul du temps t = k / s."),
]),

# ---------------------------------------------------------------- CHAPITRE 3
(3, "Classification des techniques de centrifugation", [
 ("h3", "3.1 Basse vitesse (< 6 000 rpm, < 8 000 g)"),
 ("p", "Utilisée pour le culottage de cellules entières, la préparation de plasma/sérum "
       "(1 500 g / 10 min), la clarification de lysats bactériens. Les rotors sont généralement "
       "de type balancé (swing-bucket) pour des volumes de 15 à 1 000 mL."),
 ("h3", "3.2 Haute vitesse (jusqu'à 25 000 rpm, ≈ 60 000 g)"),
 ("p", "Domaine des organites (mitochondries, lysosomes, peroxysomes, noyaux). Rotors angle fixe "
       "ou balancé de capacité 10–50 mL. C'est le domaine classique du fractionnement subcellulaire "
       "différentiel en cascade."),
 ("h3", "3.3 Ultracentrifugation préparative (jusqu'à 100 000 rpm, > 1 000 000 g)"),
 ("p", "Utilisée pour la purification de virus, de vésicules extracellulaires, de ribosomes, "
       "de membranes et pour la concentration par ultrafiltration centrifuge. Les rotors sont "
       "souvent en titane pour résister à la fatigue mécanique."),
 ("h3", "3.4 Ultracentrifugation analytique (AUC)"),
 ("p", "L'AUC combine la séparation et l'analyse optique en temps réel (absorbance 190–800 nm "
       "et interférométrie). Deux modes principaux :"),
 ("puces", [
   "Vitesse de sédimentation (SV-AUC) : suivi de la frontière en champ constant ; donne s et D.",
   "Équilibre de sédimentation (SE-AUC) : distribution à l'équilibre ; donne la masse molaire absolue et l'état d'oligomérie.",
 ]),
 ("p", "L'analyse c(s) par SEDFIT permet d'obtenir la distribution des coefficients de sédimentation "
       "avec une résolution exceptionnelle."),
 ("tab", ("Tableau 3.1 — Comparaison des domaines de centrifugation",
   ["Domaine", "RCF max", "Applications", "Coût", "Contraintes"],
   [["Basse vitesse", "< 8 000 g", "Plasma, sérum, cultures", "Faible", "Volume important"],
    ["Haute vitesse", "60 000 g", "Organites, fractionnement", "Moyen", "Réfrigération"],
    ["Ultracentrifugation préparative", "> 500 000 g", "Virus, vésicules, ribosomes", "Élevé", "Vide, titane, sécurité"],
    ["AUC analytique", "500 000 g", "Masse absolue, oligomérie", "Très élevé", "Optique, logiciel spécialisé"]])),

 ("fig", "fig03_types_centrifugeuses"),
 ("retenir", "Le choix du domaine dépend du RCF requis et de la taille des particules. "
             "Les organites sédimentent à 10 000–100 000 g ; les virus et les ribosomes exigent "
             "l'ultracentrifugation."),
]),

# ---------------------------------------------------------------- CHAPITRE 4
(4, "Rotors : géométrie et comparaison critique", [
 ("h3", "4.1 Rotor à angle fixe (20–45°)"),
 ("p", "Trajet de sédimentation court, culot formé sur la paroi latérale du tube, k-factor faible "
       "(idéal pour culotter rapidement). Inconvénient : le culot est moins compact et peut "
       "être difficile à resuspendre."),
 ("h3", "4.2 Rotor balancé (swing-bucket)"),
 ("p", "Trajet long, culot formé au fond du tube, meilleure résolution en gradient de densité, "
       "k-factor plus élevé. C'est le rotor de choix pour les gradients isopycniques et les "
       "séparations zonales."),
 ("h3", "4.3 Rotor vertical"),
 ("p", "Trajet le plus court, gradients très rapides, mais réorientation du gradient au démarrage "
       "et à l'arrêt (effet de mélange). Utilisé principalement pour des gradients préformés "
       "et des séparations très rapides."),
 ("h3", "4.4 Rotors zonaux et à flux continu"),
 ("p", "Capacité de plusieurs litres, utilisés en production. Le rotor zonal est chargé et "
       "déchargé en rotation ; le rotor à flux continu permet une alimentation continue."),
 ("h3", "4.5 Paramètres critiques d'un rotor"),
 ("puces", [
   "Capacité (nombre et volume des tubes)",
   "Vitesse maximale gravée sur le rotor (jamais à dépasser)",
   "Facteur k (plus faible = plus efficace)",
   "Dérating obligatoire pour les solutions denses (CsCl ρ > 1,2) : réduction de vitesse imposée",
   "Fatigue mécanique : registre d'utilisation, nombre de cycles, durée de vie",
   "Corrosion : rotors aluminium sensibles aux solutions salines ; titane plus résistant",
 ]),
 ("fig", "fig04_rotors"),
 ("attention", "Un rotor d'ultracentrifugeuse emmagasine une énergie cinétique E_c = ½ I ω² "
               "équivalente à plusieurs centaines de kilojoules. Le blindage de la chambre est "
               "dimensionné pour contenir une éventuelle rupture du rotor. Ne jamais dépasser "
               "la vitesse maximale gravée."),
 ("retenir", "Le choix du rotor résulte d'un compromis entre vitesse de sédimentation (k faible), "
             "résolution (trajet long) et capacité. Toujours consulter le registre du rotor et "
             "appliquer le dérating pour les milieux denses."),
]),

# ---------------------------------------------------------------- CHAPITRE 5
(5, "Gradients de densité : nature et mise en œuvre", [
 ("h3", "5.1 Comparaison critique des milieux de gradient"),
 ("tab", ("Tableau 5.1 — Milieux de gradient de densité",
   ["Milieu", "Plage densité (g·cm⁻³)", "Viscosité", "Osmolarité", "Toxicité", "Coût", "Élimination"],
   [["Saccharose", "1,00–1,30", "Élevée", "Élevée", "Nulle", "Faible", "Dialyse / ultrafiltration"],
    ["CsCl", "1,00–1,90", "Faible", "Très élevée", "Modérée", "Élevé", "Dialyse"],
    ["Ficoll", "1,00–1,15", "Élevée", "Faible", "Nulle", "Moyen", "Dialyse"],
    ["Percoll", "1,00–1,13", "Faible", "Faible", "Nulle", "Moyen", "Lavage"],
    ["Iodixanol (OptiPrep)", "1,00–1,32", "Faible", "Faible", "Nulle", "Élevé", "Dialyse / lavage"]])),

 ("h3", "5.2 Gradients discontinus et continus"),
 ("p", "Les gradients discontinus (par couches) sont simples à préparer mais créent des interfaces "
       "artificielles. Les gradients continus peuvent être formés par un formeur à deux chambres, "
       "par la méthode gel/dégel (saccharose), ou par autoformation en champ centrifuge (CsCl et "
       "Percoll). Le contrôle de la densité se fait au réfractomètre (indice de réfraction)."),
 ("h3", "5.3 Récolte des fractions"),
 ("puces", [
   "Par le haut (pipetage ou piston)",
   "Par piqûre du fond du tube (aiguille)",
   "Par déplacement du gradient avec un milieu plus dense (pompe péristaltique)",
 ]),
 ("fig", "fig05_stokes"),
 ("fig", "fig06_gradients"),
 ("retenir", "Le choix du milieu de gradient dépend de la densité cible, de la viscosité "
             "souhaitée et de la nécessité de conserver la viabilité cellulaire. L'iodixanol "
             "(OptiPrep) est souvent préféré pour les vésicules et les virus car il est "
             "isotonique et non toxique."),
]),

# ---------------------------------------------------------------- CHAPITRE 6
(6, "Séparation par vitesse de sédimentation vs isopycnique", [
 ("h3", "6.1 Séparation zonale (rate-zonal)"),
 ("p", "La séparation s'effectue selon le coefficient de sédimentation s. Elle est cinétique : "
       "le temps est critique. On arrête la centrifugation avant l'équilibre pour éviter que "
       "toutes les particules ne sédimentent au fond. Idéale pour séparer des particules de "
       "tailles différentes mais de densité proche."),
 ("h3", "6.2 Séparation isopycnique"),
 ("p", "La séparation s'effectue selon la densité flottante ρ. Elle est thermodynamique : "
       "à l'équilibre le temps n'influe plus. Chaque particule migre jusqu'à la position où "
       "sa densité égale celle du gradient. Indépendante de la taille et de la forme."),
 ("h3", "6.3 Densités flottantes de référence"),
 ("puces", [
   "ADN natif en CsCl ≈ 1,70 g·cm⁻³",
   "ARN ≈ 1,90 g·cm⁻³",
   "Protéines ≈ 1,30 g·cm⁻³",
   "ADN satellite (GC riche) plus dense que l'ADN principal",
 ]),
 ("h3", "6.4 Expérience de Meselson et Stahl (1958)"),
 ("p", "Démonstration historique de la réplication semi-conservative de l'ADN. Des bactéries "
       "cultivées en ¹⁵N sont transférées en ¹⁴N. Après une génération, tout l'ADN est hybride "
       "(¹⁴N-¹⁵N) à densité intermédiaire. Après deux générations, on observe deux bandes : "
       "hybride et légère (¹⁴N-¹⁴N). Cette expérience a validé le modèle de Watson et Crick."),
 ("fig", "fig07_zonale_vs_isopycnique"),
 ("fig", "fig10_meselson_stahl"),
 ("retenir", "Zonale = cinétique (temps critique, séparation par s) ; Isopycnique = thermodynamique "
             "(équilibre, séparation par densité flottante). L'expérience de Meselson-Stahl "
             "illustre parfaitement la puissance de l'isopycnie en CsCl."),
]),

# ---------------------------------------------------------------- CHAPITRE 7
(7, "Fractionnement subcellulaire — protocole de référence", [
 ("h3", "7.1 Homogénéisation"),
 ("p", "L'homogénéisation doit rompre les cellules tout en préservant les organites. "
       "Méthodes : Potter-Elvehjem (pilon en Teflon dans tube de verre), Dounce (pilon en verre), "
       "Waring blender, azote liquide + mortier, presse de French, sonication contrôlée."),
 ("h3", "7.2 Tampon d'homogénéisation type"),
 ("p", "Saccharose 0,25 M (isotonique), Tris-HCl 10–50 mM pH 7,4, EDTA 1 mM (chélateur), "
       "inhibiteurs de protéases (cocktail sans EDTA), β-mercaptoéthanol ou TCEP 1 mM."),
 ("h3", "7.3 Centrifugation différentielle en cascade (protocole de référence)"),
 ("eq", "600 g / 10 min  →  noyaux + débris cellulaires"),
 ("eq", "10 000 g / 20 min → mitochondries, lysosomes, peroxysomes"),
 ("eq", "100 000 g / 60 min → microsomes (fragments de RE) + membranes plasmiques"),
 ("p", "Le surnageant final est le cytosol."),
 ("h3", "7.4 Enzymes marqueurs et bilan de fractionnement"),
 ("tab", ("Tableau 7.1 — Enzymes marqueurs des compartiments subcellulaires",
   ["Compartiment", "Enzyme marqueur", "Méthode de dosage"],
   [["Cytosol", "Lactate déshydrogénase (LDH)", "NADH → NAD⁺ à 340 nm"],
    ["Mitochondries", "Succinate déshydrogénase ou Citrate synthase", "Colorimétrique"],
    ["Lysosomes", "Phosphatase acide", "p-nitrophénylphosphate"],
    ["Peroxysomes", "Catalase", "Décomposition H₂O₂"],
    ["Réticulum endoplasmique", "Glucose-6-phosphatase", "Libération de Pi"],
    ["Membrane plasmique", "5′-nucléotidase", "AMP → adénosine + Pi"]])),

 ("p", "Rendement = activité totale récupérée / activité initiale. "
       "Enrichissement = activité spécifique fraction / activité spécifique homogénat. "
       "Pureté = rapport des activités marqueurs dans la fraction."),
 ("fig", "fig08_fractionnement"),
 ("fig", "fig09_marqueurs_enzymatiques"),
 ("retenir", "Le fractionnement subcellulaire est un art. Chaque étape doit être contrôlée "
             "par dosage protéique et dosage d'au moins deux enzymes marqueurs. Le bilan "
             "doit rendre compte des rendements et des contaminations croisées."),
]),

# ---------------------------------------------------------------- CHAPITRE 8
(8, "Applications en biochimie-génétique et sécurité", [
 ("h3", "8.1 Applications courantes"),
 ("puces", [
   "Culottage bactérien après culture (4 000–6 000 g / 10 min)",
   "Préparation plasmatique et sérique (1 500 g / 10 min, tube avec gel séparateur)",
   "Séparation des cellules mononucléées sur Ficoll 1,077 (densité 1,077 g·cm⁻³)",
   "Extraction d'ADN plasmidique en gradient CsCl-bromure d'éthidium",
   "Purification de virus et de vésicules extracellulaires (exosomes)",
   "Concentration par ultrafiltration centrifuge (Amicon, Vivaspin)",
   "Analyse de l'agrégation protéique par AUC",
 ]),
 ("h3", "8.2 Sécurité — chapitre à traiter avec le plus grand sérieux"),
 ("attention", "L'équilibrage des tubes doit être réalisé à ±0,1 g sur une balance de précision. "
               "Disposition symétrique obligatoire. Jamais de tube isolé. Contrepoids d'eau "
               "si nécessaire. Un déséquilibre de 1 g à 20 000 rpm peut détruire le rotor."),
 ("p", "Vitesse maximale du rotor : jamais dépasser la valeur gravée. Dérating obligatoire "
       "pour les solutions de densité > 1,2 (formule fournie par le constructeur)."),
 ("p", "Vide en ultracentrifugation : rôle essentiel (suppression de l'échauffement par "
       "friction de l'air). Temps de mise sous vide typique 10–20 min. Ne jamais ouvrir "
       "avant retour à la pression atmosphérique et arrêt complet du rotor (risque de "
       "dégazage explosif)."),
 ("eq", "Énergie cinétique stockée : E_c = ½ · I · ω²"),
 ("p", "Un rotor d'ultracentrifugeuse emmagasine l'équivalent de plusieurs centaines de "
       "kilojoules. Le blindage de la chambre est dimensionné pour contenir une rupture. "
       "Exercice classique : calculer E_c pour un rotor donné."),
 ("puces", [
   "Tubes : compatibilité chimique, remplissage minimal obligatoire en ultracentrifugation "
   "(risque d'effondrement sous vide si insuffisamment remplis), vérification de l'absence de fissures",
   "Confinement des aérosols pour les échantillons biologiques (godets étanches)",
   "Conduite à tenir en cas de bris de tube : arrêter, attendre, décontaminer sous hotte",
   "Registre d'utilisation du rotor (nombre de cycles, date, vitesse, milieu), contrôle "
   "périodique, entretien des joints",
 ]),
 ("fig", "fig12_synthese_securite"),
 ("retenir", "La sécurité en centrifugation repose sur trois piliers : équilibrage parfait, "
             "respect de la vitesse maximale et du dérating, et connaissance de l'énergie "
             "cinétique stockée. Un accident de rotor est toujours une faute humaine."),
]),

# ---------------------------------------------------------------- CHAPITRE 9
(9, "Arbre décisionnel, dépannage et perspectives", [
 ("h3", "9.1 Arbre décisionnel complet"),
 ("fig", "fig11_arbre_decisionnel"),
 ("p", "Nature de l'échantillon → Objectif (culottage, fractionnement, purification, analyse) "
       "→ Technique (différentielle, zonale, isopycnique) → Rotor (angle, balancé, vertical) "
       "→ Gradient (nature, continu/discontinu) → Conditions (g, durée, température)."),
 ("h3", "9.2 Guide de dépannage"),
 ("tab", ("Tableau 9.1 — Anomalies courantes et remèdes",
   ["Symptôme", "Cause probable", "Correction"],
   [["Vibrations importantes", "Déséquilibre > 0,2 g ou tube mal positionné", "Pesée à ±0,1 g, disposition symétrique"],
    ["Culot mal formé ou décollé", "Vitesse insuffisante ou temps trop court", "Augmenter RCF ou durée"],
    ["Gradient perturbé", "Démarrage/arrêt trop rapide ou rotor vertical", "Programmer accélération/décélération douce"],
    ["Échauffement", "Vide insuffisant ou réfrigération défaillante", "Vérifier pompe à vide et circuit froid"],
    ["Rendement faible", "Perte lors de la récolte ou inactivation", "Optimiser les conditions et les inhibiteurs"],
    ["Contamination croisée", "Mauvaise séparation ou resuspension du culot", "Revoir le protocole et les marqueurs"]])),

 ("h3", "9.3 Perspectives"),
 ("puces", [
   "Ultracentrifugation analytique moderne (AUC) avec analyse c(s) et détection multi-angle",
   "Centrifugation en flux continu industrielle (récolte de biomasse)",
   "Séparation des vésicules extracellulaires (exosomes) par gradients iodixanol",
   "Alternatives : filtration tangentielle, chromatographie d'exclusion stérique (SEC), "
   "tri cellulaire magnétique (MACS) et cytométrie en flux (FACS)",
 ]),
 ("retenir", "L'arbre décisionnel doit être systématique. Devant un problème, vérifier d'abord "
             "l'équilibrage, puis le rotor, puis le gradient, puis les conditions opératoires. "
             "La centrifugation reste irremplaçable pour le fractionnement subcellulaire et "
             "la purification de particules de grande taille."),
]),

]

# =============================================================================
# TD — PARTIE A : 10 questions de synthèse avec corrigé
# =============================================================================
TD_SYNTHESE = [
 ("Expliquer pourquoi les coefficients de sédimentation ne s'additionnent pas. Illustrer "
  "avec l'exemple du ribosome 70 S.",
  "Le coefficient de sédimentation s dépend de la masse, de la forme et de la densité "
  "de la particule, mais aussi de ses interactions avec le solvant (frottement, "
  "hydratation). Lorsque deux sous-unités s'associent pour former un ribosome, la "
  "conformation globale change : la surface exposée au solvant n'est pas la somme des "
  "surfaces individuelles, et le volume hydrodynamique n'est pas additif. C'est pourquoi "
  "50 S + 30 S ≠ 70 S. Le ribosome 70 S a un s plus faible que la somme arithmétique "
  "car la forme compacte réduit le frottement par rapport à deux particules séparées. "
  "Ce piège classique rappelle que s n'est pas une grandeur extensive."),

 ("Démontrer la constante 1,118 × 10⁻⁵ à partir de F = m·ω²·r et de la définition du g. "
  "Préciser l'unité du rayon.",
  "F = m · ω² · r     et     RCF = F / (m · g) = ω² · r / g\n"
  "ω = 2πN/60 = πN/30     →     ω² = (πN/30)²\n"
  "RCF = [(πN/30)² · r] / g = (π² / 900) · (N² · r) / g\n"
  "Avec g = 9,80665 m·s⁻² = 980,665 cm·s⁻² et r en cm :\n"
  "RCF = (9,8696 / 900) · N² · r / 980,665 = 0,010966 · N² · r / 980,665\n"
  "      = 1,1182 × 10⁻⁵ · N² · r     (N en rpm, r en cm)\n"
  "Si r est en mm, multiplier par 10 → constante 1,118 × 10⁻⁶."),

 ("Comparer les rotors à angle fixe et balancé pour une séparation isopycnique en gradient "
  "de CsCl. Quel rotor choisir et pourquoi ?",
  "Pour une séparation isopycnique, la résolution dépend de la longueur du trajet de "
  "sédimentation et de la stabilité du gradient. Le rotor balancé (swing-bucket) offre "
  "un trajet long (le tube pivote à l'horizontale) et un culot au fond, ce qui permet "
  "une meilleure résolution des bandes. Le gradient reste stable car la force centrifuge "
  "est perpendiculaire aux couches. Le rotor à angle fixe a un trajet court et forme "
  "un culot sur la paroi ; le gradient est perturbé par la géométrie du tube. "
  "Conclusion : choisir un rotor balancé pour les gradients isopycniques, même si le "
  "k-factor est plus élevé et le temps de centrifugation plus long."),

 ("Un rotor a un facteur k = 45 et une vitesse maximale de 80 000 rpm. Un autre rotor "
  "a k = 120 à la même vitesse. Calculer le temps de sédimentation d'une particule "
  "de s = 80 S sur chacun des deux rotors et commenter.",
  "t (h) = k / s\n"
  "Rotor 1 : t₁ = 45 / 80 = 0,5625 h ≈ 34 min\n"
  "Rotor 2 : t₂ = 120 / 80 = 1,50 h = 90 min\n"
  "Le premier rotor est 2,7 fois plus rapide pour la même séparation. Le facteur k "
  "reflète la géométrie (r_max/r_min) et la vitesse maximale. Un k faible indique "
  "un trajet court et/ou une vitesse élevée : c'est le rotor à privilégier pour "
  "culotter rapidement des particules de s élevé."),

 ("Expliquer la différence entre séparation zonale et isopycnique à l'aide de l'expérience "
  "de Meselson et Stahl. Quelle stratégie aurait-on choisie pour séparer des mitochondries "
  "de lysosomes ?",
  "Dans l'expérience de Meselson-Stahl, l'ADN hybride (¹⁴N-¹⁵N) et l'ADN léger (¹⁴N-¹⁴N) "
  "ont la même taille mais des densités différentes : la séparation est isopycnique "
  "(thermodynamique, à l'équilibre). Pour des mitochondries (densité ≈ 1,15–1,20) et "
  "des lysosomes (densité ≈ 1,10–1,12), les densités sont très proches mais les tailles "
  "diffèrent. Une séparation zonale (cinétique) sur gradient de saccharose 0,25–1,0 M "
  "permettrait de les séparer selon leur coefficient s avant qu'elles n'atteignent "
  "leur position d'équilibre. L'isopycnie serait moins discriminante car les densités "
  "flottantes sont trop voisines."),

 ("Calculer l'énergie cinétique stockée dans un rotor de moment d'inertie I = 0,25 kg·m² "
  "tournant à 80 000 rpm. Comparer à l'énergie d'une balle de 9 mm (masse 8 g, vitesse "
  "350 m·s⁻¹) et commenter les implications de sécurité.",
  "ω = 2π × 80 000 / 60 = 8 378 rad·s⁻¹\n"
  "E_c = ½ · I · ω² = 0,5 · 0,25 · (8 378)² ≈ 8,82 × 10⁶ J ≈ 8,8 MJ\n"
  "Énergie balle = ½ · 0,008 · (350)² ≈ 490 J\n"
  "Le rotor contient l'équivalent de 18 000 balles de 9 mm. Le blindage de la chambre "
  "est donc dimensionné pour contenir une explosion de rotor. C'est pourquoi on ne "
  "jamais dépasser la vitesse maximale et pourquoi l'équilibrage à ±0,1 g est critique."),

 ("Un protocole de 100 000 g / 60 min sur un rotor A (k = 45) doit être transposé sur un "
  "rotor B (k = 120). Calculer le nouveau temps et la nouvelle vitesse si on veut "
  "conserver le même RCF à r_max identique.",
  "Temps : t_B = t_A × (k_B / k_A) = 60 × (120/45) = 160 min\n"
  "Pour conserver le même RCF à r_max identique, la vitesse (rpm) reste la même car "
  "RCF = 1,118 × 10⁻⁵ · r_max · (rpm)². Seule la durée change. Si les rayons diffèrent, "
  "il faut recalculer rpm_B = rpm_A × √(r_maxA / r_maxB)."),

 ("Pourquoi le dérating est-il obligatoire pour les solutions de CsCl ρ > 1,2 ? "
  "Calculer la réduction de vitesse pour un rotor dont la vitesse maximale est "
  "70 000 rpm en milieu ρ = 1,0 et qui doit tourner dans du CsCl ρ = 1,5.",
  "La contrainte mécanique sur le rotor augmente avec la densité du milieu (force "
  "centrifuge effective plus élevée). Les constructeurs fournissent des abaques de "
  "dérating. Pour ρ = 1,5, la réduction typique est de l'ordre de 15–20 %. "
  "Vitesse autorisée ≈ 70 000 × 0,82 ≈ 57 400 rpm (valeur exacte à lire sur la "
  "notice du rotor). Ne jamais négliger cette correction : un rotor peut se rompre "
  "sous l'effet combiné de la vitesse et de la densité."),

 ("Expliquer le rôle du vide en ultracentrifugation et les conséquences d'une mise sous "
  "vide insuffisante.",
  "Le vide (≈ 10⁻²–10⁻³ mbar) supprime le frottement de l'air sur le rotor, qui "
  "sinon produirait un échauffement considérable (plusieurs dizaines de degrés) et "
  "une perte d'énergie. Si le vide est insuffisant, le rotor chauffe, la température "
  "du gradient s'élève, la viscosité baisse, la sédimentation s'accélère de manière "
  "incontrôlée, et le risque de dénaturation des échantillons augmente. De plus, "
  "la pompe à vide consomme beaucoup d'énergie et le temps de mise sous vide "
  "(10–20 min) doit être respecté avant d'atteindre la vitesse nominale."),

 ("Un échantillon de 5 mL doit être centrifugé à 100 000 g pendant 2 h sur un rotor "
  "ayant k = 80. Un autre rotor a k = 35 à la même vitesse maximale. Calculer les "
  "temps de sédimentation respectifs et proposer une stratégie si le temps est limité.",
  "t₁ = 80 / s     t₂ = 35 / s     (s inconnu, mais le rapport t₁/t₂ = 80/35 ≈ 2,29)\n"
  "Le second rotor est 2,3 fois plus rapide. Si le temps est limité, utiliser le "
  "rotor à k = 35 et réduire la durée à 2 h × 35/80 ≈ 52 min, en vérifiant que "
  "la sédimentation est suffisante (contrôle par spectrophotométrie ou activité). "
  "On peut aussi augmenter légèrement la vitesse (si le dérating le permet) pour "
  "compenser."),
]

# =============================================================================
# TD — PARTIE B : 10 exercices de calcul entièrement corrigés
# =============================================================================
TD_EXOS = [
 ("Exercice 1 — Conversion rpm ↔ RCF avec r_min / r_moy / r_max",
  "Un rotor balancé a r_min = 6,5 cm, r_moy = 8,2 cm, r_max = 9,9 cm.\n"
  "a) Calculer le RCF à 5 000 rpm pour les trois rayons.\n"
  "b) Quelle vitesse (rpm) faut-il pour obtenir 3 000 g à r_moy ?\n"
  "c) Un protocole indique « 4 000 g pendant 15 min ». Quelle vitesse programmer "
  "si l'appareil affiche le RCF à r_max ?",
  "a) RCF = 1,118 × 10⁻⁵ · r · (rpm)²\n"
  "   RCF_min = 1,118e-5 × 6,5 × 25e6 = 1 819 g\n"
  "   RCF_moy = 1,118e-5 × 8,2 × 25e6 = 2 295 g\n"
  "   RCF_max = 1,118e-5 × 9,9 × 25e6 = 2 772 g\n"
  "b) rpm = √(3 000 / (1,118e-5 × 8,2)) = √(3 000 / 9,168e-5) = √32 720 000 ≈ 5 720 rpm\n"
  "c) RCF_max = 4 000 g → rpm = √(4 000 / (1,118e-5 × 9,9)) ≈ 6 000 rpm exactement."),

 ("Exercice 2 — Démonstration de la constante 1,118 × 10⁻⁵",
  "Démontrer que (2π/60)² / (9,80665 × 100) = 1,1182 × 10⁻⁵ lorsque r est en cm.",
  "ω = 2πN/60 → ω² = 4π² N² / 3 600\n"
  "RCF = ω² r / g = (4π² / 3 600) × (N² r) / g\n"
  "π² ≈ 9,8696 → 4π² ≈ 39,4784\n"
  "39,4784 / 3 600 ≈ 0,0109662\n"
  "g = 9,80665 m·s⁻² = 980,665 cm·s⁻²\n"
  "0,0109662 / 980,665 ≈ 1,1182 × 10⁻⁵\n"
  "→ RCF = 1,1182 × 10⁻⁵ · r · (rpm)² (r en cm)."),

 ("Exercice 3 — Transposition d'un protocole entre deux rotors",
  "Protocole de référence : 100 000 g pendant 90 min sur rotor A (r_max = 7,2 cm, k = 45).\n"
  "Rotor B : r_max = 5,8 cm, k = 78.\n"
  "a) Calculer la vitesse (rpm) à programmer sur le rotor B pour obtenir le même RCF.\n"
  "b) Calculer le temps de sédimentation sur le rotor B.",
  "a) rpm_B = rpm_A × √(r_maxA / r_maxB)\n"
  "   rpm_A = √(100 000 / (1,118e-5 × 7,2)) ≈ 35 355 rpm\n"
  "   rpm_B = 35 355 × √(7,2/5,8) ≈ 39 400 rpm\n"
  "b) t_B = t_A × (k_B / k_A) = 90 × (78/45) = 156 min."),

 ("Exercice 4 — Facteur k et temps de sédimentation",
  "Un ribosome 80 S doit être culotté sur un rotor ayant k = 35 à 80 000 rpm.\n"
  "a) Calculer le temps de sédimentation.\n"
  "b) Sur un autre rotor k = 120 à la même vitesse, quel temps faut-il ?",
  "a) t = k / s = 35 / 80 = 0,4375 h ≈ 26 min\n"
  "b) t = 120 / 80 = 1,5 h = 90 min"),

 ("Exercice 5 — Loi de Stokes : vitesse de sédimentation",
  "Une bactérie (d = 1,5 µm, ρ_p = 1,08 g·cm⁻³) sédimente dans de l'eau à 20 °C "
  "(ρ_l = 1,00 g·cm⁻³, η = 1,00 cP) à 5 000 g (r_moy = 8 cm).\n"
  "a) Calculer la vitesse de sédimentation v en µm·min⁻¹.\n"
  "b) Combien de temps faut-il pour parcourir 5 cm ?",
  "a) v = [d² (ρ_p − ρ_l) ω² r] / (18 η)\n"
  "   d = 1,5 × 10⁻⁴ cm, ω² r = 1,118 × 10⁻⁵ × 8 × (5 000)² ≈ 2 236 cm·s⁻²\n"
  "   v = [(2,25 × 10⁻⁸) × 0,08 × 2 236] / (18 × 0,01) ≈ 2,23 × 10⁻⁵ cm·s⁻¹\n"
  "     = 13,4 µm·min⁻¹\n"
  "b) t = 5 cm / 2,23 × 10⁻⁵ cm·s⁻¹ ≈ 62,4 h (raison pour lequel on centrifuge)."),

 ("Exercice 6 — Coefficient de sédimentation et non-additivité",
  "Un ribosome 70 S a un coefficient s = 70 × 10⁻¹³ s. Ses sous-unités 50 S et 30 S "
  "ont respectivement s = 50 × 10⁻¹³ s et s = 30 × 10⁻¹³ s.\n"
  "Expliquer pourquoi 50 + 30 ≠ 70 et calculer le s effectif du ribosome complet.",
  "Le s dépend de la forme et de l'hydratation. L'association compacte du ribosome "
  "réduit la surface de frottement par rapport à deux particules séparées. "
  "Le s du ribosome 70 S est mesuré expérimentalement à 70 S, pas 80 S. "
  "C'est une conséquence de la conformation et non une addition arithmétique."),

 ("Exercice 7 — Bilan de fractionnement subcellulaire",
  "Homogénat de foie : protéines 850 mg, activité LDH (cytosol) 12 750 U, "
  "activité SDH (mitochondries) 4 250 U.\n"
  "Fraction 10 000 g : protéines 95 mg, LDH 380 U, SDH 3 040 U.\n"
  "Calculer pour la fraction mitochondriale : rendement, enrichissement et pureté "
  "vis-à-vis des marqueurs.",
  "Rendement SDH = 3 040 / 4 250 = 71,5 %\n"
  "Enrichissement SDH = (3 040/95) / (4 250/850) = 32,0 / 5,0 = 6,4\n"
  "Pureté (contamination cytosol) = LDH dans fraction / LDH totale = 380 / 12 750 = 3,0 %\n"
  "→ Fraction mitochondriale enrichie 6,4× en SDH, contaminée à 3 % par le cytosol."),

 ("Exercice 8 — Préparation d'un gradient de densité",
  "Préparer 50 mL de gradient discontinu de saccharose 20–60 % (p/v) pour des tubes "
  "de 13,5 mL (5 couches de 2,7 mL).\n"
  "Calculer les masses de saccharose pour chaque couche (densité 20 % = 1,08 ; "
  "40 % = 1,18 ; 60 % = 1,29 g·cm⁻³).",
  "Couche 20 % : 2,7 mL × 1,08 g·mL⁻¹ × 0,20 = 0,583 g\n"
  "Couche 40 % : 2,7 × 1,18 × 0,40 = 1,272 g\n"
  "Couche 60 % : 2,7 × 1,29 × 0,60 = 2,089 g\n"
  "(Les masses intermédiaires 30 % et 50 % se calculent de même.)"),

 ("Exercice 9 — Énergie cinétique d'un rotor",
  "Rotor d'ultracentrifugeuse : I = 0,18 kg·m², vitesse maximale 100 000 rpm.\n"
  "Calculer E_c en MJ et comparer à l'énergie d'explosion de 1 kg de TNT (4,2 MJ).",
  "ω = 2π × 100 000 / 60 = 10 472 rad·s⁻¹\n"
  "E_c = 0,5 × 0,18 × (10 472)² ≈ 9,9 MJ\n"
  "≈ 2,4 kg de TNT. Le blindage est donc essentiel."),

 ("Exercice 10 — Équation de Svedberg",
  "Une protéine a s = 4,5 S et D = 6,2 × 10⁻⁷ cm²·s⁻¹ à 20 °C. v̄ = 0,73 cm³·g⁻¹, "
  "ρ = 1,00 g·cm⁻³. Calculer sa masse molaire M.",
  "M = s · R · T / [D · (1 − v̄ · ρ)]\n"
  "R = 8,314 × 10⁷ erg·mol⁻¹·K⁻¹, T = 293 K\n"
  "M = (4,5 × 10⁻¹³) × (8,314 × 10⁷) × 293 / [(6,2 × 10⁻⁷) × (1 − 0,73)]\n"
  "  ≈ 66 500 g·mol⁻¹ (≈ 66,5 kDa, typique d'une albumine)."),
]

# =============================================================================
# TD — PARTIE C : QCM, 20 questions à 5 propositions
# =============================================================================
QCM = [
 ("Le RCF dépend :",
  ["du rayon considéré (r_min, r_moy ou r_max)", "uniquement de la vitesse du rotor",
   "uniquement de la masse de l'échantillon", "de la viscosité du milieu",
   "de la température uniquement"], 0,
  "Le RCF = 1,118 × 10⁻⁵ · r · (rpm)² dépend explicitement du rayon. Un même "
  "appareil affiche des valeurs différentes selon le rayon choisi par le constructeur."),

 ("La constante 1,118 × 10⁻⁵ s'applique lorsque r est exprimé en :",
  ["cm", "mm", "m", "µm", "pouces"], 0,
  "Lorsque r est en mm, la constante devient 1,118 × 10⁻⁶."),

 ("Le facteur k d'un rotor permet de :",
  ["calculer le temps de sédimentation t = k/s", "calculer le RCF",
   "mesurer la viscosité", "déterminer la densité du milieu",
   "calculer l'énergie cinétique"], 0,
  "t (h) = k / s. Plus k est faible, plus le rotor est efficace."),

 ("En ultracentrifugation, le vide a pour rôle principal de :",
  ["supprimer le frottement de l'air et l'échauffement", "augmenter la vitesse",
   "réduire la consommation électrique", "protéger les échantillons de l'oxygène",
   "faciliter le freinage"], 0,
  "Sans vide, le frottement de l'air chaufferait le rotor de plusieurs dizaines de degrés."),

 ("Un déséquilibre de 1 g à 20 000 rpm peut :",
  ["détruire le rotor", "augmenter la vitesse", "réduire le temps de sédimentation",
   "améliorer la résolution", "aucun effet"], 0,
  "L'énergie libérée par un rotor déséquilibré est considérable ; l'appareil s'arrête "
  "automatiquement, mais un déséquilibre persistant peut endommager le rotor."),

 ("La loi de Stokes indique que la vitesse de sédimentation varie comme :",
  ["le carré du diamètre de la particule", "le diamètre de la particule",
   "la racine carrée du diamètre", "la masse de la particule uniquement",
   "la densité du milieu uniquement"], 0,
  "v ∝ d². C'est pourquoi les petites particules sédimentent beaucoup plus lentement."),

 ("Le ribosome 70 S a un coefficient de sédimentation :",
  ["non additif des sous-unités 50 S et 30 S", "égal à 80 S",
   "indépendant de la forme", "indépendant de la température",
   "additif des sous-unités"], 0,
  "50 + 30 ≠ 70 : le s dépend de la conformation globale."),

 ("Pour une séparation isopycnique, le rotor préféré est :",
  ["balancé (swing-bucket)", "à angle fixe", "vertical",
   "zonal uniquement", "microcentrifugeuse"], 0,
  "Le trajet long et la stabilité du gradient favorisent le rotor balancé."),

 ("Le dérating est obligatoire lorsque la densité du milieu dépasse :",
  ["1,2 g·cm⁻³", "1,0 g·cm⁻³", "1,5 g·cm⁻³", "0,8 g·cm⁻³", "2,0 g·cm⁻³"], 0,
  "Les constructeurs imposent une réduction de vitesse pour les solutions denses "
  "(CsCl, Percoll concentré)."),

 ("L'énergie cinétique d'un rotor est proportionnelle à :",
  ["ω²", "ω", "1/ω", "ω³", "aucune des réponses"], 0,
  "E_c = ½ I ω². Doubler la vitesse multiplie l'énergie par 4."),

 ("En fractionnement subcellulaire, la fraction 10 000 g contient principalement :",
  ["mitochondries, lysosomes, peroxysomes", "noyaux", "microsomes",
   "cytosol", "ribosomes"], 0,
  "600 g = noyaux ; 10 000 g = organites ; 100 000 g = microsomes."),

 ("L'enzyme marqueur des lysosomes est :",
  ["phosphatase acide", "LDH", "catalase", "glucose-6-phosphatase",
   "succinate déshydrogénase"], 0,
  "LDH = cytosol ; SDH = mitochondries ; catalase = peroxysomes ; G6Pase = RE."),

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
  "Après une génération en ¹⁴N, tout l'ADN est hybride (densité intermédiaire)."),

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
    """Permute les propositions de chaque QCM et met à jour l'index correct."""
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
  "vocabulaire de la centrifugation normalisé et des unités SI 20 %."),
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
# TP — 3 séances de 3 h dimensionnées pour 5 binômes (10 étudiants)
# =============================================================================
TP = [
{
 "num": 1,
 "titre": "Prise en main et métrologie de la centrifugation",
 "duree": "3 heures",
 "objectifs": [
   "Réaliser un équilibrage parfait à ±0,01 g près sur une balance de précision.",
   "Mesurer le rayon effectif d'un rotor et vérifier expérimentalement la relation RCF = f(rpm²).",
   "Étudier l'effet de la durée et du RCF sur le culottage d'une suspension de levures ou d'érythrocytes.",
   "Tracer une courbe de sédimentation et déterminer le temps de culottage à 50 % et 90 %.",
 ],
 "materiel_commun": [
   ("Centrifugeuse de paillasse réfrigérée avec rotor balancé 6 × 50 mL", "1 pour 2 binômes"),
   ("Balance de précision 0,01 g", "1 par binôme"),
   ("Tubes à centrifuger 50 mL et 15 mL", "20 par binôme"),
   ("Micropipettes P1000, P200 + cônes", "1 jeu par binôme"),
   ("Spectrophotomètre visible", "1 pour 2 binômes"),
   ("Cuves quartz ou plastique 1 cm", "4 par binôme"),
   ("Microscope + hématimètre", "1 pour 2 binômes"),
   ("Chronomètre", "1 par binôme"),
 ],
 "reactifs": [
   ("Suspension de levures Saccharomyces cerevisiae 10⁸ cellules·mL⁻¹", "50 mL par binôme", "300 mL"),
   ("Suspension d'érythrocytes de mouton 5 % (v/v)", "20 mL par binôme", "150 mL"),
   ("Eau distillée et solution saline 0,9 %", "100 mL par binôme", "1 L"),
   ("Bleu trypan 0,4 %", "5 mL par binôme", "30 mL"),
 ],
 "securite": [
   "Équilibrage obligatoire à ±0,01 g. Pesée des tubes appariés sur la même balance.",
   "Disposition symétrique des tubes dans le rotor (jamais de tube isolé).",
   "Vitesse maximale du rotor respectée ; dérating si nécessaire.",
   "Port de lunettes et blouse ; manipulation des suspensions biologiques avec gants.",
   "Nettoyage immédiat de tout déversement avec décontaminant.",
 ],
 "protocole": [
   ("Étape 1 — Équilibrage et métrologie du rotor (30 min)",
    ["Pesée à vide des 6 tubes de 50 mL sur la balance de précision.",
     "Ajustement avec de l'eau distillée pour obtenir des masses identiques à ±0,01 g.",
     "Disposition symétrique dans le rotor (positions 1-4, 2-5, 3-6).",
     "Mesure du rayon effectif (r_moy) avec un calibre ou une règle graduée.",
     "Vérification de la relation RCF = 1,118 × 10⁻⁵ · r · (rpm)² à 3 000, 4 000 et 5 000 rpm."]),
   ("Étape 2 — Courbe de sédimentation des levures (60 min)",
    ["Préparer 6 tubes de 10 mL de suspension de levures diluée à 10⁷ cellules·mL⁻¹.",
     "Centrifuger à 3 000 g pendant 1, 2, 4, 8, 12 et 16 min (un tube par temps).",
     "Après chaque centrifugation, prélever 100 µL du surnageant et mesurer A₆₀₀.",
     "Calculer le pourcentage de sédimentation = 100 × (A₀ − A_t) / A₀.",
     "Tracer la courbe % sédimentation = f(temps) et déterminer t₅₀ et t₉₀."]),
   ("Étape 3 — Effet du RCF sur le culottage des érythrocytes (45 min)",
    ["Préparer 4 tubes de 10 mL de suspension d'érythrocytes 5 %.",
     "Centrifuger à 500 g, 1 000 g, 2 000 g et 4 000 g pendant 10 min.",
     "Mesurer le volume du culot et le pourcentage d'hémolyse (A₅₄₀ du surnageant).",
     "Déterminer le RCF minimal pour un culottage complet sans hémolyse."]),
   ("Étape 4 — Exploitation et discussion (45 min)",
    ["Calculer les RCF réels à partir du rayon mesuré.",
     "Comparer les temps t₅₀ et t₉₀ avec la théorie de Stokes.",
     "Discuter l'influence de la densité et de la viscosité.",
     "Rédiger les conclusions du compte rendu."]),
 ],
 "resultats": [
   "Tableau des masses des tubes après équilibrage (écart-type ≤ 0,01 g).",
   "Courbe de sédimentation des levures avec t₅₀ et t₉₀ déterminés graphiquement.",
   "Courbe % culottage et % hémolyse en fonction du RCF pour les érythrocytes.",
   "Vérification expérimentale de la formule RCF = f(rpm²) avec le rayon mesuré.",
   "Discussion critique des écarts entre théorie et expérience.",
 ],
 "questions": [
   "Pourquoi l'équilibrage doit-il être réalisé à ±0,01 g et non à ±0,1 g ?",
   "Comment la mesure du rayon effectif influe-t-elle sur le RCF calculé ?",
   "Pourquoi le temps de sédimentation varie-t-il comme 1/RCF et non comme 1/√RCF ?",
   "Quelle est la cause de l'hémolyse observée à RCF élevé ?",
   "Comment extrapoler ces résultats à des cellules plus fragiles (hématies humaines) ?",
 ],
 "organisation": ("Chaque binôme dispose d'un créneau de 45 min sur la centrifugeuse. "
                  "Les 4 temps de centrifugation de l'étape 2 sont réalisés en parallèle "
                  "par les 5 binômes de manière décalée. Les 45 dernières minutes sont "
                  "consacrées à la mise en commun des courbes et à la discussion collective."),
},
{
 "num": 2,
 "titre": "Fractionnement subcellulaire d'un homogénat de foie de rat",
 "duree": "3 heures",
 "objectifs": [
   "Réaliser une homogénéisation douce (Potter-Elvehjem) préservant les organites.",
   "Effectuer une centrifugation différentielle en cascade (600 g → 10 000 g → 100 000 g).",
   "Dosser les protéines totales (BCA) et deux enzymes marqueurs (LDH et SDH).",
   "Calculer rendements, enrichissements et puretés et discuter la contamination croisée.",
 ],
 "materiel_commun": [
   ("Potter-Elvehjem avec pilon en Teflon (volume 30 mL)", "1 par binôme"),
   ("Centrifugeuse haute vitesse avec rotor angle fixe 8 × 50 mL", "1 pour 2 binômes"),
   ("Ultracentrifugeuse (si disponible) ou données fournies pour 100 000 g", "1 commune"),
   ("Spectrophotomètre UV-visible", "1 pour 2 binômes"),
   ("Lecteur de microplaques 96 puits", "1 commune"),
   ("Cuves et microplaques", "jeux complets"),
 ],
 "reactifs": [
   ("Foie de rat frais (ou congelé) 5 g par binôme", "25 g", "30 g"),
   ("Tampon d'homogénéisation : saccharose 0,25 M, Tris 50 mM pH 7,4, EDTA 1 mM, "
    "inhibiteurs de protéases sans EDTA", "100 mL par binôme", "600 mL"),
   ("Réactif BCA", "kit pour 5 binômes"),
   ("Substrats LDH et SDH (kits ou réactifs)", "kit pour 5 binômes"),
 ],
 "securite": [
   "Le foie est un matériel biologique potentiellement infectieux : gants, blouse, "
   "lunettes, désinfection des surfaces à l'éthanol 70 %.",
   "Les déchets biologiques sont collectés dans le conteneur DASRI et autoclavés.",
   "Les inhibiteurs de protéases sont irritants : manipulation sous hotte.",
   "Les centrifugations à 100 000 g exigent un équilibrage parfait et le respect "
   "des règles de sécurité ultracentrifugation.",
 ],
 "protocole": [
   ("Étape 1 — Homogénéisation (30 min)",
    ["Peser 5,0 g de foie et ajouter 20 mL de tampon froid.",
     "Homogénéiser au Potter-Elvehjem (10 coups à vitesse moyenne, glace).",
     "Centrifuger 10 min à 600 g et 4 °C (noyaux + débris).",
     "Récupérer le surnageant S1 (volume noté)."]),
   ("Étape 2 — Centrifugation différentielle (60 min)",
    ["S1 centrifugé 20 min à 10 000 g → culot P2 (mitochondries) et surnageant S2.",
     "S2 centrifugé 60 min à 100 000 g → culot P3 (microsomes) et cytosol S3.",
     "Resuspendre chaque culot dans 2 mL de tampon frais.",
     "Mesurer les volumes de toutes les fractions."]),
   ("Étape 3 — Dosages (60 min)",
    ["Dosage protéique BCA sur homogénat dilué 1/10, S1, P2, S2, P3, S3.",
     "Dosage LDH (cytosol) et SDH (mitochondries) sur les mêmes fractions.",
     "Calculer les activités totales et spécifiques."]),
   ("Étape 4 — Bilan et discussion (30 min)",
    ["Tableau de bilan : protéines totales, activité totale, AS, FP, rendement.",
     "Calcul de la pureté et de la contamination croisée.",
     "Discussion des rendements et des sources de perte."]),
 ],
 "resultats": [
   "Tableau complet des volumes, protéines totales, activités LDH et SDH.",
   "Bilan de fractionnement avec rendements, enrichissements et puretés.",
   "Discussion critique de la contamination croisée et des pertes.",
   "Conclusion sur la qualité du fractionnement.",
 ],
 "questions": [
   "Pourquoi le tampon contient-il du saccharose 0,25 M et non de l'eau ?",
   "Pourquoi les inhibiteurs de protéases doivent-ils être sans EDTA ?",
   "Comment interpréter un rendement > 100 % pour une enzyme marqueur ?",
   "Quelle est la source principale de contamination du culot mitochondrial ?",
   "Proposer une amélioration du protocole pour augmenter la pureté.",
 ],
 "organisation": ("La centrifugeuse haute vitesse est partagée par rotation. "
                  "Les 5 binômes réalisent l'homogénéisation en parallèle. "
                  "Les dosages sont effectués en microplaques pour gagner du temps. "
                  "Les données de l'ultracentrifugation 100 000 g sont fournies si "
                  "l'appareil n'est pas disponible."),
},
{
 "num": 3,
 "titre": "Gradient de densité Ficoll : isolement des cellules mononucléées du sang",
 "duree": "3 heures",
 "objectifs": [
   "Construire un gradient discontinu de Ficoll 1,077.",
   "Centrifuger et récolter les fractions (couche mononucléée).",
   "Contrôler la densité au réfractomètre.",
   "Compter les cellules et évaluer la viabilité au bleu trypan.",
 ],
 "materiel_commun": [
   ("Centrifugeuse de paillasse avec rotor balancé 4 × 50 mL", "1 pour 2 binômes"),
   ("Tubes 50 mL coniques", "10 par binôme"),
   ("Réfractomètre Abbe", "1 commune"),
   ("Microscope + hématimètre", "1 pour 2 binômes"),
   ("Pipettes Pasteur et compte-gouttes", "jeux complets"),
 ],
 "reactifs": [
   ("Ficoll-Paque PLUS (densité 1,077 g·cm⁻³)", "15 mL par binôme", "100 mL"),
   ("Sang total humain (ou équivalent pédagogique) 10 mL", "50 mL", "60 mL"),
   ("PBS 1× pH 7,4", "50 mL par binôme", "300 mL"),
   ("Bleu trypan 0,4 %", "5 mL par binôme", "30 mL"),
 ],
 "securite": [
   "Le sang humain est un matériel à risque biologique : port de gants nitrile, "
   "blouse, lunettes, manipulation sous hotte ou en zone dédiée.",
   "Tous les déchets sont traités comme DASRI et autoclavés.",
   "Le Ficoll est non toxique mais les tubes doivent être équilibrés à ±0,1 g.",
 ],
 "protocole": [
   ("Étape 1 — Construction du gradient (20 min)",
    ["Dans un tube 50 mL, déposer 15 mL de Ficoll 1,077.",
     "Déposer lentement 10 mL de sang dilué 1:1 en PBS au-dessus du Ficoll "
     "(interface nette, pas de mélange).",
     "Équilibrer les tubes à ±0,1 g."]),
   ("Étape 2 — Centrifugation et récolte (40 min)",
    ["Centrifuger 30 min à 800 g, 20 °C, accélération/décélération douces.",
     "Récolter la couche blanche interphase (cellules mononucléées) avec une "
     "pipette Pasteur.",
     "Laver deux fois avec 20 mL de PBS (centrifugation 10 min à 300 g).",
     "Resuspendre dans 5 mL de PBS."]),
   ("Étape 3 — Contrôle de densité et comptage (40 min)",
    ["Mesurer l'indice de réfraction des fractions au réfractomètre et convertir "
     "en densité (table de conversion fournie).",
     "Compter les cellules au hématimètre (dilution 1:10 ou 1:20).",
     "Évaluer la viabilité au bleu trypan (coloration 1:1, comptage des cellules "
     "bleues vs totales)."]),
   ("Étape 4 — Exploitation (40 min)",
    ["Calculer le rendement en cellules mononucléées par mL de sang.",
     "Calculer la viabilité et la pureté (rapport lymphocytes/monocytes).",
     "Discuter les sources de variabilité et les précautions opératoires."]),
 ],
 "resultats": [
   "Photographie du gradient avant/après centrifugation.",
   "Tableau des densités mesurées par réfractométrie.",
   "Nombre de cellules mononucléées par mL de sang et viabilité (%).",
   "Discussion des rendements et des facteurs de variabilité.",
 ],
 "questions": [
   "Pourquoi le sang doit-il être dilué avant dépôt sur le Ficoll ?",
   "Pourquoi l'accélération et la décélération doivent-elles être douces ?",
   "Comment la densité du Ficoll (1,077) permet-elle de séparer les "
   "mononucléées des granulocytes et des érythrocytes ?",
   "Pourquoi la viabilité est-elle généralement > 95 % avec cette méthode ?",
   "Proposer une adaptation du protocole pour isoler les granulocytes.",
 ],
 "organisation": ("Les 5 binômes travaillent en parallèle sur 5 tubes. "
                  "La centrifugeuse est partagée par rotation de 30 min. "
                  "Le réfractomètre et le microscope sont partagés. "
                  "Les 40 dernières minutes sont consacrées à la mise en commun "
                  "des rendements et à la discussion des résultats."),
},
]

GRILLE_TP = [
 ("Préparation et connaissance du protocole (interrogation orale d'entrée)", "3 points"),
 ("Respect des consignes d'hygiène et de sécurité, tenue de la paillasse", "2 points"),
 ("Maîtrise gestuelle : équilibrage, pipetage, chargement de rotor, récolte de fractions", "3 points"),
 ("Cahier de laboratoire : traçabilité, notation en temps réel, lots et numéros de série", "2 points"),
 ("Qualité des données brutes : RCF vérifié, répétabilité, cohérence des triplicats", "4 points"),
 ("Traitement des données : calculs de rendements, enrichissements, puretés, unités et "
  "chiffres significatifs", "3 points"),
 ("Compte rendu : structure IMRaD, figures légendées, discussion critique", "3 points"),
 ("Total", "20 points"),
]

# =============================================================================
# BIBLIOGRAPHIE — norme APA 7e édition
# =============================================================================
BIBLIO = [
 "Beckman Coulter. (2023). Rotor safety and use guide (publication A-2023-01). Beckman Coulter, Inc.",
 "de Duve, C. (1975). Exploring cells with a centrifuge. Science, 189(4198), 186-194. https://doi.org/10.1126/science.1138375",
 "Egelman, E. H. (Éd.). (2016). Cryo-EM, part A: Sample preparation and data collection. Methods in Enzymology, 579.",
 "Graham, J. M., & Rickwood, D. (Éds.). (1997). Subcellular fractionation: A practical approach. Oxford University Press.",
 "Le Maire, M., & Viel, A. (2019). Centrifugation : principes et applications en biochimie. Lavoisier.",
 "Meselson, M., & Stahl, F. W. (1958). The replication of DNA in Escherichia coli. Proceedings of the National Academy of Sciences, 44(7), 671-682. https://doi.org/10.1073/pnas.44.7.671",
 "Rickwood, D. (Éd.). (1992). Preparative centrifugation: A practical approach. Oxford University Press.",
 "Schuck, P. (2016). Sedimentation velocity analytical ultracentrifugation: Discrete species and size-distributions of macromolecules and nanoparticles. CRC Press.",
 "Svedberg, T., & Pedersen, K. O. (1940). The ultracentrifuge. Oxford University Press.",
 "Wilson, K., & Walker, J. (Éds.). (2018). Principles and techniques of biochemistry and molecular biology (8ᵉ éd.). Cambridge University Press.",
]

# =============================================================================
# GLOSSAIRE
# =============================================================================
GLOSSAIRE = [
 ("Coefficient de sédimentation (s)", "v / (ω² r) ; s'exprime en svedberg (1 S = 10⁻¹³ s). "
  "Ne s'additionne pas entre sous-unités."),
 ("Dérating", "Réduction de la vitesse maximale autorisée d'un rotor lorsque la densité du "
  "milieu dépasse 1,2 g·cm⁻³."),
 ("Énergie cinétique d'un rotor", "E_c = ½ I ω² ; peut atteindre plusieurs MJ. Le blindage "
  "de la chambre est dimensionné pour la contenir."),
 ("Facteur k", "k = ln(r_max/r_min) × 10¹³ / (3 600 ω²) ; permet de calculer t = k/s et "
  "de transposer les protocoles."),
 ("Force centrifuge relative (RCF)", "RCF = 1,118 × 10⁻⁵ · r · (rpm)² (r en cm) ; "
  "exprimée en multiples de g."),
 ("Gradient isopycnique", "Séparation selon la densité flottante ρ ; thermodynamique, "
  "à l'équilibre."),
 ("Gradient zonal (rate-zonal)", "Séparation selon le coefficient s ; cinétique, "
  "le temps est critique."),
 ("Loi de Stokes", "v = d²(ρ_p − ρ_l)ω²r / (18η) ; vitesse de sédimentation d'une sphère."),
 ("r_min / r_moy / r_max", "Rayons minimal, moyen et maximal du tube dans le rotor ; "
  "le RCF dépend du rayon choisi."),
 ("Ultracentrifugation analytique (AUC)", "Technique combinant séparation et analyse "
  "optique en temps réel (absorbance et interférométrie)."),
]