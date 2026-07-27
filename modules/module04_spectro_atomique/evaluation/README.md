# Module 4 — Évaluation

**L3 Techniques de laboratoire en Biochimie-Génétique** — Semestre 5, UEF 3.1

Chaîne de production identique à celle du module 4 : un référentiel de contenu unique en
Markdown alimente les PDF d'évaluation (énoncés et corrigés-barèmes), via le script Python
`build_eval_pdf.py` qui réutilise la même base technique que le module 3 (reportlab) en
appliquant une charte graphique brun-rouge sobre.

---

## Documents fournis

| Évaluation | Type | Durée | Barème | Sujet | Corrigé |
|---|---|---|---|---|---|
| Contrôle continu n° 1 | Chapitres 1–4 | 1 h 00 | 20 pts (synthèse 8 + calcul 8 + QCM 4) | `CC1_Sujet.md` → `output/M4_CC1_Sujet.pdf` | `CC1_Corrige.md` → `output/M4_CC1_Corrige.pdf` |
| Examen final | Tous chapitres | 1 h 30 | 20 pts (synthèse 10 + calcul 6 + QCM 4) | `ExamenFinal_Sujet.md` → `output/M4_ExamenFinal_Sujet.pdf` | `ExamenFinal_Corrige.md` → `output/M4_ExamenFinal_Corrige.pdf` |

## Pondération dans la note du module

La note finale du module 4 est calculée comme suit (cohérente avec `META["evaluation"]` du
fichier `contenu_module4.py`) :

```
Note finale = 0,20 × CC1 + 0,30 × comptes rendus de TP + 0,50 × Examen final
```

## Génération des PDF

```bash
cd evaluation
pip install reportlab markdown
python3 build_eval_pdf.py          # régénère les 4 PDF (~2 s)
```

Le script partage les fonctions de génération avec le module 3 et applique la charte
graphique spécifique du module 4 (en-tête `#5a2e0c`, corrigés en rouge sobre).

## Contenu scientifique évalué

- **CC1** : principes atomiques (Boltzmann, raies fines), instrumentation SAA (lampe HCL,
  modulation), atomisation FAAS/ETAAS, interférences et correction de fond, programme
  thermique du four graphite.
- **Examen final** : stratégie analytique complète (choix FAAS/ETAAS/ICP-AES/ICP-MS pour
  un cas concret), préparation d'échantillon (minéralisation micro-ondes), validation
  (LOD/LOQ, justesse, fidélité, incertitude), interprétation clinique/toxicologique.

## Sources

Tous les sujets et corrigés s'appuient sur le contenu scientifique et les exercices de
`scripts/contenu_module4.py` (référentiel unique). Les exercices de calcul reprennent les
données numériques du cours, garantissant une cohérence parfaite avec les TD existants.
