#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 1 — CONTENU DES ÉPREUVES D'ÉVALUATION (CC1 + Examen final)
 Source de vérité pour build_eval_pdf.py et audit_eval.py
=============================================================================
"""
from contenu_module1 import META  # noqa: F401  (titre du module, établissement…)

EVAL = {
    "cc1": {
        "code": "CC1",
        "intitule": "Contrôle continu 1 — Sécurité, métrologie, solutions et dilutions",
        "duree": "1 h 30",
        "total": 20,
        "documents": "Documents non autorisés. Calculatrice simple autorisée. Réponses sur la "
                     "copie, encre bleue ou noire.",
        "consignes": ("Cet exercice porte sur les chapitres 1 à 8 du cours. Il compte 10 épreuves "
                      "pour un total de 20 points. Le barème détaillé figure en fin de sujet. "
                      "Toute valeur numérique doit être accompagnée de son unité."),
        "epreuves": [
            {"type": "qcm", "pts": 1,
             "q": "Quel pictogramme CLP signale un danger « mortel à faible dose » ?",
             "props": ["Corrosif (GHS05)", "Toxique (GHS06)", "Dangereux santé (GHS07)",
                       "Gaz sous pression (GHS04)", "Comburant (GHS03)"],
             "ok": 1,
             "just": "Le crâne et tibias (GHS06) = toxique, mortel à faible dose."},
            {"type": "qcm", "pts": 1,
             "q": "En dilution, la relation C1·V1 = C2·V2 exprime la conservation de :",
             "props": ["la masse volumique", "la quantité de matière", "le volume",
                       "la température", "la pression"],
             "ok": 1,
             "just": "On conserve la quantité de matière n = C·V."},
            {"type": "qcm", "pts": 1,
             "q": "Le sérum physiologique à 0,9 % m/v de NaCl correspond à une molarité de :",
             "props": ["0,9 mol/L", "0,154 mol/L", "9 mol/L", "0,009 mol/L", "90 g/L"],
             "ok": 1,
             "just": "0,9 % m/v = 9 g/L ; /58,44 = 0,154 mol/L."},
            {"type": "qcm", "pts": 1,
             "q": "La classe A de verrerie de mesure :",
             "props": ["est calibrée individuellement et obligatoire en quantitatif",
                       "a une tolérance double de la classe B", "convient au qualitatif uniquement",
                       "n'existe pas en dessous de 10 mL", "est toujours en plastique"],
             "ok": 0,
             "just": "Classe A = calibrée, tolérance réduite, obligatoire en dosage quantitatif."},
            {"type": "qcm", "pts": 1,
             "q": "L'incertitude élargie U s'obtient par :",
             "props": ["U = somme des u", "U = k·u_c avec k = 2", "U = √u_c", "U = u_c/2",
                       "U = moyenne des u"],
             "ok": 1,
             "just": "U = k·u_c (k=2 ≈ 95 %)."},
            {"type": "qcm_multi", "pts": 2,
             "q": "Cochez les affirmations EXACTES (plusieurs réponses possibles) :",
             "props": ["La fidélité caractérise la dispersion des mesures répétées",
                       "La justesse est l'écart à la valeur de référence",
                       "L'exactitude réunit fidélité et justesse",
                       "Le blanc de série sert à détecter une contamination",
                       "Une gamme d'étalonnage doit avoir R² ≤ 0,90"],
             "ok": [0, 1, 2, 3],
             "just": "Exactes : fidélité=dispersion, justesse=écart, exactitude=fidélité+justesse, "
                     "blanc=contamination. R² doit être ≥ 0,998, pas ≤ 0,90."},
            {"type": "court", "pts": 2,
             "q": "Définir l'incertitude élargie U et préciser la valeur de k utilisée.",
             "corr": "U = k·u_c où u_c est l'incertitude combinée (racine de la somme des carrés "
                     "des incertitudes indépendantes). k = 2 donne un niveau de confiance "
                     "d'environ 95 % : résultat = x ± U."},
            {"type": "court", "pts": 2,
             "q": "Énoncer la conduite à tenir (PUI) face à une projection d'acide dans l'œil.",
             "corr": "Alerter et isoler la zone ; laver abondamment 15 min au lave-œil en écartant "
                     "les paupières ; ne jamais frotter ni neutraliser à sec (réaction exothermique) ; "
                     "secourir et déclarer l'incident."},
            {"type": "court", "pts": 2,
             "q": "Pourquoi complète-t-on une fiole EXACTEMENT au trait APRÈS dissolution du soluté ?",
             "corr": "Le volume n'est pas additif : la dissolution modifie le volume occupé. On dissout "
                     "dans un volume partiel, puis on ajoute le solvant jusqu'à la marque à 20 °C."},
            {"type": "exercice", "pts": 7,
             "q": "On prépare 250,0 mL d'une solution de glucose (M = 180,16 g/mol) à 0,200 mol/L.\n"
                  "a) Calculer la masse de glucose à peser (3 pts).\n"
                  "b) Décrire le mode opératoire (2 pts).\n"
                  "c) De cette solution mère, on prélève 10,0 mL et on dilue au 1/10. Donner la "
                  "concentration de la dilution (2 pts).",
             "corr": "a) n = C·V = 0,200 × 0,250 = 0,0500 mol ; m = 0,0500 × 180,16 = 9,01 g.\n"
                     "b) Peser 9,01 g de glucose, dissoudre dans ~150 mL d'eau, transférer dans une "
                     "fiole 250 mL, rincer, compléter au trait à 20 °C, homogénéiser.\n"
                     "c) Dilution au 1/10 : C = 0,200/10 = 0,0200 mol/L."},
        ],
        "bareme": ("Barème : 5 QCM × 1 pt · 1 QCM multiple × 2 pts · 3 questions courtes × 2 pts · "
                   "1 exercice × 7 pts = 20 points. Réponse fausse au QCM simple : 0 pt (pas de "
                   "pénalité). QCM multiple : tous les points validés pour la bonne sélection."),
    },

    "final": {
        "code": "EXAMEN FINAL",
        "intitule": "Examen terminal — Sécurité, métrologie, solutions et dilutions",
        "duree": "2 h",
        "total": 40,
        "documents": "Documents non autorisés. Calculatrice autorisée. Réponses structurées et "
                     "justifiées.",
        "consignes": ("L'épreuve porte sur l'ensemble du module (8 chapitres). Elle compte 10 QCM, "
                      "3 exercices et 1 étude de cas, pour un total de 40 points. Toute valeur "
                      "numérique doit être accompagnée de son unité et d'un nombre de chiffres "
                      "significatifs cohérent."),
        "epreuves": [
            {"type": "qcm", "pts": 0.5,
             "q": "Une balance qui donne toujours +0,5 mg de biais est :",
             "props": ["fidèle et juste", "fidèle mais non juste", "juste mais non fidèle",
                       "exacte", "inutilisable"],
             "ok": 1,
             "just": "Erreur constante = biais : reproductible (fidèle) mais décalée (non juste)."},
            {"type": "qcm", "pts": 0.5,
             "q": "Le RCF (force relative de centrifugation) :",
             "props": ["est identique au rpm", "dépend du carré de la vitesse et du rayon",
                       "diminue avec la vitesse", "n'a pas d'unité", "est fixe pour une machine"],
             "ok": 1,
             "just": "RCF = 1,118×10⁻⁵·r·(rpm)² : dépend du carré de la vitesse et linéairement du rayon."},
            {"type": "qcm", "pts": 0.5,
             "q": "La molalité m diffère de la molarité C car :",
             "props": ["elle dépend de la température", "elle est indépendante de la température",
                       "elle s'exprime en mol/L", "elle utilise le volume total", "elle est toujours plus grande"],
             "ok": 1,
             "just": "m = n/m_solvant (mol/kg) ne dépend pas de la dilatation thermique du volume."},
            {"type": "qcm", "pts": 0.5,
             "q": "Une dilution « au 1/100 » réalisée en deux étapes 1/10 puis 1/10 est :",
             "props": ["incorrecte", "équivalente à 10⁻²", "un facteur 20", "interdite", "sans intérêt"],
             "ok": 1,
             "just": "10⁻¹ × 10⁻¹ = 10⁻²."},
            {"type": "qcm", "pts": 0.5,
             "q": "La loi de Beer-Lambert s'écrit :",
             "props": ["A = ε·l·c", "A = ε + l + c", "A = ε/l·c", "A = l/c", "A = ε·c/V"],
             "ok": 0,
             "just": "A = ε·l·c, valable dans le domaine linéaire (R² ≥ 0,998)."},
            {"type": "qcm", "pts": 0.5,
             "q": "Selon les BPL (ISO/IEC 17025), le cahier de laboratoire doit être :",
             "props": ["rédigé au crayon", "signé, daté, sans rature (correction barrée+paraphée)",
                       "reconstitué après coup", "partagé librement", "virtuel sans signature"],
             "ok": 1,
             "just": "Traçabilité : cahier signé, daté, corrections barrées et paraphées."},
            {"type": "qcm", "pts": 0.5,
             "q": "L'étalon de référence certifié (CRM) sert à :",
             "props": ["préparer le blanc", "valider la justesse de la méthode", "remplacer la gamme",
                       "mesurer le volume", "trier les déchets"],
             "ok": 1,
             "just": "Le CRM à concentration connue trace la justesse de la méthode."},
            {"type": "qcm", "pts": 0.5,
             "q": "Une gamme d'étalonnage correcte comporte au minimum :",
             "props": ["1 étalon + blanc", "2 étalons", "5 à 7 étalons + blanc + témoin",
                       "1 point à haute C", "uniquement le blanc"],
             "ok": 2,
             "just": "5 à 7 niveaux réguliers + blanc + témoin de contrôle."},
            {"type": "qcm", "pts": 0.5,
             "q": "En cas de projection d'acide dans l'œil, on :",
             "props": ["frotte puis rince", "lave 15 min au lave-œil, alerte, déclare",
                       "neutralise à sec", "ignore si pas de douleur", "applique une crème grasse"],
             "ok": 1,
             "just": "Lavage 15 min lave-œil, alerte, déclaration (PUI)."},
            {"type": "qcm", "pts": 0.5,
             "q": "Exprimer un résultat correctement impose de donner :",
             "props": ["la valeur seule", "valeur, unité et incertitude (±U, k=2)", "valeur arrondie",
                       "uniquement l'unité", "valeur et date"],
             "ok": 1,
             "just": "Résultat = x ± U (k=2) + unité + méthode + traçabilité."},
            {"type": "exercice", "pts": 8,
             "q": "On dissout 4,569 g de NaCl (M = 58,44 g/mol) et on complète à 500,0 mL.\n"
                  "a) Calculer la molarité et la normalité (z = 1) (4 pts).\n"
                  "b) En déduire le % m/v (2 pts).\n"
                  "c) On dilue 5,00 mL de cette solution pour obtenir 100 mL. Donner C2 et le "
                  "facteur de dilution (2 pts).",
             "corr": "a) n = 4,569/58,44 = 0,07817 mol ; C = 0,07817/0,500 = 0,1563 mol/L ; "
                     "N = 1 × 0,1563 = 0,1563 eq/L.\n"
                     "b) % m/v = 4,569 g / 500 mL × 100 = 0,914 % m/v.\n"
                     "c) C2 = 0,1563 × 5,00/100 = 0,00782 mol/L ; F = 100/5 = 20 (dilution au 1/20)."},
            {"type": "exercice", "pts": 8,
             "q": "Un stock à 1,00 g/L subit : dilution au 1/10, puis au 1/100.\n"
                  "a) Facteur total et concentration finale (3 pts).\n"
                  "b) Volume de stock et de solvant pour réaliser la 2ᵉ étape (1/100) à partir "
                  "d'un tube de 2 mL de l'étape 1 (3 pts).\n"
                  "c) Incertitude relative cumulée si chaque pipetage a 1 % d'erreur (2 pts).",
             "corr": "a) F_total = 10 × 100 = 1000 = 10³ ; C_finale = 1,00/1000 = 1,0 mg/L.\n"
                     "b) Étape 2 (1/100) : prélever 2 mL de l'étape 1, compléter à 200 mL "
                     "(ou 0,2 mL + 19,8 mL pour un micro-tube) ; facteur 100.\n"
                     "c) Incertitude relative ≈ √(1²+1²+1²) % = √3 % ≈ 1,7 % (combinaison "
                     "quadratique)."},
            {"type": "exercice", "pts": 10,
             "q": "Une gamme d'étalons donne la droite A = 0,0400·c + 0,002 (c en mg/L). Un "
                  "échantillon dilué au 1/5 donne A = 0,602.\n"
                  "a) Concentration de l'échantillon dilué (3 pts).\n"
                  "b) Concentration dans l'échantillon d'origine (3 pts).\n"
                  "c) Que conclut-on si le blanc donne A = 0,150 ? (4 pts).",
             "corr": "a) c_dilué = (0,602 − 0,002)/0,0400 = 15,0 mg/L.\n"
                     "b) Origine = 15,0 × 5 = 75,0 mg/L (facteur de dilution 5).\n"
                     "c) Le blanc doit être à A ≈ 0. A = 0,150 signifie un signal de fond non nul : "
                     "le solvant ou un réactif est contaminé, ou la cuve sale. La série est INVALIDE ; "
                     "il faut refaire le blanc et recommencer l'étalonnage."},
            {"type": "exercice", "pts": 9,
             "q": "Étude de cas — traçabilité et sécurité.\n"
                  "Un binôme prépare une solution sans consigner les numéros de lot des réactifs et "
                  "sans inclure de blanc. Le résultat sert à un dosage clinique.\n"
                  "a) Citez trois manquements aux BPL (3 pts).\n"
                  "b) Pourquoi le résultat n'est-il pas exploitable scientifiquement (3 pts) ?\n"
                  "c) Que doit contenir l'en-tête normalisé du cahier de laboratoire (3 pts) ?",
             "corr": "a) Manquements : pas de traçabilité des lots, pas de blanc, cahier non "
                     "renseigné en temps réel (pas de rétro-traçabilité).\n"
                     "b) Sans blanc, on ne peut exclure une contamination du réactif ; sans lot, on "
                     "ne peut remonter à la cause d'un écart ; le résultat n'a aucune valeur juridique "
                     "ni scientifique.\n"
                     "c) En-tête : date/heure, opérateurs, objectif, appareils (n° série), réactifs "
                     "(lot, péremption, concentration), mode opératoire, données brutes, observations, "
                     "calculs, conclusion, signatures."},
        ],
        "bareme": ("Barème : 10 QCM × 0,5 pt · 3 exercices (8+8+10) · 1 étude de cas (9) = 40 points. "
                   "Formule littérale 30 % · application numérique avec unités 30 % · chiffres "
                   "significatifs 10 % · interprétation critique 30 %. Toute valeur sans unité : "
                   "−0,5 pt."),
    },
}
