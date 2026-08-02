# Module 6 — Évaluation

**L3 Techniques de laboratoire en Biochimie-Génétique** — Semestre 5, UEF 3.1

Même chaîne de production que les modules 3, 4 et 5 : les sujets et corrigés sont rédigés en
Markdown et convertis en PDF par `build_eval_pdf.py` (reportlab), en appliquant la charte graphique
du module 6 — en-tête bleu marine `#003366` et corrigés-barèmes en rouge sobre `#a02c2c`.

---

## Documents fournis

| Évaluation | Programme | Durée | Barème | Sujet | Corrigé |
|---|---|---|---|---|---|
| Contrôle continu n° 1 | Chapitres 1–4 | 1 h 30 | 20 pts (synthèse 8 + calcul 8 + QCM 4) | `CC1_Sujet.md` → `output/M6_CC1_Sujet.pdf` | `CC1_Corrige.md` → `output/M6_CC1_Corrige.pdf` |
| Examen final | Tous chapitres | 1 h 30 | 20 pts (synthèse 10 + calcul 6 + QCM 4) | `ExamenFinal_Sujet.md` → `output/M6_ExamenFinal_Sujet.pdf` | `ExamenFinal_Corrige.md` → `output/M6_ExamenFinal_Corrige.pdf` |

Chaque épreuve propose **deux sujets au choix** en partie A (synthèse) et **deux sujets au choix**
en partie B (calcul) ; le QCM de 16 items est commun.

## Pondération dans la note du module

Cohérente avec `META["evaluation"]` du fichier `scripts/content_module6_electro.py` :

```
Note finale = 0,20 × CC1 + 0,30 × comptes rendus de TP + 0,50 × Examen final
```

## Génération et vérification

```bash
cd evaluation
pip install --break-system-packages reportlab markdown
python3 build_eval_pdf.py     # régénère les 4 PDF (~1 s)
python3 audit_eval.py         # audit des livrables → 24/24 critères conformes
```

L'audit inspecte six critères par document : présence de la source Markdown, présence du PDF,
taille de la source, taille du PDF, structure (parties A / B / C et barème), et cohérence du
barème (total de 20 points et rappel de la pondération). Score attendu : **24/24**.

## Contenu scientifique évalué

- **CC1 (chapitres 1 à 4)** : bilan des forces et établissement de v = qE/(6πηr), mobilité
  électrophorétique et son intérêt, démonstration de l'impossibilité de séparer l'ADN en solution
  libre, les trois régimes de migration, les trois effets du SDS, les trois discontinuités du
  système de Laemmli et le mécanisme de l'empilement, effet Joule et échauffement du tampon,
  droite d'étalonnage log M = f(Rf) sur agarose et contrôle de cohérence des tailles.
- **Examen final (tous chapitres)** : stratégie analytique complète sur un cas concret (protéine
  de stress hydrique du blé, de l'extraction à l'identification), comparaison structurée des trois
  régimes électrophorétiques, auto-correction en focalisation isoélectrique et notion de
  volts-heures, limite des 50 kb et principe de la PFGE, raisonnement quantitatif sur le rapport
  surface/volume en électrophorèse capillaire, SDS-PAGE et quantification densitométrique d'un
  Western blot avec vérification de la linéarité, choix méthodologique chiffré (génotypage de
  microsatellites, séparation d'isoformes sur bandelette zoom, contrôle d'intégrité d'un ADN de
  haute masse).

## Corrigés-barèmes

Les corrigés sont conçus pour être utilisés directement par le correcteur. Ils précisent, pour
chaque question :

- la **réponse attendue**, découpée en éléments notés séparément ;
- la **répartition des points** au quart de point près ;
- les **erreurs fréquentes (EF)** à sanctionner, avec la pénalité associée ;
- une **synthèse finale des erreurs les plus courantes**, destinée à la séance de correction.

## Sources

Tous les sujets et corrigés s'appuient sur le contenu scientifique et les exercices de
`scripts/content_module6_electro.py` (référentiel unique). Les données numériques des exercices de
calcul ont été vérifiées indépendamment par calcul et sont cohérentes avec les corrigés du
fascicule de travaux dirigés, ce qui garantit l'absence de contradiction entre les supports.
