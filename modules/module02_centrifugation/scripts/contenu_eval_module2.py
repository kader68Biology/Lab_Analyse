#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 2 — CONTENU DES ÉPREUVES D'ÉVALUATION (CC1 + Examen final)
 Source de vérité pour build_eval_pdf.py et audit_eval.py
=============================================================================
"""
from contenu_module2 import META  # noqa: F401

EVAL = {
    "cc1": {
        "code": "CC1",
        "intitule": "Contrôle continu 1 — Centrifugation et fractionnement cellulaire",
        "duree": "1 h 30",
        "total": 20,
        "documents": "Documents non autorisés. Calculatrice simple autorisée. Réponses sur la copie.",
        "consignes": ("Cet exercice porte sur les chapitres 1 à 8 du cours. Il compte 10 épreuves pour "
                      "un total de 20 points. Barème détaillé en fin de sujet. Toute valeur numérique "
                      "doit être accompagnée de son unité."),
        "epreuves": [
            {"type": "qcm", "pts": 1,
             "q": "Le RCF (force relative de centrifugation) s'exprime par :",
             "props": ["RCF = rpm / 1000", "RCF = 1,118×10⁻⁵·r·(rpm)²", "RCF = r·ω",
                       "RCF = m·g", "RCF = constante machine"],
             "ok": 1,
             "just": "RCF = 1,118×10⁻⁵·r(mm)·(rpm)²."},
            {"type": "qcm", "pts": 1,
             "q": "Le facteur k d'un rotor vérifie :",
             "props": ["t·k variable entre rotors", "t·k = constante entre rotors",
                       "k indépendant de t", "k augmente avec la vitesse", "k = temps maximal"],
             "ok": 1,
             "just": "t·k est constant : rotor performant = petit k."},
            {"type": "qcm", "pts": 1,
             "q": "Un rotor à angle fixe se caractérise par :",
             "props": ["une trajectoire longue et un pellet régulier",
                       "une trajectoire courte, sédimentation rapide, pellet en pointe",
                       "une protection maximale des cellules", "un axe vertical de la cuve",
                       "une utilisation réservée à l'analytique"],
             "ok": 1,
             "just": "Angle fixe : trajectoire courte, pellet compact en pointe."},
            {"type": "qcm", "pts": 1,
             "q": "L'ultracentrifugation préparative atteint typiquement :",
             "props": ["< 1 000 g", "6 000 g", "50 000 g", "> 100 000 g", "1 g"],
             "ok": 3,
             "just": "Ultracentrifugation > 100 000 g (jusqu'à > 10⁶ g)."},
            {"type": "qcm", "pts": 1,
             "q": "L'équilibrage des tubes opposés doit être réalisé à :",
             "props": ["± 10 g", "± 1 g", "± 0,1 g", "± 100 mg seulement en analytique",
                       "pas nécessaire en basse vitesse"],
             "ok": 2,
             "just": "Équilibrage à ±0,1 g (mieux en ultra), même densité."},
            {"type": "qcm_multi", "pts": 2,
             "q": "Cochez les affirmations EXACTES (plusieurs réponses possibles) :",
             "props": ["Le RCF dépend du carré de la vitesse de rotation",
                       "En isopycnique, la position dépend du temps de centrifugation",
                       "En sédimentation différentielle, on arrête avant le fond",
                       "Le Percoll préserve la viabilité des cellules",
                       "Le rotor balancé donne toujours un pellet en pointe"],
             "ok": [0, 2, 3],
             "just": "Exactes : RCF ∝ (rpm)², arrêt avant le fond en différentielle, Percoll préserve "
                     "la viabilité. En isopycnique la position NE dépend PAS du temps ; le balancé donne "
                     "un pellet régulier, pas en pointe."},
            {"type": "court", "pts": 2,
             "q": "Définir le RCF et donner sa formule.",
             "corr": "RCF = force relative de centrifugation, accélération subie par l'échantillon "
                     "exprimée en multiples de g. RCF = 1,118×10⁻⁵·r(mm)·(rpm)²."},
            {"type": "court", "pts": 2,
             "q": "Distinguer séparation par vitesse de sédimentation et séparation isopycnique.",
             "corr": "Vitesse : on arrête avant le fond, position dépend du temps et de s (taille/densité). "
                     "Isopycnique : on va à l'équilibre, la particule s'arrête où la densité du milieu "
                     "= sa densité de flottabilité ; position indépendante du temps."},
            {"type": "court", "pts": 2,
             "q": "Citez trois consignes de sécurité absolues en ultracentrifugation.",
             "corr": "Équilibrer les tubes opposés à ±0,1 g ; ne jamais dépasser la vitesse maximale du "
                     "rotor ; établir le vide avant la pleine vitesse ; tubes compatibles et fermés."},
            {"type": "exercice", "pts": 7,
             "q": "Un homogénat hépatique présente une activité enzymatique de 200 U pour 40 mg de "
                  "protéine.\n"
                  "a) Calculer l'activité spécifique (AS) de l'homogénat (3 pts).\n"
                  "b) Après centrifugation à 10 000 g, le culot mitochondrial présente 150 U pour 6 mg "
                  "de protéine. Calculer son AS et l'enrichissement par rapport à l'homogénat (4 pts).",
             "corr": "a) AS_hom = 200/40 = 5,0 U/mg.\n"
                     "b) AS_culot = 150/6 = 25 U/mg ; enrichissement = 25/5,0 = 5,0×. Un bon "
                     "fractionnement donne un enrichissement élevé avec un rendement acceptable."},
        ],
        "bareme": ("Barème : 5 QCM × 1 pt · 1 QCM multiple × 2 pts · 3 questions courtes × 2 pts · "
                   "1 exercice × 7 pts = 20 points. QCM simple : 0 pt si faux (pas de pénalité). "
                   "QCM multiple : tous les points validés pour la bonne sélection."),
    },

    "final": {
        "code": "EXAMEN FINAL",
        "intitule": "Examen terminal — Centrifugation et fractionnement cellulaire",
        "duree": "2 h",
        "total": 40,
        "documents": "Documents non autorisés. Calculatrice autorisée. Réponses structurées et justifiées.",
        "consignes": ("L'épreuve porte sur l'ensemble du module (8 chapitres). Elle compte 10 QCM, "
                      "3 exercices et 1 étude de cas, pour un total de 40 points. Toute valeur "
                      "numérique doit être accompagnée de son unité et de ses chiffres significatifs."),
        "epreuves": [
            {"type": "qcm", "pts": 0.5,
             "q": "Doubler la vitesse de rotation d'un rotor multiplie le RCF par :",
             "props": ["2", "4", "√2", "1/2", "10"],
             "ok": 1,
             "just": "RCF ∝ (rpm)², donc ×4."},
            {"type": "qcm", "pts": 0.5,
             "q": "En séparation isopycnique, la position finale dépend :",
             "props": ["du temps de centrifugation", "de la densité de flottabilité de la particule",
                       "uniquement du rpm", "de l'équilibrage", "du rayon seul"],
             "ok": 1,
             "just": "À l'équilibre, position = où densité milieu = densité particule (indép. du temps)."},
            {"type": "qcm", "pts": 0.5,
             "q": "Le gradient de CsCl est surtout utilisé pour :",
             "props": ["les organites (cytosol)", "l'ADN et les virus (isopycnique)",
                       "les cellules vivantes", "la routines des mitochondries", "les protéines solubles"],
             "ok": 1,
             "just": "CsCl (ρ≈1,9) : isopycnique d'ADN/virus, longue durée."},
            {"type": "qcm", "pts": 0.5,
             "q": "Le rotor balancé (swing-bucket) est privilégié pour :",
             "props": ["la vitesse maximale", "la préservation de la viabilité cellulaire",
                       "les culots compacts en pointe", "l'ultracentrifugation analytique", "le fractionnement d'ADN"],
             "ok": 1,
             "just": "Balancé : trajectoire longue, meilleure viabilité cellulaire."},
            {"type": "qcm", "pts": 0.5,
             "q": "Une particule de densité 1,18 g/mL dans un gradient de saccharose 1,04→1,30 :",
             "props": ["culote au fond en isopycnique", "s'arrête à ρ=1,18 en isopycnique",
                       "ne migre jamais", "sédimente au sommet", "devient soluble"],
             "ok": 1,
             "just": "En isopycnique elle se stabilise à la hauteur où ρ_milieu = 1,18 g/mL."},
            {"type": "qcm", "pts": 0.5,
             "q": "L'ultracentrifugation analytique se distingue par :",
             "props": ["la récupération de matériel", "des optiques intégrées de mesure en continu",
                       "l'absence de vide", "un rotor à angle fixe unique", "une température ambiante"],
             "ok": 1,
             "just": "Analytique = mesure en continu (absorbance/interférométrie), pas de production."},
            {"type": "qcm", "pts": 0.5,
             "q": "Le cytochrome c oxydase est un marqueur de :",
             "props": ["cytosol", "mitochondries", "noyaux", "microsomes", "peroxysomes"],
             "ok": 1,
             "just": "Cytochrome c oxydase → mitochondries (culot 10 000 g)."},
            {"type": "qcm", "pts": 0.5,
             "q": "Un écart de 2 g entre deux tubes opposés à 30 000 rpm est :",
             "props": ["négligeable", "dangereux (forces asymétriques)", "nécessaire", "obligatoire", "sans effet"],
             "ok": 1,
             "just": "Déséquilibre → force asymétrique destructrice (vibrations, casse)."},
            {"type": "qcm", "pts": 0.5,
             "q": "Le facteur k d'un rotor sert à :",
             "props": ["mesurer la température", "comparer les temps de sédimentation entre rotors",
                       "calculer le RCF", "peser les tubes", "étalonner la balance"],
             "ok": 1,
             "just": "t·k constant : comparer l'efficacité des rotors."},
            {"type": "qcm", "pts": 0.5,
             "q": "Le Percoll est préféré au saccharose pour :",
             "props": ["les protéines", "la préservation de la viabilité des cellules",
                       "l'ADN", "les gradients denses > 1,5", "le fractionnement nucléaire"],
             "ok": 1,
             "just": "Percoll/Ficoll : faiblement osmolaires, préservent les cellules."},
            {"type": "exercice", "pts": 8,
             "q": "Un rotor de 120 mm de rayon tourne à 12 000 rpm.\n"
                  "a) Calculer le RCF (4 pts).\n"
                  "b) Même rotor réduit à 43 mm de rayon à 12 000 rpm : quel RCF (2 pts) ?\n"
                  "c) Si on double la vitesse (24 000 rpm, r = 120 mm), quel est le nouveau RCF (2 pts) ?",
             "corr": "a) RCF = 1,118×10⁻⁵ × 120 × (12000)² = 1,118×10⁻⁵ × 120 × 1,44×10⁸ "
                     "= 1,93×10⁵ g.\n"
                     "b) RCF = 1,118×10⁻⁵ × 43 × 1,44×10⁸ = 6,92×10⁴ g (linéaire en r).\n"
                     "c) Doubler rpm → RCF ×4 = 7,72×10⁵ g."},
            {"type": "exercice", "pts": 8,
             "q": "Une particule de densité 1,18 g/mL est placée dans un gradient de saccharose "
                  "1,04 → 1,30 g/mL, hauteur 4 cm.\n"
                  "a) Où s'arrête-t-elle en isopycnique (4 pts) ?\n"
                  "b) En sédimentation différentielle (même temps pour toutes), que se passe-t-il si on "
                  "double la vitesse (4 pts) ?",
             "corr": "a) Elle s'arrête à la hauteur z où ρ_milieu = 1,18 : z = 4 × (1,18−1,04)/(1,30−1,04) "
                     "= 4 × 0,14/0,26 = 2,15 cm du sommet.\n"
                     "b) En différentielle, doubler la vitesse multiplie la force par 4 : la particule "
                     "culote plus vite au fond ; seules les plus lentes restent en suspension — on gagne "
                     "en séparation mais on doit arrêter avant le fond."},
            {"type": "exercice", "pts": 10,
             "q": "Deux rotors : rotor 1 (k₁ = 150) et rotor 2 (k₂ = 50). On centrifuge une même "
                  "suspension.\n"
                  "a) Si le rotor 1 met 60 min, quel temps faut-il avec le rotor 2 pour la même "
                  "sédimentation (4 pts) ?\n"
                  "b) Pour une espèce de coefficient de sédimentation s = 1,0 Svedberg, donner le "
                  "temps de sédimentation dans chaque rotor (6 pts).",
             "corr": "a) t₂ = t₁·k₁/k₂ = 60 × 150/50 = 180 min. Plus k est petit, plus le rotor est "
                     "performant (ici rotor 2 plus rapide).\n"
                     "b) t = k/s : rotor 1 = 150/1,0 = 150 min ; rotor 2 = 50/1,0 = 50 min."},
            {"type": "exercice", "pts": 9,
             "q": "Étude de cas — sécurité en ultracentrifugation.\n"
                  "Un binôme veut lancer une course à 30 000 rpm mais deux tubes opposés diffèrent de "
                  "2 g. Le voyant de vide n'est pas encore établi.\n"
                  "a) Citez trois dangers immédiats (3 pts).\n"
                  "b) Estimez l'ordre de grandeur de la force asymétrique créée (3 pts).\n"
                  "c) Donnez trois consignes avant toute mise en route (3 pts).",
             "corr": "a) Dangers : rotor déséquilibré (vibrations destructrices, casse à >10⁵ g), "
                     "absence de vide (traînée aérodynamique, échauffement, dégradation), tubes "
                     "incompatibles/non fermés (projection).\n"
                     "b) À 30 000 rpm, un déséquilibre de 2 g crée une force centrifuge asymétrique "
                     "équivalente à plusieurs dizaines de kg pulsant le rotor hors axe : destruction "
                     "mécanique quasi certaine.\n"
                     "c) Consignes : équilibrer à ±0,1 g avec milieu de même densité ; attendre "
                     "l'établissement complet du vide ; vérifier vitesse maximale et intégrité du "
                     "rotor ; tubes compatibles et fermés."},
        ],
        "bareme": ("Barème : 10 QCM × 0,5 pt · 3 exercices (8+8+10) · 1 étude de cas (9) = 40 points. "
                   "Formule littérale 30 % · application numérique avec unités 30 % · chiffres "
                   "significatifs 10 % · interprétation critique 30 %. Toute valeur sans unité : −0,5 pt."),
    },
}
