#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 3 — SPECTROPHOTOMETRIE MOLECULAIRE  (L3 Techniques de laboratoire)
 Script 0/4 : REFERENTIEL DE CONTENU (source unique de verite)
-----------------------------------------------------------------------------
 Ce module ne produit aucun fichier : il expose les structures de donnees
 (cours, TD, TP, QCM, bibliographie) consommees par :
      docx_module3.py   — polycopie Cours + TD + TP
      pptx_module3.py   — diaporama de projection
      html_module3.py   — version web interactive
      audit_module3.py  — audit oral transcrit en texte
=============================================================================
"""
from __future__ import annotations

# =============================================================================
# METADONNEES
# =============================================================================
META = {
    "etablissement": "Université — Faculté des Sciences de la Nature et de la Vie",
    "parcours": "Licence 3 — Techniques de laboratoire en Biochimie-Génétique",
    "module": "MODULE 3 — SPECTROPHOTOMÉTRIE MOLÉCULAIRE",
    "volume": "Volume horaire : 30 h (12 h CM · 9 h TD · 9 h TP) — 3 crédits ECTS",
    "semestre": "Semestre 5 — Unité d'enseignement fondamentale UEF 3.1",
    "prerequis": ("Module 1 (Sécurité, métrologie, solutions et dilutions) ; Module 2 (Centrifugation, "
                  "fractionnement cellulaire) ; notions de chimie des solutions, de structure des "
                  "protéines et des acides nucléiques."),
    "objectifs": [
        "Énoncer les fondements physiques de l'absorption moléculaire UV-visible et relier une transition "
        "électronique à un chromophore biologique identifié.",
        "Appliquer rigoureusement la loi de Beer-Lambert, justifier le domaine de validité 0,2 < A < 0,8 et "
        "identifier les causes de déviation (chimiques, instrumentales, physiques).",
        "Décrire l'architecture d'un spectrophotomètre mono- et double faisceau et diagnostiquer une panne "
        "ou une dérive à partir d'un contrôle qualité.",
        "Doser des acides nucléiques par A₂₆₀ et interpréter les ratios A₂₆₀/A₂₈₀ et A₂₆₀/A₂₃₀ en termes de "
        "contaminants et de conséquences en aval (PCR, séquençage).",
        "Choisir et mettre en œuvre une méthode de dosage protéique (A₂₈₀, Bradford, Lowry, BCA) adaptée à la "
        "matrice, et en discuter les biais.",
        "Expliquer la fluorescence moléculaire (diagramme de Jablonski, décalage de Stokes, rendement quantique) "
        "et sélectionner un fluorophore.",
        "Exploiter le FRET pour mesurer une proximité moléculaire inférieure à 10 nm et documenter une "
        "interaction protéine-protéine.",
        "Interpréter un spectre de dichroïsme circulaire (α-hélice, feuillet β, pelote) et déterminer un Tm.",
        "Extraire kon, koff et KD d'un sensorgramme SPR et critiquer la qualité de l'ajustement.",
        "Construire un raisonnement analytique documenté : de l'analyte à la technique, de la mesure brute au "
        "résultat assorti de son incertitude.",
    ],
    "competences": [
        "C1 — Mettre en œuvre une chaîne de mesure spectrale et en vérifier la conformité métrologique.",
        "C2 — Traiter des données quantitatives (régression, résidus, LD/LQ, incertitude type).",
        "C3 — Documenter un protocole selon les bonnes pratiques de laboratoire (BPL) et la traçabilité.",
        "C4 — Argumenter un choix méthodologique et en discuter les limites de manière critique.",
    ],
    "evaluation": ("Contrôle continu TD 20 % · Comptes rendus de TP 30 % · Examen terminal écrit 2 h 50 % "
                   "(1 exercice de calcul, 1 question de synthèse, 20 QCM)."),
}

# =============================================================================
# PROGRESSION HORAIRE
# =============================================================================
PROGRESSION = [
    ("Séance 1 (CM, 3 h)", "Fondements : lumière, transitions électroniques, loi de Beer-Lambert, appareillage",
     "Chap. 1 et 2"),
    ("Séance 2 (CM, 3 h)", "Dosages UV : acides nucléiques et protéines, étalonnage, validation", "Chap. 3 et 4"),
    ("Séance 3 (CM, 3 h)", "Spectrofluorimétrie et FRET", "Chap. 5 et 6"),
    ("Séance 4 (CM, 3 h)", "Dichroïsme circulaire, SPR, choix méthodologique et perspectives", "Chap. 7 à 9"),
    ("Séances TD 1–3 (9 h)", "Questions de synthèse, exercices de calcul, QCM commentés", "TD intégral"),
    ("TP 1 (3 h)", "Loi de Beer-Lambert, validation instrumentale et dosage protéique par Bradford", "TP 1"),
    ("TP 2 (3 h)", "Quantification et contrôle qualité d'un extrait d'ADN génomique", "TP 2"),
    ("TP 3 (3 h)", "Spectrofluorimétrie : titration SYBR Green I et introduction au FRET", "TP 3"),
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
(1, "Définition, principes physiques et grandeurs fondamentales", [
 ("h3", "1.1 Définition et positionnement de la méthode"),
 ("p", "La spectrophotométrie moléculaire regroupe l'ensemble des méthodes analytiques fondées sur la mesure "
       "de l'interaction entre un rayonnement électromagnétique du domaine ultraviolet-visible (190–800 nm) et "
       "les molécules d'un échantillon. Contrairement à la spectrométrie atomique (SAA, ICP-OES, ICP-MS) qui "
       "sonde des atomes isolés et fournit des raies fines, la spectrophotométrie moléculaire opère sur des "
       "édifices polyatomiques en solution : les transitions électroniques y sont couplées à un continuum de "
       "sous-niveaux vibrationnels et rotationnels, ce qui produit des bandes larges de 20 à 80 nm de largeur "
       "à mi-hauteur. Cette caractéristique fonde à la fois la simplicité de la technique et sa faible "
       "sélectivité intrinsèque."),
 ("p", "En biochimie-génétique, la spectrophotométrie est l'outil de première intention : elle est non "
       "destructive à faible volume, rapide (quelques secondes par mesure), peu coûteuse et compatible avec "
       "une automatisation en microplaques. Elle intervient à trois niveaux : la quantification (dosage d'ADN, "
       "d'ARN, de protéines, de métabolites), le suivi cinétique (activités enzymatiques, croissance "
       "bactérienne par DO₆₀₀, dénaturation thermique) et la caractérisation structurale (dichroïsme circulaire, "
       "fluorescence intrinsèque)."),
 ("h3", "1.2 Nature du rayonnement et énergie des photons"),
 ("p", "Un photon transporte une énergie quantifiée reliée à la longueur d'onde par la relation de "
       "Planck-Einstein. Cette énergie doit correspondre exactement à l'écart entre deux niveaux électroniques "
       "de la molécule pour qu'une absorption ait lieu : c'est la condition de résonance."),
 ("eq", "E = h·ν = h·c/λ     avec  h = 6,626 070 15 × 10⁻³⁴ J·s  et  c = 2,997 924 58 × 10⁸ m·s⁻¹"),
 ("p", "Pour une mole de photons (einstein), on multiplie par le nombre d'Avogadro N_A = 6,022 140 76 × 10²³ "
       "mol⁻¹. À 260 nm, l'énergie molaire vaut :"),
 ("eq", "E = N_A·h·c/λ = (6,022×10²³ × 6,626×10⁻³⁴ × 2,998×10⁸) / (260×10⁻⁹) ≈ 4,60 × 10⁵ J·mol⁻¹ = 460 kJ·mol⁻¹"),
 ("p", "Cette valeur est du même ordre que l'énergie d'une liaison covalente C–C (348 kJ·mol⁻¹), ce qui "
       "explique le pouvoir mutagène de l'UV-C et impose de limiter le temps d'exposition des échantillons "
       "biologiques sous faisceau."),
 ("cle", "Depuis la révision du Système international du 20 mai 2019, h, c et N_A sont des constantes "
         "définies avec une valeur exacte : aucune incertitude n'est associée à ces grandeurs. Les seules "
         "incertitudes d'un calcul spectrophotométrique proviennent donc de la mesure (A, ℓ) et du "
         "coefficient d'absorption molaire ε."),
 ("h3", "1.3 Transmittance, absorbance et grandeurs dérivées"),
 ("p", "Lorsqu'un faisceau d'intensité I₀ traverse une solution, une fraction est absorbée, une fraction est "
       "diffusée et une fraction est transmise avec l'intensité I. On définit :"),
 ("eq", "T = I/I₀   (transmittance, sans dimension, 0 ≤ T ≤ 1)\n"
        "%T = 100 × T   (transmittance pour cent)\n"
        "A = −log₁₀ T = log₁₀ (I₀/I)   (absorbance ou densité optique, DO)"),
 ("p", "L'absorbance est une grandeur additive pour des espèces indépendantes : c'est la propriété "
       "fondamentale qui autorise l'analyse multicomposants et la soustraction du blanc."),
 ("eq", "A_totale(λ) = Σᵢ εᵢ(λ)·ℓ·cᵢ"),
 ("tab", ("Tableau 1.1 — Correspondance transmittance / absorbance et lecture analytique",
   ["%T", "A", "Lumière absorbée", "Interprétation analytique"],
   [["100 %", "0,000", "0 %", "Blanc parfait / solvant seul"],
    ["79,4 %", "0,100", "20,6 %", "Signal faible : erreur relative élevée"],
    ["63,1 %", "0,200", "36,9 %", "Borne inférieure du domaine recommandé"],
    ["36,8 %", "0,434", "63,2 %", "Optimum photométrique théorique"],
    ["15,8 %", "0,800", "84,2 %", "Borne supérieure du domaine recommandé"],
    ["10,0 %", "1,000", "90,0 %", "Dilution conseillée"],
    ["1,0 %", "2,000", "99,0 %", "Lumière parasite dominante : mesure non fiable"],
    ["0,1 %", "3,000", "99,9 %", "Hors capacité de la majorité des appareils"]])),
 ("h3", "1.4 Chromophores, auxochromes et effets de milieu"),
 ("p", "Un chromophore est un groupement fonctionnel insaturé responsable de l'absorption : C=C, C=O, N=N, "
       "NO₂, cycles aromatiques. Un auxochrome (–OH, –NH₂, –SH, halogènes) ne produit pas d'absorption propre "
       "dans l'UV proche mais, par effet mésomère donneur, il déplace et exalte la bande du chromophore "
       "auquel il est conjugué."),
 ("puces", [
   "Effet bathochrome : déplacement vers les grandes longueurs d'onde (« vers le rouge »), typiquement induit "
   "par l'extension de la conjugaison ou par un solvant polaire sur une transition π→π*.",
   "Effet hypsochrome : déplacement vers les courtes longueurs d'onde, observé sur les transitions n→π* dans "
   "les solvants protiques (stabilisation du doublet non liant par liaison hydrogène).",
   "Effet hyperchrome : augmentation de ε ; l'exemple biologique majeur est l'hyperchromicité de l'ADN, "
   "dont A₂₆₀ croît de 30 à 40 % lors de la fusion des deux brins.",
   "Effet hypochrome : diminution de ε ; dans l'ADN natif, l'empilement (stacking) des bases couple les "
   "dipôles de transition et abaisse l'absorbance de l'édifice par rapport à la somme des bases libres.",
 ]),
 ("attention", "L'hypochromicité de l'ADN natif est une source d'erreur systématique : un dosage A₂₆₀ réalisé "
               "sur un échantillon partiellement dénaturé surestime la concentration de 20 à 40 %. Pour un "
               "dosage comparatif rigoureux, tous les échantillons doivent être dans le même état "
               "conformationnel et à la même température."),
 ("fig", "fig01_spectre_em"),
 ("h3", "1.5 Vocabulaire normalisé et unités SI"),
 ("tab", ("Tableau 1.2 — Grandeurs, symboles et unités du module",
   ["Grandeur", "Symbole", "Unité SI (usage courant)", "Remarque"],
   [["Longueur d'onde", "λ", "m (nm)", "1 nm = 10⁻⁹ m"],
    ["Nombre d'onde", "ν̄ = 1/λ", "m⁻¹ (cm⁻¹)", "proportionnel à l'énergie"],
    ["Transmittance", "T", "sans dimension", "0 ≤ T ≤ 1"],
    ["Absorbance", "A", "sans dimension", "notée aussi DO"],
    ["Trajet optique", "ℓ", "m (cm)", "cuve standard : 1,000 cm"],
    ["Concentration molaire", "c", "mol·m⁻³ (mol·L⁻¹)", "1 mol·L⁻¹ = 10³ mol·m⁻³"],
    ["Coefficient d'absorption molaire", "ε", "m²·mol⁻¹ (L·mol⁻¹·cm⁻¹)", "1 L·mol⁻¹·cm⁻¹ = 0,1 m²·mol⁻¹"],
    ["Absorbance spécifique", "A¹%₁cm ou E¹%", "(g/100 mL)⁻¹·cm⁻¹", "usuelle pour les protéines"],
    ["Rendement quantique", "Φ_F", "sans dimension", "0 ≤ Φ_F ≤ 1"],
    ["Durée de vie de fluorescence", "τ", "s (ns)", "1 ns = 10⁻⁹ s"],
    ["Réponse SPR", "R", "RU (resonance unit)", "1 RU ≈ 1 pg·mm⁻²"]])),
 ("retenir", "La spectrophotométrie moléculaire mesure une atténuation lumineuse convertie en absorbance, "
             "grandeur additive et proportionnelle à la concentration. Trois grandeurs suffisent à "
             "l'exploitation quantitative : A (mesurée), ℓ (connue) et ε (tabulée ou déterminée par "
             "étalonnage)."),
]),

# ---------------------------------------------------------------- CHAPITRE 2
(2, "Loi de Beer-Lambert : énoncé, démonstration, validité et déviations", [
 ("h3", "2.1 Énoncé et démonstration différentielle"),
 ("p", "Considérons une tranche d'épaisseur infinitésimale dx d'une solution homogène contenant N "
       "particules absorbantes par unité de volume, chacune présentant une section efficace de capture σ. "
       "La perte d'intensité dI sur cette tranche est proportionnelle à l'intensité incidente, au nombre de "
       "particules rencontrées et donc à l'épaisseur :"),
 ("eq", "dI = −σ·N·I·dx     ⟹     ∫(dI/I) = −σ·N ∫dx     ⟹     ln(I/I₀) = −σ·N·ℓ"),
 ("p", "En passant en logarithme décimal et en exprimant N à partir de la concentration molaire "
       "(N = N_A·c), on obtient la forme opérationnelle :"),
 ("eq", "A = log₁₀(I₀/I) = (σ·N_A/2,303)·ℓ·c = ε·ℓ·c"),
 ("p", "Le coefficient d'absorption molaire ε (L·mol⁻¹·cm⁻¹) est donc directement proportionnel à la "
       "section efficace moléculaire : c'est une propriété intrinsèque de l'espèce, dépendante de λ, du "
       "solvant, du pH et de la température, mais indépendante de la concentration."),
 ("cle", "Loi de Beer-Lambert : A = ε · ℓ · c. Trois conditions de validité sont indissociables : "
         "(i) rayonnement monochromatique ; (ii) milieu homogène, non diffusant, sans interaction "
         "soluté-soluté ; (iii) absorbance mesurée dans le domaine de linéarité du détecteur."),
 ("h3", "2.2 Le domaine de validité 0,2 < A < 0,8 : justification métrologique"),
 ("p", "La borne inférieure et la borne supérieure ne relèvent pas d'une convention arbitraire mais d'une "
       "analyse de propagation d'incertitude. En différenciant A = −log₁₀T par rapport à T :"),
 ("eq", "dA = −(1/2,303)·dT/T     et     Δc/c = ΔA/A = 0,4343·ΔT/(T·A)"),
 ("p", "En posant T = 10⁻ᴬ et en dérivant l'expression de l'erreur relative par rapport à A, on montre que "
       "le minimum est atteint pour A = 1/ln(10) = 0,4343, soit T = 36,8 %. Autour de cet optimum, l'erreur "
       "relative reste inférieure à environ 1,5 fois sa valeur minimale tant que A appartient à "
       "l'intervalle [0,2 ; 0,8] : c'est la définition opérationnelle de la plage de travail."),
 ("tab", ("Tableau 2.1 — Erreur relative sur la concentration pour ΔT = 0,5 % (appareil de paillasse)",
   ["A", "T (%)", "Δc/c (%)", "Verdict"],
   [["0,050", "89,1", "4,88", "inacceptable : concentrer l'échantillon"],
    ["0,100", "79,4", "2,74", "médiocre"],
    ["0,200", "63,1", "1,72", "acceptable — borne basse"],
    ["0,434", "36,8", "1,15", "optimum photométrique"],
    ["0,600", "25,1", "1,20", "excellent"],
    ["0,800", "15,8", "1,37", "acceptable — borne haute"],
    ["1,000", "10,0", "1,63", "dégradé"],
    ["1,500", "3,16", "3,05", "mauvais : diluer"],
    ["2,000", "1,00", "6,51", "non exploitable"]])),
 ("attention", "Au-delà de A = 1,5, la lumière parasite (stray light : ordres de diffraction supérieurs, "
               "réflexions internes, lumière diffusée par les optiques) devient comparable au flux transmis. "
               "Une lumière parasite de seulement 0,1 % plafonne mécaniquement l'absorbance mesurable à "
               "A = 3,0 et introduit une déviation négative dès A ≈ 1,5."),
 ("h3", "2.3 Typologie des déviations"),
 ("p", "On distingue trois familles de causes, qu'il faut savoir diagnostiquer sur une droite d'étalonnage "
       "qui se courbe."),
 ("num", [
   "Déviations chimiques (réelles) : à concentration élevée, les solutés interagissent (dimérisation, "
   "agrégation, effet de force ionique modifiant ε). Les équilibres acido-basiques ou de complexation "
   "déplacent l'espèce absorbante : le dichromate/chromate en est l'exemple canonique. Remède : tamponner, "
   "diluer, travailler à force ionique constante.",
   "Déviations instrumentales : la lumière polychromatique est la cause principale. Si la bande passante "
   "spectrale (SBW) n'est pas négligeable devant la largeur naturelle de la bande d'absorption, la loi "
   "s'applique à une moyenne de ε et la réponse se courbe vers le bas. Règle pratique : SBW ≤ 1/10 de la "
   "largeur à mi-hauteur du pic. S'y ajoutent la lumière parasite et la non-linéarité du détecteur.",
   "Déviations physiques : diffusion par des particules en suspension (loi de Rayleigh en λ⁻⁴), turbidité, "
   "bulles d'air, fluorescence de l'échantillon réémise vers le détecteur. Remède : centrifugation ou "
   "filtration 0,22 µm, dégazage, correction de ligne de base par mesure à 320 ou 340 nm.",
 ]),
 ("eq", "Correction de turbidité :  A_corrigée(λ) = A_mesurée(λ) − A(320 nm)   (approximation valable si la "
        "diffusion varie peu sur l'intervalle considéré)"),
 ("fig", "fig03_beer_lambert"),
 ("h3", "2.4 Mesures multicomposants"),
 ("p", "L'additivité des absorbances permet de résoudre un mélange de n espèces absorbantes par la mesure à "
       "n longueurs d'onde, à condition que les spectres soient suffisamment distincts (déterminant de la "
       "matrice des ε non voisin de zéro). Pour deux espèces X et Y :"),
 ("eq", "A(λ₁) = ε_X(λ₁)·ℓ·c_X + ε_Y(λ₁)·ℓ·c_Y\n"
        "A(λ₂) = ε_X(λ₂)·ℓ·c_X + ε_Y(λ₂)·ℓ·c_Y"),
 ("p", "Ce système linéaire 2×2 se résout par la méthode de Cramer. Application classique : la correction de "
       "Warburg-Christian, qui estime la concentration protéique en présence d'acides nucléiques."),
 ("eq", "[Protéine] (mg/mL) = 1,55 × A₂₈₀ − 0,76 × A₂₆₀"),
 ("retenir", "A = ε·ℓ·c n'est valable que dans un domaine restreint. Le réflexe professionnel consiste à "
             "ramener toute mesure dans l'intervalle 0,2–0,8 par dilution ou par changement de trajet "
             "optique, puis à vérifier la linéarité par une droite d'étalonnage à cinq points minimum "
             "encadrant l'inconnu."),
]),

# ---------------------------------------------------------------- CHAPITRE 3
(3, "Architecture instrumentale du spectrophotomètre", [
 ("h3", "3.1 Chaîne de mesure"),
 ("p", "Tout spectrophotomètre UV-visible articule cinq blocs fonctionnels : une source polychromatique, un "
       "système dispersif sélectionnant une bande étroite, un compartiment échantillon, un détecteur "
       "photoélectrique et une chaîne d'acquisition. La compréhension de chaque bloc conditionne le "
       "diagnostic des anomalies analytiques."),
 ("fig", "fig02_architecture"),
 ("h3", "3.2 Sources lumineuses"),
 ("tab", ("Tableau 3.1 — Sources usuelles et domaines d'emploi",
   ["Source", "Domaine spectral", "Durée de vie", "Caractéristiques"],
   [["Lampe à deutérium D₂", "190–400 nm", "≈ 1 000 h", "spectre continu par émission moléculaire ; "
     "fenêtre en silice fondue ; commutation vers 330–350 nm"],
    ["Lampe halogène au tungstène", "330–1 100 nm", "≈ 2 000 h", "corps noir à ≈ 3 000 K ; cycle halogène "
     "régénérant le filament"],
    ["Lampe xénon à arc pulsé", "190–1 100 nm", "> 10⁹ éclairs", "très forte intensité ; source unique ; "
     "usage en spectrofluorimétrie"],
    ["Diode électroluminescente (LED)", "raie étroite", "> 50 000 h", "photomètres dédiés, lecteurs de "
     "microplaques, appareils de terrain"],
    ["Laser (He-Ne, diode)", "monochromatique", "variable", "SPR, diffusion dynamique de la lumière, "
     "cytométrie"]])),
 ("h3", "3.3 Monochromateur et résolution spectrale"),
 ("p", "Le monochromateur, généralement de type Czerny-Turner, associe une fente d'entrée, un miroir de "
       "collimation, un réseau holographique gravé (1 200 à 2 400 traits par millimètre), un miroir de "
       "focalisation et une fente de sortie. La relation fondamentale du réseau relie l'angle de diffraction "
       "à la longueur d'onde :"),
 ("eq", "m·λ = d·(sin i + sin θ)     avec m l'ordre de diffraction et d le pas du réseau"),
 ("p", "La bande passante spectrale (SBW) est proportionnelle à la largeur de la fente et à la dispersion "
       "linéaire réciproque de l'instrument. Un appareil de paillasse offre une SBW fixe de 2 nm ; un "
       "appareil de recherche propose 0,1 à 5 nm réglables. Diminuer la SBW améliore la résolution mais "
       "réduit le flux : le rapport signal/bruit se dégrade."),
 ("attention", "Un filtre passe-haut (cut-off) est indispensable au-delà de 350 nm pour éliminer le second "
               "ordre de diffraction : sans lui, la lumière de 300 nm (ordre 2) contamine la mesure "
               "effectuée à 600 nm et crée une lumière parasite structurée."),
 ("h3", "3.4 Compartiment échantillon : le choix de la cuve"),
 ("tab", ("Tableau 3.2 — Cuves : matériaux, domaines de transparence et usages",
   ["Matériau", "Transparence", "Volume usuel", "Coût / usage"],
   [["Quartz Suprasil (silice)", "190–2 500 nm", "50 µL – 3,5 mL", "élevé ; obligatoire en UV ; réutilisable"],
    ["Verre optique", "340–2 500 nm", "1–3,5 mL", "modéré ; visible uniquement"],
    ["Polystyrène (PS)", "340–800 nm", "1,5–3 mL", "faible ; jetable ; visible (Bradford, BCA)"],
    ["PMMA (acrylique)", "285–800 nm", "1,5–3 mL", "faible ; jetable ; utilisable vers 300 nm"],
    ["Microcuve quartz masquée", "190–2 500 nm", "5–70 µL", "très élevé ; échantillons précieux"],
    ["Microplaque 96 puits (PS)", "340–800 nm", "100–300 µL", "haut débit ; ℓ variable selon le volume"],
    ["Microplaque UV-Star®", "220–800 nm", "100–300 µL", "dosage UV en plaque"]])),
 ("p", "En microplaque, le trajet optique n'est pas fixé par la géométrie de la cuve mais par la hauteur de "
       "liquide : ℓ (cm) = V (µL) / S (mm²) × 0,1 pour un puits à fond plat. Pour un puits standard de "
       "surface 0,32 cm² rempli de 200 µL, ℓ ≈ 0,62 cm. Les lecteurs modernes corrigent automatiquement "
       "cette valeur à 1 cm (fonction « pathlength correction ») en exploitant les bandes de l'eau à "
       "977 et 900 nm."),
 ("h3", "3.5 Détecteurs"),
 ("puces", [
   "Photodiode au silicium : linéaire, robuste, peu coûteuse, gamme 190–1 100 nm ; sensibilité modérée.",
   "Photomultiplicateur (PMT) : gain 10⁶, indispensable en fluorimétrie et pour les faibles flux ; "
   "sensible à la fatigue et au bruit d'obscurité.",
   "Barrette de photodiodes (PDA) : 512 à 1 024 éléments, acquisition simultanée de tout le spectre en "
   "moins d'une seconde ; architecture inversée (échantillon avant le polychromateur).",
   "Capteur CCD/CMOS refroidi : très bas bruit, imagerie spectrale, lecture SPR par imagerie.",
 ]),
 ("h3", "3.6 Contrôle qualité et maintenance métrologique"),
 ("tab", ("Tableau 3.3 — Plan de vérification périodique d'un spectrophotomètre",
   ["Paramètre vérifié", "Étalon / méthode", "Critère d'acceptation", "Périodicité"],
   [["Exactitude en longueur d'onde", "Filtre holmium (241,5 / 287,2 / 361,3 / 536,4 nm) ou raies D₂ "
     "(486,0 / 656,1 nm)", "± 1 nm (± 0,5 nm en recherche)", "trimestrielle"],
    ["Exactitude photométrique", "K₂Cr₂O₇ 60 mg/L dans H₂SO₄ 0,005 M (A₂₅₇ = 0,865)", "± 1 %", "trimestrielle"],
    ["Lumière parasite", "NaNO₂ 50 g/L à 340 nm ; KCl 12 g/L à 200 nm", "A > 2,0", "semestrielle"],
    ["Bruit et dérive de ligne de base", "Balayage à blanc 200–800 nm", "bruit < 0,001 A ; dérive "
     "< 0,001 A/h", "mensuelle"],
    ["Résolution spectrale", "Toluène dans l'hexane, rapport A₂₆₉/A₂₆₆", "> 1,5 (SBW 2 nm)", "annuelle"],
    ["Propreté et appariement des cuves", "Eau ultrapure, mesure croisée", "Δ A < 0,005", "à chaque série"]])),
 ("protocole", "Séquence de mise en route standard : (1) allumer et laisser stabiliser 15 à 20 min "
               "(30 min pour la lampe D₂) ; (2) sélectionner λ et la bande passante ; (3) faire l'autozéro "
               "sur le blanc contenant strictement la même matrice que l'échantillon ; (4) rincer la cuve "
               "trois fois avec la solution à mesurer ; (5) essuyer les faces optiques avec un papier non "
               "pelucheux, vérifier l'absence de bulles ; (6) orienter la cuve toujours dans le même sens "
               "(repère gravé) ; (7) mesurer en triplicat et éliminer la première lecture."),
 ("retenir", "Un résultat spectrophotométrique n'a de valeur que si l'instrument est qualifié : longueur "
             "d'onde exacte, photométrie exacte, lumière parasite maîtrisée, cuves propres et appariées. "
             "Toute anomalie analytique doit d'abord être recherchée dans la chaîne instrumentale avant "
             "d'être attribuée à l'échantillon."),
]),

# ---------------------------------------------------------------- CHAPITRE 4
(4, "Dosage des acides nucléiques : A₂₆₀ et ratios de pureté", [
 ("h3", "4.1 Origine du maximum d'absorption à 260 nm"),
 ("p", "Les bases puriques (adénine, guanine) et pyrimidiques (cytosine, thymine, uracile) sont des "
       "hétérocycles aromatiques dont les transitions π→π* culminent entre 253 et 271 nm. La somme pondérée "
       "de ces contributions place le maximum de l'ADN et de l'ARN à 260 nm. Ni le squelette "
       "phosphodiester, ni le désoxyribose n'absorbent au-delà de 230 nm."),
 ("tab", ("Tableau 4.1 — Coefficients d'absorption molaire des nucléotides (pH 7,0, 25 °C)",
   ["Nucléotide", "λ_max (nm)", "ε_max (L·mol⁻¹·cm⁻¹)", "ε₂₆₀ (L·mol⁻¹·cm⁻¹)"],
   [["dAMP (adénine)", "259", "15 400", "15 400"],
    ["dGMP (guanine)", "253", "13 700", "11 500"],
    ["dCMP (cytosine)", "271", "9 100", "7 400"],
    ["dTMP (thymine)", "267", "9 600", "8 700"],
    ["UMP (uracile)", "262", "10 100", "9 900"]])),
 ("h3", "4.2 Facteurs de conversion et formule de dosage"),
 ("p", "Pour un mélange complexe comme un ADN génomique, on n'utilise pas ε mais un facteur de conversion "
       "empirique établi pour une absorbance unitaire sur un trajet de 1 cm."),
 ("eq", "C (µg/mL) = A₂₆₀ × F × d\n"
        "  F = 50 pour l'ADN double brin\n"
        "  F = 33 pour l'ADN simple brin et les oligonucléotides\n"
        "  F = 40 pour l'ARN\n"
        "  d = facteur de dilution"),
 ("p", "Pour un oligonucléotide de séquence connue, on préfère le calcul exact de ε par la méthode du "
       "plus proche voisin (nearest-neighbour), qui tient compte de l'hypochromicité due à l'empilement des "
       "bases et fournit une exactitude bien supérieure au facteur 33."),
 ("h3", "4.3 Ratios de pureté : diagnostic des contaminants"),
 ("fig", "fig05_adn"),
 ("tab", ("Tableau 4.2 — Interprétation des ratios spectraux et conséquences en aval",
   ["Observation", "Cause probable", "Conséquence expérimentale", "Action corrective"],
   [["A₂₆₀/A₂₈₀ = 1,8 ± 0,05", "ADN pur", "aucune", "poursuivre"],
    ["A₂₆₀/A₂₈₀ = 2,0 ± 0,05", "ARN pur", "aucune", "poursuivre"],
    ["A₂₆₀/A₂₈₀ < 1,7", "protéines résiduelles, phénol", "inhibition de la PCR et des enzymes de "
     "restriction", "extraction phénol-chloroforme, protéinase K, colonne"],
    ["A₂₆₀/A₂₈₀ > 2,1", "ARN dans l'ADN, dégradation en nucléotides libres", "surestimation de la "
     "concentration", "traitement RNase A puis purification"],
    ["A₂₆₀/A₂₃₀ = 2,0–2,2", "absence de sels et de solvants", "aucune", "poursuivre"],
    ["A₂₆₀/A₂₃₀ < 1,8", "guanidine, EDTA, glucides, phénol, TRIzol®", "inhibition des ligases et "
     "polymérases, biais de séquençage", "précipitation éthanolique, lavage éthanol 70 %"],
    ["A₃₂₀ > 0,02", "turbidité, particules, cuve sale", "surestimation globale de toutes les valeurs",
     "centrifugation 10 min à 12 000 g, filtration, soustraction de la ligne de base"]])),
 ("attention", "Les ratios sont des indicateurs de pureté, jamais des indicateurs de quantité ni "
               "d'intégrité. Un ADN totalement fragmenté peut afficher un ratio A₂₆₀/A₂₈₀ parfait de 1,80. "
               "L'intégrité se contrôle par électrophorèse ou par un système capillaire (RIN pour l'ARN, "
               "DIN pour l'ADN)."),
 ("h3", "4.4 Influence du pH et de la force ionique"),
 ("p", "Le ratio A₂₆₀/A₂₈₀ dépend fortement du pH du diluant : en eau ultrapure légèrement acide (pH 5,5), "
       "il peut chuter de 0,2 à 0,3 unité sans qu'aucune contamination ne soit en cause. La mesure doit "
       "impérativement être réalisée dans un tampon faiblement salin, typiquement TE 1× (Tris-HCl 10 mM, "
       "EDTA 1 mM, pH 8,0), le même tampon servant de blanc."),
 ("h3", "4.5 Limites de la méthode et alternatives fluorimétriques"),
 ("tab", ("Tableau 4.3 — Comparaison des méthodes de quantification des acides nucléiques",
   ["Critère", "UV A₂₆₀ (cuve/Nanodrop)", "Fluorimétrie (Qubit™, PicoGreen)", "qPCR"],
   [["Gamme", "2–15 000 ng/µL", "0,01–120 ng/µL", "10⁻⁵–10² ng/µL"],
    ["Volume d'échantillon", "1–2 µL (Nanodrop) ou 50 µL", "1–20 µL", "1–5 µL"],
    ["Spécificité", "faible : nucléotides libres inclus", "élevée : dsDNA, ssDNA ou ARN selon le kit",
     "très élevée : séquence cible"],
    ["Sensible aux contaminants", "oui (protéines, phénol, sels)", "peu", "oui (inhibiteurs)"],
    ["Information de pureté", "oui (ratios)", "non", "non"],
    ["Durée pour 10 échantillons", "≈ 5 min", "≈ 20 min", "≈ 90 min"],
    ["Coût par échantillon", "négligeable", "1–2 €", "2–5 €"]])),
 ("protocole", "Mode opératoire micro-volume (type Nanodrop) : (1) nettoyer les deux piédestaux avec de "
               "l'eau ultrapure puis un papier non pelucheux ; (2) réaliser le blanc avec 1,5 µL du tampon "
               "d'élution ; (3) déposer 1,5 µL d'échantillon homogénéisé, abaisser le bras ; (4) lire le "
               "spectre 220–350 nm ; (5) vérifier la forme du pic, la valeur de A₃₂₀ et les deux ratios ; "
               "(6) essuyer entre chaque échantillon ; (7) réaliser un duplicat sur un nouveau dépôt. "
               "Une différence supérieure à 5 % entre les deux dépôts signale un problème de tension de "
               "surface ou d'homogénéité."),
 ("retenir", "A₂₆₀ quantifie, les ratios A₂₆₀/A₂₈₀ et A₂₆₀/A₂₃₀ qualifient, A₃₂₀ contrôle. Une "
             "quantification destinée à un séquençage NGS ou à une librairie doit être confirmée par "
             "fluorimétrie, méthode spécifique de l'ADN double brin."),
]),

# ---------------------------------------------------------------- CHAPITRE 5
(5, "Dosage des protéines : A₂₈₀, Bradford, Lowry et BCA", [
 ("h3", "5.1 Absorption intrinsèque à 280 nm"),
 ("p", "L'absorption protéique à 280 nm provient essentiellement des chaînes latérales aromatiques du "
       "tryptophane (ε₂₈₀ = 5 500 L·mol⁻¹·cm⁻¹) et de la tyrosine (ε₂₈₀ = 1 490 L·mol⁻¹·cm⁻¹), avec une "
       "contribution mineure des ponts disulfure de la cystine (ε₂₈₀ = 125 L·mol⁻¹·cm⁻¹). La phénylalanine "
       "n'absorbe pratiquement plus à cette longueur d'onde. Le coefficient d'une protéine dénaturée dans "
       "6 M de chlorure de guanidinium se calcule par la relation d'Edelhoch, reprise par Pace :"),
 ("eq", "ε₂₈₀ = n_Trp × 5 500 + n_Tyr × 1 490 + n_Cystine × 125     (L·mol⁻¹·cm⁻¹)"),
 ("p", "Exemple : la sérumalbumine bovine (BSA, 66 430 g·mol⁻¹) contient 2 Trp, 20 Tyr et 17 ponts "
       "disulfure, d'où ε₂₈₀ = 2×5 500 + 20×1 490 + 17×125 = 43 824 L·mol⁻¹·cm⁻¹, soit une absorbance "
       "spécifique A¹%₁cm = 43 824 × 10 / 66 430 = 6,6."),
 ("attention", "Une protéine dépourvue de tryptophane et de tyrosine (certaines protéines structurales, "
               "collagènes, protéines riches en glycine) est invisible à 280 nm. Le dosage A₂₈₀ n'est donc "
               "pas universel et suppose la connaissance de la séquence."),
 ("h3", "5.2 Méthode de Bradford (1976)"),
 ("p", "Le bleu de Coomassie Brilliant Blue G-250, en milieu acide (acide phosphorique + méthanol), existe "
       "sous forme cationique rouge absorbant à 470 nm. Sa liaison non covalente aux résidus basiques "
       "(arginine principalement, lysine et histidine secondairement) et aux résidus aromatiques stabilise "
       "la forme anionique bleue dont le maximum se déplace à 595 nm. La réponse est donc gouvernée par la "
       "composition en arginine, d'où une forte variabilité inter-protéines."),
 ("tab", ("Tableau 5.1 — Paramètres opératoires du dosage de Bradford",
   ["Paramètre", "Format standard", "Format micro", "Format microplaque"],
   [["Volume d'échantillon", "100 µL", "800 µL", "10 µL"],
    ["Volume de réactif", "5,0 mL", "200 µL", "200 µL"],
    ["Gamme", "20–1 500 µg/mL", "1–25 µg/mL", "125–1 500 µg/mL"],
    ["Temps d'incubation", "5–60 min, 20 °C", "5–60 min", "5–10 min"],
    ["Longueur d'onde", "595 nm", "595 nm", "595 nm"],
    ["Étalon de référence", "BSA ou IgG", "BSA", "BSA"]])),
 ("puces", [
   "Avantages : rapidité (5 min), simplicité, faible coût, compatibilité avec les agents réducteurs "
   "(DTT, β-mercaptoéthanol) et avec l'EDTA.",
   "Inconvénients : forte dépendance à la composition en acides aminés (jusqu'à ±30 % d'écart entre BSA "
   "et IgG), incompatibilité avec les détergents (SDS dès 0,01 %), réponse non linéaire nécessitant un "
   "ajustement quadratique ou une restriction de gamme, coloration persistante des cuves en verre "
   "(utiliser des cuves jetables).",
 ]),
 ("h3", "5.3 Méthode de Lowry (1951)"),
 ("p", "Historiquement l'article scientifique le plus cité de tous les temps, la méthode de Lowry combine "
       "deux réactions. La réaction du biuret réduit d'abord Cu²⁺ en Cu⁺ au contact des liaisons peptidiques "
       "en milieu alcalin ; le réactif de Folin-Ciocalteu (acide phosphomolybdo-tungstique) est ensuite "
       "réduit par les résidus tyrosine, tryptophane et cystéine ainsi que par le complexe cuivre-peptide, "
       "produisant un bleu de molybdène intense lu à 750 nm (ou 660 nm pour les concentrations élevées)."),
 ("puces", [
   "Avantages : sensibilité 10 à 20 fois supérieure au biuret, gamme 10–1 000 µg/mL, réponse peu dépendante "
   "de la composition (±15 %).",
   "Inconvénients : protocole long (40 min) en deux étapes chronométrées, très nombreuses interférences "
   "(Tris, EDTA, sucres réducteurs, thiols, ammonium, détergents), coloration instable au-delà de 60 min, "
   "réponse non strictement linéaire.",
 ]),
 ("h3", "5.4 Méthode BCA (Smith, 1985)"),
 ("p", "L'acide bicinchoninique remplace le réactif de Folin. Le Cu⁺ généré par la réaction du biuret est "
       "chélaté par deux molécules de BCA pour former un complexe pourpre très stable, dont l'absorbance à "
       "562 nm est proportionnelle à la quantité de protéine. La réaction est menée 30 min à 37 °C "
       "(protocole standard) ou 2 h à 37 °C (protocole micro à haute sensibilité)."),
 ("puces", [
   "Avantages : compatibilité remarquable avec les détergents (SDS jusqu'à 5 %, Triton X-100, NP-40), "
   "l'urée 6 M et le chlorure de guanidinium 4 M ; réponse quasi linéaire ; faible variabilité "
   "inter-protéines (±10 %) ; grande stabilité du complexe coloré.",
   "Inconvénients : sensibilité aux agents réducteurs (DTT > 1 mM, β-mercaptoéthanol), aux sucres "
   "réducteurs, aux chélateurs du cuivre (EDTA > 10 mM) ; dépendance à la température qui impose un "
   "traitement rigoureusement identique des étalons et des échantillons.",
 ]),
 ("fig", "fig06_proteines"),
 ("tab", ("Tableau 5.2 — Tableau décisionnel comparé des quatre méthodes",
   ["Critère", "A₂₈₀", "Bradford", "Lowry", "BCA"],
   [["λ de lecture", "280 nm", "595 nm", "750 nm", "562 nm"],
    ["Gamme (µg/mL)", "50–3 000", "20–1 500 (micro 1–25)", "10–1 000", "20–2 000 (micro 0,5–20)"],
    ["Durée totale", "1 min", "10 min", "45 min", "35 min (37 °C)"],
    ["Échantillon récupérable", "oui", "non", "non", "non"],
    ["Variabilité inter-protéines", "très élevée", "élevée (±30 %)", "modérée (±15 %)", "faible (±10 %)"],
    ["Détergents (SDS, Triton)", "gênants", "interfèrent fortement", "interfèrent", "compatibles"],
    ["Réducteurs (DTT, β-ME)", "sans effet", "compatibles", "interfèrent", "interfèrent"],
    ["Acides nucléiques", "interfèrent fortement", "peu", "peu", "peu"],
    ["Coût relatif", "nul", "faible", "faible", "modéré"],
    ["Usage recommandé", "protéine pure, chromatographie", "criblage rapide, fractions", "usage "
     "historique, littérature", "lysats cellulaires, tampons complexes"]])),
 ("protocole", "Construction d'une gamme BSA (0 ; 2,5 ; 5 ; 10 ; 15 ; 20 µg/mL en format micro) : préparer "
               "une solution mère à 1,00 mg/mL pesée au dix-millième, contrôler sa concentration par "
               "A₂₈₀ (A¹%₁cm = 6,6), réaliser des dilutions en cascade dans le tampon de l'échantillon "
               "(et non dans l'eau), traiter étalons et inconnus strictement en parallèle, effectuer trois "
               "répétitions indépendantes par point, tracer la droite, rejeter tout point dont le résidu "
               "studentisé dépasse 2,5."),
 ("fig", "fig04_etalonnage"),
 ("retenir", "Il n'existe pas de dosage protéique universel. Le choix se fait sur trois critères : la "
             "composition de la matrice (détergents ou réducteurs), la quantité disponible et l'exigence "
             "d'exactitude. La règle absolue est de toujours mentionner la méthode et l'étalon utilisés "
             "(« 0,84 mg/mL, BCA, étalon BSA »), car les valeurs ne sont pas transposables d'une méthode "
             "à l'autre."),
]),

# ---------------------------------------------------------------- CHAPITRE 6
(6, "Spectrofluorimétrie : principes, instrumentation et marqueurs", [
 ("h3", "6.1 Le diagramme de Jablonski"),
 ("p", "Après absorption d'un photon (10⁻¹⁵ s), la molécule atteint un niveau vibrationnel excité de S₁ ou "
       "S₂. Elle perd son excès d'énergie vibrationnelle par relaxation non radiative (10⁻¹² s) et par "
       "conversion interne jusqu'au niveau vibrationnel le plus bas de S₁. Depuis ce niveau, la "
       "désexcitation radiative vers S₀ constitue la fluorescence (10⁻⁹ à 10⁻⁸ s). Un croisement "
       "intersystème vers l'état triplet T₁ peut conduire à la phosphorescence, beaucoup plus lente "
       "(10⁻³ à 10 s)."),
 ("p", "Deux règles gouvernent la fluorescence. La règle de Kasha énonce que l'émission provient toujours "
       "du niveau vibrationnel fondamental de S₁, quelle que soit la longueur d'onde d'excitation : le "
       "spectre d'émission est donc indépendant de λ_ex. La règle de Stokes impose λ_em > λ_ex, l'énergie "
       "perdue par relaxation vibrationnelle expliquant le décalage."),
 ("eq", "Décalage de Stokes :  Δν̄ = 1/λ_ex − 1/λ_em     (souvent exprimé en nm : Δλ = λ_em − λ_ex)"),
 ("fig", "fig07_jablonski"),
 ("h3", "6.2 Rendement quantique et intensité de fluorescence"),
 ("eq", "Φ_F = k_r / (k_r + k_nr) = nombre de photons émis / nombre de photons absorbés\n"
        "τ = 1 / (k_r + k_nr)     (durée de vie de l'état excité)\n"
        "F = k · Φ_F · I₀ · (1 − 10^(−ε ℓ c)) ≈ 2,303 · k · Φ_F · I₀ · ε · ℓ · c    si A < 0,05"),
 ("p", "Cette approximation est capitale : l'intensité de fluorescence n'est proportionnelle à la "
       "concentration que pour les échantillons très dilués (A < 0,05). Au-delà, l'effet de filtre interne "
       "primaire (absorption du faisceau d'excitation par les couches antérieures) puis secondaire "
       "(réabsorption de l'émission) provoquent une courbure puis une décroissance du signal."),
 ("attention", "L'observation d'une baisse de fluorescence quand la concentration augmente ne signifie pas "
               "que l'échantillon est moins concentré : c'est le signe d'un effet de filtre interne. La "
               "conduite à tenir est de diluer et de vérifier la proportionnalité."),
 ("h3", "6.3 Architecture du spectrofluorimètre"),
 ("p", "La différence majeure avec un spectrophotomètre d'absorption est la détection en géométrie "
       "orthogonale (90°) par rapport au faisceau d'excitation : on mesure ainsi une émission sur fond noir, "
       "d'où une sensibilité 100 à 1 000 fois supérieure. L'appareil comporte deux monochromateurs "
       "indépendants — l'un pour l'excitation, l'autre pour l'émission — une source xénon de forte "
       "intensité et un photomultiplicateur."),
 ("puces", [
   "Spectre d'excitation : λ_em fixée, balayage de λ_ex ; superposable au spectre d'absorption.",
   "Spectre d'émission : λ_ex fixée, balayage de λ_em ; image quasi miroir du spectre d'absorption.",
   "Cuve en quartz à quatre faces polies obligatoire (une cuve d'absorption à deux faces ne convient pas).",
   "Fentes d'excitation et d'émission réglables (2 à 10 nm) : compromis sensibilité / résolution.",
 ]),
 ("h3", "6.4 Extinction de fluorescence (quenching)"),
 ("tab", ("Tableau 6.1 — Mécanismes d'extinction et exploitation analytique",
   ["Mécanisme", "Description", "Loi", "Exploitation"],
   [["Quenching dynamique (collisionnel)", "collision de l'état excité avec un extincteur (O₂, I⁻, "
     "acrylamide)", "F₀/F = 1 + K_SV[Q] ; τ₀/τ = F₀/F", "accessibilité au solvant d'un Trp"],
    ["Quenching statique", "formation d'un complexe non fluorescent à l'état fondamental", "F₀/F = 1 + K_a[Q] "
     "; τ inchangé", "constante d'association"],
    ["Photoblanchiment", "destruction photochimique irréversible du fluorophore", "décroissance "
     "exponentielle du signal", "à minimiser : obturateur, faible puissance"],
    ["FRET", "transfert non radiatif vers un accepteur", "E = R₀⁶/(R₀⁶+r⁶)", "mesure de distance (chap. 7)"],
    ["Effet de filtre interne", "atténuation optique par l'échantillon", "correction : F_corr = F × "
     "10^((A_ex+A_em)/2)", "diluer ou corriger"]])),
 ("h3", "6.5 Marqueurs fluorescents usuels"),
 ("fig", "fig08_fluorophores"),
 ("p", "Le choix d'un fluorophore obéit à cinq critères hiérarchisés : (i) compatibilité de λ_ex avec les "
       "sources disponibles (laser 488 nm, LED, lampe) ; (ii) rendement quantique et coefficient "
       "d'absorption élevés, dont le produit ε·Φ_F définit la brillance ; (iii) photostabilité ; "
       "(iv) décalage de Stokes suffisant pour séparer optiquement excitation et émission ; "
       "(v) compatibilité biologique (perméabilité membranaire, cytotoxicité, pH-sensibilité)."),
 ("puces", [
   "DAPI et Hoechst : liaison au sillon mineur des régions riches en A-T ; exaltation d'un facteur 20 lors "
   "de la liaison à l'ADN ; DAPI n'est pas perméant, Hoechst 33342 l'est.",
   "SYBR Green I : intercalant de l'ADN double brin, brillance environ 25 fois supérieure au bromure "
   "d'éthidium ; standard de la qPCR et de la révélation des gels.",
   "Bromure d'éthidium : intercalant historique, fortement mutagène ; son usage est aujourd'hui "
   "déconseillé et souvent proscrit par les comités d'hygiène et de sécurité.",
   "FITC : ester d'isothiocyanate réagissant avec les amines primaires (lysines, extrémité N-terminale) ; "
   "photolabile et pH-sensible, avantageusement remplacé par l'Alexa Fluor 488.",
   "GFP et ses variants : chromophore auto-catalytique formé par cyclisation du tripeptide Ser65-Tyr66-Gly67 ; "
   "permet le marquage génétiquement encodé et l'imagerie sur cellules vivantes (prix Nobel de chimie 2008).",
 ]),
 ("retenir", "La fluorimétrie gagne trois ordres de grandeur en sensibilité sur l'absorption grâce à la "
             "détection sur fond noir. Le prix à payer est une plus grande sensibilité à l'environnement : "
             "pH, température, oxygène dissous, effet de filtre interne et photoblanchiment doivent être "
             "contrôlés, et une gamme d'étalonnage doit accompagner chaque série."),
]),

# ---------------------------------------------------------------- CHAPITRE 7
(7, "FRET : transfert d'énergie de Förster et interactions moléculaires", [
 ("h3", "7.1 Nature physique du phénomène"),
 ("p", "Le transfert d'énergie par résonance de type Förster (FRET) est un transfert non radiatif : aucun "
       "photon n'est émis puis réabsorbé. Il résulte d'un couplage dipôle-dipôle entre le dipôle de "
       "transition d'émission du donneur excité et le dipôle de transition d'absorption de l'accepteur. Ce "
       "couplage exige quatre conditions simultanées."),
 ("num", [
   "Recouvrement spectral : le spectre d'émission du donneur doit recouvrir le spectre d'absorption de "
   "l'accepteur ; ce recouvrement est quantifié par l'intégrale J(λ).",
   "Proximité : la distance donneur-accepteur r doit être inférieure à environ 10 nm, typiquement comprise "
   "entre 2 et 8 nm.",
   "Orientation : les dipôles de transition ne doivent pas être perpendiculaires ; le facteur d'orientation "
   "κ² varie de 0 à 4 et vaut 2/3 dans l'hypothèse d'une réorientation isotrope rapide.",
   "Rendement quantique du donneur suffisant et durée de vie de l'état excité compatible.",
 ]),
 ("h3", "7.2 Formalisme quantitatif"),
 ("eq", "E = R₀⁶ / (R₀⁶ + r⁶)     (efficacité de transfert)\n"
        "R₀⁶ = 8,79 × 10⁻⁵ × κ² · n⁻⁴ · Φ_D · J(λ)     (R₀ en Å ; J en M⁻¹·cm⁻¹·nm⁴)\n"
        "E = 1 − F_DA/F_D = 1 − τ_DA/τ_D"),
 ("p", "R₀, appelé rayon de Förster, est la distance pour laquelle l'efficacité vaut exactement 50 %. Il "
       "est compris entre 2 et 9 nm pour les couples usuels. La dépendance en r⁻⁶ confère au FRET une "
       "sensibilité extrême : un allongement de 50 % de la distance divise l'efficacité par plus de dix. "
       "C'est ce qui vaut au FRET le surnom de « règle moléculaire du nanomètre »."),
 ("fig", "fig09_fret"),
 ("h3", "7.3 Méthodes de mesure"),
 ("tab", ("Tableau 7.1 — Modalités expérimentales de quantification du FRET",
   ["Méthode", "Principe", "Avantage", "Limite"],
   [["Ratio d'émission (sensitized emission)", "rapport I_accepteur/I_donneur", "simple, temps réel, "
     "cellules vivantes", "nécessite trois corrections de diaphonie (bleed-through)"],
    ["Photoblanchiment de l'accepteur (acceptor photobleaching)", "mesure de la restauration de "
     "l'émission du donneur", "robuste, quantitatif, peu de contrôles", "destructif, point final unique"],
    ["FLIM-FRET (durée de vie)", "mesure de τ_D avec et sans accepteur", "indépendant des concentrations "
     "et de la diaphonie", "instrumentation coûteuse, analyse complexe"],
    ["smFRET (molécule unique)", "TIRF sur molécules immobilisées", "révèle les sous-populations et les "
     "dynamiques", "préparation exigeante, faible débit"],
    ["TR-FRET / HTRF®", "donneur lanthanide (Tb³⁺, Eu³⁺) à longue durée de vie, lecture retardée",
     "élimine l'autofluorescence, adapté au criblage haut débit", "réactifs coûteux, format propriétaire"]])),
 ("h3", "7.4 Applications en biochimie-génétique"),
 ("puces", [
   "Interactions protéine-protéine in cellulo : fusions CFP/YFP ou EGFP/mCherry, validation de "
   "l'interaction par colocalisation FRET plutôt que par simple superposition d'images.",
   "Biosenseurs conformationnels : caméléons calciques (calmoduline-M13 entre CFP et YFP), rapporteurs "
   "d'activité kinase, senseurs de tension mécanique.",
   "qPCR en sondes d'hydrolyse (TaqMan) : sonde marquée FAM (donneur) et BHQ-1 (quencher accepteur) ; "
   "l'activité 5'→3' exonucléase de la Taq polymérase sépare les deux marqueurs et libère la fluorescence.",
   "Balises moléculaires (molecular beacons) : structure en épingle à cheveux maintenant le fluorophore et "
   "le quencher à moins de 2 nm ; l'hybridation à la cible ouvre la structure.",
   "Dosages immunologiques homogènes TR-FRET : mesure sans lavage, format 384 ou 1 536 puits, "
   "criblage pharmacologique.",
 ]),
 ("attention", "Un signal FRET positif prouve une proximité inférieure à 10 nm, pas nécessairement une "
               "interaction directe : deux protéines peuvent appartenir au même complexe sans se toucher. "
               "Les contrôles indispensables sont : (i) donneur seul, (ii) accepteur seul, (iii) construction "
               "de fusion donneur-accepteur (contrôle positif de FRET maximal), (iv) paire non interagissante "
               "coexprimée (contrôle négatif), (v) titration pour exclure un FRET de proximité stochastique "
               "dû à une surexpression."),
 ("retenir", "Le FRET convertit une distance nanométrique en un signal optique mesurable. Sa loi en r⁻⁶ en "
             "fait une règle moléculaire d'une sensibilité inégalée dans la fenêtre 2–10 nm, mais son "
             "interprétation exige un jeu de contrôles rigoureux et une maîtrise du facteur d'orientation κ²."),
]),

# ---------------------------------------------------------------- CHAPITRE 8
(8, "Dichroïsme circulaire : structure secondaire et stabilité", [
 ("h3", "8.1 Principe physique"),
 ("p", "Une lumière polarisée rectilignement peut être décomposée en deux composantes polarisées "
       "circulairement, l'une à droite (D) et l'autre à gauche (G). Un milieu contenant des chromophores "
       "placés dans un environnement chiral absorbe différemment ces deux composantes : c'est le "
       "dichroïsme circulaire."),
 ("eq", "ΔA = A_G − A_D = (ε_G − ε_D)·ℓ·c = Δε·ℓ·c\n"
        "θ (millidegrés) = 32 982 × ΔA\n"
        "[θ] = θ × 100 / (C × ℓ)      (ellipticité molaire, deg·cm²·dmol⁻¹ ; C en mol/L, ℓ en cm)\n"
        "[θ]_MRW = θ × MRW / (10 × ℓ × c)   (par résidu, avec MRW = M/(n_résidus−1) ≈ 110 g·mol⁻¹)"),
 ("p", "Dans les protéines, le chromophore sondé dans l'UV lointain est la liaison peptidique "
       "(transitions n→π* vers 220 nm et π→π* vers 190 nm). Sa disposition régulière dans une hélice ou un "
       "feuillet crée un couplage excitonique qui donne à chaque structure secondaire une signature "
       "spectrale caractéristique."),
 ("h3", "8.2 Signatures spectrales"),
 ("tab", ("Tableau 8.1 — Signatures de dichroïsme circulaire dans l'UV lointain",
   ["Structure", "Minima (nm)", "Maximum (nm)", "[θ] caractéristique (deg·cm²·dmol⁻¹)"],
   [["α-hélice", "208 et 222 (doublet)", "191–193", "≈ −33 000 aux deux minima ; +62 000 à 192 nm"],
    ["Feuillet β antiparallèle", "216–218", "195–198", "≈ −18 000 à 218 nm ; +32 000 à 195 nm"],
    ["Coude β (turn)", "220–230 (faible)", "200–205", "variable, faible amplitude"],
    ["Pelote statistique (random coil)", "195–200", "220 (très faible positif)", "≈ −38 000 à 197 nm"],
    ["Polyproline II", "206", "226 (faible)", "≈ −20 000 à 206 nm"]])),
 ("cle", "Le rapport [θ]₂₂₂/[θ]₂₀₈ constitue un indicateur rapide : voisin de 1,0 il évoque un faisceau "
         "d'hélices en superhélice (coiled-coil), nettement inférieur à 0,9 il oriente vers des hélices "
         "isolées. Le pourcentage d'hélicité s'estime par : % hélice ≈ ([θ]₂₂₂ observée / −33 000) × 100 "
         "(en tenant compte de la correction de longueur de chaîne)."),
 ("fig", "fig10_cd"),
 ("h3", "8.3 Étude de la stabilité : détermination du Tm"),
 ("p", "En suivant l'ellipticité à 222 nm en fonction de la température, on obtient une courbe sigmoïde de "
       "dénaturation. La fraction dépliée f_U s'exprime à partir des lignes de base des états natif et "
       "déplié :"),
 ("eq", "f_U = ([θ]_obs − [θ]_N) / ([θ]_U − [θ]_N)     ;     K = f_U/(1 − f_U)     ;     ΔG° = −RT·ln K\n"
        "Au point de fusion : f_U = 0,5, K = 1, ΔG° = 0, T = T_m\n"
        "Relation de van 't Hoff :  ΔH_vH = −R · d(ln K)/d(1/T)"),
 ("p", "La détermination du Tm est un outil central en ingénierie des protéines : elle permet de comparer "
       "la stabilité d'un variant à celle de la protéine sauvage, d'évaluer l'effet stabilisant d'un ligand "
       "(thermal shift) ou d'optimiser une formulation biopharmaceutique."),
 ("h3", "8.4 Conditions expérimentales et pièges"),
 ("attention", "Les tampons absorbant dans l'UV lointain rendent la mesure impossible. Sont à proscrire : "
               "Tris, HEPES à concentration élevée, DTT, imidazole, ions chlorure au-delà de 50 mM et tout "
               "détergent absorbant. Le tampon de référence est le phosphate de sodium 5 à 20 mM, complété "
               "si nécessaire par du fluorure de sodium plutôt que du chlorure. La tension du "
               "photomultiplicateur (HT) doit rester inférieure à 600 V sur toute la plage : au-delà, les "
               "données ne sont pas exploitables."),
 ("protocole", "Séquence type d'acquisition : purger l'enceinte à l'azote (3 à 5 L/min pendant 20 min avant "
               "l'allumage de la lampe) ; thermostater à 20 °C ; mesurer le spectre du tampon seul dans la "
               "même cuve ; acquérir 190–260 nm, pas de 1 nm, vitesse 20–50 nm/min, temps de réponse 1 s, "
               "3 à 5 accumulations ; soustraire le spectre du tampon ; convertir en ellipticité molaire par "
               "résidu ; déconvoluer avec CDSSTR, SELCON3 ou CONTIN/LL via le serveur DichroWeb."),
 ("retenir", "Le dichroïsme circulaire est la méthode de choix pour un contrôle rapide et non destructif du "
             "repliement et de la stabilité thermique d'une protéine, en solution et à faible concentration. "
             "Il fournit une composition globale en structures secondaires, jamais une structure à "
             "résolution atomique : c'est un complément, non un substitut, de la cristallographie et de la "
             "cryo-microscopie électronique."),
]),

# ---------------------------------------------------------------- CHAPITRE 9
(9, "SPR, choix méthodologique et perspectives instrumentales", [
 ("h3", "9.1 Résonance plasmonique de surface : principe"),
 ("p", "En configuration de Kretschmann, une lumière polarisée p subit une réflexion totale interne à "
       "l'interface entre un prisme de haut indice et un film d'or de 50 nm. À un angle précis, le vecteur "
       "d'onde de l'onde évanescente s'accorde avec celui des plasmons de surface du métal : l'énergie "
       "lumineuse est transférée aux électrons libres et l'intensité réfléchie s'effondre. Cet angle de "
       "résonance θ_SPR dépend de l'indice de réfraction du milieu situé dans les 200 premiers nanomètres "
       "au-dessus de l'or, donc de la masse de matière fixée à la surface."),
 ("eq", "1 RU ≈ 10⁻⁶ unité d'indice de réfraction ≈ 1 pg·mm⁻² de matière fixée\n"
        "R_max théorique = (M_analyte / M_ligand) × R_ligand × stœchiométrie"),
 ("fig", "fig11_spr"),
 ("h3", "9.2 Modèle cinétique de Langmuir 1:1"),
 ("eq", "A + L ⇌ AL     avec  d[AL]/dt = k_on·[A]·[L] − k_off·[AL]\n"
        "Phase d'association :  R(t) = R_eq · (1 − e^(−(k_on·C + k_off)·t))\n"
        "Phase de dissociation : R(t) = R₀ · e^(−k_off·(t − t₀))\n"
        "K_D = k_off / k_on   (mol·L⁻¹)     ;     t₁/₂ = ln 2 / k_off"),
 ("p", "L'analyse globale (global fitting) ajuste simultanément l'ensemble des courbes obtenues à "
       "différentes concentrations, ce qui contraint fortement les paramètres. La qualité de l'ajustement "
       "se juge sur le χ² (idéalement inférieur à 10 % de R_max) et sur l'absence de structure "
       "systématique dans les résidus."),
 ("tab", ("Tableau 9.1 — Ordres de grandeur cinétiques en biologie moléculaire",
   ["Système", "k_on (M⁻¹·s⁻¹)", "k_off (s⁻¹)", "K_D", "Commentaire"],
   [["Anticorps-antigène (haute affinité)", "10⁵–10⁶", "10⁻⁴–10⁻⁵", "0,1–10 nM", "complexe très stable"],
    ["Anticorps-antigène (IgM, faible affinité)", "10⁴–10⁵", "10⁻²", "0,1–1 µM", "avidité multivalente"],
    ["Facteur de transcription-ADN spécifique", "10⁶–10⁸", "10⁻³–10⁻¹", "1 pM–10 nM", "glissement 1D sur l'ADN"],
    ["Biotine-streptavidine", "10⁷", "10⁻⁶", "≈ 10⁻¹⁴ M", "quasi covalent, non régénérable"],
    ["Enzyme-inhibiteur compétitif", "10⁵–10⁷", "10⁻³–1", "nM–µM", "K_i comparable au K_D"],
    ["Protéine-protéine transitoire (signalisation)", "10⁵", "10⁻¹–1", "µM", "complexe dynamique"]])),
 ("attention", "Trois artefacts classiques en SPR : (i) l'effet de masse (bulk shift) dû à une différence "
               "d'indice entre l'échantillon et le tampon de course — corrigé par la double référence "
               "(canal de référence et injection de tampon seul) ; (ii) la limitation par transport de "
               "masse, qui sous-estime k_on lorsque la densité de ligand est trop élevée — travailler à "
               "R_max inférieur à 100 RU et augmenter le débit à 30–50 µL/min ; (iii) l'avidité liée à un "
               "analyte multivalent, qui produit un K_D apparent artificiellement faible."),
 ("h3", "9.3 Arbre décisionnel : de l'analyte à la technique"),
 ("fig", "fig12_arbre"),
 ("p", "La démarche professionnelle se déroule en cinq questions successives : quelle est la nature de "
       "l'analyte ? quelle grandeur cherche-t-on (quantité, structure, affinité, cinétique) ? quelle "
       "quantité de matériel est disponible et l'échantillon doit-il être récupéré ? quels composants de "
       "la matrice risquent d'interférer ? quelles sont l'exactitude et la répétabilité requises par la "
       "décision qui suivra ?"),
 ("fig", "fig13_synthese"),
 ("h3", "9.4 Perspectives instrumentales"),
 ("puces", [
   "Spectrophotométrie micro-volume et sans cuve : mesure sur 0,5 à 2 µL par tension de surface "
   "(Nanodrop, DeNovix) ; trajets optiques de 0,03 à 1 mm sélectionnés automatiquement pour couvrir cinq "
   "décades de concentration sans dilution.",
   "Lecteurs multimodes : absorbance, fluorescence, luminescence, polarisation de fluorescence, TR-FRET et "
   "AlphaScreen® sur un même appareil, en format 96 à 1 536 puits, avec correction automatique du trajet "
   "optique.",
   "Détecteurs à barrette de diodes couplés à l'UHPLC : acquisition de spectres complets à 100 Hz sur des "
   "pics de 2 s de largeur, pureté de pic évaluée par comparaison spectrale — colonnes sub-2 µm, pressions "
   "de 1 000 à 1 500 bar.",
   "Couplage à la spectrométrie de masse haute résolution : Orbitrap (R > 240 000, exactitude < 2 ppm) pour "
   "la protéomique, HR-ICP-MS pour les métaux traces ; le détecteur UV reste le quantificateur de référence "
   "en amont.",
   "Interférométrie de biocouche (BLI, Octet®) : alternative à la SPR sans microfluidique, en format "
   "plaque, moins sensible aux échantillons troubles.",
   "Nano-DSF et thermophorèse à micro-échelle (MST) : caractérisation de la stabilité et des affinités sur "
   "quelques microlitres, en complément du CD et de la SPR.",
 ]),
 ("retenir", "Aucune technique n'est universelle. Le professionnel de laboratoire choisit en croisant la "
             "nature de l'analyte, la grandeur recherchée, la matrice et le niveau d'exactitude requis, "
             "puis documente ce choix. La convergence de méthodes orthogonales — par exemple UV pour la "
             "pureté, fluorimétrie pour la quantité et qPCR pour la fonctionnalité — reste la meilleure "
             "garantie de fiabilité."),
]),
]

# =============================================================================
# TD — PARTIE A : 10 QUESTIONS DE SYNTHESE
# =============================================================================
TD_SYNTHESE = [
 ("Justifier, par un raisonnement de propagation d'incertitude, le domaine de validité 0,2 < A < 0,8. "
  "Préciser ce qui se passe en dehors de chacune des deux bornes.",
  "L'erreur relative sur la concentration s'écrit Δc/c = 0,4343·ΔT/(T·A) avec T = 10⁻ᴬ. Cette fonction "
  "passe par un minimum obtenu en annulant sa dérivée par rapport à A, ce qui donne A = 1/ln 10 = 0,4343 "
  "(T = 36,8 %). Pour ΔT = 0,5 %, l'erreur minimale vaut environ 1,15 %. Elle reste inférieure à environ "
  "1,5 fois cette valeur sur l'intervalle [0,2 ; 0,8], d'où la définition du domaine de travail. "
  "En dessous de A = 0,2, le signal utile devient comparable au bruit du détecteur et à la dérive de "
  "ligne de base : l'erreur relative explose (4,9 % à A = 0,05). Au-dessus de A = 0,8, deux phénomènes "
  "s'ajoutent : la lumière parasite, qui plafonne l'absorbance mesurable (0,1 % de stray light limite A à "
  "3,0 et courbe la réponse dès A ≈ 1,5), et les déviations chimiques par interactions soluté-soluté. "
  "Conduite à tenir : diluer si A > 0,8, concentrer ou allonger le trajet optique si A < 0,2."),

 ("Décrire l'architecture d'un spectrophotomètre double faisceau et expliquer en quoi elle est supérieure "
  "au montage monofaisceau. Dans quel cas le monofaisceau reste-t-il suffisant ?",
  "Le montage double faisceau insère après le monochromateur un dispositif de séparation — chopper à "
  "miroir tournant ou lame semi-réfléchissante — qui envoie alternativement le même faisceau vers la cuve "
  "échantillon et vers la cuve référence. Le détecteur, ou une paire de détecteurs, mesure le rapport "
  "I_éch/I_réf en temps réel à une fréquence de quelques dizaines de hertz. Toute variation d'intensité de "
  "la source (vieillissement de la lampe, fluctuation d'alimentation, dérive thermique) affecte "
  "identiquement les deux voies et s'annule dans le rapport. Cette architecture est indispensable pour les "
  "balayages spectraux (où l'intensité de la source varie fortement avec λ) et pour les cinétiques longues. "
  "Le monofaisceau, plus lumineux (pas de perte au chopper), moins cher et plus sensible, reste parfaitement "
  "adapté aux mesures ponctuelles à longueur d'onde fixe et de courte durée, à condition de refaire le "
  "blanc fréquemment : dosages de routine, DO₆₀₀, lecture de microplaques."),

 ("Un étudiant obtient sur un ADN génomique : A₂₆₀ = 0,412 ; A₂₈₀ = 0,271 ; A₂₃₀ = 0,340 ; A₃₂₀ = 0,035. "
  "Analyser complètement cet échantillon et proposer une conduite à tenir.",
  "Première étape indispensable : corriger toutes les valeurs de la ligne de base A₃₂₀, qui trahit une "
  "turbidité anormale (critère : A₃₂₀ < 0,02). On obtient A₂₆₀ = 0,377 ; A₂₈₀ = 0,236 ; A₂₃₀ = 0,305. "
  "Ratios corrigés : A₂₆₀/A₂₈₀ = 1,60 (attendu 1,8) et A₂₆₀/A₂₃₀ = 1,24 (attendu 2,0–2,2). "
  "Diagnostic : double contamination — protéines ou phénol résiduel (ratio 260/280 abaissé) et sels "
  "chaotropiques, EDTA ou glucides (ratio 260/230 fortement abaissé) — sur fond de particules en "
  "suspension. Concentration apparente : 0,377 × 50 = 18,9 µg/mL, valeur peu fiable car les contaminants "
  "absorbent aussi à 260 nm. Conduite à tenir : centrifuger 10 min à 12 000 g et récupérer le surnageant ; "
  "repurifier par précipitation éthanolique (2,5 volumes d'éthanol absolu, 0,1 volume d'acétate de sodium "
  "3 M pH 5,2) suivie de deux lavages à l'éthanol 70 % ; reprendre dans du TE ; refaire le spectre complet "
  "220–350 nm ; confirmer la quantité par fluorimétrie et l'intégrité par électrophorèse."),

 ("Comparer Bradford, Lowry et BCA en tant que professionnel devant doser un lysat cellulaire contenant "
  "1 % de Triton X-100 et 5 mM de DTT. Justifier le choix final.",
  "La matrice contient simultanément un détergent non ionique et un agent réducteur, ce qui constitue le "
  "cas le plus défavorable. Bradford est incompatible avec le Triton X-100, qui se lie au Coomassie et "
  "produit une coloration parasite importante ; il est en revanche tolérant au DTT. BCA tolère le Triton "
  "jusqu'à 5 % mais le DTT réduit directement le Cu²⁺ et génère un faux positif majeur dès 1 mM. Lowry "
  "cumule les deux interférences. Trois stratégies s'offrent alors : (i) utiliser une trousse BCA "
  "« reducing agent compatible », qui contient un agent masquant les thiols et tolère jusqu'à 50 mM de DTT ; "
  "(ii) éliminer les interférents par précipitation acide (acide trichloracétique 10 % ou "
  "désoxycholate/TCA), reprise du culot dans NaOH 0,1 M puis dosage BCA classique ; (iii) diluer "
  "l'échantillon d'un facteur 20 pour amener le DTT sous le seuil, à condition que la protéine reste "
  "dosable. Dans tous les cas, la gamme d'étalons doit être préparée dans le tampon exact de l'échantillon "
  "(matrix matching) et un blanc matrice sans protéine doit être mesuré. Le choix recommandé est la "
  "précipitation TCA suivie d'un BCA : c'est la solution la plus robuste et la plus universelle."),

 ("Expliquer pourquoi la fluorimétrie est 100 à 1 000 fois plus sensible que l'absorptiométrie, et "
  "préciser les conditions qui doivent être réunies pour bénéficier de cet avantage.",
  "En absorption, on mesure une petite différence entre deux grands nombres (I₀ et I) : à A = 0,001, il "
  "faut détecter une variation de 0,23 % de l'intensité incidente, ce que le bruit de la source rend "
  "difficile. En fluorescence, la détection se fait à 90° du faisceau d'excitation, à une longueur d'onde "
  "différente : le signal apparaît sur un fond théoriquement noir, et l'amplification par photomultiplicateur "
  "(gain 10⁶) permet de compter quelques photons. Les conditions à réunir sont : un échantillon très dilué "
  "(A < 0,05) pour rester dans le domaine linéaire et éviter l'effet de filtre interne ; un fluorophore de "
  "forte brillance ε·Φ_F ; un décalage de Stokes suffisant et des filtres de qualité pour rejeter la "
  "diffusion Rayleigh et Raman ; l'absence d'extincteurs (oxygène dissous, ions iodure, métaux lourds) ; "
  "une cuve en quartz à quatre faces polies ; une thermostatation, car Φ_F diminue typiquement de 1 à 2 % "
  "par degré ; enfin, la limitation du temps d'exposition pour éviter le photoblanchiment."),

 ("Énoncer les quatre conditions nécessaires au FRET et détailler les contrôles expérimentaux "
  "indispensables à la publication d'une interaction protéine-protéine mise en évidence par FRET.",
  "Conditions : (1) recouvrement du spectre d'émission du donneur et du spectre d'absorption de "
  "l'accepteur, quantifié par l'intégrale J(λ) ; (2) distance r inférieure à environ 10 nm, l'efficacité "
  "variant en R₀⁶/(R₀⁶+r⁶) ; (3) orientation favorable des dipôles de transition, décrite par κ² compris "
  "entre 0 et 4 (valeur 2/3 en régime isotrope) ; (4) rendement quantique du donneur suffisant et absence "
  "de désexcitation compétitive rapide. Contrôles indispensables : donneur seul et accepteur seul, pour "
  "mesurer et corriger les diaphonies spectrales ; construction de fusion donneur-linker-accepteur comme "
  "contrôle positif définissant le FRET maximal accessible ; paire de protéines non interagissantes "
  "coexprimées comme contrôle négatif ; titration du rapport donneur/accepteur, un FRET véritable devant "
  "saturer alors qu'un FRET de proximité stochastique croît linéairement avec la densité d'accepteur ; "
  "validation par une seconde modalité (photoblanchiment de l'accepteur ou FLIM, qui est insensible aux "
  "concentrations) ; enfin, confirmation par une méthode orthogonale non optique telle que la "
  "co-immunoprécipitation, la SPR ou le double hybride."),

 ("À partir d'un spectre de dichroïsme circulaire présentant deux minima marqués à 208 et 222 nm et un "
  "maximum à 192 nm, caractériser la protéine. Comment déterminer expérimentalement son Tm et que "
  "signifie-t-il thermodynamiquement ?",
  "Ce triptyque est la signature canonique de l'α-hélice : le doublet de minima à 208 nm (composante "
  "π→π* perpendiculaire) et 222 nm (transition n→π*) accompagné d'un fort maximum positif vers 192 nm. "
  "Une ellipticité molaire par résidu voisine de −33 000 deg·cm²·dmol⁻¹ à 222 nm indique une protéine "
  "essentiellement hélicoïdale ; le pourcentage d'hélicité s'estime par le rapport de la valeur observée "
  "à −33 000. Un rapport [θ]₂₂₂/[θ]₂₀₈ proche de 1 suggère en outre un assemblage en superhélice. "
  "Détermination du Tm : on suit [θ]₂₂₂ en fonction de la température (typiquement 20 à 95 °C, 1 °C/min, "
  "cuve de 1 mm scellée), on normalise le signal entre les lignes de base natives et dépliées pour obtenir "
  "la fraction dépliée f_U, puis on ajuste une sigmoïde à deux états. Le Tm est la température pour "
  "laquelle f_U = 0,5. Thermodynamiquement, à cette température la constante d'équilibre K = f_U/(1−f_U) "
  "vaut 1, donc ΔG° = −RT ln K = 0 : les états natif et déplié sont équiprobables. L'analyse de van 't Hoff "
  "de la pente au point d'inflexion donne accès à ΔH_vH. Il faut systématiquement vérifier la "
  "réversibilité par un cycle de refroidissement : une transition irréversible (agrégation) invalide "
  "l'exploitation thermodynamique et le Tm ne peut alors être qualifié que de température apparente."),

 ("Un sensorgramme SPR montre une association très rapide suivie d'une dissociation quasi nulle et d'une "
  "régénération impossible. Analyser les causes possibles et proposer des solutions.",
  "Une dissociation quasi nulle correspond à un k_off inférieur à 10⁻⁵ s⁻¹, donc à un complexe "
  "extrêmement stable (t₁/₂ supérieur à 19 h). Trois hypothèses doivent être discutées. Première "
  "hypothèse : l'affinité est réellement très forte, comme pour un couple biotine-streptavidine ; la "
  "cinétique de dissociation n'est alors pas mesurable dans la fenêtre d'observation et seul un K_D "
  "d'équilibre par titration à l'état stationnaire peut être estimé. Deuxième hypothèse : un artefact "
  "d'avidité — un analyte multivalent (IgG bivalente, agrégat) se fixe à plusieurs ligands, le relargage "
  "simultané de tous les sites étant très improbable ; solution : inverser l'orientation du couple en "
  "immobilisant l'analyte, utiliser un fragment Fab monovalent, ou réduire la densité de ligand pour que "
  "R_max soit inférieur à 50 RU. Troisième hypothèse : une liaison non spécifique à la matrice de dextran "
  "ou à la surface d'or ; solution : ajouter 0,05 % de tensioactif P20, augmenter la force ionique, "
  "bloquer par de l'éthanolamine et surtout soustraire le signal du canal de référence. Pour la "
  "régénération, on teste par paliers des conditions de plus en plus dures (glycine-HCl pH 2,5 puis 2,0 "
  "puis 1,5 ; NaOH 10–50 mM ; NaCl 1–2 M ; éthylène glycol 50 %), en vérifiant après chaque cycle que la "
  "capacité de liaison du ligand est conservée à plus de 90 %. Si aucune condition n'est acceptable, on "
  "passe en mode « single-cycle kinetics », qui injecte des concentrations croissantes sans régénération "
  "intermédiaire."),

 ("Construire l'arbre décisionnel permettant de choisir une technique spectrale pour : (a) doser 200 µL "
  "d'un éluat de chromatographie destiné à être conservé ; (b) vérifier le repliement d'une protéine "
  "recombinante ; (c) mesurer l'affinité d'un anticorps monoclonal pour son antigène.",
  "(a) Éluat à conserver : la contrainte dominante est la non-destructivité. On mesure A₂₈₀ dans une "
  "microcuve en quartz, l'échantillon étant intégralement récupéré ; le coefficient ε₂₈₀ est calculé à "
  "partir de la séquence (relation d'Edelhoch, outil ProtParam) ; on contrôle A₂₆₀/A₂₈₀ pour détecter une "
  "contamination par les acides nucléiques et, le cas échéant, on applique la correction de "
  "Warburg-Christian. Si la protéine est dépourvue de tryptophane et de tyrosine, on se rabat sur un "
  "dosage colorimétrique en sacrifiant une aliquote minimale. (b) Repliement : dichroïsme circulaire dans "
  "l'UV lointain (190–260 nm), à 0,1–0,3 mg/mL dans un tampon phosphate 10 mM, cuve de 1 mm ; on compare "
  "le spectre obtenu à celui de la protéine de référence et on déconvolue le contenu en structures "
  "secondaires ; une courbe de fusion suivie à 222 nm apporte la stabilité thermique, et la fluorescence "
  "intrinsèque du tryptophane complète l'information sur l'environnement tertiaire. (c) Affinité "
  "anticorps-antigène : SPR sans marquage, l'antigène étant immobilisé par couplage amine sur une puce "
  "CM5 à faible densité et le Fab injecté en série de concentrations autour du K_D attendu ; on obtient "
  "k_on, k_off et K_D par ajustement global au modèle 1:1. L'alternative en l'absence de SPR est la BLI ; "
  "pour une simple constante d'équilibre, un ELISA compétitif ou une polarisation de fluorescence "
  "suffisent, mais ne donnent pas accès à la cinétique."),

 ("Discuter de manière critique l'apport et les limites des perspectives instrumentales modernes "
  "(spectrophotomètres micro-volume, UHPLC-DAD, Orbitrap, HR-ICP-MS) par rapport aux méthodes spectrales "
  "classiques du module.",
  "Les spectrophotomètres micro-volume ont supprimé les dilutions et permettent de doser 1 µL avec cinq "
  "décades de dynamique grâce à des trajets optiques variables de 0,03 à 1 mm ; en contrepartie, la "
  "répétabilité dépend fortement de la tension de surface du dépôt, du nettoyage entre échantillons et de "
  "l'évaporation, et l'absence de blanc suivi impose une discipline stricte. L'UHPLC-DAD ajoute la "
  "dimension séparative qui manque cruellement à la spectrophotométrie : des colonnes sub-2 µm et des "
  "pressions de 1 000 à 1 500 bar donnent des pics de 1 à 3 s de largeur, sur lesquels une barrette de "
  "diodes acquiert des spectres complets à 100 Hz, permettant d'évaluer la pureté chromatographique d'un "
  "pic ; le coût, la sensibilité aux particules et la nécessité d'une phase mobile transparente en UV en "
  "sont les limites. L'Orbitrap apporte une résolution supérieure à 240 000 et une exactitude en masse "
  "meilleure que 2 ppm, transformant l'identification protéique en une mesure quasi absolue, mais son "
  "coût, sa maintenance et la complexité du traitement bio-informatique le réservent aux plateformes. "
  "L'HR-ICP-MS descend au sub-ppt pour les métaux traces et résout les interférences polyatomiques, ce "
  "qu'aucune méthode moléculaire ne permet. Il faut cependant souligner que ces techniques ne remplacent "
  "pas la spectrophotométrie : elles la complètent. Le dosage A₂₆₀ reste le contrôle de première "
  "intention avant tout séquençage, et la quantification UV demeure le détecteur de référence en amont "
  "des couplages. La compétence professionnelle consiste à savoir quand une méthode simple suffit et "
  "quand elle doit être confirmée par une méthode orthogonale."),
]

# =============================================================================
# TD — PARTIE B : 10 EXERCICES DE CALCUL (enonce, donnees, correction)
# =============================================================================
TD_EXOS = [
 ("Exercice 1 — Application directe de la loi de Beer-Lambert",
  "Une solution de NADH est mesurée à 340 nm dans une cuve de 1,00 cm : A = 0,624. Le coefficient "
  "d'absorption molaire du NADH à 340 nm vaut ε = 6 220 L·mol⁻¹·cm⁻¹.\n"
  "a) Calculer la concentration molaire.\n"
  "b) Exprimer le résultat en mg/L (M = 663,4 g·mol⁻¹).\n"
  "c) La mesure est-elle réalisée dans le domaine de validité ? Justifier.",
  "a) c = A/(ε·ℓ) = 0,624 / (6 220 × 1,00) = 1,003 × 10⁻⁴ mol·L⁻¹ ≈ 100,3 µmol·L⁻¹.\n"
  "b) C = c × M = 1,003 × 10⁻⁴ × 663,4 = 6,66 × 10⁻² g·L⁻¹ = 66,6 mg·L⁻¹.\n"
  "c) A = 0,624 appartient à l'intervalle [0,2 ; 0,8] : la mesure est dans le domaine optimal. Avec une "
  "incertitude de transmittance ΔT = 0,5 %, l'erreur relative vaut Δc/c = 0,4343 × 0,005/(10^(−0,624) × "
  "0,624) = 1,21 %, soit c = (100,3 ± 1,2) µmol·L⁻¹. La mesure est donc exploitable sans dilution."),

 ("Exercice 2 — Dilution nécessaire pour rentrer dans le domaine de validité",
  "Une solution mère d'un colorant donne A = 2,45 à 550 nm en cuve de 1,00 cm.\n"
  "a) Pourquoi cette valeur est-elle inexploitable ?\n"
  "b) Quel facteur de dilution appliquer pour obtenir A ≈ 0,5 ?\n"
  "c) Décrire la préparation dans une fiole de 25,0 mL.\n"
  "d) Après dilution, on lit A = 0,478. Calculer A de la solution mère et l'écart au calcul prévisionnel.",
  "a) À A = 2,45, la transmittance vaut T = 10⁻²·⁴⁵ = 0,35 %. Le flux transmis est du même ordre que la "
  "lumière parasite typique (0,05–0,1 %), ce qui provoque une déviation négative ; de plus l'erreur "
  "photométrique relative dépasse 8 %.\n"
  "b) Facteur de dilution d = A_mesurée/A_cible = 2,45/0,5 = 4,9 → on retient d = 5 (dilution au cinquième).\n"
  "c) Prélever 5,00 mL de solution mère à la pipette jaugée de classe A, transférer dans une fiole jaugée "
  "de 25,0 mL, compléter au trait de jauge avec le solvant, boucher et homogénéiser par vingt "
  "retournements. Le volume prélevé doit être vérifié par pesée si l'exactitude requise est meilleure que 1 %.\n"
  "d) A_mère = A_diluée × d = 0,478 × 5 = 2,390. L'écart avec la lecture directe (2,45) est de "
  "(2,45−2,39)/2,39 = 2,5 %, cohérent avec l'existence d'une déviation négative sur la mesure directe : "
  "la valeur 2,390 obtenue après dilution est la valeur fiable."),

 ("Exercice 3 — Quantification d'un ADN génomique et bilan matière",
  "Un extrait d'ADN génomique est dilué au 1/50 dans du TE puis mesuré : A₂₆₀ = 0,285 ; A₂₈₀ = 0,152 ; "
  "A₂₃₀ = 0,141 ; A₃₂₀ = 0,004. Volume final de l'extrait : 120 µL.\n"
  "a) Corriger la ligne de base et calculer les deux ratios.\n"
  "b) Calculer la concentration en ng/µL et la quantité totale d'ADN.\n"
  "c) Une PCR requiert 50 ng d'ADN dans 25 µL. Quel volume prélever ?\n"
  "d) Un séquençage exige 1 µg dans un maximum de 20 µL. La contrainte est-elle satisfaite ?",
  "a) A₃₂₀ = 0,004 < 0,02 : la turbidité est négligeable, la correction est marginale mais on l'applique par "
  "rigueur. A₂₆₀ = 0,281 ; A₂₈₀ = 0,148 ; A₂₃₀ = 0,137.\n"
  "   A₂₆₀/A₂₈₀ = 0,281/0,148 = 1,90 (légèrement supérieur à 1,8 : trace d'ARN possible, acceptable).\n"
  "   A₂₆₀/A₂₃₀ = 0,281/0,137 = 2,05 (dans la plage 2,0–2,2 : pas de sels ni de solvants).\n"
  "b) C = A₂₆₀ × 50 × d = 0,281 × 50 × 50 = 702,5 µg/mL = 702,5 ng/µL.\n"
  "   Quantité totale = 702,5 × 120 = 84 300 ng = 84,3 µg.\n"
  "c) V = 50 ng / 702,5 ng·µL⁻¹ = 0,071 µL. Ce volume n'est pas pipetable : il faut préparer une dilution "
  "intermédiaire, par exemple au 1/100 (7,03 ng/µL), puis prélever 7,1 µL, ou au 1/10 (70,25 ng/µL) puis "
  "prélever 0,71 µL — la première option est préférable pour la justesse.\n"
  "d) Pour 1 µg il faut 1 000/702,5 = 1,42 µL, très inférieur à 20 µL : la contrainte est largement "
  "satisfaite. On complétera à 20 µL avec du tampon d'élution."),

 ("Exercice 4 — Droite d'étalonnage, régression et limites de détection",
  "Gamme BSA en Bradford (format micro, ℓ = 1 cm) :\n"
  "C (µg/mL) :  0 ; 2,5 ; 5,0 ; 7,5 ; 10,0 ; 15,0 ; 20,0\n"
  "A₅₉₅       :  0,000 ; 0,118 ; 0,240 ; 0,355 ; 0,470 ; 0,690 ; 0,882\n"
  "a) Déterminer la pente, l'ordonnée à l'origine et le coefficient de détermination.\n"
  "b) Un échantillon dilué au 1/20 donne A₅₉₅ = 0,412. Calculer la concentration de l'échantillon initial.\n"
  "c) Calculer la limite de détection et la limite de quantification.\n"
  "d) Que faire si l'échantillon donnait A₅₉₅ = 1,05 ?",
  "a) Moyennes : C̄ = 8,571 µg/mL ; Ā = 0,3936. On calcule Σ(Cᵢ−C̄)(Aᵢ−Ā) = 14,404 et Σ(Cᵢ−C̄)² = 326,79.\n"
  "   pente a = 14,404/326,79 = 0,04408 mL·µg⁻¹ ; ordonnée b = 0,3936 − 0,04408 × 8,571 = 0,0158.\n"
  "   Équation : A₅₉₅ = 0,04408 × C + 0,0158, avec R² = 0,9993.\n"
  "b) C_diluée = (0,412 − 0,0158)/0,04408 = 8,99 µg/mL. C_initiale = 8,99 × 20 = 179,8 µg/mL ≈ 0,18 mg/mL.\n"
  "c) L'écart type résiduel calculé sur les 7 points vaut s_y/x ≈ 0,0089.\n"
  "   LD = 3,3 × s_y/x / a = 3,3 × 0,0089/0,04408 = 0,67 µg/mL.\n"
  "   LQ = 10 × s_y/x / a = 2,02 µg/mL.\n"
  "d) A = 1,05 se situe au-delà du dernier étalon (0,882) : la valeur est hors gamme et la réponse de "
  "Bradford est notoirement non linéaire dans cette zone. Il faut soit diluer davantage l'échantillon "
  "(par exemple au 1/40) pour ramener A vers 0,5, soit étendre la gamme d'étalonnage — l'extrapolation "
  "est proscrite."),

 ("Exercice 5 — Coefficient d'absorption molaire d'une protéine (méthode d'Edelhoch)",
  "Une protéine recombinante de 45 200 g·mol⁻¹ contient 4 tryptophanes, 11 tyrosines et 3 ponts "
  "disulfure.\n"
  "a) Calculer ε₂₈₀ (Trp : 5 500 ; Tyr : 1 490 ; cystine : 125 L·mol⁻¹·cm⁻¹).\n"
  "b) Calculer l'absorbance spécifique A¹%₁cm.\n"
  "c) Une solution donne A₂₈₀ = 0,538 en cuve de 1 cm. Calculer la concentration en mg/mL et en µmol/L.\n"
  "d) La même solution donne A₂₆₀ = 0,384. Appliquer la correction de Warburg-Christian et conclure.",
  "a) ε₂₈₀ = 4 × 5 500 + 11 × 1 490 + 3 × 125 = 22 000 + 16 390 + 375 = 38 765 L·mol⁻¹·cm⁻¹.\n"
  "b) A¹%₁cm = ε × 10 / M = 38 765 × 10 / 45 200 = 8,58. Une solution à 1 mg/mL donne donc A₂₈₀ = 0,858.\n"
  "c) C = A/A¹%₁cm(par mg/mL) = 0,538/0,858 = 0,627 mg/mL.\n"
  "   c = A/(ε·ℓ) = 0,538/38 765 = 1,388 × 10⁻⁵ mol·L⁻¹ = 13,9 µmol·L⁻¹.\n"
  "d) A₂₆₀/A₂₈₀ = 0,384/0,538 = 0,714. Pour une protéine pure ce rapport devrait être voisin de 0,55 ; sa "
  "valeur élevée signale une contamination par les acides nucléiques.\n"
  "   Warburg-Christian : [Protéine] = 1,55 × A₂₈₀ − 0,76 × A₂₆₀ = 1,55 × 0,538 − 0,76 × 0,384 = "
  "0,834 − 0,292 = 0,542 mg/mL.\n"
  "   L'écart avec l'estimation naïve (0,627 mg/mL) est de 14 % : la contamination surestimait la "
  "concentration. Conclusion : repurifier (traitement par benzonase ou chromatographie échangeuse d'ions) "
  "et confirmer par BCA."),

 ("Exercice 6 — Cinétique enzymatique suivie par spectrophotométrie",
  "L'activité d'une lactate déshydrogénase est suivie par la disparition du NADH à 340 nm "
  "(ε = 6 220 L·mol⁻¹·cm⁻¹, ℓ = 1 cm). Volume réactionnel : 1,00 mL, dont 20 µL d'extrait enzymatique à "
  "0,85 mg/mL de protéines. La pente initiale vaut ΔA/Δt = −0,152 min⁻¹.\n"
  "a) Calculer la vitesse initiale en µmol·L⁻¹·min⁻¹.\n"
  "b) Calculer l'activité en unités internationales (1 UI = 1 µmol de substrat transformé par minute).\n"
  "c) Calculer l'activité spécifique en UI/mg.\n"
  "d) Exprimer l'activité en katal.",
  "a) v = |ΔA/Δt| / (ε·ℓ) = 0,152 / 6 220 = 2,444 × 10⁻⁵ mol·L⁻¹·min⁻¹ = 24,44 µmol·L⁻¹·min⁻¹.\n"
  "b) Dans 1,00 mL = 1,00 × 10⁻³ L : n = 24,44 × 10⁻³ = 2,444 × 10⁻² µmol par minute.\n"
  "   Activité de la prise d'essai = 0,02444 UI.\n"
  "c) Masse de protéines dans la cuve = 20 µL × 0,85 mg/mL = 0,017 mg.\n"
  "   Activité spécifique = 0,02444/0,017 = 1,44 UI/mg.\n"
  "d) 1 kat = 1 mol·s⁻¹, donc 1 UI = 1 µmol/min = 1,667 × 10⁻⁸ kat.\n"
  "   Activité = 0,02444 × 1,667 × 10⁻⁸ = 4,07 × 10⁻¹⁰ kat = 0,407 nkat.\n"
  "   Remarque : la pente doit être mesurée sur la portion strictement linéaire du tracé, avant que plus "
  "de 10 % du substrat ne soit consommé."),

 ("Exercice 7 — Analyse d'un mélange à deux composants",
  "Un mélange de deux chromophores X et Y est mesuré en cuve de 1,00 cm :\n"
  "A(340 nm) = 0,585 ; A(410 nm) = 0,342.\n"
  "Coefficients (L·mol⁻¹·cm⁻¹) : ε_X(340) = 6 200 ; ε_X(410) = 1 100 ; ε_Y(340) = 2 400 ; ε_Y(410) = 8 900.\n"
  "a) Écrire le système d'équations.\n"
  "b) Le résoudre par la méthode de Cramer.\n"
  "c) Discuter le conditionnement du système.",
  "a) 0,585 = 6 200·c_X + 2 400·c_Y   (à 340 nm)\n"
  "   0,342 = 1 100·c_X + 8 900·c_Y   (à 410 nm)\n"
  "b) Déterminant D = 6 200 × 8 900 − 2 400 × 1 100 = 55 180 000 − 2 640 000 = 5,254 × 10⁷.\n"
  "   D_X = 0,585 × 8 900 − 2 400 × 0,342 = 5 206,5 − 820,8 = 4 385,7 → c_X = 4 385,7/5,254×10⁷ = "
  "8,347 × 10⁻⁵ mol·L⁻¹ = 83,5 µmol·L⁻¹.\n"
  "   D_Y = 6 200 × 0,342 − 0,585 × 1 100 = 2 120,4 − 643,5 = 1 476,9 → c_Y = 1 476,9/5,254×10⁷ = "
  "2,811 × 10⁻⁵ mol·L⁻¹ = 28,1 µmol·L⁻¹.\n"
  "   Vérification : A(340) = 6 200 × 8,347×10⁻⁵ + 2 400 × 2,811×10⁻⁵ = 0,5175 + 0,0675 = 0,585 ✓\n"
  "c) Le déterminant est grand devant le produit des termes croisés, ce qui traduit des spectres bien "
  "distincts : le système est bien conditionné et l'amplification des erreurs de mesure reste modérée. Si "
  "les deux spectres étaient voisins (D proche de 0), une erreur de 1 % sur A se traduirait par une erreur "
  "de plusieurs dizaines de pour cent sur les concentrations. Règle pratique : choisir les longueurs "
  "d'onde aux maxima respectifs des deux espèces."),

 ("Exercice 8 — Efficacité de FRET et distance donneur-accepteur",
  "Un couple CFP/YFP (R₀ = 4,9 nm) est utilisé pour sonder un changement conformationnel. La durée de vie "
  "du donneur seul est τ_D = 2,60 ns ; en présence de l'accepteur, τ_DA = 1,45 ns.\n"
  "a) Calculer l'efficacité de transfert.\n"
  "b) En déduire la distance donneur-accepteur.\n"
  "c) Après addition d'un ligand, τ_DA passe à 2,10 ns. Calculer la nouvelle distance et conclure.\n"
  "d) Quelle serait l'efficacité si la distance atteignait 10 nm ?",
  "a) E = 1 − τ_DA/τ_D = 1 − 1,45/2,60 = 1 − 0,5577 = 0,442, soit 44,2 %.\n"
  "b) De E = R₀⁶/(R₀⁶+r⁶) on tire r = R₀ × ((1−E)/E)^(1/6) = 4,9 × (0,558/0,442)^(1/6) = "
  "4,9 × (1,262)^(0,1667) = 4,9 × 1,0397 = 5,09 nm.\n"
  "c) E' = 1 − 2,10/2,60 = 0,192. r' = 4,9 × (0,808/0,192)^(1/6) = 4,9 × (4,208)^(0,1667) = "
  "4,9 × 1,2686 = 6,22 nm.\n"
  "   La liaison du ligand éloigne les deux fluorophores de 5,09 à 6,22 nm, soit un écartement de "
  "1,13 nm : le senseur adopte une conformation plus ouverte. Le fait que la mesure repose sur les durées "
  "de vie (FLIM) et non sur les intensités la rend indépendante des concentrations locales et de la "
  "diaphonie spectrale.\n"
  "d) À r = 10 nm : E = 4,9⁶/(4,9⁶ + 10⁶) = 13 841/(13 841 + 1 000 000) = 0,0137, soit 1,4 %. Cette valeur "
  "est en pratique dans le bruit de mesure, ce qui justifie la limite communément retenue de 10 nm."),

 ("Exercice 9 — Exploitation d'un sensorgramme SPR",
  "Une interaction anticorps-antigène est analysée par SPR. Les ajustements donnent "
  "k_on = 3,4 × 10⁵ M⁻¹·s⁻¹ et k_off = 2,7 × 10⁻⁴ s⁻¹.\n"
  "a) Calculer le K_D et l'exprimer en nM.\n"
  "b) Calculer le temps de demi-vie du complexe.\n"
  "c) Pour une injection à 50 nM, calculer la constante de vitesse observée k_obs et le temps nécessaire "
  "pour atteindre 95 % de l'état stationnaire.\n"
  "d) Le ligand immobilisé (150 kDa) donne R_ligand = 1 200 RU. Calculer le R_max théorique pour un "
  "analyte de 25 kDa en stœchiométrie 1:1 et commenter.",
  "a) K_D = k_off/k_on = 2,7 × 10⁻⁴ / 3,4 × 10⁵ = 7,94 × 10⁻¹⁰ mol·L⁻¹ = 0,79 nM. Il s'agit d'une "
  "interaction de haute affinité, typique d'un anticorps monoclonal mature.\n"
  "b) t₁/₂ = ln 2 / k_off = 0,693/2,7 × 10⁻⁴ = 2 567 s ≈ 42,8 min.\n"
  "c) k_obs = k_on·C + k_off = 3,4 × 10⁵ × 5,0 × 10⁻⁸ + 2,7 × 10⁻⁴ = 1,70 × 10⁻² + 2,7 × 10⁻⁴ = "
  "1,727 × 10⁻² s⁻¹.\n"
  "   Pour atteindre 95 % : t = 3/k_obs = 3/1,727 × 10⁻² = 174 s ≈ 2,9 min. L'injection doit donc durer au "
  "moins 3 min pour approcher l'équilibre.\n"
  "d) R_max = (M_analyte/M_ligand) × R_ligand × n = (25/150) × 1 200 × 1 = 200 RU. Cette valeur est "
  "supérieure au seuil de 100 RU recommandé : la densité de ligand est trop élevée et expose à une "
  "limitation par transport de masse qui sous-estimerait k_on. Il conviendrait de diviser par deux ou "
  "trois la densité d'immobilisation et de porter le débit à 30–50 µL/min."),

 ("Exercice 10 — Dichroïsme circulaire : ellipticité molaire et courbe de fusion",
  "Une protéine de 18 500 g·mol⁻¹ comptant 168 résidus est étudiée à 0,150 mg/mL dans une cuve de 1,0 mm. "
  "Le signal mesuré à 222 nm vaut θ = −18,4 mdeg.\n"
  "a) Calculer la masse moléculaire moyenne par résidu (MRW).\n"
  "b) Calculer l'ellipticité molaire par résidu.\n"
  "c) Estimer le pourcentage d'hélicité.\n"
  "d) Lors de la fusion, [θ]₂₂₂ passe de −21 500 (natif) à −3 000 (déplié). À 62 °C on mesure −12 250. "
  "Calculer f_U, K et ΔG° à cette température.",
  "a) MRW = M/(n − 1) = 18 500/167 = 110,8 g·mol⁻¹ par résidu — valeur conforme à la moyenne usuelle "
  "de 110.\n"
  "b) [θ]_MRW = (θ × MRW)/(10 × ℓ × c) avec θ en mdeg, ℓ en cm et c en g/mL :\n"
  "   [θ] = (−18,4 × 110,8)/(10 × 0,10 × 1,50 × 10⁻⁴) = −2 038,7/1,50 × 10⁻⁴ = "
  "−1,359 × 10⁷ mdeg·cm²·dmol⁻¹ ... attention aux unités : en exprimant θ en degrés (−0,0184 deg), "
  "on obtient [θ] = (−0,0184 × 110,8)/(10 × 0,10 × 1,50 × 10⁻⁴) = −2,0387/1,50 × 10⁻⁴ = "
  "−13 591 deg·cm²·dmol⁻¹.\n"
  "c) % hélice ≈ ([θ]₂₂₂/−33 000) × 100 = (−13 591/−33 000) × 100 = 41,2 %. En appliquant la correction "
  "de longueur de chaîne [θ]_max = −39 500 × (1 − 2,57/n) = −39 500 × (1 − 0,0153) = −38 895, on obtient "
  "35,0 % : on retiendra une hélicité comprise entre 35 et 41 %.\n"
  "d) f_U = ([θ]_obs − [θ]_N)/([θ]_U − [θ]_N) = (−12 250 + 21 500)/(−3 000 + 21 500) = 9 250/18 500 = 0,500.\n"
  "   f_U = 0,5 exactement : 62 °C est donc le Tm de la protéine. K = f_U/(1−f_U) = 1 et "
  "ΔG° = −RT ln K = −8,314 × 335,15 × ln 1 = 0 J·mol⁻¹.\n"
  "   Ce résultat illustre la définition thermodynamique du Tm : température à laquelle les états natif "
  "et déplié sont équiprobables."),
]

# =============================================================================
# TD — PARTIE C : 20 QCM (5 propositions, 1 seule juste)
# index de la bonne reponse = 0-based
# =============================================================================
QCM = [
 ("Dans la loi de Beer-Lambert A = ε·ℓ·c, le coefficient ε dépend :",
  ["de la longueur d'onde, du solvant, du pH et de la température",
   "uniquement de la concentration de l'analyte",
   "uniquement du trajet optique de la cuve",
   "de l'intensité de la source lumineuse",
   "du volume total de la solution"], 0,
  "ε est une propriété intrinsèque de l'espèce absorbante à une longueur d'onde donnée ; il varie avec le "
  "solvant, le pH (forme protonée/déprotonée) et la température, mais jamais avec c, ℓ ou I₀."),

 ("L'optimum photométrique théorique correspond à une absorbance de :",
  ["0,434 (T = 36,8 %)", "0,100 (T = 79,4 %)", "1,000 (T = 10 %)", "0,200 (T = 63,1 %)",
   "2,000 (T = 1 %)"], 0,
  "La minimisation de Δc/c = 0,4343·ΔT/(T·A) donne A = 1/ln 10 = 0,4343, soit T = 1/e = 36,8 %."),

 ("Une cuve en polystyrène ne peut pas être utilisée pour un dosage d'ADN à 260 nm parce que :",
  ["le polystyrène absorbe fortement en dessous de 340 nm",
   "le polystyrène réagit chimiquement avec l'ADN",
   "sa longueur de trajet optique n'est pas de 1 cm",
   "elle diffuse la lumière visible",
   "elle est incompatible avec les tampons Tris"], 0,
  "La transparence du polystyrène commence vers 340 nm ; à 260 nm son absorbance propre est supérieure à 2. "
  "Le quartz (190–2 500 nm) est obligatoire en UV."),

 ("Un ratio A₂₆₀/A₂₃₀ de 0,95 sur un extrait d'ADN indique le plus probablement :",
  ["une contamination par des sels chaotropiques, de l'EDTA ou du phénol",
   "un ADN de très haute pureté",
   "une contamination protéique exclusive",
   "une dégradation complète de l'ADN",
   "une erreur de longueur d'onde de l'appareil"], 0,
  "Le ratio A₂₆₀/A₂₃₀ attendu est de 2,0 à 2,2. Une valeur inférieure à 1,8 traduit la présence de "
  "composés absorbant à 230 nm : guanidine, EDTA, glucides, phénol, TRIzol®."),

 ("Le facteur de conversion utilisé pour l'ARN à 260 nm est :",
  ["40 µg·mL⁻¹ pour A₂₆₀ = 1", "50 µg·mL⁻¹", "33 µg·mL⁻¹", "20 µg·mL⁻¹", "100 µg·mL⁻¹"], 0,
  "Les facteurs à retenir : ADN double brin 50, ADN simple brin et oligonucléotides 33, ARN 40 µg·mL⁻¹ "
  "pour une absorbance unitaire sur 1 cm."),

 ("La méthode de Bradford est incompatible avec :",
  ["les détergents tels que le SDS et le Triton X-100",
   "le dithiothréitol (DTT)", "l'EDTA", "le β-mercaptoéthanol", "le chlorure de sodium"], 0,
  "Les détergents se lient au Coomassie G-250 et provoquent une coloration parasite dès 0,01 % de SDS. "
  "Bradford tolère en revanche parfaitement les agents réducteurs et l'EDTA."),

 ("Pour doser une protéine dans un tampon contenant 2 % de SDS, la méthode de choix est :",
  ["le BCA", "le Bradford", "l'absorbance à 280 nm", "le Lowry", "la mesure de DO₆₀₀"], 0,
  "Le BCA tolère le SDS jusqu'à 5 %, le Triton X-100 et l'urée 6 M. Il faut en revanche se méfier des "
  "agents réducteurs, qui réduisent directement le Cu²⁺."),

 ("Le tryptophane et la tyrosine ont pour coefficients ε₂₈₀ respectifs :",
  ["5 500 et 1 490 L·mol⁻¹·cm⁻¹", "1 490 et 5 500 L·mol⁻¹·cm⁻¹", "6 220 et 125 L·mol⁻¹·cm⁻¹",
   "15 400 et 9 600 L·mol⁻¹·cm⁻¹", "33 000 et 18 000 L·mol⁻¹·cm⁻¹"], 0,
  "Valeurs de la relation d'Edelhoch-Pace : Trp 5 500, Tyr 1 490 et cystine 125 L·mol⁻¹·cm⁻¹ à 280 nm en "
  "chlorure de guanidinium 6 M."),

 ("La règle de Kasha énonce que :",
  ["l'émission de fluorescence provient toujours du niveau vibrationnel le plus bas de S₁",
   "la fluorescence a toujours lieu à une longueur d'onde inférieure à celle de l'excitation",
   "le rendement quantique est toujours égal à 1",
   "la durée de vie de fluorescence est indépendante de la température",
   "l'intensité de fluorescence est proportionnelle à l'absorbance quelle que soit sa valeur"], 0,
  "Conséquence pratique majeure : le spectre d'émission ne dépend pas de la longueur d'onde d'excitation "
  "choisie, seule son intensité en dépend."),

 ("Le décalage de Stokes correspond à :",
  ["l'écart entre les maxima d'excitation et d'émission, dû à la relaxation vibrationnelle",
   "la perte de signal par photoblanchiment",
   "l'extinction de fluorescence par l'oxygène dissous",
   "la diffusion Raman du solvant",
   "la différence entre absorbance et transmittance"], 0,
  "L'énergie dissipée sous forme vibrationnelle avant l'émission fait que λ_em > λ_ex. Un grand décalage "
  "facilite la séparation optique par filtres."),

 ("Le couple excitation/émission du DAPI est approximativement :",
  ["358 / 461 nm", "495 / 519 nm", "488 / 507 nm", "518 / 605 nm", "587 / 610 nm"], 0,
  "358/461 nm pour le DAPI (bleu) ; 495/519 pour le FITC ; 488/507 pour l'EGFP ; 518/605 pour le bromure "
  "d'éthidium ; 587/610 pour mCherry."),

 ("L'effet de filtre interne en fluorimétrie se manifeste par :",
  ["une courbure puis une décroissance du signal quand la concentration augmente",
   "un déplacement du maximum d'émission vers le bleu",
   "une augmentation linéaire du signal sans limite",
   "une disparition du décalage de Stokes",
   "une augmentation du rendement quantique"], 0,
  "L'absorption du faisceau d'excitation par les couches antérieures (filtre primaire) puis la "
  "réabsorption de l'émission (filtre secondaire) réduisent le signal. Règle : travailler à A < 0,05."),

 ("L'efficacité de FRET dépend de la distance selon une loi en :",
  ["r⁻⁶", "r⁻¹", "r⁻²", "r⁻³", "e⁻ʳ"], 0,
  "E = R₀⁶/(R₀⁶ + r⁶). Cette dépendance en puissance sixième confère au FRET son extrême sensibilité "
  "dans la fenêtre 2–10 nm."),

 ("Le rayon de Förster R₀ est défini comme la distance pour laquelle :",
  ["l'efficacité de transfert vaut 50 %", "l'efficacité de transfert vaut 100 %",
   "le transfert devient nul", "le donneur cesse d'absorber",
   "les spectres du donneur et de l'accepteur se croisent"], 0,
  "Par définition E(R₀) = 0,5. R₀ vaut typiquement 2 à 9 nm et dépend de κ², n, Φ_D et de l'intégrale de "
  "recouvrement J(λ)."),

 ("Un spectre de dichroïsme circulaire présentant deux minima à 208 et 222 nm est caractéristique :",
  ["d'une structure en α-hélice", "d'un feuillet β antiparallèle", "d'une pelote statistique",
   "d'une hélice de polyproline II", "d'un acide nucléique de forme B"], 0,
  "Le doublet 208/222 nm avec maximum positif à 192 nm est la signature canonique de l'α-hélice ; le "
  "feuillet β donne un minimum unique vers 217–218 nm."),

 ("En dichroïsme circulaire dans l'UV lointain, le tampon recommandé est :",
  ["le phosphate de sodium 10 mM", "le Tris-HCl 50 mM", "le HEPES 100 mM",
   "le tampon phosphate salin PBS avec 150 mM de NaCl", "le tampon carbonate 100 mM"], 0,
  "Tris, HEPES et surtout les ions chlorure absorbent fortement en dessous de 200 nm et saturent le "
  "détecteur (HT > 600 V). Le phosphate faiblement concentré est transparent."),

 ("Au point de fusion Tm d'une protéine, on a :",
  ["f_U = 0,5, K = 1 et ΔG° = 0", "f_U = 1 et ΔG° maximal", "f_U = 0 et K = 0",
   "ΔH = 0 et ΔS = 0", "l'ellipticité à 222 nm est nulle"], 0,
  "Le Tm est par définition la température où les états natif et déplié sont équiprobables, d'où K = 1 et "
  "ΔG° = −RT ln 1 = 0."),

 ("En SPR, une réponse de 1 RU correspond approximativement à :",
  ["1 pg·mm⁻² de matière fixée à la surface", "1 ng·mm⁻²", "1 µg·mm⁻²",
   "1 molécule par µm²", "1 % de variation de l'angle de résonance"], 0,
  "1 RU ≈ 10⁻⁶ unité d'indice de réfraction ≈ 1 pg·mm⁻². Cette équivalence permet d'estimer la "
  "stœchiométrie d'un complexe."),

 ("La constante de dissociation à l'équilibre en SPR se calcule par :",
  ["K_D = k_off/k_on", "K_D = k_on/k_off", "K_D = k_on × k_off", "K_D = ln 2/k_off",
   "K_D = R_max/R_eq"], 0,
  "K_D = k_off/k_on, exprimée en mol·L⁻¹. Attention : K_A = 1/K_D. Le temps de demi-vie du complexe vaut "
  "quant à lui ln 2/k_off."),

 ("Pour quantifier 5 ng/µL d'ADN double brin dans un lysat contenant des nucléotides libres, la méthode "
  "la plus appropriée est :",
  ["la fluorimétrie avec un intercalant spécifique du dsDNA (PicoGreen, Qubit™)",
   "la mesure de A₂₆₀ au spectrophotomètre à cuve",
   "la mesure de A₂₈₀", "le dosage BCA", "le dichroïsme circulaire"], 0,
  "L'absorbance à 260 nm compte indistinctement l'ADN, l'ARN et les nucléotides libres, et sa limite de "
  "détection (2 ng/µL) est trop proche de la valeur cible. Les intercalants fluorescents sont spécifiques "
  "du duplex et descendent à 0,01 ng/µL."),
]

BAREME_QCM = ("Barème du QCM : 20 questions à réponse unique. Réponse juste : +1 point. Réponse fausse : "
              "−0,25 point (pénalité anti-hasard). Absence de réponse : 0 point. Note plancher fixée à 0. "
              "Note du QCM ramenée sur 20. Durée conseillée : 30 minutes, soit 90 secondes par question. "
              "Documents et calculatrice programmable non autorisés ; calculatrice simple tolérée.")

BAREME_TD = [
 ("Partie A — Questions de synthèse", "10 questions × 2 points", "20 points",
  "Exactitude scientifique 50 % · structure et rigueur de l'argumentation 30 % · usage du vocabulaire "
  "normalisé et des unités SI 20 %."),
 ("Partie B — Exercices de calcul", "10 exercices × 4 points", "40 points",
  "Formule littérale posée 1 pt · application numérique avec unités 1,5 pt · chiffres significatifs et "
  "arrondi 0,5 pt · interprétation critique du résultat 1 pt. Toute valeur numérique sans unité est "
  "sanctionnée de 0,5 pt."),
 ("Partie C — QCM", "20 questions × 1 point (−0,25 si faux)", "20 points",
  "Correction automatisée ; discussion collective des distracteurs en séance."),
 ("Total", "—", "80 points ramenés à 20", "Note de TD comptant pour 20 % de la note du module."),
]

# =============================================================================
# TP — 3 seances dimensionnees pour 5 binomes (10 etudiants)
# =============================================================================
TP = [
 {
  "num": 1,
  "titre": "Validation de la loi de Beer-Lambert et dosage protéique par la méthode de Bradford",
  "duree": "3 heures",
  "objectifs": [
    "Vérifier expérimentalement la linéarité de la loi de Beer-Lambert et délimiter son domaine de validité.",
    "Qualifier un spectrophotomètre (exactitude en longueur d'onde, ligne de base, répétabilité).",
    "Construire une droite d'étalonnage BSA et en extraire pente, R², LD et LQ.",
    "Doser une protéine inconnue et exprimer le résultat avec son incertitude élargie.",
  ],
  "materiel_commun": [
    ("Spectrophotomètre UV-visible double faisceau (ou 5 monofaisceaux)", "1 par binôme + 1 de secours"),
    ("Cuves en quartz 1 cm appariées", "2 par binôme"),
    ("Cuves jetables en polystyrène 1 cm", "20 par binôme"),
    ("Micropipettes P20, P200, P1000 étalonnées", "1 jeu par binôme"),
    ("Cônes stériles à filtre", "1 boîte de chaque par binôme"),
    ("Tubes Eppendorf 1,5 mL et portoirs", "40 par binôme"),
    ("Vortex", "1 pour 2 binômes"),
    ("Balance analytique 0,1 mg", "1 commune"),
    ("Fioles jaugées 25 et 50 mL, classe A", "2 par binôme"),
    ("Chronomètre", "1 par binôme"),
    ("Papier optique non pelucheux", "1 boîte commune"),
  ],
  "reactifs": [
    ("Réactif de Bradford (Coomassie G-250 prêt à l'emploi)", "50 mL par binôme", "250 mL + 50 mL de réserve"),
    ("BSA de qualité analytique, solution mère 1,00 mg/mL en PBS", "5 mL par binôme", "25 mL"),
    ("Tampon PBS 1× pH 7,4 (137 mM NaCl, 2,7 mM KCl, 10 mM Na₂HPO₄, 1,8 mM KH₂PO₄)", "100 mL par binôme",
     "500 mL"),
    ("Dichromate de potassium 60 mg/L dans H₂SO₄ 0,005 M (étalon photométrique)", "10 mL par binôme", "50 mL"),
    ("Solution protéique inconnue X (concentration comprise entre 0,2 et 1,2 mg/mL)", "2 mL par binôme",
     "5 flacons codés X1 à X5"),
    ("Eau ultrapure type I (18,2 MΩ·cm)", "500 mL par binôme", "3 L"),
  ],
  "securite": [
    "Le réactif de Bradford contient de l'acide phosphorique et du méthanol : port obligatoire de la blouse, "
    "des lunettes de protection et de gants nitrile ; manipulation sous hotte pour le transvasement du flacon mère.",
    "Le dichromate de potassium est cancérogène de catégorie 1B et sensibilisant : solution préparée par "
    "l'enseignant, distribuée en aliquotes de 10 mL, collectée intégralement dans le bidon « métaux lourds ».",
    "Ne jamais évacuer le Coomassie dans l'évier : bidon « solvants organiques colorés ».",
    "Les cuves en quartz sont fragiles et coûteuses (environ 150 € pièce) : ne jamais les rincer à la brosse, "
    "ne pas toucher les faces optiques.",
  ],
  "protocole": [
    ("Étape 1 — Qualification de l'instrument (25 min)",
     ["Allumer le spectrophotomètre et laisser stabiliser 20 min lampes allumées.",
      "Enregistrer une ligne de base à blanc entre 200 et 800 nm avec les deux cuves de quartz remplies "
      "d'eau ultrapure ; noter le bruit crête à crête et la dérive.",
      "Mesurer l'absorbance de la solution de dichromate à 257 nm ; comparer à la valeur certifiée "
      "A = 0,865 ± 0,009 ; calculer l'écart relatif et conclure sur l'exactitude photométrique.",
      "Mesurer dix fois consécutivement la même cuve sans la déplacer, puis dix fois en la retirant et la "
      "replaçant ; calculer les deux écarts types et interpréter la contribution du positionnement."]),
    ("Étape 2 — Vérification du domaine de linéarité (35 min)",
     ["À partir de la solution mère de BSA à 1,00 mg/mL, préparer par dilutions successives dans le PBS une "
      "série de six solutions à 0,05 ; 0,10 ; 0,25 ; 0,50 ; 0,75 et 1,00 mg/mL (volume final 1,0 mL chacune).",
      "Mesurer A₂₈₀ de chaque solution en cuve de quartz, blanc réalisé sur le PBS.",
      "Tracer A₂₈₀ = f(C) ; identifier la zone linéaire et la concentration à partir de laquelle un écart "
      "supérieur à 5 % apparaît.",
      "Diluer au demi la solution la plus concentrée et vérifier que l'absorbance mesurée est bien la "
      "moitié de la valeur attendue ; conclure sur la déviation à forte absorbance."]),
    ("Étape 3 — Gamme d'étalonnage Bradford (45 min)",
     ["Préparer dans des tubes Eppendorf sept points de gamme dans le PBS : 0 ; 2,5 ; 5,0 ; 7,5 ; 10,0 ; "
      "15,0 et 20,0 µg/mL, volume 100 µL par tube.",
      "Ajouter 1,0 mL de réactif de Bradford dans chaque tube, vortexer 3 s, déclencher le chronomètre.",
      "Après exactement 10 min à température ambiante, lire A₅₉₅ contre le blanc (point à 0 µg/mL) en "
      "cuves de polystyrène.",
      "Réaliser trois répétitions indépendantes de la gamme complète — et non trois lectures du même tube.",
      "Tracer la droite, calculer la pente, l'ordonnée à l'origine, R², s_y/x, LD et LQ."]),
    ("Étape 4 — Dosage de l'inconnu X (30 min)",
     ["Préparer trois dilutions de l'inconnu (1/10, 1/50 et 1/100) dans le PBS.",
      "Traiter chaque dilution en triplicat selon le protocole Bradford ci-dessus.",
      "Ne retenir que les dilutions dont l'absorbance tombe dans la gamme d'étalonnage.",
      "Calculer la concentration, la moyenne, l'écart type, le coefficient de variation et l'incertitude "
      "élargie à k = 2.",
      "Comparer le résultat obtenu à celui d'un dosage A₂₈₀ direct de l'inconnu et discuter l'écart."]),
  ],
  "resultats": [
    "Tableau de qualification instrumentale : bruit, dérive, écart photométrique, répétabilité.",
    "Graphe A₂₈₀ = f(C) avec identification du domaine linéaire.",
    "Droite d'étalonnage Bradford avec barres d'erreur, équation, R², LD et LQ.",
    "Résultat final : C_X = (valeur ± incertitude élargie) mg/mL, méthode et étalon précisés.",
  ],
  "questions": [
    "Pourquoi la gamme d'étalonnage doit-elle être préparée dans le même tampon que l'échantillon ?",
    "Le point à 20 µg/mL s'écarte systématiquement de la droite. Deux explications possibles ? Comment "
    "trancher expérimentalement ?",
    "Comparez le résultat Bradford et le résultat A₂₈₀ pour l'inconnu. Quelle valeur retenez-vous, et sur "
    "quel argument ?",
    "Quelle serait la conséquence sur la droite d'étalonnage d'une erreur systématique de +5 % de la P200 "
    "utilisée pour les étalons ?",
    "Justifiez le choix des cuves de polystyrène à 595 nm alors que le quartz est imposé à 280 nm.",
  ],
  "organisation": ("5 binômes travaillent en parallèle sur 5 postes identiques. Chaque binôme reçoit un "
                   "inconnu codé différent (X1 à X5), ce qui interdit la copie de résultats et permet une "
                   "mise en commun finale : la comparaison des cinq droites d'étalonnage illustre la "
                   "reproductibilité inter-opérateurs. Les 20 dernières minutes sont consacrées à la "
                   "restitution collective au tableau, chaque binôme reportant sa pente et son R²."),
 },

 {
  "num": 2,
  "titre": "Quantification et contrôle qualité d'un extrait d'ADN génomique",
  "duree": "3 heures",
  "objectifs": [
    "Mesurer un spectre UV complet 220–350 nm et l'interpréter qualitativement.",
    "Quantifier un ADN par A₂₆₀ et calculer les ratios de pureté.",
    "Diagnostiquer une contamination et mettre en œuvre une repurification.",
    "Comparer la quantification UV et la quantification fluorimétrique sur le même échantillon.",
  ],
  "materiel_commun": [
    ("Spectrophotomètre micro-volume (Nanodrop/DeNovix) ou spectrophotomètre UV avec microcuve 50 µL",
     "1 pour 2 binômes"),
    ("Fluorimètre de paillasse (Qubit™ ou équivalent)", "1 commun"),
    ("Microcentrifugeuse réfrigérée 15 000 g", "1 pour 2 binômes"),
    ("Bloc chauffant 37 et 65 °C", "1 commun"),
    ("Micropipettes P2, P20, P200, P1000", "1 jeu par binôme"),
    ("Cuve d'électrophorèse horizontale + générateur", "1 commune"),
    ("Système d'imagerie de gel (transilluminateur bleu)", "1 commun"),
    ("Vortex, portoirs, glace pilée", "par binôme"),
  ],
  "reactifs": [
    ("Extrait d'ADN génomique « échantillon A » (pur, ≈ 200 ng/µL)", "50 µL par binôme", "5 aliquotes"),
    ("Extrait d'ADN génomique « échantillon B » (contaminé protéines/phénol)", "50 µL par binôme",
     "5 aliquotes"),
    ("Extrait d'ADN génomique « échantillon C » (contaminé sels/guanidine)", "50 µL par binôme",
     "5 aliquotes"),
    ("Tampon TE 1× (Tris-HCl 10 mM, EDTA 1 mM, pH 8,0)", "10 mL par binôme", "60 mL"),
    ("Acétate de sodium 3 M pH 5,2", "1 mL par binôme", "10 mL"),
    ("Éthanol absolu et éthanol 70 % refroidis à −20 °C", "10 mL de chaque par binôme", "100 mL"),
    ("RNase A 10 mg/mL sans DNase", "50 µL par binôme", "0,5 mL"),
    ("Kit de dosage fluorimétrique dsDNA + étalons", "10 dosages par binôme", "1 kit 100 tests"),
    ("Agarose, tampon TAE 1×, agent intercalant peu toxique (GelRed®), marqueur de taille 1 kb",
     "commun", "1 gel de 20 puits"),
  ],
  "securite": [
    "Le tampon TE contient de l'EDTA : irritant, port de gants.",
    "L'éthanol est inflammable : pas de flamme, stockage au congélateur antidéflagrant.",
    "L'agent intercalant, même de nouvelle génération, est manipulé avec gants et blouse ; le gel usagé "
    "part dans le bidon dédié.",
    "Le transilluminateur à LED bleues remplace l'UV : pas de risque cutané ni oculaire, mais le port des "
    "lunettes ambrées reste requis.",
    "Les échantillons d'ADN sont maintenus dans la glace pendant toute la séance.",
  ],
  "protocole": [
    ("Étape 1 — Spectres et ratios des trois échantillons (40 min)",
     ["Nettoyer les piédestaux du micro-spectrophotomètre à l'eau ultrapure puis à sec.",
      "Réaliser le blanc avec 1,5 µL de tampon TE.",
      "Déposer 1,5 µL de chaque échantillon (A, B, C) et enregistrer le spectre complet 220–350 nm.",
      "Relever pour chacun A₂₃₀, A₂₆₀, A₂₈₀, A₃₂₀ et les deux ratios ; réaliser un duplicat sur un nouveau "
      "dépôt et vérifier que l'écart reste inférieur à 5 %.",
      "Superposer les trois spectres normalisés à A₂₆₀ et identifier visuellement la nature de chaque "
      "contamination (épaulement à 280 nm ou pic à 230 nm)."]),
    ("Étape 2 — Calculs de quantification (20 min)",
     ["Corriger toutes les valeurs de A₃₂₀.",
      "Calculer la concentration en ng/µL avec le facteur 50 et le facteur de dilution.",
      "Calculer la quantité totale disponible dans les 50 µL d'aliquote.",
      "Estimer, pour l'échantillon le plus contaminé, la surestimation induite par le contaminant en "
      "comparant à la valeur fluorimétrique obtenue à l'étape 4."]),
    ("Étape 3 — Repurification de l'échantillon contaminé (50 min)",
     ["Traiter 40 µL de l'échantillon B par 1 µL de RNase A, 30 min à 37 °C.",
      "Ajouter 0,1 volume d'acétate de sodium 3 M pH 5,2 puis 2,5 volumes d'éthanol absolu à −20 °C ; "
      "homogénéiser par inversion et incuber 20 min à −20 °C.",
      "Centrifuger 15 min à 15 000 g et 4 °C ; éliminer délicatement le surnageant.",
      "Laver le culot deux fois avec 500 µL d'éthanol 70 % froid, centrifugation 5 min à 15 000 g.",
      "Sécher le culot 10 min à l'air (ne pas dessécher) et reprendre dans 40 µL de TE.",
      "Refaire le spectre complet et recalculer les ratios ; quantifier le rendement de récupération."]),
    ("Étape 4 — Quantification fluorimétrique comparative (25 min)",
     ["Préparer la solution de travail du kit (1 µL de réactif pour 199 µL de tampon) en quantité "
      "suffisante pour les étalons et les échantillons.",
      "Étalonner l'appareil avec les deux étalons fournis.",
      "Doser 2 µL de chaque échantillon (A, B avant et après purification, C) en double.",
      "Reporter dans un tableau les valeurs UV et fluorimétriques et calculer l'écart relatif."]),
    ("Étape 5 — Contrôle d'intégrité par électrophorèse (30 min)",
     ["Couler un gel d'agarose 0,8 % en TAE 1× contenant l'agent intercalant.",
      "Déposer 200 ng de chaque échantillon avec le tampon de charge, plus le marqueur de taille.",
      "Migrer 40 min à 100 V.",
      "Photographier le gel et conclure : un ADN génomique intègre apparaît en une bande unique de haut "
      "poids moléculaire au-dessus de 20 kb, une traînée signant une dégradation."]),
  ],
  "resultats": [
    "Planche des trois spectres superposés normalisés à A₂₆₀.",
    "Tableau comparatif : A₂₃₀, A₂₆₀, A₂₈₀, A₃₂₀, ratios, concentration UV et concentration fluorimétrique.",
    "Bilan de la repurification : ratios avant/après, rendement de récupération en pourcentage.",
    "Photographie du gel annotée avec conclusion sur l'intégrité.",
  ],
  "questions": [
    "Pourquoi la concentration mesurée par UV est-elle systématiquement supérieure à la concentration "
    "fluorimétrique sur l'échantillon B ?",
    "Un ratio A₂₆₀/A₂₈₀ de 1,80 garantit-il que l'ADN est utilisable en PCR ? Argumentez.",
    "La repurification a-t-elle amélioré les deux ratios ? Si un seul s'est amélioré, quelle en est la "
    "cause probable ?",
    "Calculez le rendement de récupération et proposez deux causes de perte pendant la précipitation.",
    "Quel contrôle supplémentaire réaliseriez-vous avant d'envoyer cet ADN en séquençage haut débit ?",
  ],
  "organisation": ("Les 5 binômes se partagent deux micro-spectrophotomètres selon un ordre de passage "
                   "affiché ; pendant l'attente, ils réalisent la précipitation éthanolique, qui comporte "
                   "des temps d'incubation. Le fluorimètre et la cuve d'électrophorèse sont mutualisés. "
                   "Chaque binôme reçoit les trois échantillons A, B et C préparés par l'enseignant à "
                   "partir d'un même ADN mère volontairement contaminé de façon contrôlée, ce qui permet "
                   "une comparaison inter-binômes rigoureuse."),
 },

 {
  "num": 3,
  "titre": "Spectrofluorimétrie : titration par le SYBR Green I, décalage de Stokes et introduction au FRET",
  "duree": "3 heures",
  "objectifs": [
    "Enregistrer et interpréter des spectres d'excitation et d'émission ; mesurer un décalage de Stokes.",
    "Établir une courbe d'étalonnage fluorimétrique de l'ADN et comparer sa sensibilité à celle de l'UV.",
    "Mettre en évidence expérimentalement l'effet de filtre interne.",
    "Observer une extinction de fluorescence de type FRET et estimer une efficacité de transfert.",
  ],
  "materiel_commun": [
    ("Spectrofluorimètre à double monochromateur", "1 commun, piloté en rotation"),
    ("Lecteur de microplaques à fluorescence (filtres 485/520 nm)", "1 pour 2 binômes"),
    ("Microplaques noires à fond plat 96 puits", "1 par binôme"),
    ("Cuve en quartz 4 faces polies, 1 cm", "2 communes"),
    ("Micropipettes P10, P100, P1000 et multicanaux 8 voies", "1 jeu par binôme"),
    ("Tubes ambrés 1,5 mL (protection de la lumière)", "20 par binôme"),
    ("Vortex, portoirs, papier aluminium", "par binôme"),
  ],
  "reactifs": [
    ("SYBR Green I 10 000× dans le DMSO", "10 µL par binôme", "1 aliquote de 100 µL"),
    ("ADN de thymus de veau ou ADN λ, solution mère 100 µg/mL", "500 µL par binôme", "3 mL"),
    ("Tampon TE 1× pH 8,0", "50 mL par binôme", "300 mL"),
    ("Fluorescéine 1 µM en tampon borate pH 9,0", "5 mL par binôme", "30 mL"),
    ("Solution de fluorescéine concentrée 100 µM (pour l'effet de filtre interne)", "2 mL par binôme",
     "10 mL"),
    ("Iodure de potassium 1 M (extincteur collisionnel)", "2 mL par binôme", "10 mL"),
    ("Chlorure de potassium 1 M (contrôle de force ionique)", "2 mL par binôme", "10 mL"),
    ("Couple FRET pédagogique : oligonucléotide double marqué FAM/BHQ-1 (100 nM) + oligonucléotide "
     "complémentaire non marqué", "50 µL de chaque par binôme", "0,5 mL"),
    ("DNase I 1 U/µL et son tampon", "10 µL par binôme", "0,1 mL"),
  ],
  "securite": [
    "Le SYBR Green I est un intercalant de l'ADN : potentiellement mutagène, il est manipulé avec gants et "
    "en tubes ambrés ; tous les déchets partent dans le bidon « intercalants ».",
    "Le DMSO facilite le passage transcutané des solutés : double gantage lors de la manipulation du stock "
    "10 000×.",
    "Les solutions fluorescentes sont conservées à l'abri de la lumière ; le photoblanchiment est une "
    "source majeure d'erreur.",
    "Ne jamais regarder directement la sortie du monochromateur d'excitation, lampe xénon de forte "
    "puissance émettant dans l'UV.",
  ],
  "protocole": [
    ("Étape 1 — Spectres d'excitation et d'émission de la fluorescéine (30 min)",
     ["Remplir la cuve 4 faces avec 2 mL de fluorescéine 1 µM ; réaliser le blanc avec le tampon borate.",
      "Enregistrer le spectre d'émission avec λ_ex = 470 nm, balayage 480–620 nm, fentes 5 nm.",
      "Enregistrer le spectre d'excitation avec λ_em fixée au maximum trouvé, balayage 400–510 nm.",
      "Relever λ_ex,max et λ_em,max, calculer le décalage de Stokes en nm puis en cm⁻¹.",
      "Répéter l'acquisition d'émission avec λ_ex = 450 puis 490 nm et vérifier la règle de Kasha : la "
      "forme et la position du spectre d'émission ne doivent pas changer."]),
    ("Étape 2 — Mise en évidence de l'effet de filtre interne (25 min)",
     ["Préparer en microplaque noire une série de dilutions de fluorescéine : 0,01 ; 0,1 ; 1 ; 5 ; 10 ; 25 ; "
      "50 et 100 µM, 200 µL par puits, en triplicat.",
      "Lire l'intensité de fluorescence (485/520 nm) puis, sur une plaque transparente parallèle, "
      "l'absorbance à 490 nm.",
      "Tracer F = f(C) en échelle linéaire et repérer la concentration à partir de laquelle la réponse "
      "décroche, puis celle à partir de laquelle elle décroît.",
      "Corréler ce décrochage avec la valeur de l'absorbance : vérifier que la linéarité cesse au-delà de "
      "A ≈ 0,05."]),
    ("Étape 3 — Courbe d'étalonnage de l'ADN au SYBR Green I (45 min)",
     ["Préparer 10 mL de solution de travail SYBR Green I au 1/10 000 dans le TE (à l'abri de la lumière).",
      "Préparer en plaque noire une gamme d'ADN : 0 ; 0,5 ; 1 ; 2,5 ; 5 ; 10 ; 25 ; 50 et 100 ng/mL, "
      "100 µL par puits, en triplicat.",
      "Ajouter 100 µL de solution de travail SYBR dans chaque puits, agiter 30 s à l'obscurité, incuber "
      "5 min.",
      "Lire à 485/520 nm ; tracer la droite d'étalonnage et calculer LD et LQ.",
      "Doser deux échantillons inconnus fournis et comparer avec la valeur obtenue par A₂₆₀ sur les mêmes "
      "échantillons.",
      "Conclure quantitativement sur le gain de sensibilité de la fluorimétrie par rapport à l'UV."]),
    ("Étape 4 — Quenching collisionnel : tracé de Stern-Volmer (25 min)",
     ["Préparer huit puits contenant 100 µL de fluorescéine 1 µM.",
      "Ajouter des volumes croissants de KI 1 M (0 à 200 mM final), en compensant la force ionique par "
      "du KCl 1 M de manière à maintenir [K⁺] constante.",
      "Lire l'intensité de fluorescence et tracer F₀/F en fonction de [I⁻].",
      "Déterminer la constante de Stern-Volmer K_SV par régression linéaire et discuter la nature "
      "collisionnelle ou statique du quenching observé."]),
    ("Étape 5 — Démonstration du FRET par sonde FAM/BHQ-1 (30 min)",
     ["Répartir en plaque noire, en triplicat : (i) sonde FAM/BHQ seule ; (ii) sonde + oligonucléotide "
      "complémentaire ; (iii) sonde + DNase I ; (iv) tampon seul.",
      "Incuber 15 min à 37 °C à l'obscurité.",
      "Lire la fluorescence à 485/520 nm.",
      "Interpréter : la sonde intacte présente une fluorescence faible car le quencher BHQ-1 est à moins de "
      "2 nm du FAM ; l'hydrolyse par la DNase sépare les deux marqueurs et restaure le signal.",
      "Estimer l'efficacité de transfert par E = 1 − F_sonde/F_hydrolysée et commenter la valeur obtenue."]),
  ],
  "resultats": [
    "Spectres d'excitation et d'émission superposés avec décalage de Stokes annoté.",
    "Courbe F = f(C) de la fluorescéine montrant le domaine linéaire et l'effet de filtre interne.",
    "Droite d'étalonnage SYBR/ADN avec LD, LQ et comparaison chiffrée à la méthode A₂₆₀.",
    "Tracé de Stern-Volmer avec K_SV et coefficient de détermination.",
    "Histogramme des quatre conditions FRET avec efficacité de transfert estimée.",
  ],
  "questions": [
    "Pourquoi utilise-t-on des microplaques noires et non transparentes en fluorimétrie ?",
    "Le spectre d'émission change-t-il lorsque l'on modifie λ_ex ? Quelle règle cela illustre-t-il ?",
    "Quel gain de limite de détection obtenez-vous entre le dosage A₂₆₀ et le dosage SYBR ? Exprimez-le en "
    "facteur multiplicatif.",
    "La droite de Stern-Volmer est-elle linéaire ? Une courbure vers le haut signerait quel phénomène ?",
    "Dans l'expérience FRET, pourquoi la condition « sonde + oligonucléotide complémentaire » est-elle un "
    "contrôle indispensable ?",
    "Proposez une modification du protocole permettant de mesurer l'efficacité de FRET par photoblanchiment "
    "de l'accepteur.",
  ],
  "organisation": ("Le spectrofluorimètre étant un instrument unique et coûteux, l'étape 1 est réalisée en "
                   "rotation par créneaux de 12 min par binôme (60 min au total), pendant que les autres "
                   "binômes conduisent les étapes 2 à 4 en microplaques sur les lecteurs partagés. L'étape 5 "
                   "est menée simultanément par les 5 binômes, chacun disposant de sa propre plaque. La "
                   "dernière demi-heure est consacrée à la mise en commun : les cinq droites SYBR sont "
                   "reportées sur un même graphe projeté afin de discuter la reproductibilité "
                   "inter-opérateurs et les sources de variabilité."),
 },
]

GRILLE_TP = [
 ("Préparation et connaissance du protocole (interrogation orale d'entrée)", "3 points"),
 ("Respect des consignes d'hygiène et de sécurité, tenue de la paillasse", "2 points"),
 ("Maîtrise gestuelle : pipetage, manipulation des cuves, dilutions", "3 points"),
 ("Cahier de laboratoire : traçabilité, notation en temps réel, lots et numéros de série", "2 points"),
 ("Qualité des données brutes : répétabilité, R², cohérence des triplicats", "4 points"),
 ("Traitement des données : calculs, unités, chiffres significatifs, incertitudes", "3 points"),
 ("Compte rendu : structure IMRaD, figures légendées, discussion critique", "3 points"),
 ("Total", "20 points"),
]

# =============================================================================
# BIBLIOGRAPHIE — norme APA 7e edition
# =============================================================================
BIBLIO = [
 "Alberts, B., Heald, R., Johnson, A., Morgan, D., Raff, M., Roberts, K., & Walter, P. (2022). "
 "Molecular biology of the cell (7ᵉ éd.). W. W. Norton & Company.",

 "Bradford, M. M. (1976). A rapid and sensitive method for the quantitation of microgram quantities of "
 "protein utilizing the principle of protein-dye binding. Analytical Biochemistry, 72(1-2), 248-254. "
 "https://doi.org/10.1016/0003-2697(76)90527-3",

 "de Duve, C. (1971). Tissue fractionation: Past and present. The Journal of Cell Biology, 50(1), 20D-55D. "
 "https://doi.org/10.1083/jcb.50.1.20d",

 "Folch, J., Lees, M., & Sloane Stanley, G. H. (1957). A simple method for the isolation and purification "
 "of total lipides from animal tissues. Journal of Biological Chemistry, 226(1), 497-509.",

 "Förster, T. (1948). Zwischenmolekulare Energiewanderung und Fluoreszenz. Annalen der Physik, 437(1-2), "
 "55-75. https://doi.org/10.1002/andp.19484370105",

 "Greenfield, N. J. (2006). Using circular dichroism spectra to estimate protein secondary structure. "
 "Nature Protocols, 1(6), 2876-2890. https://doi.org/10.1038/nprot.2006.202",

 "Harris, D. C., & Lucy, C. A. (2020). Quantitative chemical analysis (10ᵉ éd.). W. H. Freeman.",

 "Laemmli, U. K. (1970). Cleavage of structural proteins during the assembly of the head of bacteriophage "
 "T4. Nature, 227(5259), 680-685. https://doi.org/10.1038/227680a0",

 "Lakowicz, J. R. (2006). Principles of fluorescence spectroscopy (3ᵉ éd.). Springer. "
 "https://doi.org/10.1007/978-0-387-46312-4",

 "Lowry, O. H., Rosebrough, N. J., Farr, A. L., & Randall, R. J. (1951). Protein measurement with the "
 "Folin phenol reagent. Journal of Biological Chemistry, 193(1), 265-275.",

 "Pace, C. N., Vajdos, F., Fee, L., Grimsley, G., & Gray, T. (1995). How to measure and predict the molar "
 "absorption coefficient of a protein. Protein Science, 4(11), 2411-2423. "
 "https://doi.org/10.1002/pro.5560041120",

 "Skoog, D. A., Holler, F. J., & Crouch, S. R. (2018). Principles of instrumental analysis (7ᵉ éd.). "
 "Cengage Learning.",

 "Smith, P. K., Krohn, R. I., Hermanson, G. T., Mallia, A. K., Gartner, F. H., Provenzano, M. D., "
 "Fujimoto, E. K., Goeke, N. M., Olson, B. J., & Klenk, D. C. (1985). Measurement of protein using "
 "bicinchoninic acid. Analytical Biochemistry, 150(1), 76-85. "
 "https://doi.org/10.1016/0003-2697(85)90442-7",

 "Voet, D., Voet, J. G., & Pratt, C. W. (2016). Fundamentals of biochemistry: Life at the molecular level "
 "(5ᵉ éd.). John Wiley & Sons.",

 "Wilson, K., & Walker, J. (Éds.). (2018). Principles and techniques of biochemistry and molecular biology "
 "(8ᵉ éd.). Cambridge University Press.",
]

GLOSSAIRE = [
 ("Absorbance (A)", "Logarithme décimal du rapport de l'intensité incidente à l'intensité transmise ; "
  "grandeur sans dimension et additive."),
 ("Auxochrome", "Groupement saturé porteur de doublets non liants qui, conjugué à un chromophore, déplace "
  "et exalte sa bande d'absorption."),
 ("Bande passante spectrale (SBW)", "Largeur à mi-hauteur du profil de longueurs d'onde effectivement "
  "transmis par le monochromateur."),
 ("Chromophore", "Groupement insaturé responsable de l'absorption d'un rayonnement UV-visible."),
 ("Décalage de Stokes", "Écart entre le maximum d'excitation et le maximum d'émission d'un fluorophore."),
 ("Effet de filtre interne", "Atténuation du signal de fluorescence par absorption du faisceau "
  "d'excitation ou réabsorption de l'émission dans les échantillons concentrés."),
 ("Hyperchromicité", "Augmentation de l'absorbance d'un acide nucléique lors de sa dénaturation, de "
  "l'ordre de 30 à 40 % à 260 nm."),
 ("Lumière parasite (stray light)", "Rayonnement atteignant le détecteur sans avoir été sélectionné par le "
  "monochromateur ; limite l'absorbance maximale mesurable."),
 ("Rayon de Förster (R₀)", "Distance donneur-accepteur pour laquelle l'efficacité de FRET vaut 50 %."),
 ("Rendement quantique (Φ_F)", "Rapport du nombre de photons émis au nombre de photons absorbés."),
 ("Resonance unit (RU)", "Unité de réponse en SPR ; 1 RU correspond à environ 1 pg·mm⁻² de matière fixée."),
 ("Tm", "Température de demi-dénaturation, pour laquelle les fractions native et dépliée sont égales."),
 ("Transmittance (T)", "Fraction de l'intensité lumineuse transmise par l'échantillon."),
]
