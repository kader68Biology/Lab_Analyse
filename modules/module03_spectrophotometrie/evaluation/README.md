# Module 3 — Évaluation

**L3 Techniques de laboratoire en Biochimie-Génétique** — Semestre 5, UEF 3.1

Chaîne de production identique à celle du module 3 : un référentiel de contenu unique en
Markdown alimente les PDF d'évaluation (énoncés et corrigés-barèmes), via le script Python
`build_eval_pdf.py` qui s'appuie sur `reportlab` pour la mise en page.

---

## Documents fournis

| Évaluation | Type | Durée | Barème | Sujet | Corrigé |
|---|---|---|---|---|---|
| Contrôle continu n° 1 | Chapitres 1–5 | 1 h 30 | 20 pts (synthèse 8 + calcul 8 + QCM 4) | `CC1_Sujet.md` → `output/M3_CC1_Sujet.pdf` | `CC1_Corrige.md` → `output/M3_CC1_Corrige.pdf` |
| Contrôle continu n° 2 | Chapitres 6–9 | 1 h 30 | 20 pts | `CC2_Sujet.md` → `output/M3_CC2_Sujet.pdf` | `CC2_Corrige.md` → `output/M3_CC2_Corrige.pdf` |
| Examen final | Tous chapitres | 2 h 00 | 20 pts (synthèse 10 + calcul 6 + QCM 4) | `ExamenFinal_Sujet.md` → `output/M3_ExamenFinal_Sujet.pdf` | `ExamenFinal_Corrige.md` → `output/M3_ExamenFinal_Corrige.pdf` |

## Pondération dans la note du module

La note finale du module 3 est calculée comme suit (cohérente avec `META["evaluation"]` du
fichier `contenu_module3.py`) :

```
Note finale = 0,20 × (CC1 + CC2) / 2 + 0,30 × comptes rendus de TP + 0,50 × Examen final
```

## Génération des PDF

```bash
cd evaluation
pip install reportlab markdown
python3 build_eval_pdf.py          # régénère les 6 PDF (~2 s)
```

Le script respecte la charte graphique du module (en-tête `#003366`, Calibri 10,5 pt,
interligne 1,15, marges 2 cm, pagination centrée) et distingue visuellement les corrigés
par une teinte rouge sobre afin d'éviter toute confusion lors de l'impression.

## Contenu scientifique évalué

- **CC1** : fondements physiques, Beer-Lambert, instrumentation, dosage des acides nucléiques
  et des protéines (A₂₈₀, Bradford, Lowry, BCA).
- **CC2** : spectrofluorimétrie (Jablonski, Stokes, filtres), FRET (théorie et pratique),
  dichroïsme circulaire (signature α-hélice, Tm), SPR (Langmuir 1:1, K_D, artefacts).
- **Examen final** : stratégie analytique complète (choix de méthode, contrôles qualité,
  interprétation critique) sur l'ensemble du module.

## Sources

Tous les sujets et corrigés s'appuient sur le contenu scientifique et les exercices de
`scripts/contenu_module3.py` (référentiel unique). Les exercices de calcul reprennent les
données numériques du cours, garantissant une cohérence parfaite avec les TD existants.
