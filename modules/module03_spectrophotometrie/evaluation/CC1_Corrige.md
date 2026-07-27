# Module 3 — Spectrophotométrie moléculaire

## Contrôle continu n° 1 — **Corrigé-barème détaillé**

**L3 Techniques de laboratoire en Biochimie-Génétique** · Semestre 5 · UEF 3.1
**Durée : 1 h 30** · Total 20 points

> *Le présent corrigé reprend intégralement chaque question, indique le barème point par point, expose la réponse attendue et signale les erreurs fréquentes (EF) qui déclenchent un retrait de points.*

---

## PARTIE A — Synthèse (8 points)

### Sujet A1 — Corrigé

#### Question 1 (2 pts) — Pourquoi A₂₈₀ n'est pas la meilleure option

**Réponse attendue** *(2 pts — 0,5 par sous-item)* :

- **(0,5 pt)** La protéine étant **dépourvue de tryptophane**, l'absorbance à 280 nm est due uniquement aux tyrosines et aux cystines. Or le coefficient molaire d'Edelhoch donne ε₂₈₀ = 11 Trp + 1 490 Tyr + 125 Cyst = 11 × 5 500 + 11 × 1 490 + 11 × 125 (pour 11 Tyr et 11 cystines par exemple) — la contribution Tyr domine. La sensibilité est donc **très inférieure** à celle d'une protéine contenant des Trp. En particulier, la **loi d'Edelhoch nécessite la séquence** (et donc le nombre exact de Tyr et de cystine) pour être quantitative ; sans cette information, on ne dispose que d'un ordre de grandeur.
- **(0,5 pt)** Le **SDS à 0,1 %** dénature la protéine, ce qui peut modifier l'environnement des Tyr (exposition au solvant) et donc ε₂₈₀. C'est une source de **biais systématique** non maîtrisable.
- **(0,5 pt)** Pour rendre A₂₈₀ utilisable, il faudrait : (i) **connaître la séquence** pour appliquer Edelhoch, et (ii) **dénaturer dans 6 M GdnHCl** pour exposer toutes les chaînes aromatiques et standardiser ε.
- **(0,5 pt)** **EF sanctionnés** : affirmer qu'A₂₈₀ est « universel » (−1 pt) ; oublier la dépendance à la composition en acides aminés (−0,5 pt) ; ne pas mentionner l'effet du SDS (−0,5 pt).

#### Question 2 (2,5 pts) — Comparaison Bradford / Lowry / BCA

**Réponse attendue** *(2,5 pts — 0,5 par critère appliqué)* :

| Critère | Bradford | Lowry | BCA |
|---|---|---|---|
| SDS 0,1 % | **incompatible dès 0,01 %** | interfère | **compatible jusqu'à 5 %** |
| Variabilité inter-protéines | ±30 % | ±15 % | ±10 % |
| Réducteurs (DTT) | tolérant | interfère | interfère |
| Durée | 5–10 min | 40 min | 30 min |
| Réponse | non linéaire | non linéaire | quasi linéaire |

- **(1 pt)** La méthode de référence dans cette matrice est le **BCA** (compatibilité SDS, faible variabilité, quasi-linéarité), mais après **précipitation à l'acide trichloracétique** (TCA 10 %) pour éliminer le SDS et les détergents, suivie d'une reprise du culot en NaOH 0,1 M et dosage BCA. C'est la solution la plus robuste. *(0,5 pt pour le choix, 0,5 pt pour la justification)*
- **(0,5 pt)** Si l'on ne dispose pas du TCA, on peut utiliser une trousse **BCA « reducing-agent compatible »** (masquage des thiols), avec vérification que la récupération est acceptable.
- **(0,5 pt)** **EF sanctionnés** : choisir Bradford sans précaution (−1,5 pt) ; ne pas mentionner la variabilité inter-protéines (−0,5 pt) ; confondre interférences SDS et réducteurs (−0,5 pt).

#### Question 3 (2 pts) — Droite d'étalonnage théorique

**Réponse attendue** *(2 pts)* :

- **(0,5 pt)** Choix de la BSA comme étalon : justification = disponibilité commerciale, pureté documentée, standard de fait en biochimie, traçabilité possible (étalon certifié NIST). Inconvénient : variabilité inter-protéines ±10–30 % avec BCA.
- **(0,5 pt)** Gamme couvrant la zone linéaire BCA : **0 ; 1,25 ; 2,5 ; 5,0 ; 10,0 ; 20,0 µg/mL** (gamme usuelle, R² > 0,99). 6 points.
- **(0,5 pt)** Volumes à prélever (solution mère 2,00 mg/mL) pour V_final = 1,0 mL :
  - 0 µg/mL : 0 µL mère + 1 000 µL diluant
  - 1,25 µg/mL : 0,625 µL mère + 999,375 µL diluant → irréaliste : préparer une **solution intermédiaire** à 50 µg/mL (250 µL de mère + 9 750 µL diluant), puis 25 µL intermédiaire + 975 µL diluant.
  - 2,5 µg/mL : 50 µL intermédiaire + 950 µL diluant
  - 5,0 µg/mL : 100 µL intermédiaire + 900 µL diluant
  - 10,0 µg/mL : 200 µL intermédiaire + 800 µL diluant
  - 20,0 µg/mL : 400 µL intermédiaire + 600 µL diluant
- **(0,5 pt)** Verrerie : **micropipettes P100/P200/P1000 étalonnées** + cônes à filtre, tubes Eppendorf 1,5 mL en polypropylène. **Pas de verrerie en verre** (fixation du Coomassie), pas de polystyrène pour BCA (absorption non spécifique à 562 nm). Solution mère pesée au dix-millième, concentration contrôlée par A₂₈₀ (A¹%₁cm = 6,6 pour BSA).

#### Question 4 (1,5 pt) — Pourquoi matrix matching

**Réponse attendue** *(1,5 pt — 0,5 par sous-item)* :

- **(0,5 pt)** Raison : tous les agents interférents présents dans l'échantillon (SDS, détergents, sels) sont aussi présents dans les étalons → la pente d'étalonnage reflète exactement la matrice, annulant le biais.
- **(0,5 pt)** Si les étalons sont préparés dans l'eau pure et l'échantillon dans du SDS 0,1 % : (i) la pente change (rendement de formation du complexe Cu-BCA différent), (ii) la ligne de base change (absorbance du SDS à 562 nm). Le résultat sera systématiquement sous-estimé.
- **(0,5 pt)** Conduite pratique : préparer **un blanc matrice** (tous les réactifs sauf la protéine) et le soustraire de tous les points. La pente de l'étalonnage est obtenue par régression sur les étalons matrixés, et l'inconnue est lue sur cette droite corrigée du blanc matrice.

---

### Sujet A2 — Corrigé

#### Question 1 (3 pts) — Arbre de décision

**Réponse attendue** *(3 pts — 0,6 par critère)* :

Cinq critères successifs, dans l'ordre :

1. **(0,6 pt)** *Critère 1 — Volume disponible* : 80 µL suffisent pour les 4 méthodes. Si < 10 µL, éliminer UV cuve classique et qPCR standard.
2. **(0,6 pt)** *Critère 2 — Spécificité* : matrice complexe (lysat bactérien) ⇒ **PicoGreen > UV**, car UV compte les nucléotides libres et l'ARN résiduel.
3. **(0,6 pt)** *Critère 3 — Sensibilité requise* : pour NGS, ≥ 500 ng dans ≤ 50 µL ⇒ 10 ng/µL minimum. Toutes les méthodes y répondent si l'extrait est assez concentré. Sinon, privilégier PicoGreen.
4. **(0,6 pt)** *Critère 4 — Information souhaitée* : pour NGS, la **quantité seule** suffit pour le dosage de la librairie ; UV apporte aussi la pureté (ratios) ⇒ **UV puis confirmation PicoGreen** est la stratégie recommandée.
5. **(0,6 pt)** *Critère 5 — Coût et débit* : UV est immédiat et peu coûteux (à faire en première ligne) ; PicoGreen coûte ~2 €/test (validation) ; qPCR (10 €/test) est réservée à la **quantification fonctionnelle** de l'amplifiable.

**EF sanctionnés** : inverser l'ordre des critères (−1 pt) ; ne pas mentionner l'aspect NGS (−0,5 pt) ; ne pas hiérarchiser le coût (−0,5 pt).

#### Question 2 (2 pts) — Comparaison quantitative

**Réponse attendue** *(2 pts)* :

- **(1 pt)** Tableau des LOD et gains :
  | Méthode | LOD | Gain vs UV |
  |---|---|---|
  | UV A₂₆₀ | 2 ng/µL | 1× |
  | PicoGreen | 0,01 ng/µL | **× 200** |
  | qPCR | 10⁻⁵ ng/µL | **× 200 000** |
- **(0,5 pt)** PicovGreen est 200 fois plus sensible qu'UV ; qPCR 200 000 fois.
- **(0,5 pt)** **Stratégie retenue** : (1) **UV en première ligne** pour la pureté (ratios, turbidité, estimation grossière) ; (2) **PicoGreen en confirmation** pour la concentration réelle en dsDNA ; (3) qPCR réservée à la quantification de l'amplifiable, qui est une information différente et non un dosage de la concentration totale. *EF : confondre dosage total et dosage amplifiable (−0,5 pt).*

#### Question 3 (3 pts) — Tableau CQ pré-analytique

**Réponse attendue** *(3 pts — 0,5 par ligne)* :

| Paramètre | Valeur attendue | Seuil d'alerte | Conséquence si non conforme | Conduite à tenir |
|---|---|---|---|---|
| A₂₆₀/A₂₈₀ | 1,8 ± 0,1 | < 1,7 ou > 2,0 | inhibition PCR, enzymes | extraction phénol-chloroforme, colonne |
| A₂₆₀/A₂₃₀ | 2,0–2,2 | < 1,8 | biais séquençage, inhibition ligases | précipitation éthanol + lavage 70 % |
| A₃₂₀ | < 0,02 | > 0,05 | surestimation | centrifugation 12 000 g, filtration |
| Concentration | > 10 ng/µL | < 5 ng/µL | échec librairie NGS | précipitation et reprise en faible volume |

**EF sanctionnés** : confondre les seuils d'ADN et d'ARN (−0,5 pt) ; proposer une action corrective non adaptée (−0,5 pt par action erronée) ; oublier A₃₂₀ (−0,5 pt).

---

## PARTIE B — Calcul (8 points)

### Sujet B1 — Corrigé

#### Question 1 (1 pt) — Turbidité

**Réponse attendue** *(1 pt)* :

- A₃₂₀ = 0,025 est **supérieur au seuil de 0,02**. La turbidité est inacceptable et la ligne de base doit être soustraite.
- Conséquence : sans correction, **toutes les absorbances sont surestimées** et donc la concentration finale aussi (surestimation de l'ordre de A₃₂₀/λ × dilution = 0,025 × 50/260 ≈ 0,5 % ici, mais peut atteindre 5–10 % sur des échantillons troubles).

#### Question 2 (2 pts) — Correction et ratios

**Réponse attendue** *(2 pts — 1 pt par ratio)* :

- A₂₆₀_corr = 0,285 − 0,025 = 0,260
- A₂₈₀_corr = 0,176 − 0,025 = 0,151
- A₂₃₀_corr = 0,165 − 0,025 = 0,140
- A₂₆₀/A₂₈₀ = 0,260/0,151 = **1,72** (légèrement bas, attendu 1,8 ; suggère une contamination protéique mineure, acceptable)
- A₂₆₀/A₂₃₀ = 0,260/0,140 = **1,86** (proche du seuil 1,8 ; suggère une contamination par sels ou solvants)

#### Question 3 (2 pts) — Concentration et quantité

**Réponse attendue** *(2 pts — 1 pt par calcul)* :

- C_dilution = A₂₆₀_corr × 50 = 0,260 × 50 = 13,0 µg/mL (soit 13,0 ng/µL)
- C_brut = 13,0 × 50 = **650 ng/µL** (dilution 1/50 ⇒ facteur 50)
- Quantité totale = 650 × 80 = **52 000 ng = 52 µg**

*Barème :* bonne formule (0,5 pt) · bonne application numérique avec unité (0,5 pt) · facteur de dilution correctement appliqué (0,5 pt) · chiffres significatifs cohérents (0,5 pt).

#### Question 4 (1,5 pt) — PCR

**Réponse attendue** *(1,5 pt)* :

- V_échantillon = 50 ng / 650 ng/µL = **0,077 µL** ⇒ **non pipetable** (inférieur à 1 µL).
- Conduite : préparer une **dilution intermédiaire au 1/10** : prélever 10 µL de l'extrait brut + 90 µL de TE ⇒ C_inter = 65 ng/µL.
- Volume à prélever pour la PCR : 50 / 65 = **0,77 µL** ⇒ encore limite. Préparer une **deuxième dilution au 1/100** : 1 µL de l'extrait + 99 µL de TE ⇒ C_inter2 = 6,5 ng/µL ⇒ V = 50 / 6,5 = **7,7 µL** : pipetable et précis.
- Verrerie : **micropipette P10 étalonnée** (cônes à filtre), tube Eppendorf 0,5 mL, homogénéisation par 5 aspirations/reflets.

#### Question 5 (1,5 pt) — NGS

**Réponse attendue** *(1,5 pt)* :

- Volume nécessaire : 500 / 650 = **0,77 µL** ⇒ pipetable (≥ 0,5 µL, cône P2 ou P10).
- Volume final = 0,77 µL + 29,23 µL de TE = **30 µL** ⇒ **la contrainte est satisfaite** (≤ 30 µL).
- *Recommandation* : ne pas descendre sous 1 µL pour les NGS ⇒ préparer une dilution au 1/2 (325 ng/µL) et prélever 1,54 µL.

---

### Sujet B2 — Corrigé

#### Question 1 (2,5 pts) — Régression linéaire

**Réponse attendue** *(2,5 pts)* :

Calculs détaillés (Σx, Σy, Σx², Σy², Σxy) :

```
n = 7
Σx = 52,5
Σy = 2,300
Σx² = 562,5 − (52,5)²/7 = 562,5 − 393,75 = 168,75
Σy² = ? (inutile pour pente/origine)
Σxy = 0·0 + 2,5·0,108 + 5·0,221 + 7,5·0,329 + 10·0,442 + 12,5·0,548 + 15·0,652
    = 0 + 0,27 + 1,105 + 2,4675 + 4,42 + 6,85 + 9,78
    = 24,8925
Sxy = Σxy − (Σx·Σy)/n = 24,8925 − (52,5 × 2,300)/7 = 24,8925 − 17,25 = 7,6425
Sxx = Σx² − (Σx)²/n = 168,75 − 393,75/7 × ? (recalcul)
```

Reprenons proprement : Σx = 52,5 ; (Σx)² = 2 756,25 ; (Σx)²/n = 393,75 ; Σx² = 0+6,25+25+56,25+100+156,25+225 = 568,75 ; Sxx = 568,75 − 393,75 = 175,0.

Σy = 0+0,108+0,221+0,329+0,442+0,548+0,652 = 2,300 ; ȳ = 0,3286.
Σxy = 0,27+1,105+2,4675+4,42+6,85+9,78 = 24,8925 ; Sxy = 24,8925 − 52,5×2,300/7 = 24,8925 − 17,25 = 7,6425.

- **Pente** : a = Sxy/Sxx = 7,6425/175,0 = **0,04367 mL·µg⁻¹** *(0,75 pt)*
- **Ordonnée à l'origine** : b = ȳ − a·x̄ = 0,3286 − 0,04367 × 7,5 = 0,3286 − 0,3275 = **0,0011** *(0,75 pt)*
- **R²** : Syy = Σy² − (Σy)²/n = (0²+0,108²+0,221²+0,329²+0,442²+0,548²+0,652²) − 2,300²/7
  = (0 + 0,01166 + 0,04884 + 0,10824 + 0,19536 + 0,30030 + 0,42510) − 0,7557
  = 1,0895 − 0,7557 = 0,3338
  R² = (Sxy)²/(Sxx·Syy) = (7,6425)²/(175,0 × 0,3338) = 58,408/58,415 = **0,9999** *(0,75 pt)*
- **Équation** : A₅₉₅ = 0,04367 × C + 0,0011 *(0,25 pt)*

#### Question 2 (1,5 pt) — Concentration

**Réponse attendue** *(1,5 pt)* :

- A_moyenne = (0,392 + 0,398 + 0,389)/3 = 0,3930
- C_diluée = (0,3930 − 0,0011)/0,04367 = 8,975 µg/mL
- C_initiale = 8,975 × 20 = **179,5 µg/mL = 0,180 mg/mL** *(1 pt)*
- A = 0,393 se situe dans la zone optimale [0,2 ; 0,8], très proche du milieu — **la mesure est bien placée**. Pas de redilution nécessaire. *(0,5 pt)*

#### Question 3 (1,5 pt) — Répétabilité

**Réponse attendue** *(1,5 pt)* :

- Moyenne = 0,3930
- Écarts : −0,0010 ; +0,0050 ; −0,0040
- s = √(Σ(écarts)²/(n−1)) = √((0,000001 + 0,000025 + 0,000016)/2) = √(0,000021) = **0,00458**
- CV = (s/moyenne) × 100 = (0,00458/0,3930) × 100 = **1,17 %** *(1 pt pour le calcul, 0,5 pt pour l'interprétation)*
- **Interprétation** *(0,5 pt)* : CV < 2 % ⇒ excellente répétabilité, bien meilleure que la spécification Bradford (CV < 5 % attendu). Le pipetage et l'instrument sont maîtrisés.

#### Question 4 (1,5 pt) — LOD et LOQ

**Réponse attendue** *(1,5 pt)* :

- s_y/x = √((Syy − a·Sxy)/(n−2)) = √((0,3338 − 0,04367 × 7,6425)/5) = √((0,3338 − 0,3337)/5) = √(0,00002) = **0,00447**
- LOD = 3,3 × s_y/x / a = 3,3 × 0,00447/0,04367 = **0,338 µg/mL** *(0,75 pt)*
- LOQ = 10 × s_y/x / a = 10 × 0,00447/0,04367 = **1,024 µg/mL** *(0,75 pt)*

#### Question 5 (1 pt) — Rédaction normalisée du résultat

**Réponse attendue** *(1 pt)* :

- u_c(étal) = 2 % × 0,180 = 0,0036 mg/mL
- u_c(rép) = 3 % × 0,180 = 0,0054 mg/mL
- u_c(dil) = 1 % × 0,180 = 0,0018 mg/mL
- u_c(combinée) = √(0,0036² + 0,0054² + 0,0018²) = √(0,0000130 + 0,0000292 + 0,0000032) = √0,0000454 = 0,00674 mg/mL
- U (k=2) = 2 × 0,00674 = 0,0135 ≈ **0,014 mg/mL**

**Rédaction** : *« Concentration en protéine de l'échantillon X : (0,180 ± 0,014) mg/mL, soit 180 ± 14 µg/mL (k = 2, niveau de confiance ~95 %), méthode Bradford, étalon BSA, mesure en microplaque 96 puits à 595 nm. »*

---

## PARTIE C — QCM commun (4 points)

**Barème** : +0,5 par bonne réponse, −0,125 par mauvaise réponse, 0 par absence. Plancher 0.

| Q | Réponse juste | Points max | Réflexe attendu |
|---|---|---|---|
| 1 | b | 0,5 | ε dépend de λ, T, solvant, pH — pas de c ni ℓ |
| 2 | b | 0,5 | A = 1/ln 10 = 0,4343 |
| 3 | a | 0,5 | Stray light + déviations chimiques |
| 4 | c | 0,5 | ARN : 40 ; ADNdb : 50 ; ADNsb : 33 |
| 5 | b | 0,5 | 2,0 ± 0,05 ⇒ ARN pur |
| 6 | a | 0,5 | 230 nm : sels, EDTA, guanidine, phénol |
| 7 | b | 0,5 | SDS ≥ 0,01 % parasite le Coomassie |
| 8 | c | 0,5 | BCA tolère 5 % SDS, Triton, urée 6 M |
| 9 | a | 0,5 | Edelhoch : Trp + Tyr + cystine |
| 10 | b | 0,5 | Kasha : émission depuis S₁(v=0) |
| 11 | a | 0,5 | Δλ = λ_em − λ_ex |
| 12 | a | 0,5 | Filtre interne : A > 0,05 |
| 13 | c | 0,5 | E = R₀⁶/(R₀⁶+r⁶) |
| 14 | a | 0,5 | R₀ ⇒ E = 0,5 |
| 15 | a | 0,5 | α-hélice : 208 + 222 nm |
| 16 | b | 0,5 | 1 RU ≈ 1 pg·mm⁻² |

**EF sanctionnés en QCM** : pas de pénalité pour la non-réponse (gain 0). Pour deux bonnes réponses cochées sur une même question, l'item est compté faux (−0,125).

---

## Grille de notation récapitulative

| Partie | Sous-item | Points |
|---|---|---|
| **A** | Q1 (ou Q1 A2) | 2 |
| | Q2 (ou Q2 A2) | 2,5 |
| | Q3 (ou Q3 A2) | 2 |
| | Q4 (ou note globale A2) | 1,5 |
| **B** | Q1 | 1 |
| | Q2 | 2 |
| | Q3 | 2 |
| | Q4 | 1,5 |
| | Q5 | 1,5 |
| **C** | 16 QCM × 0,5 max | 4 (plancher 0) |
| **TOTAL** | | **20** |

---

### Tableau de décision (rapide)

| Note | Mention | Appréciation |
|---|---|---|
| ≥ 16 | Très bien | Maîtrise approfondie, prêts pour l'examen terminal |
| 14–15,9 | Bien | Bonne compréhension, quelques nuances à consolider |
| 12–13,9 | Assez bien | Acquis'essentiels, retravailler la rigueur calculatoire |
| 10–11,9 | Passable | Compréhension fragile, devoir de remise à niveau ciblé |
| < 10 | Insuffisant | Revoir les chapitres correspondants, passage en TD de soutien |

---

*Fin du corrigé-barème. Document reproductible à des fins pédagogiques. Toute reproduction doit mentionner la source.*
