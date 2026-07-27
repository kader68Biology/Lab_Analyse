# Module 3 — Spectrophotométrie moléculaire

## Contrôle continu n° 2 — **Corrigé-barème détaillé**

**L3 Techniques de laboratoire en Biochimie-Génétique** · Semestre 5 · UEF 3.1
**Durée : 1 h 30** · Total 20 points

---

## PARTIE A — Synthèse (8 points)

### Sujet A1 — Corrigé

#### Question 1 (2 pts) — Signature spectrale CD

**Réponse attendue** *(2 pts — 0,5 par sous-item)* :

- **(0,5 pt)** Une protéine en α-hélice présente un **doublet de minima à 208 et 222 nm** (transitions π→π* et n→π* de la liaison peptidique) accompagné d'un **fort maximum positif vers 191–193 nm**.
- **(0,5 pt)** Lecture quantitative sur l'énoncé : ellipticité molaire par résidu à 222 nm = [θ]_MRW = (θ × MRW)/(10 × ℓ × c) avec MRW = 28 500/(245−1) = **116,7 g·mol⁻¹**, c = 0,150 mg/mL, ℓ = 0,10 cm, θ (en mdeg) lu sur le spectre.
- **(0,5 pt)** Si le spectre fourni montre [θ]₂₂₂ ≈ −10 000 deg·cm²·dmol⁻¹, on conclut à une protéine **partiellement hélicoïdale** (~30 % d'hélicité).
- **(0,5 pt)** **EF sanctionnés** : attribuer le doublet 208/222 à un feuillet β (−1 pt) ; confondre θ et [θ] (−0,5 pt) ; oublier de calculer MRW (−0,5 pt).

#### Question 2 (2 pts) — Pourcentage d'hélicité

**Réponse attendue** *(2 pts)* :

- **(1 pt)** **Méthode 1** (rapport direct) : % hélice = ([θ]₂₂₂_obs / −33 000) × 100. Exemple : pour [θ]₂₂₂ = −10 000 : % hélice = **30,3 %**.
- **(0,5 pt)** **Méthode 2** (formule de longueur de chaîne) : [θ]_max = −39 500 × (1 − 2,57/n) = −39 500 × (1 − 2,57/245) = −39 500 × 0,9895 = −39 086. Soit % hélice = ([θ]₂₂₂ / −39 086) × 100 = 25,6 %.
- **(0,5 pt)** Cohérence : les deux méthodes donnent des valeurs proches (25–30 %) ; la méthode 1 surestime légèrement pour les protéines de grande taille. Conclusion : hélicité **modérée**, caractéristique d'un domaine mixte α/β.

#### Question 3 (2,5 pts) — Protocole d'acquisition

**Réponse attendue** *(2,5 pts — 0,5 par paramètre)* :

- **(0,5 pt)** **Cuve** : cylindrique ou rectangulaire en **quartz** (transparence 190–2 500 nm), trajet optique **0,1 à 1 mm** selon la concentration (à 0,15 mg/mL, 1 mm convient). Cuve scellée pour les mesures de fusion.
- **(0,5 pt)** **Tampon** : **phosphate de sodium 5 à 20 mM**, pH 7,0. Prohibés : Tris, HEPES, imidazole, EDTA > 50 µM, Cl⁻ > 50 mM (absorbent < 200 nm, font saturer le détecteur).
- **(0,5 pt)** **Gamme** : **190–260 nm** (UV lointain). Pas de **1 nm**, vitesse **20–50 nm/min**, temps de réponse **1 s**, **3 à 5 accumulations** pour le rapport signal/bruit. **Purger à l'azote** (3–5 L/min pendant 20 min) avant allumage de la lampe pour évacuer l'O₂ qui absorbe en dessous de 200 nm.
- **(0,5 pt)** **Soustraction du blanc** : spectre du tampon seul dans la même cuve, soustrait automatiquement. Vérifier que la tension HT (photomultiplicateur) reste **< 600 V** sur toute la plage — au-delà, les données ne sont pas exploitables.
- **(0,5 pt)** **Pièges** : (i) effet de la concentration (à 1 mg/mL, A est hors-gamme ; diluer) ; (ii) agrégation (centrifuger 10 min à 12 000 g avant mesure) ; (iii) absorption du tampon (cf. ci-dessus) ; (iv) contamination par les détergents ; (v) fluorescence résiduelle (vérifier avec un spectre d'émission).

#### Question 4 (1,5 pt) — Détermination du Tm

**Réponse attendue** *(1,5 pt)* :

- **(0,5 pt)** Protocole : suivre [θ]₂₂₂ en fonction de T (20 → 95 °C, rampe 1 °C/min). Tracer la sigmoïde, normaliser entre les lignes de base native (N) et dépliée (U) : f_U = ([θ]_obs − [θ]_N)/([θ]_U − [θ]_N).
- **(0,5 pt)** Le **Tm est la température pour laquelle f_U = 0,5**. À ce point, K = 1 et **ΔG° = −RT ln K = 0**. C'est la définition thermodynamique : états natif et déplié équiprobables.
- **(0,5 pt)** Conditions de validité : (i) **réversibilité** — vérifier par un cycle de refroidissement ; (ii) **modèle à deux états** — un seul point d'inflexion ; (iii) **équilibre thermodynamique** — vitesse de rampe assez lente. Si la transition est irréversible (agrégation), le Tm n'est qu'une « température apparente » et ne peut être interprété thermodynamiquement.

---

### Sujet A2 — Corrigé

#### Question 1 (2 pts) — K_D et t₁/₂

**Réponse attendue** *(2 pts)* :

- **(1 pt)** K_D = k_off/k_on = (1,4 × 10⁻⁴)/(2,8 × 10⁵) = 5,0 × 10⁻¹⁰ M = **0,50 nM**.
- **(0,5 pt)** t₁/₂ = ln 2 / k_off = 0,693/(1,4 × 10⁻⁴) = **4 950 s ≈ 82,5 min**.
- **(0,5 pt)** Interprétation : K_D ≈ 0,5 nM, soit une affinité sub-nanomolaire, **caractéristique d'un anticorps thérapeutique mature** (gamme 0,1–10 nM). t₁/₂ très long ⇒ complexe très stable, dosage possible à l'équilibre.

#### Question 2 (2 pts) — R_max théorique et qualité d'immobilisation

**Réponse attendue** *(2 pts)* :

- **(1 pt)** R_max théorique = (M_analyte/M_ligand) × R_ligand × n = (50/150) × 800 × 1 = **267 RU**.
- **(0,5 pt)** Écart : (290 − 267)/267 = +8,6 %. Valeur expérimentale légèrement supérieure au théorique, ce qui suggère soit un **léger excès stœchiométrique** (deux Fab par antigène dimérique), soit une **surestimation de R_ligand** ou une contribution de liaison non spécifique.
- **(0,5 pt)** Conclusion : immobilisation correcte, légèrement sur-stœchiométrique. R_max ≈ 290 RU est au-dessus du seuil recommandé de 100–200 RU pour éviter le transport de masse — il faudrait **diviser la densité par 2 ou 3** pour optimiser la mesure de k_on.

#### Question 3 (2,5 pts) — Trois artefacts SPR et parades

**Réponse attendue** *(2,5 pts — 0,8 par artefact)* :

- **(0,8 pt)** **Effet de masse (bulk shift)** : différence d'indice entre l'échantillon et le tampon. Parade : (i) canal de référence avec ligand non apparenté ou amine désactivée ; (ii) injection intercalée de tampon seul (double référence) ; (iii) matcher exactement la composition saline de l'échantillon et du tampon de course.
- **(0,8 pt)** **Limitation par transport de masse** : la diffusion de l'analyte vers la surface est plus lente que la fixation. Parade : (i) **R_max < 100 RU** ; (ii) **débit élevé 30–50 µL/min** ; (iii) géométrie de cellule favorable (geometrie planaire 2D).
- **(0,9 pt)** **Avidité (analyte multivalent)** : une IgG bivalente se fixe sur deux ligands, dissociation coopérative très improbable, k_off sous-estimé. Parade : (i) utiliser un **Fab monovalent** ; (ii) inverser l'orientation (analyte immobilisé, ligand injecté) ; (iii) réduire la densité de ligand pour rendre la bivalence impossible.

#### Question 4 (1,5 pt) — Contrôles avant publication

**Réponse attendue** *(1,5 pt — 0,3 par contrôle)* :

1. Donneur seul (mesure de l'autofluorescence et du bruit de fond)
2. Accepteur seul (vérification de l'absence de crosstalk dans le canal donneur)
3. Construction donneur-linker-accepteur (contrôle positif, FRET maximal)
4. Paire non interagissante (contrôle négatif, FRET basal)
5. **Titration** du rapport donneur/accepteur : le FRET véritable sature, le FRET stochastique croît linéairement
6. Validation par méthode orthogonale (co-immunoprécipitation, double hybride, ITC)
7. Validation par seconde modalité FRET (photoblanchiment de l'accepteur ou FLIM)

---

## PARTIE B — Calcul (8 points)

### Sujet B1 — Corrigé (FRET/FLIM)

#### Question 1 (2 pts) — Efficacité

**Réponse attendue** *(2 pts)* :

- **(1 pt)** E_initial = 1 − τ_DA/τ_D = 1 − 1,05/2,60 = 1 − 0,4038 = **0,596 (59,6 %)**
- **(1 pt)** E_ligand = 1 − 1,95/2,60 = 1 − 0,75 = **0,250 (25,0 %)**

#### Question 2 (2,5 pts) — Distances

**Réponse attendue** *(2,5 pts)* :

- **(1 pt)** r_initial = R₀ × ((1−E)/E)^(1/6) = 4,9 × ((1−0,596)/0,596)^(1/6) = 4,9 × (0,4040/0,596)^(1/6) = 4,9 × (0,6779)^(1/6) = 4,9 × 0,9253 = **4,53 nm**.
- **(1 pt)** r_ligand = 4,9 × ((1−0,250)/0,250)^(1/6) = 4,9 × (0,750/0,250)^(1/6) = 4,9 × (3,000)^(1/6) = 4,9 × 1,2009 = **5,88 nm**.
- **(0,5 pt)** Conclusion : la liaison du ligand **éloigne** les deux fluorophores de 4,53 à 5,88 nm, soit +1,35 nm. Le senseur adopte une conformation plus ouverte. La mesure par FLIM (durée de vie) est **indépendante des concentrations locales** et de la diaphonie spectrale, ce qui la rend plus robuste que le rapport d'intensités.

#### Question 3 (1,5 pt) — Efficacité à 1,5 × R₀ et 2 × R₀

**Réponse attendue** *(1,5 pt)* :

- **(0,75 pt)** À r = 1,5 R₀ = 7,35 nm : E = R₀⁶/(R₀⁶ + (1,5R₀)⁶) = 1/(1 + 1,5⁶) = 1/(1 + 11,39) = 1/12,39 = **0,0807 (8,1 %)**.
- **(0,75 pt)** À r = 2 R₀ = 9,8 nm : E = 1/(1 + 2⁶) = 1/(1 + 64) = 1/65 = **0,0154 (1,5 %)**. Au-delà de 2 R₀, le signal est dans le bruit — c'est la base physique de la limite de 10 nm communément admise.

#### Question 4 (2 pts) — Avantages du FLIM

**Réponse attendue** *(2 pts — 1 pt par avantage)* :

- **(1 pt)** **Indépendance vis-à-vis des concentrations** : la durée de vie est une propriété intrinsèque de l'état excité, indépendante du nombre de fluorophores. Le rapport d'intensités, lui, dépend des concentrations relatives du donneur et de l'accepteur (FRET stochastique) et de l'efficacité d'excitation.
- **(1 pt)** **Absence de diaphonie spectrale (crosstalk)** : le FLIM ne mesure que la décroissance temporelle du donneur ; pas besoin de correction de bleed-through, contrairement au ratio d'intensités qui exige trois corrections (donneur dans canal donneur, donneur dans canal accepteur, accepteur dans canal accepteur).

---

### Sujet B2 — Corrigé (CD et fusion)

#### Question 1 (1 pt) — MRW

**Réponse attendue** *(1 pt)* : MRW = M/(n−1) = 18 500/(168−1) = 18 500/167 = **110,8 g·mol⁻¹ par résidu** — valeur conforme à la moyenne usuelle de 110.

#### Question 2 (2,5 pts) — Ellipticité molaire et hélicité

**Réponse attendue** *(2,5 pts)* :

- **(1,5 pt)** [θ]_MRW = (θ × MRW)/(10 × ℓ × c), avec θ = −18,4 mdeg = −0,0184 deg, ℓ = 0,10 cm, c = 0,150 mg/mL = 1,50 × 10⁻⁴ g/mL :
  [θ] = (−0,0184 × 110,8)/(10 × 0,10 × 1,50 × 10⁻⁴) = −2,0387/(1,50 × 10⁻⁴) = **−13 591 deg·cm²·dmol⁻¹**
- **(0,5 pt)** % hélice (méthode directe) = ([θ]₂₂₂ / −33 000) × 100 = 13 591/33 000 × 100 = **41,2 %**.
- **(0,5 pt)** % hélice (méthode corrigée) : [θ]_max = −39 500 × (1 − 2,57/168) = −39 500 × (1 − 0,0153) = −38 896. % hélice = 13 591/38 896 × 100 = **34,9 %**. On retient une hélicité entre **35 et 41 %**.

#### Question 3 (2,5 pts) — f_U, K et ΔG°

**Réponse attendue** *(2,5 pts)* :

- **(1 pt)** f_U(58 °C) = ([θ]_obs − [θ]_N)/([θ]_U − [θ]_N) = (−13 500 − (−21 500))/(−3 000 − (−21 500)) = 8 000/18 500 = **0,432**.
- **(0,75 pt)** K = f_U/(1−f_U) = 0,432/0,568 = **0,761**.
- **(0,75 pt)** ΔG° = −RT ln K = −8,314 × 331,15 × ln(0,761) = −2 753,5 × (−0,273) = **+752 J·mol⁻¹**.
- **Interprétation** : à 58 °C, la forme native est légèrement plus stable que la forme dépliée (ΔG° > 0). La protéine commence à peine à se déplier.

#### Question 4 (2 pts) — Réversibilité

**Réponse attendue** *(2 pts)* :

- **(1 pt)** f_U(62 °C) = (−12 250 + 21 500)/(−3 000 + 21 500) = 9 250/18 500 = **0,500**. Donc **62 °C est le Tm** de cette protéine.
- **(1 pt)** **Vérification expérimentale de la réversibilité** : après la montée à 95 °C, on refroidit lentement (1 °C/min) jusqu'à 20 °C, et on réacquiert le spectre à 222 nm. Si le signal retrouve sa valeur initiale à ±5 %, la transition est réversible (modèle à deux états). Si la valeur est plus faible (perte de signal) ou plus élevée, une **agrégation irréversible** s'est produite et le Tm n'est qu'une température apparente.

---

## PARTIE C — QCM commun (4 points)

| Q | Réponse | Explication |
|---|---|---|
| 1 | b | Kasha : émission depuis S₁(v=0), indépendante de λ_ex |
| 2 | b | Stokes = relaxation vibrationnelle dans S₁ |
| 3 | a | DAPI 358/461 ; FITC 495/519 ; mCherry 587/610 ; EtBr 518/605 |
| 4 | a | Filtre interne : A_ex > 0,05 |
| 5 | b | 2–10 nm (Förster) |
| 6 | a | E = 1 − F_DA/F_D = 1 − τ_DA/τ_D |
| 7 | b | R₀ = (8,79 × 10⁻⁵ × κ² × n⁻⁴ × Φ_D × J)^(1/6) |
| 8 | a | κ² = 2/3 en isotropie rapide |
| 9 | a | α-hélice : 208 + 222 nm |
| 10 | a | Phosphate ; pas Tris/HEPES/Cl⁻ |
| 11 | a | Tm : f_U = 0,5, K = 1, ΔG° = 0 |
| 12 | b | 1 RU ≈ 1 pg·mm⁻² |
| 13 | a | K_D = k_off/k_on |
| 14 | a | t₁/₂ = ln 2 / k_off |
| 15 | b | Densité de ligand et débit |
| 16 | a | Pas de régénération possible ⇒ SCK |

---

## Grille de notation récapitulative

| Partie | Points |
|---|---|
| A — Synthèse (Q1–Q4) | 8 |
| B — Calcul (Q1–Q4 ou Q5) | 8 |
| C — QCM (16 questions) | 4 |
| **TOTAL** | **20** |

*Le corrigé respecte la nomenclature du module 3 et suit la grille de notation standard. Les erreurs fréquentes sont signalées pour permettre une remédiation ciblée.*
