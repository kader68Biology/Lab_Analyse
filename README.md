# Lab_Analyse — Dispositif pédagogique de techniques de laboratoire (L3)

Ensemble de ressources pédagogiques générées **par script** (source unique de vérité → 4 formats)
pour la licence 3 « Techniques de laboratoire en biochimie-génétique ».

## Modules livrés

| Répertoire | Intitulé | Volume | Format |
|---|---|---|---|
| `modules/module01_Laboratoire/` | Sécurité au laboratoire, métrologie, préparation des solutions et dilutions | 16 h | DOCX + PPTX + HTML + audit |
| `modules/module02_centrifugation/` | Centrifugation et fractionnement cellulaire | 20 h | DOCX + PPTX + HTML + audit |
| `modules/module04_spectrophotometrie/` | Spectrophotométrie atomique et moléculaire | 16 h | DOCX + PPTX + HTML + audit |

## Sorties par module

Chaque module produit, de façon reproductible :

- **3 polycopiés Word** : cours magistral (8 chapitres), TD (questions de synthèse, exercices corrigés,
  QCM justifié), TP (protocoles quantifiés pour 5 binômes) — charte A4 / TNR 12 pt / interligne 1,5 /
  en-têtes de tableaux `#003366` / encadrés colorés / pied de page avec champ `PAGE`.
- **1 diaporama PowerPoint 16:9** : cours illustré, questions de réflexion, récapitulatifs, TD, TP,
  QCM, synthèse — contrôle automatique anti-chevauchement.
- **1 page web HTML autonome** : recherche plein texte, QCM auto-corrigé (barème −0,25), calculateurs
  interactifs, progression persistante (localStorage), mode sombre et impression.
- **1 audit** : inspection programmatique des fichiers + audit oral transcrit en texte.
- **4 PDF d'évaluation** : CC1 (sujet + corrigé) et Examen final (sujet + corrigé), générés par
  `build_eval_pdf.py` et vérifiés par `audit_eval.py` (bilan 25/25 critères). Contenu défini dans
  `contenu_eval_moduleX.py`.

## Comment (re)générer

Chaque module est autonome. Depuis `modules/<module>/scripts/` :

```bash
python3 build_all.py            # figures + docx + pptx + html + audit
python3 build_all.py --only docx
python3 build_all.py --only pptx
python3 build_all.py --only html
python3 build_all.py --only audit
python3 build_all.py --only figures
```

Dépendances : `numpy`, `matplotlib`, `python-docx`, `python-pptx`.

## Architecture logicielle

```
contenu_moduleX.py   → référentiel unique (META, COURS, TD, QCM, TP, BIBLIO, GLOSSAIRE)
figures_moduleX.py   → 12 planches scientifiques (PNG 300 dpi + SVG)
docx_moduleX.py      → générateur de polycopiés Word (classe PolyBuilder, charte imposée)
pptx_moduleX.py      → générateur de diaporama (classe Deck, contrôle anti-chevauchement)
html_moduleX.py      → générateur de page web interactive
audit_moduleX.py     → audit technique + audit oral transcrit
build_all.py         → orchestre les 5 étapes
```

La modification d'`contenu_moduleX.py` (ajout d'un chapitre, d'un QCM, d'un TP) se propage
automatiquement aux 4 formats et à l'audit, sans toucher aux scripts de rendu.
