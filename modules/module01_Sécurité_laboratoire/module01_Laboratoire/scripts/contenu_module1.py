#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 1 — SECURITE AU LABORATOIRE, METROLOGIE, PREPARATION DES SOLUTIONS ET DILUTIONS
 (L3 Techniques de laboratoire, 16 h)
 Script 0/5 : REFERENTIEL DE CONTENU (source unique de verite)
-----------------------------------------------------------------------------
 Consomme par : docx_module1.py · pptx_module1.py · html_module1.py · audit_module1.py

 Sujet :
   • Sécurité au laboratoire (risques, CLP, EPI, FDS, conduite à tenir, PUI)
   • Organisation et zonage du laboratoire
   • Métrologie : grandeurs, unités SI, instruments, incertitude, performance
   • Verrerie et matériel de mesure (classes A/B, calibration)
   • Préparation des solutions (molarité, molalité, normalité, pourcentages)
   • Dilutions : C1V1 = C2V2, séries, dilutions successives
   • Étalonnage, gamme de concentrations, droite de Beer-Lambert
   • Gestion de la qualité : BPL, traçabilité, cahier, contrôle qualité
   • TD : 10 questions de synthèse · 10 exercices de calcul · 20 QCM (5 réponses, 1 seule juste)
   • TP : 3 TP avec méthodologie (matériel et méthodes de paillasse) pour 5 binômes
=============================================================================
"""
from __future__ import annotations

META = {
    "etablissement": "Université — Faculté des Sciences de la Nature et de la Vie",
    "parcours": "Licence 3 — Techniques de laboratoire en Biochimie-Génétique",
    "module": "MODULE 1 — SÉCURITÉ, MÉTROLOGIE ET PRÉPARATION DES SOLUTIONS",
    "volume": "Volume horaire : 16 h (6 h CM · 4 h TD · 6 h TP) — 2 crédits ECTS",
    "semestre": "Semestre 5 — Unité d'enseignement fondamentale UEF 3.1",
    "prerequis": ("Mathématiques de niveau terminale scientifique (calcul littéral, proportions, "
                  "logarithme), chimie générale (mol, dissolution, équation bilan) et bases de "
                  "biologie cellulaire. Aucun prérequis pratique n'est exigé : le module forme les "
                  "gestes de base du laboratoire."),
    "objectifs": [
        "Maîtriser le vocabulaire et les pictogrammes de la réglementation CLP/REACH et appliquer "
        "les consignes de sécurité (EPI, FDS, conduite à tenir, plan d'urgence PUI).",
        "Organiser et zoner un laboratoire (paillasse, hotte, stockage, tri des déchets) en "
        "respectant la signalétique et les filières de rejet.",
        "Définir et distinguer les grandeurs métrologiques : justesse, fidélité, exactitude, "
        "étendue de mesure, résolution, et exprimer une incertitude.",
        "Choisir et utiliser la verrerie de mesure (classe A/B), savoir la calibrer par pesée et "
        "estimer l'incertitude qu'elle introduit.",
        "Préparer une solution à partir d'une masse ou d'un volume : molarité, molalité, normalité, "
        "pourcentages massique, volumique et massique/volumique.",
        "Réaliser toute dilution, simple ou en série, par la relation C1·V1 = C2·V2 et par pesée, "
        "en maîtrisant les volumes et les facteurs de dilution.",
        "Construire une gamme d'étalonnage, tracer la droite d'étalonnage et appliquer la loi de "
        "Beer-Lambert (A = ε·l·c) à la détermination d'une concentration inconnue.",
        "Mettre en œuvre les bonnes pratiques de laboratoire (BPL) : traçabilité, cahier, blanc, "
        "étalon de référence, et contrôle qualité élémentaire.",
    ],
    "competences": [
        "C1 — Anticiper et gérer un risque (chimique, biologique, physique, incendie) au laboratoire.",
        "C2 — Préparer et diluer une solution avec la justesse et la traçabilité attendues.",
        "C3 — Caractériser la performance d'un instrument et quantifier son incertitude.",
        "C4 — Établir une courbe d'étalonnage et en déduire une concentration inconnue.",
    ],
    "evaluation": ("Contrôle continu TD 20 % · Comptes rendus de TP 30 % · Examen terminal écrit 1 h 30 "
                   "50 % (2 exercices de calcul, 1 question de synthèse, 15 QCM)."),
}

PROGRESSION = [
    ("Séance 1 (CM, 2 h)", "Sécurité, CLP, EPI, FDS, PUI et zonage du laboratoire", "Chap. 1 à 2"),
    ("Séance 2 (CM, 2 h)", "Métrologie, verrerie et incertitude", "Chap. 3 à 4"),
    ("Séance 3 (CM, 2 h)", "Solutions, dilutions et étalonnage / Beer-Lambert", "Chap. 5 à 8"),
    ("TD 1 (2 h)", "Questions de synthèse et exercices de calcul", "TD parties A et B"),
    ("TD 2 (2 h)", "QCM commenté et étude de cas de sécurité", "TD partie C"),
    ("TP 1 (2 h)", "Préparation d'une solution molaire et d'une gamme de dilutions", "TP 1"),
    ("TP 2 (2 h)", "Vérification métrologique d'une verrerie (fiole, pipette) par pesée", "TP 2"),
    ("TP 3 (2 h)", "Gamme d'étalonnage colorimétrique en hotte + gestion des déchets", "TP 3"),
]

# =============================================================================
# COURS — 8 chapitres
# =============================================================================
COURS = [

# ---------------------------------------------------------- CHAPITRE 1
(1, "Sécurité au laboratoire : risques, CLP, EPI et conduite à tenir", [
 ("h3", "1.1 Les familles de risques"),
 ("p", "Un laboratoire de biochimie expose à quatre familles de risques. Les risques chimiques "
       "(produits corrosifs, toxiques, inflammables, comburants), les risques biologiques (agents "
       "infectieux, allergènes), les risques physiques (coupures, brûlures, électrocution, "
       "rayonnements) et les risques incendie/explosion. La première compétence du technicien est "
       "d'identifier le risque AVANT l'acte, jamais pendant."),
 ("fig", "fig01_securite_pictogrammes"),
 ("cle", "La règle des trois questions : Quoi (substance) ? Contre qui (personne, environnement) ? "
         "Et comment (manipulation, stockage, rejet) ? Sans réponse, on ne manipule pas."),
 ("h3", "1.2 La réglementation CLP et les pictogrammes"),
 ("p", "Le règlement CLP (Classification, Labelling, Packaging) impose neuf pictogrammes de danger "
       "sur tous les emballages : explosif, inflammable, comburant, gaz sous pression, corrosif, "
       "toxique, dangereux pour la santé (point d'exclamation), nocif à long terme (environnement), "
       "et gravement nocif (crâne et tibias). Ils sont accompagnés de mentions de danger (H…) et de "
       "conseils de prudence (P…)."),
 ("puces", [
   "Corrosif (GHS05) : attaque la peau et les muqueuses en quelques minutes — laver 15 min à l'eau.",
   "Toxique (GHS06) : danger mortel à faible dose — jamais par voie orale, cutanée ou inhalée.",
   "Dangereux santé (GHS07) : irritant ou sensibilisant — porter gants et lunettes systématiquement.",
   "Gaz sous pression (GHS04) : risque d'éclatement et d'asphyxie — jamais de chaleur ni de choc.",
 ]),
 ("h3", "1.3 Équipements de protection individuelle (EPI)"),
 ("p", "Les EPI sont la dernière barrière. Blouse en coton fermée, chaussures fermées, lunettes de "
       "protection, gants adaptés au produit (nitrile pour la chimie, latex pour biologie) et, en "
       "hotte, protection respiratoire si ventilation insuffisante. La blouse reste au laboratoire : "
       "elle ne sort jamais (contamination)."),
 ("fig", "fig02_zonage_laboratoire"),
 ("h3", "1.4 Fiche de données de sécurité (FDS) et conduite à tenir"),
 ("p", "La FDS (16 sections, dont les sections 2 danger, 4 premiers secours, 6 mesures de lutte "
       "contre l'incendie, 8 exposition, 11 toxicologique) est obligatoire et accessible près du "
       "poste. Elle dicte le choix des EPI et la conduite à tenir. En cas d'incident : alerter, "
       "isoler, secourir, puis déclarer."),
 ("attention", "Le plan d'urgence (PUI) doit être connu de tous : emplacement des extincteurs, "
               "douche oculaire et de corps, issue de secours, et numéros d'urgence. Un incident "
               "mal géré aggrave toujours la victime : alerter prime sur le bricolage."),
 ("retenir", "Sécurité = anticiper. Pictogramme lu, FDS consultée, EPI portés, PUI connu : "
             "c'est un réflexe, pas une formalité. Un laboratoire sûr est un laboratoire où l'on "
             "réfléchit avant d'ouvrir le flacon."),
]),

# ---------------------------------------------------------- CHAPITRE 2
(2, "Organisation et zonage du laboratoire", [
 ("h3", "2.1 Une circulation organisée"),
 ("p", "Le laboratoire se divise en zones à flux différenciés : la zone sale (entrée, stockage des "
       "effets personnels), la zone technique (paillasse de manipulation), la zone protégée (hotte "
       "à flux laminaire, poste stérile) et la zone de rejet (éviers de neutralisation, bacs de "
       "déchets). On ne traverse pas une zone protégée avec des gants de zone sale."),
 ("fig", "fig02_zonage_laboratoire"),
 ("h3", "2.2 La paillasse et la hotte"),
 ("p", "La paillasse supporte les opérations courantes (pesée, dissolution, dilution). La hotte à "
       "flux laminaire (air filtré HEPA) protège l'échantillon ; la hotte à gaz (aspiration "
       "vers l'extérieur) protège l'opérateur lors des manipulations de produits volatils ou "
       "toxiques. La hotte à gaz doit toujours être utilisée pour les acides concentrés et les "
       "solvants."),
 ("puces", [
   "Vérifier la bonne marche de la hotte (déplacement d'air, voyant) avant toute manipulation.",
   "Ne jamais obstruer la grille d'aspiration : garder les objets à ≥ 15 cm du bord.",
   "Travailler à ≤ 20 cm de profondeur pour rester dans la zone protégée.",
   "Glisser les objets horizontalement, jamais en les posant brutalement.",
 ]),
 ("h3", "2.3 Stockage et compatibilité"),
 ("p", "Le stockage suit la compatibilité chimique : acides et bases séparés, oxydants et "
       "inflammables séparés, produits toxiques sous clef. Les armoires sont ventilées et "
       "étiquetées. Les réfrigérateurs de laboratoire ne contiennent JAMAIS d'aliments."),
 ("h3", "2.4 Tri et filières de déchets"),
 ("p", "Tout déchet est orienté vers sa filière : déchets chimiques (bacs séparés acides / bases / "
       "solvants), déchets biologiques (autoclave puis DASRI si contaminés), verrerie cassée "
       "(collecteur dédié), et déchets radioactifs si applicable. Rejeter à l'évier est interdit "
       "sans neutralisation et autorisation."),
 ("fig", "fig11_dechets"),
 ("cle", "Le tri commence au moment de la manipulation : un tube, une fiole, un culot ont chacun "
         "leur bac. Un déchet mal trié contamine une filière entière et coûte très cher à "
         "récupérer."),
 ("retenir", "Zonage = flux. Sale → technique → protégée → rejet, sans jamais revenir en arrière "
             "avec le même matériel. La hotte protège soit l'opérateur, soit l'échantillon : savoir "
             "laquelle utiliser."),
]),

# ---------------------------------------------------------- CHAPITRE 3
(3, "Métrologie : grandeurs, unités SI et incertitude", [
 ("h3", "3.1 Mesurer, c'est comparer à l'étalon"),
 ("p", "La métrologie est la science de la mesure. Toute mesure compare une grandeur à un étalon "
       "traçable (chaîne d'étalonnage jusqu'au système international SI). Une grandeur mesurée n'a "
       "de sens que munie de son unité et de son incertitude."),
 ("tab", ("Tableau 3.1 — Grandeurs courantes en laboratoire (SI)",
   ["Grandeur", "Symbole", "Unité SI", "Instrument type"],
   [["Masse", "m", "kilogramme (kg)", "balance analytique"],
    ["Volume", "V", "litre (L) / mètre cube (m³)", "fiole, pipette, éprouvette"],
    ["Concentration", "c", "mol par litre (mol/L)", "étalonnage, spectrophotomètre"],
    ["Longueur", "l", "mètre (m)", "cuvette, rayon de rotor"],
    ["Température", "T", "kelvin (K) / °C", "thermomètre, bain"],
    ["Temps", "t", "seconde (s)", "chronomètre, centrifugeuse"]])),
 ("h3", "3.2 Justesse, fidélité, exactitude"),
 ("p", "La fidélité (répétabilité, reproductibilité) mesure la dispersion des mesures : à coups "
       "de dés identiques, on est fidèle mais pas juste. La justesse mesure l'écart à la valeur "
       "vraie. L'exactitude réunit les deux. Un instrument peut être fidèle sans être juste "
       "(biais constant) ; on le corrige par étalonnage."),
 ("fig", "fig03_metrologie_performances"),
 ("eq", "Exactitude = fidélité ∩ justesse\n"
        "Biais = moyenne(mesures) − valeur de référence\n"
        "Fidélité = écart-type s des mesures répétées"),
 ("puces", [
   "Répétabilité : même opérateur, même instrument, courte durée (conditions identiques).",
   "Reproductibilité : opérateurs et instruments différents (conditions variables).",
   "Résolution : plus petite variation détectable (ex. 0,1 mg sur une balance).",
   "Étendue de mesure : domaine où l'appareil reste conforme.",
 ]),
 ("h3", "3.3 L'incertitude de mesure"),
 ("p", "L'incertitude u encadre la valeur vraie avec un niveau de confiance. Les composantes "
       "indépendantes se combinent quadratiquement ; on multiplie par k = 2 pour l'incertitude "
       "élargie U (≈ 95 % de confiance). Une mesure sans incertitude n'est qu'un chiffre."),
 ("eq", "u_c = √(u₁² + u₂² + … + uₙ²)\n"
        "U = k · u_c      avec k = 2 (≈ 95 %)\n"
        "Résultat = x ± U"),
 ("attention", "Ne jamais présenter une concentration sans son incertitude ni son unité. En "
               "biologie clinique ou environnementale, c'est l'incertitude qui décide si un seuil "
               "est franchi. Un résultat '12,0 mg/L' sans U est incomplete."),
 ("retenir", "Fidélité = dispersion, justesse = écart à la vérité, exactitude = les deux. "
             "Toute mesure s'écrit x ± U (k = 2). L'étalonnage corrige le biais, la répétabilité "
             "se quantifie par l'écart-type."),
]),

# ---------------------------------------------------------- CHAPITRE 4
(4, "Verrerie et matériel de mesure : classes, calibration, incertitude", [
 ("h3", "4.1 La classification A et B"),
 ("p", "La verrerie de mesure est classée A (precision) ou B (usage courant). La classe A, "
       "calibrée individuellement, a une tolérance réduite et est obligatoire pour les dosages "
       "quantitatifs ; elle porte un marquage (cercle avec trait). La classe B, moins précise, "
       "convient aux manipulations qualitatives."),
 ("fig", "fig04_verrerie_classes"),
 ("tab", ("Tableau 4.1 — Tolérances typiques (extrait)",
   ["Matériel", "Volume nominal", "Classe A", "Classe B"],
   [["Fiole jaugée", "100 mL", "± 0,10 mL", "± 0,20 mL"],
    ["Pipette simple", "10 mL", "± 0,020 mL", "± 0,040 mL"],
    ["Pipette simple", "1 mL", "± 0,007 mL", "± 0,015 mL"],
    ["Burette", "25 mL", "± 0,03 mL", "± 0,06 mL"],
    ["Éprouvette", "100 mL", "± 0,5 mL", "± 1,0 mL"]])),
 ("h3", "4.2 Fioles jaugées, pipettes, burettes"),
 ("p", "La fiole jaugée sert à préparer un volume EXACT (à la marque, à la température de "
       "référence 20 °C). La pipette (à gonflement, à un trait ou volumétrique) transvase un volume "
       "fixe ; la pipette à volume réglable (type Gilson) est moins précise mais versatile. La "
       "burette délivre un volume variable lu à la naissance du ménisque."),
 ("puces", [
   "Lire toujours au niveau de l'œil, sur le bas du ménisque (sauf liquides colorés).",
   "Rincer à l'eau, puis 2× au liquide à mesurer (jamais l'inverse pour une pipette A).",
   "Écouler sans souffler (sauf pipette marquée « soufflée »), en laissant égoutter.",
   "Attendre l'écoulement complet et la remontée du film avant lecture.",
 ]),
 ("h3", "4.3 Vérification par pesée (calibration)"),
 ("p", "On vérifie une verrerie en la pesant pleine d'eau à la température t, puis vide. La masse "
       "d'eau m, divisée par sa masse volumique ρ(t), donne le volume réel V = m/ρ. C'est la "
       "méthode gravimétrique, traçable à l'étalon de masse."),
 ("eq", "V_réel = m_eau / ρ_eau(t)\n"
        "ρ_eau(20 °C) ≈ 0,9982 g/mL ; ρ_eau(4 °C) = 1,0000 g/mL\n"
        "Incertitude verrerie ≈ tolérance de classe / √3"),
 ("cle", "Astuce : à 20 °C, 100,00 g d'eau = 100,18 mL. La correction de température est "
         "négligeable sous 25 °C pour la classe A, mais indispensable au-delà ou pour les dosages "
         "de précision (titrages)."),
 ("retenir", "Classe A = obligatoire en quantitatif. Vérifier par pesée : V = m/ρ. Lire au niveau "
             "de l'œil, rincer au liquide, ne pas souffler sauf indication. La température de "
             "référence est 20 °C."),
]),

# ---------------------------------------------------------- CHAPITRE 5
(5, "Préparation des solutions : molarité, molalité, normalité, pourcentages", [
 ("h3", "5.1 Dissolution et mise en solution"),
 ("p", "Préparer une solution, c'est disperser un soluté dans un solvant (souvent l'eau) pour "
       "obtenir un mélange homogène. On dissout d'abord dans un volume partiel, on homogénéise, "
       "puis on complète exactement au volume final dans une fiole jaugée. Jamais on ne dilue "
       "jusqu'au volume total d'emblée : le volume n'est pas additif."),
 ("fig", "fig05_preparation_solution"),
 ("h3", "5.2 Molarité, molalité, normalité"),
 ("p", "La molarité C = n/V (mol/L) est la concentration la plus usitée ; elle dépend de la "
       "température (le volume dilate). La molalité m = n/m_solvant (mol/kg) est indépendante de la "
       "température. La normalité N = équivalents/L sert aux réactions acido-basiques et aux "
       "titrages (1 équivalent = 1 mole de H⁺ ou d'électrons échangés)."),
 ("eq", "n = m / M      (M = masse molaire, g/mol)\n"
        "C (mol/L) = n / V(L) = m / (M × V)\n"
        "m (mol/kg) = n / m_solvant(kg)\n"
        "N (eq/L) = z × C      (z = nb d'équivalents)"),
 ("h3", "5.3 Les pourcentages"),
 ("p", "Trois pourcentages coexistent : le pourcentage massique % m/m (g soluté / 100 g solution), "
       "le pourcentage volumique % v/v (mL soluté / 100 mL solution) et le pourcentage massique/"
       "volumique % m/v (g soluté / 100 mL solution) — le plus fréquent en biologie (ex. sérum "
       "physiologique à 0,9 % m/v). Bien préciser la nature du ratio sous peine d'erreur d'un "
       "facteur 1,05 à 1,2."),
 ("tab", ("Tableau 5.1 — Expressions de concentration et usages",
   ["Expression", "Définition", "Usage typique"],
   [["Molarité C", "mol / L", "réactions, milieux de culture"],
    ["Molalité m", "mol / kg solvant", "propriétés colligatives, thermodynamie"],
    ["Normalité N", "équivalents / L", "titrages acido-basiques, redox"],
    ["% m/m", "g soluté / 100 g solution", "produits commerciaux"],
    ["% v/v", "mL soluté / 100 mL solution", "alcools, solvants"],
    ["% m/v", "g soluté / 100 mL solution", "milieux biologiques (0,9 % NaCl)"]])),
 ("attention", "Le passage de % m/v à molarité exige la masse molaire. 0,9 % m/v de NaCl = 9 g/L = "
               "9/58,44 = 0,154 mol/L, PAS 0,9 mol/L. C'est l'erreur la plus fréquente en début de "
               "stage."),
 ("retenir", "Préparer = dissoudre puis compléter au trait (20 °C). C = n/V (mol/L) ; % m/v = g/100 "
             "mL. Ne jamais confondre les trois pourcentages ni oublier la masse molaire."),
]),

# ---------------------------------------------------------- CHAPITRE 6
(6, "Dilutions : C1·V1 = C2·V2, séries et dilutions successives", [
 ("h3", "6.1 La relation fondamentale"),
 ("p", "Toute dilution conserve la quantité de matière : C1·V1 = C2·V2, où C1 est la concentration "
       "initiale, V1 le volume prélevé, C2 la concentration finale et V2 le volume final. Le facteur "
       "de dilution F = C1/C2 = V2/V1 (ex. dilution au 1/10 : F = 10)."),
 ("fig", "fig06_dilution_C1V1"),
 ("eq", "C1 · V1 = C2 · V2\n"
        "Facteur de dilution F = V2 / V1 = C1 / C2\n"
        "Dilution au 1/10 : V2 = 10·V1 (ex. 1 mL + 9 mL)"),
 ("h3", "6.2 Dilution simple et dilution au 1/10"),
 ("p", "Une dilution simple précise un volume prélevé et un volume final. La dilution au 1/10 "
       "(1 mL de stock + 9 mL de solvant, ou 10 mL + 90 mL) est la plus usitée pour ramener un "
       "échantillon dans la gamme de mesure. On précise toujours « dilué au 1/10 » (et non "
       "« dilué dix fois » ambigu)."),
 ("h3", "6.3 Dilution en série et dilution successive"),
 ("p", "Pour atteindre de très forts facteurs (10⁴, 10⁵), on enchaîne des dilutions élémentaires : "
       "une dilution au 1/100 = deux dilutions au 1/10 successives. La concentration finale est le "
       "produit des facteurs : F_total = F1 × F2 × … . Attention aux erreurs cumulées : chaque "
       "étage multiplie l'incertitude."),
 ("fig", "fig07_dilution_successive"),
 ("eq", "C_finale = C_stock / (F1 × F2 × … × Fn)\n"
        "Ex. 10⁻¹ × 10⁻¹ × 10⁻² = 10⁻⁴ → 1 mL stock dans 10 L équivalent"),
 ("puces", [
   "Changer de pipette (ou embout) à chaque étage pour éviter le « carry-over ».",
   "Homogénéiser soigneusement avant de prélever le suivant.",
   "Noter chaque facteur ; la concentration finale = stock / produit des facteurs.",
   "Toujours inclure un blanc de dilution (solvant seul) pour détecter une contamination.",
 ]),
 ("h3", "6.4 Dilution par pesée"),
 ("p", "Quand le volume est mal défini (gels, poudres, échantillons précieux), on dilue par pesée : "
       "on pèse la prise m0 puis on complète jusqu'à la masse mf. Le facteur de dilution est "
       "F = mf/m0 (masse de solution / masse de prise), valable si la densité est constante. "
       "C'est la méthode la plus précise et la plus traçable."),
 ("attention", "L'erreur classique : confondre « diluer 10 fois » (F=10, 1+9) et « diluer à 10 mL » "
               "(volume final 10 mL, facteur variable). Toujours écrire le facteur et le volume "
               "final. Un énoncé ambigu est une source d'erreur majeure à l'examen."),
 ("retenir", "C1V1 = C2V2, F = V2/V1. Série = produit des facteurs. Dilution au 1/10 = 1+9, jamais "
           "1 dans 10. Par pesée, F = mf/m0. Changer d'embout à chaque étage."),
]),

# ---------------------------------------------------------- CHAPITRE 7
(7, "Étalonnage, gamme de concentrations et droite de Beer-Lambert", [
 ("h3", "7.1 Pourquoi étalonner"),
 ("p", "L'étalonnage relie le signal instrument (ici l'absorbance) à la concentration. On prépare "
       "une GAMME d'étalons de concentrations connues couvrant le domaine attendu, on mesure leur "
       "signal, et on ajuste une droite. Toute mesure inconnue se lit ensuite sur cette droite."),
 ("fig", "fig08_etallonage"),
 ("h3", "7.2 La gamme d'étalonnage"),
 ("p", "Une bonne gamme comporte au moins 5 à 7 niveaux régulièrement espacés, un blanc (C=0) et "
       "idéalement un étalon de contrôle externe. Elle doit couvrir le domaine linéaire de "
       "l'instrument. Les points sont en double au moins pour estimer la fidélité."),
 ("tab", ("Tableau 7.1 — Exemple de gamme (substance colorée)",
   ["Étalon", "Concentration (mg/L)", "Volume stock 1 g/L", "Volume final"],
   [["Blanc", "0", "0 mL", "10 mL (eau)"],
    ["E1", "10", "0,10 mL", "10 mL"],
    ["E2", "25", "0,25 mL", "10 mL"],
    ["E3", "50", "0,50 mL", "10 mL"],
    ["E4", "75", "0,75 mL", "10 mL"],
    ["E5", "100", "1,00 mL", "10 mL"]])),
 ("h3", "7.3 Loi de Beer-Lambert"),
 ("p", "L'absorbance A est proportionnelle à la concentration c et à l'épaisseur l de la cuve : "
       "A = ε·l·c, où ε est le coefficient d'extinction molaire (L·mol⁻¹·cm⁻¹). La droite A = f(c) "
       "passe par l'origine et a pour pente ε·l. Elle n'est valable qu'entre deux bornes (domaine "
       "linéaire) ; au-delà, la loi sature."),
 ("fig", "fig09_beer_lambert"),
 ("eq", "A = ε · l · c     (loi de Beer-Lambert)\n"
        "ε (L·mol⁻¹·cm⁻¹) = pente / l\n"
        "c_inconnu = (A_échantillon − ordonnée) / pente"),
 ("puces", [
   "Vérifier la linéarité (R² ≥ 0,998) et l'absence de résidu systématique.",
   "Expresser la concentration dans l'unité du stock après correction de la dilution.",
   "Rejeter les points aberrants après investigation, jamais arbitrairement.",
   "Renouveler la gamme si l'instrument a dérivé (lampe, dépôt sur cuve).",
 ]),
 ("retenir", "Gamme = 5 à 7 étalons + blanc + témoin. A = ε·l·c, valable dans le domaine linéaire. "
            "La concentration inconnue se lit sur la droite d'étalonnage, corrigée du facteur de "
            "dilution."),
]),

# ---------------------------------------------------------- CHAPITRE 8
(8, "Gestion de la qualité : BPL, traçabilité, cahier et contrôle qualité", [
 ("h3", "8.1 Les bonnes pratiques de laboratoire (BPL)"),
 ("p", "Les BPL (ISO/IEC 17025, bonnes pratiques de laboratoire) visent la fiabilité et la "
       "reproductibilité. Elles imposent l'organisation, la formation, l'étalonnage des instruments, "
       "la traçabilité des réactifs et la conservation des données. Un résultat non traçable n'a "
       "aucune valeur juridique ni scientifique."),
 ("h3", "8.2 Traçabilité et cahier de laboratoire"),
 ("p", "Le cahier est le socle de la traçabilité : il consigne date, opérateurs, numéros de lot, "
       "numéros de série d'appareils, réactifs (fournisseur, péremption), mode opératoire, données "
       "brutes et calculs. Il est signé, daté, à l'encre indélébile, sans rature (une correction "
       "est barrée et paraphée)."),
 ("fig", "fig12_arbre_securite"),
 ("h3", "8.3 Étalons, blanc et contrôle qualité"),
 ("p", "Toute manipulation sérieuse inclut trois témoins. L'étalon de référence certifié (CRM) "
       "valide la méthode. Le blanc (solvant seul, réactifs seuls) détecte une contamination ou un "
       "réactif défaillant. Le témoin de contrôle qualité (QC) à concentration connue vérifie la "
       "justesse en cours de série."),
 ("tab", ("Tableau 8.1 — Témoins d'une série analytique",
   ["Témoin", "Composition", "Rôle"],
   [["Étalon de référence (CRM)", "certifié", "valider la justesse de la méthode"],
    ["Blanc", "solvant + réactifs, sans analyte", "détecter contamination/réactif"],
    ["QC (contrôle qualité)", "conc. connue, proche du seuil", "surveiller la dérive en série"],
    ["Étalon de récupération", "matrice + ajout dosé", "vérifier la matrice (ajouts dosés)"]])),
 ("cle", "Règle d'or : un résultat sans blanc ni CRM associé n'est pas un résultat. Le blanc est le "
         "gardien de la méthode ; un blanc positif invalide toute la série."),
 ("h3", "8.4 Expression et archivage du résultat"),
 ("p", "Le résultat final s'exprime avec son incertitude élargie (k = 2) et son unité, accompagné "
       "de la méthode et de la traçabilité. Les données brutes et le cahier sont archivés selon la "
       "politique qualité (souvent 5 à 10 ans). La rétro-traçabilité protège en cas de litige."),
 ("attention", "Ne jamais « lisser » un résultat discordant en le supprimant du cahier. On le signale, "
               "on le vérifie (nouvelle mesure, nouveau blanc), et on le conserve. La fraude "
               "documentaire est la faute la plus grave en laboratoire."),
 ("retenir", "BPL = fiabilité et traçabilité. Cahier signé, blanc + CRM + QC dans chaque série. "
            "Résultat = valeur ± U (k = 2) + méthode + traçabilité. On conserve, on n'efface "
            "jamais."),
]),
]

# =============================================================================
# TD — PARTIE A : 10 QUESTIONS DE SYNTHESE
# =============================================================================
TD_SYNTHESE = [
 ("Définir les quatre familles de risques au laboratoire et donner, pour chacune, un exemple de "
  "mesure de prévention.",
  "Les risques chimiques (produits corrosifs, toxiques, inflammables) se préviennent par hotte, EPI "
  "et stockage compatibles. Les risques biologiques (agents infectieux, allergènes) par gants, "
  "contenance des aérosols et autoclavage des déchets. Les risques physiques (coupures de verre, "
  "brûlures, électrocution) par une paillasse organisée, des gants coupants et une vérification "
  "électrique. Les risques incendie/explosion par l'absence de flamme nue près des solvants et des "
  "extincteurs adaptés (CO₂ pour électrique, eau pour solides). La clé est d'identifier le risque "
  "AVANT l'acte."),

 ("Expliquer la différence entre fidélité et justesse, et montrer pourquoi un instrument peut être "
  "fidèle sans être juste. Donner un exemple corrigeable.",
  "La fidélité est la dispersion des mesures répétées (répétabilité/reproductibilité) : des coups "
  "de dés identiques sont fidèles mais pas justes. La justesse est l'écart à la valeur de référence. "
  "Un instrument fidèle mais pas juste présente un biais constant (ex. une balance désétalonnée de "
  "+0,5 mg donne toujours la même erreur). On le corrige par étalonnage : on applique la correction "
  "ou on recale l'appareil. L'exactitude réunit fidélité ET justesse."),

 ("Comparer les pictogrammes CLP « corrosif », « toxique » et « dangereux pour la santé » et indiquer "
  "la conduite à tenir en cas de projection sur la peau.",
  "Corrosif (GHS05, deux triangles sur main/liquide) attaque la peau en minutes : rincer 15 min sous "
  "eau courante, retirer le vêtement souillé, alerter. Toxique (GHS06, crâne et tibias) est mortel "
  "à faible dose : éviter tout contact, appeler le centre antipoison. Dangereux santé (GHS07, point "
  "d'exclamation) est irritant/sensibilisant : laver, surveiller une réaction cutanée. Dans tous les "
  "cas : alerter, isoler, secourir, déclarer (PUI)."),

 ("Pourquoi la classe A est-elle obligatoire en dosage quantitatif ? Citer deux précautions de "
  "manipulation d'une pipette jaugée A.",
  "La classe A est calibrée individuellement avec une tolérance réduite (ex. ± 0,020 mL pour 10 mL) "
  "et donc tracée ; la classe B (± 0,040 mL) manque de précision pour un dosage. Précautions : (1) "
  "lire au niveau de l'œil sur le bas du ménisque ; (2) rincer la pipette 2× au liquide à "
  "transvaser (jamais l'inverse pour les pipettes A) ; (3) ne pas souffler sauf mention « soufflée » ; "
  "(4) laisser égoutter le film. Ces gestes réduisent l'incertitude au minimum de tolérance."),

 ("Énoncer la relation C1·V1 = C2·V2 et l'appliquer : diluer 2 mL d'une solution à 150 mg/L pour "
  "obtenir 50 mL. Quelle est la concentration finale et le facteur de dilution ?",
  "On conserve la quantité de matière : C1·V1 = C2·V2. Avec C1 = 150 mg/L, V1 = 0,002 L, V2 = "
  "0,050 L : C2 = C1·V1/V2 = 150 × 0,002/0,050 = 6,0 mg/L. Le facteur de dilution F = V2/V1 = "
  "0,050/0,002 = 25 (dilution au 1/25). Vérification : 150/25 = 6,0 mg/L. Toujours exprimer le "
  "facteur et le volume final, jamais seulement « dilué 25 fois »."),

 ("Distinguer molarité, molalité et normalité, et calculer la molarité d'une solution préparée avec "
  "5,844 g de NaCl dans 100 mL. Comment passer en % m/v ?",
  "Molarité C = n/V (mol/L) dépend de T ; molalité m = n/m_solvant (mol/kg) en est indépendante ; "
  "normalité N = z·C (équivalents/L) pour titrages. n(NaCl) = 5,844/58,44 = 0,100 mol ; V = 0,100 L "
  "→ C = 1,00 mol/L. % m/v = (masse soluté en g / volume solution en mL) × 100 = 5,844/100 × 100 = "
  "5,84 % m/v. Attention : 5,84 % m/v ≠ 5,84 mol/L ; le facteur est 1/M = 1/58,44."),

 ("Décrire une dilution en série permettant d'atteindre un facteur total 10⁻⁴ à partir d'un stock, "
  "puis donner la concentration finale si le stock est à 1,00 g/L.",
  "On enchaîne des dilutions élémentaires dont le produit vaut 10⁴ : par exemple 10⁻¹ (1+9), puis "
  "10⁻¹ (1+9), puis 10⁻² (1+99), soit F_total = 10 × 10 × 100 = 1000 ? Non : 10⁻¹×10⁻¹×10⁻² = "
  "10⁻⁴, donc facteurs 10, 10, 100, produit = 10⁴. C_finale = 1,00 g/L / 10⁴ = 0,000 1 g/L = "
  "0,1 mg/L. À chaque étage on change d'embout, on homogénéise et on note le facteur. L'incertitude "
  "se cumule comme la racine de la somme des carrés des incertitudes d'étage."),

 ("Comment prépare-t-on une solution par la méthode gravimétrique à partir d'une fiole jaugée ? "
  "Pourquoi compléter au trait et non mélanger d'emblée au volume final ?",
  "On pèse la prise de soluté (m), on la dissout dans un volume partiel d'eau, on homogénéise, puis "
  "on ajoute de l'eau jusqu'à la marque de la fiole à 20 °C et on inverse plusieurs fois. Le volume "
  "n'étant pas additif (la solubilisation change le volume), on ne peut pas mélanger solvant + "
  "soluté jusqu'au volume total : on complète APRÈS dissolution. La méthode gravimétrique (V_réel = "
  "m_eau/ρ) permet de vérifier la fiole par pesée, traçable à l'étalon de masse."),

 ("Énoncer la loi de Beer-Lambert et expliquer comment en déduire la concentration inconnue à partir "
  "d'une droite d'étalonnage. Quelle est la limite de validité ?",
  "A = ε·l·c : l'absorbance est proportionnelle à la concentration et à l'épaisseur de cuve. La "
  "droite A = f(c) a pour pente ε·l et passe par l'origine (blanc à zéro). On mesure A_échantillon, "
  "on lit c = (A − ordonnée)/pente, puis on multiplie par le facteur de dilution. Validité : "
  "uniquement dans le domaine LINÉAIRE (R² ≥ 0,998) ; au-delà la loi sature (réactions, dimères, "
  "déviation de la loi de Beer). On reste donc dans la gamme d'étalonnage."),

 ("Quels sont les trois témoins d'une série analytique et que vérifie chacun ? Pourquoi le blanc est-il "
  "indispensable à la validité d'un résultat ?",
  "L'étalon de référence certifié (CRM) valide la justesse de la méthode. Le blanc (solvant + "
  "réactifs, sans analyte) détecte une contamination du solvant ou un réactif défaillant. Le QC "
  "(contrôle qualité à concentration connue) surveille la dérive en cours de série. Le blanc est "
  "indispensable : un blanc positif signifie que le signal de fond est non nul et invalide toute la "
  "série (la concentration calculée serait fausse). Un résultat sans blanc ni CRM n'est pas un "
  "résultat traçable."),
]

# =============================================================================
# TD — PARTIE B : 10 EXERCICES DE CALCUL
# =============================================================================
TD_EXOS = [
 ("Exercice 1 — Molarité d'une solution préparée",
  "On dissout 2,922 g de NaCl (M = 58,44 g/mol) dans de l'eau et on complète à 250,0 mL.\n"
  "a) Calculer la molarité (mol/L).\n"
  "b) En déduire la normalité pour la réaction Na⁺/Cl⁻ (z = 1).\n"
  "c) Exprimer en % m/v.",
  "a) n = 2,922 / 58,44 = 0,0500 mol. V = 0,250 L. C = 0,0500 / 0,250 = 0,200 mol/L.\n"
  "b) N = z·C = 1 × 0,200 = 0,200 eq/L (le NaCl est monovalent).\n"
  "c) % m/v = (2,922 g / 250 mL) × 100 = 1,169 % m/v ≈ 1,17 % m/v. Vérification : 0,200 mol/L × "
  "58,44 g/mol = 11,69 g/L = 1,169 g/100 mL = 1,17 % m/v. Cohérent."),

 ("Exercice 2 — Dilution simple (C1V1 = C2V2)",
  "On dispose d'un stock de glucose à 100,0 g/L. On veut préparer 100 mL d'une solution à 5,00 g/L.\n"
  "a) Quel volume de stock prélever ?\n"
  "b) Quel volume de solvant ajouter (à la seringue/pipette) ?\n"
  "c) Quel est le facteur de dilution ?",
  "a) C1V1 = C2V2 → V1 = C2V2/C1 = 5,00 × 100 / 100,0 = 5,00 mL.\n"
  "b) On ne 'rajoute' pas 95 mL directement : on prélève 5,00 mL de stock et on complète à 100 mL "
  "au trait (donc on ajoute ~95 mL de solvant, mais c'est la fiole qui fixe le volume final).\n"
  "c) F = V2/V1 = 100/5 = 20, soit dilution au 1/20. Vérification : 100/20 = 5,00 g/L."),

 ("Exercice 3 — Dilution au 1/10 et expression",
  "On dilue au 1/10 un Plasma contenant initialement 2,50 g/L de protéines. On mesure ensuite une "
  "sous-fraction correspondant à 40 % de cette concentration.\n"
  "a) Concentration après la dilution au 1/10.\n"
  "b) Concentration de la sous-fraction dans l'échantillon DILUÉ.\n"
  "c) Concentration de la sous-fraction dans l'ÉCHANTILLON D'ORIGINE.",
  "a) Après 1/10 : 2,50 / 10 = 0,250 g/L.\n"
  "b) Dans le dilué, sous-fraction = 0,40 × 0,250 = 0,100 g/L.\n"
  "c) Dans l'origine : 0,100 × 10 = 1,00 g/L. Astuce : la fraction 40 % s'applique à l'origine "
  "directement : 0,40 × 2,50 = 1,00 g/L. Cohérent. Bien reconduire le facteur de dilution."),

 ("Exercice 4 — Dilution en série",
  "Un stock à 1,00 g/L subit trois dilutions successives : 10⁻¹, puis 10⁻², puis 10⁻¹.\n"
  "a) Facteur total et concentration finale.\n"
  "b) Volume de stock et de solvant pour réaliser concrètement la 2ᵉ étape (10⁻²) si on part d'un "
  "tube de 1 mL de l'étape 1 dilué au 10⁻¹.\n"
  "c) Incertitude si chaque étage a une incertitude relative de 1 %.",
  "a) F_total = 10 × 100 × 10 = 10 000 = 10⁴. C_finale = 1,00 / 10⁴ = 1,0×10⁻⁴ g/L = 0,1 mg/L.\n"
  "b) Étape 2 (10⁻²) : on prélève 1 mL de l'étape 1 et on complète à 100 mL (ou 0,1 mL + 9,9 mL "
  "pour un micro-tube). Facteur 100.\n"
  "c) Incertitude relative cumulée ≈ √((1%)²+(1%)²+(1%)²) = √3 % ≈ 1,7 % (combinaison "
  "quadratique). Les erreurs se cumulent, d'où l'intérêt de limiter les étages."),

 ("Exercice 5 — Vérification gravimétrique d'une fiole jaugée 100 mL",
  "Une fiole jaugée 100 mL pleine d'eau à 20 °C pèse 99,80 g d'eau (après tare). ρ_eau(20 °C) = "
  "0,9982 g/mL.\n"
  "a) Volume réel de la fiole.\n"
  "b) Écart à la valeur nominale et tolérance classe A (± 0,10 mL) : la fiole est-elle conforme ?",
  "a) V_réel = m/ρ = 99,80 / 0,9982 = 99,96 mL.\n"
  "b) Écart = 100,00 − 99,96 = 0,04 mL < 0,10 mL (tolérance A). La fiole est CONFORME. La "
  "correction de température à 20 °C est négligeable ici. Méthode traçable à l'étalon de masse."),

 ("Exercice 6 — Passage % m/v vers molarité",
  "Le sérum physiologique est à 0,9 % m/v de NaCl. Calculer sa molarité (M = 58,44 g/mol).\n"
  "a) Masse de NaCl dans 1 L.\n"
  "b) Molarité.\n"
  "c) Commentaire sur l'erreur « 0,9 % = 0,9 mol/L ».",
  "a) 0,9 % m/v = 0,9 g / 100 mL = 9,0 g/L.\n"
  "b) C = 9,0 / 58,44 = 0,154 mol/L (soit 154 mmol/L, la valeur physiologique).\n"
  "c) L'erreur consiste à prendre 0,9 % comme 0,9 g/L au lieu de 9 g/L : facteur 10 ! 0,9 % m/v = "
  "0,154 mol/L, PAS 0,9 mol/L. C'est l'erreur classique : bien convertir le % (g/100 mL) en g/L "
  "(×10) avant de diviser par M."),

 ("Exercice 7 — Droite de Beer-Lambert (étalonnage)",
  "Une gamme d'étalons d'une substance colorée donne la droite A = 0,0250·c + 0,001 (c en mg/L). Un "
  "échantillon dilué au 1/5 donne A = 0,301.\n"
  "a) Concentration de l'échantillon dilué.\n"
  "b) Concentration dans l'échantillon d'origine.\n"
  "c) Ordre de grandeur du coefficient ε si l = 1 cm et M = 200 g/mol.",
  "a) c_dilué = (0,301 − 0,001)/0,0250 = 0,300/0,0250 = 12,0 mg/L.\n"
  "b) Origine = 12,0 × 5 = 60,0 mg/L (facteur de dilution 5).\n"
  "c) pente = ε·l (en L/mg·cm si c en mg/L) → ε = 0,0250 L·mg⁻¹·cm⁻¹ = 25 L·g⁻¹·cm⁻¹ = 0,025 "
  "L·mmol⁻¹·cm⁻¹ (car 200 g/mol = 0,200 kg/mol). Domaine linéaire respecté (A < 1)."),

 ("Exercice 8 — Incertitude de mesure combinee",
  "Une masse mesurée a pour composantes d'incertitude u_balance = 0,5 mg et u_pipette = 1,0 mg "
  "(indépendantes). La concentration calculée est de 10,0 mg/L.\n"
  "a) Incertitude combinée u_c.\n"
  "b) Incertitude élargie U (k = 2).\n"
  "c) Résultat à exprimer.",
  "a) u_c = √(0,5² + 1,0²) = √1,25 = 1,12 mg (≈ 1,1 mg).\n"
  "b) U = k·u_c = 2 × 1,12 = 2,24 mg ≈ 2,2 mg.\n"
  "c) Résultat = 10,0 ± 2,2 mg/L (k = 2). L'incertitude relative ≈ 22 % : importante, typique "
  "d'une préparation manuelle ; à réduire en répétant les pesées/pipetages."),

 ("Exercice 9 — Normality d'un acide",
  "L'acide sulfurique H₂SO₄ (M = 98,08 g/mol) est à 0,500 mol/L. Calculer sa normalité pour la "
  "réaction acido-basique (z = 2 protons).\n"
  "a) Normalité N.\n"
  "b) Masse de H₂SO₄ dans 250 mL de cette solution.\n"
  "c) Équivalents présents dans 250 mL.",
  "a) N = z·C = 2 × 0,500 = 1,00 eq/L.\n"
  "b) n = 0,500 × 0,250 = 0,125 mol → m = 0,125 × 98,08 = 12,26 g.\n"
  "c) Équivalents = N × V = 1,00 × 0,250 = 0,250 eq. En titrage, 0,250 eq de base neutraliseront "
  "cette solution."),

 ("Exercice 10 — Plan d'urgence et conduite à tenir",
  "Un binôme renverse 50 mL d'acide chlorhydrique 2 mol/L sur la paillasse, sans contact cutané "
  "mais avec projection dans les yeux d'un étudiant à proximité.\n"
  "a) Trois actions immédiates (PUI).\n"
  "b) Pourquoi ne pas neutraliser à sec avec une base en poudre ?\n"
  "c) Quel témoin de la série analytique est compromis si cet acide sert de réactif ensuite ?",
  "a) (1) Alerter et isoler la zone ; (2) laver abondamment les yeux au lave-œil 15 min en écartant "
  "les paupières ; (3) secourir/évacuer si besoin et déclarer l'incident. Ne jamais frotter.\n"
  "b) Neutraliser un acide avec une base en poudre dégage de la chaleur (réaction exothermique) et "
  "projette des gouttes : on rince à l'eau d'abord, on neutralise ensuite au lave-vaisselle adapté.\n"
  "c) Le blanc de la série : si l'acide réactif a été contaminé/renversé, tout le lot est à refaire ; "
  "le blanc positif invaliderait les résultats. Traçabilité et blanc sont les gardiens."),
]

# =============================================================================
# TD — PARTIE C : 20 QCM
# =============================================================================
QCM = [
 ("Quel pictogramme CLP signale un danger « mortel à faible dose » ?",
  ["Corrosif (GHS05)", "Toxique (GHS06)", "Dangereux santé (GHS07)", "Gaz sous pression (GHS04)",
   "Comburant (GHS03)"], 1,
  "Le crâne et tibias (GHS06) = toxique, mortel à faible dose. Le point d'exclamation (GHS07) est "
  "seulement irritant/sensibilisant."),

 ("La fidélité d'une mesure caractérise :",
  ["son écart à la valeur vraie", "sa dispersion en mesures répétées", "son incertitude élargie",
   "sa résolution", "son étendue de mesure"], 1,
  "La fidélité = dispersion/répétabilité. La justesse = écart à la vérité. L'exactitude = les deux."),

 ("Une balance donne toujours 0,5 mg de trop : elle est",
  ["fidèle et juste", "fidèle mais non juste", "juste mais non fidèle", "ni fidèle ni juste",
   "exacte"], 1,
  "Erreur constante = biais : mesures reproductibles (fidèle) mais décalées (non juste). On corrige "
  "par étalonnage."),

 ("Dans une fiole jaugée de classe A, on prépare le volume :",
  ["en versant solvant + soluté jusqu'au volume total d'emblée", "en complétant au trait après dissolution",
   "en ne jamais homogénéiser", "à la température ambiante quelconque", "sans tenir compte de 20 °C"], 1,
  "On dissout d'abord, puis on complète EXACTEMENT au trait à 20 °C : le volume n'est pas additif. "
  "C'est la règle fondamentale."),

 ("L'incertitude élargie s'obtient par :",
  ["u_c = u₁ + u₂ + …", "U = k·u_c avec k = 2", "U = √u_c", "U = u_c / 2", "U = moyenne des u"], 1,
  "U = k·u_c (k = 2 ≈ 95 % de confiance). Les composantes se combinent quadratiquement en u_c."),

 ("Pour une pipette jaugée de classe A, on doit :",
  ["lire au niveau de l'œil sur le bas du ménisque", "souffler systématiquement à la fin",
   "la rincer à l'eau distillée seulement", "la chauffer pour accélérer", "ne jamais l'égoutter"], 0,
  "Lecture au niveau de l'œil sur le bas du ménisque ; rinçage au liquide (2×) ; pas de soufflage "
  "sauf indication ; égouttage obligatoire."),

 ("C1·V1 = C2·V2 exprime la conservation de :",
  ["la masse volumique", "la quantité de matière", "le volume", "la température", "la pression"], 1,
  "En dilution on conserve la quantité de matière n = C·V : d'où C1V1 = C2V2. Le volume final change."),

 ("Une dilution au 1/10 signifie :",
  ["1 mL de stock dans 10 mL de solvant", "1 mL de stock complété à 10 mL", "10 mL de stock + 1 mL d'eau",
   "1 mL dilué dans 10 mL", "10 mL dilué au total"], 1,
  "Au 1/10 = facteur 10 = 1 mL de stock + solvant jusqu'à 10 mL (1+9). « Dans 10 mL » serait 1+? "
  "ambigu, on dit « complété à 10 mL »."),

 ("La molalité m diffère de la molarité C car :",
  ["elle dépend de la température", "elle est indépendante de la température (kg solvant)",
   "elle s'exprime en mol/L", "elle utilise le volume total", "elle est toujours plus grande"], 1,
  "m = n/m_solvant (mol/kg) ne dépend pas de la dilatation thermique du volume, contrairement à C."),

 ("0,9 % m/v de NaCl correspond à :",
  ["0,9 mol/L", "0,154 mol/L", "9 mol/L", "0,009 mol/L", "90 g/L"], 1,
  "0,9 % m/v = 9 g/L ; /58,44 = 0,154 mol/L (154 mmol/L, valeur physiologique). Pas 0,9 mol/L."),

 ("La dilution en série 10⁻¹ × 10⁻² × 10⁻¹ donne un facteur total de :",
  ["10⁻⁴", "10⁻³", "10³", "10⁴", "10"], 3,
  "Produit = 10⁻¹ × 10⁻² × 10⁻¹ = 10⁻⁴, donc facteur total 10⁴. C_finale = C_stock/10⁴."),

 ("La loi de Beer-Lambert s'écrit :",
  ["A = ε·l·c", "A = ε + l + c", "A = ε/l·c", "A = l/c", "A = ε·c/V"], 0,
  "A = ε·l·c, valable uniquement dans le domaine LINÉAIRE de l'instrument (R² ≥ 0,998)."),

 ("Le coefficient d'extinction molaire ε s'exprime en :",
  ["L·mol⁻¹·cm⁻¹", "mol/L", "cm⁻¹", "g/mL", "absorbance"], 0,
  "ε en L·mol⁻¹·cm⁻¹ : A = ε·l·c relie l'absorbance à la concentration molaire et l'épaisseur de cuve."),

 ("Une gamme d'étalonnage correcte comporte au minimum :",
  ["1 étalon et un blanc", "2 étalons", "5 à 7 étalons + blanc + témoin", "un seul point à haute C",
   "uniquement le blanc"], 2,
  "5 à 7 niveaux réguliers + blanc (origine) + témoin de contrôle, pour couvrir le domaine linéaire."),

 ("Le blanc d'une série analytique sert à :",
  ["augmenter la concentration", "détecter une contamination du solvant ou des réactifs",
   "remplacer l'étalon", "réduire le volume final", "supprimer le bruit de fond"], 1,
  "Le blanc (sans analyte) révèle un signal de fond anormal : un blanc positif invalide la série. "
  "Il ne « supprime » pas le bruit, il le quantifie."),

 ("Selon les BPL (ISO/IEC 17025), le cahier de laboratoire doit être :",
  ["rédigé au crayon effaçable", "signé, daté, sans rature (correction barrée et paraphée)",
   "reconstitué après coup", "partagé librement", "virtuel et sans signature"], 1,
  "Traçabilité = cahier signé, daté, à l'encre, corrections barrées+paraphées. Aucune rature "
  "phantôme : on conserve tout."),

 ("Pour vérifier une fiole jaugée par pesée, on utilise :",
  ["V = m_eau / ρ_eau(t)", "V = m_eau × ρ_eau", "V = ρ/m", "V = m_soluté/ρ", "V = m_eau + m_solvant"], 0,
  "Méthode gravimétrique : V_réel = m_eau/ρ_eau(t). Traçable à l'étalon de masse. ρ(20°C)≈0,9982 g/mL."),

 ("La normalité N d'une solution est :",
  ["égale à la molarité", "z × C (z = nb d'équivalents)", "indépendante des réactions", "en mol/kg",
   "toujours supérieure à C"], 1,
  "N = z·C (ex. H₂SO₄ z=2 → N = 2C). Utile pour les titrages acido-basiques et redox."),

 ("En cas de projection d'acide dans les yeux, la conduite est :",
  ["frotter puis rincer", "laver 15 min au lave-œil, alerter, déclarer", "neutraliser à sec avec une base",
   "ignorer si pas de douleur", "appliquer une crème grasse"], 1,
  "PUI : laver abondamment 15 min au lave-œil en écartant les paupières, alerter et déclarer. "
  "Jamais frotter ni neutraliser à sec (exothermique)."),

 ("L'étalon de référence certifié (CRM) sert à :",
  ["préparer le blanc", "valider la justesse de la méthode", "remplacer la gamme", "mesurer le volume",
   "trier les déchets"], 1,
  "Le CRM (certified reference material) à concentration connue trace la justesse de toute la méthode."),

 ("Le facteur de dilution F d'une dilution simple est :",
  ["V1/V2", "C2/C1 = V2/V1", "C1+C2", "V1+V2", "C2·V2"], 1,
  "F = C1/C2 = V2/V1. Ex. dilution au 1/10 : V2 = 10·V1, donc F = 10."),

 ("Une dilution « au 1/100 » réalisée en deux étapes 1/10 puis 1/10 est :",
  ["incorrecte (il faut une seule étape)", "équivalente à 10⁻²", "un facteur 20", "interdite",
   "sans intérêt"], 1,
  "10⁻¹ × 10⁻¹ = 10⁻² : deux étapes de 1/10 donnent bien 1/100. La série est la méthode standard."),

 ("Exprimer un résultat correctement impose de donner :",
  ["la valeur seule", "la valeur, l'unité et l'incertitude (± U, k=2)", "la valeur arrondie à l'entier",
   "uniquement l'unité", "la valeur et la date"], 1,
  "Résultat = x ± U (k = 2) + unité + méthode + traçabilité. Une valeur sans incertitude n'est "
  "qu'un chiffre."),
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
  "titre": "Préparation d'une solution molaire et d'une gamme de dilutions",
  "duree": "2 h",
  "objectifs": [
    "Calculer et préparer une solution molaire à partir d'une masse pesée et d'une fiole jaugée.",
    "Maîtriser la mise en solution (dissoudre puis compléter au trait à 20 °C).",
    "Réaliser une dilution au 1/10 et une dilution en série (10⁻¹ × 10⁻²).",
    "Vérifier la cohérence par pesée et exprimer concentration et facteur de dilution.",
  ],
  "materiel_commun": [
    ("Balance analytique (± 0,1 mg)", "1 par paillasse"),
    ("Fioles jaugées 100 mL et 250 mL classe A", "2 par binôme"),
    ("Pipettes volumétriques 1 mL, 10 mL et 25 mL classe A", "1 jeu par binôme"),
    ("Pipetage automatique (Gilson) 100–1000 µL + embouts", "1 par binôme"),
    ("Éprouvettes graduées 25 mL", "2 par binôme"),
    ("Entonnoir, baguettes, béchers 50–250 mL", "commun"),
    ("Support, agitateur magnétique", "1 par paillasse"),
    ("NaCl sec, étalon primaire (M = 58,44 g/mol)", "commun"),
  ],
  "reactifs": [
    ("NaCl anhydre étalon", "≈ 3 g par binôme", "1 flacon"),
    ("Eau permutée / eau distillée", "500 mL par binôme", "2 L"),
    ("Solution de stock colorée ou de sel témoin (ex. 1 g/L)", "pour la série", "200 mL"),
  ],
  "securite": [
    "Blouse, gants et lunettes obligatoires ; cheveux attachés.",
    "Le NaCl est peu dangereux (GHS07) mais toute projection oculaire se rince 15 min.",
    "Manipuler les fioles et pipettes près de la paillasse ; ne pas les laisser au bord.",
    "En cas de bris de verre : utiliser le ramasseur et le collecteur dédié, jamais à la main.",
    "Consulter la FDS du produit avant manipulation (réflexe CLP).",
  ],
  "protocole": [
    ("Étape 1 — Calcul et pesée (20 min)",
     ["Lire l'énoncé : préparer 100 mL d'une solution de NaCl à 0,200 mol/L.",
      "Calculer la masse : m = C·V·M = 0,200 × 0,100 × 58,44 = 1,169 g.",
      "Tarer un peson, peser 1,169 ± 0,005 g de NaCl (noter la masse exacte au 0,1 mg).",
      "Vérifier la masse avec l'enseignant avant dissolution."]),
    ("Étape 2 — Mise en solution (20 min)",
     ["Transvaser le NaCl dans un bécher, ajouter ~50 mL d'eau, agiter à l'agitateur.",
      "Verser dans la fiole jaugée 100 mL via un entonnoir ; rincer le bécher 2×.",
      "Compléter à la marque à 20 °C avec l'eau (bas du ménisque au niveau de l'œil).",
      "Boucher et inverser 5 fois ; noter la concentration réelle calculée sur la masse pesée."]),
    ("Étape 3 — Dilution au 1/10 (20 min)",
     ["Prélever 10,0 mL de la solution mère avec une pipette A, compléter à 100 mL.",
      "Factor = 10 ; noter la concentration de la dilution (0,0200 mol/L attendu).",
      "Homogénéiser en inversant ; ce tube sert d'intermédiaire."]),
    ("Étape 4 — Dilution en série (25 min)",
     ["Prélever 10,0 mL de la dilution au 1/10 et compléter à 100 mL (nouveau 1/10).",
      "Puis prélever 1,00 mL de ce tube et compléter à 100 mL (1/100) : facteur total 10⁴.",
      "Changer d'embout/pipette à chaque étage ; homogénéiser soigneusement.",
      "Noter la concentration finale attendue et le facteur total."]),
    ("Étape 5 — Contrôle et rangement (15 min)",
     ["Vérifier la cohérence par une pesée du dernier tube (méthode gravimétrique).",
      "Étiqueter chaque tube (concentration, date, binôme, facteur).",
      "Ranger verrerie propre, verser les excédents dans le bac « sels » (pas à l'évier)."]),
  ],
  "resultats": [
    "Masse exacte de NaCl pesée et molarité réelle calculée.",
    "Tableau des dilutions : volume prélevé, volume final, facteur, concentration attendue.",
    "Concentration finale de la série et facteur total (10⁴).",
    "Schéma du montage dilution (fioles, pipettes) avec les volumes.",
  ],
  "questions": [
    "Pourquoi compléter au trait APRÈS dissolution et non mélanger solvant + soluté jusqu'au volume ?",
    "Que se passe-t-il si la température est de 25 °C au lieu de 20 °C sur une fiole calibrée à 20 °C ?",
    "Votre concentration finale attendue est-elle de 2,0×10⁻⁵ ou 2,0×10⁻⁴ mol/L ? Justifiez.",
    "Pourquoi change-t-on d'embout de pipette à chaque étage de la série ?",
    "Quelle est l'incertitude relative cumulée si chaque pipetage a 1 % d'erreur ?",
    "Le rejet à l'évier est-il autorisé pour ces solutions de sel ? Pourquoi ?",
  ],
  "organisation": ("Les 5 binômes travaillent en parallèle sur des paillasses équipées d'une balance "
                   "analytique (accès tournant de 2 binômes à la fois pour la pesée). Pendant "
                   "l'attente de la balance, chaque binôme prépare son matériel et calcule ses masses. "
                   "L'enseignant valide la masse pesée avant dissolution (étape 1) et vérifie le "
                   "complément au trait (étape 2). Les dilutions en série sont mutualisées sur une "
                   "feuille de calcul projetée pour comparer les facteurs obtenus."),
 },

 {
  "num": 2,
  "titre": "Vérification métrologique d'une verrerie (fiole, pipette) par pesée",
  "duree": "2 h",
  "objectifs": [
    "Comprendre la classification A/B et la traçabilité d'une vérification.",
    "Vérifier une fiole jaugée 100 mL et une pipette 10 mL par la méthode gravimétrique.",
    "Comparer la mesure à la tolérance de classe et conclure sur la conformité.",
    "Estimer l'incertitude introduite par la verrerie dans une préparation.",
  ],
  "materiel_commun": [
    ("Balance analytique (± 0,1 mg) avec tare", "1 par paillasse"),
    ("Fioles jaugées 100 mL classe A et classe B", "1 de chaque par binôme"),
    ("Pipettes 10 mL classe A + propipette", "1 par binôme"),
    ("Béchers, entonnoir, papier filtre", "commun"),
    ("Thermomètre de paillasse", "1 par paillasse"),
    ("Eau distillée à température mesurée", "500 mL par binôme"),
    ("Système de pesée tarable (pese-seringue ou bécher)", "1 par binôme"),
  ],
  "reactifs": [
    ("Eau distillée (ρ connue à T ambiante)", "600 mL par binôme", "3 L"),
    ("Papier absorbant, contre-poids", "commun", "commun"),
  ],
  "securite": [
    "Verre : gants coupants, ramasse-éclats, collecteur dédié en cas de bris.",
    "Ne pas chauffer les fioles jaugées au-delà de leur usage ; manipulation près de la paillasse.",
    "Éviter les courants d'air et les vibrations près de la balance (porte fermée, pas de parler "
    "dessus).",
    "Consulter la FDS de l'eau distillée (GHS07) — manipulation sans risque majeur mais bon réflexe.",
    "Signaler tout débordement sur la balance pour éviter une corrosion de la cellule de pesée.",
  ],
  "protocole": [
    ("Étape 1 — Prise de température et tarage (15 min)",
     ["Mesurer la température de l'eau (T ambiante, noter en °C).",
      "Tarer le récipient de pesée sur la balance ; noter la sensibilité.",
      "Vérifier l'absence de courant d'air et fermer la porte de la balance."]),
    ("Étape 2 — Vérification de la fiole 100 mL (30 min)",
     ["Peser la fiole VIDE et sèche (m0).",
      "Remplir d'eau distillée EXACTEMENT au trait à T mesurée ; essuyer l'extérieur.",
      "Peser la fiole PLEINE (m1). m_eau = m1 − m0.",
      "Calculer V_réel = m_eau / ρ_eau(T). Comparer à 100,0 mL et à la tolérance A (±0,10 mL)."]),
    ("Étape 3 — Vérification de la pipette 10 mL (30 min)",
     ["Peser un bécher vide (m0).",
      "Pipeter 10,0 mL d'eau avec la pipette A (sans souffler), verser dans le bécher.",
      "Peser le bécher + eau (m1) ; m_eau = m1 − m0.",
      "V_réel = m_eau/ρ_eau(T). Comparer à 10,00 mL et à la tolérance A (±0,020 mL)."]),
    ("Étape 4 — Incertitude et conformité (25 min)",
     ["Calculer l'écart à la valeur nominale pour chaque matériel.",
      "Conclure : conforme si |écart| ≤ tolérance de classe ; sinon mettre au rebut/étalonner.",
      "Estimer l'incertitude type u = tolérance/√3 pour chaque matériel.",
      "Comparer fiole A vs B : laquelle est la plus précise ?"]),
    ("Étape 5 — Nettoyage et rangement (10 min)",
     ["Rincer à l'eau distillée, sécher, ranger la verrerie classe A à part (étui).",
      "Consigner numéros de série et résultats dans le cahier.",
      "Vider le bac de pesée, fermer la balance."]),
  ],
  "resultats": [
    "Température mesurée et masse volumique de l'eau utilisée.",
    "Pour fiole et pipette : masse d'eau, volume réel, écart, tolérance, conformité.",
    "Incertitude type de chaque matériel (tolérance/√3).",
    "Conclusion comparative A vs B.",
  ],
  "questions": [
    "Pourquoi la méthode gravimétrique est-elle plus traçable qu'une simple graduation ?",
    "Que devient l'incertitude si la température est de 30 °C (ρ plus faible) sans correction ?",
    "Votre fiole donne-t-elle 100,15 mL ou 99,85 mL ? Concluez sur la conformité A.",
    "Pourquoi ne jamais souffler une pipette non marquée « soufflée » ?",
    "Une pipette de classe B peut-elle servir à un dosage quantitatif ? Pourquoi ?",
    "Quelle est l'incertitude relative d'une fiole A 100 mL (±0,10 mL) sur 100 mL ?",
  ],
  "organisation": ("La manipulation dépend de la balance analytique (ressource partagée). Les 5 binômes "
                   "se répartissent : 2 binômes utilisent la balance pendant que 3 préparent et "
                   "calculent ; rotation toutes les 15 min. L'enseignant supervise le pesage (porte "
                   "fermée, tarage) et valide les calculs de ρ_eau(T) via un abaque projeté. Les "
                   "résultats de conformité sont compilés sur un tableau comparatif fiole A / fiole B "
                   "en séance plénière."),
 },

 {
  "num": 3,
  "titre": "Gamme d'étalonnage colorimétrique en hotte et gestion des déchets",
  "duree": "2 h",
  "objectifs": [
    "Préparer une gamme d'étalons par dilutions successives à partir d'un stock coloré.",
    "Utiliser la hotte à gaz pour les manipulations d'acides de conservation/neutralisation.",
    "Tracer la droite d'étalonnage A = f(c) et l'appliquer à un échantillon inconnu.",
    "Mettre en œuvre le tri des déchets et le blanc de série (réflexe qualité).",
  ],
  "materiel_commun": [
    ("Hotte à gaz (aspiration vers l'extérieur)", "1 pour 2 binômes"),
    ("Spectrophotomètre + cuvettes 1 cm", "1 poste commun (passage tournant)"),
    ("Pipettes volumétriques et Gilson", "1 jeu par binôme"),
    ("Fioles jaugées 50 mL classe A", "2 par binôme"),
    ("Béchers, éprouvettes, entonnoir", "commun"),
    ("Étalon coloré de stock (ex. bleu de méthylène 100 mg/L)", "commun"),
    ("Acide chlorhydrique dilué (réactif de nettoyage) et bicarbonate (neutralisation)", "commun"),
  ],
  "reactifs": [
    ("Solution de stock colorée 100 mg/L", "50 mL par binôme", "300 mL"),
    ("Eau distillée (blanc et dilutions)", "500 mL par binôme", "3 L"),
    ("HCl 0,1 mol/L (rinçage des cuvettes)", "100 mL par binôme", "commun"),
    ("Bicarbonate de sodium (neutralisation)", "qq g", "commun"),
  ],
  "securite": [
    "Hotte obligatoire pour tout ajout d'acide ; vérifier la marche (déplacement d'air) avant.",
    "Gants, lunettes, blouse ; ne jamais pencher le visage au-dessus de la cuve d'acide.",
    "Neutraliser les acides usés (bicarbonate) AVANT rejet dans le bac « acides » dédié.",
    "En cas d'éclaboussure : laver 15 min, alerter (PUI), déclarer.",
    "Verrerie colorée : pas d'élimination à l'évier sans autorisation ; bac de déchets chimiques.",
  ],
  "protocole": [
    ("Étape 1 — Préparation de la gamme en hotte (30 min)",
     ["Dans la hotte, préparer 50 mL de chaque étalon par dilutions du stock 100 mg/L : "
      "10, 25, 50, 75, 100 mg/L.",
      "Inclure un blanc (eau seule, sans colorant) pour détecter une contamination.",
      "Homogénéiser chaque tube ; étiqueter clairement (concentration, binôme, date).",
      "Noter les volumes prélevés et les facteurs de chaque dilution."]),
    ("Étape 2 — Mesure des absorbances (30 min)",
     ["Rincer la cuvette à l'eau, puis 2× à l'étalon ; mesurer A à la longueur d'onde adaptée.",
      "Mesurer le blanc (A=0 attendu), puis chaque étalon du plus dilué au plus concentré.",
      "Mesurer un échantillon INCONNU fourni par l'enseignant (dilué si besoin au 1/10).",
      "Noter toutes les absorbances ; vérifier qu'aucune ne sature (> 1,0)."]),
    ("Étape 3 — Droite d'étalonnage (25 min)",
     ["Tracer A = f(c) sur papier millimétré ou tableur ; ajuster une droite.",
      "Vérifier R² ≥ 0,998 et l'absence de résidu systématique.",
      "Lire la concentration de l'inconnu sur la droite, puis reconduire le facteur de dilution.",
      "Exprimer le résultat avec le blanc et la traçabilité (lot du stock)."]),
    ("Étape 4 — Gestion des déchets et nettoyage (20 min)",
     ["Neutraliser les résidus acides au bicarbonate (test papier, pH ~7) dans la hotte.",
      "Verser les eaux colorées dans le bac « déchets chimiques colorés » (pas à l'évier).",
      "Rincer les cuvettes à HCl 0,1 M puis eau, sécher ; ranger le spectrophotomètre.",
      "Consigner blanc, gamme et inconnu dans le cahier (traçabilité BPL)."]),
    ("Étape 5 — Bilan qualité (15 min)",
     ["Vérifier que le blanc est nul (sinon la série est invalide).",
      "Comparer les pentes entre binômes (dispersion = fidélité inter-opérateurs).",
      "Conclure sur la justesse de la méthode par rapport à l'étalon de référence fourni.",
      "Signer et dater le cahier ; archiver la feuille de calcul."]),
  ],
  "resultats": [
    "Tableau gamme : concentration, absorbance mesurée, droite ajustée.",
    "Équation de la droite A = pente·c + ordonnée et coefficient R².",
    "Concentration de l'inconnu (corrigée du facteur de dilution).",
    "Bilan déchets : volumes et filières (acides neutralisés, colorés, verre).",
  ],
  "questions": [
    "Pourquoi mesure-t-on le blanc en premier et que conclut-on s'il n'est pas nul ?",
    "Que signifie une absorbance > 1,0 et comment y remédier ?",
    "Votre droite passe-t-elle par l'origine ? Si non, quelle en est la cause probable ?",
    "Comment reconduire le facteur de dilution si l'inconnu a été dilué au 1/10 ?",
    "Pourquoi neutraliser les acides avant rejet, et dans quelle hotte le faire ?",
    "Quelle est l'incertitude sur la concentration si la pipette a 1 % d'erreur à chaque étape ?",
  ],
  "organisation": ("La hotte (ressource limitée) est partagée par 2 binômes qui y préparent la gamme "
                   "tandis que les 3 autres binômes calculent et préparent leurs tubes à la paillasse. "
                   "Le spectrophotomètre est utilisé en rotation (passage de 2 binômes toutes les 10 "
                   "min, encadré). La droite d'étalonnage est tracée individuellement, puis les "
                   "pentes comparées en séance plénière pour discuter de la fidélité inter-opérateurs. "
                   "La gestion des déchets est évaluée à la fin par l'enseignant (tri, neutralisation)."),
 },
]

GRILLE_TP = [
 ("Préparation et connaissance du protocole (interrogation orale d'entrée)", "3 points"),
 ("Respect des consignes de sécurité (EPI, hotte, gestion des déchets)", "3 points"),
 ("Maîtrise gestuelle : pesée, pipetage, complément au trait, dilution", "3 points"),
 ("Cahier de laboratoire : traçabilité, lots, numéros de série, notation en temps réel", "2 points"),
 ("Qualité des données brutes : calculs de concentration, facteurs, conformité verrerie", "4 points"),
 ("Traitement des données : droite d'étalonnage, R², concentration inconnue, unités", "3 points"),
 ("Compte rendu : structure IMRaD, figures légendées, discussion critique", "2 points"),
 ("Total", "20 points"),
]

# =============================================================================
# BIBLIOGRAPHIE — APA 7
# =============================================================================
BIBLIO = [
 "Harris, D. C., & Lucy, C. A. (2020). Quantitative chemical analysis (10ᵉ éd.). W. H. Freeman.",

 "Skoog, D. A., West, D. M., Holler, F. J., & Crouch, S. R. (2019). Fundamentals of analytical "
 "chemistry (10ᵉ éd.). Cengage Learning.",

 "Kellner, R., Mermet, J.-M., Otto, M., & Widmer, H. M. (Éds.). (2004). Analytical chemistry: A "
 "modern approach to analytical science (2ᵉ éd.). Wiley-VCH.",

 "INRS. (2023). Femmes et hommes, risques au travail — guide de sécurité en laboratoire. INRS.",

 "Agence nationale de sécurité du médicament et des produits de santé. (2018). Bonnes pratiques de "
 "laboratoire — guide de sécurité en laboratoire de biologie. ANSM.",

 "Organisation internationale de normalisation. (2017). ISO/IEC 17025:2017 — Exigences générales "
 "concernant la compétence des laboratoires d'essais et d'étalonnages. ISO.",

 "Organisation internationale de normalisation. (2019). ISO 15189:2012 — Laboratoires d'analyses de "
 "biologie médicale (exigences de qualité). ISO.",

 "Union européenne. (2008). Règlement (CE) n° 1272/2008 (CLP) relatif à la classification, à "
 "l'étiquetage et à l'emballage des substances et des mélanges.",

 "Walker, J. M. (Éd.). (2018). Principles and techniques of biochemistry and molecular biology "
 "(8ᵉ éd.). Cambridge University Press.",

 "Becker, J. S. (2007). Inorganic mass spectrometry: Principles and applications. Wiley.",

 "Burtis, C. A., & Bruns, D. E. (Éds.). (2014). Tietz fundamentals of clinical chemistry and "
 "molecular diagnostics (7ᵉ éd.). Elsevier Saunders.",

 "Centre national de recherche scientifique. (2021). Hygiène et sécurité en laboratoire de chimie. "
 "CNRS – éditions.",
]

GLOSSAIRE = [
 ("CLP", "Règlement Classification, Labelling, Packaging : pictogrammes et mentions de danger obligatoires."),
 ("FDS", "Fiche de données de sécurité (16 sections) : dangers, premiers secours, stockage, toxicité."),
 ("EPI", "Équipement de protection individuelle (blouse, gants, lunettes, protection respiratoire)."),
 ("PUI", "Plan d'urgence interne : emplacement extincteurs, lave-œil, issues, numéros d'urgence."),
 ("Justesse", "Écart de la mesure à la valeur de référence (absence de biais)."),
 ("Fidélité", "Dispersion des mesures répétées (répétabilité, reproductibilité)."),
 ("Exactitude", "Réunion de la justesse et de la fidélité."),
 ("Incertitude élargie U", "U = k·u_c (k=2 ≈ 95 %) : encadre la valeur vraie d'une mesure."),
 ("Classe A", "Verrerie calibrée individuellement, tolérance réduite, obligatoire en quantitatif."),
 ("Molarité C", "Concentration molaire n/V (mol/L), dépendante de la température."),
 ("Molalité m", "n/m_solvant (mol/kg), indépendante de la température."),
 ("Normalité N", "Équivalents par litre, N = z·C (titrages acido-basiques, redox)."),
 ("% m/v", "g de soluté pour 100 mL de solution ; très usité en biologie (ex. 0,9 % NaCl)."),
 ("Dilution au 1/10", "1 volume de stock + 9 volumes de solvant, complété à 10 volumes (F = 10)."),
 ("Facteur de dilution F", "F = V2/V1 = C1/C2 ; série = produit des facteurs d'étage."),
 ("Loi de Beer-Lambert", "A = ε·l·c : absorbance proportionnelle à la concentration (domaine linéaire)."),
 ("CRM", "Certified Reference Material : étalon de référence certifié pour valider la justesse."),
 ("BPL", "Bonnes pratiques de laboratoire (ISO/IEC 17025) : fiabilité et traçabilité."),
]
