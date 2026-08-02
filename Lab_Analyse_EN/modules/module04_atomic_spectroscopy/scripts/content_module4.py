#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 4 — SPECTROPHOTOMETRIE ATOMIQUE  (L3 Techniques de laboratoire, 16 h)
 Script 0/5 : REFERENTIEL DE CONTENU (source unique de verite)
-----------------------------------------------------------------------------
 Consomme par : docx_module4.py · pptx_module4.py · html_module4.py ·
                audit_module4.py
=============================================================================
"""
from __future__ import annotations

# =============================================================================
# METADONNEES
# =============================================================================
META = {
    "etablissement": "Université — Faculté des Sciences de la Nature et de la Vie",
    "parcours": "Licence 3 — Techniques de laboratoire en Biochimie-Génétique",
    "module": "MODULE 4 — SPECTROPHOTOMÉTRIE ATOMIQUE",
    "volume": "Volume horaire : 16 h (7 h CM · 4 h TD · 5 h TP) — 2 crédits ECTS",
    "semestre": "Semestre 5 — Unité d'enseignement fondamentale UEF 3.1",
    "prerequis": ("Module 4 (spectrophotométrie moléculaire : loi de Beer-Lambert, architecture d'un "
                  "spectrophotomètre, étalonnage) ; notions de structure atomique (couches "
                  "électroniques, niveaux d'énergie) ; chimie des solutions et calcul de dilutions."),
    "objectifs": [
        "Expliquer l'origine des raies atomiques fines (~10⁻⁵ nm) et les distinguer des bandes "
        "moléculaires larges, en reliant cette finesse à la sélectivité de la méthode.",
        "Appliquer la loi de Boltzmann pour justifier le choix entre absorption et émission selon la "
        "température de la source d'atomisation.",
        "Décrire l'architecture d'un spectromètre d'absorption atomique et expliquer le rôle de la "
        "lampe à cathode creuse comme source de raies.",
        "Comparer l'atomisation par flamme air-acétylène (2 300 °C) et par four graphite (2 700 °C) en "
        "termes de rendement, de sensibilité, de précision et de débit.",
        "Construire et justifier un programme thermique de four graphite adapté à un couple "
        "analyte-matrice donné.",
        "Identifier les interférences spectrales, chimiques et physiques, et sélectionner la stratégie "
        "de correction adaptée (Zeeman, D₂, libérateur, modificateur, ajouts dosés).",
        "Décrire le fonctionnement d'une torche ICP et expliquer les atouts du plasma d'argon pour "
        "l'analyse multi-élémentaire.",
        "Distinguer ICP-AES et ICP-MS, et exploiter la cellule de collision/réaction pour lever les "
        "interférences polyatomiques.",
        "Mettre en œuvre une minéralisation acide HNO₃/H₂O₂ et justifier l'emploi d'un standard interne "
        "(Ge, Rh, Re).",
        "Valider une méthode élémentaire : LOD, LOQ, linéarité, fidélité, justesse, et exprimer un "
        "résultat avec son incertitude élargie.",
        "Interpréter un bilan d'oligo-éléments (Zn, Fe, Cu, Mn, Se) et un dosage toxicologique "
        "(Pb, Cd, Hg) au regard des valeurs de référence.",
    ],
    "competences": [
        "C1 — Choisir la technique atomique adaptée à un couple analyte-matrice et argumenter ce choix.",
        "C2 — Préparer un échantillon biologique pour l'analyse élémentaire de traces (minéralisation, "
        "maîtrise de la contamination).",
        "C3 — Valider une méthode quantitative selon les critères ISO/IEC 17025 et ICH Q2(R2).",
        "C4 — Interpréter un résultat élémentaire dans son contexte clinique ou toxicologique.",
    ],
    "evaluation": ("Contrôle continu TD 20 % · Comptes rendus de TP 30 % · Examen terminal écrit 1 h 30 "
                   "50 % (1 exercice de calcul, 1 question de synthèse, 15 QCM)."),
}

PROGRESSION = [
    ("Séance 1 (CM, 3 h 30)", "Principes atomiques, raies spectrales, Boltzmann, SAA : lampe HCL, "
     "flamme et four graphite", "Chap. 1 à 3"),
    ("Séance 2 (CM, 3 h 30)", "Interférences, ICP-AES, ICP-MS, applications biologiques, préparation "
     "et validation", "Chap. 4 à 8"),
    ("TD 1 (2 h)", "Questions de synthèse et exercices de calcul", "TD parties A et B"),
    ("TD 2 (2 h)", "QCM commenté et étude de cas toxicologique", "TD partie C"),
    ("TP 1 (2 h 30)", "Dosage du zinc sérique par FAAS : étalonnage et ajouts dosés", "TP 1"),
    ("TP 2 (2 h 30)", "Plombémie par ETAAS : programme thermique et validation", "TP 2"),
]

# =============================================================================
# COURS — 8 chapitres
# =============================================================================
COURS = [

# ---------------------------------------------------------------- CHAPITRE 1
(1, "Principes physiques : niveaux d'énergie atomiques et raies spectrales", [
 ("h3", "1.1 Du spectre moléculaire au spectre atomique"),
 ("p", "La spectrophotométrie atomique se distingue radicalement de la spectrophotométrie moléculaire "
       "étudiée au module 3. Un atome libre en phase gazeuse ne possède ni liaison, ni mode de "
       "vibration, ni degré de liberté rotationnel : ses seuls états accessibles sont des niveaux "
       "électroniques discrets. Une transition entre deux de ces niveaux produit donc une raie "
       "extrêmement fine, et non une bande large. C'est cette finesse qui fonde la remarquable "
       "sélectivité des méthodes atomiques."),
 ("p", "L'énergie de transition obéit à la même relation de Planck-Einstein qu'en spectrophotométrie "
       "moléculaire, mais elle correspond ici à un écart parfaitement défini entre deux termes "
       "spectraux :"),
 ("eq", "ΔE = E_j − E_i = h·ν = h·c/λ\n"
        "avec h = 6,626 070 15 × 10⁻³⁴ J·s (valeur exacte, SI 2019)"),
 ("p", "La largeur naturelle d'une raie, imposée par le principe d'incertitude de Heisenberg, est de "
       "l'ordre de 10⁻⁵ nm. En pratique, deux mécanismes l'élargissent : l'effet Doppler, dû à "
       "l'agitation thermique des atomes, et l'élargissement de Lorentz, dû aux collisions. Le profil "
       "réellement observé, appelé profil de Voigt, résulte de leur convolution et atteint 2 à 5 × 10⁻³ nm."),
 ("eq", "Élargissement Doppler :  Δλ_D = 7,16 × 10⁻⁷ · λ₀ · √(T/M)\n"
        "  λ₀ en nm · T en kelvins · M masse molaire en g·mol⁻¹"),
 ("fig", "fig01_atomique_vs_moleculaire"),
 ("cle", "Une raie atomique est environ dix mille fois plus fine qu'une bande moléculaire. Deux "
         "conséquences majeures : la sélectivité est excellente — deux éléments se recouvrent rarement — "
         "mais la source lumineuse doit émettre une raie encore plus fine que la raie d'absorption, ce "
         "qui interdit l'usage d'une lampe à spectre continu et impose la lampe à cathode creuse."),
 ("h3", "1.2 Raies de résonance et transitions analytiques"),
 ("p", "Parmi toutes les transitions possibles d'un atome, la raie de résonance — celle qui relie "
       "l'état fondamental au premier niveau excité — est la plus intense et la plus utilisée en "
       "analyse. Sa probabilité de transition, exprimée par la force d'oscillateur, est maximale, et "
       "l'état fondamental étant le plus peuplé, l'absorption y est la plus efficace."),
 ("tab", ("Tableau 1.1 — Raies analytiques principales de quelques éléments d'intérêt biologique",
   ["Élément", "Raie principale (nm)", "Raie secondaire (nm)", "Sensibilité relative"],
   [["Zinc (Zn)", "213,9", "307,6", "élevée"],
    ["Fer (Fe)", "248,3", "372,0", "élevée"],
    ["Cuivre (Cu)", "324,8", "327,4", "élevée"],
    ["Manganèse (Mn)", "279,5", "403,1", "élevée"],
    ["Plomb (Pb)", "283,3", "217,0", "moyenne"],
    ["Cadmium (Cd)", "228,8", "326,1", "très élevée"],
    ["Sélénium (Se)", "196,0", "204,0", "faible (UV lointain)"],
    ["Calcium (Ca)", "422,7", "239,9", "élevée"],
    ["Sodium (Na)", "589,0", "589,6", "très élevée (doublet D)"],
    ["Mercure (Hg)", "253,7", "—", "faible sans vapeur froide"]])),
 ("attention", "Les raies situées en dessous de 200 nm (Se à 196,0 nm ; As à 193,7 nm) tombent dans "
               "l'ultraviolet du vide : l'oxygène de l'air absorbe fortement dans ce domaine. Le trajet "
               "optique doit être purgé à l'azote ou à l'argon, faute de quoi la sensibilité s'effondre. "
               "C'est l'une des raisons pour lesquelles Se et As sont préférentiellement dosés par "
               "génération d'hydrures ou par ICP-MS."),
 ("h3", "1.3 Distribution de Boltzmann : absorption ou émission ?"),
 ("p", "Le choix entre mesurer l'absorption (SAA) ou l'émission (photométrie de flamme, ICP-AES) "
       "dépend entièrement de la fraction d'atomes portés à l'état excité. Cette fraction est régie par "
       "la loi de distribution de Boltzmann :"),
 ("eq", "N_j / N₀ = (g_j / g₀) · exp(−ΔE / k_B·T)\n"
        "avec k_B = 1,380 649 × 10⁻²³ J·K⁻¹ = 8,617 × 10⁻⁵ eV·K⁻¹ (valeur exacte)"),
 ("tab", ("Tableau 1.2 — Fraction d'atomes excités selon l'élément et la source",
   ["Élément et raie", "ΔE (eV)", "Flamme 2 573 K", "Four 2 973 K", "Plasma 7 000 K"],
   [["Na 589,0 nm", "2,10", "1,7 × 10⁻⁴", "8,6 × 10⁻⁴", "6,3 × 10⁻²"],
    ["Ca 422,7 nm", "2,93", "1,2 × 10⁻⁵", "1,0 × 10⁻⁴", "2,1 × 10⁻²"],
    ["Zn 213,9 nm", "5,80", "6,0 × 10⁻¹¹", "2,3 × 10⁻⁹", "6,5 × 10⁻⁵"],
    ["As 193,7 nm", "6,40", "3,0 × 10⁻¹²", "1,8 × 10⁻¹⁰", "2,3 × 10⁻⁵"]])),
 ("fig", "fig02_raies_boltzmann"),
 ("p", "La lecture de ce tableau est décisive. En flamme, moins d'un atome sur dix mille est excité, "
       "et pour le zinc, moins d'un sur dix milliards. Mesurer l'émission reviendrait à observer une "
       "population négligeable et fortement sensible aux fluctuations de température : une variation de "
       "10 K modifie le signal d'émission de plusieurs pour cent. En revanche, plus de 99,99 % des "
       "atomes restent à l'état fondamental et sont donc disponibles pour absorber : c'est pourquoi "
       "l'absorption atomique est à la fois plus sensible et bien plus robuste en flamme."),
 ("retenir", "Règle de décision : en source froide (flamme, four), on mesure l'ABSORPTION car les atomes "
             "excités sont trop rares. En source chaude (plasma à 7 000 K), la fraction excitée devient "
             "suffisante et l'ÉMISSION redevient avantageuse, avec en prime le caractère "
             "multi-élémentaire simultané."),
]),

# ---------------------------------------------------------------- CHAPITRE 2
(2, "Absorption atomique : instrumentation et lampe à cathode creuse", [
 ("h3", "2.1 Architecture générale de la chaîne de mesure"),
 ("p", "Un spectromètre d'absorption atomique comporte cinq blocs : une source de raies spécifique de "
       "l'élément, un modulateur, un atomiseur, un monochromateur et un détecteur. Une différence "
       "d'architecture fondamentale le distingue du spectrophotomètre moléculaire : le monochromateur "
       "est placé APRÈS l'atomiseur et non avant. Cette disposition permet de rejeter l'intense "
       "émission propre de la flamme, qui constituerait sinon un fond lumineux rédhibitoire."),
 ("fig", "fig03_architecture_aas"),
 ("h3", "2.2 La lampe à cathode creuse : une source de raies"),
 ("p", "La lampe à cathode creuse (HCL, hollow cathode lamp) est constituée d'une cathode cylindrique "
       "creuse fabriquée dans le métal à doser, d'une anode de tungstène, le tout scellé sous une "
       "faible pression (environ 300 Pa) de néon ou d'argon. Sous une tension de 300 à 500 V, le gaz "
       "s'ionise ; les ions positifs sont accélérés vers la cathode et en arrachent des atomes "
       "métalliques par pulvérisation cathodique. Ces atomes, excités par collision, se désexcitent en "
       "émettant précisément les raies caractéristiques de l'élément."),
 ("cle", "L'astuce du dispositif tient en une phrase : la lampe émet exactement la raie que l'atome "
         "doit absorber. Comme la lampe fonctionne à basse pression et à température modérée, sa raie "
         "d'émission est plus fine que la raie d'absorption élargie dans la flamme. La loi de "
         "Beer-Lambert reste donc applicable — ce qui ne serait pas le cas avec une source continue "
         "filtrée par un monochromateur classique."),
 ("puces", [
   "Une lampe par élément : c'est la principale servitude de la SAA, et la raison de son caractère "
   "mono-élémentaire séquentiel.",
   "Courant de fonctionnement : 5 à 20 mA. Un courant excessif élargit la raie par auto-absorption et "
   "dégrade la sensibilité ; un courant insuffisant produit un signal bruité.",
   "Temps de stabilisation : 15 à 30 minutes avant toute mesure.",
   "Durée de vie exprimée en ampères-heures : typiquement 5 000 mA·h, soit environ 500 heures à 10 mA.",
   "Lampes multi-éléments (Ca-Mg, Cu-Zn-Pb-Cd) : économiques mais moins intenses et sujettes au "
   "recouvrement de raies.",
   "Lampes à décharge sans électrode (EDL) : quatre à dix fois plus intenses, réservées aux éléments "
   "volatils difficiles (As, Se, Sb, Te, Hg).",
 ]),
 ("h3", "2.3 Modulation du signal"),
 ("p", "L'atomiseur émet lui-même un rayonnement thermique intense, notamment aux longueurs d'onde "
       "supérieures à 300 nm. Pour distinguer l'absorption utile de cette émission parasite, le "
       "faisceau de la lampe est modulé, soit mécaniquement par un obturateur tournant (chopper), soit "
       "électroniquement par alimentation pulsée à 50–400 Hz. L'amplificateur du détecteur est accordé "
       "sur cette fréquence : seule la composante alternative, provenant de la lampe, est amplifiée, "
       "tandis que la composante continue émise par la flamme est éliminée."),
 ("h3", "2.4 Monochromateur et détecteur"),
 ("p", "La bande passante spectrale se règle entre 0,2 et 2 nm. Contrairement à la spectrophotométrie "
       "moléculaire, une fente étroite n'est pas systématiquement préférable : elle réduit le flux et "
       "dégrade le rapport signal/bruit. On choisit la fente la plus large qui isole encore la raie "
       "analytique de ses voisines. Pour le nickel par exemple, dont les raies à 232,0 et 231,6 nm sont "
       "proches, une fente de 0,2 nm est obligatoire ; pour le zinc à 213,9 nm, isolé, une fente de "
       "1 nm convient parfaitement."),
 ("p", "Le détecteur est un photomultiplicateur, dont le gain d'environ 10⁶ est nécessaire pour "
       "exploiter le faible flux transmis, en particulier dans l'ultraviolet lointain."),
 ("protocole", "Séquence de mise en route d'un spectromètre SAA : (1) ouvrir le gaz et vérifier les "
               "pressions ; (2) installer la lampe de l'élément et régler son courant à la valeur "
               "préconisée ; (3) laisser stabiliser 20 min ; (4) sélectionner la raie analytique et la "
               "fente ; (5) optimiser l'alignement de la lampe pour maximiser l'énergie transmise ; "
               "(6) allumer la flamme et régler le rapport comburant/combustible ; (7) aspirer le blanc "
               "et faire l'autozéro ; (8) aspirer l'étalon le plus concentré et optimiser la hauteur du "
               "brûleur et le débit de nébulisation ; (9) refaire l'autozéro puis passer la gamme."),
 ("retenir", "La SAA est une méthode mono-élémentaire séquentielle : chaque élément exige sa propre "
             "lampe, ses propres réglages et un nouveau passage de l'échantillon. C'est sa limite "
             "structurelle face aux techniques plasma, et le critère décisif lorsqu'un bilan "
             "multi-élémentaire est demandé."),
]),

# ---------------------------------------------------------------- CHAPITRE 3
(3, "Atomisation : flamme et four graphite — comparaison FAAS / ETAAS", [
 ("h3", "3.1 Atomisation par flamme (FAAS)"),
 ("p", "En absorption atomique de flamme, l'échantillon liquide est aspiré en continu par effet "
       "Venturi, nébulisé en un aérosol fin dans une chambre de nébulisation, mélangé au comburant et "
       "au combustible, puis introduit dans une flamme laminaire produite par un brûleur à fente de 5 "
       "ou 10 cm. Seules les gouttelettes les plus fines — environ 5 à 10 % du volume aspiré — "
       "atteignent effectivement la flamme, le reste étant évacué à l'égout."),
 ("tab", ("Tableau 3.1 — Mélanges de flamme et domaines d'emploi",
   ["Mélange", "Température", "Vitesse de combustion", "Usage"],
   [["Air – propane", "1 925 °C", "0,45 m/s", "alcalins uniquement (Na, K)"],
    ["Air – acétylène", "2 300 °C", "1,60 m/s", "flamme de référence : environ 35 éléments"],
    ["N₂O – acétylène", "2 955 °C", "2,85 m/s", "éléments réfractaires (Al, Si, Ti, V, B, Ca)"],
    ["Air – hydrogène", "2 045 °C", "3,20 m/s", "transparente en UV lointain (As, Se)"]])),
 ("p", "Le réglage du rapport comburant/combustible est un paramètre analytique à part entière. Une "
       "flamme oxydante (excès d'air) est bleue, chaude et adaptée aux éléments facilement atomisés "
       "comme le cuivre ou le zinc. Une flamme réductrice (excès d'acétylène) est jaune, riche en "
       "espèces carbonées réductrices, et favorise l'atomisation des éléments formant des oxydes "
       "stables comme le chrome ou le molybdène."),
 ("h3", "3.2 Atomisation électrothermique en four graphite (ETAAS)"),
 ("p", "Le four graphite remplace la flamme par un tube de graphite pyrolytique de 20 à 30 mm de long, "
       "chauffé par effet Joule jusqu'à 2 700 °C sous flux d'argon. Un volume de 5 à 50 µL est déposé "
       "par un passeur automatique, puis soumis à un programme thermique en plusieurs étapes. "
       "L'ensemble de l'échantillon est atomisé dans le volume confiné du tube, et les atomes y "
       "séjournent 1 à 3 secondes contre environ 10⁻⁴ seconde en flamme."),
 ("fig", "fig04_four_graphite"),
 ("cle", "Le gain de sensibilité de l'ETAAS — d'un facteur 100 à 1 000 — provient de deux effets "
         "cumulés : un rendement d'atomisation proche de 100 % contre 0,1 à 1 % en flamme, et un temps "
         "de résidence des atomes dans le faisceau plusieurs milliers de fois plus long."),
 ("h3", "3.3 Le programme thermique, étape par étape"),
 ("num", [
   "Séchage (110–130 °C) : évaporation lente du solvant. Une rampe trop rapide provoque une ébullition "
   "et une projection de l'échantillon hors de la zone d'analyse, source majeure d'irreproductibilité.",
   "Pyrolyse ou minéralisation (300–1 200 °C) : destruction de la matrice organique. C'est l'étape "
   "critique — il faut chauffer le plus fort possible pour éliminer la matrice, mais sans volatiliser "
   "l'analyte. Cette température optimale se détermine expérimentalement par une courbe de pyrolyse.",
   "Atomisation (1 800–2 700 °C) : montée quasi instantanée (2 000 °C/s) avec ARRÊT du flux d'argon, "
   "afin de confiner la vapeur atomique. C'est pendant cette étape, qui dure 3 à 5 s, que le signal "
   "est enregistré.",
   "Nettoyage (2 500–2 700 °C) : élimination des résidus pour prévenir l'effet mémoire d'un échantillon "
   "sur le suivant.",
 ]),
 ("p", "Les courbes de pyrolyse et d'atomisation constituent l'outil de développement de méthode : on "
       "trace l'absorbance en fonction de la température de pyrolyse à température d'atomisation fixe, "
       "puis l'inverse. Le plateau de la première courbe donne la température maximale de pyrolyse "
       "sans perte ; le début du plateau de la seconde donne la température minimale d'atomisation."),
 ("h3", "3.4 Modificateurs de matrice"),
 ("p", "Un modificateur de matrice est un réactif ajouté à l'échantillon pour rendre l'analyte plus "
       "réfractaire — et donc autoriser une pyrolyse plus poussée — ou pour rendre la matrice plus "
       "volatile. Le mélange palladium-nitrate de magnésium constitue le modificateur universel, "
       "efficace pour la grande majorité des éléments volatils."),
 ("tab", ("Tableau 3.2 — Modificateurs de matrice usuels",
   ["Modificateur", "Analytes concernés", "Effet obtenu"],
   [["Pd(NO₃)₂ + Mg(NO₃)₂", "Pb, Cd, As, Se, Sb, Tl (universel)",
     "stabilise l'analyte jusqu'à 1 000–1 200 °C"],
    ["Mg(NO₃)₂ seul", "Al, Cr, Mn, Fe", "élève la température de pyrolyse de 200 à 300 °C"],
    ["NH₄H₂PO₄", "Cd, Pb", "forme un phosphate thermostable"],
    ["Ni(NO₃)₂", "As, Se", "forme des arséniures et séléniures stables"],
    ["Triton X-100 0,1 %", "matrices biologiques visqueuses", "améliore l'étalement de la goutte"],
    ["Acide ascorbique", "matrices salines", "réduit le fond, favorise la volatilisation des sels"]])),
 ("fig", "fig05_faas_vs_etaas"),
 ("attention", "En ETAAS, la précision est intrinsèquement moins bonne qu'en FAAS : RSD de 2 à 8 % "
               "contre 0,3 à 1 %. Les causes sont le faible volume déposé (5 à 20 µL, soumis à "
               "l'incertitude de pipetage), la variabilité du positionnement de la goutte et le "
               "vieillissement progressif du tube de graphite. Le remède est le dosage en triplicat "
               "systématique avec correction par un standard interne lorsque l'appareil le permet."),
 ("retenir", "Choisir la flamme lorsque la teneur est élevée, la matrice simple et la précision "
             "primordiale : Ca, Mg, Na, K, Fe et Zn dans le sérum. Choisir le four lorsque la teneur "
             "est faible, le volume d'échantillon limité ou la matrice complexe : Pb, Cd, As, Se, Cr et "
             "Al dans le sang ou l'urine."),
]),

# ---------------------------------------------------------------- CHAPITRE 4
(4, "Interférences en absorption atomique et correction du fond", [
 ("h3", "4.1 Typologie des interférences"),
 ("p", "Une interférence est tout phénomène qui modifie le signal de l'analyte sans que sa "
       "concentration ait changé. On distingue trois grandes familles, dont le diagnostic conditionne "
       "le remède à appliquer."),
 ("fig", "fig06_interferences"),
 ("h3", "4.2 Interférences chimiques"),
 ("p", "Elles résultent de la formation, dans l'atomiseur, de composés thermiquement stables qui "
       "empêchent la libération de l'atome libre. L'exemple canonique est l'interférence des phosphates "
       "sur le dosage du calcium : Ca²⁺ et PO₄³⁻ forment un pyrophosphate réfractaire qui ne se "
       "dissocie pas à 2 300 °C, ce qui abaisse le signal de 30 à 50 %."),
 ("puces", [
   "Agent libérateur : on ajoute un cation qui se lie préférentiellement à l'interférent. Le lanthane "
   "(La³⁺, 1 % m/v sous forme de LaCl₃) ou le strontium captent les phosphates et libèrent le calcium.",
   "Agent protecteur : on ajoute un chélatant qui forme avec l'analyte un complexe volatil se "
   "décomposant facilement. L'EDTA ou le 8-hydroxyquinoléine protègent ainsi le calcium.",
   "Flamme plus chaude : le passage à N₂O-acétylène (2 955 °C) dissocie les composés réfractaires, au "
   "prix d'une ionisation accrue.",
 ]),
 ("h3", "4.3 Interférences d'ionisation"),
 ("p", "Les éléments à faible potentiel d'ionisation — alcalins et alcalino-terreux — s'ionisent "
       "partiellement dans les flammes chaudes. Or un ion M⁺ n'absorbe pas à la longueur d'onde de "
       "l'atome M⁰ : le signal chute. Ce phénomène est en outre non linéaire, car la présence d'un "
       "autre élément facilement ionisable déplace l'équilibre."),
 ("eq", "M ⇌ M⁺ + e⁻    ;   l'ajout d'un tampon d'ionisation (Cs, K) sature le milieu en électrons\n"
        "et déplace l'équilibre vers la forme atomique M⁰"),
 ("p", "Le remède consiste à ajouter en excès un élément encore plus facilement ionisable — césium ou "
       "potassium à 0,1–0,2 % — à tous les échantillons ET à tous les étalons. On parle de tampon "
       "d'ionisation ou de suppresseur d'ionisation."),
 ("h3", "4.4 Interférences spectrales et absorption non spécifique"),
 ("p", "Le recouvrement direct de deux raies atomiques est rare, précisément à cause de leur finesse. "
       "En revanche, l'absorption non spécifique — appelée fond — est fréquente et redoutable : elle "
       "provient de bandes d'absorption moléculaire (NaCl, sulfates, oxydes) et de la diffusion de la "
       "lumière par des particules non vaporisées. Elle peut représenter plusieurs unités d'absorbance "
       "en matrice biologique, soit bien plus que le signal utile."),
 ("tab", ("Tableau 4.1 — Correcteurs de fond : principes et limites",
   ["Correcteur", "Principe", "Domaine", "Limite principale"],
   [["Lampe deutérium (D₂)", "mesure alternée de la raie et d'un continuum ; la différence donne le "
     "signal atomique", "190–430 nm", "inopérant au-delà de 430 nm ; ne corrige pas un fond structuré"],
    ["Effet Zeeman", "un champ de 0,8 à 1 T dédouble la raie ; champ OFF = atome + fond, champ ON = "
     "fond seul", "toute la gamme spectrale", "réduit la sensibilité de 10 à 20 % ; instrument plus "
     "coûteux"],
    ["Smith-Hieftje", "impulsions de fort courant provoquant l'auto-inversion de la raie de la lampe",
     "toute la gamme", "vieillissement accéléré de la lampe"],
    ["Correction dynamique", "modélisation logicielle du signal transitoire", "four graphite",
     "exige un pic bien résolu du fond"]])),
 ("eq", "Correction Zeeman :  A_atomique = A(champ OFF) − A(champ ON)\n"
        "La correction reste valide jusqu'à environ 2 unités d'absorbance de fond."),
 ("attention", "Ne jamais confondre correction de fond et correction d'interférence chimique. Le "
               "correcteur de fond ne traite QUE l'absorption non spécifique. Une interférence "
               "chimique (phosphates sur le calcium) ou d'ionisation n'est nullement corrigée par le "
               "dispositif Zeeman : elle exige un libérateur, un tampon ou la méthode des ajouts dosés."),
 ("h3", "4.5 La méthode des ajouts dosés"),
 ("p", "Lorsque la matrice est complexe et non reproductible — sérum, sang total, urine, digestat de "
       "tissu — un étalonnage externe classique est biaisé, car les étalons aqueux ne subissent pas les "
       "mêmes effets de matrice que l'échantillon. La méthode des ajouts dosés résout ce problème : on "
       "répartit l'échantillon en plusieurs aliquotes identiques auxquelles on ajoute des quantités "
       "croissantes et connues d'analyte, puis on extrapole la droite obtenue jusqu'à l'axe des "
       "abscisses."),
 ("eq", "C_échantillon = |x_intercept| = b / a\n"
        "  a = pente de la droite  ·  b = ordonnée à l'origine"),
 ("puces", [
   "Avantage décisif : chaque point subit rigoureusement le même effet de matrice, qui se trouve donc "
   "compensé.",
   "Conditions de validité : la réponse doit rester linéaire sur tout le domaine, et l'ajout ne doit "
   "pas modifier significativement le volume (moins de 5 %).",
   "Limite : la méthode ne corrige pas un fond additif ni une contamination — seulement un effet "
   "multiplicatif de matrice.",
   "Coût : quatre à cinq mesures par échantillon au lieu d'une, ce qui la réserve aux matrices "
   "difficiles ou à la validation.",
 ]),
 ("retenir", "Démarche de diagnostic face à un résultat suspect : vérifier d'abord le blanc et la "
             "contamination, puis le fond via le correcteur, puis comparer étalonnage externe et ajouts "
             "dosés. Si les deux méthodes divergent de plus de 10 %, un effet de matrice est établi et "
             "les ajouts dosés font foi."),
]),

# ---------------------------------------------------------------- CHAPITRE 5
(5, "ICP-AES : plasma d'argon et analyse multi-élémentaire", [
 ("h3", "5.1 Génération et structure du plasma"),
 ("p", "Un plasma à couplage inductif est un gaz partiellement ionisé, électriquement neutre dans son "
       "ensemble, entretenu par un champ électromagnétique de radiofréquence. La torche est constituée "
       "de trois tubes de quartz concentriques entourés d'une bobine d'induction refroidie, alimentée à "
       "27,12 ou 40,68 MHz sous une puissance de 0,7 à 1,6 kW. Une étincelle initiale ionise l'argon ; "
       "les électrons libres, accélérés par le champ, entretiennent l'ionisation en cascade."),
 ("fig", "fig07_icp_torche"),
 ("tab", ("Tableau 5.1 — Les trois flux d'argon d'une torche ICP",
   ["Flux", "Débit", "Fonction"],
   [["Plasmagène (extérieur)", "12–18 L·min⁻¹", "entretient le plasma et isole thermiquement le tube "
     "de quartz"],
    ["Auxiliaire (intermédiaire)", "0,5–1,5 L·min⁻¹", "décolle le plasma de l'injecteur, évite le "
     "dépôt de carbone"],
    ["Nébuliseur (central)", "0,8–1,0 L·min⁻¹", "transporte l'aérosol et perce le canal central du "
     "plasma"]])),
 ("p", "Le plasma présente une structure thermique en couches : la zone d'induction atteint 10 000 K, "
       "la zone de chauffage initial environ 8 000 K, et la zone analytique normale — celle où l'on "
       "observe l'émission — se situe vers 6 000 à 6 500 K, à une hauteur de 10 à 20 mm au-dessus de la "
       "bobine."),
 ("h3", "5.2 Pourquoi l'argon ?"),
 ("puces", [
   "Gaz noble : il ne forme ni oxydes, ni nitrures, ni carbures réfractaires avec les analytes.",
   "Énergie de première ionisation de 15,76 eV : supérieure à celle de tous les éléments analysables, "
   "ce qui garantit leur ionisation efficace par transfert de charge.",
   "Spectre d'émission relativement simple, limitant les recouvrements spectraux.",
   "Disponible en grande pureté (99,999 %) et à coût maîtrisé.",
   "Contrainte majeure : une consommation de 15 à 20 L·min⁻¹, soit environ 1 200 L par journée "
   "d'analyse, ce qui constitue le principal poste de fonctionnement.",
 ]),
 ("h3", "5.3 Configurations de visée et détection"),
 ("p", "La visée radiale, perpendiculaire à l'axe du plasma, est robuste et tolérante aux matrices "
       "chargées, mais moins sensible. La visée axiale, dans l'axe du plasma, gagne un facteur 5 à 10 "
       "en sensibilité car le trajet optique traverse toute la zone analytique, au prix d'une plus "
       "grande sensibilité aux interférences. Les appareils modernes proposent une visée duale, "
       "commutable élément par élément."),
 ("p", "Le détecteur est aujourd'hui un capteur CCD ou CID à couplage de charge, associé à un "
       "spectromètre échelle. Cette combinaison permet d'enregistrer simultanément l'ensemble du "
       "spectre de 165 à 800 nm, avec une résolution de l'ordre de 5 pm, et donc de doser plus de "
       "70 éléments en une seule lecture de moins d'une minute."),
 ("h3", "5.4 Interférences en ICP-AES"),
 ("tab", ("Tableau 5.2 — Interférences spécifiques du plasma et remèdes",
   ["Type", "Exemple", "Remède"],
   [["Recouvrement spectral direct", "Cd 228,802 nm interféré par As 228,812 nm",
     "changer de raie ; correction inter-éléments (IEC)"],
    ["Fond continu (recombinaison)", "élévation de la ligne de base par Ca, Mg concentrés",
     "correction de fond à deux points de part et d'autre du pic"],
    ["Effet de matrice physique", "viscosité d'un digestat acide concentré",
     "appariement des acides entre étalons et échantillons ; standard interne (Y, Sc)"],
    ["Effet des éléments facilement ionisables", "Na, K > 1 g/L modifient l'équilibre du plasma",
     "dilution ; standard interne ; augmentation de la puissance RF"],
    ["Dépôt sur l'injecteur", "matrices salines fortes", "rinçage prolongé ; injecteur de diamètre "
     "supérieur"]])),
 ("cle", "L'ICP-AES occupe une position intermédiaire idéale : moins sensible que l'ETAAS et l'ICP-MS, "
         "mais multi-élémentaire, très rapide (30 à 60 échantillons par heure), tolérant aux fortes "
         "teneurs en sels et doté d'une plage dynamique de cinq à six décades. C'est l'outil de choix "
         "pour un bilan élémentaire complet à des teneurs de l'ordre du milligramme par litre."),
 ("retenir", "ICP-AES = émission dans un plasma à 6 500 K. Plage dynamique 5 à 6 décades, plus de "
             "70 éléments simultanés, LOD de 0,1 à 10 µg/L. La contrepartie est la consommation "
             "d'argon et une sensibilité insuffisante pour les ultra-traces, domaine de l'ICP-MS."),
]),

# ---------------------------------------------------------------- CHAPITRE 6
(6, "ICP-MS : détection ultra-trace, isotopie et cellule de collision", [
 ("h3", "6.1 Du plasma au spectromètre de masse"),
 ("p", "L'ICP-MS exploite le même plasma que l'ICP-AES, mais ne mesure plus la lumière émise : elle "
       "extrait les ions du plasma et les sépare selon leur rapport masse sur charge. Le défi "
       "technologique consiste à transférer des ions depuis un plasma à pression atmosphérique et "
       "7 000 K vers un analyseur sous vide poussé (10⁻⁴ Pa). Cette transition est assurée par une "
       "interface à deux cônes de nickel ou de platine — le sampler puis le skimmer — percés "
       "d'orifices de 0,8 à 1,1 mm."),
 ("fig", "fig08_icp_ms"),
 ("h3", "6.2 Performances analytiques"),
 ("tab", ("Tableau 6.1 — Ce que l'ICP-MS apporte par rapport à l'ICP-AES",
   ["Critère", "ICP-AES", "ICP-MS", "Gain"],
   [["Limite de détection", "0,1–10 µg/L", "0,001–0,1 µg/L", "facteur 100 à 1 000"],
    ["Plage dynamique", "5–6 décades", "8–9 décades", "3 décades supplémentaires"],
    ["Information isotopique", "aucune", "abondances isotopiques mesurées", "traçage, dilution isotopique"],
    ["Spectre", "des milliers de raies", "environ 80 masses", "interprétation simplifiée"],
    ["Volume d'échantillon", "2–5 mL", "0,5–2 mL", "économie de matériel"],
    ["Sensibilité aux sels", "tolérante", "limitée à environ 0,2 % de sels dissous", "désavantage"]])),
 ("h3", "6.3 Analyse isotopique et dilution isotopique"),
 ("p", "L'ICP-MS est la seule technique élémentaire de routine donnant accès aux abondances "
       "isotopiques. Trois applications en découlent. Le traçage isotopique permet de suivre le devenir "
       "métabolique d'un élément en administrant un isotope stable enrichi, par exemple ⁶⁷Zn, sans "
       "recourir à la radioactivité. Les rapports isotopiques du plomb (²⁰⁶Pb/²⁰⁷Pb) permettent "
       "d'identifier la source d'une contamination. Enfin, la dilution isotopique constitue la méthode "
       "de quantification la plus exacte connue."),
 ("eq", "Dilution isotopique :  C_x = C_s · (m_s/m_x) · (M_x/M_s) · (A_s − B_s·R) / (B_x·R − A_x)\n"
        "  R = rapport isotopique mesuré dans le mélange ; s = spike enrichi ; x = échantillon"),
 ("p", "L'élégance de la dilution isotopique tient à ce qu'après homogénéisation du spike avec "
       "l'échantillon, toute perte ultérieure d'analyte affecte identiquement les deux isotopes : le "
       "rapport reste inchangé. La méthode est donc intrinsèquement insensible aux pertes et aux "
       "variations de rendement, ce qui lui vaut le statut de méthode primaire de référence."),
 ("h3", "6.4 Interférences polyatomiques et cellule de collision/réaction"),
 ("p", "La principale limitation de l'ICP-MS quadripolaire est l'interférence isobarique polyatomique : "
       "des ions moléculaires formés dans le plasma à partir de l'argon, de l'oxygène, de l'azote, du "
       "carbone ou du chlore possèdent la même masse nominale que l'analyte."),
 ("tab", ("Tableau 6.2 — Interférences polyatomiques critiques en matrice biologique",
   ["Analyte", "Interférent", "Origine", "Solution"],
   [["⁵⁶Fe⁺", "⁴⁰Ar¹⁶O⁺", "argon + oxygène de l'eau", "cellule He (KED) ou mode H₂"],
    ["⁷⁵As⁺", "⁴⁰Ar³⁵Cl⁺", "argon + chlorure (sérum, urine)", "cellule He ; ou correction mathématique"],
    ["⁵²Cr⁺", "⁴⁰Ar¹²C⁺", "argon + carbone organique", "cellule He ; minéralisation poussée"],
    ["⁸⁰Se⁺", "⁴⁰Ar₂⁺", "dimère d'argon", "mode H₂ ; ou passer sur ⁷⁸Se"],
    ["⁵¹V⁺", "³⁵Cl¹⁶O⁺", "chlorure + oxygène", "cellule He"],
    ["⁶⁴Zn⁺", "³²S¹⁶O₂⁺, ³²S₂⁺", "soufre des protéines", "passer sur ⁶⁶Zn"],
    ["⁵⁹Co⁺", "⁴³Ca¹⁶O⁺", "calcium des matrices osseuses", "cellule He"]])),
 ("p", "La cellule de collision/réaction (CRC) résout la majorité de ces cas. En mode collision, on "
       "introduit de l'hélium à 4 à 6 mL/min : l'ion polyatomique, de section efficace plus grande que "
       "l'ion monoatomique de même masse, subit davantage de collisions et perd davantage d'énergie "
       "cinétique. Une barrière de potentiel placée en sortie de cellule ne laisse alors passer que les "
       "ions ayant conservé une énergie suffisante — c'est la discrimination par énergie cinétique "
       "(KED). En mode réaction, un gaz réactif (H₂, NH₃, O₂) transforme chimiquement l'interférent ou "
       "déplace l'analyte vers une autre masse."),
 ("cle", "Le mode hélium avec discrimination cinétique est devenu le mode par défaut en analyse "
         "biologique : il est universel, ne nécessite aucun réglage par élément et supprime la plupart "
         "des interférences polyatomiques au prix d'une perte de sensibilité d'un facteur 2 à 5, "
         "largement compensée par la sensibilité intrinsèque de la technique."),
 ("h3", "6.5 Alternatives et perspectives"),
 ("puces", [
   "ICP-MS à haute résolution (HR-ICP-MS, secteur magnétique) : une résolution de 10 000 sépare "
   "physiquement ⁵⁶Fe⁺ (55,9349) de ⁴⁰Ar¹⁶O⁺ (55,9573) sans cellule ; limites de détection au "
   "sub-picogramme par litre, mais coût et complexité élevés.",
   "ICP-MS/MS en tandem (triple quadripôle) : deux quadripôles encadrant la cellule de réaction, "
   "permettant un contrôle total des réactions ; référence actuelle pour ⁷⁵As, ⁸⁰Se et ³¹P.",
   "ICP-MS à temps de vol (TOF) : spectre complet en quelques microsecondes, adapté aux signaux "
   "transitoires (analyse de particules uniques, imagerie par ablation laser).",
   "Couplages séparatifs : HPLC-ICP-MS et CE-ICP-MS pour la SPÉCIATION, indispensable en toxicologie "
   "puisque As(III), As(V), arsénobétaïne et méthylmercure n'ont pas la même toxicité.",
   "Ablation laser (LA-ICP-MS) : analyse directe des solides et cartographie élémentaire de coupes "
   "de tissus à une résolution de 5 à 50 µm.",
 ]),
 ("h3", "6.6 Synthèse : positionner les quatre techniques atomiques"),
 ("p", "Au terme de l'étude des quatre grandes techniques, il devient possible de les situer les unes "
       "par rapport aux autres sur un même graphique de domaines de concentration. La FAAS et l'ICP-AES "
       "couvrent les teneurs élevées, l'ETAAS et l'ICP-MS les traces et ultra-traces. L'ICP-MS se "
       "distingue par une plage dynamique de huit à neuf décades qui lui permet, dans une même "
       "séquence, de doser le sodium à quelques centaines de milligrammes par litre et le cadmium au "
       "nanogramme par litre."),
 ("fig", "fig09_comparaison"),
 ("tab", ("Tableau 6.3 — Grille de choix rapide selon la question analytique",
   ["Situation analytique", "Technique recommandée", "Justification"],
   [["Un seul élément, teneur élevée, précision maximale", "FAAS",
     "RSD 0,3–1 %, coût faible, mise en œuvre simple"],
    ["Un seul élément à l'état de traces, microvolume", "ETAAS",
     "LOD 0,005–1 µg/L, 5 à 50 µL suffisent"],
    ["Bilan de 10 à 30 éléments, teneurs moyennes", "ICP-AES",
     "multi-élémentaire simultané, 30 à 60 échantillons/h"],
    ["Ultra-traces, isotopie, ou spéciation", "ICP-MS",
     "LOD au ng/L, abondances isotopiques, couplage HPLC"],
    ["Matrice très salée (> 1 % de sels dissous)", "ICP-AES ou FAAS",
     "l'ICP-MS sature au-delà de 0,2 % de sels"],
    ["Budget limité, laboratoire d'enseignement", "FAAS",
     "15 à 40 k€ contre 150 à 350 k€ pour l'ICP-MS"]])),
 ("attention", "Une concentration élémentaire totale ne suffit pas en toxicologie. L'arsenic total d'un "
               "consommateur de poisson peut dépasser largement le seuil réglementaire alors que la "
               "quasi-totalité se trouve sous forme d'arsénobétaïne, non toxique et rapidement excrétée. "
               "Seule la spéciation par couplage chromatographique permet une interprétation clinique "
               "correcte."),
 ("retenir", "L'ICP-MS descend au nanogramme, voire au picogramme par litre, mesure les isotopes et "
             "couvre huit à neuf décades. Sa vulnérabilité aux interférences polyatomiques est "
             "aujourd'hui maîtrisée par la cellule de collision. C'est la technique de référence en "
             "toxicologie des métaux et en analyse des oligo-éléments à l'état de traces."),
]),

# ---------------------------------------------------------------- CHAPITRE 7
(7, "Applications biologiques : oligo-éléments et toxicologie", [
 ("h3", "7.1 Les oligo-éléments essentiels"),
 ("p", "Un oligo-élément est un élément minéral présent dans l'organisme à une teneur inférieure à "
       "0,01 % de la masse corporelle et dont la carence provoque un trouble fonctionnel réversible par "
       "supplémentation. Une quinzaine d'éléments répondent à cette définition chez l'homme, dont le "
       "fer, le zinc, le cuivre, le manganèse, le sélénium, l'iode, le molybdène, le chrome et le "
       "cobalt."),
 ("fig", "fig10_applications"),
 ("tab", ("Tableau 7.1 — Oligo-éléments : rôles, valeurs de référence et pathologies associées",
   ["Élément", "Valeur de référence (sérum)", "Rôle biologique majeur", "Pathologie associée"],
   [["Fer (Fe)", "10–30 µmol/L (0,6–1,7 mg/L)", "hémoglobine, cytochromes, centres Fe-S",
     "carence : anémie ferriprive · excès : hémochromatose"],
    ["Zinc (Zn)", "11–18 µmol/L (0,7–1,2 mg/L)", "cofacteur de plus de 300 enzymes, doigts de zinc",
     "carence : retard de croissance, acrodermatite entéropathique"],
    ["Cuivre (Cu)", "11–24 µmol/L (0,7–1,5 mg/L)", "cytochrome c oxydase, SOD, céruloplasmine",
     "Wilson (excès hépatique) · Menkes (déficit de transport)"],
    ["Manganèse (Mn)", "4–15 µg/L (sang total)", "SOD mitochondriale, arginase",
     "manganisme (syndrome parkinsonien) chez le soudeur"],
    ["Sélénium (Se)", "60–150 µg/L", "glutathion peroxydase, thiorédoxine réductase",
     "carence : maladie de Keshan · excès : sélénose"],
    ["Chrome III (Cr)", "0,1–2,1 µg/L", "potentialisation de l'insuline", "intolérance au glucose"],
    ["Molybdène (Mo)", "0,3–2,0 µg/L", "xanthine oxydase, sulfite oxydase", "déficit du cofacteur "
     "à molybdène (rare, sévère)"],
    ["Cobalt (Co)", "0,1–0,5 µg/L", "constituant de la vitamine B₁₂", "anémie mégaloblastique"]])),
 ("h3", "7.2 Toxicologie des métaux lourds"),
 ("p", "Quatre éléments concentrent l'essentiel de la surveillance biologique en toxicologie "
       "professionnelle et environnementale : le plomb, le cadmium, le mercure et l'arsenic. Leur "
       "toxicité repose sur des mécanismes communs — affinité pour les groupements thiol des protéines, "
       "compétition avec les cations essentiels (Ca²⁺, Zn²⁺, Fe²⁺) et induction d'un stress oxydant."),
 ("tab", ("Tableau 7.2 — Métaux toxiques : mécanismes, biomarqueurs et valeurs limites",
   ["Élément", "Mécanisme de toxicité", "Biomarqueur", "Valeur limite biologique"],
   [["Plomb (Pb)", "inhibe l'ALA-déshydratase et la ferrochélatase ; mime le Ca²⁺ ; neurotoxique du "
     "développement", "plombémie (sang total)", "adulte exposé : 400 µg/L (H) et 300 µg/L (F) ; "
     "enfant : 50 µg/L (seuil d'intervention)"],
    ["Cadmium (Cd)", "s'accumule dans le tubule proximal (t½ rénal 10–30 ans) ; déminéralisation "
     "osseuse", "cadmiurie, cadmiémie", "5 µg/g de créatinine (urine) ; 5 µg/L (sang)"],
    ["Mercure (Hg)", "affinité thiol ; le méthylmercure franchit la barrière hémato-encéphalique et "
     "placentaire", "mercure sanguin, urinaire, capillaire", "10 µg/L (sang) ; 30 µg/g créat. (urine)"],
    ["Arsenic (As)", "inhibe la pyruvate déshydrogénase ; cancérogène avéré (peau, poumon, vessie)",
     "arsenic urinaire inorganique + métabolites méthylés", "35 µg/g de créatinine"],
    ["Chrome VI", "cancérogène pulmonaire, ulcérations nasales", "chrome urinaire",
     "10 µg/g de créatinine"],
    ["Aluminium (Al)", "encéphalopathie et ostéomalacie du dialysé", "aluminium sérique",
     "< 60 µg/L (dialysé) ; alerte à 100 µg/L"]])),
 ("h3", "7.3 Choix de la matrice biologique"),
 ("puces", [
   "Sang total : reflète l'exposition récente et le compartiment circulant ; indispensable pour le "
   "plomb, qui est à plus de 95 % érythrocytaire — un dosage sur sérum serait aberrant.",
   "Sérum ou plasma : adapté aux éléments majoritairement extracellulaires (Cu, Se, Zn), mais "
   "l'hémolyse est une cause classique de faux positif pour le zinc, très concentré dans l'érythrocyte.",
   "Urine : reflète l'excrétion et l'exposition chronique ; les résultats sont normalisés par la "
   "créatinine urinaire pour corriger la dilution.",
   "Cheveux et ongles : intègrent une exposition sur plusieurs mois, mais la contamination externe "
   "rend l'interprétation délicate ; un protocole de lavage strict est indispensable.",
   "Tissus et biopsies : réservés aux investigations spécialisées (foie pour le cuivre dans la maladie "
   "de Wilson, os pour le plomb).",
 ]),
 ("attention", "La contamination pré-analytique est LA cause principale d'erreur en analyse "
               "élémentaire de traces. Un tube de prélèvement ordinaire peut relarguer plusieurs "
               "microgrammes par litre de zinc ou d'aluminium — bien au-delà des teneurs à mesurer. "
               "L'emploi de tubes certifiés « trace element free » (bouchon bleu marine), d'aiguilles "
               "sans métal exposé et d'une salle exempte de poussières est impératif. Le blanc "
               "correspondant au dispositif complet de prélèvement doit être analysé dans chaque série."),
 ("h3", "7.4 Interprétation clinique d'un résultat"),
 ("p", "Un résultat élémentaire ne s'interprète jamais isolément. Trois éléments de contexte sont "
       "nécessaires. D'abord la matrice et son unité : 1,0 mg/L de zinc sérique est normal, alors que "
       "1,0 mg/L de plomb sanguin correspond à une intoxication grave. Ensuite l'incertitude de mesure : "
       "un résultat de 52 µg/L avec une incertitude élargie de ± 8 µg/L ne permet pas d'affirmer un "
       "dépassement du seuil de 50 µg/L. Enfin la variabilité biologique : le zinc sérique diminue "
       "physiologiquement lors d'un syndrome inflammatoire, indépendamment du statut nutritionnel — le "
       "doser sans mesurer la CRP conduit à un contresens."),
 ("retenir", "L'analyse élémentaire biologique repose sur un trépied : une matrice adaptée à la "
             "question posée, une maîtrise rigoureuse de la contamination pré-analytique, et une "
             "interprétation contextualisée assortie de l'incertitude de mesure."),
]),

# ---------------------------------------------------------------- CHAPITRE 8
(8, "Préparation des échantillons et validation de méthode", [
 ("h3", "8.1 Pourquoi minéraliser ?"),
 ("p", "Les techniques atomiques exigent un échantillon liquide, limpide, faiblement chargé en matière "
       "organique et en sels. Une matrice biologique brute ne remplit aucune de ces conditions : la "
       "matière organique encrasse le nébuliseur, provoque des dépôts de carbone sur les cônes en "
       "ICP-MS et génère des interférences polyatomiques carbonées ; la viscosité modifie le rendement "
       "de nébulisation. La minéralisation détruit la matrice organique et libère les éléments sous "
       "forme ionique dans un milieu acide dilué."),
 ("fig", "fig11_preparation"),
 ("h3", "8.2 Minéralisation acide assistée par micro-ondes"),
 ("p", "L'acide nitrique est le réactif de référence en analyse élémentaire : oxydant puissant à chaud, "
       "il ne contient aucun élément métallique et ses sels sont solubles. Le peroxyde d'hydrogène "
       "complète l'oxydation du carbone résiduel. Le chauffage micro-ondes en réacteur fermé permet "
       "d'atteindre 180 à 220 °C sous 20 à 40 bar, conditions qui réduisent la durée du traitement à "
       "une vingtaine de minutes tout en évitant les pertes d'éléments volatils."),
 ("tab", ("Tableau 8.1 — Programme type de minéralisation micro-ondes (0,3 g de tissu)",
   ["Étape", "Puissance", "Température", "Durée", "Observation"],
   [["Rampe 1", "600 W", "20 → 120 °C", "5 min", "montée douce, dégagement de NO₂ roux"],
    ["Palier 1", "600 W", "120 °C", "5 min", "attaque de la matrice"],
    ["Rampe 2", "1 000 W", "120 → 190 °C", "8 min", "oxydation complète"],
    ["Palier 2", "1 000 W", "190 °C", "15 min", "digestat limpide et incolore"],
    ["Refroidissement", "0 W", "190 → 40 °C", "20 min", "impératif avant ouverture"]])),
 ("protocole", "Mode opératoire — minéralisation d'un échantillon biologique : (1) peser exactement "
               "0,2 à 0,5 g d'échantillon dans le réacteur en PTFE préalablement décontaminé par "
               "HNO₃ 10 % pendant 24 h ; (2) ajouter 5,0 mL de HNO₃ 65 % de qualité ultrapure et "
               "2,0 mL de H₂O₂ 30 % ; (3) laisser réagir 15 min à froid, réacteur ouvert, pour éviter "
               "une surpression ; (4) fermer et lancer le programme micro-ondes ; (5) refroidir "
               "jusqu'à moins de 40 °C avant ouverture, sous hotte ; (6) transvaser quantitativement "
               "dans une fiole jaugée de 25 mL en polypropylène, rincer trois fois le réacteur ; "
               "(7) ajouter le standard interne puis compléter avec de l'eau ultrapure de manière à "
               "obtenir HNO₃ 2 % final ; (8) traiter en parallèle un blanc de minéralisation et un "
               "matériau de référence certifié."),
 ("h3", "8.3 Le standard interne"),
 ("p", "Un standard interne est un élément absent de l'échantillon, ajouté à concentration identique "
       "dans tous les étalons, blancs et échantillons. Le signal de l'analyte est rapporté à celui du "
       "standard interne. Toute fluctuation affectant les deux de la même façon — dérive du plasma, "
       "encrassement des cônes, variation du rendement de nébulisation, différence de viscosité — se "
       "trouve ainsi compensée."),
 ("eq", "Signal corrigé = I_analyte / I_standard interne\n"
        "Critère d'acceptation : la récupération du standard interne doit rester comprise entre 70 % et\n"
        "130 % du signal obtenu dans le blanc d'étalonnage ; au-delà, la série est rejetée."),
 ("tab", ("Tableau 8.2 — Choix du standard interne en ICP-MS",
   ["Standard interne", "m/z", "Analytes couverts", "Justification du choix"],
   [["Scandium ⁴⁵Sc", "45", "Li, Be, B, Na, Mg, Al, Ca", "masse légère, absent du vivant"],
    ["Germanium ⁷⁴Ge", "74", "V, Cr, Mn, Fe, Co, Ni, Cu, Zn, As, Se", "masse moyenne, non biologique, "
     "énergie d'ionisation proche"],
    ["Yttrium ⁸⁹Y", "89", "Sr, Rb, Zr", "monoisotopique, masse moyenne"],
    ["Rhodium ¹⁰³Rh", "103", "Mo, Ag, Cd, Sn, Sb", "monoisotopique, très stable en milieu nitrique"],
    ["Indium ¹¹⁵In", "115", "Cd, Sn, Sb, Te", "monoisotopique"],
    ["Rhénium ¹⁸⁵Re", "185", "Ba, W, Hg, Tl, Pb, Bi, U", "masse lourde, couvre le haut du spectre"]])),
 ("cle", "Règle de sélection : le standard interne doit avoir une masse et une énergie de première "
         "ionisation aussi proches que possible de celles de l'analyte, être absent de l'échantillon, "
         "et ne présenter aucune interférence isobarique. En pratique, on utilise trois à quatre "
         "standards internes couvrant l'ensemble de la gamme de masse."),
 ("h3", "8.4 Validation de méthode"),
 ("p", "Valider une méthode consiste à démontrer, preuves expérimentales à l'appui, qu'elle est apte à "
       "l'usage prévu. Les référentiels applicables sont la norme ISO/IEC 17025 pour l'accréditation "
       "des laboratoires d'essais et la ligne directrice ICH Q2(R2) pour le domaine pharmaceutique."),
 ("fig", "fig12_validation"),
 ("eq", "LOD = 3,3 · s_blanc / a   (ou 3 s selon le référentiel)\n"
        "LOQ = 10 · s_blanc / a\n"
        "  s_blanc = écart type sur au moins 10 blancs indépendants ; a = pente d'étalonnage\n"
        "Récupération (%) = 100 × (C_dopé − C_non dopé) / C_ajouté\n"
        "z-score = (C_mesurée − C_certifiée) / σ_certifiée      | z | < 2 : satisfaisant"),
 ("tab", ("Tableau 8.3 — Critères d'acceptation usuels en analyse élémentaire biologique",
   ["Paramètre", "Critère d'acceptation", "Mode de vérification"],
   [["Linéarité", "R² ≥ 0,9995 sur 6 à 8 niveaux", "résidus < ± 15 % (± 20 % à la LOQ)"],
    ["LOD", "confirmée par un étalon à 2–3 fois la LOD", "10 blancs indépendants"],
    ["LOQ", "RSD ≤ 20 % et récupération 80–120 %", "6 répétitions au niveau LOQ"],
    ["Répétabilité", "RSD ≤ 5 % (ICP-MS) ; ≤ 10 % (ETAAS)", "6 répétitions à 3 niveaux, même jour"],
    ["Fidélité intermédiaire", "RSD ≤ 10–15 %", "3 jours × 2 opérateurs"],
    ["Justesse", "récupération 90–110 % ; | z | < 2", "matériau de référence certifié + ajouts dosés"],
    ["Sélectivité", "écart entre deux isotopes < 10 %", "comparaison ⁶⁶Zn / ⁶⁸Zn par exemple"],
    ["Dérive de la série", "≤ 10 % sur l'étalon de contrôle", "CQ intercalé tous les 10 échantillons"],
    ["Blanc", "< LOD, ou < 10 % du niveau le plus bas", "blanc de réactifs et blanc de matériel"]])),
 ("h3", "8.5 Expression du résultat et incertitude"),
 ("p", "Un résultat analytique n'est complet que s'il est accompagné de son incertitude élargie. "
       "L'approche GUM combine les composantes de la chaîne : pesée, dilutions, étalonnage, "
       "répétabilité et justesse. En pratique, une estimation intra-laboratoire fondée sur la fidélité "
       "intermédiaire et le biais mesuré sur le matériau de référence est acceptée."),
 ("eq", "u_c = √( u²_étalonnage + u²_répétabilité + u²_justesse + u²_dilution )\n"
        "U = k · u_c        avec k = 2 pour un niveau de confiance d'environ 95 %\n"
        "Exemple de rédaction :  Pb = (42,6 ± 5,1) µg/L  (k = 2 ; ETAAS Zeeman ; NF EN ISO 17294-2)"),
 ("retenir", "La chaîne analytique élémentaire est aussi solide que son maillon le plus faible, et ce "
             "maillon est presque toujours la préparation d'échantillon. Un ICP-MS à 300 000 € ne "
             "compense jamais un tube de prélèvement contaminé. Blanc de minéralisation, matériau de "
             "référence certifié et standard interne constituent le triptyque non négociable de la "
             "qualité."),
]),
]

# =============================================================================
# TD — PARTIE A : 8 QUESTIONS DE SYNTHESE
# =============================================================================
TD_SYNTHESE = [
 ("Expliquer pourquoi les raies atomiques sont environ dix mille fois plus fines que les bandes "
  "moléculaires, et en déduire pourquoi une lampe à cathode creuse est indispensable en absorption "
  "atomique.",
  "Un atome libre en phase gazeuse ne possède ni liaison chimique, ni mode de vibration, ni degré de "
  "liberté rotationnel : ses seuls états accessibles sont des niveaux électroniques discrets. Une "
  "transition met donc en jeu une énergie parfaitement définie, d'où une raie dont la largeur naturelle "
  "imposée par le principe d'incertitude de Heisenberg vaut environ 10⁻⁵ nm. Dans une molécule, chaque "
  "niveau électronique porte un continuum de sous-niveaux vibrationnels et rotationnels : la "
  "superposition de toutes ces transitions produit une bande large de 20 à 80 nm. En pratique, la raie "
  "atomique est élargie à 2–5 × 10⁻³ nm par l'effet Doppler (agitation thermique) et l'élargissement de "
  "Lorentz (collisions), le profil observé étant leur convolution appelée profil de Voigt. "
  "Conséquence instrumentale décisive : pour que la loi de Beer-Lambert reste applicable, la source "
  "doit émettre une bande spectrale plus étroite que la raie d'absorption. Or le meilleur monochromateur "
  "de laboratoire n'atteint qu'une bande passante de 0,1 nm, soit vingt à cinquante fois trop large : "
  "une source continue filtrée donnerait une absorbance apparente très faible et fortement non "
  "linéaire. La lampe à cathode creuse résout le problème en émettant précisément la raie de l'élément "
  "à doser, produite à basse pression et à température modérée, donc plus fine que la raie "
  "d'absorption élargie dans l'atomiseur. La contrepartie est qu'il faut une lampe par élément, ce qui "
  "rend la SAA structurellement mono-élémentaire."),

 ("À partir de la loi de Boltzmann, justifier que l'on mesure l'absorption en flamme et l'émission en "
  "plasma. Illustrer par le cas du zinc et du sodium.",
  "La loi de Boltzmann donne la fraction d'atomes portés à l'état excité : N_j/N₀ = (g_j/g₀)·exp(−ΔE/k_B T). "
  "Deux paramètres gouvernent cette fraction : l'écart énergétique ΔE, donc la longueur d'onde, et la "
  "température. Pour le sodium (raie à 589,0 nm, ΔE = 2,10 eV), la fraction excitée vaut environ "
  "1,7 × 10⁻⁴ à 2 573 K (flamme air-acétylène) : moins d'un atome sur cinq mille émet. Pour le zinc "
  "(raie à 213,9 nm, ΔE = 5,80 eV), elle chute à 6 × 10⁻¹¹, soit moins d'un atome sur dix milliards — "
  "l'émission est alors inexploitable. En revanche, plus de 99,99 % des atomes restent à l'état "
  "fondamental et sont disponibles pour absorber : c'est la population majoritaire, et c'est pourquoi "
  "l'absorption est à la fois plus sensible et plus robuste en source froide. La robustesse est un "
  "argument aussi important que la sensibilité : la fonction exponentielle rend la population excitée "
  "extrêmement sensible à la température, si bien qu'une fluctuation de 10 K modifie le signal "
  "d'émission de plusieurs pour cent, alors qu'elle n'affecte pratiquement pas la population "
  "fondamentale, donc l'absorption. À 7 000 K dans un plasma d'argon, la situation s'inverse : la "
  "fraction excitée du zinc atteint 6,5 × 10⁻⁵ et celle du sodium 6,3 × 10⁻², valeurs largement "
  "mesurables. L'émission redevient donc avantageuse, avec en prime le caractère multi-élémentaire "
  "simultané, puisque tous les éléments émettent en même temps dans le plasma."),

 ("Comparer FAAS et ETAAS sur cinq critères et indiquer, pour chacun des cas suivants, la technique à "
  "retenir : (a) calcium sérique à 100 mg/L ; (b) plombémie à 30 µg/L ; (c) zinc dans 50 µL de liquide "
  "céphalorachidien.",
  "Cinq critères de comparaison. Sensibilité : l'ETAAS l'emporte d'un facteur 100 à 1 000 (LOD de 0,005 "
  "à 1 µg/L contre 1 à 100 µg/L), grâce à un rendement d'atomisation de 90–100 % contre 0,1–1 % et à un "
  "temps de résidence de 1 à 3 s contre 10⁻⁴ s. Précision : la FAAS l'emporte nettement, avec un RSD de "
  "0,3 à 1 % contre 2 à 8 %, car l'aspiration continue moyenne le signal alors que le four dépend d'un "
  "dépôt de quelques microlitres. Volume : le four ne consomme que 5 à 50 µL contre 1 à 5 mL pour la "
  "flamme. Débit : la flamme traite 10 à 15 échantillons par heure contre 2 à 4 pour le four, dont le "
  "cycle thermique dure trois minutes. Coût : la flamme est bien plus économique, le tube de graphite "
  "coûtant environ 30 € pour 300 cycles. "
  "Applications. (a) Calcium sérique à 100 mg/L : teneur très élevée, la FAAS s'impose — la précision "
  "requise en biologie clinique est incompatible avec le RSD du four, et la teneur exigerait de toute "
  "façon une dilution considérable. Ajouter du lanthane à 1 % pour libérer le calcium des phosphates. "
  "(b) Plombémie à 30 µg/L : cette valeur est proche de la LOD de la FAAS (15 µg/L) mais très "
  "confortablement au-dessus de celle de l'ETAAS (0,1 µg/L). L'ETAAS avec correction Zeeman et "
  "modificateur Pd/Mg est la méthode de référence, l'ICP-MS étant l'alternative moderne. (c) Zinc dans "
  "50 µL de LCR : le volume disponible interdit la flamme, qui en consommerait au minimum 1 mL. "
  "L'ETAAS est la seule option en absorption atomique, avec un dépôt de 20 µL en triplicat ; l'ICP-MS "
  "conviendrait également après dilution."),

 ("Décrire le programme thermique d'un four graphite et expliquer comment se détermine expérimentalement "
  "la température de pyrolyse optimale.",
  "Le programme comporte quatre phases. Le séchage, vers 110–130 °C avec une rampe lente de 5 °C/s, "
  "évapore le solvant ; une montée trop rapide provoque une ébullition et une projection de "
  "l'échantillon hors de la zone d'analyse, cause majeure d'irreproductibilité. La pyrolyse, entre 300 "
  "et 1 200 °C, détruit la matrice organique et volatilise les sels ; c'est l'étape critique du "
  "développement de méthode. L'atomisation, entre 1 800 et 2 700 °C avec une rampe quasi instantanée de "
  "2 000 °C/s et ARRÊT du flux d'argon, produit la vapeur atomique et fournit le signal, enregistré "
  "pendant 3 à 5 s. Le nettoyage, à 2 500–2 700 °C, élimine les résidus et prévient l'effet mémoire. "
  "La température de pyrolyse optimale se détermine par la courbe de pyrolyse : on fixe la température "
  "d'atomisation à une valeur élevée, puis on mesure l'absorbance pour des températures de pyrolyse "
  "croissantes par paliers de 100 °C. Le tracé présente un plateau, puis une chute lorsque l'analyte "
  "commence à se volatiliser. On retient la température la plus élevée du plateau, généralement "
  "50 à 100 °C avant le décrochement, car elle élimine le maximum de matrice sans perte d'analyte. "
  "On trace symétriquement la courbe d'atomisation en fixant la pyrolyse à la valeur retenue et en "
  "faisant varier l'atomisation : on choisit la température la plus basse du plateau, afin de "
  "préserver la durée de vie du tube de graphite. Un modificateur de matrice, typiquement Pd/Mg(NO₃)₂, "
  "permet de déplacer le plateau de pyrolyse de 200 à 400 °C vers le haut, ce qui améliore "
  "considérablement l'élimination de la matrice."),

 ("Distinguer une interférence de fond d'une interférence chimique. Un correcteur Zeeman corrige-t-il "
  "les deux ? Détailler la conduite à tenir face à un dosage de calcium sérique donnant des valeurs "
  "systématiquement basses de 35 %.",
  "L'absorption non spécifique, ou fond, est un phénomène OPTIQUE : des bandes d'absorption moléculaire "
  "(NaCl, sulfates, oxydes) et la diffusion par des particules non vaporisées atténuent le faisceau "
  "sans qu'aucun atome de l'analyte ne soit impliqué. L'interférence chimique est un phénomène "
  "CHIMIQUE se produisant dans l'atomiseur : l'analyte est engagé dans un composé thermiquement stable "
  "et n'est pas libéré sous forme d'atome libre ; il y a donc réellement moins d'atomes absorbants. "
  "Le correcteur Zeeman ne traite QUE le fond. Son principe est de mesurer l'absorbance totale avec le "
  "champ magnétique coupé (atome + fond) puis l'absorbance du fond seul avec le champ appliqué, la "
  "raie atomique étant alors dédoublée hors de la bande de mesure ; la soustraction donne le signal "
  "atomique. Ce dispositif est aveugle à une interférence chimique, puisque celle-ci diminue "
  "véritablement le nombre d'atomes libres : la mesure est exacte, c'est l'échantillon qui a été "
  "appauvri en atomes. "
  "Face à un calcium systématiquement bas de 35 % : le diagnostic le plus probable est l'interférence "
  "des phosphates sériques, qui forment avec Ca²⁺ un pyrophosphate réfractaire non dissocié à 2 300 °C. "
  "Conduite à tenir en quatre temps. Premièrement, confirmer par la méthode des ajouts dosés : si la "
  "pente des ajouts est inférieure à celle de l'étalonnage externe, l'effet de matrice est établi. "
  "Deuxièmement, ajouter un agent libérateur — chlorure de lanthane à 1 % m/v — à tous les échantillons "
  "ET à tous les étalons ; le lanthane capte préférentiellement les phosphates et libère le calcium. "
  "Troisièmement, en alternative, passer à une flamme N₂O-acétylène à 2 955 °C, qui dissocie le "
  "pyrophosphate, en ajoutant alors un tampon d'ionisation au césium car cette flamme ionise le "
  "calcium. Quatrièmement, valider la correction sur un matériau de référence certifié de sérum : la "
  "récupération doit revenir dans l'intervalle 90–110 %."),

 ("Expliquer l'origine des interférences polyatomiques en ICP-MS et le fonctionnement de la cellule de "
  "collision. Traiter le cas du dosage du ⁵⁶Fe et du ⁷⁵As dans un sérum.",
  "Dans le plasma d'argon, les ions ne sont pas tous monoatomiques : il se forme aussi des ions "
  "moléculaires à partir de l'argon du plasma, de l'oxygène et de l'hydrogène de l'eau, de l'azote de "
  "l'air entraîné, du carbone de la matrice organique et du chlore des matrices biologiques. Un "
  "quadripôle ne sépare que les masses nominales : il ne peut distinguer ⁵⁶Fe⁺ (masse exacte 55,9349) "
  "de ⁴⁰Ar¹⁶O⁺ (55,9573), dont l'écart de 0,022 u exigerait une résolution d'environ 2 500 alors qu'un "
  "quadripôle plafonne à 300. "
  "La cellule de collision exploite une différence physique et non une différence de masse : un ion "
  "polyatomique, formé de plusieurs atomes, présente une section efficace de collision nettement plus "
  "grande qu'un ion monoatomique de même masse nominale. En remplissant la cellule d'hélium à 4 à "
  "6 mL/min, on impose de nombreuses collisions ; l'ion polyatomique en subit davantage et perd plus "
  "d'énergie cinétique. Une barrière de potentiel placée en sortie de cellule, réglée quelques volts "
  "au-dessus, ne laisse alors passer que les ions ayant conservé une énergie suffisante — c'est la "
  "discrimination par énergie cinétique (KED). "
  "Cas du ⁵⁶Fe : l'interférent est ⁴⁰Ar¹⁶O⁺, omniprésent puisque le plasma est en argon et "
  "l'échantillon aqueux. Le mode hélium avec KED est la solution standard ; on peut aussi utiliser le "
  "mode hydrogène, qui neutralise ArO⁺ par réaction, ou se reporter sur ⁵⁷Fe, moins abondant (2,1 %) "
  "donc moins sensible. Cas du ⁷⁵As : l'arsenic est monoisotopique, il est donc impossible de changer "
  "de masse ; l'interférent est ⁴⁰Ar³⁵Cl⁺, formé à partir du chlorure très abondant dans le sérum. "
  "Trois stratégies : le mode hélium KED, la correction mathématique fondée sur le ³⁷Cl (équation "
  "d'interférence), ou le mode réaction à l'oxygène en ICP-MS/MS qui déplace l'arsenic vers ⁷⁵As¹⁶O⁺ à "
  "la masse 91, où aucun interférent n'existe. Cette dernière option est aujourd'hui la référence."),

 ("Justifier chaque étape d'une minéralisation HNO₃/H₂O₂ et expliquer le rôle du standard interne. "
  "Pourquoi le germanium plutôt que le zinc ?",
  "La minéralisation répond à quatre exigences des techniques atomiques : un échantillon liquide, "
  "limpide, pauvre en matière organique et de viscosité maîtrisée. L'acide nitrique est le réactif de "
  "référence car il est un oxydant puissant à chaud, ne contient aucun élément métallique — "
  "contrairement à l'acide sulfurique ou perchlorique qui apportent des interférences — et ses sels "
  "sont solubles. Le peroxyde d'hydrogène complète l'oxydation du carbone résiduel, dont la présence "
  "génèrerait des interférences polyatomiques carbonées (ArC⁺ sur ⁵²Cr) et des dépôts sur les cônes. "
  "Le chauffage micro-ondes en réacteur fermé à 180–200 °C sous 20 à 40 bar accélère la réaction tout "
  "en empêchant la perte d'éléments volatils (Hg, As, Se) qui s'échapperaient en système ouvert. Le "
  "refroidissement complet avant ouverture est une consigne de sécurité impérative : l'ouverture d'un "
  "réacteur chaud provoque une projection d'acide bouillant. La dilution finale à HNO₃ 2 % correspond à "
  "l'acidité optimale pour l'ICP-MS : suffisante pour maintenir les éléments en solution, assez faible "
  "pour ne pas corroder les cônes. "
  "Le standard interne est un élément ajouté à concentration identique dans tous les blancs, étalons et "
  "échantillons ; on rapporte le signal de l'analyte à celui du standard interne. Toute fluctuation "
  "affectant les deux de la même manière — dérive du plasma, encrassement progressif des cônes, "
  "variation du rendement de nébulisation liée à la viscosité — se compense dans le rapport. Sur une "
  "série de quarante échantillons, une dérive de 30 % peut ainsi être ramenée à moins de 3 %. "
  "Le germanium est choisi pour le zinc parce qu'il satisfait trois conditions que le zinc ne peut "
  "évidemment pas remplir. D'abord, un standard interne doit être ABSENT de l'échantillon : utiliser le "
  "zinc comme standard interne pour doser le zinc est un contresens, puisqu'on ne pourrait plus "
  "distinguer l'ajout de la teneur native. Le germanium, lui, est absent des matrices biologiques. "
  "Ensuite, sa masse (74) est proche de celle du zinc (64–68), ce qui garantit un comportement "
  "similaire dans l'optique ionique, où la transmission dépend de la masse. Enfin, son énergie de "
  "première ionisation (7,90 eV) est voisine de celle du zinc (9,39 eV), ce qui assure un rendement "
  "d'ionisation comparable et donc une compensation fidèle des variations du plasma."),

 ("Définir LOD, LOQ, fidélité et justesse. Un laboratoire rapporte « Pb = 48 µg/L » sur un sang "
  "d'enfant, le seuil d'intervention étant de 50 µg/L. Quelles informations manquent pour conclure ?",
  "La LOD (limite de détection) est la plus petite concentration détectable avec une confiance "
  "raisonnable, sans être quantifiable : LOD = 3,3 × s_blanc / a, où s_blanc est l'écart type sur au "
  "moins dix blancs indépendants et a la pente d'étalonnage. La LOQ (limite de quantification) est la "
  "plus petite concentration mesurable avec une exactitude et une fidélité acceptables : "
  "LOQ = 10 × s_blanc / a, avec pour critères un RSD ≤ 20 % et une récupération de 80 à 120 % à ce "
  "niveau. La fidélité décrit la dispersion des résultats de mesures répétées ; elle se décline en "
  "répétabilité (même série, même opérateur, même jour) et fidélité intermédiaire (jours et opérateurs "
  "différents), et s'exprime par un coefficient de variation. La justesse, ou exactitude, décrit "
  "l'écart entre la moyenne des mesures et la valeur vraie ; elle s'évalue par la récupération sur un "
  "matériau de référence certifié ou par ajouts dosés, avec un critère de 90 à 110 % ou un z-score "
  "inférieur à 2 en valeur absolue. Fidélité et justesse sont indépendantes : une méthode peut être "
  "très fidèle et fausse, par exemple en présence d'un biais systématique d'étalonnage. "
  "Le résultat « Pb = 48 µg/L » est inexploitable en l'état, car il manque cinq informations. "
  "Premièrement l'incertitude élargie : si U (k = 2) vaut ± 6 µg/L, le résultat s'écrit 48 ± 6 µg/L, "
  "soit un intervalle de 42 à 54 µg/L qui chevauche le seuil de 50 — on ne peut donc ni affirmer ni "
  "exclure le dépassement, et un contrôle s'impose. Deuxièmement la matrice exacte : le plomb est à "
  "plus de 95 % érythrocytaire, un dosage sur sérum au lieu de sang total serait aberrant. "
  "Troisièmement la méthode et la référence normative (ETAAS Zeeman ou ICP-MS ; NF EN ISO 17294-2). "
  "Quatrièmement les données de contrôle qualité de la série : récupération du matériau de référence, "
  "valeur du blanc, récupération du standard interne. Cinquièmement la traçabilité du prélèvement : "
  "tube certifié sans métaux, absence de contamination, délai avant analyse. Conclusion : face à une "
  "valeur si proche du seuil d'intervention, la conduite à tenir est de confirmer sur un nouveau "
  "prélèvement, idéalement par une méthode différente."),
]

# =============================================================================
# TD — PARTIE B : 8 EXERCICES DE CALCUL
# =============================================================================
TD_EXOS = [
 ("Exercice 1 — Loi de Boltzmann et choix absorption/émission",
  "On considère la raie de résonance du zinc à 213,9 nm. Les poids statistiques valent g_j/g₀ = 3.\n"
  "Données : h = 6,626 × 10⁻³⁴ J·s ; c = 2,998 × 10⁸ m·s⁻¹ ; k_B = 1,381 × 10⁻²³ J·K⁻¹ ; "
  "1 eV = 1,602 × 10⁻¹⁹ J.\n"
  "a) Calculer l'énergie de transition en joules puis en électronvolts.\n"
  "b) Calculer la fraction d'atomes excités dans une flamme air-acétylène à 2 573 K.\n"
  "c) Refaire le calcul pour un plasma à 7 000 K.\n"
  "d) Conclure sur la technique à privilégier dans chaque cas.",
  "a) ΔE = h·c/λ = (6,626 × 10⁻³⁴ × 2,998 × 10⁸) / (213,9 × 10⁻⁹) = 9,288 × 10⁻¹⁹ J.\n"
  "   En électronvolts : ΔE = 9,288 × 10⁻¹⁹ / 1,602 × 10⁻¹⁹ = 5,80 eV.\n"
  "b) N_j/N₀ = 3 × exp(−9,288 × 10⁻¹⁹ / (1,381 × 10⁻²³ × 2 573))\n"
  "   Exposant = −9,288 × 10⁻¹⁹ / 3,553 × 10⁻²⁰ = −26,14\n"
  "   N_j/N₀ = 3 × e⁻²⁶'¹⁴ = 3 × 4,44 × 10⁻¹² = 1,33 × 10⁻¹¹.\n"
  "   Soit environ un atome sur 75 milliards à l'état excité.\n"
  "c) À 7 000 K : exposant = −9,288 × 10⁻¹⁹ / (1,381 × 10⁻²³ × 7 000) = −9,608\n"
  "   N_j/N₀ = 3 × e⁻⁹'⁶⁰⁸ = 3 × 6,71 × 10⁻⁵ = 2,01 × 10⁻⁴.\n"
  "   La fraction excitée a été multipliée par environ 15 000.\n"
  "d) En flamme, la population excitée est totalement négligeable : l'émission est inexploitable et "
  "l'on mesure l'ABSORPTION, qui met à profit les 99,999 999 999 % d'atomes restés à l'état "
  "fondamental. En plasma, la fraction excitée de 2 × 10⁻⁴ correspond à un signal d'émission "
  "parfaitement mesurable : l'ÉMISSION (ICP-AES) devient exploitable, avec l'avantage décisif d'être "
  "multi-élémentaire simultanée."),

 ("Exercice 2 — Étalonnage FAAS et dosage du zinc sérique",
  "Gamme d'étalonnage du zinc par FAAS à 213,9 nm :\n"
  "C (mg/L) :  0,00 ; 0,20 ; 0,50 ; 1,00 ; 1,50 ; 2,00\n"
  "Absorbance : 0,002 ; 0,048 ; 0,119 ; 0,241 ; 0,358 ; 0,477\n"
  "Un sérum dilué au 1/5 dans HNO₃ 1 % donne A = 0,182.\n"
  "a) Déterminer l'équation de la droite et le coefficient de détermination.\n"
  "b) Calculer la concentration en zinc du sérum en mg/L puis en µmol/L (M = 65,38 g/mol).\n"
  "c) Situer le résultat par rapport aux valeurs de référence (11–18 µmol/L).\n"
  "d) La mesure est-elle dans le domaine optimal d'absorbance ?",
  "a) Moyennes : C̄ = 0,8667 mg/L ; Ā = 0,20750.\n"
  "   Σ(Cᵢ−C̄)(Aᵢ−Ā) = 0,68975 et Σ(Cᵢ−C̄)² = 2,89333\n"
  "   pente a = 0,68975/2,89333 = 0,23840 L·mg⁻¹\n"
  "   ordonnée b = 0,20750 − 0,23840 × 0,8667 = 0,00087\n"
  "   Équation : A = 0,2384 × C + 0,0009, avec R² = 0,99993.\n"
  "b) C_diluée = (0,182 − 0,0009)/0,2384 = 0,7596 mg/L\n"
  "   C_sérum = 0,7596 × 5 = 3,798 mg/L ≈ 3,80 mg/L\n"
  "   En micromoles : 3,798/65,38 × 1 000 = 58,1 µmol/L.\n"
  "c) La valeur de 58,1 µmol/L est très supérieure à l'intervalle de référence 11–18 µmol/L. Avant de "
  "conclure à une surcharge, il faut impérativement suspecter une HÉMOLYSE : l'érythrocyte contient "
  "environ dix fois plus de zinc que le plasma, et une hémolyse même discrète multiplie le résultat. "
  "Vérifier l'aspect du sérum, doser l'hémoglobine libre, et redemander un prélèvement sur tube "
  "certifié sans métaux. Une contamination par le tube ou le bouchon est l'autre hypothèse majeure.\n"
  "d) A = 0,182 se situe légèrement en dessous de la borne inférieure recommandée de 0,2. La mesure "
  "reste acceptable mais gagnerait en exactitude avec une dilution moindre, par exemple au 1/3, qui "
  "porterait l'absorbance vers 0,30."),

 ("Exercice 3 — Méthode des ajouts dosés",
  "Un digestat d'urine est analysé pour le cadmium par ETAAS. On prépare cinq aliquotes de 5,0 mL "
  "auxquelles on ajoute 50 µL d'une solution étalon de Cd, puis on complète à 5,5 mL.\n"
  "Ajout (µg/L dans la fiole finale) : 0 ; 1,0 ; 2,0 ; 3,0 ; 4,0\n"
  "Absorbance : 0,112 ; 0,168 ; 0,221 ; 0,277 ; 0,331\n"
  "a) Tracer conceptuellement la droite et donner son équation.\n"
  "b) Déterminer la concentration en Cd dans la solution mesurée par extrapolation.\n"
  "c) Remonter à la concentration dans l'urine initiale.\n"
  "d) Pourquoi cette méthode plutôt qu'un étalonnage externe ?",
  "a) Moyennes : x̄ = 2,0 µg/L ; ȳ = 0,2218.\n"
  "   Σ(xᵢ−x̄)(yᵢ−ȳ) = 0,1090 et Σ(xᵢ−x̄)² = 10,0\n"
  "   pente a = 0,01090 L·µg⁻¹ ; ordonnée b = 0,2218 − 0,01090 × 2,0 = 0,2000\n"
  "   Équation : A = 0,01090 × C_ajoutée + 0,2000, avec R² = 0,9999.\n"
  "b) L'extrapolation à A = 0 donne l'abscisse à l'origine :\n"
  "   C_x = |b/a| = 0,2000/0,01090 = 18,35 µg/L dans la solution mesurée.\n"
  "c) L'urine a été diluée de 5,0 mL à 5,5 mL, soit un facteur 1,10 :\n"
  "   C_urine = 18,35 × (5,5/5,0) = 20,2 µg/L.\n"
  "   Remarque : cette valeur dépasse largement la valeur limite de 5 µg/g de créatinine ; il faut "
  "normaliser par la créatinine urinaire avant toute interprétation clinique.\n"
  "d) L'urine est une matrice complexe et surtout VARIABLE d'un sujet à l'autre : force ionique, "
  "créatinine, urée, pigments. Des étalons aqueux ne subiraient pas les mêmes effets de matrice que "
  "l'échantillon, ce qui biaiserait l'étalonnage externe. Dans la méthode des ajouts dosés, chaque "
  "point subit rigoureusement le même effet de matrice, qui se trouve donc compensé. La contrepartie "
  "est le coût : cinq mesures par échantillon au lieu d'une. Attention, la méthode ne corrige PAS un "
  "fond additif ni une contamination — seulement un effet multiplicatif."),

 ("Exercice 4 — LOD, LOQ et conformité d'un résultat",
  "Dix blancs de minéralisation analysés par ICP-MS pour le plomb donnent les signaux suivants (cps) :\n"
  "182 ; 205 ; 168 ; 221 ; 194 ; 176 ; 213 ; 188 ; 199 ; 184\n"
  "La pente d'étalonnage vaut a = 2 450 cps par µg/L.\n"
  "a) Calculer la moyenne et l'écart type des blancs.\n"
  "b) Calculer la LOD et la LOQ.\n"
  "c) Un échantillon donne 1 420 cps. Le résultat est-il quantifiable ?\n"
  "d) La méthode convient-elle au dépistage du saturnisme infantile (seuil 50 µg/L) ?",
  "a) Somme = 1 930 ; moyenne = 193,0 cps.\n"
  "   Écarts à la moyenne : −11 ; 12 ; −25 ; 28 ; 1 ; −17 ; 20 ; −5 ; 6 ; −9\n"
  "   Σ(écarts)² = 121+144+625+784+1+289+400+25+36+81 = 2 506\n"
  "   s = √(2 506/9) = √278,4 = 16,69 cps.\n"
  "b) LOD = 3,3 × s/a = 3,3 × 16,69/2 450 = 0,0225 µg/L ≈ 0,022 µg/L.\n"
  "   LOQ = 10 × s/a = 10 × 16,69/2 450 = 0,0681 µg/L ≈ 0,068 µg/L.\n"
  "c) Signal net = 1 420 − 193 = 1 227 cps\n"
  "   C = 1 227/2 450 = 0,501 µg/L.\n"
  "   Cette valeur est très supérieure à la LOQ (0,068 µg/L), d'un facteur 7,4 : le résultat est "
  "pleinement quantifiable. On peut le rapporter avec son incertitude.\n"
  "d) Le seuil d'intervention du saturnisme infantile est de 50 µg/L, soit environ 2 200 fois la LOQ "
  "de la méthode. La méthode est donc très largement adaptée — elle est même surdimensionnée pour ce "
  "seul usage. En pratique, cette sensibilité permet de travailler sur des volumes réduits (prélèvement "
  "capillaire chez le nourrisson) et de fortes dilutions, ce qui limite les effets de matrice et "
  "l'encrassement des cônes."),

 ("Exercice 5 — Correction par standard interne",
  "Une série ICP-MS pour le cuivre utilise le ⁷⁴Ge comme standard interne à 10 µg/L.\n"
  "Étalon de contrôle (5,00 µg/L de Cu) mesuré au début et à la fin de la série :\n"
  "  Début : I(Cu) = 62 400 cps ; I(Ge) = 148 000 cps\n"
  "  Fin   : I(Cu) = 44 900 cps ; I(Ge) = 106 500 cps\n"
  "a) Calculer la dérive apparente du signal du cuivre.\n"
  "b) Calculer les rapports Cu/Ge et la dérive après correction.\n"
  "c) Le critère d'acceptation est une dérive ≤ 10 %. Conclure.\n"
  "d) Citer deux causes physiques de cette dérive.",
  "a) Dérive brute = (44 900 − 62 400)/62 400 × 100 = −28,0 %.\n"
  "   Sans correction, cette dérive de 28 % rendrait la série non conforme et imposerait de tout "
  "réanalyser.\n"
  "b) Rapport au début : 62 400/148 000 = 0,4216\n"
  "   Rapport à la fin : 44 900/106 500 = 0,4216\n"
  "   Dérive corrigée = (0,4216 − 0,4216)/0,4216 × 100 = 0,0 %.\n"
  "   La correction est ici parfaite car l'analyte et le standard interne ont dérivé exactement dans "
  "les mêmes proportions.\n"
  "c) La dérive corrigée de 0,0 % est très largement inférieure au critère de 10 % : la série est "
  "CONFORME et les résultats sont validés. Il faut également vérifier que la récupération du "
  "standard interne reste dans l'intervalle 70–130 % : ici 106 500/148 000 = 72 %, ce qui est "
  "juste acceptable mais signale qu'un nettoyage s'impose avant la série suivante.\n"
  "d) Deux causes principales : d'une part l'encrassement progressif des cônes sampler et skimmer par "
  "des dépôts de matrice, qui réduit la transmission ionique ; d'autre part la dérive thermique du "
  "plasma et de l'optique ionique, ou l'obstruction partielle du nébuliseur par des sels. Toutes "
  "affectent l'ensemble des masses de façon comparable, ce qui rend précisément la correction par "
  "standard interne efficace."),

 ("Exercice 6 — Interférence polyatomique et choix d'isotope",
  "On dose le sélénium dans un sérum par ICP-MS. Abondances : ⁷⁸Se 23,8 % ; ⁸⁰Se 49,6 % ; ⁸²Se 8,7 %.\n"
  "En mode standard, ⁸⁰Se donne un signal de 18 500 cps sur le blanc et 21 300 cps sur un étalon à "
  "1,00 µg/L. En mode hélium, ces valeurs deviennent 240 cps et 2 950 cps.\n"
  "a) Identifier l'interférent sur la masse 80 et calculer le signal net dans chaque mode.\n"
  "b) Calculer le rapport signal/fond dans chaque mode.\n"
  "c) Quel mode retenir ? Quel isotope alternatif proposer ?\n"
  "d) Estimer la perte de sensibilité due au mode hélium.",
  "a) L'interférent est le dimère d'argon ⁴⁰Ar₂⁺, dont la masse nominale est 80 : il est massivement "
  "produit dans un plasma d'argon.\n"
  "   Mode standard : signal net = 21 300 − 18 500 = 2 800 cps par µg/L.\n"
  "   Mode hélium : signal net = 2 950 − 240 = 2 710 cps par µg/L.\n"
  "b) Rapport signal net / fond :\n"
  "   Mode standard : 2 800/18 500 = 0,151 — le fond est 6,6 fois plus grand que le signal utile.\n"
  "   Mode hélium : 2 710/240 = 11,3 — le signal utile domine largement.\n"
  "   Le gain sur le rapport signal/fond est d'un facteur 75.\n"
  "c) Le mode HÉLIUM s'impose sans hésitation : bien que la sensibilité brute soit à peine réduite, le "
  "fond est divisé par 77, ce qui améliore la LOD dans les mêmes proportions. Un fond élevé et "
  "variable dégrade en effet directement l'écart type du blanc, donc la LOD. Comme isotope "
  "alternatif, on peut se reporter sur ⁷⁸Se (23,8 %), moins abondant donc moins sensible d'un facteur "
  "deux environ, mais interféré seulement par ⁴⁰Ar³⁸Ar⁺, beaucoup moins abondant. Le ⁸²Se (8,7 %) est "
  "le moins interféré mais aussi le moins sensible. La solution optimale actuelle est l'ICP-MS/MS en "
  "mode oxygène, qui déplace le sélénium vers SeO⁺ à la masse 96.\n"
  "d) Perte de sensibilité = (2 800 − 2 710)/2 800 × 100 = 3,2 %. Elle est ici remarquablement faible ; "
  "en pratique, le mode hélium coûte plutôt un facteur 2 à 5 sur la sensibilité brute, toujours "
  "largement compensé par l'effondrement du fond."),

 ("Exercice 7 — Minéralisation et calcul de teneur dans un tissu",
  "On minéralise 0,2453 g de foie lyophilisé dans 5 mL de HNO₃ et 2 mL de H₂O₂, puis on complète à "
  "25,0 mL. Le digestat est dilué au 1/10 avant analyse ICP-MS.\n"
  "Le cuivre mesuré dans la solution finale vaut 8,42 µg/L ; le blanc de minéralisation traité de "
  "façon identique donne 0,31 µg/L.\n"
  "a) Corriger du blanc et calculer la concentration dans le digestat.\n"
  "b) Calculer la masse totale de cuivre dans la prise d'essai.\n"
  "c) Exprimer la teneur en µg/g puis en mg/kg de matière sèche.\n"
  "d) Le matériau de référence certifié analysé en parallèle affiche 12,4 mg/kg mesuré pour une valeur "
  "certifiée de 12,8 ± 0,6 mg/kg. Calculer la récupération et le z-score, puis conclure.",
  "a) C_corrigée = 8,42 − 0,31 = 8,11 µg/L dans la solution mesurée.\n"
  "   Dans le digestat non dilué : 8,11 × 10 = 81,1 µg/L.\n"
  "b) Le digestat a un volume de 25,0 mL = 0,0250 L.\n"
  "   m(Cu) = 81,1 × 0,0250 = 2,0275 µg ≈ 2,03 µg.\n"
  "c) Teneur = 2,0275 µg / 0,2453 g = 8,266 µg/g ≈ 8,27 µg/g.\n"
  "   Comme 1 µg/g = 1 mg/kg, la teneur vaut 8,27 mg/kg de matière sèche.\n"
  "   Cette valeur est cohérente avec les teneurs hépatiques usuelles (4 à 20 mg/kg de poids sec).\n"
  "d) Récupération = 100 × 12,4/12,8 = 96,9 %, comprise dans l'intervalle d'acceptation 90–110 %.\n"
  "   z-score = (12,4 − 12,8)/0,6 = −0,67. Comme |z| = 0,67 < 2, le résultat est satisfaisant.\n"
  "   Conclusion : la justesse de la méthode est démontrée sur cette série, les résultats des "
  "échantillons peuvent être validés et rapportés."),

 ("Exercice 8 — Incertitude élargie et décision clinique",
  "Un dosage de plombémie par ETAAS donne C = 46,8 µg/L. Les composantes d'incertitude relatives "
  "évaluées sont : étalonnage 2,5 % ; répétabilité 4,0 % ; justesse 3,0 % ; dilution 1,5 %.\n"
  "a) Calculer l'incertitude-type composée relative puis absolue.\n"
  "b) Calculer l'incertitude élargie à k = 2 et rédiger le résultat.\n"
  "c) Le seuil d'intervention chez l'enfant est de 50 µg/L. Peut-on conclure à la non-conformité ?\n"
  "d) Quelle composante faut-il améliorer en priorité, et comment ?",
  "a) Les composantes étant indépendantes, elles se combinent quadratiquement :\n"
  "   u_c(rel) = √(2,5² + 4,0² + 3,0² + 1,5²) = √(6,25 + 16,00 + 9,00 + 2,25) = √33,50 = 5,79 %.\n"
  "   u_c(abs) = 5,79 % × 46,8 = 2,71 µg/L.\n"
  "b) U = k × u_c = 2 × 2,71 = 5,42 ≈ 5,4 µg/L.\n"
  "   Rédaction du résultat : Pb = (46,8 ± 5,4) µg/L (k = 2, niveau de confiance environ 95 %), "
  "ETAAS avec correction Zeeman.\n"
  "c) L'intervalle de confiance s'étend de 41,4 à 52,2 µg/L. Il CHEVAUCHE le seuil de 50 µg/L : on ne "
  "peut donc ni affirmer, ni exclure le dépassement. La décision statistiquement rigoureuse est de "
  "déclarer le résultat non concluant et de demander un contrôle sur un nouveau prélèvement. Rapporter "
  "« 46,8 µg/L, inférieur au seuil, donc conforme » serait une faute d'interprétation grave, "
  "particulièrement en pédiatrie.\n"
  "d) La composante dominante est la répétabilité (4,0 %), qui contribue pour 16,00/33,50 = 47,8 % de "
  "la variance totale. C'est elle qu'il faut améliorer en priorité. Deux leviers : augmenter le nombre "
  "de réplicats, puisque l'écart type de la moyenne varie en 1/√n — passer de 2 à 5 injections "
  "diviserait cette composante par 1,58 et ramènerait u_c à 4,6 % ; et améliorer la maîtrise du dépôt "
  "dans le four (vérification du passeur, qualité du tube de graphite, usage d'une plateforme de "
  "L'vov). L'alternative est de basculer sur l'ICP-MS, dont la répétabilité typique est de 1 à 3 %."),
]

# =============================================================================
# TD — PARTIE C : 20 QCM
# =============================================================================
QCM = [
 ("La largeur naturelle d'une raie atomique est de l'ordre de :",
  ["10⁻⁵ nm", "10⁻² nm", "1 nm", "10 nm", "50 nm"], 0,
  "La largeur naturelle imposée par le principe d'incertitude de Heisenberg est d'environ 10⁻⁵ nm. "
  "Les effets Doppler et Lorentz l'élargissent en pratique à 2–5 × 10⁻³ nm."),

 ("En absorption atomique, la lampe à cathode creuse est indispensable parce que :",
  ["sa raie d'émission est plus fine que la raie d'absorption, ce qui valide Beer-Lambert",
   "elle est moins coûteuse qu'une lampe à deutérium",
   "elle émet un spectre continu couvrant tout l'UV-visible",
   "elle ne nécessite aucun temps de stabilisation",
   "elle permet l'analyse simultanée de plusieurs éléments"], 0,
  "Aucun monochromateur n'atteint une bande passante inférieure à la largeur d'une raie atomique. La "
  "HCL contourne le problème en émettant directement la raie de l'élément, plus fine que la raie "
  "d'absorption élargie dans l'atomiseur."),

 ("La flamme air-acétylène atteint une température d'environ :",
  ["2 300 °C", "1 500 °C", "2 955 °C", "5 000 °C", "7 000 °C"], 0,
  "Air-acétylène : 2 300 °C, la flamme de référence pour environ 35 éléments. N₂O-acétylène monte à "
  "2 955 °C pour les éléments réfractaires."),

 ("Le rendement d'atomisation d'un four graphite est d'environ :",
  ["90–100 %", "0,1–1 %", "10–20 %", "40–50 %", "toujours exactement 100 %"], 0,
  "C'est l'un des deux facteurs du gain de sensibilité de l'ETAAS, avec le temps de résidence de 1 à "
  "3 s contre 10⁻⁴ s en flamme. La flamme, elle, n'atomise que 0,1 à 1 % de l'échantillon aspiré."),

 ("Pendant l'étape d'atomisation en four graphite :",
  ["le flux d'argon est interrompu pour confiner la vapeur atomique",
   "le flux d'argon est porté à son maximum",
   "la température est abaissée à 500 °C",
   "l'échantillon est déposé dans le tube",
   "on procède au séchage du solvant"], 0,
  "L'arrêt du gaz de balayage pendant l'atomisation maintient les atomes dans le faisceau optique et "
  "maximise le signal. Le flux est rétabli à l'étape de nettoyage."),

 ("Un modificateur de matrice Pd/Mg(NO₃)₂ sert principalement à :",
  ["stabiliser thermiquement l'analyte pour permettre une pyrolyse plus poussée",
   "abaisser la température d'atomisation",
   "corriger l'absorption non spécifique",
   "supprimer l'ionisation des alcalins",
   "augmenter le volume déposé dans le four"], 0,
  "Le modificateur universel Pd/Mg permet de monter la pyrolyse jusqu'à 1 000–1 200 °C sans perdre "
  "Pb, Cd, As ou Se, ce qui élimine bien mieux la matrice."),

 ("L'interférence des phosphates sur le dosage du calcium en flamme se corrige par :",
  ["l'ajout de lanthane à 1 % comme agent libérateur",
   "un correcteur de fond Zeeman",
   "l'ajout de césium comme tampon d'ionisation",
   "une dilution au 1/100",
   "le passage à une longueur d'onde secondaire"], 0,
  "Il s'agit d'une interférence CHIMIQUE (pyrophosphate réfractaire), que le correcteur de fond ne "
  "traite pas. Le lanthane capte préférentiellement les phosphates et libère le calcium."),

 ("Le correcteur de fond par effet Zeeman :",
  ["mesure l'absorbance totale champ coupé puis le fond seul champ appliqué",
   "corrige les interférences chimiques et d'ionisation",
   "n'est utilisable qu'en dessous de 430 nm",
   "augmente la sensibilité de 20 %",
   "remplace la lampe à cathode creuse"], 0,
  "A_atomique = A(champ OFF) − A(champ ON). Il ne corrige QUE l'absorption non spécifique, sur toute la "
  "gamme spectrale, au prix d'une perte de sensibilité de 10 à 20 %."),

 ("Un tampon d'ionisation (CsCl, KCl) est ajouté pour :",
  ["saturer le milieu en électrons et déplacer l'équilibre M ⇌ M⁺ + e⁻ vers M⁰",
   "éliminer les phosphates interférents",
   "augmenter la température de la flamme",
   "corriger la diffusion par les particules",
   "stabiliser le pH de l'échantillon"], 0,
  "Un élément très facilement ionisable, ajouté en excès, libère des électrons qui répriment "
  "l'ionisation de l'analyte. Il doit être ajouté aux échantillons ET aux étalons."),

 ("Dans une torche ICP, le débit d'argon plasmagène est typiquement de :",
  ["12–18 L/min", "0,8–1,0 L/min", "0,5–1,5 L/min", "50 L/min", "0,1 L/min"], 0,
  "Trois flux : plasmagène 12–18 L/min, auxiliaire 0,5–1,5 L/min, nébuliseur 0,8–1,0 L/min. La "
  "consommation totale est le principal poste de fonctionnement d'un ICP."),

 ("La zone analytique normale (NAZ) d'un plasma ICP se situe vers :",
  ["6 000–6 500 K", "2 300 K", "10 000 K", "1 000 K", "15 000 K"], 0,
  "La zone d'induction atteint 10 000 K, la zone de chauffage initial 8 000 K, et l'observation se fait "
  "dans la NAZ vers 6 000–6 500 K, à 10–20 mm au-dessus de la bobine."),

 ("L'argon est choisi comme gaz plasmagène notamment parce que :",
  ["son énergie de première ionisation (15,76 eV) dépasse celle de tous les analytes",
   "il est le gaz le moins coûteux disponible",
   "il forme des oxydes stables avec les analytes",
   "il émet un spectre continu intense",
   "il permet de travailler à pression atmosphérique réduite"], 0,
  "Gaz noble ne formant ni oxydes ni carbures, avec une énergie d'ionisation supérieure à celle de tous "
  "les éléments analysables, ce qui garantit leur ionisation efficace."),

 ("La plage dynamique de l'ICP-MS est d'environ :",
  ["8 à 9 décades", "2 décades", "3 à 4 décades", "5 à 6 décades", "12 décades"], 0,
  "ICP-MS : 8–9 décades. À comparer à l'ICP-AES (5–6), la FAAS (2–3) et l'ETAAS (2 décades seulement)."),

 ("L'interférent polyatomique classique du ⁵⁶Fe⁺ en ICP-MS est :",
  ["⁴⁰Ar¹⁶O⁺", "⁴⁰Ar³⁵Cl⁺", "⁴⁰Ar₂⁺", "⁴⁰Ar¹²C⁺", "³²S¹⁶O₂⁺"], 0,
  "ArO⁺ (55,9573) contre ⁵⁶Fe⁺ (55,9349) : un quadripôle ne les sépare pas. ArCl⁺ interfère ⁷⁵As, Ar₂⁺ "
  "interfère ⁸⁰Se, ArC⁺ interfère ⁵²Cr."),

 ("En mode collision à l'hélium, la discrimination repose sur :",
  ["la section efficace plus grande de l'ion polyatomique, qui perd plus d'énergie cinétique",
   "une réaction chimique entre l'hélium et l'interférent",
   "la différence de charge entre analyte et interférent",
   "un filtrage magnétique haute résolution",
   "la différence de masse exacte entre les deux ions"], 0,
  "C'est la discrimination par énergie cinétique (KED) : l'ion polyatomique subit plus de collisions et "
  "ne franchit pas la barrière de potentiel en sortie de cellule."),

 ("Le plomb sanguin doit être dosé sur :",
  ["sang total, car le plomb est à plus de 95 % érythrocytaire",
   "sérum, après centrifugation",
   "plasma hépariné uniquement",
   "urine de 24 heures exclusivement",
   "n'importe quelle matrice, le résultat étant identique"], 0,
  "Doser le plomb sur sérum donnerait une valeur aberrante et faussement rassurante. Le cadmium suit la "
  "même logique ; en revanche Cu et Se se dosent sur sérum."),

 ("Le standard interne en ICP-MS doit être :",
  ["absent de l'échantillon, de masse et d'énergie d'ionisation proches de l'analyte",
   "identique à l'analyte, ajouté à forte concentration",
   "un élément majeur de la matrice biologique",
   "ajouté uniquement aux étalons, pas aux échantillons",
   "toujours le même quelle que soit la masse de l'analyte"], 0,
  "Ge, Rh et Re sont typiques : absents du vivant, monoisotopiques ou peu interférés, couvrant les "
  "différentes plages de masse. Ils sont ajoutés à TOUS les tubes, blancs compris."),

 ("Dans une minéralisation, le rôle du H₂O₂ ajouté au HNO₃ est de :",
  ["compléter l'oxydation du carbone résiduel",
   "abaisser le pH final du digestat",
   "servir de standard interne",
   "précipiter les protéines de la matrice",
   "réduire les métaux à l'état atomique"], 0,
  "Le carbone résiduel provoquerait des interférences polyatomiques carbonées (ArC⁺ sur ⁵²Cr) et des "
  "dépôts sur les cônes. HNO₃ est l'oxydant principal, H₂O₂ finit le travail."),

 ("La limite de quantification (LOQ) se calcule par :",
  ["10 × s(blanc) / pente", "3,3 × s(blanc) / pente", "s(blanc) / pente",
   "pente / s(blanc)", "3 × moyenne(blanc)"], 0,
  "LOQ = 10σ/a et LOD = 3,3σ/a, avec σ l'écart type sur au moins 10 blancs indépendants. Critères à la "
  "LOQ : RSD ≤ 20 % et récupération 80–120 %."),

 ("Un z-score de −0,67 sur un matériau de référence certifié signifie que le résultat est :",
  ["satisfaisant, car |z| < 2", "non conforme, car négatif",
   "à la limite d'acceptabilité", "ininterprétable sans l'incertitude", "biaisé de 67 %"], 0,
  "z = (C_mesurée − C_certifiée)/σ_certifiée. Le critère universel est |z| < 2 pour un résultat "
  "satisfaisant, 2 < |z| < 3 étant douteux et |z| > 3 non conforme."),
]

BAREME_QCM = ("Barème du QCM : 20 questions à réponse unique. Réponse juste : +1 point. Réponse fausse : "
              "−0,25 point (pénalité anti-hasard). Absence de réponse : 0 point. Note plancher fixée "
              "à 0. Note du QCM ramenée sur 20. Durée conseillée : 30 minutes. Calculatrice simple "
              "tolérée, documents non autorisés.")

BAREME_TD = [
 ("Partie A — Questions de synthèse", "8 questions × 2,5 points", "20 points",
  "Exactitude scientifique 50 % · structure et argumentation 30 % · vocabulaire normalisé et unités SI "
  "20 %."),
 ("Partie B — Exercices de calcul", "8 exercices × 5 points", "40 points",
  "Formule littérale 1,5 pt · application numérique avec unités 2 pt · chiffres significatifs 0,5 pt · "
  "interprétation critique 1 pt. Toute valeur sans unité est sanctionnée de 0,5 pt."),
 ("Partie C — QCM", "20 questions × 1 point (−0,25 si faux)", "20 points",
  "Correction automatisée ; discussion collective des distracteurs en séance."),
 ("Total", "—", "80 points ramenés à 20", "Note de TD comptant pour 20 % de la note du module."),
]

# =============================================================================
# TP — 2 seances pour 5 binomes
# =============================================================================
TP = [
 {
  "num": 1,
  "titre": "Dosage du zinc sérique par absorption atomique de flamme : étalonnage externe et ajouts dosés",
  "duree": "2 h 30",
  "objectifs": [
    "Mettre en œuvre un spectromètre d'absorption atomique de flamme : allumage, optimisation, "
    "extinction en sécurité.",
    "Construire une droite d'étalonnage externe et en extraire la pente, le R², la LOD et la LOQ.",
    "Appliquer la méthode des ajouts dosés et mettre en évidence un effet de matrice.",
    "Comparer les deux approches et exprimer le résultat avec son incertitude élargie.",
  ],
  "materiel_commun": [
    ("Spectromètre d'absorption atomique de flamme", "1 pour 2 à 3 binômes, en rotation"),
    ("Lampe à cathode creuse zinc (213,9 nm)", "1 par appareil"),
    ("Alimentation air comprimé et bouteille d'acétylène", "1 réseau commun"),
    ("Micropipettes P100, P1000, P5000 étalonnées", "1 jeu par binôme"),
    ("Fioles jaugées 25 mL et 50 mL en polypropylène, classe A", "8 par binôme"),
    ("Béchers 50 mL en PTFE ou PP décontaminés", "6 par binôme"),
    ("Tubes 15 mL sans métaux (metal-free)", "15 par binôme"),
    ("Portoirs, entonnoirs plastique, pissettes", "1 jeu par binôme"),
    ("Papier absorbant non pelucheux", "commun"),
  ],
  "reactifs": [
    ("Solution mère de Zn à 1 000 mg/L (étalon certifié en HNO₃ 2 %)", "2 mL par binôme", "1 ampoule"),
    ("HNO₃ 65 % qualité analyse de traces", "20 mL par binôme", "150 mL sous hotte"),
    ("Eau ultrapure type I (18,2 MΩ·cm)", "500 mL par binôme", "3 L"),
    ("Sérum de contrôle lyophilisé à teneur connue (type Seronorm™ niveau 1)", "1 flacon par binôme",
     "5 flacons"),
    ("Sérum « patient » codé P1 à P5 (surcharge en zinc variable)", "3 mL par binôme", "5 flacons codés"),
    ("Solution de rinçage HNO₃ 1 %", "200 mL par binôme", "1,5 L"),
  ],
  "securite": [
    "L'ACÉTYLÈNE est un gaz extrêmement inflammable. La pression de sortie ne doit JAMAIS dépasser "
    "1 bar : au-delà, l'acétylène peut se décomposer de façon explosive. Ne jamais utiliser de "
    "raccords en cuivre pur (formation d'acétylure explosif).",
    "Séquence d'allumage impérative : air D'ABORD, puis acétylène. Séquence d'extinction inverse : "
    "acétylène D'ABORD, puis air. Toute inversion provoque un retour de flamme.",
    "Vérifier avant chaque allumage que le piège à liquide est rempli et que l'évacuation à l'égout "
    "n'est pas obstruée : une obstruction peut provoquer une explosion de la chambre de nébulisation.",
    "HNO₃ 65 % est corrosif et oxydant : manipulation sous hotte, gants nitrile, lunettes, blouse. "
    "Toujours verser l'acide dans l'eau, jamais l'inverse.",
    "La hotte d'extraction au-dessus du brûleur doit être en fonctionnement pendant toute la séance.",
    "Ne jamais regarder directement la flamme sans protection : le rayonnement UV est intense.",
  ],
  "protocole": [
    ("Étape 1 — Décontamination du matériel et préparation (25 min)",
     ["Rincer trois fois à l'eau ultrapure toute la verrerie plastique, puis la remplir de HNO₃ 10 % "
      "et laisser tremper 15 min.",
      "Rincer à nouveau cinq fois à l'eau ultrapure ; ne jamais essuyer l'intérieur.",
      "Préparer 500 mL de solution de dilution HNO₃ 1 % dans une fiole en polypropylène.",
      "Reconstituer le sérum de contrôle selon la notice du fabricant, avec exactement le volume "
      "d'eau ultrapure prescrit ; homogénéiser 30 min par retournements lents sans agitation "
      "vigoureuse (risque de mousse et d'hémolyse)."]),
    ("Étape 2 — Mise en route et optimisation de l'appareil (30 min)",
     ["Installer la lampe zinc, régler le courant à 5 mA et laisser stabiliser 20 min.",
      "Sélectionner λ = 213,9 nm et une fente de 1,0 nm.",
      "Optimiser l'alignement de la lampe pour maximiser l'énergie transmise.",
      "Ouvrir l'air puis l'acétylène, allumer la flamme, régler un mélange légèrement oxydant "
      "(flamme bleue).",
      "Aspirer le blanc HNO₃ 1 % et réaliser l'autozéro.",
      "Aspirer l'étalon à 2,0 mg/L et optimiser la hauteur du brûleur et le débit de nébulisation "
      "jusqu'à maximiser l'absorbance ; refaire l'autozéro."]),
    ("Étape 3 — Gamme d'étalonnage externe (30 min)",
     ["À partir de la solution mère à 1 000 mg/L, préparer une solution fille à 10,0 mg/L dans une "
      "fiole de 50 mL (prélever 500 µL, compléter avec HNO₃ 1 %).",
      "Préparer six étalons dans des fioles de 25 mL : 0 ; 0,20 ; 0,50 ; 1,00 ; 1,50 et 2,00 mg/L.",
      "Mesurer chaque étalon en triplicat, du plus dilué au plus concentré, avec rinçage à HNO₃ 1 % "
      "entre chaque.",
      "Tracer la droite, calculer la pente, l'ordonnée à l'origine, le R² et l'écart type résiduel.",
      "Mesurer dix fois le blanc pour estimer s(blanc), puis calculer la LOD et la LOQ."]),
    ("Étape 4 — Dosage du sérum et ajouts dosés (40 min)",
     ["Diluer le sérum patient au 1/5 dans HNO₃ 1 % (1,00 mL de sérum complété à 5,00 mL).",
      "Mesurer en triplicat et calculer la concentration par étalonnage externe.",
      "Préparer quatre aliquotes de 4,0 mL du sérum dilué et y ajouter respectivement 0 ; 40 ; 80 et "
      "120 µL de la solution fille à 10 mg/L ; compléter chaque tube à 4,5 mL avec HNO₃ 1 %.",
      "Mesurer les quatre solutions en triplicat.",
      "Tracer la droite des ajouts, extrapoler à l'axe des abscisses et calculer la concentration.",
      "Comparer les deux résultats et calculer l'écart relatif."]),
    ("Étape 5 — Contrôle qualité et arrêt (15 min)",
     ["Mesurer le sérum de contrôle certifié en triplicat et calculer la récupération ainsi que le "
      "z-score.",
      "Repasser l'étalon à 1,00 mg/L pour évaluer la dérive de la série.",
      "Éteindre l'acétylène PUIS l'air ; aspirer de l'eau ultrapure pendant 5 min avant extinction "
      "pour rincer le nébuliseur.",
      "Fermer les bouteilles, purger les détendeurs, consigner les observations au cahier de "
      "laboratoire."]),
  ],
  "resultats": [
    "Droite d'étalonnage externe avec équation, R², écart type résiduel, LOD et LOQ.",
    "Droite des ajouts dosés avec extrapolation graphique et concentration déduite.",
    "Tableau comparatif : concentration par étalonnage externe et par ajouts dosés, écart relatif.",
    "Résultat final en mg/L et en µmol/L, assorti de l'incertitude élargie (k = 2).",
    "Récupération et z-score sur le matériau de référence certifié.",
  ],
  "questions": [
    "Les deux méthodes donnent-elles le même résultat ? Un écart supérieur à 10 % démontre quoi ?",
    "Pourquoi la solution de dilution doit-elle contenir 1 % de HNO₃ et non de l'eau pure ?",
    "Justifiez l'ordre d'allumage air-puis-acétylène par un raisonnement physique.",
    "Votre résultat sur le sérum patient est-il compatible avec les valeurs de référence "
    "(11–18 µmol/L) ? Si non, citez deux causes pré-analytiques possibles.",
    "Quelle serait la conséquence d'une hémolyse du prélèvement sur le dosage du zinc ? Et sur celui "
    "du plomb ?",
    "Comment vérifieriez-vous expérimentalement l'absence de contamination par les tubes utilisés ?",
  ],
  "organisation": ("Les spectromètres SAA étant peu nombreux, les 5 binômes tournent par créneaux de "
                   "35 min sur 2 appareils (étapes 2 à 5). Pendant l'attente, chaque binôme réalise "
                   "l'étape 1 de décontamination, prépare ses dilutions et exploite ses données sur "
                   "tableur. Chaque binôme reçoit un sérum patient codé différent (P1 à P5), "
                   "volontairement surchargé à des niveaux distincts, ce qui interdit la copie et "
                   "permet une mise en commun finale comparant les cinq droites d'étalonnage — "
                   "excellente illustration de la reproductibilité inter-opérateurs."),
 },

 {
  "num": 2,
  "titre": "Plombémie par absorption atomique électrothermique : programme thermique, modificateur et validation",
  "duree": "2 h 30",
  "objectifs": [
    "Établir expérimentalement une courbe de pyrolyse et déterminer la température optimale.",
    "Évaluer l'apport d'un modificateur de matrice Pd/Mg(NO₃)₂ sur un sang total dilué.",
    "Doser le plomb dans un sang de contrôle et valider la méthode (LOD, répétabilité, justesse).",
    "Interpréter un résultat de plombémie au regard du seuil d'intervention pédiatrique.",
  ],
  "materiel_commun": [
    ("Spectromètre SAA à four graphite avec correcteur Zeeman", "1 commun, piloté en rotation"),
    ("Lampe à cathode creuse plomb (283,3 nm)", "1"),
    ("Tubes de graphite pyrolytique avec plateforme de L'vov", "2 pour la séance"),
    ("Passeur automatique d'échantillons et coupelles", "1 jeu commun"),
    ("Bouteille d'argon qualité 5.0 avec détendeur", "1 réseau"),
    ("Micropipettes P10, P100, P1000", "1 jeu par binôme"),
    ("Tubes 2 mL et 15 mL sans métaux", "20 par binôme"),
    ("Vortex, portoirs, glace", "par binôme"),
  ],
  "reactifs": [
    ("Solution mère de Pb à 1 000 mg/L (étalon certifié)", "1 mL par binôme", "1 ampoule"),
    ("Modificateur Pd(NO₃)₂ 1 g/L + Mg(NO₃)₂ 0,6 g/L", "2 mL par binôme", "15 mL"),
    ("Diluant Triton X-100 0,1 % + HNO₃ 0,2 %", "50 mL par binôme", "400 mL"),
    ("Sang de contrôle certifié niveau 1 (≈ 100 µg/L) et niveau 2 (≈ 400 µg/L)", "1 flacon de chaque "
     "par binôme", "5 + 5 flacons"),
    ("Sang « patient » codé S1 à S5", "1 mL par binôme", "5 flacons codés"),
    ("HNO₃ 65 % qualité traces", "10 mL par binôme", "80 mL"),
    ("Eau ultrapure type I", "500 mL par binôme", "3 L"),
  ],
  "securite": [
    "Les échantillons de sang, même de contrôle, sont traités selon les précautions standard : gants, "
    "blouse, lunettes ; aucun pipetage à la bouche ; déchets en conteneur DASRI.",
    "Le plomb et ses sels sont toxiques pour la reproduction (catégorie 1A) : manipulation sous hotte, "
    "double gantage pour les solutions concentrées, aucun rejet à l'évier.",
    "Le nitrate de palladium est nocif et sensibilisant : port de gants nitrile obligatoire.",
    "Le four graphite atteint 2 700 °C : ne jamais ouvrir le compartiment avant la fin du cycle de "
    "refroidissement ; la circulation d'eau de refroidissement doit être vérifiée avant tout "
    "démarrage.",
    "L'argon est un gaz asphyxiant en espace confiné : vérifier la ventilation de la salle.",
  ],
  "protocole": [
    ("Étape 1 — Préparation des solutions et des échantillons (30 min)",
     ["Préparer une solution intermédiaire de Pb à 1,00 mg/L par dilutions en cascade dans HNO₃ 0,2 %.",
      "Préparer les étalons aqueux à 0 ; 10 ; 25 ; 50 et 100 µg/L dans le diluant Triton/HNO₃.",
      "Diluer les sangs au 1/10 dans le diluant Triton X-100 0,1 % + HNO₃ 0,2 % (100 µL de sang "
      "complété à 1,00 mL) ; vortexer 15 s. Le Triton lyse les érythrocytes et libère le plomb "
      "intracellulaire.",
      "Charger les coupelles du passeur et programmer l'injection de 20 µL d'échantillon plus 5 µL de "
      "modificateur."]),
    ("Étape 2 — Courbe de pyrolyse (35 min)",
     ["Fixer la température d'atomisation à 2 100 °C.",
      "Mesurer l'absorbance de l'étalon à 50 µg/L pour des températures de pyrolyse de 300, 500, 700, "
      "900, 1 100 et 1 300 °C, SANS modificateur, en duplicat.",
      "Répéter la série AVEC le modificateur Pd/Mg.",
      "Tracer les deux courbes A = f(T_pyrolyse) sur le même graphe.",
      "Déterminer pour chaque condition la température maximale du plateau et quantifier le gain "
      "apporté par le modificateur."]),
    ("Étape 3 — Courbe d'atomisation et programme final (20 min)",
     ["Fixer la pyrolyse à la température optimale déterminée à l'étape 2.",
      "Mesurer l'absorbance pour des températures d'atomisation de 1 600, 1 800, 2 000, 2 200 et "
      "2 400 °C.",
      "Retenir la température la plus basse du plateau, afin de préserver la durée de vie du tube.",
      "Consigner le programme thermique complet retenu dans le cahier de laboratoire."]),
    ("Étape 4 — Étalonnage et dosage (40 min)",
     ["Passer la gamme d'étalonnage complète en triplicat avec le programme optimisé.",
      "Vérifier la linéarité (R² ≥ 0,995) et calculer la LOD à partir de dix mesures du blanc.",
      "Doser en triplicat le sang de contrôle niveau 1, le sang de contrôle niveau 2 et le sang "
      "patient codé.",
      "Intercaler un étalon de contrôle à 50 µg/L tous les six passages pour surveiller la dérive.",
      "Relever l'absorbance en AIRE de pic et non en hauteur, plus robuste vis-à-vis des variations "
      "de cinétique d'atomisation."]),
    ("Étape 5 — Validation et exploitation (25 min)",
     ["Calculer la récupération et le z-score sur les deux niveaux de sang certifié.",
      "Calculer le coefficient de variation sur les triplicats à chaque niveau.",
      "Estimer l'incertitude élargie par combinaison quadratique des composantes (étalonnage, "
      "répétabilité, justesse, dilution).",
      "Rédiger le résultat du sang patient sous la forme normalisée : valeur ± U (k = 2), méthode, "
      "référence normative.",
      "Conclure sur la conformité vis-à-vis du seuil d'intervention pédiatrique de 50 µg/L."]),
  ],
  "resultats": [
    "Graphe superposé des deux courbes de pyrolyse, avec et sans modificateur, et gain quantifié.",
    "Courbe d'atomisation et programme thermique final justifié étape par étape.",
    "Droite d'étalonnage, R², LOD et LOQ.",
    "Tableau de validation : récupération et z-score aux deux niveaux, CV des triplicats, dérive.",
    "Résultat final du sang patient : valeur ± incertitude élargie, avec conclusion sur la conformité.",
  ],
  "questions": [
    "De combien de degrés le modificateur Pd/Mg déplace-t-il le plateau de pyrolyse ? Quel bénéfice "
    "analytique concret cela apporte-t-il ?",
    "Pourquoi mesure-t-on l'aire du pic plutôt que sa hauteur en ETAAS ?",
    "Pourquoi le flux d'argon est-il interrompu pendant l'atomisation, et rétabli au nettoyage ?",
    "Le correcteur Zeeman corrigerait-il une interférence due à la formation d'un chlorure de plomb "
    "volatil ? Argumentez.",
    "Votre résultat encadre-t-il le seuil de 50 µg/L compte tenu de l'incertitude ? Quelle conduite "
    "à tenir proposez-vous ?",
    "Comparez la répétabilité obtenue à celle attendue en FAAS. Expliquez la différence par au moins "
    "deux causes physiques.",
  ],
  "organisation": ("L'appareil ETAAS étant unique et chaque cycle durant environ trois minutes, la "
                   "séance est organisée en mode « laboratoire collaboratif ». Les 5 binômes se "
                   "répartissent les points expérimentaux : les binômes 1 et 2 réalisent la courbe de "
                   "pyrolyse sans modificateur, les binômes 3 et 4 la même courbe avec modificateur, "
                   "le binôme 5 la courbe d'atomisation. Les données sont mises en commun sur un "
                   "tableur projeté et chaque binôme exploite l'ensemble. Pour l'étape 4, chaque "
                   "binôme dispose de son sang patient codé (S1 à S5) et suit personnellement son "
                   "passage sur le passeur automatique. La dernière demi-heure est consacrée à "
                   "l'exploitation collective et à la discussion des critères de validation."),
 },
]

GRILLE_TP = [
 ("Préparation et connaissance du protocole (interrogation orale d'entrée)", "3 points"),
 ("Respect des consignes de sécurité spécifiques (gaz, acides, sang)", "3 points"),
 ("Maîtrise gestuelle : pipetage de précision, décontamination, dilutions", "3 points"),
 ("Cahier de laboratoire : traçabilité, lots, numéros de série, notation en temps réel", "2 points"),
 ("Qualité des données brutes : R², CV des triplicats, dérive maîtrisée", "4 points"),
 ("Traitement des données : calculs, unités, chiffres significatifs, incertitude", "3 points"),
 ("Compte rendu : structure IMRaD, figures légendées, discussion critique", "2 points"),
 ("Total", "20 points"),
]

# =============================================================================
# BIBLIOGRAPHIE — APA 7
# =============================================================================
BIBLIO = [
 "Beauchemin, D. (2010). Inductively coupled plasma mass spectrometry. Analytical Chemistry, 82(12), "
 "4786-4810. https://doi.org/10.1021/ac101187p",

 "Butcher, D. J. (2013). Advances in electrothermal atomic absorption spectrometry: Instrumentation, "
 "methods, and applications. Applied Spectroscopy Reviews, 48(4), 261-328. "
 "https://doi.org/10.1080/05704928.2012.717556",

 "Harris, D. C., & Lucy, C. A. (2020). Quantitative chemical analysis (10ᵉ éd.). W. H. Freeman.",

 "Ingle, J. D., & Crouch, S. R. (1988). Spectrochemical analysis. Prentice Hall.",

 "International Council for Harmonisation. (2023). ICH Q2(R2): Validation of analytical procedures. ICH.",

 "Organisation internationale de normalisation. (2017). ISO/IEC 17025:2017 — Exigences générales "
 "concernant la compétence des laboratoires d'étalonnages et d'essais. ISO.",

 "Organisation internationale de normalisation. (2016). NF EN ISO 17294-2 — Qualité de l'eau : "
 "application de la spectrométrie de masse avec plasma à couplage inductif (ICP-MS). ISO.",

 "Skoog, D. A., Holler, F. J., & Crouch, S. R. (2018). Principles of instrumental analysis (7ᵉ éd.). "
 "Cengage Learning.",

 "Taylor, A., Branch, S., Halls, D. J., Owen, L. M. W., & White, M. (2019). Atomic spectrometry update: "
 "Clinical and biological materials, foods and beverages. Journal of Analytical Atomic Spectrometry, "
 "34(3), 426-459. https://doi.org/10.1039/C9JA90005E",

 "Thomas, R. (2013). Practical guide to ICP-MS: A tutorial for beginners (3ᵉ éd.). CRC Press. "
 "https://doi.org/10.1201/b14923",

 "Voet, D., Voet, J. G., & Pratt, C. W. (2016). Fundamentals of biochemistry: Life at the molecular "
 "level (5ᵉ éd.). John Wiley & Sons.",

 "Welz, B., & Sperling, M. (1999). Atomic absorption spectrometry (3ᵉ éd.). Wiley-VCH. "
 "https://doi.org/10.1002/9783527611690",

 "Wilson, K., & Walker, J. (Éds.). (2018). Principles and techniques of biochemistry and molecular "
 "biology (8ᵉ éd.). Cambridge University Press.",

 "World Health Organization. (2021). WHO guideline for clinical management of exposure to lead. WHO.",
]

GLOSSAIRE = [
 ("Ajouts dosés", "Méthode d'étalonnage dans laquelle des quantités connues d'analyte sont ajoutées à "
  "l'échantillon lui-même, afin de compenser un effet de matrice multiplicatif."),
 ("Atomiseur", "Dispositif convertissant l'échantillon en atomes libres à l'état gazeux : flamme, four "
  "graphite ou plasma."),
 ("Cellule CRC", "Cellule de collision/réaction placée avant le quadripôle d'un ICP-MS, éliminant les "
  "interférences polyatomiques par collisions avec He ou réaction avec H₂, NH₃ ou O₂."),
 ("Correcteur de fond", "Dispositif mesurant et soustrayant l'absorption non spécifique : lampe "
  "deutérium, effet Zeeman ou Smith-Hieftje."),
 ("EDL", "Lampe à décharge sans électrode, quatre à dix fois plus intense qu'une HCL, réservée aux "
  "éléments volatils (As, Se, Sb, Hg)."),
 ("ETAAS", "Absorption atomique électrothermique, dite four graphite : atomisation d'un microvolume "
  "dans un tube chauffé jusqu'à 2 700 °C."),
 ("FAAS", "Absorption atomique de flamme : atomisation continue dans une flamme air-acétylène "
  "à 2 300 °C."),
 ("HCL", "Lampe à cathode creuse : source de raies spécifique de l'élément à doser."),
 ("Interférence polyatomique", "Ion moléculaire de même masse nominale que l'analyte, formé dans le "
  "plasma (ArO⁺ sur ⁵⁶Fe, ArCl⁺ sur ⁷⁵As)."),
 ("KED", "Discrimination par énergie cinétique : filtrage des ions polyatomiques ralentis par les "
  "collisions dans la cellule."),
 ("LOD / LOQ", "Limites de détection (3,3σ/pente) et de quantification (10σ/pente)."),
 ("Modificateur de matrice", "Réactif rendant l'analyte plus réfractaire ou la matrice plus volatile, "
  "afin d'autoriser une pyrolyse plus poussée (Pd/Mg(NO₃)₂)."),
 ("NAZ", "Zone analytique normale du plasma, vers 6 000–6 500 K, où l'émission est observée."),
 ("Raie de résonance", "Transition entre l'état fondamental et le premier état excité ; la plus "
  "intense et la plus utilisée en analyse."),
 ("Standard interne", "Élément absent de l'échantillon, ajouté à concentration constante partout, "
  "servant à corriger les dérives instrumentales."),
 ("z-score", "Écart normalisé à une valeur certifiée : z = (C_mesurée − C_certifiée)/σ ; satisfaisant "
  "si |z| < 2."),
]
