#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 5 — TECHNIQUES DE CHROMATOGRAPHIE  (L3 Techniques de laboratoire)
 Script 0/5 : REFERENTIEL DE CONTENU (source unique de verite)
-----------------------------------------------------------------------------
 Ce module ne produit aucun fichier : il expose les structures de donnees
 (cours, TD, TP, QCM, bibliographie) consommees par :
      figures_module5_chroma.py — 12 planches scientifiques
      docx_module5_chroma.py    — polycopie Cours + TD + TP
      pptx_module5_chroma.py    — diaporama de projection 16:9
      html_module5_chroma.py    — version web interactive autonome
      audit_module5_chroma.py   — audit technique + audit oral transcrit
-----------------------------------------------------------------------------
 Charte du module : en-tete vert sombre #0d4f3c, Calibri, interligne 1,15,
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
    "module": "MODULE 5 — TECHNIQUES DE CHROMATOGRAPHIE",
    "volume": "Volume horaire : 20 h (8 h CM · 6 h TD · 6 h TP) — 2 crédits ECTS",
    "semestre": "Semestre 5 — Unité d'enseignement fondamentale UEF 3.1",
    "prerequis": ("Module 1 (Sécurité au laboratoire, métrologie, préparation des solutions et "
                  "dilutions) ; Module 2 (Centrifugation et fractionnement cellulaire) ; notions "
                  "de chimie des solutions, d'équilibres de partage, de structure des protéines, "
                  "des acides nucléiques et des métabolites. La maîtrise du calcul de dilution et "
                  "de la régression linéaire est indispensable."),
    "objectifs": [
        "Énoncer le principe général d'une séparation chromatographique et identifier, pour un "
        "système donné, la phase stationnaire, la phase mobile et le mécanisme de rétention mis en jeu.",
        "Calculer et interpréter les grandeurs fondamentales de la chromatographie : temps mort t₀, "
        "facteur de rétention k', sélectivité α, efficacité N, hauteur équivalente à un plateau "
        "théorique H et résolution Rs.",
        "Exploiter l'équation de van Deemter H = A + B/u + C·u pour justifier le choix d'un débit, "
        "d'une granulométrie de phase stationnaire et le passage HPLC → UHPLC.",
        "Mettre en œuvre une chromatographie sur couche mince : dépôt, développement, révélation, "
        "calcul et interprétation du rapport frontal Rf.",
        "Décrire l'architecture complète d'une chaîne HPLC/UHPLC et diagnostiquer une anomalie "
        "chromatographique (traînée, dédoublement, dérive de ligne de base, perte de rétention).",
        "Choisir un mode chromatographique (phase inverse, HILIC, échange d'ions, exclusion "
        "stérique, affinité, chirale) et un détecteur (UV-Vis, DAD, fluorescence, RID, ELSD, MS) "
        "adaptés à la nature de l'analyte et à la matrice.",
        "Exploiter une chromatographie d'exclusion stérique : droite d'étalonnage log M = f(Ve), "
        "calcul de Mn, Mw et de l'indice de polydispersité, détection des agrégats protéiques.",
        "Concevoir une purification par chromatographie d'affinité (IMAC His-Tag, GST, MBP, FLAG, "
        "immunoaffinité) et en calculer le rendement et le facteur de purification.",
        "Décrire une analyse par chromatographie en phase gazeuse : choix de la colonne capillaire, "
        "mode d'injection, dérivatisation, détecteur FID/ECD/MS, et exploiter un indice de rétention.",
        "Expliquer le fonctionnement d'un couplage LC-MS/MS à triple quadripôle et construire une "
        "transition MRM quantifiante et une transition qualifiante.",
        "Valider une méthode chromatographique selon les critères ICH Q2(R1) : spécificité, "
        "linéarité, justesse, fidélité, LD, LQ, robustesse et stabilité.",
        "Construire un arbre décisionnel complet reliant la nature de l'analyte à la technique "
        "séparative et au détecteur, et argumenter ce choix de manière critique.",
    ],
    "competences": [
        "C1 — Mettre en œuvre une chaîne séparative (CCM, HPLC, GC) et en vérifier la conformité "
        "métrologique (conformité système : N, Rs, facteur de traînée, répétabilité).",
        "C2 — Traiter des données chromatographiques quantitatives (intégration, étalonnage externe "
        "et interne, LD/LQ, incertitude, rendement de purification).",
        "C3 — Documenter une méthode analytique selon les bonnes pratiques de laboratoire (BPL) et "
        "les exigences de validation ICH Q2(R1), avec traçabilité complète.",
        "C4 — Argumenter le choix d'une technique séparative et d'un mode de détection, et en "
        "discuter les limites de manière critique.",
    ],
    "evaluation": ("Contrôle continu CC1 (1 h 30, chapitres 1 à 5) 20 % · Comptes rendus de TP 30 % · "
                   "Examen final écrit (1 h 30, tous chapitres) 50 %."),
}

# =============================================================================
# PROGRESSION HORAIRE — 20 h
# =============================================================================
PROGRESSION = [
    ("Séance 1 (CM, 2 h)", "Principe général d'une séparation, grandeurs fondamentales (t₀, k', α, N, "
     "H, Rs), équation de van Deemter, classification des mécanismes", "Chap. 1"),
    ("Séance 2 (CM, 2 h)", "Chromatographie sur couche mince : phases, dépôt, migration, Rf, "
     "révélation, HPTLC — puis architecture d'une chaîne HPLC/UHPLC", "Chap. 2 et 3"),
    ("Séance 3 (CM, 2 h)", "Modes HPLC (RP, HILIC, IEC, SEC, affinité, chiral), détecteurs "
     "(UV-Vis, DAD, fluorescence, RID, ELSD, MS), exclusion stérique", "Chap. 4 et 5"),
    ("Séance 4 (CM, 2 h)", "Chromatographie d'affinité, CPG, couplage LC-MS/MS, validation "
     "ICH Q2(R1) et arbre décisionnel", "Chap. 6 à 9"),
    ("TD 1 (2 h)", "Grandeurs fondamentales, van Deemter, résolution : questions de synthèse et "
     "exercices de calcul 1 à 4", "Chap. 1 à 3"),
    ("TD 2 (2 h)", "CCM, HPLC quantitative, SEC et affinité : exercices de calcul 5 à 8", "Chap. 2 à 6"),
    ("TD 3 (2 h)", "CPG, LC-MS/MS, validation ICH, QCM commenté et arbre décisionnel", "Chap. 7 à 9"),
    ("TP 1 (3 h)", "Chromatographie sur couche mince : séparation et identification d'un mélange "
     "d'acides aminés et de colorants, calcul des Rf", "TP 1"),
    ("TP 2 (3 h)", "HPLC en phase inverse : conformité système, van Deemter expérimental, "
     "étalonnage et dosage de la caféine dans une boisson", "TP 2"),
    ("TP 3 (3 h)", "Purification d'une protéine His-Tag par IMAC Ni-NTA et contrôle de pureté par "
     "chromatographie d'exclusion stérique", "TP 3"),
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
(1, "Définitions, principes généraux, grandeurs fondamentales et appareillages", [
 ("h3", "1.1 Définition et positionnement de la chromatographie"),
 ("p", "La chromatographie désigne l'ensemble des méthodes physico-chimiques de séparation fondées "
       "sur la distribution différentielle des constituants d'un mélange entre deux phases non "
       "miscibles : une phase stationnaire, fixe, et une phase mobile, qui percole à travers ou le "
       "long de la première. Chaque soluté est entraîné par la phase mobile à une vitesse d'autant "
       "plus faible qu'il interagit fortement avec la phase stationnaire. C'est cette différence de "
       "vitesse de migration, et elle seule, qui produit la séparation."),
 ("p", "Le terme a été introduit en 1903 par le botaniste russe Mikhaïl Tswett, qui sépara les "
       "pigments d'une feuille verte sur une colonne de carbonate de calcium éluée à l'éther de "
       "pétrole : d'où le nom, du grec khrôma (couleur) et graphein (écrire). En un siècle, la "
       "chromatographie est devenue la première technique séparative du laboratoire d'analyse : elle "
       "traite aujourd'hui aussi bien un métabolite de 100 g·mol⁻¹ qu'un anticorps monoclonal de "
       "150 000 g·mol⁻¹."),
 ("p", "Contrairement à la spectrophotométrie, qui mesure une propriété globale de l'échantillon et "
       "ne sépare rien, la chromatographie résout le mélange en constituants individuels avant "
       "détection. C'est cette complémentarité qui fonde tous les couplages modernes : HPLC-DAD, "
       "HPLC-fluorescence, GC-MS, LC-MS/MS. On dit que la chromatographie apporte la sélectivité "
       "séparative et le détecteur la sélectivité spectrale ou massique."),
 ("cle", "Une chromatographie est entièrement définie par le triplet {phase stationnaire ; phase "
         "mobile ; mécanisme de rétention}. Toute question posée en examen — « quelle technique "
         "choisir ? » — se ramène à identifier ces trois éléments à partir de la nature de "
         "l'analyte : masse molaire, polarité, charge, volatilité, présence d'une étiquette "
         "d'affinité."),
 ("h3", "1.2 Classification des techniques chromatographiques"),
 ("p", "Trois critères de classification coexistent et ne doivent pas être confondus : la nature "
       "physique de la phase mobile, la géométrie du support, et le mécanisme physico-chimique de "
       "rétention. C'est ce dernier critère qui est le plus opérationnel car il détermine le choix "
       "de la colonne."),
 ("tab", ("Tableau 1.1 — Classification par mécanisme de rétention",
   ["Mécanisme", "Base physico-chimique", "Phase stationnaire typique", "Application biochimique"],
   [["Partage (LLC, GLC)", "Solubilité différentielle entre deux liquides", "Liquide greffé sur silice "
     "ou polysiloxane", "Métabolites, acides gras, stéroïdes"],
    ["Adsorption (LSC)", "Interactions de surface (van der Waals, H)", "Silice nue, alumine",
     "Lipides, pigments, CCM préparative"],
    ["Phase inverse (RP)", "Effet hydrophobe : rétention des apolaires", "Silice greffée C18, C8, phényl",
     "Peptides, médicaments, caféine, vitamines"],
    ["Échange d'ions (IEC)", "Attraction électrostatique réversible", "Résine sulfonate (SCX) ou "
     "ammonium quaternaire (SAX)", "Protéines, nucléotides, acides aminés"],
    ["Exclusion stérique (SEC)", "Tamisage moléculaire par volume hydrodynamique", "Gel poreux "
     "dextran, agarose, silice diol", "Masse molaire, agrégats, dessalage"],
    ["Affinité", "Reconnaissance biospécifique", "Ligand immobilisé : Ni-NTA, protéine A, anticorps",
     "Purification de protéines recombinantes"],
    ["Chirale", "Formation de complexes diastéréoisomères", "Cyclodextrine, polysaccharide greffé, "
     "protéine (AGP)", "Énantiomères de médicaments"],
    ["HILIC", "Partage dans une couche d'eau adsorbée", "Silice nue, amide, zwitterionique",
     "Sucres, nucléosides, métabolites très polaires"]])),
 ("puces", [
   "Par la phase mobile : chromatographie en phase liquide (LC, dont HPLC et UHPLC), en phase "
   "gazeuse (GC ou CPG), en phase supercritique (SFC, CO₂ supercritique).",
   "Par la géométrie : planaire (CCM/TLC, chromatographie sur papier) ou sur colonne (remplie ou "
   "capillaire).",
   "Par le régime : analytique (quelques microgrammes injectés, objectif : quantifier) ou préparative "
   "(du milligramme au kilogramme, objectif : isoler et récupérer).",
 ]),
 ("fig", "fig01_principe_chromatographie"),
 ("h3", "1.3 Le chromatogramme et les grandeurs de rétention"),
 ("p", "Le chromatogramme est le tracé du signal du détecteur en fonction du temps. Il fournit trois "
       "informations distinctes qu'il ne faut jamais confondre : la position du pic (temps de "
       "rétention tR) renseigne sur l'identité du soluté ; sa surface renseigne sur la quantité ; sa "
       "largeur renseigne sur la qualité de la colonne."),
 ("p", "Le temps mort t₀ (ou tM) est le temps mis par une espèce totalement non retenue pour "
       "traverser le système : il correspond au volume mort V₀ = t₀ × F, où F est le débit. On le "
       "mesure en injectant de l'uracile en phase inverse, du nitrate de sodium en échange d'ion ou "
       "du méthane en CPG. Le temps de rétention réduit tR' = tR − t₀ mesure le temps effectivement "
       "passé par le soluté dans la phase stationnaire."),
 ("eq", "t'_R = t_R − t₀        V_R = t_R × F        V'_R = (t_R − t₀) × F"),
 ("h3", "1.4 Facteur de rétention k' : la grandeur maîtresse"),
 ("p", "Le facteur de rétention (autrefois « facteur de capacité ») est le rapport de la quantité de "
       "soluté présente dans la phase stationnaire à celle présente dans la phase mobile à "
       "l'équilibre. Il s'exprime directement à partir des temps mesurés sur le chromatogramme, ce "
       "qui en fait la grandeur la plus robuste : contrairement à tR, il est indépendant du débit et "
       "de la longueur de la colonne."),
 ("eq", "k' = (t_R − t₀) / t₀ = t'_R / t₀     et aussi     k' = K × (V_S/V_M) = K × β⁻¹"),
 ("p", "où K est la constante de distribution thermodynamique du soluté entre les deux phases, V_S "
       "et V_M les volumes de phase stationnaire et mobile, et β = V_M/V_S le rapport de phase. Cette "
       "double écriture est essentielle : elle relie une grandeur mesurée (k') à une grandeur "
       "thermodynamique (K) et à une caractéristique géométrique de la colonne (β)."),
 ("tab", ("Tableau 1.2 — Interprétation opérationnelle du facteur de rétention",
   ["Valeur de k'", "Position du pic", "Diagnostic", "Conduite à tenir"],
   [["k' < 1", "pic très proche du front", "rétention insuffisante, coélution probable avec la "
     "matrice", "diminuer la force éluante (moins d'ACN en RP)"],
    ["1 ≤ k' ≤ 2", "zone acceptable basse", "séparation possible mais fragile", "vérifier Rs sur la "
     "paire critique"],
    ["2 ≤ k' ≤ 10", "domaine optimal", "bon compromis résolution / durée d'analyse", "conserver"],
    ["10 < k' ≤ 20", "pic tardif", "analyse longue, pic élargi et aplati", "augmenter la force "
     "éluante ou passer en gradient"],
    ["k' > 20", "pic très tardif", "temps d'analyse et dilution excessifs, LQ dégradée", "gradient "
     "obligatoire ou changement de colonne"]])),
 ("attention", "Un k' calculé avec un t₀ erroné est faux, quelle que soit la qualité du "
               "chromatogramme. Le temps mort doit être mesuré expérimentalement (uracile, thiourée, "
               "nitrate) et non estimé : une erreur de 10 % sur t₀ produit une erreur de plus de "
               "10 % sur k' et se propage intégralement au calcul de la résolution."),
 ("h3", "1.5 Sélectivité α : la capacité à discriminer deux solutés"),
 ("p", "La sélectivité, ou facteur de séparation, compare la rétention de deux solutés voisins. Par "
       "convention, on place au numérateur le soluté le plus retenu de sorte que α ≥ 1. Une "
       "sélectivité égale à 1 signifie que les deux solutés coéluent exactement : aucune "
       "augmentation d'efficacité ne pourra les séparer."),
 ("eq", "α = k'₂ / k'₁ = (t_R2 − t₀) / (t_R1 − t₀)     avec k'₂ > k'₁ , donc α ≥ 1"),
 ("p", "La sélectivité est une grandeur thermodynamique : elle se modifie en changeant la nature de "
       "la phase stationnaire (C18 → phényl → cyano), la nature du modificateur organique "
       "(acétonitrile → méthanol), le pH de la phase mobile ou la température. C'est le levier le "
       "plus puissant dont dispose l'analyste, car la résolution dépend de α de manière hyperbolique."),
 ("h3", "1.6 Efficacité N et hauteur de plateau H"),
 ("p", "Le modèle des plateaux théoriques, emprunté à la distillation, assimile la colonne à une "
       "succession de N étages d'équilibre. Plus N est grand, plus le pic est fin et plus la colonne "
       "est dite efficace. On calcule N à partir de la largeur du pic, de deux manières équivalentes "
       "pour un pic gaussien :"),
 ("eq", "N = 16 × (t_R / w_b)²        (w_b : largeur à la base, tangentes)\n"
        "N = 5,54 × (t_R / w_½)²      (w_½ : largeur à mi-hauteur — formule à privilégier)"),
 ("p", "La hauteur équivalente à un plateau théorique H (HEPT) rapporte l'efficacité à la longueur "
       "de la colonne. C'est la grandeur intrinsèque de qualité d'un remplissage : plus H est petit, "
       "meilleure est la colonne."),
 ("eq", "H = L / N        avec L la longueur de la colonne (généralement exprimée en mm ou en µm)"),
 ("tab", ("Tableau 1.3 — Ordres de grandeur de l'efficacité selon la technique",
   ["Technique", "Longueur typique", "Granulométrie", "N usuel", "H usuel"],
   [["CCM classique", "10 cm de migration", "10–15 µm", "500–2 000", "50–200 µm"],
    ["HPTLC", "5 cm de migration", "5–6 µm", "3 000–5 000", "10–20 µm"],
    ["HPLC 5 µm", "250 mm", "5 µm", "12 000–20 000", "12–20 µm"],
    ["HPLC 3 µm", "150 mm", "3 µm", "12 000–18 000", "8–12 µm"],
    ["Core-shell 2,6 µm", "100 mm", "2,6 µm (noyau solide)", "13 000–18 000", "5,5–7,5 µm"],
    ["UHPLC 1,7 µm", "50 mm", "1,7 µm", "9 000–14 000", "3,5–5,5 µm"],
    ["GC capillaire", "30 m", "film 0,25 µm", "90 000–150 000", "0,2–0,35 mm"]])),
 ("cle", "L'efficacité N est une grandeur cinétique : elle dépend du débit, de la granulométrie, de "
         "la viscosité et de la température. La sélectivité α est une grandeur thermodynamique : "
         "elle dépend de la chimie du système. Confondre les deux conduit à des choix inefficaces — "
         "on ne résout pas une coélution (α ≈ 1) en allongeant la colonne."),
 ("h3", "1.7 Résolution Rs : le critère de qualité de la séparation"),
 ("p", "La résolution quantifie la qualité de séparation de deux pics adjacents. Sa définition "
       "expérimentale rapporte l'écart entre les sommets à la largeur moyenne des pics :"),
 ("eq", "Rs = 2 × (t_R2 − t_R1) / (w_b1 + w_b2) = 1,18 × (t_R2 − t_R1) / (w_½1 + w_½2)"),
 ("p", "L'équation de Purnell, ou équation maîtresse de la chromatographie, factorise la résolution "
       "en trois termes indépendants : efficacité, sélectivité, rétention. Cette factorisation est "
       "l'outil de diagnostic central du chromatographiste."),
 ("eq", "Rs = (√N / 4) × ((α − 1)/α) × (k' / (1 + k'))\n"
        "     ↑ terme d'efficacité   ↑ terme de sélectivité   ↑ terme de rétention"),
 ("p", "Chaque terme se comporte différemment. Le terme d'efficacité varie en √N : quadrupler la "
       "longueur de la colonne ne double que la résolution, au prix d'une pression et d'une durée "
       "quadruplées. Le terme de sélectivité varie très rapidement au voisinage de α = 1 : passer de "
       "α = 1,02 à α = 1,10 multiplie ce terme par près de cinq. Le terme de rétention sature dès "
       "k' ≈ 5 : au-delà, augmenter k' n'apporte plus rien et ne fait qu'allonger l'analyse."),
 ("tab", ("Tableau 1.4 — Lecture de la résolution et décision analytique",
   ["Rs", "Aspect des pics", "Recouvrement des aires", "Décision"],
   [["0,5", "un seul pic bosselé", "≈ 30 %", "séparation inexistante — revoir la sélectivité"],
    ["0,8", "vallée haute", "≈ 10 %", "intégration non fiable"],
    ["1,0", "vallée à mi-hauteur", "≈ 2,3 %", "séparation qualitative seulement"],
    ["1,5", "retour à la ligne de base", "≈ 0,1 %", "séparation de référence — quantification fiable"],
    ["2,0", "pics nettement séparés", "négligeable", "confortable, marge pour le vieillissement"],
    ["> 2,5", "large intervalle vide", "nul", "surqualité : réduire le temps d'analyse"]])),
 ("retenir", "Rs = 1,5 est la valeur cible universelle : elle correspond à une séparation dite « à "
             "la ligne de base » avec moins de 0,1 % de recouvrement, ce qui rend l'intégration des "
             "aires exacte. Les pharmacopées européenne et américaine imposent Rs ≥ 1,5 sur la paire "
             "critique dans tout test de conformité du système."),
 ("h3", "1.8 L'équation de van Deemter : l'élargissement des pics"),
 ("p", "Un soluté injecté sous forme d'une bande infiniment mince en ressort sous forme d'un pic de "
       "largeur finie : la colonne disperse. Van Deemter, Zuiderweg et Klinkenberg ont modélisé en "
       "1956 cette dispersion en trois contributions additives, chacune de dépendance différente "
       "vis-à-vis de la vitesse linéaire u de la phase mobile."),
 ("eq", "H = A + B/u + C·u          (équation de van Deemter)\n"
        "A : diffusion turbulente (multivoies)  ·  B/u : diffusion longitudinale\n"
        "C·u : résistance au transfert de masse"),
 ("num", [
   "Terme A — diffusion turbulente ou anisotropie d'écoulement (eddy diffusion). Les molécules "
   "empruntent des chemins de longueurs différentes entre les particules du remplissage. "
   "A = 2λ·dp, où dp est le diamètre des particules et λ un facteur d'homogénéité du remplissage "
   "(0,8 à 1,0 pour une colonne bien tassée). Ce terme est indépendant de u : c'est le plancher "
   "irréductible de la courbe.",
   "Terme B/u — diffusion longitudinale axiale. Le soluté diffuse spontanément de part et d'autre "
   "de sa bande selon la loi de Fick. B = 2γ·D_M, où D_M est le coefficient de diffusion dans la "
   "phase mobile et γ un facteur d'obstruction (≈ 0,6–0,7). Ce terme domine à faible débit et "
   "explique pourquoi une colonne laissée à débit nul se dégrade en résolution. En CPG, D_M est "
   "10⁴ à 10⁵ fois plus grand qu'en LC : le terme B y est prépondérant.",
   "Terme C·u — résistance au transfert de masse. L'équilibre entre phases n'est pas instantané : "
   "les molécules qui ont pénétré profondément dans un pore ressortent en retard. C se décompose "
   "en C_S (phase stationnaire, ∝ df²/D_S) et C_M (phase mobile stagnante, ∝ dp²/D_M). Ce terme "
   "domine à fort débit et constitue le facteur limitant de la chromatographie rapide.",
 ]),
 ("p", "La courbe H = f(u) présente donc un minimum. En dérivant l'expression et en annulant la "
       "dérivée, on obtient la vitesse optimale et la hauteur de plateau minimale :"),
 ("eq", "dH/du = −B/u² + C = 0   ⟹   u_opt = √(B/C)   et   H_min = A + 2√(B·C)"),
 ("fig", "fig02_van_deemter"),
 ("p", "L'exploitation industrielle de cette équation a produit deux révolutions successives. "
       "Première révolution : la réduction de la granulométrie. Comme A ∝ dp et C_M ∝ dp², diviser dp "
       "par trois (5 µm → 1,7 µm) abaisse fortement H_min et, surtout, aplatit la branche droite de "
       "la courbe : on peut travailler bien au-delà de u_opt sans perdre d'efficacité. C'est le "
       "fondement de l'UHPLC. Seconde révolution : les particules à noyau solide (core-shell), dont "
       "la couche poreuse mince réduit C_M tout en conservant une contre-pression modérée."),
 ("attention", "Le prix de l'UHPLC est la perte de charge. La loi de Darcy donne ΔP ∝ η·L·u/dp², donc "
               "à débit égal la contre-pression varie comme l'inverse du carré du diamètre de "
               "particule : passer de 5 µm à 1,7 µm multiplie la pression par environ 8,6. D'où la "
               "nécessité de systèmes tenant 1 000 à 1 500 bar et de colonnes plus courtes."),
 ("h3", "1.9 Asymétrie des pics et conformité du système"),
 ("p", "Un pic réel n'est jamais parfaitement gaussien. On quantifie sa déformation par le facteur "
       "de traînée (tailing factor, USP) ou le facteur d'asymétrie (As), mesurés à 5 % ou 10 % de la "
       "hauteur du pic :"),
 ("eq", "T = (A + B) / (2A)   à 5 % de la hauteur        As = B / A   à 10 % de la hauteur\n"
        "A : demi-largeur avant le sommet   ·   B : demi-largeur après le sommet"),
 ("tab", ("Tableau 1.5 — Test de conformité du système (System Suitability Test, ICH / Ph. Eur.)",
   ["Paramètre", "Critère d'acceptation usuel", "Signification d'un écart"],
   [["Résolution Rs (paire critique)", "≥ 1,5 (≥ 2,0 recommandé)", "coélution, intégration faussée"],
    ["Efficacité N", "≥ 2 000 plateaux (≥ 5 000 selon monographie)", "colonne dégradée ou mal montée"],
    ["Facteur de traînée T", "0,8 ≤ T ≤ 1,5 (idéal 0,9–1,2)", "sites silanol libres, colonne "
     "encrassée, volume mort"],
    ["Répétabilité des aires", "CV ≤ 1,0 % sur 6 injections (n = 6)", "injecteur, dégazage, fuite"],
    ["Répétabilité de tR", "CV ≤ 0,5 %", "pompe instable, four non thermostaté"],
    ["Rapport signal/bruit du LQ", "≥ 10", "détecteur ou lampe en fin de vie"]])),
 ("protocole", "Séquence de démarrage quotidienne d'une chaîne HPLC : (1) vérifier le niveau et la "
               "date de préparation des phases mobiles (48 h maximum pour un tampon aqueux) ; "
               "(2) purger chaque voie de pompe 3 min à 5 mL·min⁻¹ ; (3) équilibrer la colonne avec "
               "au minimum 10 volumes de colonne de phase mobile initiale ; (4) attendre la "
               "stabilisation de la ligne de base (dérive < 0,5 mAU sur 10 min) ; (5) injecter six "
               "fois la solution de conformité et vérifier les six critères du tableau 1.5 ; "
               "(6) n'injecter les échantillons qu'après validation du test de conformité."),
 ("retenir", "Cinq grandeurs suffisent à décrire toute séparation : k' (position relative), α "
             "(discrimination), N (finesse), Rs (qualité de séparation) et T (symétrie). Le triptyque "
             "de l'équation de Purnell — efficacité, sélectivité, rétention — indique lequel de ces "
             "leviers actionner face à un problème donné."),
]),

# ---------------------------------------------------------------- CHAPITRE 2
(2, "Chromatographie sur couche mince (CCM/TLC) et HPTLC", [
 ("h3", "2.1 Principe et place de la CCM dans le laboratoire"),
 ("p", "La chromatographie sur couche mince est une chromatographie planaire : la phase stationnaire "
       "est étalée en couche uniforme de 0,10 à 0,25 mm d'épaisseur sur un support inerte — plaque "
       "de verre, feuille d'aluminium ou de polyester. La phase mobile, appelée éluant ou système de "
       "solvants, progresse par capillarité depuis le bas de la plaque. La séparation est "
       "développée, non éluée : les solutés restent sur la plaque à la fin de la migration."),
 ("p", "Malgré son ancienneté, la CCM reste irremplaçable pour quatre usages : le suivi de réaction "
       "en synthèse (contrôle de la disparition du réactif), le criblage rapide de conditions avant "
       "transposition en HPLC, le contrôle d'identité des matières premières végétales (pharmacopée), "
       "et l'analyse de dizaines d'échantillons en parallèle sur une même plaque, ce qu'aucune "
       "colonne ne permet."),
 ("tab", ("Tableau 2.1 — Atouts et limites de la CCM",
   ["Critère", "CCM classique", "HPTLC", "Comparaison HPLC"],
   [["Coût par échantillon", "très faible (< 0,50 €)", "faible (≈ 1 €)", "élevé (5–20 €)"],
    ["Débit d'analyse", "10–20 pistes en 20 min", "20–40 pistes en 10 min", "1 échantillon à la fois"],
    ["Efficacité N", "500–2 000", "3 000–5 000", "10 000–20 000"],
    ["Limite de détection", "0,1–1 µg par dépôt", "1–100 ng par dépôt", "0,1–10 ng injectés"],
    ["Quantification", "densitométrie, CV 3–8 %", "densitométrie, CV 1–3 %", "CV < 1 %"],
    ["Récupération du soluté", "possible (grattage)", "possible", "facile (collecteur)"],
    ["Automatisation", "faible", "élevée (dépôt automatique)", "totale"]])),
 ("h3", "2.2 Phases stationnaires disponibles"),
 ("p", "Le choix de la phase stationnaire détermine le mécanisme de rétention et donc l'ordre "
       "d'élution. Il doit précéder tout choix d'éluant."),
 ("tab", ("Tableau 2.2 — Phases stationnaires de CCM et domaine d'emploi",
   ["Phase stationnaire", "Mécanisme", "Ordre d'élution", "Applications typiques"],
   [["Gel de silice 60 (SiO₂)", "adsorption, surface polaire, silanols Si–OH", "les composés "
     "apolaires migrent en tête", "lipides, stéroïdes, alcaloïdes, suivi de synthèse"],
    ["Silice 60 F₂₅₄", "idem + indicateur de fluorescence", "identique", "révélation UV 254 nm "
     "par extinction"],
    ["Silice greffée C18 (RP-18)", "phase inverse, effet hydrophobe", "les composés polaires "
     "migrent en tête (ordre inversé)", "peptides, xénobiotiques, colorants alimentaires"],
    ["Cellulose", "partage avec l'eau adsorbée", "polaires retenus", "acides aminés, sucres, "
     "nucléotides"],
    ["Alumine (Al₂O₃)", "adsorption, surface basique ou neutre", "proche de la silice", "composés "
     "sensibles aux acides, alcaloïdes, vitamines liposolubles"],
    ["Polyamide", "liaisons hydrogène sur les fonctions phénol", "spécifique", "flavonoïdes, "
     "tanins, phénols"],
    ["Silice imprégnée AgNO₃", "complexation des liaisons π", "selon insaturation", "séparation "
     "d'acides gras selon le nombre de doubles liaisons"]])),
 ("h3", "2.3 Le rapport frontal Rf"),
 ("p", "La grandeur caractéristique de la CCM est le rapport frontal, quotient de la distance "
       "parcourue par le soluté (mesurée du dépôt au centre de la tache) par la distance parcourue "
       "par le front de solvant (mesurée du dépôt au front)."),
 ("eq", "Rf = d_soluté / d_front        avec  0 ≤ Rf ≤ 1        hRf = 100 × Rf"),
 ("p", "Le Rf n'est pas une constante physique absolue : il dépend de la nature et de l'épaisseur de "
       "la couche, de la composition exacte de l'éluant, du degré de saturation de la cuve, de la "
       "température, de l'humidité relative et de la distance de migration. Sa reproductibilité "
       "inter-laboratoires est médiocre (± 0,05 au mieux). C'est pourquoi une identification par CCM "
       "exige toujours la co-migration d'un témoin authentique sur la même plaque."),
 ("p", "On relie le Rf au facteur de rétention par la relation formelle suivante, qui montre que la "
       "CCM et la chromatographie sur colonne obéissent à la même physique :"),
 ("eq", "k' = (1 − Rf) / Rf        et réciproquement        Rf = 1 / (1 + k')"),
 ("tab", ("Tableau 2.3 — Interprétation d'un Rf mesuré",
   ["Rf mesuré", "k' équivalent", "Diagnostic", "Correction de l'éluant (silice normale)"],
   [["Rf < 0,10", "k' > 9", "soluté trop retenu, tache au dépôt", "augmenter la polarité (plus "
     "d'acétate d'éthyle ou de méthanol)"],
    ["0,10–0,25", "3 à 9", "acceptable pour un composé polaire", "ajuster si besoin"],
    ["0,30–0,50", "1 à 2,3", "zone optimale de résolution", "conserver"],
    ["0,50–0,70", "0,43 à 1", "acceptable", "conserver"],
    ["Rf > 0,85", "k' < 0,18", "soluté non retenu, migre avec le front", "diminuer la polarité "
     "(plus de cyclohexane ou d'hexane)"]])),
 ("cle", "Le domaine optimal se situe entre Rf = 0,30 et Rf = 0,50 : la résolution y est maximale et "
         "l'écart entre deux taches y est le mieux exploité. En pratique on ajuste l'éluant jusqu'à "
         "amener la tache d'intérêt dans cette fenêtre, exactement comme on ajuste la proportion "
         "d'acétonitrile en HPLC pour obtenir 2 < k' < 10."),
 ("fig", "fig03_ccm_plaque"),
 ("h3", "2.4 Choix de l'éluant : force éluante et série éluotropique"),
 ("p", "Sur une phase stationnaire polaire (silice, alumine), la force éluante croît avec la "
       "polarité du solvant : c'est la série éluotropique. On l'exprime par le paramètre ε° de "
       "Snyder, force d'adsorption du solvant sur l'alumine."),
 ("tab", ("Tableau 2.4 — Série éluotropique sur silice (paramètre ε° de Snyder)",
   ["Solvant", "ε° (silice)", "Miscibilité à l'eau", "Usage courant en CCM"],
   [["n-Hexane / cyclohexane", "0,00–0,04", "non", "diluant apolaire de base"],
    ["Toluène", "0,22", "non", "composés aromatiques"],
    ["Dichlorométhane", "0,32", "non", "solvant intermédiaire polyvalent"],
    ["Éther diéthylique", "0,38", "peu", "ajustement fin de polarité"],
    ["Acétate d'éthyle", "0,45", "peu", "modificateur polaire le plus employé"],
    ["Acétonitrile", "0,50", "oui", "phases inverses, composés polaires"],
    ["Propan-2-ol", "0,60", "oui", "sucres, aminoacides"],
    ["Méthanol", "0,70", "oui", "modificateur très polaire, 1–20 %"],
    ["Eau", "> 0,73", "—", "phases greffées et cellulose uniquement"]])),
 ("p", "Un éluant est presque toujours un mélange binaire ou ternaire : un diluant apolaire fixe le "
       "volume, un modificateur polaire règle la force éluante, un additif (acide acétique, "
       "ammoniaque, triéthylamine à 0,1–1 %) supprime la traînée des composés ionisables en bloquant "
       "les silanols résiduels."),
 ("puces", [
   "Lipides neutres : hexane / éther diéthylique / acide acétique 80:20:1 (v/v/v).",
   "Acides aminés sur cellulose ou silice : butan-1-ol / acide acétique / eau 4:1:1 (v/v/v).",
   "Alcaloïdes : dichlorométhane / méthanol / ammoniaque 90:10:1 (v/v/v).",
   "Sucres : acétate d'éthyle / méthanol / eau / acide acétique 60:15:15:10 (v/v/v/v).",
   "Colorants alimentaires en RP-18 : méthanol / eau / acétate d'ammonium 5 % — 60:40 (v/v).",
 ]),
 ("h3", "2.5 Mode opératoire : dépôt, développement, révélation"),
 ("protocole", "Préparation et dépôt. (1) Tracer au crayon graphite — jamais au stylo — une ligne de "
               "dépôt à 1,0 cm du bord inférieur et une ligne de front à 1,0 cm du bord supérieur. "
               "(2) Repérer les pistes tous les 8 à 10 mm, en laissant 1 cm de marge latérale. "
               "(3) Déposer 1 à 5 µL de solution à 1 g·L⁻¹ au moyen d'un capillaire calibré ou d'une "
               "micro-seringue, en touches successives séchées entre chaque application, de manière "
               "à obtenir une tache de diamètre inférieur à 3 mm. Une tache large est la première "
               "cause de perte de résolution en CCM."),
 ("protocole", "Développement. (4) Verser dans la cuve une hauteur de 0,5 cm d'éluant — le niveau "
               "doit impérativement rester sous la ligne de dépôt. (5) Saturer l'atmosphère de la "
               "cuve avec un papier filtre imbibé, 15 à 30 min avant l'introduction de la plaque : "
               "une cuve non saturée provoque l'effet de bord (migration plus rapide sur les côtés) "
               "et des Rf non reproductibles. (6) Introduire la plaque verticalement, fermer, "
               "laisser migrer sans manipuler la cuve. (7) Retirer la plaque lorsque le front "
               "atteint la ligne supérieure, marquer immédiatement le front au crayon, sécher sous "
               "hotte ou au sèche-cheveux tiède."),
 ("h3", "2.6 Révélation : rendre visibles les taches incolores"),
 ("p", "Sauf pour les pigments naturellement colorés, la détection exige une étape de révélation. On "
       "distingue les méthodes non destructives, qui préservent le soluté et autorisent sa "
       "récupération, des méthodes destructives, plus sensibles mais définitives."),
 ("tab", ("Tableau 2.5 — Méthodes de révélation en CCM",
   ["Révélateur", "Nature", "Principe", "Composés révélés", "Aspect"],
   [["UV 254 nm", "non destructif", "extinction de fluorescence de l'indicateur F₂₅₄",
     "tout chromophore conjugué (aromatiques, hétérocycles)", "taches sombres sur fond vert"],
    ["UV 365 nm", "non destructif", "fluorescence propre du soluté", "flavonoïdes, aflatoxines, "
     "coumarines, chlorophylles", "taches colorées sur fond noir"],
    ["Vapeurs d'iode", "réversible", "adsorption physique de I₂ sur les zones organiques",
     "révélateur universel, insaturés surtout", "taches brunes, s'estompent à l'air"],
    ["Ninhydrine 0,2 % + chauffage 105 °C", "destructif", "réaction avec les amines primaires "
     "(pourpre de Ruhemann)", "acides aminés, peptides, amines", "taches violettes (jaune pour "
     "la proline)"],
    ["Vanilline sulfurique + 110 °C", "destructif", "condensation acide sur les groupes réactifs",
     "terpènes, stéroïdes, huiles essentielles, sucres", "taches multicolores"],
    ["Acide phosphomolybdique + chauffage", "destructif", "réduction en bleu de molybdène",
     "révélateur quasi universel des composés oxydables", "taches bleu-vert sur fond jaune"],
    ["Réactif de Dragendorff", "destructif", "complexe iodobismuthate", "alcaloïdes",
     "taches orangées"],
    ["Bleu de bromothymol / indicateur", "réversible", "variation de pH locale", "acides gras et "
     "acides organiques", "taches jaunes sur fond bleu"]])),
 ("attention", "La ninhydrine est un réactif toxique et sensibilisant : préparation et pulvérisation "
               "obligatoirement sous hotte aspirante, gants nitrile et lunettes. L'acide sulfurique "
               "des révélateurs vanilline et phosphomolybdique impose les mêmes précautions et un "
               "chauffage sur plaque dédiée : ne jamais chauffer une plaque pulvérisée à l'étuve "
               "commune."),
 ("h3", "2.7 HPTLC : la CCM haute performance"),
 ("p", "La HPTLC (High Performance Thin Layer Chromatography) reprend le principe de la CCM en "
       "optimisant chacun de ses paramètres : granulométrie réduite à 5–6 µm et distribution "
       "resserrée, épaisseur de couche de 100–200 µm, distance de migration limitée à 4–6 cm, dépôt "
       "automatisé sous forme de bandes de 6 mm par un applicateur à seringue, développement en "
       "cuve à saturation contrôlée (ADC — Automatic Developing Chamber) avec préconditionnement "
       "hygrométrique, et lecture par densitométrie."),
 ("p", "La densitométrie mesure, par balayage optique de la plaque, l'absorbance ou la fluorescence "
       "de chaque bande. La relation surface-quantité n'est pas linéaire (loi de Kubelka-Munk) : on "
       "utilise une régression polynomiale de degré 2 sur 5 à 6 niveaux d'étalonnage. Les "
       "coefficients de variation atteignent 1 à 3 %, comparables à ceux d'une HPLC de routine."),
 ("puces", [
   "Gain d'efficacité : N passe de 500–2 000 (CCM) à 3 000–5 000 (HPTLC).",
   "Gain de sensibilité : la limite de détection descend de 0,1–1 µg à 1–100 ng par bande.",
   "Gain de débit : jusqu'à 40 pistes développées simultanément en 10 min, soit un coût unitaire "
   "très inférieur à celui de l'HPLC pour les criblages de série.",
   "Applications réglementaires : contrôle d'identité des drogues végétales (monographies de la "
   "Pharmacopée européenne), détection des falsifications de compléments alimentaires, profilage "
   "de plantes médicinales (HPTLC Association).",
 ]),
 ("h3", "2.8 Anomalies courantes et diagnostic"),
 ("tab", ("Tableau 2.6 — Diagnostic des défauts d'une plaque CCM",
   ["Anomalie observée", "Cause probable", "Correction"],
   [["Taches allongées verticalement (traînée)", "dépôt trop concentré ou surchargé ; composé "
     "ionisable interagissant avec les silanols", "diluer le dépôt d'un facteur 5 à 10 ; ajouter "
     "0,5 % d'acide acétique ou d'ammoniaque à l'éluant"],
    ["Taches en croissant ou en fer à cheval", "surcharge locale, dépôt trop volumineux", "déposer "
     "en plusieurs touches de 0,5 µL avec séchage intermédiaire"],
    ["Front de solvant incurvé (effet de bord)", "cuve non saturée", "saturer 20 min avec papier "
     "filtre imbibé avant introduction de la plaque"],
    ["Tous les Rf trop élevés", "éluant trop polaire", "réduire la proportion de modificateur polaire"],
    ["Tous les Rf trop faibles", "éluant trop apolaire ; silice très active", "augmenter la "
     "proportion de modificateur polaire"],
    ["Taches diffuses et floues", "migration trop longue ; couche humide", "limiter la distance de "
     "migration ; activer la plaque 30 min à 110 °C avant usage"],
    ["Ligne de dépôt dissoute dans l'éluant", "niveau d'éluant au-dessus de la ligne de dépôt",
     "abaisser le niveau à 0,5 cm et refaire la plaque"]])),
 ("retenir", "En CCM, trois paramètres gouvernent la qualité du résultat : un dépôt fin (< 3 mm), une "
             "cuve saturée, et un éluant amenant le soluté d'intérêt dans la fenêtre 0,30 < Rf < 0,50. "
             "L'identification par Rf n'a de valeur qu'accompagnée d'un témoin authentique co-migré "
             "sur la même plaque."),
]),

# ---------------------------------------------------------------- CHAPITRE 3
(3, "HPLC et UHPLC : architecture, phases stationnaires, phases mobiles et modes", [
 ("h3", "3.1 De la chromatographie liquide classique à l'HPLC"),
 ("p", "La chromatographie liquide sur colonne ouverte, telle que pratiquée jusque dans les années "
       "1960, utilisait des particules de 100 à 200 µm éluées par gravité : plusieurs heures "
       "d'analyse, quelques centaines de plateaux. La réduction de la granulométrie à 10, puis 5, "
       "puis 3 µm a fait exploser la perte de charge et imposé le pompage sous haute pression : "
       "c'est la chromatographie liquide haute performance, HPLC (High Performance Liquid "
       "Chromatography), qui atteint 10 000 à 20 000 plateaux en 10 à 30 minutes."),
 ("p", "L'UHPLC (Ultra High Performance Liquid Chromatography), apparue en 2004, franchit une étape "
       "supplémentaire avec des particules sub-2 µm et des systèmes tenant 1 000 à 1 500 bar. Elle "
       "divise typiquement par cinq à dix la durée d'analyse à résolution constante, et réduit dans "
       "les mêmes proportions la consommation de solvant — argument économique et environnemental "
       "décisif."),
 ("tab", ("Tableau 3.1 — Comparaison HPLC / UHPLC à séparation équivalente",
   ["Paramètre", "HPLC conventionnelle", "UHPLC", "Facteur"],
   [["Granulométrie dp", "5 µm", "1,7 µm", "÷ 2,9"],
    ["Longueur de colonne", "150 mm", "50 mm", "÷ 3"],
    ["Diamètre interne", "4,6 mm", "2,1 mm", "÷ 2,2"],
    ["Débit", "1,0 mL·min⁻¹", "0,4 mL·min⁻¹", "÷ 2,5"],
    ["Pression de travail", "150 bar", "700 bar", "× 4,7"],
    ["Durée d'analyse", "20 min", "3 min", "÷ 6,7"],
    ["Volume de solvant par injection", "20 mL", "1,2 mL", "÷ 17"],
    ["Volume injecté", "20 µL", "2 µL", "÷ 10"],
    ["Largeur de pic à mi-hauteur", "12 s", "1,8 s", "÷ 6,7"],
    ["Fréquence d'acquisition requise", "5 Hz", "40 Hz minimum", "× 8"]])),
 ("h3", "3.2 Architecture d'une chaîne HPLC"),
 ("p", "Une chaîne HPLC comporte sept modules fonctionnels enchaînés. Chacun d'eux est une source "
       "potentielle de défaut chromatographique et doit être maîtrisé."),
 ("num", [
   "Réservoirs et dégazeur. Les phases mobiles sont conservées en flacons de verre munis de filtres "
   "frittés 10 µm. Le dégazage — sous vide à membrane en ligne, le plus souvent — élimine l'air "
   "dissous qui, sous la dépression du piston, formerait des bulles perturbant le débit et le "
   "détecteur. Un tampon aqueux se conserve 48 h au maximum : au-delà, prolifération microbienne.",
   "Pompe. Deux architectures coexistent. La pompe binaire à haute pression mélange deux solvants "
   "au moyen de deux têtes indépendantes après la pompe : faible volume de mélange (délai de "
   "gradient réduit), idéale en UHPLC. La pompe quaternaire à basse pression utilise une valve de "
   "proportionnement en amont d'une tête unique : jusqu'à quatre solvants, plus polyvalente, mais "
   "volume de mélange plus important. Toutes deux fonctionnent en double piston déphasé pour "
   "annuler la pulsation ; l'ondulation résiduelle doit rester inférieure à 1 %.",
   "Injecteur automatique (passeur d'échantillons). Vanne haute pression à six voies et boucle "
   "calibrée, ou système à aiguille dans le flux. En position CHARGE, la boucle est remplie à "
   "pression atmosphérique ; le basculement en position INJECTION place la boucle dans le circuit "
   "haute pression. Les critères de qualité sont la répétabilité (CV ≤ 1 % sur 6 injections) et la "
   "contamination croisée résiduelle (carry-over ≤ 0,05 %).",
   "Four à colonnes. La rétention varie de 1 à 3 % par degré Celsius : la thermostatation à "
   "± 0,1 °C est indispensable à la répétabilité des temps de rétention. Élever la température de "
   "25 à 50 °C abaisse la viscosité de la phase mobile d'environ 40 %, ce qui réduit la pression et "
   "améliore le transfert de masse (terme C de van Deemter).",
   "Colonne analytique. Tube en acier inoxydable ou en PEEK, garni de particules de silice greffée. "
   "Elle est toujours protégée par une précolonne de garde de même chimie, consommable qui retient "
   "les impuretés fortement adsorbées et se remplace toutes les 100 à 300 injections.",
   "Détecteur. UV-Vis à longueur d'onde variable, barrette de diodes (DAD), fluorescence, indice de "
   "réfraction, ELSD, ou spectromètre de masse. Le volume de cellule doit être adapté : 10 µL en "
   "HPLC classique, 500 nL à 2 µL en UHPLC, sous peine d'élargissement extra-colonne.",
   "Chaîne d'acquisition et de traitement. Le logiciel pilote la séquence, intègre les pics, "
   "applique les modèles d'étalonnage et assure la traçabilité réglementaire (audit trail, "
   "conformité 21 CFR Part 11 en environnement pharmaceutique).",
 ]),
 ("fig", "fig04_hplc_architecture"),
 ("h3", "3.3 Volume extra-colonne et dispersion instrumentale"),
 ("p", "Toute la tubulure située entre l'injecteur et le détecteur contribue à l'élargissement des "
       "pics sans participer à la séparation : c'est la dispersion extra-colonne. Elle devient "
       "critique en UHPLC, où les pics ne font que quelques microlitres de largeur."),
 ("eq", "σ²_totale = σ²_colonne + σ²_injecteur + σ²_tubulure + σ²_cellule + σ²_électronique\n"
        "Contribution d'un tube :  σ²_tube = π·r⁴·L / (24·D_M)"),
 ("attention", "En UHPLC, remplacer une tubulure de 0,17 mm de diamètre interne par une tubulure de "
               "0,25 mm — geste anodin en apparence — multiplie sa contribution variancielle par "
               "(0,25/0,17)⁴ ≈ 4,7 et peut détruire la moitié de l'efficacité de la colonne. Règle "
               "opératoire : tubulures les plus courtes et les plus fines possible entre colonne et "
               "détecteur, raccords à volume nul correctement enfoncés."),
 ("h3", "3.4 Phases stationnaires : chimies greffées"),
 ("p", "La très grande majorité des colonnes HPLC repose sur une matrice de silice poreuse "
       "sphérique, sur laquelle sont greffés par silanisation des groupements organiques. La silice "
       "offre une surface spécifique élevée (150 à 400 m²·g⁻¹), une bonne tenue mécanique et une "
       "chimie de greffage bien maîtrisée ; sa limite est sa dissolution en milieu basique."),
 ("tab", ("Tableau 3.2 — Phases stationnaires greffées et sélectivité",
   ["Phase", "Groupement greffé", "Interactions dominantes", "Applications"],
   [["C18 (ODS)", "octadécyle –C₁₈H₃₇", "hydrophobes (dispersion)", "phase de référence, 70 % des "
     "méthodes : médicaments, peptides, polyphénols"],
    ["C8", "octyle –C₈H₁₇", "hydrophobes, plus faibles", "composés très apolaires, rétention plus "
     "courte, protéines"],
    ["C4 / C3", "butyle / propyle", "hydrophobes faibles", "protéines entières, anticorps "
     "(dénaturation limitée)"],
    ["Phényl / phényl-hexyle", "cycle aromatique", "π–π, hydrophobes", "aromatiques polycycliques, "
     "isomères de position"],
    ["Cyano (CN)", "propylnitrile", "dipôle-dipôle, faibles", "utilisable en phase normale et "
     "inverse, composés modérément polaires"],
    ["Amino (NH₂)", "aminopropyle", "liaisons H, échange d'anions faible", "sucres, HILIC, phase "
     "normale"],
    ["Diol", "dihydroxypropyle", "liaisons H", "SEC de protéines, HILIC doux"],
    ["Zwitterionique (ZIC-HILIC)", "sulfobétaïne", "partage aqueux, électrostatiques", "métabolites "
     "polaires, nucléosides, acides organiques"],
    ["Silice hybride (BEH)", "matrice éthylène-pont", "hydrophobes", "stabilité pH 1–12, UHPLC"]])),
 ("p", "Trois paramètres physiques complètent la description d'une colonne : la taille des pores "
       "(80–120 Å pour les petites molécules ; 300 Å au minimum pour les protéines, faute de quoi "
       "elles n'accèdent pas à la surface interne), le taux de recouvrement du greffage (carbon "
       "load, 5 à 20 %), et l'end-capping — un post-greffage par le triméthylchlorosilane qui masque "
       "les silanols résiduels responsables des traînées de pics basiques."),
 ("h3", "3.5 Phases mobiles : solvants, tampons, additifs"),
 ("p", "La phase mobile en RP-HPLC associe une composante aqueuse — le plus souvent tamponnée — et "
       "un modificateur organique miscible. Sa préparation est une opération métrologique à part "
       "entière : elle doit être filtrée sur 0,22 ou 0,45 µm, dégazée, et sa composition consignée."),
 ("tab", ("Tableau 3.3 — Solvants et additifs usuels en RP-HPLC",
   ["Constituant", "Caractéristiques", "Précautions"],
   [["Eau ultrapure type I (18,2 MΩ·cm)", "TOC < 5 ppb, filtrée 0,22 µm", "renouveler "
     "quotidiennement ; pics fantômes en gradient si l'eau est contaminée"],
    ["Acétonitrile (ACN)", "force éluante élevée, viscosité faible (0,37 cP), UV cut-off 190 nm",
     "toxique, coûteux, incinération ; pression plus faible que MeOH"],
    ["Méthanol (MeOH)", "moins éluant, UV cut-off 205 nm, protique", "viscosité élevée (0,60 cP) : "
     "le mélange MeOH/eau 50:50 atteint 1,6 cP et double la pression"],
    ["Tampon phosphate 10–50 mM (pH 2–8)", "capacité tampon large, transparent en UV lointain",
     "incompatible MS (non volatil) ; précipite au-delà de 60 % d'ACN"],
    ["Tampon acétate ou formiate d'ammonium 5–20 mM", "volatil, compatible MS", "capacité tampon "
     "limitée (pH 3,5–5,5 pour l'acétate)"],
    ["Acide trifluoroacétique 0,05–0,1 % (TFA)", "excellent appariement d'ions pour les peptides",
     "supprime fortement le signal en ESI-MS ; préférer 0,1 % d'acide formique"],
    ["Acide formique 0,1 %", "volatil, compatible MS positive", "faible capacité tampon"],
    ["Triéthylamine 0,1 %", "masque les silanols, réduit la traînée des bases", "incompatible MS, "
     "contamine durablement le système"]])),
 ("cle", "Force éluante en phase inverse : eau < méthanol < acétonitrile < tétrahydrofurane. "
         "Augmenter la proportion de modificateur organique diminue k'. Règle empirique dite « des "
         "10 % » : une augmentation de 10 % (v/v) d'acétonitrile divise approximativement k' par un "
         "facteur 2 à 3 pour une petite molécule."),
 ("h3", "3.6 Mode isocratique et mode gradient"),
 ("p", "En mode isocratique, la composition de la phase mobile est constante. Simple, robuste et "
       "reproductible d'un appareil à l'autre, ce mode convient aux mélanges dont les k' s'inscrivent "
       "dans une fenêtre étroite. Son défaut est le « problème du gradient général » : lorsqu'un "
       "mélange comprend des composés de polarités très différentes, aucune composition ne convient "
       "à tous — les premiers sortent au front, les derniers en pics larges et tardifs."),
 ("p", "Le mode gradient fait varier la composition au cours de l'analyse, du plus faible pouvoir "
       "éluant vers le plus fort. Il compresse les pics tardifs, améliore la limite de détection et "
       "réduit la durée d'analyse. On le caractérise par la pente du gradient et par le facteur de "
       "rétention moyen k*."),
 ("eq", "k* = (t_G × F) / (1,15 × ΔΦ × V_M × S)     avec S ≈ 4–5 pour les petites molécules\n"
        "t_G : durée du gradient (min) · ΔΦ : variation de fraction organique · V_M : volume mort"),
 ("puces", [
   "Un gradient exige un temps de rééquilibrage d'au moins 10 volumes de colonne entre deux "
   "injections : ne pas le respecter est la première cause de dérive des temps de rétention.",
   "Le délai de gradient (dwell volume), volume compris entre le point de mélange et la tête de "
   "colonne, vaut 0,8 à 2 mL sur une pompe quaternaire basse pression contre 0,1 à 0,4 mL sur une "
   "pompe binaire haute pression. C'est la principale cause d'échec lors du transfert d'une méthode "
   "gradient d'un appareil à un autre.",
   "Une dérive de la ligne de base en gradient traduit une différence d'absorbance entre les deux "
   "solvants : elle se corrige en ajoutant l'additif (acide formique) dans les deux voies à la même "
   "concentration.",
 ]),
 ("h3", "3.7 Les grands modes chromatographiques en phase liquide"),
 ("tab", ("Tableau 3.4 — Les six modes de la chromatographie liquide moderne",
   ["Mode", "Phase stationnaire", "Phase mobile", "Ordre d'élution", "Analytes cibles"],
   [["Phase inverse (RP)", "C18, C8, phényl (apolaire)", "eau + ACN ou MeOH (polaire)",
     "du plus polaire au plus apolaire", "médicaments, peptides, polyphénols, vitamines"],
    ["Phase normale (NP)", "silice nue, amino, diol (polaire)", "hexane + IPA (apolaire)",
     "du plus apolaire au plus polaire", "isomères, lipides, composés sensibles à l'eau"],
    ["HILIC", "silice nue, amide, zwitterionique", "ACN 70–95 % + tampon aqueux",
     "du moins polaire au plus polaire", "sucres, nucléosides, métabolites très polaires"],
    ["Échange d'ions (IEC)", "sulfonate (SCX) ou ammonium quaternaire (SAX)", "tampon + gradient "
     "de sel ou de pH", "selon la charge nette", "protéines, oligonucléotides, acides aminés"],
    ["Exclusion stérique (SEC)", "gel poreux calibré", "tampon isocratique non adsorbant",
     "du plus gros au plus petit", "masse molaire, agrégats, dessalage"],
    ["Affinité", "ligand biospécifique immobilisé", "tampon de fixation puis d'élution "
     "compétitive", "tout est retenu sauf la cible… ou l'inverse", "protéines recombinantes, "
     "anticorps"]])),
 ("h3", "3.8 Chromatographie d'échange d'ions"),
 ("p", "L'échange d'ions repose sur l'attraction électrostatique réversible entre un soluté chargé "
       "et des groupements fonctionnels de charge opposée fixés sur la phase stationnaire. Le "
       "paramètre déterminant est le point isoélectrique pI de l'analyte comparé au pH du tampon."),
 ("eq", "pH > pI  ⟹  protéine chargée négativement  ⟹  échangeuse d'ANIONS (DEAE, Q)\n"
        "pH < pI  ⟹  protéine chargée positivement  ⟹  échangeuse de CATIONS (CM, SP, S)"),
 ("tab", ("Tableau 3.5 — Résines échangeuses d'ions usuelles en biochimie",
   ["Type", "Groupement", "Abréviation", "Domaine de pH utile", "Force"],
   [["Échangeuse d'anions faible", "diéthylaminoéthyle", "DEAE", "2–9", "faible"],
    ["Échangeuse d'anions forte", "ammonium quaternaire", "Q", "2–12", "forte"],
    ["Échangeuse de cations faible", "carboxyméthyle", "CM", "6–10", "faible"],
    ["Échangeuse de cations forte", "sulfopropyle / sulfonate", "SP / S", "2–12", "forte"]])),
 ("p", "L'élution s'effectue par gradient croissant de force ionique (typiquement 0 → 1 M NaCl), qui "
       "déplace les solutés par compétition électrostatique, ou par gradient de pH qui modifie leur "
       "charge nette. L'échange d'ions est la technique de purification protéique la plus "
       "capacitaire : une résine peut fixer 50 à 150 mg de protéine par millilitre de gel."),
 ("h3", "3.9 HILIC : chromatographie d'interaction hydrophile"),
 ("p", "La HILIC répond à un problème récurrent : les métabolites très polaires (sucres, acides "
       "aminés, nucléosides, acides organiques) ne sont pas retenus en phase inverse et sortent au "
       "volume mort, mélangés aux sels de la matrice. En HILIC, on utilise une phase stationnaire "
       "polaire et une phase mobile très riche en acétonitrile (70 à 95 %). Une fine couche d'eau "
       "s'adsorbe sur la phase stationnaire, et les solutés polaires se partagent entre cette couche "
       "aqueuse immobilisée et la phase mobile organique."),
 ("puces", [
   "L'ordre d'élution est inverse de celui de la phase inverse : les composés les plus polaires "
   "sont les plus retenus.",
   "La forte proportion d'acétonitrile favorise la désolvatation en source ESI : la sensibilité en "
   "LC-MS y est souvent multipliée par 3 à 10 par rapport à la phase inverse.",
   "Le principal inconvénient est le temps d'équilibrage, long (20 à 30 volumes de colonne), et une "
   "sensibilité marquée à la teneur en eau de l'échantillon : l'échantillon doit être dissous dans "
   "un solvant au moins aussi organique que la phase mobile initiale.",
 ]),
 ("h3", "3.10 Chromatographie chirale"),
 ("p", "Deux énantiomères possèdent des propriétés physico-chimiques identiques en milieu achiral : "
       "aucune colonne C18 ne les séparera. Il faut créer un environnement chiral produisant des "
       "complexes diastéréoisomères d'énergies différentes. L'enjeu est réglementaire : depuis les "
       "lignes directrices ICH, un médicament chiral doit être caractérisé énantiomère par "
       "énantiomère, l'un pouvant être actif et l'autre inactif voire toxique."),
 ("tab", ("Tableau 3.6 — Phases stationnaires chirales",
   ["Type de phase", "Exemple commercial", "Mécanisme", "Domaine"],
   [["Polysaccharide greffé", "amylose ou cellulose tris(3,5-diméthylphénylcarbamate)",
     "inclusion dans les cavités hélicoïdales", "70 % des séparations chirales industrielles"],
    ["Cyclodextrine", "β-cyclodextrine greffée", "inclusion dans la cavité tronconique",
     "petites molécules aromatiques"],
    ["Protéine immobilisée", "α₁-glycoprotéine acide (AGP), albumine (HSA)", "sites de liaison "
     "stéréosélectifs", "médicaments basiques, phase mobile aqueuse"],
    ["Antibiotique macrocyclique", "vancomycine, téicoplanine", "interactions multiples",
     "acides aminés, peptides"],
    ["Échangeur d'ions chiral", "quinine / quinidine carbamate", "paire d'ions chirale",
     "acides et bases chiraux"]])),
 ("attention", "En chromatographie chirale, la sélectivité α reste souvent comprise entre 1,05 et "
               "1,20. L'équation de Purnell impose alors une efficacité N élevée : c'est le cas type "
               "où l'on ne peut pas se contenter d'une colonne courte. Vérifier systématiquement "
               "l'ordre d'élution avec un standard racémique et un standard énantiopur."),
 ("retenir", "Le choix d'un mode chromatographique découle de trois questions posées dans l'ordre : "
             "(1) l'analyte est-il chargé ? → IEC ; (2) est-il très polaire au point de n'être pas "
             "retenu en RP ? → HILIC ; (3) cherche-t-on à séparer selon la taille ? → SEC. Dans tous "
             "les autres cas, la phase inverse sur C18 est la solution de première intention."),
]),
]

# ---------------------------------------------------------------- CHAPITRE 4
COURS += [
(4, "Détecteurs en chromatographie liquide : UV-Vis, DAD, fluorescence, RID, ELSD, MS", [
 ("h3", "4.1 Critères de choix et grandeurs caractéristiques d'un détecteur"),
 ("p", "Le détecteur transforme la présence d'un soluté dans l'effluent en un signal électrique "
       "exploitable. Aucun détecteur n'est universellement supérieur : le choix résulte d'un "
       "compromis entre six critères que l'analyste doit savoir hiérarchiser selon le problème posé."),
 ("num", [
   "Sensibilité : plus petite quantité produisant un signal mesurable, exprimée par la limite de "
   "détection (LD, S/N = 3) et la limite de quantification (LQ, S/N = 10).",
   "Sélectivité : capacité à répondre à l'analyte sans répondre à la matrice. Un détecteur "
   "universel (RID, ELSD) voit tout, y compris les interférents ; un détecteur sélectif (fluorescence, "
   "MRM) ne voit que la cible.",
   "Linéarité : étendue sur laquelle le signal reste proportionnel à la concentration, exprimée en "
   "décades (de 2 pour le RID à 5–6 pour la fluorescence).",
   "Caractère destructif ou non : l'UV et le RID préservent l'échantillon et autorisent la collecte "
   "en préparative ; l'ELSD et la MS le détruisent.",
   "Compatibilité avec le gradient : le RID est strictement isocratique, l'ELSD et la MS "
   "s'accommodent parfaitement du gradient, l'UV le supporte sous réserve d'équilibrer les additifs.",
   "Fréquence d'acquisition : elle doit garantir au minimum 20 points par pic. Une largeur de pic de "
   "1,8 s en UHPLC impose donc au moins 20/1,8 ≈ 11 Hz, en pratique 40 Hz.",
 ]),
 ("h3", "4.2 Détecteur UV-Visible à longueur d'onde variable"),
 ("p", "C'est le détecteur le plus répandu, présent sur plus de 70 % des chaînes HPLC. Il mesure "
       "l'absorbance de l'effluent dans une microcellule à circulation, selon la loi de "
       "Beer-Lambert. La cellule est de conception particulière : trajet optique de 10 mm pour la "
       "sensibilité, mais volume interne réduit (10 µL en HPLC, 500 nL à 2 µL en UHPLC) pour limiter "
       "la dispersion, ce qui impose une géométrie en Z ou à guide d'onde à réflexion totale."),
 ("eq", "A = ε · ℓ · c        S/N = 3 → limite de détection        S/N = 10 → limite de quantification"),
 ("puces", [
   "Domaine spectral : 190 à 700 nm (lampe deutérium en UV, tungstène au-delà de 350 nm).",
   "Limite de détection typique : 0,1 à 1 ng injecté pour un chromophore de ε ≈ 10 000 L·mol⁻¹·cm⁻¹.",
   "Linéarité : environ 3 décades, jusqu'à A ≈ 1,5–2,0 selon l'appareil.",
   "Limite fondamentale : l'analyte doit posséder un chromophore. Les sucres, les lipides saturés, "
   "les acides aminés aliphatiques et les polymères y sont pratiquement invisibles.",
   "Choix de la longueur d'onde : au maximum d'absorption pour la sensibilité, mais parfois "
   "délibérément décalé sur un flanc pour gagner en sélectivité vis-à-vis d'un interférent.",
 ]),
 ("attention", "La coupure UV du solvant (UV cut-off) fixe la limite basse exploitable : 190 nm pour "
               "l'acétonitrile, 205 nm pour le méthanol, 215 nm pour le TFA à 0,1 %, 230 nm pour "
               "l'acétone. Travailler sous cette limite produit une ligne de base bruitée et une "
               "dérive massive en gradient."),
 ("h3", "4.3 Détecteur à barrette de diodes (DAD / PDA)"),
 ("p", "Le détecteur à barrette de diodes inverse l'ordre optique du montage classique : "
       "l'échantillon est traversé par le faisceau polychromatique complet, et c'est après la "
       "cellule que la lumière est dispersée par un réseau sur une barrette de 512 à 1 024 "
       "photodiodes. Chaque diode mesure une bande de 1 à 2 nm : un spectre entier est ainsi acquis "
       "en quelques millisecondes, à chaque point du chromatogramme."),
 ("p", "Le résultat est une matrice tridimensionnelle absorbance = f(temps, longueur d'onde), qui "
       "ouvre trois exploitations impossibles avec un détecteur simple."),
 ("num", [
   "Identification spectrale : comparaison du spectre du pic à une bibliothèque de référence, avec "
   "calcul d'un indice de similarité (match factor ≥ 990/1 000 pour une identification acceptée).",
   "Contrôle de pureté de pic (peak purity) : on compare les spectres enregistrés au front, au "
   "sommet et à la queue du pic. Une divergence signe une coélution invisible sur le "
   "chromatogramme à une seule longueur d'onde — c'est un critère exigé par l'ICH pour prouver la "
   "spécificité d'une méthode.",
   "Extraction a posteriori du chromatogramme à n'importe quelle longueur d'onde, sans réinjection : "
   "on peut ainsi optimiser le rapport signal/bruit ou déconvoluer un couple d'analytes de spectres "
   "différents.",
 ]),
 ("fig", "fig05_dad_3d"),
 ("h3", "4.4 Détecteur de fluorescence (FLD)"),
 ("p", "Le détecteur de fluorescence excite l'effluent à une longueur d'onde λ_ex et mesure "
       "l'émission à λ_em, à 90° du faisceau incident pour éviter la lumière transmise. Comme la "
       "mesure se fait sur fond noir — contrairement à l'absorbance qui mesure une petite différence "
       "entre deux grands signaux — la sensibilité est de 10 à 1 000 fois supérieure à celle de l'UV."),
 ("eq", "I_F = 2,303 × Φ_F × I₀ × ε · ℓ · c      (valable pour A < 0,05 : régime dilué)"),
 ("tab", ("Tableau 4.1 — Couples λ_ex/λ_em usuels en biochimie analytique",
   ["Analyte", "λ_ex (nm)", "λ_em (nm)", "Remarque"],
   [["Tryptophane libre / peptides", "280", "348", "fluorescence intrinsèque, sans dérivatisation"],
    ["Tyrosine", "275", "303", "rendement quantique faible"],
    ["Acides aminés dérivés à l'OPA", "340", "455", "dérivatisation pré-colonne, amines primaires"],
    ["Acides aminés dérivés au FMOC", "265", "315", "amines primaires et secondaires (proline)"],
    ["Aflatoxines B1/B2", "365", "440", "après dérivatisation photochimique ou au brome"],
    ["Vitamine B2 (riboflavine)", "445", "525", "fluorescence naturelle intense"],
    ["Hydrocarbures aromatiques polycycliques", "260–290", "330–500", "λ programmées par segment"],
    ["Catécholamines", "280", "315", "après oxydation, détection électrochimique alternative"]])),
 ("puces", [
   "Sélectivité double : seuls répondent les composés absorbant à λ_ex ET émettant à λ_em.",
   "Linéarité sur 4 à 6 décades, supérieure à celle de l'UV.",
   "Programmation possible des couples λ_ex/λ_em par segments temporels, pour optimiser chaque pic.",
   "Le gain du photomultiplicateur (PMT) doit être ajusté : un gain trop élevé sature et bruite ; "
   "un gain trop faible dégrade la limite de détection.",
   "Attention au quenching par l'oxygène dissous et aux effets de filtre interne au-delà de A = 0,05.",
 ]),
 ("h3", "4.5 Détecteur à indice de réfraction (RID)"),
 ("p", "Le RID mesure la différence d'indice de réfraction entre l'effluent et une cellule de "
       "référence remplie de phase mobile pure. C'est un détecteur universel : tout soluté ayant un "
       "indice différent du solvant produit un signal, positif ou négatif. Il est indispensable pour "
       "les sucres, les polymères, les alcools et les lipides dépourvus de chromophore."),
 ("attention", "Le RID est strictement incompatible avec le mode gradient : toute variation de "
               "composition modifie l'indice de la phase mobile et produit une dérive rédhibitoire. "
               "Il exige de plus une thermostatation à ± 0,01 °C, car dn/dT ≈ 10⁻⁴ K⁻¹, soit l'ordre "
               "de grandeur du signal analytique lui-même."),
 ("h3", "4.6 Détecteur évaporatif à diffusion de lumière (ELSD) et Corona/CAD"),
 ("p", "L'ELSD procède en trois étapes : nébulisation de l'effluent par un flux d'azote, évaporation "
       "de la phase mobile volatile dans un tube chauffé (30 à 80 °C), puis mesure de la lumière "
       "diffusée par les particules solides résiduelles de soluté. Toute espèce moins volatile que "
       "la phase mobile est donc détectée, chromophore ou non."),
 ("eq", "Réponse ELSD :  A = a · m^b   avec b ≈ 1,0–1,8  →  log A = log a + b·log m\n"
        "(réponse non linéaire : étalonnage en coordonnées logarithmiques)"),
 ("puces", [
   "Compatible avec le gradient, contrairement au RID : c'est son avantage décisif.",
   "Réponse quasi indépendante de la structure de l'analyte : utilisable pour estimer une pureté "
   "en l'absence d'étalon (« détection semi-universelle »).",
   "Exige une phase mobile totalement volatile : tampons phosphate et sulfate interdits, seuls les "
   "sels d'ammonium volatils sont admis.",
   "Le détecteur Corona CAD (Charged Aerosol Detector) suit le même principe mais mesure la charge "
   "acquise par les particules dans une décharge corona : sa réponse est plus linéaire et sa "
   "sensibilité 10 à 100 fois meilleure que celle de l'ELSD.",
 ]),
 ("h3", "4.7 Détection par spectrométrie de masse"),
 ("p", "Le couplage LC-MS transforme le chromatogramme en une information à deux dimensions : temps "
       "de rétention et rapport masse sur charge. Il apporte une sélectivité inaccessible aux "
       "détecteurs optiques et une information structurale. Les analyseurs se distinguent par leur "
       "résolution en masse et leur mode d'exploitation ; ils sont détaillés au chapitre 8."),
 ("tab", ("Tableau 4.2 — Analyseurs de masse couplés à la chromatographie liquide",
   ["Analyseur", "Résolution", "Vitesse", "Usage principal", "Coût relatif"],
   [["Simple quadripôle (SQ)", "unitaire (0,7 u)", "élevée", "confirmation d'identité, SIM sur cible "
     "connue", "€"],
    ["Triple quadripôle (QqQ)", "unitaire", "très élevée", "quantification MRM, référence en "
     "bioanalyse", "€€€"],
    ["Piège à ions (IT)", "unitaire", "moyenne", "MSⁿ, élucidation structurale", "€€"],
    ["Temps de vol (TOF)", "haute (20 000–40 000)", "très élevée", "masse exacte, criblage non "
     "ciblé, métabolomique", "€€€"],
    ["Q-TOF", "haute", "élevée", "fragmentation + masse exacte, identification de métabolites",
     "€€€€"],
    ["Orbitrap", "très haute (> 100 000)", "moyenne", "protéomique, masse exacte à < 3 ppm",
     "€€€€€"]])),
 ("h3", "4.8 Tableau de synthèse et règle de choix"),
 ("tab", ("Tableau 4.3 — Synthèse comparative des détecteurs de chromatographie liquide",
   ["Détecteur", "LD typique", "Linéarité", "Gradient", "Destructif", "Indication privilégiée"],
   [["UV-Vis", "0,1–1 ng", "3 décades", "oui", "non", "toute molécule à chromophore : usage général"],
    ["DAD", "0,5–2 ng", "3 décades", "oui", "non", "pureté de pic, identification spectrale"],
    ["Fluorescence", "1–100 pg", "4–6 décades", "oui", "non", "traces, matrices complexes, "
     "dérivatisation"],
    ["RID", "0,1–1 µg", "2–3 décades", "NON", "non", "sucres, polymères, SEC en isocratique"],
    ["ELSD", "10–100 ng", "2 décades (log)", "oui", "oui", "lipides, tensioactifs, composés sans "
     "chromophore"],
    ["Corona CAD", "1–10 ng", "3 décades", "oui", "oui", "profil d'impuretés sans étalon"],
    ["MS simple quad", "1–50 pg", "3–4 décades", "oui", "oui", "confirmation d'identité"],
    ["MS/MS (MRM)", "0,1–10 pg", "4–5 décades", "oui", "oui", "quantification de traces en matrice "
     "biologique"]])),
 ("cle", "Règle de choix en trois questions. (1) L'analyte possède-t-il un chromophore ? Non → ELSD, "
         "CAD, RID ou MS. (2) La matrice est-elle complexe (plasma, urine, extrait végétal) ? Oui → "
         "fluorescence ou MS/MS. (3) Faut-il prouver l'identité ou la pureté ? Oui → DAD (pureté de "
         "pic) et/ou MS (masse exacte)."),
 ("retenir", "Un détecteur ne compense jamais une mauvaise séparation. Même en MRM, une coélution "
             "avec un composé isobare de la matrice fausse la quantification par effet de matrice "
             "(suppression d'ionisation). La chromatographie reste la première ligne de défense "
             "analytique ; le détecteur est la seconde."),
]),

# ---------------------------------------------------------------- CHAPITRE 5
(5, "Chromatographie d'exclusion stérique (SEC) : masses molaires et agrégats", [
 ("h3", "5.1 Principe du tamisage moléculaire"),
 ("p", "La chromatographie d'exclusion stérique — appelée gel-filtration en milieu aqueux et "
       "chromatographie par perméation de gel (GPC) en milieu organique — sépare les solutés selon "
       "leur volume hydrodynamique et non selon des interactions chimiques. La phase stationnaire "
       "est un gel dont les pores sont calibrés : les grosses molécules, exclues des pores, "
       "parcourent uniquement le volume interstitiel et sortent les premières ; les petites "
       "molécules explorent l'intégralité du réseau poreux, parcourent un chemin plus long et "
       "sortent les dernières."),
 ("cle", "En SEC, l'ordre d'élution est inverse de l'intuition du débutant : les GROSSES molécules "
         "sortent les PREMIÈRES. Il n'existe idéalement aucune interaction chimique entre le soluté "
         "et le gel : toute rétention supplémentaire est un artefact à corriger."),
 ("h3", "5.2 Volumes caractéristiques et coefficient de partage"),
 ("p", "Trois volumes définissent complètement une colonne de SEC et doivent être déterminés "
       "expérimentalement avant toute exploitation."),
 ("tab", ("Tableau 5.1 — Volumes caractéristiques d'une colonne de SEC",
   ["Volume", "Symbole", "Définition", "Marqueur de détermination"],
   [["Volume mort ou interstitiel", "V₀", "volume de liquide entre les billes de gel",
     "Blue Dextran 2000 (2 000 kDa), ADN de thymus"],
    ["Volume total de liquide", "Vt", "V₀ + volume interne des pores", "acétone, dichromate de "
     "potassium, NaN₃, glycine"],
    ["Volume poreux accessible", "Vi = Vt − V₀", "volume interne des pores", "par différence"],
    ["Volume d'élution du soluté", "Ve", "volume auquel sort le soluté", "mesuré sur le "
     "chromatogramme"]])),
 ("eq", "K_av = (V_e − V₀) / (V_t − V₀)        avec        0 ≤ K_av ≤ 1"),
 ("puces", [
   "K_av = 0 : le soluté est totalement exclu, il sort au volume mort ; sa masse dépasse la limite "
   "d'exclusion du gel.",
   "0 < K_av < 1 : le soluté est partiellement inclus, il se situe dans le domaine de "
   "fractionnement — seule zone exploitable.",
   "K_av = 1 : le soluté explore tout le volume poreux, sa masse est inférieure à la limite de "
   "perméation totale.",
   "K_av > 1 : anomalie ! Le soluté est retenu par une interaction non stérique (électrostatique ou "
   "hydrophobe) avec la matrice du gel.",
 ]),
 ("h3", "5.3 Droite de calibration et détermination de la masse molaire"),
 ("p", "Dans le domaine de fractionnement, le volume d'élution varie linéairement avec le logarithme "
       "décimal de la masse molaire. On établit donc une droite d'étalonnage en injectant une série "
       "de standards de masses connues."),
 ("eq", "log₁₀ M = a − b · V_e        (forme usuelle, a et b > 0)\n"
        "ou, sous forme normalisée :   log₁₀ M = a' − b' · K_av"),
 ("tab", ("Tableau 5.2 — Standards de calibration usuels en SEC",
   ["Domaine", "Standards", "Masses (kDa)", "Remarque"],
   [["Protéines globulaires", "Thyroglobuline, Ferritine, Aldolase, Albumine (BSA), Ovalbumine, "
     "Anhydrase carbonique, Ribonucléase A, Aprotinine", "669 · 440 · 158 · 66 · 44 · 29 · 13,7 · 6,5",
     "calibration relative — suppose une forme globulaire"],
    ["Dextrans", "séries T-10 à T-2000", "10 à 2 000", "polysaccharides, standards de perméation"],
    ["Polystyrènes (GPC organique)", "séries étalonnées", "0,5 à 5 000", "en THF ou toluène, "
     "polymères de synthèse"],
    ["Polyéthylèneglycols / PEO", "séries étalonnées", "0,2 à 1 000", "milieu aqueux"],
    ["Marqueurs de volumes", "Blue Dextran 2000 (V₀) · acétone ou NaN₃ (Vt)", "—", "à injecter "
     "systématiquement"]])),
 ("fig", "fig06_sec_calibration"),
 ("attention", "La calibration par standards globulaires donne une masse relative, jamais absolue. "
               "Une protéine allongée (collagène, fibrinogène) ou intrinsèquement désordonnée "
               "présente un volume hydrodynamique bien supérieur à celui d'une globulaire de même "
               "masse : elle sort trop tôt et sa masse apparente peut être surestimée d'un facteur 2 "
               "à 3. Seule la détection par diffusion de lumière multi-angles (SEC-MALS) fournit une "
               "masse absolue, indépendante de la forme."),
 ("h3", "5.4 Masses moyennes et indice de polydispersité"),
 ("p", "Un polymère ou une préparation protéique n'est pas monodisperse : il faut décrire la "
       "distribution des masses. À partir du chromatogramme découpé en tranches i d'aire hᵢ et de "
       "masse Mᵢ, on calcule trois moyennes."),
 ("eq", "M_n = Σ(hᵢ) / Σ(hᵢ/Mᵢ)        (moyenne en nombre)\n"
        "M_w = Σ(hᵢ·Mᵢ) / Σ(hᵢ)        (moyenne en masse)\n"
        "Ð = I_p = M_w / M_n ≥ 1       (indice de polydispersité)"),
 ("tab", ("Tableau 5.3 — Interprétation de l'indice de polydispersité",
   ["Valeur de Ð", "Nature de l'échantillon", "Exemple"],
   [["Ð = 1,00", "strictement monodisperse", "protéine pure, oligonucléotide de synthèse"],
    ["1,0 < Ð < 1,1", "quasi monodisperse", "anticorps monoclonal de qualité pharmaceutique"],
    ["1,1 < Ð < 1,5", "faible dispersité", "polymère de synthèse contrôlée, PEGylation homogène"],
    ["1,5 < Ð < 3", "dispersité modérée", "polysaccharide naturel, dextran commercial"],
    ["Ð > 3", "forte dispersité", "produit de dégradation, lignine, hydrolysat"]])),
 ("h3", "5.5 Application majeure en biopharmacie : la détection des agrégats"),
 ("p", "L'agrégation des protéines thérapeutiques est un enjeu réglementaire majeur : les agrégats "
       "sont immunogènes et peuvent provoquer des réactions d'hypersensibilité. La SEC analytique "
       "est la méthode de référence — imposée par les pharmacopées — pour quantifier le pourcentage "
       "de HMWS (High Molecular Weight Species) dans un lot d'anticorps monoclonal."),
 ("eq", "% Monomère = 100 × A_monomère / ΣA        % HMWS = 100 × ΣA_agrégats / ΣA"),
 ("puces", [
   "Spécification usuelle pour un anticorps monoclonal commercial : monomère ≥ 95 %, agrégats "
   "≤ 5 %, souvent ≤ 2 % pour une voie intraveineuse.",
   "Le suivi de stabilité impose une mesure à t = 0, 3, 6, 12 et 24 mois, à 5 °C, 25 °C et 40 °C.",
   "Les dimères covalents (ponts disulfure intermoléculaires) se distinguent des dimères non "
   "covalents par une SEC en conditions dénaturantes.",
   "La SEC-MALS couple la séparation à un détecteur de diffusion de lumière multi-angles et à un "
   "réfractomètre : elle donne la masse absolue de chaque espèce et son rayon de giration.",
 ]),
 ("h3", "5.6 Les deux usages de la SEC : analytique et préparative"),
 ("tab", ("Tableau 5.4 — SEC analytique et SEC préparative (dessalage)",
   ["Critère", "SEC analytique (fractionnement)", "SEC de dessalage (group separation)"],
   [["Objectif", "déterminer la masse et le taux d'agrégats", "échanger le tampon, éliminer les sels"],
    ["Gel typique", "Superdex 200, TSKgel G3000SWxl (silice diol)", "Sephadex G-25, colonne PD-10"],
    ["Volume d'échantillon", "≤ 2 % du volume de colonne", "jusqu'à 25–30 % du volume de colonne"],
    ["Résolution requise", "élevée entre espèces proches", "faible : deux populations très "
     "éloignées"],
    ["Durée", "20–40 min", "3–5 min"],
    ["Rendement", "80–95 %", "> 95 %"]])),
 ("protocole", "Mise en œuvre d'une SEC analytique. (1) Équilibrer la colonne avec 2 volumes de "
               "colonne de tampon PBS 1× additionné de 150 à 300 mM de NaCl — le sel est "
               "indispensable pour masquer les interactions électrostatiques résiduelles avec la "
               "matrice. (2) Injecter le Blue Dextran (V₀) puis l'acétone (Vt). (3) Injecter la "
               "série de standards, en groupes de 2 ou 3 masses bien séparées. (4) Tracer "
               "log M = f(Ve) et vérifier R² ≥ 0,99 sur au moins 5 points. (5) Injecter "
               "l'échantillon, volume ≤ 2 % du volume de colonne, concentration ≤ 5 mg·mL⁻¹. "
               "(6) Calculer K_av, lire la masse sur la droite, intégrer les aires et calculer les "
               "pourcentages d'espèces."),
 ("h3", "5.7 Limites, artefacts et bonnes pratiques"),
 ("tab", ("Tableau 5.5 — Artefacts de la SEC et remèdes",
   ["Artefact", "Cause", "Remède"],
   [["Pic plus tardif que Vt (K_av > 1)", "interaction hydrophobe avec la matrice",
     "ajouter 5–10 % d'isopropanol ou augmenter la force ionique"],
    ["Élution anormalement précoce d'une petite protéine", "répulsion électrostatique avec un gel "
     "chargé", "porter le NaCl à 150–300 mM"],
    ["Traînée du pic principal", "adsorption non spécifique, colonne encrassée", "nettoyer selon "
     "protocole (NaOH 0,5 M pour les gels agarose réticulés)"],
    ["Masse apparente surestimée", "protéine allongée ou glycosylée", "confirmer par SEC-MALS ou "
     "AUC"],
    ["Perte de résolution progressive", "compression du lit, colonne vieillie", "vérifier la "
     "hauteur du lit, remplacer la colonne"],
    ["Pic supplémentaire au volume mort", "agrégats ou particules", "filtrer 0,22 µm et "
     "centrifuger l'échantillon avant injection"]])),
 ("attention", "Le volume d'injection en SEC analytique ne doit jamais dépasser 2 % du volume de "
               "colonne : la SEC est la seule technique où la résolution se dégrade "
               "proportionnellement au volume injecté, car il n'existe aucun effet de concentration "
               "en tête de colonne — contrairement à la phase inverse en gradient."),
 ("retenir", "La SEC répond à trois questions : quelle est la masse molaire apparente ? quelle est "
             "la distribution des masses (Mn, Mw, Ð) ? quel est le pourcentage d'agrégats ? "
             "La relation log M = a − b·Ve n'est valable qu'entre V₀ et Vt, et la masse obtenue est "
             "relative aux standards utilisés."),
]),

# ---------------------------------------------------------------- CHAPITRE 6
(6, "Chromatographie d'affinité : IMAC, immunoaffinité et étiquettes de purification", [
 ("h3", "6.1 Principe de la reconnaissance biospécifique"),
 ("p", "La chromatographie d'affinité exploite une interaction non covalente hautement spécifique "
       "entre la molécule cible et un ligand immobilisé sur le support. À la différence de tous les "
       "autres modes chromatographiques, où la séparation résulte d'un continuum d'interactions "
       "faibles, l'affinité fonctionne en tout ou rien : la cible est fixée, tout le reste passe. "
       "Le facteur de purification atteint couramment 100 à 1 000 en une seule étape, contre 3 à 10 "
       "pour un échange d'ions."),
 ("p", "Le cycle comporte invariablement quatre phases : équilibration du support dans le tampon de "
       "fixation, chargement de l'extrait brut, lavage éliminant les protéines non fixées ou "
       "faiblement fixées, puis élution spécifique de la cible par déplacement compétitif, par "
       "modification du pH ou de la force ionique, ou par un agent chaotropique."),
 ("eq", "P + L ⇌ PL        K_D = [P][L] / [PL]\n"
        "Fixation efficace :  K_D ≈ 10⁻⁴ à 10⁻⁸ M   (élution possible)\n"
        "K_D < 10⁻¹⁰ M (biotine-avidine) : élution impossible sans dénaturation"),
 ("cle", "L'affinité optimale n'est pas l'affinité maximale. Un K_D trop faible (interaction trop "
         "forte) rend l'élution impossible dans des conditions non dénaturantes. Le couple "
         "avidine-biotine (K_D ≈ 10⁻¹⁵ M) en est l'exemple canonique : on lui préfère la "
         "monomeric avidine ou la streptavidine mutée (K_D ≈ 10⁻⁷ M), éluable par la biotine libre."),
 ("h3", "6.2 IMAC : chromatographie d'affinité pour les ions métalliques immobilisés"),
 ("p", "L'IMAC (Immobilized Metal Affinity Chromatography) est de loin la technique la plus "
       "utilisée en biologie moléculaire pour purifier une protéine recombinante. Le support porte "
       "un chélatant — acide nitrilotriacétique (NTA, tétradentate) ou acide iminodiacétique (IDA, "
       "tridentate) — qui immobilise un cation métallique divalent de transition, le plus souvent "
       "Ni²⁺. Les positions de coordination libres du métal fixent les noyaux imidazole des "
       "histidines."),
 ("p", "La protéine d'intérêt est produite en fusion avec une étiquette poly-histidine (His-Tag) de "
       "six à dix résidus, placée en N-terminal ou en C-terminal. Cette étiquette, courte et peu "
       "chargée, perturbe rarement le repliement ou l'activité de la protéine."),
 ("fig", "fig07_affinite_his_tag"),
 ("tab", ("Tableau 6.1 — Ions métalliques et supports d'IMAC",
   ["Support", "Métal", "Affinité", "Sélectivité", "Usage"],
   [["Ni-NTA", "Ni²⁺", "forte", "moyenne", "standard universel pour His-Tag ; capacité 5–50 mg/mL"],
    ["Co-TALON (carboxyméthylaspartate)", "Co²⁺", "modérée", "élevée", "pureté supérieure, élution "
     "à 150 mM d'imidazole, capacité plus faible"],
    ["Cu-IDA", "Cu²⁺", "très forte", "faible", "capture de protéines riches en His sans étiquette"],
    ["Zn-IDA", "Zn²⁺", "faible", "moyenne", "protéines sensibles, conditions douces"],
    ["Fe³⁺ / TiO₂ (IMAC-Fe)", "Fe³⁺", "phosphospécifique", "élevée", "enrichissement de "
     "phosphopeptides en protéomique"]])),
 ("protocole", "Purification His-Tag sur Ni-NTA (protocole natif de référence). "
               "(1) Équilibrer la résine avec le tampon de fixation : phosphate de sodium 50 mM "
               "pH 8,0, NaCl 300 mM, imidazole 10 mM. Les 10 mM d'imidazole sont essentiels : ils "
               "bloquent les histidines de surface des protéines contaminantes. "
               "(2) Charger le lysat clarifié (centrifugation 20 min à 20 000 g, filtration 0,45 µm) "
               "à débit lent : 0,5 à 1 mL·min⁻¹ pour laisser le temps à l'interaction de s'établir. "
               "(3) Laver avec 10 à 20 volumes de colonne du même tampon contenant 20 à 40 mM "
               "d'imidazole. (4) Éluer par un gradient par paliers : 100, 250 puis 500 mM "
               "d'imidazole ; collecter des fractions de 1 mL. (5) Analyser toutes les fractions par "
               "SDS-PAGE et dosage protéique. (6) Dessaler immédiatement (SEC G-25 ou dialyse) pour "
               "éliminer l'imidazole, qui absorbe fortement à 280 nm et déstabilise de nombreuses "
               "protéines."),
 ("attention", "Trois incompatibilités absolues de l'IMAC. L'EDTA et l'EGTA arrachent le nickel de "
               "son chélatant : la colonne est décapée et la protéine perdue. Le DTT et le "
               "β-mercaptoéthanol au-delà de 1 mM réduisent le Ni²⁺ : utiliser le TCEP jusqu'à 5 mM. "
               "Enfin, les concentrations élevées de citrate ou de glycine complexent le métal. "
               "Vérifier systématiquement la composition du tampon de lyse avant chargement."),
 ("h3", "6.3 Autres étiquettes d'affinité"),
 ("tab", ("Tableau 6.2 — Étiquettes de purification et systèmes d'affinité associés",
   ["Étiquette", "Taille", "Ligand immobilisé", "Élution", "Particularités"],
   [["His₆–His₁₀", "0,8–1,4 kDa", "Ni-NTA, Co-TALON", "imidazole 250–500 mM ou pH 4,5",
     "peu intrusive ; compatible dénaturant (urée 8 M)"],
    ["GST (glutathion-S-transférase)", "26 kDa", "glutathion réduit immobilisé",
     "glutathion réduit 10–20 mM", "améliore la solubilité ; étiquette volumineuse à cliver"],
    ["MBP (Maltose Binding Protein)", "42 kDa", "amylose réticulé", "maltose 10 mM",
     "excellent chaperon de solubilité ; très volumineuse"],
    ["FLAG (DYKDDDDK)", "1 kDa", "anticorps monoclonal M1/M2 anti-FLAG", "peptide FLAG 100 µg/mL "
     "ou EDTA (M1)", "élution très douce ; support coûteux"],
    ["Strep-tag II (WSHPQFEK)", "1 kDa", "Strep-Tactin", "desthiobiotine 2,5 mM",
     "élution très douce, support régénérable, haute pureté"],
    ["HA / c-Myc", "1,1 kDa", "anticorps monoclonal", "peptide compétiteur ou pH acide",
     "surtout pour la détection et l'immunoprécipitation"],
    ["SUMO", "11 kDa", "Ni-NTA (contient His)", "clivage par la protéase SUMO (Ulp1)",
     "clivage laissant la protéine native sans résidu surnuméraire"]])),
 ("h3", "6.4 Immunoaffinité et protéines A, G, L"),
 ("p", "L'immunoaffinité utilise un anticorps immobilisé pour capturer son antigène, ou "
       "réciproquement une protéine bactérienne de liaison aux immunoglobulines pour capturer des "
       "anticorps. C'est la technologie de purification des anticorps monoclonaux thérapeutiques, "
       "opérée à l'échelle de plusieurs centaines de litres."),
 ("tab", ("Tableau 6.3 — Ligands de capture des immunoglobulines",
   ["Ligand", "Origine", "Se lie à", "Ne se lie pas à", "Élution"],
   [["Protéine A", "Staphylococcus aureus", "IgG humaines 1, 2, 4 ; IgG lapin ; fragment Fc",
     "IgG3 humaine, IgG1 souris (faiblement)", "glycine-HCl pH 2,5–3,0"],
    ["Protéine G", "Streptococcus", "toutes sous-classes d'IgG, y compris IgG3 et IgG murines",
     "IgM, IgA", "glycine-HCl pH 2,5"],
    ["Protéine L", "Peptostreptococcus magnus", "chaînes légères kappa (IgG, IgM, IgA, Fab, scFv)",
     "chaînes lambda", "glycine-HCl pH 2,0–2,5"],
    ["Protéine A/G recombinante", "chimère", "spectre le plus large", "—", "glycine-HCl pH 2,5"]])),
 ("attention", "L'élution acide (glycine-HCl pH 2,5) doit être immédiatement neutralisée en "
               "recueillant les fractions dans 1/10 de volume de Tris-HCl 1 M pH 9,0. Un anticorps "
               "laissé plus de quelques minutes à pH 2,5 s'agrège irréversiblement : c'est la "
               "première cause de perte de rendement en purification d'IgG."),
 ("h3", "6.5 Système avidine-biotine"),
 ("p", "L'interaction entre la streptavidine (tétramère de 53 kDa d'origine bactérienne) et la "
       "biotine (vitamine B8, 244 g·mol⁻¹) est l'interaction non covalente la plus forte connue en "
       "biologie, avec un K_D de l'ordre de 10⁻¹⁵ M. Elle résiste au pH extrême, aux détergents et "
       "à 8 M d'urée."),
 ("puces", [
   "Usage en capture irréversible : immobilisation d'un partenaire pour un pull-down, capture "
   "d'ADN biotinylé sur billes magnétiques, criblage d'interactomes.",
   "Élution impossible en conditions natives : on dénature à 95 °C dans du SDS, ou on clive un "
   "espaceur disulfure introduit entre la biotine et la cible.",
   "Alternatives éluables : monomeric avidine (K_D ≈ 10⁻⁷ M, élution par biotine 2 mM) et "
   "Strep-Tactin (élution par desthiobiotine 2,5 mM).",
 ]),
 ("h3", "6.6 Bilan de purification : rendement, activité spécifique, facteur de purification"),
 ("p", "Toute purification doit être documentée par un tableau de bilan quantitatif, étape par "
       "étape. C'est un attendu systématique du compte rendu de TP et de tout rapport professionnel."),
 ("eq", "Activité spécifique AS = activité totale (U) / protéines totales (mg)   [U·mg⁻¹]\n"
        "Facteur de purification FP = AS_étape / AS_extrait brut\n"
        "Rendement Y (%) = 100 × activité totale_étape / activité totale_extrait brut"),
 ("tab", ("Tableau 6.4 — Exemple de bilan de purification d'une enzyme recombinante His-Tag",
   ["Étape", "Volume (mL)", "Protéines (mg)", "Activité (U)", "AS (U/mg)", "FP", "Rdt (%)"],
   [["Lysat clarifié", "50", "425", "3 400", "8,0", "1,0", "100"],
    ["Précipitation (NH₄)₂SO₄ 40–60 %", "12", "168", "3 060", "18,2", "2,3", "90"],
    ["IMAC Ni-NTA", "6", "14,5", "2 610", "180", "22,5", "77"],
    ["SEC Superdex 200", "4", "9,8", "2 250", "230", "28,8", "66"],
    ["Concentration / dialyse", "1,5", "9,1", "2 120", "233", "29,1", "62"]])),
 ("p", "La lecture de ce tableau est un exercice classique : le rendement décroît nécessairement à "
       "chaque étape, tandis que le facteur de purification croît. Une étape qui ferait chuter le "
       "rendement sans augmenter l'activité spécifique doit être supprimée. Ici, l'étape "
       "déterminante est l'IMAC (FP de 2,3 à 22,5) ; la SEC apporte peu de purification "
       "supplémentaire mais élimine les agrégats et échange le tampon."),
 ("retenir", "La chromatographie d'affinité est la seule technique offrant un facteur de "
             "purification de deux à trois ordres de grandeur en une étape. Elle se conçoit toujours "
             "en trois temps : capture (affinité), polissage intermédiaire (échange d'ions), "
             "finition (SEC). Ce triptyque « capture — intermédiaire — polishing » est le standard "
             "industriel de la purification des biomédicaments."),
]),

# ---------------------------------------------------------------- CHAPITRE 7
(7, "Chromatographie en phase gazeuse (CPG/GC) : colonnes, injecteurs, détecteurs, dérivatisation", [
 ("h3", "7.1 Principe et domaine d'application"),
 ("p", "En chromatographie en phase gazeuse, la phase mobile est un gaz inerte — le gaz vecteur — "
       "qui n'interagit pas avec les solutés : contrairement à la LC, la phase mobile ne participe "
       "pas à la sélectivité, elle ne fait que transporter. Toute la sélectivité provient de la "
       "phase stationnaire et de la température. L'échantillon doit être volatil et thermiquement "
       "stable : c'est la contrainte structurante de la technique."),
 ("p", "En pratique, la CPG traite les composés de masse molaire inférieure à environ 600 g·mol⁻¹ "
       "et de point d'ébullition inférieur à 400 °C : solvants résiduels, esters méthyliques "
       "d'acides gras, huiles essentielles et terpènes, stéroïdes dérivés, pesticides "
       "organochlorés, alcools et dopants, gaz du sang, composés organiques volatils. Les protéines, "
       "les acides nucléiques et les sucres non dérivés en sont exclus."),
 ("tab", ("Tableau 7.1 — Gaz vecteurs : propriétés comparées",
   ["Gaz", "Efficacité optimale", "Vitesse optimale", "Sécurité", "Compatibilité MS", "Remarque"],
   [["Hélium", "excellente", "20–30 cm·s⁻¹", "inerte", "excellente", "référence historique ; coût "
     "et pénurie croissants"],
    ["Hydrogène", "la meilleure (courbe très plate)", "40–60 cm·s⁻¹", "explosif : détecteur de fuite "
     "obligatoire", "bonne (générateur requis)", "analyses rapides, produit sur place"],
    ["Azote", "médiocre au-delà de u_opt", "10–15 cm·s⁻¹", "inerte", "non recommandée", "économique, "
     "analyses lentes uniquement"]])),
 ("h3", "7.2 Colonnes capillaires et phases stationnaires"),
 ("p", "La colonne capillaire en silice fondue, gainée de polyimide, a supplanté les colonnes "
       "remplies. Elle mesure 15 à 60 m de long, 0,10 à 0,53 mm de diamètre interne, et sa paroi "
       "interne est revêtue d'un film de phase stationnaire de 0,1 à 5 µm d'épaisseur. Sa très "
       "grande efficacité — 100 000 plateaux et plus — provient de l'absence de terme A (pas de "
       "remplissage, donc pas de chemins multiples) : l'équation de van Deemter s'y réduit à la "
       "forme de Golay, H = B/u + C·u."),
 ("tab", ("Tableau 7.2 — Phases stationnaires capillaires usuelles",
   ["Désignation", "Composition", "Polarité", "Tmax", "Applications"],
   [["DB-1 / HP-1 / SPB-1", "100 % diméthylpolysiloxane", "apolaire", "325 °C", "hydrocarbures, "
     "solvants, screening général"],
    ["DB-5 / HP-5MS / Rtx-5", "5 % phényl - 95 % méthylpolysiloxane", "faiblement apolaire", "350 °C",
     "phase la plus utilisée : pesticides, drogues, GC-MS"],
    ["DB-17 / HP-50+", "50 % phényl - 50 % méthylpolysiloxane", "moyennement polaire", "320 °C",
     "stéroïdes, médicaments, triglycérides"],
    ["DB-WAX / Carbowax / HP-INNOWax", "polyéthylèneglycol (PEG)", "polaire", "250 °C",
     "acides gras libres, alcools, arômes, huiles essentielles"],
    ["DB-FFAP", "PEG modifié à l'acide nitrotéréphtalique", "très polaire", "250 °C", "acides gras "
     "libres, acides organiques"],
    ["SP-2560 / CP-Sil 88", "cyanopropylpolysiloxane 100 %", "très polaire", "250 °C",
     "isomères cis/trans des acides gras (FAME)"],
    ["Cyclodextrine greffée (Rt-βDEXsm)", "β-cyclodextrine dans polysiloxane", "chirale", "230 °C",
     "énantiomères volatils, terpènes"]])),
 ("cle", "Règle du choix de la colonne : « qui se ressemble s'assemble ». On sépare des composés "
         "apolaires sur une phase apolaire (DB-1, DB-5, élution par ordre de point d'ébullition) et "
         "des composés polaires sur une phase polaire (DB-WAX, élution selon la polarité). "
         "L'épaisseur du film gouverne la rétention : film épais (1–5 µm) pour les composés très "
         "volatils, film mince (0,1–0,25 µm) pour les composés lourds."),
 ("h3", "7.3 Programmation de température"),
 ("p", "En CPG, la température joue le rôle que joue la composition de la phase mobile en LC : c'est "
       "le levier de la force éluante. Une élévation de 20 à 30 °C divise approximativement k' par "
       "deux. L'analyse isotherme convient à des mélanges homogènes ; dès que la gamme de points "
       "d'ébullition s'étend, on programme une rampe de température."),
 ("puces", [
   "Palier initial (2 à 5 min à 40–60 °C) : refocalise les composés volatils en tête de colonne, "
   "indispensable en injection splitless.",
   "Rampe (3 à 20 °C·min⁻¹) : compresse les pics et étale la séparation. Une rampe lente améliore "
   "la résolution mais allonge l'analyse ; une rampe de 10 °C·min⁻¹ est un bon point de départ.",
   "Palier final à Tmax de la colonne : élue les composés lourds et nettoie la colonne.",
   "Le saignement de colonne (column bleed) — dégradation lente de la phase stationnaire — croît "
   "exponentiellement avec la température et se manifeste par une montée de la ligne de base en fin "
   "de rampe. En GC-MS, il produit les ions caractéristiques m/z 207, 281 et 355.",
 ]),
 ("h3", "7.4 Modes d'injection"),
 ("p", "L'injecteur doit vaporiser instantanément l'échantillon liquide et le transférer en tête de "
       "colonne sous forme d'une bande étroite. C'est l'organe le plus critique de la chaîne : la "
       "majorité des problèmes de discrimination, de traînée et de non-répétabilité y trouvent leur "
       "origine."),
 ("fig", "fig08_gc_injecteur"),
 ("tab", ("Tableau 7.3 — Modes d'injection en CPG",
   ["Mode", "Principe", "Rapport de split", "Concentration adaptée", "Avantages / limites"],
   [["Split", "une fraction seulement entre en colonne, le reste est évacué", "1:10 à 1:500",
     "> 10 mg·L⁻¹", "bande étroite, pas de surcharge ; perte de sensibilité, risque de "
     "discrimination des composés lourds"],
    ["Splitless", "vanne de split fermée 0,5–2 min : tout l'échantillon entre", "—",
     "< 1 mg·L⁻¹ (traces)", "sensibilité maximale ; exige un effet de solvant et un palier initial "
     "froid, sinon pics larges"],
    ["On-column", "l'aiguille dépose le liquide directement dans la colonne", "—", "traces, "
     "composés thermolabiles", "aucune discrimination ni dégradation thermique ; exige des "
     "échantillons très propres"],
    ["PTV (Programmed Temperature Vaporizer)", "injecteur programmable en température", "variable",
     "large gamme", "grands volumes (jusqu'à 100 µL), élimination du solvant ; complexe"],
    ["Headspace statique", "analyse de la phase gazeuse en équilibre au-dessus de l'échantillon",
     "—", "volatils en matrice sale", "aucune préparation ; limité aux composés très volatils"],
    ["SPME", "fibre adsorbante exposée à l'échantillon puis désorbée dans l'injecteur", "—",
     "traces de volatils et semi-volatils", "sans solvant, préconcentration ; fibre fragile et "
     "coûteuse"]])),
 ("attention", "La discrimination à l'injection split est un biais systématique majeur : les "
               "composés à point d'ébullition élevé se vaporisent moins bien et sont "
               "sous-représentés dans la fraction transférée. Elle se corrige par un insert "
               "(liner) garni de laine de verre désactivée, une température d'injecteur suffisante "
               "(Téb du composé le plus lourd + 50 °C) et, surtout, par l'emploi d'un étalon interne "
               "de volatilité voisine de celle des analytes."),
 ("h3", "7.5 Détecteurs en CPG"),
 ("tab", ("Tableau 7.4 — Détecteurs de chromatographie en phase gazeuse",
   ["Détecteur", "Principe", "Sélectivité", "LD typique", "Linéarité", "Application type"],
   [["FID (ionisation de flamme)", "combustion H₂/air, ions carbonés collectés", "quasi universel "
     "pour les composés carbonés", "1–10 pg C·s⁻¹", "7 décades", "détecteur de référence : "
     "hydrocarbures, FAME, alcools"],
    ["TCD (catharomètre)", "conductivité thermique différentielle", "universel, non destructif",
     "1–10 ng", "5 décades", "gaz permanents, eau, CO₂"],
    ["ECD (capture d'électrons)", "capture par les composés électronégatifs (⁶³Ni)",
     "halogènes, nitro, peroxydes", "0,01–1 pg", "4 décades", "pesticides organochlorés, PCB, "
     "dioxines"],
    ["NPD / TSD (azote-phosphore)", "billet de rubidium chauffé", "N et P", "0,1–1 pg", "4 décades",
     "pesticides organophosphorés, médicaments azotés"],
    ["FPD (photométrie de flamme)", "émission de S₂* à 394 nm ou HPO* à 526 nm", "S et P",
     "1–10 pg", "3 décades", "composés soufrés, arômes"],
    ["MS (quadripôle, EI 70 eV)", "ionisation par impact électronique, spectre de fragmentation",
     "structurale (identification par bibliothèque)", "0,1–10 pg", "5 décades", "identification NIST, "
     "toxicologie, dopage"]])),
 ("h3", "7.6 Dérivatisation : rendre analysable l'inanalysable"),
 ("p", "Une molécule polaire, ionique ou peu volatile — acide aminé, sucre, acide gras libre, "
       "stéroïde hydroxylé — ne peut être injectée telle quelle en CPG : elle s'adsorbe, traîne ou "
       "se dégrade. La dérivatisation la transforme chimiquement en un dérivé volatil et "
       "thermostable en masquant les fonctions polaires (–OH, –COOH, –NH₂, –SH)."),
 ("tab", ("Tableau 7.5 — Principales réactions de dérivatisation en CPG",
   ["Type", "Réactif", "Fonctions visées", "Conditions", "Application"],
   [["Silylation", "BSTFA (+ 1 % TMCS), MSTFA, TMSI", "–OH, –COOH, –NH, –SH", "60–80 °C, 30–60 min, "
     "milieu strictement anhydre", "stéroïdes, sucres, métabolites, acides organiques"],
    ["Méthylation", "BF₃/méthanol, TMSH, diazométhane", "–COOH", "60–100 °C, 10–30 min",
     "esters méthyliques d'acides gras (FAME) — analyse lipidique de référence"],
    ["Acylation", "anhydride trifluoroacétique (TFAA), PFPA, HFBA", "–OH, –NH₂", "60 °C, 20 min",
     "amines, amphétamines ; augmente fortement la réponse ECD"],
    ["Alkylation / estérification", "iodure de méthyle, alcool + catalyseur acide", "–COOH, –OH",
     "reflux", "acides organiques, phénols"],
    ["Oximation préalable", "chlorhydrate de méthoxyamine en pyridine", "cétones et aldéhydes",
     "37 °C, 90 min", "stabilise les sucres réducteurs avant silylation (métabolomique)"]])),
 ("protocole", "Silylation type d'un extrait de métabolites (métabolomique GC-MS). "
               "(1) Évaporer l'extrait à sec sous flux d'azote — la moindre trace d'eau détruit le "
               "réactif silylant. (2) Ajouter 50 µL de méthoxyamine à 20 mg·mL⁻¹ dans la pyridine, "
               "incuber 90 min à 37 °C sous agitation (oximation des fonctions carbonyle). "
               "(3) Ajouter 80 µL de BSTFA + 1 % TMCS, incuber 30 min à 70 °C. (4) Laisser revenir "
               "à température ambiante, transférer en flacon à insert conique. (5) Injecter dans "
               "les 24 heures : les dérivés triméthylsilylés s'hydrolysent lentement à l'humidité "
               "ambiante."),
 ("h3", "7.7 Indices de rétention de Kováts"),
 ("p", "Le temps de rétention brut n'est pas transférable d'un laboratoire à l'autre. L'indice de "
       "rétention de Kováts normalise la rétention d'un composé par rapport à une série homologue "
       "de n-alcanes injectés dans les mêmes conditions : par convention, l'indice d'un n-alcane à "
       "n atomes de carbone vaut 100 n."),
 ("eq", "Isotherme :  I = 100 × [ n + (log t'_R(x) − log t'_R(n)) / (log t'_R(n+1) − log t'_R(n)) ]\n"
        "Programmé :  I = 100 × [ n + (t_R(x) − t_R(n)) / (t_R(n+1) − t_R(n)) ]"),
 ("p", "L'indice de Kováts, associé au spectre de masse, constitue le double critère "
       "d'identification exigé en toxicologie et en analyse de dopage : concordance du spectre avec "
       "la bibliothèque NIST (score ≥ 800) ET concordance de l'indice de rétention à ± 10 unités."),
 ("retenir", "La CPG se conçoit en cinq décisions : la molécule est-elle volatile (sinon, "
             "dérivatiser) ? quelle polarité de phase (comme le soluté) ? quel mode d'injection "
             "(split pour concentré, splitless pour traces) ? quel programme de température ? quel "
             "détecteur (FID universel, ECD pour halogénés, MS pour identifier) ?"),
]),

# ---------------------------------------------------------------- CHAPITRE 8
(8, "Couplage LC-MS/MS : sources d'ionisation, triple quadripôle, MRM et validation ICH Q2(R1)", [
 ("h3", "8.1 Architecture générale d'un couplage LC-MS"),
 ("p", "Le couplage entre chromatographie liquide et spectrométrie de masse a longtemps buté sur une "
       "incompatibilité fondamentale : la LC délivre un liquide à pression atmosphérique, la MS "
       "exige des ions en phase gazeuse sous vide poussé (10⁻⁵ à 10⁻⁷ mbar). Les sources "
       "d'ionisation à pression atmosphérique (API), développées à partir des années 1980, ont levé "
       "cet obstacle et valu le prix Nobel de chimie 2002 à John Fenn pour l'électronébulisation."),
 ("p", "Une chaîne LC-MS/MS comporte quatre étages : la séparation chromatographique, la source "
       "d'ionisation, l'analyseur de masse (ou les analyseurs en tandem) et le détecteur "
       "multiplicateur d'électrons, l'ensemble étant piloté par un système de vide différentiel."),
 ("h3", "8.2 Sources d'ionisation à pression atmosphérique"),
 ("p", "L'électronébulisation (ESI) est la source de très loin la plus employée en biochimie. "
       "L'effluent chromatographique traverse un capillaire porté à 3 à 5 kV. Le champ électrique "
       "intense déforme le ménisque en cône de Taylor, d'où sont émises des gouttelettes chargées. "
       "Sous l'effet d'un gaz de désolvatation chauffé, le solvant s'évapore, la densité de charge "
       "augmente jusqu'à la limite de Rayleigh, et les gouttelettes explosent en cascade "
       "(explosions coulombiennes) jusqu'à libérer les ions désolvatés."),
 ("eq", "Limite de Rayleigh :  q²_Rayleigh = 8π² · ε₀ · γ · D³\n"
        "Ion pseudo-moléculaire :  [M+H]⁺ (positif)  ·  [M−H]⁻ (négatif)  ·  [M+nH]ⁿ⁺ (protéines)"),
 ("fig", "fig09_esi_source"),
 ("puces", [
   "L'ESI est une ionisation douce : elle produit essentiellement l'ion pseudo-moléculaire, avec "
   "peu ou pas de fragmentation. C'est un avantage pour la quantification, un inconvénient pour "
   "l'élucidation structurale — d'où le recours à la fragmentation en tandem.",
   "L'ESI produit des ions multichargés pour les macromolécules : une protéine de 50 000 Da "
   "apparaît à m/z 1 000 sous la charge +50, ce qui la rend accessible à un analyseur de gamme "
   "m/z limitée. La déconvolution du spectre restitue la masse exacte.",
   "Mode positif : molécules basiques (amines, alcaloïdes, peptides) — phase mobile acidifiée à "
   "0,1 % d'acide formique.",
   "Mode négatif : molécules acides (acides carboxyliques, phénols, sulfates, phosphates) — phase "
   "mobile neutre ou légèrement basique (acétate d'ammonium, 0,01 % d'ammoniaque).",
 ]),
 ("p", "L'ionisation chimique à pression atmosphérique (APCI) constitue l'alternative pour les "
       "composés peu ou pas polaires. L'effluent y est d'abord totalement vaporisé à 350–500 °C, "
       "puis ionisé en phase gazeuse par une décharge corona qui produit des ions réactifs à partir "
       "du solvant et de l'azote. L'APCI tolère mieux les débits élevés (jusqu'à 2 mL·min⁻¹) et est "
       "moins sensible aux effets de matrice, mais elle est inadaptée aux composés thermolabiles."),
 ("tab", ("Tableau 8.1 — Choix de la source d'ionisation",
   ["Source", "Polarité de l'analyte", "Masse molaire", "Débit LC admis", "Thermolabilité", "Exemples"],
   [["ESI", "polaire à ionique", "100 à > 100 000 Da", "1 µL·min⁻¹ à 1 mL·min⁻¹", "compatible",
     "peptides, protéines, médicaments, métabolites"],
    ["APCI", "faiblement polaire à apolaire", "< 1 500 Da", "0,2 à 2 mL·min⁻¹", "déconseillée",
     "stéroïdes, vitamines liposolubles, PAH"],
    ["APPI (photo-ionisation)", "apolaire, aromatique", "< 1 000 Da", "0,2 à 1 mL·min⁻¹",
     "moyennement", "hydrocarbures aromatiques, stéroïdes"]])),
 ("attention", "L'effet de matrice est le talon d'Achille de l'ESI : les composés coélués — sels, "
               "phospholipides plasmatiques, polymères — entrent en compétition pour la charge à la "
               "surface des gouttelettes et suppriment (ou parfois exaltent) le signal de l'analyte. "
               "Il se quantifie par le facteur de matrice MF = (réponse en matrice dopée) / (réponse "
               "en solvant), et se corrige par un étalon interne marqué isotopiquement (SIL-IS), "
               "seul capable de subir exactement la même suppression."),
 ("h3", "8.3 Le triple quadripôle et le mode MRM"),
 ("p", "Un quadripôle est constitué de quatre barreaux parallèles auxquels sont appliquées des "
       "tensions continue et alternative radiofréquence. Pour un couple (U, V) donné, seuls les ions "
       "d'un rapport m/z précis suivent une trajectoire stable et traversent l'analyseur : le "
       "quadripôle agit comme un filtre de masse accordable."),
 ("p", "Le triple quadripôle (QqQ) associe en série trois éléments : Q1, premier filtre de masse ; "
       "q2, cellule de collision remplie d'un gaz inerte (argon ou azote à 1–3 mTorr), où les ions "
       "sélectionnés se fragmentent par dissociation induite par collision (CID) ; Q3, second filtre "
       "de masse."),
 ("fig", "fig10_triple_quad"),
 ("tab", ("Tableau 8.2 — Modes d'acquisition d'un triple quadripôle",
   ["Mode", "Q1", "q2", "Q3", "Usage"],
   [["Full scan", "balayage", "transparent", "transparent", "criblage inconnu, détermination de "
     "l'ion précurseur"],
    ["SIM (Selected Ion Monitoring)", "fixe", "transparent", "transparent", "quantification simple "
     "quadripôle, sélectivité moyenne"],
    ["Product ion scan", "fixe (précurseur)", "CID", "balayage", "obtention du spectre de "
     "fragmentation, choix des transitions"],
    ["MRM / SRM", "fixe (précurseur)", "CID", "fixe (fragment)", "QUANTIFICATION de référence : "
     "sélectivité et sensibilité maximales"],
    ["Precursor ion scan", "balayage", "CID", "fixe", "recherche d'une famille partageant un "
     "fragment commun (ex. phosphopeptides m/z 79)"],
    ["Neutral loss scan", "balayage", "CID", "balayage décalé", "recherche d'une perte neutre "
     "commune (ex. −80 Da, sulfates ; −176 Da, glucuronides)"]])),
 ("p", "Le mode MRM (Multiple Reaction Monitoring), aussi noté SRM, est le mode de quantification de "
       "référence en bioanalyse. Sa sélectivité est double : l'ion doit à la fois posséder la masse "
       "du précurseur ET produire par fragmentation un ion fils de masse déterminée. La probabilité "
       "qu'un interférent satisfasse simultanément les deux conditions est très faible, d'où un "
       "rapport signal/bruit exceptionnel — d'où des limites de quantification descendant au "
       "picogramme par millilitre."),
 ("cle", "Toute méthode MRM validée comporte au minimum deux transitions par analyte : une "
         "transition quantifiante (la plus intense) et une transition qualifiante (la seconde). Le "
         "rapport des aires des deux transitions doit rester dans une tolérance de ± 20 à 30 % par "
         "rapport à celui de l'étalon : c'est le critère d'identification réglementaire (décision "
         "2002/657/CE, SANTE/11312/2021)."),
 ("tab", ("Tableau 8.3 — Exemples de transitions MRM en bioanalyse",
   ["Analyte", "Mode", "Précurseur m/z", "Fragment quanti.", "Fragment quali.", "Énergie de collision"],
   [["Caféine", "ESI+", "195,1", "138,1", "110,1", "20 eV / 25 eV"],
    ["Paracétamol", "ESI+", "152,1", "110,1", "93,1", "18 eV / 25 eV"],
    ["Cortisol", "ESI+", "363,2", "121,1", "97,1", "25 eV / 30 eV"],
    ["Testostérone", "ESI+", "289,2", "97,1", "109,1", "25 eV / 28 eV"],
    ["Vitamine D3 (25-OH)", "ESI+", "401,3", "159,1", "365,3", "20 eV / 12 eV"],
    ["Acide salicylique", "ESI−", "137,0", "93,0", "65,0", "18 eV / 30 eV"],
    ["Caféine-d₉ (étalon interne)", "ESI+", "204,1", "144,1", "—", "20 eV"]])),
 ("h3", "8.4 Optimisation d'une méthode MRM"),
 ("num", [
   "Infusion directe du standard pur (10 µg·mL⁻¹) à la seringue et acquisition en full scan pour "
   "identifier l'ion précurseur et choisir la polarité.",
   "Optimisation des paramètres de source et de l'énergie du cône (declustering potential) pour "
   "maximiser l'intensité du précurseur.",
   "Acquisition en product ion scan à plusieurs énergies de collision (5 à 50 eV) pour cartographier "
   "les fragments.",
   "Sélection des deux fragments les plus intenses et les plus spécifiques — éviter les pertes "
   "banales comme celle d'une molécule d'eau (−18), peu discriminantes.",
   "Optimisation individuelle de l'énergie de collision de chaque transition.",
   "Définition des fenêtres d'acquisition temporelles (scheduled MRM) pour maximiser le temps de "
   "résidence sur chaque transition et donc le rapport signal/bruit.",
 ]),
 ("h3", "8.5 Validation d'une méthode analytique selon l'ICH Q2(R1)"),
 ("p", "La ligne directrice ICH Q2(R1), reprise par les pharmacopées européenne et américaine, "
       "définit les caractéristiques de performance à démontrer avant toute utilisation d'une "
       "méthode analytique en contexte réglementé. La révision ICH Q2(R2) de 2023 en actualise les "
       "modalités sans en modifier les principes."),
 ("tab", ("Tableau 8.4 — Critères de validation ICH Q2(R1) et acceptations usuelles",
   ["Critère", "Définition", "Protocole", "Critère d'acceptation courant"],
   [["Spécificité / sélectivité", "aptitude à mesurer l'analyte sans interférence",
     "analyse de blancs de matrice (n ≥ 6 sources), pureté de pic DAD, deux transitions MRM",
     "aucun pic interférent > 20 % de la LQ"],
    ["Linéarité", "proportionnalité du signal à la concentration",
     "≥ 5 niveaux, 3 répétitions, sur 80–120 % de la cible", "R² ≥ 0,995 ; résidus < 15 % ; "
     "ordonnée non significative"],
    ["Domaine (range)", "intervalle où linéarité, justesse et fidélité sont démontrées",
     "borné par la LQ et le dernier point linéaire", "80–120 % du dosage ; LQ à 120 % en impuretés"],
    ["Justesse (exactitude)", "écart entre la valeur mesurée et la valeur vraie",
     "9 déterminations sur 3 niveaux (n = 3 × 3), échantillons dopés", "recouvrement 98–102 % "
     "(dosage) ; 80–120 % (traces)"],
    ["Fidélité — répétabilité", "dispersion intra-jour, même opérateur, même appareil",
     "n = 6 à 100 % ou n = 9 sur 3 niveaux", "CV ≤ 1 % (dosage) ; ≤ 5 % (impuretés) ; ≤ 15 % "
     "(bioanalyse)"],
    ["Fidélité intermédiaire", "dispersion inter-jours, inter-opérateurs, inter-appareils",
     "plan à 2 jours × 2 opérateurs minimum", "CV ≤ 2 % (dosage) ; ≤ 15 % (bioanalyse)"],
    ["Limite de détection LD", "plus petite quantité détectable", "S/N = 3 ou 3,3 × σ/pente",
     "documentée et vérifiée expérimentalement"],
    ["Limite de quantification LQ", "plus petite quantité quantifiable avec justesse et fidélité",
     "S/N = 10 ou 10 × σ/pente", "justesse 80–120 %, CV ≤ 20 % à la LQ"],
    ["Robustesse", "insensibilité à de petites variations délibérées",
     "plan d'expériences : ± 2 % ACN, ± 0,2 pH, ± 5 °C, ± 5 % débit, 2 lots de colonne",
     "conformité du système maintenue"],
    ["Stabilité", "conservation de l'analyte dans les conditions d'analyse",
     "solutions à t₀, 24 h, 48 h ; cycles gel/dégel ; passeur à 4 °C", "variation ≤ 2 % (dosage) ; "
     "≤ 15 % (bioanalyse)"]])),
 ("eq", "LD = 3,3 × σ / a        LQ = 10 × σ / a\n"
        "σ : écart type de la réponse (résiduel de la droite ou bruit du blanc) · a : pente"),
 ("attention", "L'erreur classique consiste à calculer une LQ par la formule statistique et à ne "
               "jamais la vérifier expérimentalement. L'ICH exige que la LQ soit confirmée par "
               "l'analyse effective d'échantillons à cette concentration, avec démonstration de la "
               "justesse et de la fidélité. Une LQ calculée mais non vérifiée est un motif de "
               "non-conformité en inspection."),
 ("h3", "8.6 Étalonnage interne et correction des effets de matrice"),
 ("p", "En bioanalyse, l'étalonnage externe est insuffisant : la préparation d'échantillon "
       "(précipitation protéique, extraction liquide-liquide, SPE) entraîne des pertes variables, et "
       "l'ionisation subit des suppressions dépendant de la matrice. L'étalon interne compense ces "
       "deux effets à condition d'être ajouté dès la première étape de préparation."),
 ("eq", "Réponse relative R = A_analyte / A_étalon interne\n"
        "R = a · C_analyte + b        (droite d'étalonnage en réponse relative)"),
 ("puces", [
   "Étalon interne idéal : analogue marqué isotopiquement (²H, ¹³C, ¹⁵N) de l'analyte lui-même — "
   "il coélue exactement et subit une suppression identique.",
   "Préférer le marquage ¹³C ou ¹⁵N au marquage ²H : les composés deutérés présentent un léger "
   "effet isotopique chromatographique et peuvent se séparer partiellement de l'analyte.",
   "Le marquage doit comporter au moins 3 unités de masse d'écart pour éviter le recouvrement des "
   "massifs isotopiques.",
   "À défaut, un analogue structural de propriétés voisines peut être utilisé, avec une "
   "démonstration explicite de son adéquation.",
 ]),
 ("retenir", "Le LC-MS/MS en mode MRM avec étalon interne marqué constitue la référence "
             "réglementaire de la quantification de traces en matrice biologique. Sa validation "
             "selon l'ICH Q2(R1) repose sur huit critères ; parmi eux, la spécificité (deux "
             "transitions), la justesse (recouvrement) et la fidélité (CV) sont les plus fréquemment "
             "sanctionnés en inspection."),
]),

# ---------------------------------------------------------------- CHAPITRE 9
(9, "Stratégie analytique : arbre décisionnel, préparation d'échantillon et synthèse comparative", [
 ("h3", "9.1 Poser correctement le problème analytique"),
 ("p", "Le choix d'une technique séparative ne se déduit jamais d'une préférence personnelle ni de "
       "la disponibilité d'un appareil. Il résulte d'une analyse structurée du problème, que l'on "
       "peut formaliser en sept questions posées dans l'ordre."),
 ("num", [
   "Quelle est la NATURE de l'analyte ? Petite molécule (< 1 000 Da), peptide, protéine, acide "
   "nucléique, polymère, ion métallique, énantiomère.",
   "Quelles sont ses PROPRIÉTÉS physico-chimiques ? Masse molaire, logP, pKa, point isoélectrique, "
   "volatilité, thermostabilité, présence d'un chromophore ou d'un fluorophore.",
   "Quelle est la MATRICE ? Solution pure, extrait végétal, plasma, urine, lysat cellulaire, "
   "aliment, effluent. La complexité de la matrice détermine la préparation d'échantillon et le "
   "besoin de sélectivité.",
   "Quel est l'OBJECTIF ? Identifier, quantifier, purifier, contrôler une pureté, suivre une "
   "cinétique, cribler.",
   "Quelle CONCENTRATION attend-on ? Du pourcentage (dosage de principe actif) au picogramme par "
   "millilitre (dopage, résidus). C'est ce paramètre qui commande le choix du détecteur.",
   "Quelles sont les CONTRAINTES ? Nombre d'échantillons par jour, budget, appareils disponibles, "
   "exigences réglementaires (pharmacopée, ICH, accréditation ISO 17025).",
   "Quel niveau de PREUVE est requis ? Une simple identification par CCM peut suffire en interne ; "
   "une expertise judiciaire exige une confirmation LC-MS/MS avec deux transitions et un étalon "
   "interne marqué.",
 ]),
 ("fig", "fig11_arbre_decisionnel"),
 ("h3", "9.2 L'arbre décisionnel technique"),
 ("tab", ("Tableau 9.1 — De l'analyte à la technique séparative",
   ["Nature de l'analyte", "Propriété déterminante", "Technique de choix", "Alternative", "Détecteur"],
   [["Petite molécule apolaire à moyennement polaire", "logP > 0, chromophore",
     "HPLC phase inverse C18", "CCM pour criblage", "UV-DAD"],
    ["Petite molécule très polaire (sucre, acide aminé)", "logP < −1, pas de chromophore",
     "HILIC ou échange d'ions", "GC après dérivatisation", "ELSD, CAD ou MS"],
    ["Molécule volatile et thermostable", "Téb < 400 °C", "CPG capillaire", "SFC", "FID ou MS"],
    ["Molécule non volatile mais dérivable", "fonctions –OH, –COOH, –NH₂", "CPG après silylation "
     "ou méthylation", "LC-MS/MS direct", "MS (EI, bibliothèque NIST)"],
    ["Peptide (< 10 kDa)", "hydrophobie, charge", "RP-HPLC C18 300 Å + TFA ou acide formique",
     "IEC", "UV 214 nm ou MS/MS"],
    ["Protéine — purification", "étiquette, charge, taille", "Affinité (IMAC, protéine A) puis IEC "
     "puis SEC", "précipitation + IEC", "UV 280 nm"],
    ["Protéine — masse et agrégats", "volume hydrodynamique", "SEC", "SEC-MALS, AUC",
     "UV 280 nm + diffusion de lumière"],
    ["Protéine — isoformes et charge", "point isoélectrique", "IEC (Q ou SP)", "isoélectrofocalisation",
     "UV 280 nm"],
    ["Acide nucléique (oligo, ARNm)", "charge très négative", "IEC forte (SAX) ou RP appariement "
     "d'ions", "électrophorèse capillaire", "UV 260 nm"],
    ["Énantiomères", "chiralité", "HPLC ou SFC chirale (polysaccharide)", "CPG chirale "
     "(cyclodextrine)", "UV, dichroïsme circulaire, MS"],
    ["Métal / spéciation", "état d'oxydation, forme chimique", "HPLC-ICP-MS (couplage hyphéné)",
     "IEC-ICP-MS", "ICP-MS"],
    ["Lipides et triglycérides", "pas de chromophore, apolaires", "RP-HPLC ou HTLC", "CPG des FAME",
     "ELSD, CAD ou MS"]])),
 ("h3", "9.3 Préparation de l'échantillon : l'étape la plus souvent négligée"),
 ("p", "On estime que 60 à 80 % des erreurs analytiques prennent naissance avant l'injection. La "
       "préparation d'échantillon poursuit trois objectifs simultanés : rendre l'échantillon "
       "compatible avec le système (élimination des particules et des macromolécules), concentrer "
       "l'analyte, et éliminer les interférents responsables des effets de matrice."),
 ("tab", ("Tableau 9.2 — Techniques de préparation d'échantillon",
   ["Technique", "Principe", "Récupération", "Purification", "Coût", "Usage type"],
   [["Dilution et filtration (dilute-and-shoot)", "dilution puis filtration 0,22 µm", "≈ 100 %",
     "nulle", "très faible", "urine en dopage, boissons, formes pharmaceutiques"],
    ["Précipitation protéique", "ajout de 3 volumes d'ACN ou de MeOH froid, centrifugation",
     "85–95 %", "faible", "faible", "plasma en routine ; laisse les phospholipides"],
    ["Extraction liquide-liquide (LLE)", "partage entre phases aqueuse et organique non miscibles",
     "70–95 %", "bonne", "moyen", "stéroïdes, drogues ; consomme du solvant"],
    ["Extraction en phase solide (SPE)", "rétention sur cartouche puis élution sélective",
     "80–100 %", "excellente", "moyen à élevé", "traces en matrice complexe ; automatisable"],
    ["SPE en ligne / turbulent flow", "colonne de capture couplée en amont", "> 95 %", "excellente",
     "élevé", "haut débit en bioanalyse clinique"],
    ["QuEChERS", "extraction ACN + sels + dSPE", "70–110 %", "bonne", "faible", "résidus de "
     "pesticides dans les aliments (norme EN 15662)"],
    ["Micro-extraction sur phase solide (SPME)", "adsorption sur fibre puis désorption thermique",
     "variable", "bonne", "moyen", "volatils, arômes, headspace GC"],
    ["Ultrafiltration", "membrane à seuil de coupure", "70–95 %", "moyenne", "moyen", "fraction "
     "libre d'un médicament, dessalage rapide"]])),
 ("protocole", "Protocole SPE en phase inverse (C18) — les cinq étapes invariables. "
               "(1) Conditionnement : 2 mL de méthanol pour solvater les chaînes greffées. "
               "(2) Équilibration : 2 mL d'eau ou de tampon de charge — ne jamais laisser la "
               "cartouche s'assécher entre ces deux étapes. (3) Chargement : passer l'échantillon "
               "dilué à faible débit (1 mL·min⁻¹), l'analyte est retenu. (4) Lavage : 2 mL "
               "d'eau/méthanol 95:5 pour éliminer les sels et les interférents polaires sans éluer "
               "l'analyte. (5) Élution : 1 mL de méthanol ou d'acétonitrile ; évaporer sous azote et "
               "reprendre dans la phase mobile initiale — jamais dans un solvant plus fort, sous "
               "peine de déformer les premiers pics."),
 ("h3", "9.4 Quantification : étalonnage externe, interne, ajouts dosés"),
 ("tab", ("Tableau 9.3 — Modes de quantification chromatographique",
   ["Mode", "Principe", "Corrige", "Ne corrige pas", "Quand l'utiliser"],
   [["Étalonnage externe", "droite A = a·C + b sur solutions étalons", "la réponse du détecteur",
     "les pertes de préparation et les effets de matrice", "matrice simple, préparation minimale"],
    ["Étalonnage interne", "rapport A_analyte/A_EI sur la même droite", "volume injecté, pertes, "
     "suppression d'ionisation", "une matrice radicalement différente des étalons", "bioanalyse, "
     "LC-MS/MS, CPG"],
    ["Ajouts dosés", "dopage croissant de l'échantillon lui-même, extrapolation",
     "l'effet de matrice de CET échantillon", "les pertes antérieures à l'ajout", "matrice "
     "complexe unique, absence de matrice blanche"],
    ["Normalisation interne (aire %)", "aire du pic / somme des aires", "les variations de volume "
     "injecté", "les différences de coefficient de réponse", "profil d'impuretés, composition "
     "relative"]])),
 ("eq", "Étalonnage externe :   C_éch = (A_éch − b) / a × facteur de dilution\n"
        "Ajouts dosés :         C_éch = |b/a| × (V_final/V_échantillon)  (extrapolation à A = 0)"),
 ("h3", "9.5 Diagnostic des anomalies chromatographiques"),
 ("tab", ("Tableau 9.4 — Guide de dépannage en HPLC",
   ["Symptôme", "Causes probables", "Vérifications et corrections"],
   [["Pression trop élevée / croissante", "précolonne ou fritté colmaté, phase mobile trop "
     "visqueuse, tampon précipité", "retirer la précolonne et remesurer ; rincer à l'eau puis au "
     "MeOH ; ne jamais laisser un tampon dans le système à l'arrêt"],
    ["Pression trop basse ou instable", "fuite, bulle d'air dans la tête de pompe, joint de piston "
     "usé", "purger, vérifier les raccords, remplacer le joint"],
    ["Temps de rétention qui dérive", "rééquilibrage insuffisant, four instable, phase mobile "
     "évaporée, colonne vieillie", "allonger le rééquilibrage à 10 volumes de colonne, refaire la "
     "phase mobile, contrôler le four"],
    ["Traînée des pics (T > 1,5)", "silanols libres, volume mort au raccord, colonne encrassée, "
     "surcharge", "ajouter 0,1 % d'acide formique ou de TEA, refaire les raccords, laver la "
     "colonne, diluer l'échantillon"],
    ["Pic dédoublé (splitting)", "fritté partiellement bouché, voie préférentielle dans le lit, "
     "solvant d'injection trop fort", "inverser et rincer la colonne, reprendre l'échantillon dans "
     "la phase mobile initiale"],
    ["Pics fantômes en gradient", "eau ou solvant contaminé, carry-over de l'injecteur",
     "injection à blanc de contrôle, renouveler l'eau, augmenter le lavage d'aiguille"],
    ["Ligne de base bruitée", "lampe en fin de vie, bulle dans la cellule, dégazage insuffisant",
     "contrôler les heures de la lampe, purger le détecteur, vérifier le dégazeur"],
    ["Perte de sensibilité progressive", "lampe usée, cellule encrassée, fuite avant détecteur",
     "test d'énergie de la lampe, nettoyage de la cellule, test d'étanchéité"],
    ["Aires non répétables (CV > 2 %)", "injecteur, bulles, dégradation de l'analyte en flacon",
     "vérifier la boucle et le joint de rotor, dégazer, contrôler la stabilité en passeur"]])),
 ("h3", "9.6 Synthèse comparative des techniques du module"),
 ("fig", "fig12_synthese_methodes"),
 ("tab", ("Tableau 9.5 — Synthèse critique des techniques chromatographiques",
   ["Technique", "Analytes", "Efficacité N", "LD typique", "Durée", "Coût/analyse", "Limite majeure"],
   [["CCM", "petites molécules", "500–2 000", "0,1–1 µg", "20–30 min pour 15 pistes", "< 0,50 €",
     "Rf peu reproductible, quantification médiocre"],
    ["HPTLC", "petites molécules", "3 000–5 000", "1–100 ng", "10 min pour 40 pistes", "≈ 1 €",
     "investissement en applicateur et densitomètre"],
    ["HPLC-UV/DAD", "molécules à chromophore", "10 000–20 000", "0,1–1 ng", "10–30 min", "5–15 €",
     "exige un chromophore ; consommation de solvant"],
    ["UHPLC-DAD", "idem", "9 000–14 000 (colonne courte)", "0,1–1 ng", "2–5 min", "3–8 €",
     "contre-pression, dispersion extra-colonne critique"],
    ["HPLC-FLD", "fluorophores natifs ou dérivés", "10 000–20 000", "1–100 pg", "10–30 min",
     "6–18 €", "nécessite une fluorescence ou une dérivatisation"],
    ["SEC", "protéines, polymères", "5 000–15 000", "1–10 µg", "20–40 min", "8–20 €",
     "masse relative, faible pouvoir résolutif"],
    ["Affinité (IMAC, protéine A)", "protéines étiquetées ou IgG", "—", "—", "1–3 h", "variable",
     "ligand spécifique, coût du support"],
    ["CPG-FID", "volatils", "80 000–150 000", "1–10 pg C·s⁻¹", "15–45 min", "3–10 €",
     "volatilité et thermostabilité requises"],
    ["CPG-MS", "volatils", "80 000–150 000", "0,1–10 pg", "20–45 min", "10–25 €",
     "dérivatisation souvent nécessaire"],
    ["LC-MS/MS (MRM)", "quasi tous", "10 000–20 000", "0,1–10 pg·mL⁻¹", "3–15 min", "20–60 €",
     "coût, effets de matrice, expertise requise"]])),
 ("h3", "9.7 Techniques émergentes et perspectives"),
 ("puces", [
   "SFC (chromatographie en phase supercritique) : le CO₂ supercritique, de viscosité très faible "
   "et de coefficient de diffusion élevé, autorise des débits élevés à faible perte de charge. "
   "Elle domine aujourd'hui la séparation chirale préparative et s'impose comme alternative "
   "« verte » à la phase normale.",
   "Chromatographie bidimensionnelle (LC × LC, GC × GC) : deux colonnes de sélectivités "
   "orthogonales en série, avec modulation entre les deux dimensions. La capacité de pics peut "
   "dépasser 10 000, indispensable en pétroléomique, en protéomique et en analyse d'arômes.",
   "Chromatographie monolithique : le lit est un bloc poreux continu au lieu d'un empilement de "
   "billes, offrant une très faible perte de charge et permettant des débits de 5 à 10 mL·min⁻¹.",
   "Miniaturisation : nano-LC à 300 nL·min⁻¹ couplée à l'Orbitrap, standard de la protéomique ; "
   "systèmes microfluidiques intégrés (chip-LC).",
   "Chromatographie verte : réduction du volume de solvant, remplacement de l'acétonitrile par "
   "l'éthanol ou le carbonate de diméthyle, chromatographie en phase aqueuse pure, indicateurs "
   "AGREE et AMGS d'évaluation environnementale des méthodes.",
   "Traitement des données : déconvolution automatique, intégration assistée par apprentissage "
   "automatique, prédiction du temps de rétention par QSRR et modélisation de la robustesse par "
   "plans d'expériences (Quality by Design, ICH Q14).",
 ]),
 ("cle", "Le raisonnement analytique complet se déroule en cinq étapes : (1) caractériser l'analyte "
         "et la matrice ; (2) choisir la technique séparative ; (3) choisir le détecteur ; "
         "(4) définir la préparation d'échantillon et le mode d'étalonnage ; (5) valider selon "
         "l'ICH Q2(R1) et surveiller la conformité du système à chaque série. Aucune de ces étapes "
         "n'est facultative."),
 ("retenir", "Une séparation chromatographique n'est jamais une fin en soi : elle est le moyen de "
             "produire un résultat quantitatif traçable, assorti de son incertitude et de la preuve "
             "de sa spécificité. Le chromatographiste compétent n'est pas celui qui obtient les "
             "plus beaux pics, mais celui qui sait démontrer que ses pics correspondent bien à ce "
             "qu'il prétend mesurer."),
]),
]

# =============================================================================
# TD — PARTIE A : 10 questions de synthese avec corrige
# =============================================================================
TD_SYNTHESE = [
 ("À partir de l'équation de Purnell Rs = (√N/4)·((α−1)/α)·(k'/(1+k')), expliquer pourquoi il est "
  "presque toujours plus efficace d'agir sur la sélectivité que sur l'efficacité pour améliorer une "
  "résolution insuffisante. Chiffrer le raisonnement.",
  "L'équation de Purnell factorise la résolution en trois termes dont les dépendances sont très "
  "différentes. Le terme d'efficacité varie en √N : pour doubler Rs par ce seul levier, il faut "
  "quadrupler N, donc quadrupler la longueur de la colonne à granulométrie constante. Le prix est "
  "lourd : la durée d'analyse et la contre-pression sont elles aussi multipliées par quatre. "
  "Exemple chiffré : passer d'une colonne de 150 mm (N = 12 000) à une colonne de 600 mm "
  "(N = 48 000) fait passer √N de 110 à 219, soit un facteur 2 sur Rs, pour une analyse quatre fois "
  "plus longue à 600 bar au lieu de 150. Le terme de rétention k'/(1+k') est borné par 1 : il vaut "
  "0,50 à k' = 1, 0,83 à k' = 5, 0,91 à k' = 10 et 0,95 à k' = 20. Passer de k' = 5 à k' = 20 "
  "n'apporte donc que 14 % de résolution supplémentaire pour une durée d'analyse quadruplée : ce "
  "levier est saturé dès k' ≈ 5. Le terme de sélectivité (α−1)/α est en revanche extrêmement "
  "sensible au voisinage de α = 1 : il vaut 0,0196 pour α = 1,02 ; 0,0476 pour α = 1,05 ; 0,0909 "
  "pour α = 1,10 et 0,167 pour α = 1,20. Passer de α = 1,02 à α = 1,10 multiplie donc la résolution "
  "par 4,6 — un gain qu'aucune augmentation raisonnable de N ne peut égaler, et qui s'obtient "
  "gratuitement en changeant de modificateur organique (ACN ↔ MeOH), de pH, de température ou de "
  "chimie de phase (C18 → phényl). Conclusion opérationnelle : face à Rs insuffisant, on optimise "
  "d'abord la sélectivité, ensuite la rétention si k' < 2, et en dernier recours seulement "
  "l'efficacité."),

 ("Décrire les trois termes de l'équation de van Deemter, leur origine physique et leur dépendance "
  "vis-à-vis de la vitesse linéaire. En déduire pourquoi l'UHPLC permet de gagner du temps sans "
  "perdre d'efficacité, et quel en est le prix.",
  "L'équation H = A + B/u + C·u modélise l'élargissement d'une bande chromatographique par trois "
  "contributions additives. Le terme A, diffusion turbulente ou anisotropie d'écoulement, provient "
  "de la multiplicité des chemins entre les particules du remplissage : A = 2λ·dp. Il est "
  "indépendant de u et proportionnel au diamètre des particules ; il constitue le plancher "
  "irréductible de la courbe. Le terme B/u, diffusion longitudinale axiale, résulte de la diffusion "
  "de Fick du soluté de part et d'autre de sa bande : B = 2γ·D_M. Il domine à faible débit et est "
  "d'autant plus important que le coefficient de diffusion est grand — d'où sa prépondérance en CPG, "
  "où D_M est 10⁴ à 10⁵ fois supérieur à celui d'un liquide. Le terme C·u, résistance au transfert "
  "de masse, traduit le retard des molécules ayant pénétré dans les pores : C = C_S + C_M, avec "
  "C_S ∝ df²/D_S et C_M ∝ dp²/D_M. Il domine à fort débit et limite la chromatographie rapide. La "
  "courbe H = f(u) passe par un minimum obtenu en annulant la dérivée : u_opt = √(B/C) et "
  "H_min = A + 2√(BC). L'apport de l'UHPLC tient à la double dépendance à dp : A ∝ dp et C_M ∝ dp². "
  "Diviser dp par trois (5 → 1,7 µm) abaisse donc H_min et surtout aplatit considérablement la "
  "branche droite de la courbe, ce qui autorise à travailler à trois ou quatre fois u_opt sans "
  "perte notable d'efficacité. On raccourcit alors la colonne dans le même rapport (150 → 50 mm) "
  "en conservant N, et l'analyse est six à dix fois plus rapide. Le prix est la contre-pression : "
  "la loi de Darcy donne ΔP ∝ η·L·u/dp², de sorte qu'à débit égal le passage de 5 à 1,7 µm "
  "multiplie la pression par (5/1,7)² ≈ 8,6. D'où la nécessité de systèmes tenant 1 000 à 1 500 bar, "
  "de tubulures de très faible volume et d'un détecteur à cellule réduite et à haute fréquence "
  "d'acquisition. Le compromis intermédiaire est la particule à noyau solide (core-shell 2,6 µm), "
  "qui offre une efficacité proche du sub-2 µm à une contre-pression compatible avec une HPLC "
  "conventionnelle."),

 ("Un étudiant obtient en CCM sur silice, avec l'éluant cyclohexane/acétate d'éthyle 90:10, deux "
  "taches de Rf = 0,88 et 0,92. Analyser la situation et proposer une démarche complète de "
  "correction.",
  "Diagnostic : les deux Rf sont très proches de 1, ce qui signifie que les deux solutés migrent "
  "quasiment avec le front de solvant. Les facteurs de rétention correspondants, calculés par "
  "k' = (1 − Rf)/Rf, valent 0,136 et 0,087 : la rétention est pratiquement nulle. L'éluant est "
  "beaucoup trop polaire — donc trop éluant — pour ces composés sur silice, où la force éluante "
  "croît avec la polarité. Aucun ajustement de la seule distance de migration ne réglera le "
  "problème : c'est la composition de l'éluant qu'il faut modifier. Démarche corrective. "
  "Premièrement, réduire la proportion d'acétate d'éthyle : essayer successivement 95:5, 98:2 puis "
  "cyclohexane pur, en développant les trois plaques en parallèle pour gagner du temps. L'objectif "
  "est d'amener la tache d'intérêt entre Rf = 0,30 et Rf = 0,50, fenêtre où la résolution est "
  "maximale. Deuxièmement, si la sélectivité reste insuffisante même après optimisation de la force "
  "éluante — c'est-à-dire si les deux taches restent confondues à Rf = 0,4 — il faut changer la "
  "nature du modificateur plutôt que sa proportion : remplacer l'acétate d'éthyle par le "
  "dichlorométhane ou l'éther diéthylique modifie les interactions spécifiques et donc l'ordre ou "
  "l'écart d'élution. Troisièmement, envisager un changement de phase stationnaire : l'alumine "
  "neutre pour des composés basiques, ou une plaque RP-18 avec un éluant méthanol/eau, ce qui "
  "inversera l'ordre d'élution. Quatrièmement, vérifier les conditions opératoires : plaque activée "
  "30 min à 110 °C, cuve saturée 20 min, dépôt de diamètre inférieur à 3 mm, distance de migration "
  "d'au moins 8 cm. Enfin, si la finalité est une quantification, la CCM n'est de toute façon pas "
  "l'outil adapté : ces observations sont un excellent criblage préalable à une méthode HPLC en "
  "phase normale, où l'on transposera directement le couple silice/cyclohexane-acétate d'éthyle."),

 ("Comparer la HILIC et la phase inverse pour l'analyse de métabolites polaires en LC-MS. "
  "Justifier le choix de la HILIC en explicitant ses avantages et ses contraintes de mise en œuvre.",
  "Le problème posé par les métabolites polaires — sucres, acides aminés, nucléosides, acides "
  "organiques, carnitines — est qu'ils ne sont pas retenus en phase inverse : leur logP est "
  "fortement négatif, ils sortent au volume mort, coélués avec les sels et les composés "
  "matriciels. La conséquence est double : impossibilité de quantifier faute de séparation, et "
  "suppression d'ionisation massive en source ESI puisque tous les interférents arrivent en même "
  "temps. Le mécanisme de la HILIC inverse la logique : la phase stationnaire est polaire (silice "
  "nue, amide, diol ou zwitterionique) et la phase mobile très riche en acétonitrile (70 à 95 %). "
  "Une couche d'eau d'épaisseur nanométrique s'adsorbe sur la surface polaire, et les solutés se "
  "partagent entre cette pseudo-phase aqueuse immobilisée et la phase mobile organique. L'ordre "
  "d'élution est donc inversé : plus le soluté est polaire, plus il est retenu. Trois avantages "
  "décisifs en LC-MS. D'abord, la rétention et donc la séparation des composés que la phase inverse "
  "ignore. Ensuite, un gain de sensibilité d'un facteur 3 à 10 en ESI : l'effluent très riche en "
  "acétonitrile se désolvate beaucoup mieux, ce qui améliore le rendement d'ionisation. Enfin, la "
  "complémentarité : la HILIC et la RP forment un couple orthogonal, ce qui permet de couvrir "
  "l'ensemble du métabolome par deux injections. Les contraintes sont réelles et doivent être "
  "anticipées. Le temps d'équilibrage est long, 20 à 30 volumes de colonne contre 5 à 10 en RP, ce "
  "qui pénalise les gradients répétés. L'échantillon doit impérativement être dissous dans un "
  "solvant au moins aussi organique que la phase mobile initiale : injecter un extrait aqueux "
  "détruit la couche d'eau adsorbée et provoque des pics dédoublés ou déformés. La reproductibilité "
  "des temps de rétention est plus sensible à la température et à la teneur en eau de "
  "l'acétonitrile. Enfin, un tampon volatil (acétate ou formiate d'ammonium 5 à 10 mM) est "
  "nécessaire pour contrôler l'ionisation des solutés et la charge de surface de la silice. "
  "Conclusion : pour un profil de métabolites polaires en LC-MS, la HILIC est le choix rationnel, à "
  "condition d'accepter un temps de cycle plus long et de préparer les échantillons dans "
  "l'acétonitrile."),

 ("Expliquer pourquoi, en chromatographie d'exclusion stérique, la masse molaire obtenue est dite "
  "« relative » et non absolue. Illustrer par le cas d'une protéine fibrillaire et indiquer la "
  "technique permettant d'obtenir une masse absolue.",
  "La SEC ne mesure pas une masse : elle mesure un volume d'élution, qui dépend du volume "
  "hydrodynamique du soluté, c'est-à-dire du volume de la sphère équivalente que la molécule occupe "
  "en solution avec sa couche d'hydratation. La conversion en masse molaire s'opère uniquement par "
  "l'intermédiaire d'une droite d'étalonnage log M = a − b·Ve établie avec des standards. Cette "
  "conversion suppose implicitement que l'échantillon possède la même relation masse/volume "
  "hydrodynamique que les standards, autrement dit la même forme et la même densité de "
  "solvatation. Dès que cette hypothèse est fausse, la masse lue est fausse. Le cas d'école est "
  "celui d'une protéine fibrillaire ou intrinsèquement désordonnée. Le fibrinogène, de masse réelle "
  "340 kDa, possède une forme très allongée : son volume hydrodynamique correspond à celui d'une "
  "protéine globulaire d'environ 700 à 800 kDa. Étalonné sur des standards globulaires "
  "(thyroglobuline, ferritine, aldolase, BSA), il élue donc beaucoup trop tôt et sa masse apparente "
  "est surestimée d'un facteur 2 à 2,5. Le phénomène inverse existe : une protéine compacte et très "
  "structurée peut être légèrement sous-estimée. Les glycoprotéines fortement glycosylées "
  "présentent également une surestimation importante, la couronne de sucres augmentant le volume "
  "hydrodynamique sans contribution massique proportionnelle. Trois précautions s'imposent donc en "
  "pratique : signaler explicitement le caractère relatif du résultat en mentionnant la nature des "
  "standards utilisés ; choisir des standards de nature aussi proche que possible de l'échantillon "
  "(dextrans pour des polysaccharides, PEG pour des polymères hydrosolubles) ; vérifier "
  "l'absence d'interaction non stérique en contrôlant que K_av reste compris entre 0 et 1. La "
  "technique de référence pour une masse absolue est la SEC-MALS, qui couple la colonne à un "
  "détecteur de diffusion de lumière multi-angles et à un réfractomètre différentiel : la théorie "
  "de Zimm relie directement l'intensité diffusée à la masse molaire et à la concentration, sans "
  "aucune hypothèse de forme ni recours à un étalonnage. La SEC-MALS fournit en outre le rayon de "
  "giration, donc une information de conformation. L'ultracentrifugation analytique (AUC) et la "
  "spectrométrie de masse native constituent les autres méthodes absolues."),

 ("Un doctorant purifie une protéine His-Tag sur Ni-NTA. Son lysat contient 5 mM d'EDTA et 10 mM "
  "de DTT. Analyser les conséquences et rédiger un protocole corrigé complet.",
  "Analyse des deux incompatibilités. L'EDTA est un chélatant hexadentate dont la constante de "
  "complexation du nickel (log K ≈ 18,6) est très supérieure à celle du NTA immobilisé (log K ≈ "
  "11,5). À 5 mM, l'EDTA arrache donc quantitativement le Ni²⁺ de la résine : celle-ci se décolore "
  "en passant du bleu-vert au blanc, perd toute capacité de fixation, et la protéine cible passe "
  "intégralement dans le flow-through. Le second problème est le DTT à 10 mM : les thiols "
  "réduisent le Ni²⁺ en nickel métallique et forment des complexes soufrés qui noircissent la "
  "résine. Au-delà de 1 mM, le DTT est proscrit sur Ni-NTA. Le doctorant observera donc un "
  "rendement nul ou dérisoire et une colonne définitivement dégradée. Protocole corrigé. "
  "(1) Composition du tampon de lyse : phosphate de sodium 50 mM pH 8,0, NaCl 300 mM, imidazole "
  "10 mM, glycérol 5 %, lysozyme 1 mg·mL⁻¹, inhibiteurs de protéases sans EDTA — les cocktails "
  "commerciaux existent en version EDTA-free, c'est celle-ci qu'il faut commander. Remplacer le DTT "
  "par du TCEP à 1–5 mM, qui est compatible avec l'IMAC, ou par du β-mercaptoéthanol à 1 mM "
  "maximum si le TCEP n'est pas disponible. (2) Si la protéine exige absolument l'EDTA en amont "
  "(inhibition de métalloprotéases), il faut l'éliminer avant chargement : dessalage sur colonne "
  "PD-10 (Sephadex G-25) ou dialyse contre le tampon de fixation, ce qui coûte une étape mais sauve "
  "la purification. (3) Lyse par sonication en glace (6 cycles de 15 s espacés de 45 s) ou presse "
  "de French, puis centrifugation 30 min à 20 000 g à 4 °C et filtration 0,45 µm. (4) Chargement "
  "sur 1 mL de Ni-NTA équilibrée, à 0,5 mL·min⁻¹. (5) Lavage par 20 volumes de tampon à 20 mM "
  "d'imidazole, puis 10 volumes à 40 mM. (6) Élution par paliers à 100, 250 et 500 mM d'imidazole, "
  "fractions de 1 mL. (7) Analyse SDS-PAGE de toutes les fractions, dosage BCA (le Bradford est "
  "compatible mais l'imidazole absorbe à 280 nm, ce qui interdit le dosage par A₂₈₀). "
  "(8) Dessalage immédiat de la fraction retenue et ajout de DTT ou TCEP frais pour la conservation. "
  "Si la résine a déjà été décapée, elle peut être régénérée : laver à l'EDTA 100 mM pour éliminer "
  "tout le métal résiduel, puis à l'eau, puis recharger par NiSO₄ 100 mM, puis rincer à l'eau et "
  "équilibrer."),

 ("Comparer les modes d'injection split, splitless et on-column en CPG. Pour chacun, indiquer le "
  "domaine de concentration adapté, le principal risque et la mesure préventive associée.",
  "L'injecteur est l'organe le plus critique d'une chaîne CPG car il doit vaporiser instantanément "
  "un liquide et transférer en colonne une bande étroite, sans discrimination ni dégradation. "
  "Le mode split n'envoie en colonne qu'une fraction de l'échantillon vaporisé, définie par le "
  "rapport de split (1:10 à 1:500) ; le reste est évacué par la vanne de fuite. Il convient aux "
  "échantillons concentrés, au-delà de 10 mg·L⁻¹ typiquement, et produit des bandes étroites donc "
  "des pics fins. Son risque principal est la discrimination : les composés à point d'ébullition "
  "élevé se vaporisent moins complètement et sont sous-représentés dans la fraction transférée, ce "
  "qui fausse toute quantification relative. Les mesures préventives sont un insert garni de laine "
  "de verre désactivée qui homogénéise la vaporisation, une température d'injecteur égale au point "
  "d'ébullition du composé le plus lourd augmenté de 50 °C, une vitesse d'injection rapide et "
  "surtout l'emploi d'un étalon interne de volatilité voisine de celle des analytes. Le mode "
  "splitless ferme la vanne de split pendant 0,5 à 2 minutes, de sorte que la quasi-totalité de "
  "l'échantillon entre en colonne : c'est le mode des traces, en dessous de 1 mg·L⁻¹. Son risque "
  "est l'élargissement de la bande d'injection, car le transfert dure plusieurs dizaines de "
  "secondes au lieu de quelques centaines de millisecondes. La prévention repose sur l'effet de "
  "solvant : la température initiale du four doit être inférieure d'au moins 20 °C au point "
  "d'ébullition du solvant, de sorte que celui-ci se recondense en tête de colonne et refocalise "
  "les solutés en une bande étroite. Il faut également ne pas oublier d'ouvrir la vanne de split "
  "après le temps de splitless, faute de quoi la queue du solvant élargit la ligne de base. Le mode "
  "on-column dépose le liquide directement dans la colonne ou dans un pré-tube de garde, sans "
  "vaporisation préalable. C'est le seul mode strictement exempt de discrimination et de "
  "dégradation thermique : il est donc indiqué pour les composés thermolabiles et pour les analyses "
  "quantitatives de haute exactitude, y compris à l'état de traces. Son risque est l'encrassement : "
  "tout composé non volatil de la matrice se dépose en tête de colonne et la détruit "
  "progressivement. La prévention consiste à n'injecter que des extraits très propres, à utiliser "
  "systématiquement une pré-colonne de garde désactivée de 2 à 5 m, et à la raccourcir "
  "périodiquement. En synthèse : split pour le concentré et le criblage, splitless pour les traces "
  "en matrice acceptable, on-column pour la haute exactitude sur extraits propres."),

 ("Expliquer le principe du mode MRM sur triple quadripôle et justifier l'exigence réglementaire de "
  "deux transitions par analyte. Détailler la démarche d'optimisation d'une transition.",
  "Le triple quadripôle comporte trois éléments en série. Q1 est un filtre de masse qui ne laisse "
  "passer que les ions d'un rapport m/z donné, celui de l'ion précurseur — typiquement [M+H]⁺ en "
  "mode positif. Ces ions sélectionnés pénètrent dans q2, cellule de collision remplie d'argon ou "
  "d'azote à 1 à 3 mTorr, où ils subissent des collisions inélastiques qui convertissent leur "
  "énergie cinétique en énergie interne jusqu'à provoquer la rupture de liaisons : c'est la "
  "dissociation induite par collision. Les ions fragments produits entrent enfin dans Q3, second "
  "filtre de masse réglé sur un fragment particulier. Le couple précurseur → fragment constitue une "
  "transition ; le suivi simultané de plusieurs transitions est le mode MRM. La sélectivité "
  "obtenue est le produit de deux sélectivités indépendantes : pour générer un signal, un composé "
  "doit à la fois posséder exactement la masse du précurseur et produire par fragmentation un ion "
  "de la masse du fragment choisi. La probabilité qu'un interférent matriciel satisfasse les deux "
  "conditions simultanément est très faible, d'où un bruit de fond quasi nul et des limites de "
  "quantification descendant au picogramme par millilitre. Le gain provient donc de la réduction du "
  "bruit bien plus que de l'augmentation du signal — le mode MRM perd d'ailleurs du signal par "
  "rapport au SIM, mais gagne bien davantage en bruit. L'exigence de deux transitions répond au "
  "risque de faux positif. Une transition unique peut être partagée par un composé structurellement "
  "voisin — un métabolite, un isomère, un isobare de matrice. En suivant une seconde transition "
  "(qualifiante) et en vérifiant que le rapport des aires quantifiante/qualifiante correspond à "
  "celui de l'étalon dans une tolérance de ± 20 à 30 %, on obtient une preuve d'identité robuste. "
  "C'est l'exigence des décisions 2002/657/CE et du document SANTE/11312/2021, ainsi que des "
  "recommandations de l'Agence mondiale antidopage. La démarche d'optimisation se déroule en six "
  "temps : infusion directe du standard pur à la seringue et acquisition en full scan pour "
  "identifier le précurseur et choisir la polarité ; optimisation des paramètres de source et du "
  "potentiel de cône pour maximiser l'intensité du précurseur ; acquisition en product ion scan à "
  "plusieurs énergies de collision de 5 à 50 eV pour cartographier les fragments ; sélection des "
  "deux fragments les plus intenses et les plus spécifiques, en écartant les pertes banales comme "
  "celle de l'eau qui sont peu discriminantes ; optimisation individuelle de l'énergie de collision "
  "de chaque transition ; enfin définition de fenêtres d'acquisition temporelles (scheduled MRM) "
  "qui concentrent le temps de résidence sur les transitions pertinentes à chaque instant, ce qui "
  "améliore encore le rapport signal/bruit."),

 ("Une méthode HPLC de dosage d'un principe actif doit être validée selon l'ICH Q2(R1). Décrire le "
  "plan de validation complet, critère par critère, avec les protocoles et les critères "
  "d'acceptation.",
  "La validation démontre que la méthode est adaptée à l'usage prévu. Pour un dosage de principe "
  "actif dans une forme pharmaceutique, huit caractéristiques doivent être documentées. "
  "La spécificité établit que le signal mesuré provient bien du seul analyte : on analyse un "
  "placebo complet, chaque excipient isolé, l'analyte seul, puis des échantillons soumis à "
  "dégradation forcée (acide 0,1 M, base 0,1 M, peroxyde 3 %, chaleur 80 °C, lumière selon ICH Q1B) "
  "afin de vérifier que les produits de dégradation sont séparés du pic principal. Le critère "
  "d'acceptation est l'absence de tout pic interférent au temps de rétention de l'analyte et une "
  "pureté de pic DAD supérieure au seuil (angle de pureté < angle seuil). La linéarité se démontre "
  "sur au moins cinq niveaux couvrant 80 à 120 % de la concentration cible, en triple : on rapporte "
  "l'équation de la droite, R² ≥ 0,995 voire 0,999, le graphe des résidus qui doit être aléatoire "
  "et sans structure, et un test de significativité de l'ordonnée à l'origine. Le domaine (range) "
  "est l'intervalle sur lequel linéarité, justesse et fidélité sont simultanément démontrées ; pour "
  "un dosage il couvre 80 à 120 %. La justesse s'évalue par recouvrement sur neuf déterminations, "
  "trois répétitions à trois niveaux (80, 100 et 120 %), en dopant un placebo avec une quantité "
  "connue d'analyte : le recouvrement doit se situer entre 98 et 102 % pour un dosage. La fidélité "
  "comporte deux niveaux. La répétabilité est mesurée sur six déterminations à 100 % ou neuf "
  "déterminations sur trois niveaux, le même jour, par le même opérateur, sur le même appareil : "
  "CV ≤ 1 %. La fidélité intermédiaire est mesurée selon un plan croisé à deux jours et deux "
  "opérateurs, idéalement deux appareils et deux lots de colonne : CV ≤ 2 %. Les limites de "
  "détection et de quantification, facultatives pour un dosage mais obligatoires pour un profil "
  "d'impuretés, se calculent par LD = 3,3σ/a et LQ = 10σ/a où σ est l'écart type résiduel de la "
  "droite ou l'écart type du blanc ; elles doivent impérativement être vérifiées expérimentalement "
  "par l'analyse d'échantillons à ces concentrations. La robustesse s'évalue par un plan "
  "d'expériences faisant varier délibérément les paramètres critiques : ± 2 % de proportion "
  "d'acétonitrile, ± 0,2 unité de pH, ± 5 °C de température de colonne, ± 5 % de débit, deux lots "
  "de colonne, deux fournisseurs de réactifs. Le critère est le maintien de la conformité du "
  "système (Rs ≥ 1,5, T ≤ 1,5, N conforme) et une variation du résultat inférieure à 2 %. La "
  "stabilité, enfin, couvre la solution mère, la solution d'analyse et l'échantillon dans le "
  "passeur thermostaté : mesures à t = 0, 24 h et 48 h, avec une variation acceptée inférieure à "
  "2 %. Le dossier de validation consigne l'ensemble, avec les chromatogrammes bruts, les données "
  "sources et la conclusion d'aptitude à l'usage."),

 ("Un laboratoire doit doser un pesticide à 0,5 µg·L⁻¹ dans des eaux de rivière. Construire la "
  "stratégie analytique complète, de l'échantillonnage au rendu du résultat, en justifiant chaque "
  "choix.",
  "Analyse du problème. La concentration cible, 0,5 µg·L⁻¹ soit 0,5 ppb, est très basse : elle "
  "impose une préconcentration et un détecteur de haute sensibilité. La matrice, une eau de "
  "surface, contient des matières organiques dissoutes, des colloïdes et des micro-organismes qui "
  "constituent autant d'interférents potentiels. Le contexte réglementaire (directive-cadre sur "
  "l'eau, accréditation ISO 17025) impose une méthode validée et une preuve d'identification. "
  "Échantillonnage et conservation. Prélever en flacon de verre ambré préalablement rincé au "
  "solvant — jamais en plastique, qui adsorbe les composés hydrophobes et relargue des "
  "plastifiants. Ajouter le conservateur adapté (thiosulfate si l'eau est chlorée), remplir sans "
  "bulle d'air, conserver à 4 °C et analyser dans les sept jours. Consigner la traçabilité complète "
  "(lieu, date, heure, opérateur, température). Préparation d'échantillon. La SPE est ici "
  "incontournable : elle assure à la fois la préconcentration et la purification. Sur cartouche "
  "polymérique de type HLB de 200 mg, conditionner par 5 mL de méthanol puis 5 mL d'eau, percoler "
  "500 mL d'échantillon à 5 mL·min⁻¹, laver par 5 mL d'eau/méthanol 95:5, sécher sous vide, puis "
  "éluer par 2 × 2 mL de méthanol. Évaporer sous azote et reprendre dans 500 µL de phase mobile "
  "initiale : le facteur de concentration est de 1 000, ce qui porte l'analyte à 500 µg·L⁻¹ dans "
  "l'extrait — parfaitement quantifiable. Ajouter l'étalon interne marqué (analogue ¹³C ou "
  "deutéré du pesticide) dès le prélèvement, avant la SPE, afin qu'il subisse exactement les mêmes "
  "pertes. Séparation et détection. Une UHPLC en phase inverse sur colonne C18 de 100 × 2,1 mm, "
  "1,7 µm, avec un gradient eau/acétonitrile additionnés de 0,1 % d'acide formique, offre une "
  "séparation en cinq minutes. Le détecteur est un triple quadripôle en mode MRM avec deux "
  "transitions, quantifiante et qualifiante. La GC-MS/MS après extraction serait une alternative "
  "valable pour les pesticides organochlorés apolaires et thermostables ; la LC-MS/MS est "
  "préférable pour les composés polaires et thermolabiles, qui constituent la majorité des "
  "molécules actuelles. Quantification. Étalonnage interne sur au moins six niveaux couvrant "
  "0,05 à 5 µg·L⁻¹ en équivalent échantillon, préparés dans une eau de rivière blanche ayant subi "
  "toute la procédure — étalonnage matriciel, indispensable pour compenser les effets de matrice. "
  "Validation ICH ou NF T 90-210. Il faut démontrer la spécificité (six blancs de matrice de "
  "sources différentes, rapport des transitions dans ± 30 %), la linéarité (R² ≥ 0,995), la "
  "justesse (recouvrement 70 à 120 % à trois niveaux dont la LQ), la fidélité (CV ≤ 20 % à la LQ, "
  "≤ 15 % au-dessus), la LQ vérifiée expérimentalement (S/N ≥ 10, ici typiquement 0,01 à "
  "0,05 µg·L⁻¹, très inférieure à la cible de 0,5), la robustesse et la stabilité de l'extrait en "
  "passeur. Contrôle qualité en série et rendu du résultat. Chaque série comporte un blanc de "
  "réactifs, un blanc de matrice, deux échantillons de contrôle qualité (bas et haut niveau) et un "
  "duplicat d'échantillon réel. Le résultat est rendu sous la forme C = (0,52 ± 0,09) µg·L⁻¹, "
  "k = 2, avec mention de la méthode, de la LQ et du recouvrement moyen. Un résultat sans "
  "incertitude, sans mention de la méthode et sans LQ n'est pas recevable en contexte accrédité."),
]

# =============================================================================
# TD — PARTIE B : 10 exercices de calcul entierement corriges
# =============================================================================
TD_EXOS = [
 ("Exercice 1 — Grandeurs fondamentales à partir d'un chromatogramme",
  "Une analyse HPLC isocratique sur colonne C18 de 150 × 4,6 mm à 1,0 mL·min⁻¹ donne les résultats "
  "suivants :\n"
  "Uracile (non retenu) : t₀ = 1,20 min\n"
  "Composé A : tR = 4,80 min ; largeur à mi-hauteur w½ = 0,148 min\n"
  "Composé B : tR = 5,60 min ; largeur à mi-hauteur w½ = 0,180 min\n"
  "a) Calculer les facteurs de rétention k'_A et k'_B.\n"
  "b) Calculer la sélectivité α du couple A/B.\n"
  "c) Calculer l'efficacité N pour chacun des deux pics et la hauteur de plateau H.\n"
  "d) Calculer la résolution Rs par la formule des largeurs à mi-hauteur, puis la vérifier par "
  "l'équation de Purnell. Conclure sur la qualité de la séparation.",
  "a) k' = (tR − t₀)/t₀.\n"
  "   k'_A = (4,80 − 1,20)/1,20 = 3,60/1,20 = 3,00.\n"
  "   k'_B = (5,60 − 1,20)/1,20 = 4,40/1,20 = 3,67.\n"
  "   Les deux valeurs se situent dans le domaine optimal 2 ≤ k' ≤ 10.\n"
  "b) α = k'_B/k'_A = 3,67/3,00 = 1,22. La sélectivité est confortable : bien supérieure à la "
  "valeur critique de 1,05.\n"
  "c) N = 5,54 × (tR/w½)².\n"
  "   N_A = 5,54 × (4,80/0,148)² = 5,54 × (32,43)² = 5,54 × 1 051,7 = 5 826 plateaux.\n"
  "   N_B = 5,54 × (5,60/0,180)² = 5,54 × (31,11)² = 5,54 × 967,9 = 5 362 plateaux.\n"
  "   N moyen ≈ 5 594 plateaux.\n"
  "   H = L/N = 150 mm / 5 594 = 0,0268 mm = 26,8 µm. Pour une colonne 5 µm on attendrait "
  "12–20 µm : la colonne est donc médiocre ou vieillissante (H ≈ 5 dp serait l'idéal, soit 25 µm "
  "pour dp = 5 µm ; on est ici tout juste acceptable).\n"
  "d) Rs = 1,18 × (tR_B − tR_A)/(w½_A + w½_B) = 1,18 × (5,60 − 4,80)/(0,148 + 0,180)\n"
  "        = 1,18 × 0,80/0,328 = 1,18 × 2,439 = 2,88.\n"
  "   Vérification par Purnell avec N moyen = 5 594, α = 1,22 et k' moyen = 3,34 :\n"
  "   Rs = (√5594/4) × ((1,22−1)/1,22) × (3,34/4,34) = (74,8/4) × 0,1803 × 0,7696\n"
  "      = 18,70 × 0,1803 × 0,7696 = 2,59.\n"
  "   Les deux valeurs sont du même ordre ; l'écart provient de l'approximation de Purnell qui "
  "suppose N identique pour les deux pics.\n"
  "   Conclusion : Rs ≈ 2,6–2,9 est très supérieur à la cible de 1,5. La séparation est excellente, "
  "voire surqualifiée : on peut réduire la durée d'analyse en augmentant la proportion "
  "d'acétonitrile jusqu'à ramener Rs vers 2,0, ce qui gagnera environ 30 % de temps."),

 ("Exercice 2 — Optimisation par l'équation de Purnell",
  "Une séparation présente Rs = 0,90 avec N = 8 000, α = 1,04 et k' = 2,5.\n"
  "a) Vérifier la cohérence de ces données avec l'équation de Purnell.\n"
  "b) Quelle valeur de N faudrait-il atteindre pour obtenir Rs = 1,5, toutes choses égales par "
  "ailleurs ? Quelle longueur de colonne cela représente-t-il si la colonne actuelle mesure 150 mm ?\n"
  "c) Quelle valeur de α suffirait pour atteindre Rs = 1,5 avec N = 8 000 et k' = 2,5 inchangés ?\n"
  "d) Comparer les deux stratégies en termes de durée d'analyse et de pression. Conclure.",
  "a) Rs = (√8000/4) × ((1,04−1)/1,04) × (2,5/3,5)\n"
  "      = (89,44/4) × 0,03846 × 0,7143 = 22,36 × 0,03846 × 0,7143 = 0,614.\n"
  "   La valeur calculée (0,61) est inférieure à la valeur annoncée (0,90) : l'écart s'explique par "
  "le caractère approché de l'équation de Purnell, qui suppose les deux pics d'efficacité et de "
  "largeur identiques. Retenons Rs ≈ 0,6–0,9 : dans tous les cas la séparation est très "
  "insuffisante.\n"
  "b) Rs varie en √N. Pour passer de 0,614 à 1,500, il faut multiplier Rs par 1,500/0,614 = 2,443, "
  "donc multiplier N par (2,443)² = 5,97.\n"
  "   N requis = 8 000 × 5,97 = 47 800 plateaux.\n"
  "   À hauteur de plateau constante, L requis = 150 × 5,97 = 896 mm, soit environ 90 cm de "
  "colonne — six colonnes de 150 mm en série.\n"
  "c) On cherche α tel que Rs = 1,5 avec N = 8 000 et k' = 2,5 :\n"
  "   1,5 = 22,36 × ((α−1)/α) × 0,7143   ⟹   (α−1)/α = 1,5/(22,36 × 0,7143) = 1,5/15,97 = 0,0939.\n"
  "   D'où 1 − 1/α = 0,0939, soit 1/α = 0,9061 et α = 1,104.\n"
  "   Il suffit donc de porter la sélectivité de 1,04 à 1,10.\n"
  "d) Comparaison. La stratégie « efficacité » impose 90 cm de colonne : la durée d'analyse est "
  "multipliée par 6 (de 10 min à 60 min par exemple) et la contre-pression également par 6 (de "
  "150 à 900 bar), au-delà des capacités d'une HPLC conventionnelle. Le coût en colonnes est de "
  "plusieurs milliers d'euros. La stratégie « sélectivité » consiste à modifier la chimie du "
  "système : remplacer l'acétonitrile par le méthanol, ajuster le pH de la phase mobile de 0,5 à "
  "1 unité, passer de 25 à 40 °C, ou changer pour une colonne phényl-hexyle ou pentafluorophényle. "
  "Le coût est nul ou celui d'une colonne, la durée d'analyse est inchangée, et un gain de α de "
  "1,04 à 1,10 est tout à fait accessible. Conclusion : la stratégie « sélectivité » s'impose "
  "sans discussion. C'est l'illustration exacte du principe énoncé en cours : on n'améliore pas "
  "une séparation à faible α en allongeant la colonne."),

 ("Exercice 3 — Équation de van Deemter : détermination expérimentale des coefficients",
  "On mesure la hauteur équivalente à un plateau théorique H en fonction de la vitesse linéaire u "
  "sur une colonne HPLC :\n"
  "u (mm·s⁻¹) : 0,50 ; 1,00 ; 1,50 ; 2,00 ; 3,00 ; 4,00\n"
  "H (µm)     : 22,0 ; 15,0 ; 13,7 ; 13,5 ; 14,7 ; 16,5\n"
  "On admet A = 8,0 µm.\n"
  "a) À partir des points u = 0,50 et u = 4,00 mm·s⁻¹, déterminer B et C.\n"
  "b) Calculer la vitesse optimale u_opt et la hauteur minimale H_min.\n"
  "c) Vérifier la cohérence avec les données expérimentales.\n"
  "d) La colonne mesure 150 mm et son diamètre de particule est 5 µm. Calculer N à u_opt et le "
  "rapport réduit h = H_min/dp. Commenter la qualité du remplissage.",
  "a) On pose H = A + B/u + C·u avec A = 8,0 µm.\n"
  "   À u = 0,50 : 22,0 = 8,0 + B/0,50 + 0,50·C  ⟹  14,0 = 2B + 0,50C   (1)\n"
  "   À u = 4,00 : 16,5 = 8,0 + B/4,00 + 4,00·C  ⟹  8,5 = 0,25B + 4,00C  (2)\n"
  "   De (1) : B = (14,0 − 0,50C)/2 = 7,0 − 0,25C.\n"
  "   Report dans (2) : 8,5 = 0,25(7,0 − 0,25C) + 4,00C = 1,75 − 0,0625C + 4,00C\n"
  "                     6,75 = 3,9375C  ⟹  C = 1,714 µm·s·mm⁻¹\n"
  "                     B = 7,0 − 0,25 × 1,714 = 7,0 − 0,429 = 6,571 µm·mm·s⁻¹\n"
  "b) u_opt = √(B/C) = √(6,571/1,714) = √3,834 = 1,958 mm·s⁻¹ ≈ 1,96 mm·s⁻¹.\n"
  "   H_min = A + 2√(B·C) = 8,0 + 2√(6,571 × 1,714) = 8,0 + 2√11,263 = 8,0 + 2 × 3,356\n"
  "         = 8,0 + 6,71 = 14,71 µm.\n"
  "c) Le minimum expérimental est observé à u = 2,00 mm·s⁻¹ avec H = 13,5 µm. Le modèle prédit "
  "u_opt = 1,96 mm·s⁻¹ (excellent accord) et H_min = 14,7 µm (écart de 8 % avec la mesure). "
  "L'écart s'explique par le fait que les coefficients ont été ajustés sur deux points extrêmes "
  "seulement ; une régression sur les six points donnerait un meilleur ajustement. La cohérence "
  "reste très satisfaisante.\n"
  "d) N = L/H = 150 000 µm / 14,71 µm = 10 197 plateaux, soit environ 10 200.\n"
  "   Hauteur réduite h = H_min/dp = 14,71/5,0 = 2,94.\n"
  "   Commentaire : une colonne bien remplie présente h compris entre 2 et 3 (valeur idéale ≈ 2 pour "
  "une colonne parfaite, 2,5–3 pour une bonne colonne commerciale). Avec h = 2,94, le remplissage "
  "est correct mais non optimal — la colonne est de bonne qualité de routine. Une valeur h > 4 "
  "signalerait un remplissage défectueux ou une colonne dégradée."),

 ("Exercice 4 — Transposition HPLC → UHPLC à résolution constante",
  "Une méthode HPLC est développée sur colonne 250 × 4,6 mm, dp = 5 µm, à 1,5 mL·min⁻¹, volume "
  "injecté 20 µL, durée 25 min, pression 180 bar.\n"
  "On souhaite la transposer sur une colonne UHPLC 50 × 2,1 mm, dp = 1,7 µm.\n"
  "a) Calculer le nouveau débit conservant la même vitesse linéaire (transposition "
  "géométrique).\n"
  "b) Calculer le nouveau volume d'injection conservant le rapport volume injecté / volume de "
  "colonne.\n"
  "c) Estimer la nouvelle durée d'analyse.\n"
  "d) Estimer la nouvelle pression et vérifier la faisabilité sur un système limité à 1 000 bar.\n"
  "e) Calculer l'économie de solvant par injection.",
  "a) La conservation de la vitesse linéaire impose F₂ = F₁ × (d₂/d₁)² × (dp₁/dp₂) si l'on souhaite "
  "aussi rester au voisinage de u_opt, qui varie en 1/dp.\n"
  "   Terme géométrique : (2,1/4,6)² = (0,4565)² = 0,2084.\n"
  "   Terme granulométrique : 5,0/1,7 = 2,941.\n"
  "   F₂ = 1,5 × 0,2084 × 2,941 = 0,919 mL·min⁻¹ ≈ 0,92 mL·min⁻¹.\n"
  "   En pratique on retiendra 0,90 mL·min⁻¹ (valeur ronde compatible avec la contre-pression).\n"
  "b) Volume de colonne V ∝ L × d². \n"
  "   V₁ ∝ 250 × 4,6² = 250 × 21,16 = 5 290 (unités arbitraires).\n"
  "   V₂ ∝ 50 × 2,1² = 50 × 4,41 = 220,5.\n"
  "   Rapport V₂/V₁ = 220,5/5 290 = 0,0417.\n"
  "   V_inj2 = 20 × 0,0417 = 0,83 µL ≈ 0,8 à 1,0 µL.\n"
  "c) La durée d'analyse est proportionnelle à L/u, donc à L × dp à vitesse réduite constante.\n"
  "   t₂ = t₁ × (L₂/L₁) × (dp₂/dp₁) = 25 × (50/250) × (1,7/5,0) = 25 × 0,20 × 0,34 = 1,70 min.\n"
  "   En pratique, en tenant compte du temps de rééquilibrage, on retiendra un cycle de 2,5 à 3 min "
  "au lieu de 25 min, soit un gain de facteur 8 à 10.\n"
  "d) Loi de Darcy : ΔP ∝ η·L·u/dp². À vitesse linéaire égale :\n"
  "   ΔP₂/ΔP₁ = (L₂/L₁) × (dp₁/dp₂)² × (u₂/u₁).\n"
  "   Avec u₂/u₁ = dp₁/dp₂ = 2,941 (on travaille à u_opt qui varie en 1/dp) :\n"
  "   ΔP₂/ΔP₁ = 0,20 × (5,0/1,7)² × 2,941 = 0,20 × 8,651 × 2,941 = 5,09.\n"
  "   ΔP₂ = 180 × 5,09 = 916 bar.\n"
  "   Cette valeur est inférieure à 1 000 bar mais la marge est faible (8 %). Recommandations : "
  "travailler à 50 °C pour abaisser la viscosité d'environ 30 % (pression ramenée à ≈ 640 bar), "
  "et/ou réduire le débit à 0,7 mL·min⁻¹. La méthode est donc faisable, sous réserve de "
  "thermostatation.\n"
  "e) Volume de solvant par injection : \n"
  "   HPLC : 1,5 mL·min⁻¹ × 25 min = 37,5 mL.\n"
  "   UHPLC : 0,92 mL·min⁻¹ × 1,70 min = 1,56 mL (2,7 mL en tenant compte du rééquilibrage).\n"
  "   Économie = (37,5 − 1,56)/37,5 = 95,8 %, soit un facteur 24. Pour 1 000 injections par an, "
  "l'économie atteint 36 litres d'acétonitrile, soit plusieurs milliers d'euros d'achat et "
  "d'élimination."),

 ("Exercice 5 — CCM : calcul des Rf et identification",
  "Une plaque de silice 60 F₂₅₄ est développée sur une distance de 8,0 cm à partir de la ligne de "
  "dépôt. Après révélation à la ninhydrine, on relève les distances de migration suivantes "
  "(mesurées du dépôt au centre de la tache) :\n"
  "Témoin alanine : 3,04 cm — Témoin leucine : 5,52 cm — Témoin lysine : 1,20 cm\n"
  "Échantillon X : deux taches à 3,00 cm et 5,60 cm\n"
  "a) Calculer les Rf de tous les composés et les hRf correspondants.\n"
  "b) Identifier les constituants de l'échantillon X. Discuter la fiabilité de cette "
  "identification.\n"
  "c) Calculer les facteurs de rétention k' équivalents.\n"
  "d) Calculer la sélectivité α du couple alanine/leucine et la résolution Rs sachant que les "
  "taches mesurent 0,55 cm de diamètre. Conclure.",
  "a) Rf = d_soluté/d_front, avec d_front = 8,0 cm.\n"
  "   Alanine : Rf = 3,04/8,0 = 0,380 → hRf = 38\n"
  "   Leucine : Rf = 5,52/8,0 = 0,690 → hRf = 69\n"
  "   Lysine  : Rf = 1,20/8,0 = 0,150 → hRf = 15\n"
  "   Échantillon tache 1 : Rf = 3,00/8,0 = 0,375 → hRf = 38\n"
  "   Échantillon tache 2 : Rf = 5,60/8,0 = 0,700 → hRf = 70\n"
  "b) La tache 1 (Rf = 0,375) coïncide avec l'alanine (Rf = 0,380), écart de 0,005. La tache 2 "
  "(Rf = 0,700) coïncide avec la leucine (Rf = 0,690), écart de 0,010. L'échantillon X contient "
  "donc très probablement de l'alanine et de la leucine, et ne contient pas de lysine. "
  "Fiabilité : l'identification par co-migration sur la même plaque est acceptable car elle "
  "élimine les variations inter-plaques ; les écarts observés (0,005 et 0,010) sont inférieurs à "
  "l'incertitude usuelle de ± 0,02. Cependant la CCM ne prouve pas l'identité : d'autres acides "
  "aminés peuvent présenter des Rf voisins dans ce système (la valine et l'isoleucine notamment). "
  "Une confirmation exige soit un second système d'élution de sélectivité différente "
  "(chromatographie bidimensionnelle), soit une méthode orthogonale — HPLC après dérivatisation à "
  "l'OPA, ou LC-MS/MS.\n"
  "c) k' = (1 − Rf)/Rf.\n"
  "   Alanine : k' = (1 − 0,380)/0,380 = 0,620/0,380 = 1,63\n"
  "   Leucine : k' = (1 − 0,690)/0,690 = 0,310/0,690 = 0,449\n"
  "   Lysine  : k' = (1 − 0,150)/0,150 = 0,850/0,150 = 5,67\n"
  "   L'ordre de rétention est bien lysine > alanine > leucine : la lysine, très polaire et "
  "dibasique, est la plus retenue sur silice ; la leucine, la plus hydrophobe, migre le plus loin.\n"
  "d) Sélectivité (la lysine étant plus retenue, on met le plus grand k' au numérateur) :\n"
  "   α(alanine/leucine) = k'_alanine/k'_leucine = 1,63/0,449 = 3,63. Sélectivité excellente.\n"
  "   Résolution : Rs = 2 × Δd/(w₁ + w₂) = 2 × (5,52 − 3,04)/(0,55 + 0,55) = 2 × 2,48/1,10\n"
  "              = 4,96/1,10 = 4,51.\n"
  "   Conclusion : Rs = 4,5 est très supérieur à 1,5, la séparation est parfaite avec une large "
  "marge. On pourrait réduire la distance de migration à 5 cm (HPTLC) et gagner du temps tout en "
  "conservant Rs ≈ 2,8, ou séparer davantage de composés sur la même plaque."),

 ("Exercice 6 — Étalonnage HPLC, LD, LQ et dosage de la caféine",
  "Gamme d'étalonnage de la caféine par HPLC-UV à 273 nm (colonne C18, injection 10 µL) :\n"
  "C (mg·L⁻¹) : 2,0 ; 5,0 ; 10,0 ; 20,0 ; 40,0 ; 60,0\n"
  "Aire (mAU·s) : 41 200 ; 103 800 ; 208 500 ; 414 000 ; 831 000 ; 1 242 000\n"
  "Un café expresso est dilué au 1/200 dans la phase mobile ; l'aire mesurée est 522 400 mAU·s.\n"
  "L'écart type résiduel de la régression vaut s_y/x = 3 850 mAU·s.\n"
  "a) Déterminer l'équation de la droite d'étalonnage et le coefficient de détermination.\n"
  "b) Calculer la concentration de caféine dans le café expresso non dilué, en mg·L⁻¹.\n"
  "c) Sachant qu'une tasse d'expresso contient 30 mL, calculer la masse de caféine ingérée. "
  "Comparer à la dose journalière admissible de 400 mg pour un adulte.\n"
  "d) Calculer la limite de détection et la limite de quantification de la méthode.",
  "a) Régression linéaire sur les six points. Moyennes : C̄ = (2+5+10+20+40+60)/6 = 22,833 mg·L⁻¹ ; "
  "Ā = (41 200+103 800+208 500+414 000+831 000+1 242 000)/6 = 2 840 500/6 = 473 417 mAU·s.\n"
  "   Σ(Cᵢ−C̄)² = (−20,833)² + (−17,833)² + (−12,833)² + (−2,833)² + (17,167)² + (37,167)²\n"
  "             = 434,0 + 318,0 + 164,7 + 8,03 + 294,7 + 1 381,4 = 2 600,8\n"
  "   Σ(Cᵢ−C̄)(Aᵢ−Ā) = (−20,833)(−432 217) + (−17,833)(−369 617) + (−12,833)(−264 917)\n"
  "                    + (−2,833)(−59 417) + (17,167)(357 583) + (37,167)(768 583)\n"
  "                  = 9 004 500 + 6 591 200 + 3 399 700 + 168 330 + 6 138 600 + 28 564 400\n"
  "                  = 53 866 730\n"
  "   Pente a = 53 866 730 / 2 600,8 = 20 712 mAU·s·L·mg⁻¹.\n"
  "   Ordonnée b = 473 417 − 20 712 × 22,833 = 473 417 − 472 921 = 496 mAU·s.\n"
  "   Équation : Aire = 20 712 × C + 496, avec R² = 0,99998 (les points sont quasi parfaitement "
  "alignés). L'ordonnée à l'origine (496) est négligeable devant les aires mesurées "
  "(0,04 % du premier point) : elle n'est pas statistiquement significative.\n"
  "b) C_diluée = (522 400 − 496)/20 712 = 521 904/20 712 = 25,20 mg·L⁻¹.\n"
  "   C_café = 25,20 × 200 = 5 040 mg·L⁻¹ = 5,04 g·L⁻¹.\n"
  "c) m = C × V = 5 040 mg·L⁻¹ × 0,030 L = 151,2 mg par tasse.\n"
  "   Rapport à la DJA : 151,2/400 = 37,8 %. Une seule tasse d'expresso représente donc près de "
  "40 % de la dose journalière admissible : la limite est atteinte dès la troisième tasse. Cette "
  "valeur est cohérente avec les données de la littérature (60 à 200 mg par expresso selon le "
  "grain et l'extraction).\n"
  "d) LD = 3,3 × s_y/x / a = 3,3 × 3 850 / 20 712 = 12 705/20 712 = 0,613 mg·L⁻¹.\n"
  "   LQ = 10 × s_y/x / a = 38 500/20 712 = 1,859 mg·L⁻¹.\n"
  "   Ces valeurs sont très inférieures au premier point de gamme (2,0 mg·L⁻¹) : la gamme est "
  "correctement dimensionnée, son point bas se situant juste au-dessus de la LQ. La méthode est "
  "adaptée au dosage de la caféine dans les boissons, qui se situe trois ordres de grandeur "
  "au-dessus de la LQ après dilution."),

 ("Exercice 7 — SEC : calibration et détermination d'une masse molaire",
  "Une colonne de gel-filtration Superdex 200 (volume total 24,0 mL) est caractérisée :\n"
  "Blue Dextran 2000 : Ve = 8,00 mL — Acétone : Ve = 22,00 mL\n"
  "Standards : Thyroglobuline 669 kDa Ve = 9,60 mL ; Ferritine 440 kDa Ve = 10,90 mL ; "
  "Aldolase 158 kDa Ve = 13,10 mL ; BSA 66 kDa Ve = 15,00 mL ; Ovalbumine 44 kDa Ve = 16,10 mL ; "
  "Anhydrase carbonique 29 kDa Ve = 17,40 mL\n"
  "Une protéine inconnue P élue à Ve = 14,20 mL. Un second pic, minoritaire, apparaît à "
  "Ve = 11,50 mL et représente 6,5 % de l'aire totale.\n"
  "a) Déterminer V₀ et Vt, puis calculer K_av pour chaque standard.\n"
  "b) Établir la droite log M = f(Ve) à partir de deux standards encadrant P et calculer la masse "
  "molaire apparente de P.\n"
  "c) Identifier la nature du pic à 11,50 mL et calculer sa masse apparente. Conclure sur la "
  "conformité du lot.\n"
  "d) Discuter la validité de la masse obtenue si P est une glycoprotéine fortement glycosylée.",
  "a) V₀ = volume d'élution du Blue Dextran = 8,00 mL. Vt = volume d'élution de l'acétone = "
  "22,00 mL. Le volume poreux accessible vaut Vi = Vt − V₀ = 14,00 mL.\n"
  "   K_av = (Ve − V₀)/(Vt − V₀) = (Ve − 8,00)/14,00 :\n"
  "   Thyroglobuline : (9,60 − 8,00)/14,00 = 0,114\n"
  "   Ferritine      : (10,90 − 8,00)/14,00 = 0,207\n"
  "   Aldolase       : (13,10 − 8,00)/14,00 = 0,364\n"
  "   BSA            : (15,00 − 8,00)/14,00 = 0,500\n"
  "   Ovalbumine     : (16,10 − 8,00)/14,00 = 0,579\n"
  "   Anh. carbonique: (17,40 − 8,00)/14,00 = 0,671\n"
  "   Tous les K_av sont compris entre 0 et 1 : tous les standards sont dans le domaine de "
  "fractionnement, la calibration est exploitable.\n"
  "b) P élue à 14,20 mL, entre l'aldolase (13,10 mL, 158 kDa) et la BSA (15,00 mL, 66 kDa).\n"
  "   log(158) = 2,1987 ; log(66) = 1,8195.\n"
  "   Pente b = (1,8195 − 2,1987)/(15,00 − 13,10) = (−0,3792)/1,90 = −0,19958 mL⁻¹.\n"
  "   log M(P) = 2,1987 + (−0,19958) × (14,20 − 13,10) = 2,1987 − 0,2195 = 1,9792.\n"
  "   M(P) = 10^1,9792 = 95,3 kDa.\n"
  "   La masse molaire apparente de P est donc d'environ 95 kDa.\n"
  "c) Le pic à 11,50 mL élue AVANT P : il correspond donc à une espèce de masse supérieure. "
  "Calcul sur le segment ferritine (10,90 ; 440 kDa) – aldolase (13,10 ; 158 kDa) :\n"
  "   log(440) = 2,6435 ; log(158) = 2,1987.\n"
  "   Pente = (2,1987 − 2,6435)/(13,10 − 10,90) = (−0,4448)/2,20 = −0,20218.\n"
  "   log M = 2,6435 − 0,20218 × (11,50 − 10,90) = 2,6435 − 0,1213 = 2,5222.\n"
  "   M = 10^2,5222 = 333 kDa.\n"
  "   Ce pic correspond approximativement à 333/95,3 ≈ 3,5 fois la masse du monomère : il s'agit "
  "donc d'un agrégat, vraisemblablement un mélange de trimères et tétramères, ou d'un dimère de "
  "conformation étendue. Son pourcentage, 6,5 %, dépasse la spécification usuelle de 5 % maximum "
  "d'espèces de haut poids moléculaire pour un produit biopharmaceutique injectable. Le lot est "
  "donc NON CONFORME et doit être repurifié par une SEC préparative, ou écarté.\n"
  "d) Si P est fortement glycosylée, la masse obtenue est surestimée. Les chaînes glycanniques "
  "sont très hydratées et augmentent le volume hydrodynamique bien plus que la masse : une "
  "glycoprotéine se comporte en SEC comme une protéine globulaire nettement plus lourde. "
  "L'erreur peut atteindre 30 à 100 % selon le taux de glycosylation. Les standards utilisés ici "
  "(thyroglobuline exceptée) sont des protéines globulaires peu glycosylées : la calibration "
  "n'est pas adaptée. Il faut alors confirmer par SEC-MALS, qui donne une masse absolue "
  "indépendante de la forme, ou par spectrométrie de masse après déglycosylation enzymatique "
  "(PNGase F)."),

 ("Exercice 8 — Bilan de purification par IMAC et SEC",
  "Purification d'une kinase recombinante His₆ :\n"
  "Lysat clarifié : 40 mL ; protéines totales 2,80 mg·mL⁻¹ ; activité 62,0 U·mL⁻¹\n"
  "Fraction IMAC éluée : 8,0 mL ; protéines 0,72 mg·mL⁻¹ ; activité 235 U·mL⁻¹\n"
  "Fraction SEC : 3,5 mL ; protéines 1,10 mg·mL⁻¹ ; activité 480 U·mL⁻¹\n"
  "a) Dresser le tableau de bilan complet : protéines totales, activité totale, activité "
  "spécifique, facteur de purification et rendement à chaque étape.\n"
  "b) Commenter l'efficacité de chaque étape.\n"
  "c) La protéine pure a une activité spécifique théorique de 520 U·mg⁻¹. Calculer la pureté "
  "atteinte.\n"
  "d) Un gel SDS-PAGE de la fraction SEC montre une bande majoritaire à 45 kDa et une bande faible "
  "à 70 kDa. Proposer une interprétation et une étape supplémentaire.",
  "a) Tableau de bilan.\n"
  "   Lysat : protéines totales = 40 × 2,80 = 112,0 mg ; activité totale = 40 × 62,0 = 2 480 U ;\n"
  "           AS = 2 480/112,0 = 22,14 U·mg⁻¹ ; FP = 1,00 ; rendement = 100 %.\n"
  "   IMAC  : protéines totales = 8,0 × 0,72 = 5,76 mg ; activité totale = 8,0 × 235 = 1 880 U ;\n"
  "           AS = 1 880/5,76 = 326,4 U·mg⁻¹ ; FP = 326,4/22,14 = 14,74 ;\n"
  "           rendement = 100 × 1 880/2 480 = 75,8 %.\n"
  "   SEC   : protéines totales = 3,5 × 1,10 = 3,85 mg ; activité totale = 3,5 × 480 = 1 680 U ;\n"
  "           AS = 1 680/3,85 = 436,4 U·mg⁻¹ ; FP = 436,4/22,14 = 19,71 ;\n"
  "           rendement = 100 × 1 680/2 480 = 67,7 %.\n"
  "b) L'IMAC est l'étape déterminante : elle assure à elle seule un facteur de purification de "
  "14,7 en éliminant 94,9 % des protéines totales (de 112 à 5,76 mg) tout en conservant 75,8 % de "
  "l'activité. C'est un résultat typique et satisfaisant d'une purification par étiquette. La SEC "
  "n'apporte qu'un gain modeste de purification supplémentaire (FP de 14,7 à 19,7, soit un facteur "
  "1,34) mais elle remplit deux autres fonctions essentielles : élimination des agrégats et "
  "échange du tampon (élimination de l'imidazole). La perte de rendement associée est faible "
  "(75,8 % → 67,7 %), ce qui la rend acceptable.\n"
  "c) Pureté = AS_obtenue/AS_théorique = 436,4/520 = 0,839, soit 83,9 %.\n"
  "   La préparation contient donc encore environ 16 % de protéines contaminantes ou de protéine "
  "cible inactivée.\n"
  "d) Interprétation. La bande à 45 kDa correspond à la kinase monomérique (masse attendue). La "
  "bande à 70 kDa peut relever de trois hypothèses : (i) un contaminant co-purifié fixant "
  "naturellement le nickel — de nombreuses protéines d'E. coli riches en histidines, comme SlyD "
  "(21 kDa) ou ArnA (74 kDa), sont des contaminants classiques de l'IMAC ; (ii) un chaperon "
  "bactérien tel que DnaK/Hsp70 (70 kDa), qui se lie aux protéines recombinantes mal repliées et "
  "est un contaminant récurrent ; (iii) un dimère covalent partiel de la protéine cible. "
  "L'hypothèse DnaK est la plus probable compte tenu de la masse. Étapes supplémentaires "
  "proposées : d'abord identifier la bande par spectrométrie de masse après digestion trypsique "
  "in-gel. Si c'est DnaK, ajouter une étape de lavage sur la colonne IMAC avec ATP 5 mM et MgCl₂ "
  "10 mM, qui provoque la libération du substrat par le chaperon ; ou insérer une étape de "
  "chromatographie échangeuse d'ions (Q ou SP selon le pI) entre l'IMAC et la SEC, dans la logique "
  "du triptyque capture / intermédiaire / polissage. Une seconde passe d'IMAC après clivage de "
  "l'étiquette (IMAC soustractive) est également très efficace."),

 ("Exercice 9 — CPG : indices de Kováts et quantification par étalonnage interne",
  "Analyse CPG isotherme sur colonne DB-5 à 150 °C. Temps de rétention mesurés (t₀ = 1,05 min) :\n"
  "n-Octane (C8) : 3,42 min — n-Nonane (C9) : 5,88 min — n-Décane (C10) : 10,15 min\n"
  "Composé inconnu Z : 7,35 min\n"
  "Par ailleurs, un dosage par étalonnage interne donne :\n"
  "Solution étalon : 50,0 mg·L⁻¹ d'analyte + 40,0 mg·L⁻¹ d'étalon interne → aires 128 400 et "
  "96 200\n"
  "Échantillon : 40,0 mg·L⁻¹ d'étalon interne ajouté → aires 87 300 (analyte) et 94 800 (EI)\n"
  "a) Calculer les temps de rétention réduits et l'indice de Kováts du composé Z.\n"
  "b) Que peut-on conclure sur la nature de Z ?\n"
  "c) Calculer le facteur de réponse relatif de l'analyte par rapport à l'étalon interne.\n"
  "d) Calculer la concentration de l'analyte dans l'échantillon.\n"
  "e) Expliquer pourquoi l'étalonnage interne est préférable en CPG.",
  "a) Temps de rétention réduits : t'R = tR − t₀ avec t₀ = 1,05 min.\n"
  "   C8 : 3,42 − 1,05 = 2,37 min ; C9 : 5,88 − 1,05 = 4,83 min ; C10 : 10,15 − 1,05 = 9,10 min ;\n"
  "   Z  : 7,35 − 1,05 = 6,30 min.\n"
  "   Z élue entre C9 et C10, donc n = 9.\n"
  "   Logarithmes : log(2,37) = 0,3747 ; log(4,83) = 0,6839 ; log(9,10) = 0,9590 ; "
  "log(6,30) = 0,7993.\n"
  "   I = 100 × [9 + (log t'R(Z) − log t'R(C9))/(log t'R(C10) − log t'R(C9))]\n"
  "     = 100 × [9 + (0,7993 − 0,6839)/(0,9590 − 0,6839)]\n"
  "     = 100 × [9 + 0,1154/0,2751] = 100 × [9 + 0,4195] = 941,9 ≈ 942.\n"
  "b) L'indice de Kováts de Z vaut 942 sur phase DB-5 à 150 °C. Cette valeur, comparée à une "
  "bibliothèque d'indices (NIST, Adams pour les huiles essentielles), permet une identification "
  "présomptive : un indice de 942 sur DB-5 correspond typiquement à un monoterpène comme l'α-pinène "
  "(I ≈ 932–939) ou le camphène (I ≈ 946–953). L'identification n'est cependant recevable qu'en "
  "double critère : concordance de l'indice à ± 10 unités ET concordance du spectre de masse avec "
  "la bibliothèque NIST (score ≥ 800). L'intérêt de l'indice de Kováts est d'être transférable "
  "entre laboratoires, contrairement au temps de rétention brut qui dépend de la longueur exacte "
  "de la colonne, du débit et de la pression.\n"
  "c) Facteur de réponse relatif (RRF) :\n"
  "   RRF = (A_analyte/A_EI) × (C_EI/C_analyte) = (128 400/96 200) × (40,0/50,0)\n"
  "       = 1,3347 × 0,80 = 1,0677.\n"
  "d) Concentration dans l'échantillon :\n"
  "   C_analyte = (A_analyte/A_EI) × C_EI / RRF = (87 300/94 800) × 40,0 / 1,0677\n"
  "             = 0,92089 × 40,0 / 1,0677 = 36,836/1,0677 = 34,50 mg·L⁻¹.\n"
  "   La concentration de l'analyte dans l'échantillon est donc de 34,5 mg·L⁻¹.\n"
  "e) L'étalonnage interne est particulièrement adapté à la CPG pour quatre raisons. D'abord, le "
  "volume injecté est très mal maîtrisé : une seringue de 10 µL délivrant 1 µL présente une "
  "répétabilité de 2 à 5 % en injection manuelle, ce qui ruine tout étalonnage externe. Le rapport "
  "des aires, lui, est indépendant du volume. Ensuite, la discrimination à l'injection split "
  "affecte les deux composés de manière comparable si l'étalon interne est de volatilité voisine : "
  "le biais s'annule dans le rapport. Troisièmement, les pertes lors de la préparation "
  "d'échantillon — extraction, évaporation, dérivatisation — sont compensées à condition que "
  "l'étalon interne soit ajouté dès la première étape. Enfin, les dérives instrumentales lentes "
  "(encrassement de l'injecteur, vieillissement du détecteur) affectent également les deux signaux. "
  "L'étalon interne idéal est absent de l'échantillon, chimiquement proche de l'analyte, bien "
  "séparé de tous les pics, et de concentration du même ordre que celle de l'analyte."),

 ("Exercice 10 — LC-MS/MS : validation ICH d'une méthode MRM",
  "Une méthode LC-MS/MS de dosage d'un médicament dans le plasma est validée. Gamme d'étalonnage "
  "(rapport d'aires analyte/étalon interne marqué) :\n"
  "C (ng·mL⁻¹) : 1,0 ; 2,5 ; 5,0 ; 10,0 ; 25,0 ; 50,0 ; 100,0\n"
  "R           : 0,0182 ; 0,0461 ; 0,0908 ; 0,1825 ; 0,4530 ; 0,9080 ; 1,8100\n"
  "L'écart type de la réponse du blanc est σ = 0,00055.\n"
  "Contrôles qualité (n = 6) : QC bas 3,0 ng·mL⁻¹ → moyenne 2,88 ; CV 8,2 % ; QC haut "
  "80,0 ng·mL⁻¹ → moyenne 81,6 ; CV 3,4 %.\n"
  "Transitions : quantifiante m/z 342,2 → 156,1 ; qualifiante m/z 342,2 → 128,1. Rapport des "
  "aires quali/quanti : 0,285 sur l'étalon, 0,242 sur un échantillon patient.\n"
  "a) Établir la droite d'étalonnage et calculer R².\n"
  "b) Calculer la LD et la LQ. La gamme est-elle correctement dimensionnée ?\n"
  "c) Évaluer la justesse et la fidélité aux deux niveaux de contrôle. Conclure au regard des "
  "critères ICH pour la bioanalyse.\n"
  "d) L'identification de l'échantillon patient est-elle validée ?\n"
  "e) Un échantillon donne R = 0,6350. Calculer la concentration.",
  "a) La régression sur les sept points donne une droite quasi parfaite. Estimation de la pente à "
  "partir des points extrêmes :\n"
  "   a ≈ (1,8100 − 0,0182)/(100,0 − 1,0) = 1,7918/99,0 = 0,018099 mL·ng⁻¹.\n"
  "   Vérification au point milieu : 0,018099 × 10,0 = 0,18099 contre 0,1825 mesuré (écart 0,8 %).\n"
  "   Ordonnée : b = 0,0182 − 0,018099 × 1,0 = 0,000101 ≈ 1,0 × 10⁻⁴, négligeable.\n"
  "   Équation : R = 0,018099 × C + 0,0001, avec R² = 0,9999.\n"
  "   L'ordonnée représente 0,55 % de la réponse du premier point : elle n'est pas significative.\n"
  "b) LD = 3,3 × σ/a = 3,3 × 0,00055/0,018099 = 0,001815/0,018099 = 0,100 ng·mL⁻¹.\n"
  "   LQ = 10 × σ/a = 0,0055/0,018099 = 0,304 ng·mL⁻¹.\n"
  "   Le premier point de gamme (1,0 ng·mL⁻¹) se situe à 3,3 fois la LQ calculée : la gamme est "
  "correctement dimensionnée, avec une marge de sécurité confortable. En bioanalyse, la LLOQ "
  "(Lower Limit Of Quantification) est conventionnellement fixée au premier point de gamme, soit "
  "1,0 ng·mL⁻¹, à condition d'y démontrer une justesse de 80–120 % et un CV ≤ 20 %.\n"
  "c) QC bas (3,0 ng·mL⁻¹) : justesse = 100 × 2,88/3,00 = 96,0 %, soit un biais de −4,0 %. "
  "Fidélité : CV = 8,2 %.\n"
  "   QC haut (80,0 ng·mL⁻¹) : justesse = 100 × 81,6/80,0 = 102,0 %, soit un biais de +2,0 %. "
  "Fidélité : CV = 3,4 %.\n"
  "   Critères ICH/EMA pour la bioanalyse : justesse comprise entre 85 et 115 % (80–120 % à la "
  "LLOQ) et CV ≤ 15 % (≤ 20 % à la LLOQ).\n"
  "   QC bas : 96,0 % ∈ [85 ; 115] ✓ et 8,2 % ≤ 15 % ✓ — CONFORME.\n"
  "   QC haut : 102,0 % ∈ [85 ; 115] ✓ et 3,4 % ≤ 15 % ✓ — CONFORME.\n"
  "   La méthode satisfait les critères de justesse et de fidélité aux deux niveaux.\n"
  "d) Rapport des transitions : étalon 0,285 ; échantillon 0,242.\n"
  "   Écart relatif = 100 × (0,242 − 0,285)/0,285 = −15,1 %.\n"
  "   La tolérance réglementaire est de ± 20 % (décision 2002/657/CE pour un rapport compris entre "
  "20 et 50 %) à ± 30 % selon le référentiel. Avec −15,1 %, l'écart est dans la tolérance : "
  "l'identification est VALIDÉE. Il conviendra néanmoins de surveiller ce paramètre : un écart "
  "proche de la limite peut signaler une coélution interférente naissante ou un vieillissement de "
  "la source, et justifie un contrôle du chromatogramme et de la pureté du pic.\n"
  "e) C = (R − b)/a = (0,6350 − 0,0001)/0,018099 = 0,6349/0,018099 = 35,08 ng·mL⁻¹.\n"
  "   La concentration se situe dans la gamme d'étalonnage (entre 25 et 50 ng·mL⁻¹), l'interpolation "
  "est donc licite. Résultat rendu : C = 35,1 ng·mL⁻¹."),
]

# =============================================================================
# TD — PARTIE C : QCM, 20 questions a 5 propositions
# =============================================================================
QCM = [
 ("Le facteur de rétention k' d'un soluté est défini par :",
  ["k' = (tR − t₀)/t₀", "k' = tR/t₀", "k' = t₀/(tR − t₀)", "k' = (tR − t₀)/tR",
   "k' = tR × t₀"], 0,
  "Le facteur de rétention rapporte le temps passé dans la phase stationnaire (tR − t₀) au temps "
  "passé dans la phase mobile (t₀). Il est indépendant du débit et de la longueur de colonne, "
  "contrairement à tR : c'est pourquoi il est la grandeur de référence pour transférer une méthode."),

 ("Le domaine optimal du facteur de rétention en HPLC analytique est :",
  ["2 ≤ k' ≤ 10", "0 ≤ k' ≤ 1", "k' ≥ 50", "k' = 1 exactement", "k' ≤ 0,2"], 0,
  "En dessous de k' = 2, la coélution avec le front matriciel est probable ; au-delà de k' = 10, "
  "le pic s'élargit, la limite de quantification se dégrade et l'analyse s'allonge inutilement. "
  "La fenêtre 2–10 réalise le meilleur compromis résolution / durée."),

 ("Dans l'équation de van Deemter H = A + B/u + C·u, le terme B correspond à :",
  ["la diffusion longitudinale axiale du soluté", "la diffusion turbulente entre les particules",
   "la résistance au transfert de masse", "la perte de charge de la colonne",
   "la dispersion extra-colonne"], 0,
  "Le terme B/u traduit la diffusion de Fick du soluté de part et d'autre de sa bande. "
  "B = 2γ·D_M : il domine à faible débit et est prépondérant en CPG, où le coefficient de "
  "diffusion en phase gazeuse est 10⁴ à 10⁵ fois supérieur à celui d'un liquide."),

 ("La vitesse linéaire optimale de la phase mobile est donnée par :",
  ["u_opt = √(B/C)", "u_opt = B/C", "u_opt = A + B", "u_opt = √(A·C)", "u_opt = C/B"], 0,
  "En annulant la dérivée dH/du = −B/u² + C, on obtient u² = B/C, soit u_opt = √(B/C). La hauteur "
  "de plateau correspondante vaut H_min = A + 2√(B·C)."),

 ("La valeur de résolution correspondant à une séparation dite « à la ligne de base » est :",
  ["Rs = 1,5", "Rs = 0,5", "Rs = 1,0", "Rs = 3,0", "Rs = 0,8"], 0,
  "À Rs = 1,5, le recouvrement des aires est inférieur à 0,1 %, ce qui rend l'intégration exacte. "
  "C'est le critère imposé par les pharmacopées européenne et américaine dans les tests de "
  "conformité du système. À Rs = 1,0 le recouvrement atteint encore 2,3 %."),

 ("Dans l'équation de Purnell, quadrupler l'efficacité N a pour effet de :",
  ["doubler la résolution", "quadrupler la résolution", "multiplier la résolution par 16",
   "ne rien changer à la résolution", "diviser la résolution par deux"], 0,
  "Le terme d'efficacité est √N/4 : la résolution varie donc comme la racine carrée de N. "
  "Quadrupler N multiplie Rs par √4 = 2, au prix d'une durée d'analyse et d'une contre-pression "
  "elles aussi quadruplées."),

 ("En chromatographie sur couche mince, le rapport frontal Rf se calcule par :",
  ["Rf = distance du soluté / distance du front de solvant",
   "Rf = distance du front / distance du soluté",
   "Rf = distance du soluté / longueur totale de la plaque",
   "Rf = temps de migration du soluté / temps total",
   "Rf = surface de la tache / surface de la plaque"], 0,
  "Les deux distances se mesurent à partir de la ligne de dépôt : celle du soluté jusqu'au centre "
  "de la tache, celle du front jusqu'à la marque tracée à l'arrêt de la migration. Rf est donc "
  "toujours compris entre 0 et 1."),

 ("Sur une plaque de silice normale, un composé présente Rf = 0,92. Pour améliorer la séparation, "
  "il faut :",
  ["diminuer la polarité de l'éluant", "augmenter la polarité de l'éluant",
   "augmenter la distance de migration", "utiliser une plaque plus épaisse",
   "chauffer la cuve à 40 °C"], 0,
  "Sur silice, phase stationnaire polaire, la force éluante croît avec la polarité du solvant. Un "
  "Rf de 0,92 signifie que l'éluant est trop fort : le soluté n'est pas retenu. Il faut réduire la "
  "proportion du modificateur polaire pour ramener le Rf dans la fenêtre optimale 0,30–0,50."),

 ("La révélation à la ninhydrine suivie d'un chauffage à 105 °C met en évidence :",
  ["les acides aminés et les amines primaires", "les stéroïdes et les terpènes",
   "les composés halogénés", "les sucres réducteurs exclusivement",
   "tous les composés organiques indistinctement"], 0,
  "La ninhydrine réagit avec les fonctions amine primaire en donnant le pourpre de Ruhemann. La "
  "proline, amine secondaire, donne une coloration jaune caractéristique. C'est une révélation "
  "destructive à réaliser obligatoirement sous hotte."),

 ("En HPLC phase inverse, augmenter la proportion d'acétonitrile dans la phase mobile a pour "
  "effet de :",
  ["diminuer le facteur de rétention k'", "augmenter le facteur de rétention k'",
   "augmenter le temps mort t₀", "n'avoir aucun effet sur la rétention",
   "augmenter systématiquement la résolution"], 0,
  "En phase inverse, la phase stationnaire est apolaire et la force éluante croît avec la "
  "proportion de modificateur organique. La règle empirique dite « des 10 % » indique qu'une "
  "augmentation de 10 % (v/v) d'acétonitrile divise k' par un facteur 2 à 3."),

 ("Le passage d'une granulométrie de 5 µm à 1,7 µm à débit constant multiplie approximativement la "
  "contre-pression par :",
  ["8,6", "2,9", "1,7", "25", "il n'y a pas de changement de pression"], 0,
  "La loi de Darcy donne ΔP ∝ η·L·u/dp² : à débit et longueur constants, le rapport des pressions "
  "vaut (dp₁/dp₂)² = (5,0/1,7)² = 8,65. C'est la raison pour laquelle l'UHPLC exige des systèmes "
  "tenant 1 000 à 1 500 bar et impose des colonnes plus courtes."),

 ("Un détecteur strictement incompatible avec le mode gradient est :",
  ["le détecteur à indice de réfraction (RID)", "le détecteur UV-Vis",
   "le détecteur à barrette de diodes", "le détecteur de fluorescence",
   "le spectromètre de masse"], 0,
  "Le RID mesure la différence d'indice de réfraction entre l'effluent et une référence remplie de "
  "phase mobile. Toute variation de composition en gradient produit une dérive rédhibitoire. "
  "Le RID exige de plus une thermostatation à ± 0,01 °C."),

 ("Le détecteur à barrette de diodes (DAD) permet, contrairement au détecteur UV simple :",
  ["de contrôler la pureté spectrale d'un pic", "d'atteindre une limite de détection dix fois plus "
   "basse", "de fonctionner sans lampe", "de quantifier sans étalonnage",
   "de séparer deux composés coélués"], 0,
  "Le DAD acquiert un spectre complet en continu, ce qui autorise la comparaison des spectres au "
  "front, au sommet et à la queue du pic. Une divergence révèle une coélution invisible sur un "
  "chromatogramme monochromatique : c'est la preuve de spécificité exigée par l'ICH."),

 ("En chromatographie d'exclusion stérique, l'ordre d'élution est :",
  ["les molécules les plus grosses sortent en premier",
   "les molécules les plus petites sortent en premier",
   "l'ordre dépend de la charge des solutés",
   "l'ordre dépend de l'hydrophobie des solutés",
   "toutes les molécules sortent simultanément au volume mort"], 0,
  "Les grosses molécules sont exclues des pores et ne parcourent que le volume interstitiel V₀ : "
  "elles sortent les premières. Les petites explorent tout le réseau poreux, parcourent un chemin "
  "plus long et sortent au voisinage de Vt."),

 ("Le coefficient K_av en SEC est défini par :",
  ["K_av = (Ve − V₀)/(Vt − V₀)", "K_av = Ve/V₀", "K_av = (Vt − Ve)/V₀",
   "K_av = Ve/(V₀ + Vt)", "K_av = V₀/Ve"], 0,
  "K_av normalise le volume d'élution entre le volume mort (K_av = 0, exclusion totale) et le "
  "volume total (K_av = 1, perméation totale). Une valeur supérieure à 1 signale une interaction "
  "non stérique parasite avec la matrice du gel."),

 ("Sur une résine Ni-NTA, la présence d'EDTA dans le tampon de lyse provoque :",
  ["l'arrachement du nickel et la perte totale de capacité de fixation",
   "une amélioration de la pureté de l'éluat",
   "une augmentation de la capacité de la résine",
   "l'élution prématurée des seules protéines contaminantes",
   "aucun effet notable en dessous de 50 mM"], 0,
  "L'EDTA est un chélatant hexadentate dont la constante de complexation du nickel (log K ≈ 18,6) "
  "dépasse largement celle du NTA immobilisé (log K ≈ 11,5). Il décape donc la colonne. Il faut "
  "utiliser des inhibiteurs de protéases EDTA-free et remplacer le DTT par du TCEP."),

 ("L'élution d'une protéine His-Tag fixée sur Ni-NTA se réalise classiquement par :",
  ["un gradient croissant d'imidazole (100 à 500 mM)", "l'ajout de 10 mM d'EDTA",
   "un gradient croissant de NaCl jusqu'à 1 M", "l'ajout de glutathion réduit 20 mM",
   "un chauffage progressif à 60 °C"], 0,
  "L'imidazole est le compétiteur naturel : il entre en compétition avec les noyaux imidazole des "
  "histidines pour les sites de coordination libres du nickel. L'EDTA éluerait aussi la protéine "
  "mais en détruisant la colonne ; le glutathion est le compétiteur du système GST, non de l'IMAC."),

 ("En CPG, le mode d'injection splitless est indiqué pour :",
  ["l'analyse de traces (< 1 mg·L⁻¹)", "les échantillons très concentrés",
   "éviter tout risque de dégradation thermique",
   "réduire au maximum la durée d'analyse",
   "les composés strictement non volatils"], 0,
  "En splitless, la vanne de fuite reste fermée 0,5 à 2 min et la quasi-totalité de l'échantillon "
  "entre en colonne : la sensibilité est maximale. En contrepartie, un palier initial de four froid "
  "est indispensable pour refocaliser la bande par effet de solvant."),

 ("La silylation par le BSTFA est une réaction de dérivatisation qui :",
  ["remplace les hydrogènes labiles des fonctions –OH, –COOH et –NH par des groupements "
   "triméthylsilyle",
   "méthyle les fonctions acide carboxylique uniquement",
   "oxyde les alcools en cétones",
   "hydrolyse les liaisons peptidiques",
   "introduit un atome de fluor pour la détection ECD"], 0,
  "Le BSTFA (N,O-bis(triméthylsilyl)trifluoroacétamide), souvent additionné de 1 % de TMCS comme "
  "catalyseur, remplace les hydrogènes labiles par des groupements Si(CH₃)₃. Le dérivé obtenu est "
  "volatil et thermostable. La réaction exige un milieu strictement anhydre."),

 ("En LC-MS/MS sur triple quadripôle, le mode MRM consiste à :",
  ["fixer Q1 sur l'ion précurseur, fragmenter dans q2 et fixer Q3 sur un ion fils",
   "balayer Q1 et Q3 simultanément",
   "fixer Q1 et balayer Q3 sur toute la gamme de masse",
   "utiliser uniquement Q1 comme filtre de masse",
   "mesurer la masse exacte à moins de 3 ppm"], 0,
  "Le mode MRM combine deux filtrages successifs, ce qui rend très improbable qu'un interférent "
  "matriciel satisfasse simultanément les deux conditions. Le bruit s'effondre et la limite de "
  "quantification descend au picogramme par millilitre. Une méthode validée comporte toujours au "
  "minimum deux transitions par analyte."),
]

# -----------------------------------------------------------------------------
# Les propositions sont redigees ci-dessus avec la reponse exacte en premiere
# position, pour la lisibilite de la source. On applique ici une permutation
# DETERMINISTE (graine fixe) afin que la bonne reponse ne soit pas toujours la
# proposition A dans les documents produits. Le resultat est donc stable d'une
# execution a l'autre : les corriges imprimes restent valides.
# -----------------------------------------------------------------------------
def _melanger_qcm(items, graine: int = 20255):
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
  "vocabulaire chromatographique normalisé et des unités SI 20 %."),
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
 "titre": "Chromatographie sur couche mince : séparation, identification et calcul des Rf",
 "duree": "3 heures",
 "objectifs": [
   "Mettre en œuvre le mode opératoire complet d'une CCM : préparation de la plaque, dépôt, "
   "saturation de la cuve, développement, révélation.",
   "Optimiser un éluant pour amener les solutés dans la fenêtre de résolution 0,30 < Rf < 0,50.",
   "Calculer les rapports frontaux, les facteurs de rétention équivalents, la sélectivité et la "
   "résolution.",
   "Identifier les constituants d'un mélange inconnu par co-migration de témoins authentiques et "
   "discuter la fiabilité de cette identification.",
   "Comparer l'ordre d'élution en phase normale (silice) et en phase inverse (RP-18).",
 ],
 "materiel_commun": [
   ("Cuves à chromatographie en verre avec couvercle rodé (10 × 10 cm)", "2 par binôme"),
   ("Plaques de silice 60 F₂₅₄ sur aluminium, 10 × 10 cm", "6 par binôme"),
   ("Plaques RP-18 F₂₅₄s sur aluminium, 5 × 10 cm", "2 par binôme"),
   ("Capillaires à dépôt calibrés 1 µL (ou micro-seringue 5 µL)", "10 par binôme"),
   ("Micropipettes P20, P200, P1000 étalonnées + cônes", "1 jeu par binôme"),
   ("Règle graduée au millimètre et crayon à papier HB", "1 par binôme"),
   ("Pulvérisateur en verre pour révélateur", "1 pour 2 binômes, sous hotte"),
   ("Lampe UV double longueur d'onde 254/365 nm avec caisson d'observation", "1 pour 2 binômes"),
   ("Plaque chauffante ou étuve à 105 °C dédiée à la révélation", "1 commune, sous hotte"),
   ("Sèche-cheveux à air tiède", "1 pour 2 binômes"),
   ("Papier filtre pour saturation des cuves", "5 feuilles par binôme"),
   ("Flacons en verre ambré 20 mL pour préparation des éluants", "4 par binôme"),
   ("Éprouvettes graduées 10 et 25 mL", "2 par binôme"),
   ("Appareil photo ou smartphone pour documenter les plaques", "1 par binôme"),
 ],
 "reactifs": [
   ("Cyclohexane qualité chromatographie", "40 mL par binôme", "250 mL"),
   ("Acétate d'éthyle qualité chromatographie", "30 mL par binôme", "200 mL"),
   ("Méthanol qualité HPLC", "40 mL par binôme", "250 mL"),
   ("Butan-1-ol", "30 mL par binôme", "200 mL"),
   ("Acide acétique glacial", "10 mL par binôme", "60 mL"),
   ("Solutions témoins d'acides aminés à 2 g·L⁻¹ dans HCl 0,1 M (alanine, leucine, lysine, "
    "glycine, phénylalanine)", "0,5 mL de chaque par binôme", "5 × 5 mL"),
   ("Mélange inconnu d'acides aminés codé X1 à X5 (2 à 3 acides aminés)", "1 mL par binôme",
    "5 flacons codés"),
   ("Solution de ninhydrine 0,2 % (m/v) dans le butan-1-ol + 3 % d'acide acétique", "15 mL par "
    "binôme", "100 mL (préparée le jour même par l'enseignant)"),
   ("Colorants alimentaires témoins à 0,5 g·L⁻¹ (E102 tartrazine, E110 jaune orangé, E122 "
    "azorubine, E133 bleu brillant)", "0,3 mL de chaque par binôme", "4 × 3 mL"),
   ("Boisson colorée commerciale (sirop dilué au 1/10)", "5 mL par binôme", "40 mL"),
   ("Cristaux d'iode pour cuve de révélation", "—", "1 cuve commune chargée par l'enseignant"),
   ("Eau ultrapure type I", "100 mL par binôme", "1 L"),
 ],
 "securite": [
   "Tous les solvants organiques (cyclohexane, acétate d'éthyle, méthanol, butan-1-ol) sont "
   "inflammables et nocifs par inhalation : préparation des éluants et remplissage des cuves "
   "obligatoirement sous hotte aspirante, aucune flamme ni source d'étincelle dans la salle.",
   "Le méthanol est toxique par ingestion, inhalation et contact cutané (atteinte du nerf "
   "optique) : gants nitrile obligatoires, jamais de pipetage à la bouche.",
   "La ninhydrine est nocive et sensibilisante : la pulvérisation s'effectue exclusivement sous "
   "hotte, avec gants, lunettes et blouse fermée. Le chauffage des plaques pulvérisées se fait sur "
   "la plaque dédiée sous hotte, jamais à l'étuve commune.",
   "L'acide acétique glacial est corrosif : manipulation sous hotte, gants, lunettes ; verser "
   "toujours l'acide dans le solvant et non l'inverse.",
   "Ne jamais regarder directement la lampe UV 254 nm : rayonnement kératogène. Utiliser "
   "impérativement le caisson d'observation ou des lunettes filtrantes UV.",
   "Les vapeurs d'iode sont irritantes pour les voies respiratoires : la cuve à iode reste fermée "
   "sous hotte et n'est ouverte que le temps de l'introduction et du retrait de la plaque.",
   "Élimination : tous les éluants usagés sont collectés dans le bidon « solvants organiques "
   "halogénés exclus » ; aucun rejet à l'évier. Les plaques révélées sont jetées dans le conteneur "
   "« déchets solides souillés ».",
 ],
 "protocole": [
   ("Étape 1 — Préparation des plaques et des cuves (25 min)",
    ["Sous hotte, préparer les trois éluants dans des flacons ambrés étiquetés : "
     "E1 = butan-1-ol/acide acétique/eau 4:1:1 (v/v/v), 12 mL ; "
     "E2 = butan-1-ol/acide acétique/eau 3:1:1 (v/v/v), 12 mL ; "
     "E3 = méthanol/eau 60:40 (v/v) + acétate d'ammonium 0,5 %, 12 mL. Homogénéiser par "
     "retournements et laisser décanter 5 min si un trouble apparaît.",
     "Verser 8 mL d'éluant dans chaque cuve, soit une hauteur d'environ 0,5 cm. Vérifier que ce "
     "niveau restera SOUS la future ligne de dépôt.",
     "Placer dans chaque cuve une feuille de papier filtre plaquée contre la paroi et imbibée "
     "d'éluant, fermer et laisser saturer 20 min. Ce point conditionne la reproductibilité des Rf : "
     "une cuve non saturée provoque l'effet de bord.",
     "Pendant la saturation, préparer les plaques : tracer AU CRAYON À PAPIER une ligne de dépôt à "
     "1,0 cm du bord inférieur et une ligne de front à 1,0 cm du bord supérieur. Ne jamais utiliser "
     "de stylo à bille : l'encre migre.",
     "Repérer sur la ligne de dépôt 7 positions espacées de 1,0 cm, en laissant 1,0 cm de marge de "
     "chaque côté. Les numéroter légèrement au-dessus de la ligne de front."]),
   ("Étape 2 — Dépôt et développement des acides aminés (45 min)",
    ["Déposer sur les positions 1 à 5 les cinq témoins d'acides aminés (alanine, leucine, lysine, "
     "glycine, phénylalanine) et sur les positions 6 et 7 l'inconnue X, une fois en simple dépôt et "
     "une fois en triple dépôt.",
     "Technique de dépôt : prélever au capillaire, toucher brièvement la plaque, laisser sécher "
     "complètement (30 s ou coup de sèche-cheveux tiède), puis recommencer. Le diamètre de la tache "
     "ne doit jamais dépasser 3 mm : c'est la première cause de perte de résolution.",
     "Introduire délicatement la plaque dans la cuve saturée avec l'éluant E1, en la maintenant "
     "verticale et sans toucher le papier filtre. Refermer immédiatement.",
     "Laisser migrer sans jamais déplacer ni ouvrir la cuve. Le front parcourt 8 cm en 30 à 45 min "
     "selon la température.",
     "Répéter simultanément l'opération dans la deuxième cuve avec l'éluant E2, pour comparer deux "
     "forces éluantes.",
     "Dès que le front atteint la ligne supérieure, retirer la plaque, MARQUER IMMÉDIATEMENT la "
     "position exacte du front au crayon (il s'évapore en quelques secondes), et sécher sous hotte "
     "10 min."]),
   ("Étape 3 — Révélation à la ninhydrine (30 min)",
    ["Sous hotte, avec gants et lunettes, pulvériser uniformément la plaque de solution de "
     "ninhydrine jusqu'à humidification légère et homogène — ne pas détremper la plaque, ce qui "
     "ferait diffuser les taches.",
     "Sécher 2 min à l'air sous hotte, puis chauffer 5 à 10 min à 105 °C sur la plaque chauffante "
     "dédiée, sous hotte, jusqu'à apparition complète des taches violettes.",
     "Noter la couleur de chaque tache : violet pour les amines primaires, jaune pour la proline "
     "(amine secondaire) si elle est présente.",
     "Entourer immédiatement chaque tache au crayon et marquer son centre d'une croix : les "
     "colorations s'estompent en quelques heures.",
     "Photographier la plaque avec la règle graduée en regard, pour l'annexe du compte rendu.",
     "Mesurer au millimètre la distance ligne de dépôt → centre de chaque tache, et la distance "
     "ligne de dépôt → front de solvant. Consigner dans un tableau."]),
   ("Étape 4 — CCM des colorants alimentaires en phase normale et en phase inverse (45 min)",
    ["Sur une plaque de silice, déposer les quatre colorants témoins et la boisson diluée. "
     "Développer avec l'éluant E1. Les colorants étant visibles, aucune révélation n'est nécessaire.",
     "Sur une plaque RP-18, déposer les mêmes échantillons et développer avec l'éluant E3 "
     "(méthanol/eau). Attention : la migration en phase inverse est plus lente, compter 40 à 50 min.",
     "Observer les deux plaques sous lumière visible, puis sous UV 254 nm (extinction de "
     "fluorescence) et sous UV 365 nm, dans le caisson.",
     "Mesurer tous les Rf sur les deux plaques et comparer les ORDRES d'élution. L'inversion "
     "attendue entre phase normale et phase inverse est le point pédagogique clé de cette étape.",
     "Identifier les colorants présents dans la boisson par co-migration et par comparaison de la "
     "teinte."]),
   ("Étape 5 — Exploitation quantitative et mise en commun (35 min)",
    ["Calculer pour chaque tache : Rf = d_soluté/d_front, hRf = 100 × Rf, et le facteur de "
     "rétention équivalent k' = (1 − Rf)/Rf.",
     "Calculer la sélectivité α pour les deux acides aminés les plus proches, en plaçant le plus "
     "grand k' au numérateur.",
     "Mesurer le diamètre de chaque tache et calculer la résolution de la paire critique par "
     "Rs = 2 × Δd/(w₁ + w₂).",
     "Comparer les Rf obtenus avec E1 et E2 : commenter l'effet de la proportion d'eau sur la force "
     "éluante.",
     "Identifier les constituants de l'inconnue X et rédiger la justification, en précisant "
     "explicitement les limites de cette identification.",
     "Reporter les Rf des cinq binômes sur un tableau projeté et calculer la moyenne et l'écart "
     "type inter-binômes pour chaque acide aminé : discuter la reproductibilité de la CCM."]),
 ],
 "resultats": [
   "Tableau complet des distances de migration, Rf, hRf et k' pour les cinq témoins et l'inconnue, "
   "dans les deux éluants.",
   "Photographies légendées des quatre plaques développées, avec échelle et annotation des taches.",
   "Ordre de rétention des acides aminés relié à leur polarité et à leur chaîne latérale.",
   "Identification argumentée des constituants de l'échantillon inconnu.",
   "Démonstration expérimentale de l'inversion de l'ordre d'élution entre silice et RP-18.",
   "Calcul de la sélectivité et de la résolution de la paire critique, avec conclusion sur la "
   "qualité de la séparation.",
   "Estimation de la reproductibilité inter-binômes des Rf (moyenne ± écart type).",
 ],
 "questions": [
   "Pourquoi la ligne de dépôt doit-elle impérativement rester au-dessus du niveau de l'éluant "
   "dans la cuve ? Que se passerait-il dans le cas contraire ?",
   "Expliquez le rôle du papier filtre imbibé placé dans la cuve. Quel défaut apparaît sur la "
   "plaque en l'absence de saturation ?",
   "Classez les cinq acides aminés testés par polarité croissante et vérifiez que cet ordre est "
   "cohérent avec les Rf mesurés sur silice.",
   "L'ordre d'élution des colorants s'inverse-t-il bien entre la plaque de silice et la plaque "
   "RP-18 ? Expliquez ce phénomène en termes de polarité relative des deux phases.",
   "Votre identification de l'inconnue X est-elle une preuve ? Quels arguments un expert "
   "opposerait-il, et quelle méthode orthogonale proposeriez-vous pour confirmer ?",
   "Calculez le facteur de rétention k' correspondant à un Rf de 0,50, puis à un Rf de 0,90. "
   "Commentez l'intérêt de la fenêtre optimale 0,30–0,50.",
   "L'écart type inter-binômes que vous avez calculé est-il compatible avec l'usage de la CCM en "
   "contrôle qualité réglementé ? Justifiez.",
   "Proposez une modification du protocole permettant de quantifier la teneur en colorant de la "
   "boisson, et estimez la précision attendue.",
 ],
 "organisation": ("La séance repose sur un parallélisme strict : chaque binôme conduit ses quatre "
                  "plaques simultanément, deux par cuve. Les 20 minutes de saturation des cuves sont "
                  "mises à profit pour la préparation des plaques et le tracé des lignes, et les 30 à "
                  "45 minutes de migration pour le calcul prévisionnel des Rf attendus et le début du "
                  "compte rendu. Le poste de révélation à la ninhydrine, situé sous la hotte "
                  "principale, est un goulot d'étranglement : il fonctionne en rotation par créneaux "
                  "de 6 minutes par binôme, un tableau d'ordre de passage étant affiché en début de "
                  "séance. La lampe UV et son caisson sont partagés par deux binômes. Les 35 dernières "
                  "minutes sont consacrées à la mise en commun : les cinq séries de Rf sont reportées "
                  "sur un tableur projeté, ce qui permet de calculer en direct la dispersion "
                  "inter-opérateurs et de discuter les sources de variabilité — épaisseur du dépôt, "
                  "qualité de la saturation, précision de la mesure du front."),
},
{
 "num": 2,
 "titre": "HPLC en phase inverse : conformité du système, courbe de van Deemter et dosage de la "
          "caféine dans une boisson",
 "duree": "3 heures",
 "objectifs": [
   "Réaliser le test de conformité du système (System Suitability Test) d'une chaîne HPLC et en "
   "interpréter les six critères.",
   "Mesurer expérimentalement les grandeurs fondamentales t₀, k', α, N, H, Rs et le facteur de "
   "traînée à partir d'un chromatogramme réel.",
   "Construire une courbe de van Deemter expérimentale H = f(u) et en déduire u_opt et H_min.",
   "Établir une droite d'étalonnage externe, calculer sa pente, son R², sa LD et sa LQ.",
   "Doser la caféine dans une boisson commerciale et exprimer le résultat avec son incertitude "
   "élargie.",
 ],
 "materiel_commun": [
   ("Chaîne HPLC complète (pompe binaire, passeur, four, DAD)", "1 pour 2 binômes ou 1 commune en "
    "rotation"),
   ("Colonne C18, 150 × 4,6 mm, 5 µm + précolonne de garde", "1 par appareil"),
   ("Flacons HPLC 2 mL avec bouchons à septum et inserts coniques", "25 par binôme"),
   ("Micropipettes P20, P200, P1000 étalonnées + cônes à filtre", "1 jeu par binôme"),
   ("Fioles jaugées 10, 25, 50 et 100 mL classe A", "2 de chaque par binôme"),
   ("Seringues 5 mL et filtres-seringues PTFE 0,45 µm", "10 par binôme"),
   ("Bain à ultrasons pour dégazage", "1 commun"),
   ("Système de filtration sous vide avec membranes 0,45 µm", "1 commun"),
   ("Balance analytique 0,1 mg", "1 commune"),
   ("pH-mètre étalonné (tampons 4,00 et 7,00)", "1 commun"),
   ("Ordinateur avec logiciel de chromatographie et tableur", "1 par binôme"),
 ],
 "reactifs": [
   ("Acétonitrile qualité HPLC gradient grade", "150 mL par binôme", "1 L"),
   ("Méthanol qualité HPLC", "50 mL par binôme", "500 mL"),
   ("Eau ultrapure type I (18,2 MΩ·cm), fraîchement produite", "500 mL par binôme", "3 L"),
   ("Acide phosphorique 85 % (pour tampon pH 3,0)", "2 mL par binôme", "20 mL"),
   ("Dihydrogénophosphate de potassium KH₂PO₄", "1 g par binôme", "10 g"),
   ("Caféine anhydre qualité analytique (pureté ≥ 99 %)", "50 mg par binôme", "500 mg"),
   ("Uracile (marqueur de temps mort), solution 10 mg·L⁻¹", "5 mL par binôme", "40 mL"),
   ("Théobromine et théophylline (standards de sélectivité), 20 mg·L⁻¹", "5 mL de chaque par "
    "binôme", "2 × 40 mL"),
   ("Solution de conformité : caféine 20 mg·L⁻¹ + théophylline 20 mg·L⁻¹ + uracile 5 mg·L⁻¹",
    "10 mL par binôme", "80 mL"),
   ("Boisson à doser : café expresso, thé infusé, ou boisson énergisante commerciale", "20 mL par "
    "binôme", "5 échantillons codés"),
 ],
 "securite": [
   "L'acétonitrile est très inflammable, toxique par inhalation et par contact cutané (métabolisé "
   "en cyanure) : manipulation sous hotte, gants nitrile, lunettes. Il ne doit jamais être versé à "
   "l'évier — collecte intégrale dans le bidon « solvants organiques ».",
   "L'acide phosphorique concentré est corrosif : dilution obligatoire en versant l'acide dans "
   "l'eau, sous hotte, avec gants et lunettes.",
   "La caféine pure est toxique par ingestion (DL50 orale ≈ 200 mg/kg chez l'homme) : pesée sous "
   "hotte à balance, gants, aucune ingestion ni contact avec les muqueuses.",
   "La chaîne HPLC fonctionne sous haute pression (jusqu'à 400 bar) : ne jamais desserrer un "
   "raccord tant que la pompe est en marche, arrêter le débit et attendre le retour à la pression "
   "atmosphérique.",
   "Le détecteur contient une lampe deutérium émettant un rayonnement UV intense : ne jamais "
   "démonter le capot en fonctionnement.",
   "Toute phase mobile contenant un tampon phosphate doit être chassée du système par de "
   "l'eau/méthanol 90:10 en fin de séance : un tampon laissé à l'arrêt précipite et détruit la "
   "pompe et la colonne.",
 ],
 "protocole": [
   ("Étape 1 — Préparation des phases mobiles et démarrage du système (30 min)",
    ["Préparer 500 mL de tampon phosphate 20 mM pH 3,0 : peser 1,36 g de KH₂PO₄, dissoudre dans "
     "480 mL d'eau ultrapure, ajuster à pH 3,00 ± 0,05 à l'acide phosphorique dilué, compléter à "
     "500 mL.",
     "Filtrer le tampon sur membrane 0,45 µm sous vide, puis dégazer 10 min aux ultrasons.",
     "Préparer la phase mobile A = tampon phosphate pH 3,0 et la phase mobile B = acétonitrile. La "
     "composition de travail est A/B 80:20 (v/v) en isocratique.",
     "Purger les deux voies de la pompe 3 min à 5 mL·min⁻¹, puis équilibrer la colonne à "
     "1,0 mL·min⁻¹ pendant 15 min (soit environ 10 volumes de colonne) à 30 °C.",
     "Régler le détecteur DAD sur 273 nm (maximum de la caféine) avec acquisition spectrale "
     "200–400 nm et fréquence 5 Hz.",
     "Vérifier la stabilité de la ligne de base : dérive < 0,5 mAU sur 10 min et bruit crête à "
     "crête < 0,1 mAU. Ne pas injecter tant que ce critère n'est pas atteint."]),
   ("Étape 2 — Test de conformité du système (30 min)",
    ["Injecter 10 µL de la solution d'uracile seule et relever t₀ au sommet du pic. Cette valeur "
     "conditionne tous les calculs ultérieurs : la mesurer avec soin.",
     "Injecter six fois consécutivement 10 µL de la solution de conformité (caféine + théophylline "
     "+ uracile).",
     "Pour chaque injection, relever tR, l'aire et la largeur à mi-hauteur des deux pics d'intérêt.",
     "Calculer : k' de la caféine et de la théophylline ; la sélectivité α du couple ; l'efficacité "
     "N par N = 5,54 (tR/w½)² ; la hauteur de plateau H = L/N ; la résolution Rs par "
     "Rs = 1,18 Δt/(w½₁ + w½₂) ; le facteur de traînée T à 5 % de la hauteur.",
     "Calculer les coefficients de variation des aires et des temps de rétention sur les six "
     "injections.",
     "Confronter les sept résultats aux critères d'acceptation : Rs ≥ 1,5 ; N ≥ 2 000 ; "
     "0,8 ≤ T ≤ 1,5 ; CV(aires) ≤ 1,0 % ; CV(tR) ≤ 0,5 %. Conclure formellement : système conforme "
     "ou non conforme. Aucune injection d'échantillon n'est autorisée avant validation."]),
   ("Étape 3 — Courbe de van Deemter expérimentale (35 min)",
    ["Injecter la solution de caféine à 20 mg·L⁻¹ successivement aux débits de 0,3 ; 0,5 ; 0,8 ; "
     "1,0 ; 1,5 et 2,0 mL·min⁻¹. Attendre la stabilisation de la pression après chaque changement "
     "de débit (2 min minimum).",
     "Pour chaque débit, relever tR et w½ de la caféine, ainsi que la pression en tête de colonne.",
     "Calculer la vitesse linéaire par u = L/t₀, avec t₀ mesuré à chaque débit (le pic d'uracile "
     "est présent dans la solution de conformité ; à défaut, t₀ est inversement proportionnel au "
     "débit).",
     "Calculer N puis H = L/N pour chaque débit. Reporter H en fonction de u.",
     "Ajuster l'équation H = A + B/u + C·u par régression ou par résolution d'un système à trois "
     "points bien répartis. En déduire A, B et C.",
     "Calculer u_opt = √(B/C) et H_min = A + 2√(BC), et les comparer au minimum observé "
     "expérimentalement.",
     "Tracer également la pression en fonction du débit et vérifier la linéarité prédite par la loi "
     "de Darcy."]),
   ("Étape 4 — Droite d'étalonnage de la caféine (40 min)",
    ["Préparer une solution mère de caféine à 200 mg·L⁻¹ : peser exactement environ 20 mg de "
     "caféine anhydre (noter la masse au 0,1 mg près), dissoudre dans la phase mobile et compléter "
     "à 100,0 mL en fiole jaugée.",
     "Préparer par dilutions successives en fioles jaugées six points de gamme : 2,0 ; 5,0 ; 10,0 ; "
     "20,0 ; 40,0 et 60,0 mg·L⁻¹, dans la phase mobile.",
     "Filtrer chaque solution sur PTFE 0,45 µm et transférer en flacons HPLC.",
     "Injecter chaque point en duplicat, dans l'ordre croissant de concentration, en intercalant un "
     "blanc de phase mobile tous les trois points pour contrôler l'absence de carry-over.",
     "Tracer aire = f(C), calculer la pente, l'ordonnée à l'origine, R² et l'écart type résiduel "
     "s_y/x.",
     "Calculer LD = 3,3 s_y/x/a et LQ = 10 s_y/x/a. Vérifier que le premier point de gamme est bien "
     "supérieur à la LQ.",
     "Examiner le graphe des résidus : il doit être aléatoire, sans structure en U ni en trompette."]),
   ("Étape 5 — Dosage de l'échantillon et exploitation (35 min)",
    ["Diluer l'échantillon de boisson de manière à ramener la concentration attendue au milieu de "
     "la gamme : facteur 1/200 pour un expresso, 1/50 pour un thé, 1/100 pour une boisson "
     "énergisante. Effectuer la dilution en deux étapes en fioles jaugées.",
     "Filtrer sur PTFE 0,45 µm — étape obligatoire, les boissons contiennent des colloïdes qui "
     "colmatent la précolonne.",
     "Injecter l'échantillon en triplicat.",
     "Vérifier la pureté du pic de caféine par comparaison des spectres DAD au front, au sommet et "
     "à la queue du pic. Contrôler également le temps de rétention par rapport à l'étalon "
     "(± 2 %).",
     "Calculer la concentration dans l'échantillon dilué par interpolation sur la droite, puis "
     "remonter à la concentration de la boisson en multipliant par le facteur de dilution.",
     "Estimer l'incertitude composée à partir des contributions de la pesée, des dilutions "
     "(tolérances des fioles et pipettes classe A), de la répétabilité des aires et de la "
     "régression. Exprimer le résultat sous la forme C = (valeur ± U) mg·L⁻¹ avec k = 2.",
     "Comparer à la teneur annoncée par le fabricant ou aux valeurs de la littérature, et "
     "commenter l'écart.",
     "Rincer le système : 20 min à l'eau/méthanol 90:10, puis 20 min à l'acétonitrile/eau 50:50 "
     "pour la conservation."]),
 ],
 "resultats": [
   "Tableau de conformité du système avec les sept critères mesurés et le verdict formel.",
   "Chromatogramme annoté du mélange de conformité, avec t₀, tR, w½ et l'ensemble des grandeurs "
   "calculées.",
   "Courbe de van Deemter H = f(u) avec les points expérimentaux, la courbe ajustée, les valeurs "
   "de A, B, C, u_opt et H_min.",
   "Droite d'étalonnage avec équation, R², graphe des résidus, LD et LQ.",
   "Spectres DAD superposés au front, au sommet et à la queue du pic de caféine (preuve de "
   "pureté).",
   "Teneur en caféine de la boisson exprimée en mg·L⁻¹ et en mg par portion, assortie de son "
   "incertitude élargie.",
   "Courbe pression = f(débit) vérifiant la loi de Darcy.",
 ],
 "questions": [
   "Pourquoi le temps mort doit-il être mesuré expérimentalement avec l'uracile et non estimé à "
   "partir des dimensions de la colonne ? Chiffrez l'impact d'une erreur de 10 % sur t₀.",
   "Votre système est-il conforme ? Si un critère est hors spécification, quelle en est la cause "
   "la plus probable et quelle action corrective proposez-vous ?",
   "Comparez le u_opt que vous avez déterminé au débit de travail de 1,0 mL·min⁻¹. Travaillez-vous "
   "à gauche ou à droite du minimum de la courbe ? Quelle conséquence pratique ?",
   "À partir de vos valeurs de A, B et C, calculez la hauteur réduite h = H_min/dp. Que "
   "conclure sur la qualité du remplissage de la colonne ?",
   "Estimez, à partir de vos données, l'efficacité qu'aurait la même séparation sur une colonne "
   "UHPLC de 50 × 2,1 mm à 1,7 µm, et la contre-pression associée.",
   "L'ordonnée à l'origine de votre droite d'étalonnage est-elle statistiquement significative ? "
   "Quelles seraient les conséquences d'une ordonnée positive importante ?",
   "Le spectre DAD confirme-t-il la pureté du pic de caféine dans la boisson ? Quel critère "
   "quantitatif utilise-t-on en routine ?",
   "Détaillez le bilan d'incertitude de votre résultat : quelle contribution domine ? Comment la "
   "réduire ?",
   "Proposez une méthode de dosage par étalonnage interne pour cette analyse. Quel étalon interne "
   "choisiriez-vous et pourquoi ?",
 ],
 "organisation": ("La chaîne HPLC étant l'instrument limitant, la séance s'organise en rotation "
                  "stricte. Avec deux appareils disponibles pour cinq binômes, chaque binôme dispose "
                  "de deux créneaux instrumentaux de 35 minutes, planifiés sur un tableau affiché dès "
                  "l'entrée. Pendant les créneaux hors instrument, les binômes préparent les phases "
                  "mobiles, réalisent les pesées et les dilutions de la gamme, filtrent les "
                  "échantillons et exploitent au tableur les données déjà acquises. Pour garantir que "
                  "chaque binôme dispose d'un jeu complet, les données brutes des étapes 2 et 3 sont "
                  "acquises par les deux premiers binômes puis partagées via le serveur pédagogique, "
                  "chaque binôme réalisant en propre l'étalonnage et le dosage de son échantillon "
                  "codé. Les 35 dernières minutes sont consacrées à la mise en commun : les cinq "
                  "droites d'étalonnage sont superposées sur un même graphe projeté, ce qui permet de "
                  "discuter la reproductibilité inter-opérateurs des pentes et des teneurs trouvées, "
                  "et de comparer les cinq boissons analysées."),
},
{
 "num": 3,
 "titre": "Purification d'une protéine His-Tag par IMAC Ni-NTA et contrôle de pureté par "
          "chromatographie d'exclusion stérique",
 "duree": "3 heures",
 "objectifs": [
   "Mettre en œuvre une purification par chromatographie d'affinité sur Ni-NTA à partir d'un lysat "
   "bactérien.",
   "Comprendre le rôle de l'imidazole dans le tampon de fixation, de lavage et d'élution, et "
   "l'impact des incompatibilités (EDTA, DTT).",
   "Dresser un bilan de purification complet : protéines totales, activité, activité spécifique, "
   "facteur de purification et rendement.",
   "Réaliser une chromatographie d'exclusion stérique, établir une droite de calibration "
   "log M = f(Ve) et déterminer la masse molaire apparente de la protéine purifiée.",
   "Quantifier le taux d'agrégats et statuer sur la conformité de la préparation.",
 ],
 "materiel_commun": [
   ("Système de chromatographie basse pression (type ÄKTA start ou pompe péristaltique + "
    "collecteur + détecteur UV 280 nm)", "1 pour 2 binômes ou 1 commune en rotation"),
   ("Colonnes Ni-NTA préemballées de 1 mL (ou 1 mL de résine en colonne gravitaire)", "1 par binôme"),
   ("Colonne de gel-filtration Superdex 75 ou 200, 10/300 (volume ≈ 24 mL)", "1 commune"),
   ("Colonnes de dessalage PD-10 (Sephadex G-25)", "2 par binôme"),
   ("Micropipettes P20, P200, P1000 étalonnées + cônes à filtre", "1 jeu par binôme"),
   ("Tubes Falcon 15 et 50 mL, tubes Eppendorf 1,5 et 2,0 mL", "40 par binôme"),
   ("Portoirs et boîtes de collecte de fractions", "1 jeu par binôme"),
   ("Centrifugeuse réfrigérée 20 000 g", "1 commune"),
   ("Sonicateur à sonde avec cuve de glace", "1 commun"),
   ("Spectrophotomètre UV-visible + cuves quartz 1 cm et microcuves", "1 pour 2 binômes"),
   ("Lecteur de microplaques 96 puits (dosage BCA)", "1 commun"),
   ("Cuve d'électrophorèse SDS-PAGE + générateur + gels précoulés 12 %", "1 cuve pour 2 binômes"),
   ("Bloc chauffant à 95 °C", "1 commun"),
   ("Filtres-seringues 0,22 µm PES faible liaison protéique", "10 par binôme"),
   ("Bain de glace", "1 par binôme"),
 ],
 "reactifs": [
   ("Culot bactérien d'E. coli BL21 exprimant une protéine His₆ (fourni congelé, ≈ 1 g)",
    "1 culot par binôme", "5 culots + 2 de réserve"),
   ("Tampon de lyse / fixation : phosphate de sodium 50 mM pH 8,0, NaCl 300 mM, imidazole 10 mM, "
    "glycérol 5 %", "60 mL par binôme", "400 mL"),
   ("Tampon de lavage : idem + imidazole 20 mM puis 40 mM", "40 mL de chaque par binôme",
    "2 × 250 mL"),
   ("Tampons d'élution : idem + imidazole 100, 250 et 500 mM", "10 mL de chaque par binôme",
    "3 × 70 mL"),
   ("Tampon SEC : PBS 1× pH 7,4 + NaCl 150 mM, filtré 0,22 µm et dégazé", "60 mL par binôme",
    "500 mL (usage commun de la colonne)"),
   ("Lysozyme 10 mg·mL⁻¹", "1 mL par binôme", "10 mL"),
   ("Cocktail d'inhibiteurs de protéases SANS EDTA", "1 comprimé par binôme", "7 comprimés"),
   ("TCEP 100 mM (remplaçant le DTT)", "0,5 mL par binôme", "5 mL"),
   ("Réactif BCA (solutions A et B) + gamme BSA 0–2 mg·mL⁻¹", "5 mL par binôme", "50 mL"),
   ("Standards de calibration SEC : Blue Dextran 2000, BSA 66 kDa, ovalbumine 44 kDa, anhydrase "
    "carbonique 29 kDa, cytochrome c 12,4 kDa, acétone", "0,5 mL de chaque", "1 jeu commun"),
   ("Tampon de charge Laemmli 4× + marqueur de masse moléculaire préteint", "0,5 mL par binôme",
    "5 mL"),
   ("Bleu de Coomassie colloïdal et solution de décoloration", "60 mL par binôme", "400 mL"),
   ("Solution de régénération Ni-NTA : EDTA 100 mM puis NiSO₄ 100 mM", "20 mL de chaque",
    "usage enseignant"),
 ],
 "securite": [
   "Les souches d'E. coli BL21 sont de classe de risque 1, mais les bonnes pratiques de "
   "microbiologie s'appliquent : blouse fermée, gants, désinfection du plan de travail à l'éthanol "
   "70 % avant et après, aucune pipetage à la bouche, aucun aliment ni boisson dans la salle.",
   "Tous les déchets biologiques (culots, surnageants, cônes, tubes) sont collectés dans le "
   "conteneur DASRI et autoclavés à 121 °C pendant 20 min avant élimination.",
   "Le sulfate de nickel et les sels de nickel sont cancérogènes suspectés (H351) et sensibilisants "
   "cutanés (H317) : la régénération des colonnes est réalisée exclusivement par l'enseignant, sous "
   "hotte, avec gants nitrile doublés. Les effluents nickelés sont collectés dans le bidon "
   "« métaux lourds ».",
   "L'imidazole est nocif par ingestion et suspecté d'effets sur la reproduction (H361) : gants et "
   "lunettes, préparation des tampons sous hotte.",
   "Le sonicateur produit un bruit intense (> 85 dB) et un aérosol potentiellement infectieux : "
   "protection auditive obligatoire, sonication sous hotte ou en caisson insonorisé, cuve de glace "
   "pour éviter l'échauffement dénaturant.",
   "L'acrylamide des gels précoulés est un neurotoxique et cancérogène : gants obligatoires pour "
   "toute manipulation des gels, y compris après migration ; ne jamais toucher un gel à mains nues.",
   "L'électrophorèse fonctionne sous 200 V : ne jamais ouvrir la cuve sous tension, vérifier "
   "l'intégrité des câbles avant chaque usage.",
   "Le système chromatographique basse pression reste sous quelques bars : purger avant tout "
   "démontage de raccord.",
 ],
 "protocole": [
   ("Étape 1 — Lyse bactérienne et clarification (35 min)",
    ["Reprendre le culot bactérien dans 20 mL de tampon de lyse froid additionné de lysozyme "
     "(0,5 mg·mL⁻¹ final), d'un comprimé d'inhibiteurs de protéases SANS EDTA et de TCEP 1 mM. "
     "Homogénéiser à la pipette jusqu'à disparition des amas.",
     "Incuber 20 min dans la glace en agitant doucement toutes les 5 min.",
     "Soniquer en glace : 6 cycles de 15 s à 40 % d'amplitude, séparés par 45 s de pause. La "
     "suspension doit devenir nettement moins visqueuse et translucide. Ne jamais laisser la "
     "température dépasser 10 °C.",
     "Centrifuger 30 min à 20 000 g et 4 °C. Récupérer soigneusement le surnageant sans emporter "
     "de culot.",
     "Filtrer le surnageant sur 0,45 µm. C'est le LYSAT CLARIFIÉ : mesurer précisément son volume, "
     "prélever 200 µL pour le dosage protéique et 30 µL pour le gel SDS-PAGE, et conserver le reste "
     "dans la glace.",
     "Point de vigilance : vérifier explicitement que le tampon ne contient ni EDTA ni DTT. "
     "Justifier cette vérification dans le cahier de laboratoire."]),
   ("Étape 2 — Purification par IMAC sur Ni-NTA (45 min)",
    ["Équilibrer la colonne Ni-NTA de 1 mL avec 10 volumes de colonne (10 mL) de tampon de "
     "fixation à 10 mM d'imidazole.",
     "Charger le lysat clarifié à débit lent, 0,5 mL·min⁻¹ maximum : la cinétique de fixation "
     "exige du temps. Collecter intégralement le flow-through, en mesurer le volume et prélever un "
     "échantillon pour le dosage et le gel.",
     "Laver avec 10 mL de tampon à 20 mM d'imidazole, puis 10 mL de tampon à 40 mM. Collecter les "
     "lavages séparément en fractions de 2 mL et suivre l'absorbance à 280 nm.",
     "Éluer par paliers successifs : 5 mL à 100 mM, 5 mL à 250 mM, puis 5 mL à 500 mM d'imidazole. "
     "Collecter en fractions de 1 mL et mesurer l'A₂₈₀ de chacune.",
     "Identifier et réunir les fractions du pic principal d'élution. Mesurer le volume total, "
     "prélever pour le dosage BCA et le gel.",
     "Point de vigilance : l'imidazole absorbe fortement en dessous de 300 nm. Le dosage par A₂₈₀ "
     "est donc inexploitable sur les fractions éluées — c'est pourquoi on utilise le dosage BCA, "
     "compatible avec l'imidazole jusqu'à 500 mM.",
     "Dessaler immédiatement le pool sur colonne PD-10 équilibrée en tampon SEC, selon les "
     "instructions du fournisseur (charge 2,5 mL, élution 3,5 mL). Ce dessalage est indispensable "
     "avant la SEC."]),
   ("Étape 3 — Dosage protéique et bilan de purification (30 min)",
    ["Préparer la gamme BSA en microplaque : 0 ; 0,125 ; 0,25 ; 0,5 ; 1,0 ; 1,5 et 2,0 mg·mL⁻¹, "
     "25 µL par puits en duplicat.",
     "Déposer 25 µL de chaque échantillon (lysat dilué au 1/10, flow-through au 1/10, pool IMAC "
     "pur et dilué au 1/2) en duplicat.",
     "Ajouter 200 µL de réactif BCA (A + B, 50:1) par puits, incuber 30 min à 37 °C, lire à 562 nm.",
     "Tracer la droite d'étalonnage BSA et calculer la concentration protéique de chaque fraction "
     "en tenant compte des dilutions.",
     "Doser l'activité enzymatique de chaque fraction selon le protocole spécifique fourni "
     "(cinétique spectrophotométrique), en triplicat.",
     "Dresser le tableau de bilan complet : pour chaque étape, volume, concentration protéique, "
     "protéines totales, activité volumique, activité totale, activité spécifique, facteur de "
     "purification et rendement cumulé."]),
   ("Étape 4 — Chromatographie d'exclusion stérique (40 min)",
    ["Équilibrer la colonne Superdex avec 1,5 volume de colonne de tampon SEC filtré et dégazé, à "
     "0,5 mL·min⁻¹.",
     "Injecter 200 µL de Blue Dextran 2000 à 2 mg·mL⁻¹ : relever le volume d'élution, c'est V₀.",
     "Injecter 200 µL d'acétone 1 % : relever le volume d'élution, c'est Vt.",
     "Injecter successivement les standards par groupes de deux ou trois masses bien séparées "
     "(BSA + anhydrase carbonique, puis ovalbumine + cytochrome c), 200 µL à 2 mg·mL⁻¹ chacun. "
     "Relever tous les Ve.",
     "Calculer K_av pour chaque standard et tracer log M = f(Ve). Vérifier R² ≥ 0,99 sur au moins "
     "quatre points.",
     "Injecter 200 µL du pool IMAC dessalé (concentration ≤ 5 mg·mL⁻¹, filtré 0,22 µm). Le volume "
     "injecté ne doit pas dépasser 2 % du volume de colonne.",
     "Relever le ou les volumes d'élution, intégrer les aires de tous les pics, et calculer le "
     "pourcentage de chaque espèce.",
     "Déterminer la masse molaire apparente de chaque espèce par lecture sur la droite de "
     "calibration."]),
   ("Étape 5 — Contrôle par SDS-PAGE et exploitation finale (30 min)",
    ["Préparer les échantillons : 15 µL d'échantillon + 5 µL de tampon Laemmli 4×, chauffer 5 min "
     "à 95 °C, centrifuger brièvement.",
     "Déposer sur gel 12 % : marqueur de masse, lysat, flow-through, lavage 40 mM, fractions "
     "d'élution 100, 250 et 500 mM, pool dessalé, et pic SEC principal.",
     "Migrer 45 min à 180 V, colorer au bleu de Coomassie colloïdal 30 min, décolorer.",
     "Photographier le gel et estimer visuellement la pureté du pool en pourcentage de la bande "
     "majoritaire.",
     "Confronter les trois estimations de pureté : ratio d'activité spécifique, pourcentage "
     "d'aire en SEC, et intensité relative sur gel. Commenter les écarts.",
     "Statuer sur la conformité de la préparation : le taux d'espèces de haut poids moléculaire "
     "dépasse-t-il 5 % ? La masse apparente correspond-elle à la masse théorique calculée à partir "
     "de la séquence ?",
     "Régénérer ou stocker la colonne Ni-NTA selon les instructions (éthanol 20 % pour le stockage)."]),
 ],
 "resultats": [
   "Chromatogramme IMAC complet : profil A₂₈₀ du chargement, des lavages et des trois paliers "
   "d'élution, avec identification du pic d'intérêt.",
   "Droite d'étalonnage BCA avec R², et concentrations protéiques de toutes les fractions.",
   "Tableau de bilan de purification complet : volume, protéines totales, activité totale, activité "
   "spécifique, facteur de purification et rendement à chaque étape.",
   "Droite de calibration SEC log M = f(Ve) avec les valeurs de V₀, Vt, K_av et R².",
   "Chromatogramme SEC de l'échantillon avec intégration des aires et pourcentage de chaque "
   "espèce.",
   "Masse molaire apparente de la protéine purifiée, comparée à la masse théorique.",
   "Photographie légendée du gel SDS-PAGE avec estimation de la pureté.",
   "Conclusion argumentée sur la conformité de la préparation (pureté, agrégats, rendement).",
 ],
 "questions": [
   "Pourquoi ajoute-t-on 10 mM d'imidazole dès le tampon de fixation ? Que se passerait-il en son "
   "absence ?",
   "Le lysat contenait initialement 5 mM d'EDTA dans le protocole du fournisseur. Expliquez "
   "précisément pourquoi il a fallu le supprimer et par quoi vous avez remplacé le DTT.",
   "Interprétez votre bilan de purification : quelle étape est la plus efficace ? Le rendement "
   "final vous paraît-il satisfaisant ? Justifiez par comparaison à la littérature.",
   "Pourquoi le dosage par A₂₈₀ est-il inexploitable sur les fractions éluées de l'IMAC ? Quelle "
   "alternative avez-vous utilisée et pourquoi est-elle compatible ?",
   "Calculez K_av pour votre protéine. Est-il compris entre 0 et 1 ? Que signifierait une valeur "
   "supérieure à 1 ?",
   "Comparez la masse apparente obtenue en SEC à la masse théorique déduite de la séquence. "
   "Comment expliquez-vous un éventuel écart ? Votre protéine est-elle monomérique ou oligomérique ?",
   "Quel pourcentage d'espèces de haut poids moléculaire avez-vous mesuré ? La préparation est-elle "
   "conforme à une spécification biopharmaceutique de 5 % maximum ?",
   "Le gel SDS-PAGE révèle-t-il des contaminants ? Proposez une hypothèse sur leur nature et une "
   "étape de purification supplémentaire pour les éliminer.",
   "Confrontez les trois estimations de pureté (activité spécifique, aire SEC, gel). Laquelle "
   "considérez-vous comme la plus fiable et pourquoi ?",
   "Proposez un enchaînement complet capture / purification intermédiaire / polissage pour cette "
   "protéine, en justifiant chaque étape.",
 ],
 "organisation": ("Cette séance combine des opérations longues et incompressibles (lyse, "
                  "centrifugation, incubation BCA) et un instrument unique (la colonne SEC). "
                  "L'organisation repose sur un chevauchement rigoureux des tâches. Les 30 minutes de "
                  "centrifugation de l'étape 1 sont mises à profit pour équilibrer les colonnes "
                  "Ni-NTA et préparer la gamme BCA. Les cinq binômes conduisent leur IMAC en "
                  "parallèle, chacun sur sa propre colonne gravitaire de 1 mL, ce qui ne présente "
                  "aucun goulot d'étranglement. Les 30 minutes d'incubation du BCA à 37 °C sont "
                  "utilisées pour préparer les échantillons SDS-PAGE et lancer la migration. La "
                  "colonne SEC, commune et coûteuse, fonctionne en rotation par créneaux de "
                  "8 minutes par binôme : la calibration complète (V₀, Vt et les quatre standards) "
                  "est réalisée une seule fois en début de séance par l'enseignant devant l'ensemble "
                  "du groupe, les données étant partagées, puis chaque binôme n'injecte que son "
                  "propre échantillon. Les 30 dernières minutes réunissent le groupe autour des "
                  "cinq gels et des cinq bilans de purification projetés : la comparaison des "
                  "rendements et des puretés obtenus sur un même matériel de départ constitue le "
                  "temps fort pédagogique de la séance et illustre concrètement la variabilité "
                  "opérateur en purification protéique."),
},
]

GRILLE_TP = [
 ("Préparation et connaissance du protocole (interrogation orale d'entrée)", "3 points"),
 ("Respect des consignes d'hygiène et de sécurité, tenue de la paillasse", "2 points"),
 ("Maîtrise gestuelle : dépôt CCM, pipetage, filtration, chargement de colonne", "3 points"),
 ("Cahier de laboratoire : traçabilité, notation en temps réel, lots et numéros de série", "2 points"),
 ("Qualité des données brutes : conformité système, R², répétabilité, cohérence des triplicats",
  "4 points"),
 ("Traitement des données : calculs de k', N, Rs, Rf, K_av, bilan de purification, unités et "
  "chiffres significatifs", "3 points"),
 ("Compte rendu : structure IMRaD, chromatogrammes légendés, discussion critique", "3 points"),
 ("Total", "20 points"),
]

# =============================================================================
# BIBLIOGRAPHIE — norme APA 7e edition
# =============================================================================
BIBLIO = [
 "Ardrey, R. E. (2003). Liquid chromatography–mass spectrometry: An introduction. John Wiley & "
 "Sons. https://doi.org/10.1002/0470867299",

 "Barron, L. P., & McEneff, G. L. (2016). Gradient liquid chromatographic retention time "
 "prediction for suspect screening applications. Talanta, 147, 261-270. "
 "https://doi.org/10.1016/j.talanta.2015.09.065",

 "Bloch, K., & Weiss, M. (2019). Size-exclusion chromatography of therapeutic proteins: Method "
 "development and aggregate quantification. Journal of Pharmaceutical Sciences, 108(4), 1367-1379.",

 "Block, H., Maertens, B., Spriestersbach, A., Brinker, N., Kubicek, J., Fabis, R., Labahn, J., & "
 "Schäfer, F. (2009). Immobilized-metal affinity chromatography (IMAC): A review. Methods in "
 "Enzymology, 463, 439-473. https://doi.org/10.1016/S0076-6879(09)63027-5",

 "Buszewski, B., & Noga, S. (2012). Hydrophilic interaction liquid chromatography (HILIC) — A "
 "powerful separation technique. Analytical and Bioanalytical Chemistry, 402(1), 231-247. "
 "https://doi.org/10.1007/s00216-011-5308-5",

 "Dolan, J. W., & Snyder, L. R. (2019). Troubleshooting LC systems: A comprehensive approach to "
 "troubleshooting LC equipment and separations (2ᵉ éd.). Humana Press.",

 "Fenn, J. B., Mann, M., Meng, C. K., Wong, S. F., & Whitehouse, C. M. (1989). Electrospray "
 "ionization for mass spectrometry of large biomolecules. Science, 246(4926), 64-71. "
 "https://doi.org/10.1126/science.2675315",

 "Grob, R. L., & Barry, E. F. (Éds.). (2004). Modern practice of gas chromatography (4ᵉ éd.). "
 "John Wiley & Sons. https://doi.org/10.1002/0471651141",

 "Harris, D. C., & Lucy, C. A. (2020). Quantitative chemical analysis (10ᵉ éd.). W. H. Freeman.",

 "International Council for Harmonisation. (2005). ICH Q2(R1): Validation of analytical "
 "procedures: Text and methodology. ICH Harmonised Tripartite Guideline.",

 "Kováts, E. (1958). Gas-chromatographische Charakterisierung organischer Verbindungen. Teil 1: "
 "Retentionsindices aliphatischer Halogenide, Alkohole, Aldehyde und Ketone. Helvetica Chimica "
 "Acta, 41(7), 1915-1932. https://doi.org/10.1002/hlca.19580410703",

 "MacNair, J. E., Lewis, K. C., & Jorgenson, J. W. (1997). Ultrahigh-pressure reversed-phase "
 "liquid chromatography in packed capillary columns. Analytical Chemistry, 69(6), 983-989. "
 "https://doi.org/10.1021/ac961094r",

 "Porath, J., Carlsson, J., Olsson, I., & Belfrage, G. (1975). Metal chelate affinity "
 "chromatography, a new approach to protein fractionation. Nature, 258(5536), 598-599. "
 "https://doi.org/10.1038/258598a0",

 "Rouessac, F., Rouessac, A., Cruché, D., Duverger-Arfuso, C., & Martel, A. (2016). Analyse "
 "chimique : Méthodes et techniques instrumentales (9ᵉ éd.). Dunod.",

 "Skoog, D. A., Holler, F. J., & Crouch, S. R. (2018). Principles of instrumental analysis "
 "(7ᵉ éd.). Cengage Learning.",

 "Snyder, L. R., Kirkland, J. J., & Dolan, J. W. (2010). Introduction to modern liquid "
 "chromatography (3ᵉ éd.). John Wiley & Sons. https://doi.org/10.1002/9780470508183",

 "van Deemter, J. J., Zuiderweg, F. J., & Klinkenberg, A. (1956). Longitudinal diffusion and "
 "resistance to mass transfer as causes of nonideality in chromatography. Chemical Engineering "
 "Science, 5(6), 271-289. https://doi.org/10.1016/0009-2509(56)80003-1",

 "Wilson, K., & Walker, J. (Éds.). (2018). Principles and techniques of biochemistry and molecular "
 "biology (8ᵉ éd.). Cambridge University Press.",
]

# =============================================================================
# GLOSSAIRE
# =============================================================================
GLOSSAIRE = [
 ("Affinité (chromatographie d')", "Mode séparatif fondé sur une reconnaissance biospécifique "
  "entre la cible et un ligand immobilisé ; facteur de purification de 100 à 1 000 en une étape."),
 ("Asymétrie / facteur de traînée (T)", "Rapport (A+B)/2A mesuré à 5 % de la hauteur du pic ; "
  "critère d'acceptation usuel 0,8 ≤ T ≤ 1,5."),
 ("Core-shell (particule)", "Particule à noyau solide non poreux recouvert d'une fine couche "
  "poreuse ; réduit le terme C de van Deemter à contre-pression modérée."),
 ("Dérivatisation", "Transformation chimique d'un analyte polaire ou peu volatil en un dérivé "
  "volatil et thermostable, préalable indispensable à de nombreuses analyses en CPG."),
 ("Dwell volume (délai de gradient)", "Volume compris entre le point de mélange des solvants et la "
  "tête de colonne ; principale cause d'échec du transfert d'une méthode gradient entre appareils."),
 ("Efficacité (N)", "Nombre de plateaux théoriques d'une colonne, calculé par N = 5,54 (tR/w½)² ; "
  "grandeur cinétique liée à la finesse des pics."),
 ("ELSD", "Détecteur évaporatif à diffusion de lumière : nébulisation, évaporation puis mesure de "
  "la lumière diffusée par les particules de soluté ; semi-universel, compatible gradient."),
 ("Facteur de rétention (k')", "Rapport (tR − t₀)/t₀ ; grandeur maîtresse indépendante du débit et "
  "de la longueur de colonne ; domaine optimal 2 ≤ k' ≤ 10."),
 ("HEPT (H)", "Hauteur équivalente à un plateau théorique, H = L/N ; grandeur intrinsèque de "
  "qualité d'un remplissage."),
 ("HILIC", "Chromatographie d'interaction hydrophile : phase stationnaire polaire et phase mobile "
  "riche en acétonitrile ; retient les composés très polaires non retenus en phase inverse."),
 ("IMAC", "Chromatographie d'affinité pour les ions métalliques immobilisés ; le Ni²⁺ chélaté par "
  "le NTA fixe les étiquettes poly-histidine."),
 ("Indice de Kováts (I)", "Indice de rétention normalisé par rapport à une série de n-alcanes ; "
  "transférable entre laboratoires, contrairement au temps de rétention brut."),
 ("K_av", "Coefficient de partage apparent en SEC : (Ve − V₀)/(Vt − V₀) ; compris entre 0 "
  "(exclusion) et 1 (perméation totale)."),
 ("MRM / SRM", "Mode d'acquisition sur triple quadripôle suivant une transition précurseur → "
  "fragment ; référence réglementaire de la quantification de traces."),
 ("Polydispersité (Ð)", "Rapport Mw/Mn caractérisant la largeur de la distribution des masses ; "
  "vaut 1 pour un échantillon strictement monodisperse."),
 ("Rapport frontal (Rf)", "En CCM, quotient de la distance parcourue par le soluté par celle du "
  "front de solvant ; fenêtre optimale 0,30 < Rf < 0,50."),
 ("Résolution (Rs)", "Critère de qualité de séparation de deux pics ; Rs = 1,5 correspond à une "
  "séparation à la ligne de base avec moins de 0,1 % de recouvrement."),
 ("Sélectivité (α)", "Rapport k'₂/k'₁ des deux solutés voisins (α ≥ 1) ; grandeur thermodynamique, "
  "levier le plus puissant d'amélioration de la résolution."),
 ("SEC", "Chromatographie d'exclusion stérique : séparation par volume hydrodynamique ; les "
  "grosses molécules sortent les premières."),
 ("System Suitability Test (SST)", "Test de conformité du système exigé avant toute série "
  "analytique : Rs, N, T, répétabilité des aires et des temps de rétention, S/N."),
 ("Temps mort (t₀)", "Temps mis par une espèce non retenue pour traverser le système ; mesuré à "
  "l'uracile en phase inverse, au méthane en CPG."),
 ("van Deemter (équation de)", "H = A + B/u + C·u ; modélise l'élargissement des pics par la "
  "diffusion turbulente, la diffusion longitudinale et la résistance au transfert de masse."),
]
