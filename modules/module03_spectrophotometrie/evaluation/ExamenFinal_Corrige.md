# Module 3 — Spectrophotométrie moléculaire

## Examen final — **Corrigé-barème détaillé**

**L3 Techniques de laboratoire en Biochimie-Génétique** · Session mai 2026
**Durée : 2 h 00** · Total 20 points

---

## Question de synthèse (10 points)

### Partie 1 — Dosage par absorbance UV (3,5 pts)

#### Question 1 (1,5 pt) — ε₂₈₀ et A¹%₁cm

**Réponse attendue** *(1,5 pt)* :

- ε₂₈₀ = 6 × 5 500 + 14 × 1 490 + 5 × 125 = 33 000 + 20 860 + 625 = **54 485 L·mol⁻¹·cm⁻¹** *(0,75 pt)*
- A¹%₁cm = ε × 10 / M = 54 485 × 10 / 52 300 = **10,4** *(0,75 pt)*

#### Question 2 (1 pt) — Difficultés de la mesure directe

**Réponse attendue** *(1 pt — 0,5 par raison)* :

- **(0,5 pt)** À 2 mg/mL, A₂₈₀ = 2 × 10,4 = **20,8** : bien au-delà de A = 1, la mesure est dans la zone où la lumière parasite domine et où les déviations sont majeures. Une dilution d'un facteur 20–50 est indispensable.
- **(0,5 pt)** Le Tween 20 (détergent) et le glycérol absorbent à 280 nm et créent un **fond spectral non spécifique**, qui surestime l'absorbance. Il faut soustraire ce fond par un blanc matrice.

#### Question 3 (1 pt) — Protocole de dilution

**Réponse attendue** *(1 pt)* :

- Dilution au 1/40 (50 µL + 1 950 µL de tampon) ⇒ C_dil = 0,05 mg/mL ⇒ A₂₈₀ = 0,05 × 10,4 = **0,52** ⇒ dans la zone optimale [0,2 ; 0,8]. *(0,5 pt)*
- Cuve : quartz (UV), trajet 1 cm, mesure contre blanc matrice (tampon dilué au 1/40). *(0,25 pt)*
- Vérifier aussi A₃₂₀ < 0,02 et le ratio A₂₆₀/A₂₈₀ pour exclure les contaminations. *(0,25 pt)*

---

### Partie 2 — Choix et mise en œuvre d'un dosage colorimétrique (3,5 pts)

#### Question 4 (1,5 pt) — Comparaison Bradford / Lowry / BCA

**Réponse attendue** *(1,5 pt)* :

| Critère | Bradford | Lowry | BCA |
|---|---|---|---|
| Tween 20 (0,01 %) | **incompatible dès 0,05 %** | interfère modérément | **toléré** |
| Glycérol (5 %) | peu d'effet | peu d'effet | peu d'effet |
| Sels (PBS) | tolérant | interfère | tolérant |
| Variabilité inter-protéines | ±30 % | ±15 % | ±10 % |
| Linéarité | non linéaire | non linéaire | quasi linéaire |

- **Méthode retenue : BCA** (compatibilité avec Tween 20, glycérol, sels, faible variabilité). *(0,5 pt)*
- Si la formulation contient un agent réducteur (DTT, β-ME), utiliser une trousse BCA « reducing agent compatible ». *(0,5 pt)*
- Sinon, alternative : précipitation TCA (10 %, 30 min sur glace) + reprise en NaOH 0,1 M + dosage BCA classique. *(0,5 pt)*

#### Question 5 (1 pt) — Gamme d'étalonnage BSA

**Réponse attendue** *(1 pt)* :

- 6 points couvrant la zone linéaire : **0 ; 1,25 ; 2,5 ; 5,0 ; 10,0 ; 20,0 µg/mL** *(0,25 pt)*
- Justification BSA : disponibilité, pureté, étalon historique, traçabilité (NIST). Variabilité ±10–30 % avec BCA : à mentionner explicitement. *(0,25 pt)*
- Solution mère 2,00 mg/mL ⇒ préparation intermédiaire à 100 µg/mL (50 µL mère + 950 µL diluant) ⇒ volumes à prélever pour V_final = 1 mL : 0 ; 12,5 ; 25 ; 50 ; 100 ; 200 µL intermédiaire, complétés à 1 mL. *(0,5 pt)*

#### Question 6 (1 pt) — Contrôle qualité

**Réponse attendue** *(1 pt — 0,25 par item)* :

- **Blanc matrice** : tous les réactifs et le tampon de l'échantillon, sans protéine. Soustrait automatiquement.
- **Triplicats** : trois mesures indépendantes par point (préparations distinctes, pas trois lectures du même tube).
- **Critères de validité** : R² ≥ 0,999 ; pente reproductible (±5 % par rapport à la valeur historique) ; résidus < 5 % sur toute la gamme.
- **LOD/LOQ** : s_y/x × 3,3 / pente (LOD) ; × 10 / pente (LOQ). Critère : LOQ avec RSD ≤ 20 % et récupération 80–120 %.

---

### Partie 3 — Caractérisation structurale et stabilité (3 pts)

#### Question 7 (1,5 pt) — Pourcentage d'hélicité

**Réponse attendue** *(1,5 pt)* :

- Pour une protéine de n résidus, [θ]_max(n) = −39 500 × (1 − 2,57/n). Sans précision de n, on utilise la valeur corrigée moyenne : pour n = 450 (estimation moyenne), [θ]_max ≈ −39 500 × (1 − 0,0057) = −39 274. *(0,5 pt)*
- % hélice = ([θ]_obs / [θ]_max) × 100 = 14 800/39 274 × 100 = **37,7 %** *(0,5 pt)*
- Interprétation : protéine modérément hélicoïdale. Cohérence avec le triptyque CD 208/222/192 nm : structure mixte α + autre(s) (boucles, feuillet). *(0,5 pt)*

#### Question 8 (1,5 pt) — Détermination du Tm

**Réponse attendue** *(1,5 pt)* :

- **(0,5 pt)** Protocole : suivre [θ]₂₂₂ en fonction de T (20 → 95 °C, 1 °C/min, cuve scellée de 1 mm, azote purgé), normaliser entre lignes de base native et dépliée, ajuster une sigmoïde à deux états, identifier T pour f_U = 0,5.
- **(0,5 pt)** Signification thermodynamique : au Tm, les états natif et déplié sont équiprobables (K = 1, ΔG° = −RT ln K = 0). C'est la température où la différence d'enthalpie libre est nulle. L'analyse de van 't Hoff de la pente au point d'inflexion donne accès à ΔH_vH.
- **(0,5 pt)** Conditions de validité : (i) **réversibilité** vérifiée par un cycle de refroidissement (signal récupéré à ±5 %) ; (ii) **modèle à deux états** (un seul point d'inflexion, pas d'intermédiaire détectable). Une irréversibilité (agrégation) invalide l'exploitation thermodynamique.

---

## Exercice de calcul (6 points) — Biosenseur FRET

### Question 1 (2,5 pts) — E et r avant et après ligand

**Réponse attendue** *(2,5 pts)* :

- **(0,5 pt)** E₁ = 1 − 1,05/2,60 = 1 − 0,4038 = **0,5962 (59,6 %)**
- **(0,75 pt)** r₁ = R₀ × ((1−E₁)/E₁)^(1/6) = 4,9 × (0,4038/0,5962)^(1/6) = 4,9 × (0,6773)^(1/6) = 4,9 × 0,9251 = **4,53 nm**
- **(0,5 pt)** E₂ = 1 − 1,95/2,60 = **0,2500 (25,0 %)**
- **(0,5 pt)** r₂ = 4,9 × (0,7500/0,2500)^(1/6) = 4,9 × (3,000)^(1/6) = 4,9 × 1,2009 = **5,88 nm**
- **Conclusion** *(0,25 pt)* : la liaison du ligand éloigne donneur et accepteur de 1,35 nm ⇒ le senseur s'ouvre.

### Question 2 (1,5 pts) — Variant mutant

**Réponse attendue** *(1,5 pts)* :

- **(0,5 pt)** E₁' = 1 − 1,05/3,10 = 1 − 0,3387 = **0,6613 (66,1 %)**
- **(0,5 pt)** r₁' = 4,9 × (0,3387/0,6613)^(1/6) = 4,9 × (0,5122)^(1/6) = 4,9 × 0,8772 = **4,30 nm**
- **(0,5 pt)** E₂' = 1 − 1,95/3,10 = 1 − 0,6290 = **0,3710 (37,1 %)**. La mutation du donneur a augmenté son τ, ce qui accroît E pour une même distance, mais **la distance déduite reste physiquement inchangée** (à 0,2 nm près). Le senseur mutant est plus sensible mais moins dynamique (ΔE = 0,29 vs 0,35 pour le sauvage).

### Question 3 (1 pt) — Efficacité à 12 nm

**Réponse attendue** *(1 pt)* :

- E = R₀⁶/(R₀⁶ + r⁶) = 4,9⁶/(4,9⁶ + 12⁶) = 13 841/(13 841 + 2 985 984) = 13 841/2 999 825 = **0,00461 (0,46 %)**.
- Cette valeur est dans le bruit de mesure (les fluctuations de F_D sont typiquement de 1 à 3 %). Conclusion : 12 nm est **au-delà de la portée utile** du FRET pour ce couple (confirmant la limite pratique de 10 nm).

### Question 4 (1 pt) — Remplacement par EGFP/mCherry

**Réponse attendue** *(1 pt)* :

- **NON, on ne peut pas remplacer directement** sans recalibrer. R₀ dépend explicitement de l'intégrale de recouvrement J(λ), du rendement quantique Φ_D et de l'indice n (κ² = 2/3 dans les deux cas). Comme J et Φ_D diffèrent entre les deux couples, **R₀ change** (5,1 nm vs 4,9 nm ⇒ variation de 4 % sur la distance déduite, mais l'écart peut atteindre 10–15 % selon le solvant).
- Recalibrer nécessite : (i) mesurer les nouveaux spectres d'excitation/émission ; (ii) calculer la nouvelle intégrale J ; (iii) mesurer le nouveau Φ_D ; (iv) recalculer R₀ ; (v) reprendre toute la calibration du senseur.

---

## QCM (4 points) — Réponses et barème

| Q | Réponse | Explication |
|---|---|---|
| 1 | b | Edelhoch : Trp + Tyr + cystine |
| 2 | b | ε₂₈₀(Trp) = 5 500 L·mol⁻¹·cm⁻¹ |
| 3 | a | ADNdb : 50 ; ADNsb : 33 ; ARN : 40 |
| 4 | a | A₂₆₀/A₂₈₀ = 1,6 ⇒ protéines/phénol |
| 5 | b | Φ_F ∈ [0 ; 1] ; dépend de T |
| 6 | a | Stokes SYBR ≈ 100–150 nm |
| 7 | a | Kasha : émission depuis S₁(v=0) |
| 8 | b | DAPI 358/461 nm |
| 9 | a | Filtre interne si A_ex > 0,05 |
| 10 | a | E = 1 − F_DA/F_D = 1 − τ_DA/τ_D |
| 11 | a | R₀(CFP/YFP) = 4,9 nm |
| 12 | b | r = R₀ × ((1−E)/E)^(1/6) = 5 × ((0,95/0,05)^(1/6)) = 5 × 1,732 = 8,7 nm |
| 13 | b | Feuillet β : minimum unique à 217 nm |
| 14 | a | t₁/₂ = ln 2 / k_off = 0,693/1,4×10⁻⁴ = 4 950 s ≈ 82 min |
| 15 | b | Répétabilité domine en ETAAS |
| 16 | a | CD n'est pas résolution atomique |

---

## Grille de notation finale

| Section | Points max | Pondération |
|---|---|---|
| Synthèse Q1–Q3 (UV) | 3,5 | 1× |
| Synthèse Q4–Q6 (colorimétrie) | 3,5 | 1× |
| Synthèse Q7–Q8 (CD/Tm) | 3,0 | 1× |
| Calcul Q1–Q4 (FRET) | 6,0 | 1× |
| QCM (16 items) | 4,0 | 1× |
| **TOTAL** | **20,0** | |

**Mention** : ≥ 16 « Très bien » · 14–15,9 « Bien » · 12–13,9 « Assez bien » · 10–11,9 « Passable » · < 10 « Insuffisant ».

---

*Corrigé publié en accompagnement du sujet. Toute reproduction doit mentionner la source.*
