# Lab Analyse — Spectrophotométrie moléculaire et atomique

**Licence 3 — Techniques de laboratoire en Biochimie-Génétique** · Semestre 5 · UEF 3.1

Ce dépôt regroupe l'ensemble des supports pédagogiques (cours, TD, TP, diaporamas, versions web interactives, audits) et des **dispositifs d'évaluation** (contrôles continus, examens finaux, corrigés-barèmes) pour deux modules de spectrophotométrie :

| Module | Thème | Volume | Crédits |
|---|---|---|---|
| **Module 3** | [Spectrophotométrie **moléculaire**](modules/module03_spectrophotometrie/) | 30 h (12 CM · 9 TD · 9 TP) | 3 ECTS |
| **Module 4** | [Spectrophotométrie **atomique**](modules/module04_spectro_atomique/) | 16 h (7 CM · 4 TD · 5 TP) | 2 ECTS |

## 🎯 Objectifs pédagogiques

- **Module 3** — Maîtriser les méthodes d'absorption UV-visible, de spectrofluorimétrie, de FRET, de dichroïsme circulaire et de SPR appliquées aux biomolécules (acides nucléiques, protéines).
- **Module 4** — Maîtriser les méthodes d'absorption atomique (SAA, ETAAS), d'émission (ICP-AES) et de spectrométrie de masse (ICP-MS) pour l'analyse élémentaire biologique.

## 📂 Structure du dépôt

```
Lab_Analyse/
├── README.md                          ← ce fichier
├── LICENSE                            ← licence MIT
├── index.html                         ← page d'accueil du dépôt
└── modules/
    ├── module03_spectrophotometrie/  ← Module 3 : spectrophotométrie moléculaire
    │   ├── README.md
    │   ├── cours/td/tp/figures/output/web/audit/  (sources et livrables)
    │   └── evaluation/                ← contrôles continus + examens finaux
    │       ├── README.md
    │       ├── CC1_Sujet.md / CC1_Corrige.md
    │       ├── CC2_Sujet.md / CC2_Corrige.md
    │       ├── ExamenFinal_Sujet.md / ExamenFinal_Corrige.md
    │       ├── build_eval_pdf.py      ← génération des PDF
    │       ├── audit_eval.py          ← vérification de conformité
    │       └── output/                ← PDF mis en page
    └── module04_spectro_atomique/     ← Module 4 : spectrophotométrie atomique
        ├── README.md
        ├── cours/td/tp/figures/output/web/audit/  (sources et livrables)
        └── evaluation/                ← CC1 + Examen final + corrigés
```

## 🛠️ Chaîne de production

Chaque module suit la même architecture de production, héritée d'un **référentiel unique** (`scripts/contenu_moduleX.py`) qui alimente automatiquement :

- les polycopiés Word (`.docx`)
- le diaporama PowerPoint (`.pptx`)
- la version web interactive (HTML)
- l'audit technique et oral transcrit

Pour régénérer l'ensemble des livrables d'un module :

```bash
cd modules/module03_spectrophotometrie/scripts
pip install python-docx python-pptx matplotlib numpy pillow
python3 build_all.py          # ~25 s
```

Pour les **dispositifs d'évaluation** :

```bash
cd modules/module03_spectrophotometrie/evaluation
python3 build_eval_pdf.py     # génère les PDF
python3 audit_eval.py         # vérifie la conformité (24/24 attendu)
```

## 📊 Audits

| Module | Audit technique cours | Audit évaluation |
|---|---|---|
| Module 3 | 44/44 critères conformes | 24/24 critères conformes |
| Module 4 | 44/44 critères conformes | 16/16 critères conformes |

## 📚 Évaluation des modules

- **Module 3** : Contrôle continu TD 20 % · Comptes rendus de TP 30 % · Examen terminal écrit 2 h 50 % (1 exercice de calcul, 1 question de synthèse, 20 QCM).
- **Module 4** : Contrôle continu TD 20 % · Comptes rendus de TP 30 % · Examen terminal écrit 1 h 30 50 % (1 exercice de calcul, 1 question de synthèse, 15 QCM).

## 🔗 Liens utiles

- [Page d'accueil interactive](index.html)
- [PR #2 — Dispositifs d'évaluation](https://github.com/kader68Biology/Lab_Analyse/pull/2)
- [Release v1.1](https://github.com/kader68Biology/Lab_Analyse/releases/tag/v1.1)

## 📜 Licence

Ce dépôt est distribué sous licence MIT — voir le fichier [LICENSE](LICENSE).
