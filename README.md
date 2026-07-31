# Lab_Analyse — Supports pédagogiques L3 Techniques de laboratoire

**Licence 3 — Techniques de laboratoire en biochimie-génétique**
Semestre 5 · Unité d'enseignement fondamentale UEF 3.1

Dépôt des supports d'enseignement des modules d'analyse instrumentale : spectrophotométrie
moléculaire, spectrophotométrie atomique, techniques de chromatographie et techniques
d'électrophorèse. Chaque module est produit par une chaîne entièrement scriptée à partir d'un
référentiel de contenu unique.

---

## Modules

| Module | Intitulé | Volume | ECTS | Dossier |
|---|---|---|---|---|
| 3 | Spectrophotométrie moléculaire | 30 h (12 CM · 9 TD · 9 TP) | 3 | [`modules/module03_spectrophotometrie/`](modules/module03_spectrophotometrie/) |
| 4 | Spectrophotométrie atomique | 16 h (7 CM · 4 TD · 5 TP) | 2 | [`modules/module04_spectro_atomique/`](modules/module04_spectro_atomique/) |
| 5 | Techniques de chromatographie | 20 h (8 CM · 6 TD · 6 TP) | 2 | [`modules/module05_chromatographie/`](modules/module05_chromatographie/) |
| 6 | Techniques d'électrophorèse | 20 h (8 CM · 6 TD · 6 TP) | 2 | [`modules/module06_electrophorese/`](modules/module06_electrophorese/) |

Le fichier [`index.html`](index.html) constitue le portail d'accès aux quatre modules.

---

## Structure d'un module

```
modules/moduleXX_nom/
├── README.md              documentation du module et de sa chaîne de production
├── scripts/               chaîne de production Python
│   ├── contenu_*.py       RÉFÉRENTIEL DE CONTENU — source unique de vérité
│   ├── figures_*.py       planches scientifiques (PNG 300 dpi + SVG)
│   ├── docx_*.py          polycopiés Cours / TD / TP
│   ├── pptx_*.py          diaporama 16:9
│   ├── html_*.py          version web interactive autonome
│   ├── audit_*.py         audit technique (44 critères) + audit oral transcrit
│   └── build_all.py       orchestrateur de toute la chaîne
├── figures/               planches générées
├── output/                polycopiés .docx et diaporama .pptx
├── web/                   page HTML autonome (figures en base64)
├── audit/                 audit technique et oral transcrit (.docx et .md)
└── evaluation/            sujets et corrigés-barèmes
    ├── *_Sujet.md, *_Corrige.md
    ├── build_eval_pdf.py  génération des PDF
    ├── audit_eval.py      audit des livrables (24 critères)
    └── output/            PDF générés
```

---

## Régénérer un module

```bash
pip install --break-system-packages python-docx python-pptx matplotlib numpy pillow reportlab markdown

# Supports de cours, TD, TP, diaporama, web et audit
cd modules/module06_electrophorese/scripts
python3 build_all.py

# Sujets et corrigés d'évaluation
cd ../evaluation
python3 build_eval_pdf.py
python3 audit_eval.py
```

Le principe est identique pour les quatre modules : **modifier le seul fichier `contenu_*.py` puis
relancer `build_all.py`** met à jour simultanément les polycopiés Word, le diaporama, la version
web et l'audit — aucune ressaisie n'est nécessaire.

---

## Contrôle qualité

Chaque module fait l'objet de deux audits programmatiques qui inspectent les fichiers réellement
produits, et non des valeurs déclarées :

| Audit | Portée | Critères | Script |
|---|---|---|---|
| Audit technique | format de page, marges, polices, interligne, hiérarchie de titres, couleurs d'en-tête, encadrés, illustrations, volume rédactionnel, ratio 16:9, densité de texte, chevauchements | **44** | `scripts/audit_*.py` |
| Audit d'évaluation | présence et taille des sources et des PDF, structure des épreuves, cohérence du barème | **24** | `evaluation/audit_eval.py` |

Les quatre modules sont actuellement à **44/44** et **24/24**.

---

## Chartes graphiques

| Module | Couleur principale | Police | Interligne | Marges |
|---|---|---|---|---|
| 3 — Spectrophotométrie moléculaire | `#003366` (bleu marine) | Times New Roman 12 pt | 1,5 | 2,5 cm |
| 4 — Spectrophotométrie atomique | `#003366` / `#5a2e0c` | Times New Roman 12 pt | 1,5 | 2,5 cm |
| 5 — Techniques de chromatographie | `#0d4f3c` (vert sombre) | Calibri 11 pt / Calibri Light | 1,15 | 2,0 cm |
| 6 — Techniques d'électrophorèse | `#003366` / `#6a1b9a` (violet) | Times New Roman 12 pt | 1,5 | 2,5 cm |

Les corrigés-barèmes des modules 5 et 6 sont composés en rouge sobre `#a02c2c`.

---

## Licence

Voir [`LICENSE`](LICENSE). Supports pédagogiques — reproduction autorisée dans le cadre de
l'enseignement.
