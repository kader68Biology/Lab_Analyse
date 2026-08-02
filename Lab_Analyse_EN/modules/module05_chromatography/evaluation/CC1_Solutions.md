# Module 5 — Techniques de chromatographie

## Contrôle continu n° 1 — **Corrigé-barème détaillé**

**L3 Techniques de laboratoire en Biochimie-Génétique** · Semestre 5 · UEF 3.1
**Durée : 1 h 30** · Total 20 points

> *Ce document est destiné au correcteur. Il précise, pour chaque question, la réponse attendue, la répartition des points et les **erreurs fréquentes (EF)** à sanctionner. Les pénalités indiquées ne peuvent pas conduire à une note négative sur une question.*

---

## PARTIE A — Synthèse (8 points)

### Sujet A1 — Corrigé

#### Question 1 (2 pts) — Énoncé de l'équation de Purnell

**Réponse attendue** *(2 pts)* :

- **(0,5 pt)** Équation : **Rs = (√N / 4) × ((α − 1)/α) × (k' / (1 + k'))**, factorisée en un terme d'efficacité, un terme de sélectivité et un terme de rétention.
- **(0,5 pt)** **N — efficacité** : nombre de plateaux théoriques, N = 5,54 (tR/w½)². Grandeur **CINÉTIQUE** : elle dépend du débit, de la granulométrie, de la longueur, de la viscosité et de la température.
- **(0,5 pt)** **α — sélectivité** : α = k'₂/k'₁ ≥ 1, le soluté le plus retenu au numérateur. Grandeur **THERMODYNAMIQUE** : elle dépend de la chimie du système (phase stationnaire, modificateur organique, pH, température).
- **(0,5 pt)** **k' — facteur de rétention** : k' = (tR − t₀)/t₀. Grandeur **THERMODYNAMIQUE** également (k' = K/β), qui traduit la force de rétention et se règle par la force éluante.

**EF sanctionnés** : écrire α − 1 sans le diviser par α (−0,25) ; oublier la racine carrée sur N (−0,5) ; qualifier α de grandeur cinétique ou N de grandeur thermodynamique (−0,5) ; définir k' comme tR/t₀ (−0,25).

#### Question 2 (3 pts) — Comportement des trois termes

**Réponse attendue** *(3 pts — 1 pt par terme, calcul exigé)* :

- **(1 pt)** **Doubler N** : Rs varie en √N, donc Rs est multipliée par √2 = **1,41** seulement. Pour doubler Rs, il faudrait **quadrupler** N, donc quadrupler la longueur de colonne — et par conséquent la durée d'analyse et la contre-pression.
- **(1 pt)** **α de 1,02 à 1,10** : le terme (α − 1)/α passe de 0,02/1,02 = **0,0196** à 0,10/1,10 = **0,0909**, soit un facteur **4,64**. La résolution est donc multipliée par près de 5.
- **(1 pt)** **k' de 5 à 20** : le terme k'/(1 + k') passe de 5/6 = **0,833** à 20/21 = **0,952**, soit un gain de **14 % seulement**, pour une durée d'analyse multipliée par environ 4. Ce terme est **borné par 1** et pratiquement **saturé dès k' ≈ 5**.

**EF sanctionnés** : répondre sans aucune application numérique (−0,5 par terme) ; affirmer que doubler N double Rs (−0,5) ; ne pas mentionner la saturation du terme de rétention (−0,5).

#### Question 3 (2 pts) — Stratégie hiérarchisée

**Réponse attendue** *(2 pts)* :

- **(0,75 pt)** **1er levier — la SÉLECTIVITÉ α**, parce que c'est le terme le plus sensible et le moins coûteux. Moyens : changer de modificateur organique (acétonitrile ↔ méthanol, qui modifie les interactions spécifiques) ; modifier le pH de la phase mobile de 0,5 à 1 unité (pour les composés ionisables) ; changer la chimie de la phase (C18 → phényl-hexyle ou pentafluorophényle) ; faire varier la température de 25 à 45 °C.
- **(0,5 pt)** **2e levier — la RÉTENTION k'**, uniquement si k' < 2. Moyens : diminuer la proportion de modificateur organique (règle des 10 %) ; abaisser la température.
- **(0,5 pt)** **3e levier — l'EFFICACITÉ N**, en dernier recours. Moyens : allonger la colonne ou en coupler deux en série ; réduire la granulométrie (5 → 2,6 core-shell → 1,7 µm) ; travailler au voisinage de u_opt.
- **(0,25 pt)** Justification de la hiérarchie : le coût en temps et en pression croît fortement du 1er au 3e levier, tandis que le gain de résolution décroît.

**EF sanctionnés** : proposer d'allonger la colonne en premier (−0,75) ; ne citer qu'un seul moyen expérimental par levier (−0,25 par levier) ; confondre « augmenter le débit » et « augmenter l'efficacité » (−0,25).

#### Question 4 (1 pt) — Justification de Rs = 1,5

**Réponse attendue** *(1 pt)* :

- **(0,5 pt)** À Rs = 1,5, deux pics gaussiens de hauteurs comparables reviennent à la ligne de base entre eux : le **recouvrement des aires est inférieur à 0,1 %**. L'intégration de chaque pic est donc exacte, ce qui est la condition d'une quantification fiable. À Rs = 1,0 le recouvrement atteint encore 2,3 %, ce qui suffit à fausser une teneur.
- **(0,5 pt)** Ce critère est **imposé par la Pharmacopée européenne et l'USP** dans les tests de conformité du système (System Suitability Test), sur la paire critique, avant toute série analytique. Il est repris par les lignes directrices ICH.

**EF sanctionnés** : donner la valeur sans la justifier par le recouvrement (−0,5) ; confondre Rs = 1,5 avec le critère de traînée (−0,25).

---

### Sujet A2 — Corrigé

#### Question 1 (3 pts) — Les trois termes de van Deemter

**Réponse attendue** *(3 pts — 1 pt par terme)* :

- **(1 pt)** **Terme A — diffusion turbulente (eddy diffusion)**. Origine : les molécules empruntent des chemins de longueurs différentes entre les particules du remplissage. Expression : **A = 2λ·dp**, λ étant un facteur d'homogénéité du remplissage (0,8–1,0). Dépendances : **indépendant de u**, **proportionnel à dp**. C'est le plancher irréductible de la courbe.
- **(1 pt)** **Terme B/u — diffusion longitudinale axiale**. Origine : diffusion spontanée du soluté de part et d'autre de sa bande selon la loi de Fick. Expression : **B = 2γ·D_M**, γ étant un facteur d'obstruction (≈ 0,6–0,7). Dépendances : **inversement proportionnel à u**, donc **dominant à faible débit** ; proportionnel au coefficient de diffusion, ce qui le rend **prépondérant en CPG** (D_M en phase gazeuse est 10⁴–10⁵ fois plus grand qu'en phase liquide).
- **(1 pt)** **Terme C·u — résistance au transfert de masse**. Origine : l'équilibre entre phases n'est pas instantané ; les molécules ayant pénétré dans un pore ressortent en retard. Expression : **C = C_S + C_M**, avec C_S ∝ df²/D_S et **C_M ∝ dp²/D_M**. Dépendances : **proportionnel à u**, donc **dominant à fort débit** ; **proportionnel au carré de dp**.

**EF sanctionnés** : inverser les dépendances de B et C vis-à-vis de u (−1) ; oublier la dépendance en dp de A et de C_M (−0,5, point pourtant essentiel pour la question 3) ; présenter les trois termes comme multiplicatifs au lieu d'additifs (−0,5).

#### Question 2 (1,5 pt) — Optimum de la courbe

**Réponse attendue** *(1,5 pt)* :

- **(0,75 pt)** Dérivation : **dH/du = −B/u² + C**. On annule la dérivée : −B/u² + C = 0, d'où u² = B/C et **u_opt = √(B/C)**.
- **(0,5 pt)** Report dans l'équation : H_min = A + B/√(B/C) + C·√(B/C) = A + √(BC) + √(BC), soit **H_min = A + 2√(B·C)**.
- **(0,25 pt)** Vérification que la dérivée seconde d²H/du² = 2B/u³ > 0 : il s'agit bien d'un **minimum**.

**EF sanctionnés** : donner les formules sans démonstration (−0,75) ; oublier le facteur 2 dans H_min (−0,25) ; erreur de signe dans la dérivée (−0,25).

#### Question 3 (2,5 pts) — Gain de l'UHPLC et prix à payer

**Réponse attendue** *(2,5 pts)* :

- **(1 pt)** **Mécanisme du gain** : puisque A ∝ dp et C_M ∝ dp², diviser dp par 5,0/1,7 = 2,94 abaisse H_min **et surtout aplatit très fortement la branche droite de la courbe** (le terme C·u, divisé par ≈ 8,6, ne remonte plus). On peut donc travailler à 3 ou 4 fois u_opt **sans perte notable d'efficacité**.
- **(0,75 pt)** **Conséquence pratique** : à N constant, on raccourcit la colonne dans le même rapport (150 → 50 mm) et l'on augmente la vitesse linéaire. La durée d'analyse, proportionnelle à L × dp à vitesse réduite constante, est divisée par un facteur 6 à 10. La consommation de solvant l'est dans des proportions comparables (facteur 15 à 25).
- **(0,75 pt)** **Le prix : la contre-pression.** Loi de Darcy : **ΔP ∝ η·L·u/dp²**. À débit et longueur constants, le rapport des pressions vaut (dp₁/dp₂)² = **(5,0/1,7)² = 8,65**. La contre-pression est donc multipliée par environ **8,6**, ce qui impose des systèmes tenant 1 000 à 1 500 bar.

**EF sanctionnés** : dire seulement « les particules plus fines sont plus efficaces » sans expliquer l'aplatissement de la courbe (−0,75) ; annoncer un facteur de pression sans la loi de Darcy ni le calcul (−0,5) ; confondre ΔP ∝ 1/dp² et ΔP ∝ 1/dp (−0,25).

#### Question 4 (1 pt) — Conséquences instrumentales hors pompe

**Réponse attendue** *(1 pt — 0,5 par conséquence, deux attendues parmi)* :

- **(0,5 pt)** **Réduction du volume extra-colonne** : les pics UHPLC ne font que quelques microlitres. La variance d'un tube étant σ² = π·r⁴·L/(24·D_M), passer de 0,17 à 0,25 mm de diamètre interne multiplie la dispersion par (0,25/0,17)⁴ ≈ 4,7 et peut détruire la moitié de l'efficacité. D'où : tubulures très courtes et très fines, raccords à volume nul, cellule de détection réduite à 500 nL – 2 µL.
- **(0,5 pt)** **Augmentation de la fréquence d'acquisition du détecteur** : il faut au minimum 20 points par pic. Un pic de 1,8 s de largeur à mi-hauteur impose donc au moins 11 Hz, en pratique 40 Hz, contre 5 Hz en HPLC classique.
- *Autres réponses acceptées* : réduction du volume injecté proportionnellement au volume de colonne ; nécessité d'un four thermostaté performant (l'échauffement par friction visqueuse n'est plus négligeable à 1 000 bar) ; réduction du volume mort du passeur d'échantillons.

**EF sanctionnés** : citer la pompe alors qu'elle est explicitement exclue (0 pt pour la conséquence) ; réponse vague du type « il faut un appareil plus performant » (−0,5).

---

## PARTIE B — Calcul (8 points)

### Sujet B1 — Corrigé

#### Question 1 (2 pts) — Facteurs de rétention et sélectivité

- **(0,5 pt)** Formule : k' = (tR − t₀)/t₀.
- **(0,5 pt)** k'_A = (3,95 − 1,15)/1,15 = 2,80/1,15 = **2,435**
- **(0,5 pt)** k'_B = (4,13 − 1,15)/1,15 = 2,98/1,15 = **2,591**
- **(0,25 pt)** α = k'_B/k'_A = 2,591/2,435 = **1,064**
- **(0,25 pt)** **Conclusion** : les deux facteurs de rétention se situent dans le domaine optimal 2 ≤ k' ≤ 10. La rétention n'est donc **pas** le problème de cette séparation. En revanche, α = 1,064 est faible : la sélectivité est le point critique.

**EF sanctionnés** : utiliser tR au lieu de (tR − t₀) (−0,5) ; placer le plus petit k' au numérateur et obtenir α < 1 (−0,25) ; omettre la conclusion (−0,25).

#### Question 2 (2,5 pts) — Efficacité, hauteur de plateau, hauteur réduite

- **(0,25 pt)** Formule : N = 5,54 (tR/w½)².
- **(0,5 pt)** N_A = 5,54 × (3,95/0,090)² = 5,54 × (43,89)² = 5,54 × 1 926,3 = **10 672 plateaux**
- **(0,5 pt)** N_B = 5,54 × (4,13/0,094)² = 5,54 × (43,94)² = 5,54 × 1 930,5 = **10 695 plateaux**
- **(0,25 pt)** N moyen = **10 683 plateaux**
- **(0,5 pt)** H = L/N = 150 mm / 10 683 = 0,01404 mm = **14,04 µm**
- **(0,25 pt)** h = H/dp = 14,04/5,0 = **2,81**
- **(0,25 pt)** **Commentaire** : une colonne bien remplie présente une hauteur réduite comprise entre 2 et 3 (idéal ≈ 2, bonne colonne commerciale 2,5–3). Avec h = 2,81, le remplissage est **de bonne qualité** ; la colonne n'est pas en cause dans le défaut de séparation.

**EF sanctionnés** : utiliser le coefficient 16 (largeur à la base) avec une largeur à mi-hauteur (−0,5) ; erreur d'unité sur H, µm confondu avec mm (−0,25) ; omettre le calcul de h ou son interprétation (−0,25).

#### Question 3 (1,5 pt) — Résolution

- **(0,5 pt)** Formule : Rs = 1,18 × (tR_B − tR_A)/(w½_A + w½_B).
- **(0,5 pt)** Rs = 1,18 × (4,13 − 3,95)/(0,090 + 0,094) = 1,18 × 0,18/0,184 = 1,18 × 0,9783 = **1,15**
- **(0,5 pt)** **Conclusion** : Rs = 1,15 est **inférieur au critère de 1,5** imposé par les pharmacopées. La séparation n'est pas à la ligne de base : le recouvrement des aires est de l'ordre de 1 %, ce qui rend l'intégration non fiable. La méthode ne peut pas être utilisée en l'état pour une quantification.

**EF sanctionnés** : utiliser le coefficient 2 (formule des largeurs à la base) avec des w½ (−0,5) ; conclure que la séparation est acceptable (−0,5).

#### Question 4 (2 pts) — Stratégies pour atteindre Rs = 1,5

- **(0,5 pt)** **Voie « efficacité »** : Rs varie en √N. Facteur requis sur Rs : 1,5/1,15 = 1,304. Facteur sur N : (1,304)² = **1,70**.
  N requis = 10 683 × 1,70 = **18 160 plateaux**.
- **(0,5 pt)** À hauteur de plateau constante, L requis = 150 × 1,70 = **255 mm**, soit une colonne de 250 mm (valeur commerciale). La durée d'analyse et la contre-pression sont elles aussi multipliées par 1,70.
- **(0,75 pt)** **Voie alternative « sélectivité »**, plus économique. En utilisant l'équation de Purnell avec N = 10 683, k' moyen = 2,51 et α = 1,064, on obtient Rs ≈ 1,12 (cohérent avec la mesure). Pour atteindre Rs = 1,5 à N et k' constants, il faut multiplier le terme (α−1)/α par 1,5/1,12 = 1,34 :
  (α−1)/α doit passer de 0,0601 à 0,0806, d'où **α ≈ 1,088**.
  Il suffit donc de porter la sélectivité de 1,064 à **1,088**, soit une augmentation de 2,3 % seulement.
- **(0,25 pt)** **Moyens et conclusion** : remplacer l'acétonitrile par le méthanol, ajuster le pH de la phase mobile, porter la température de 25 à 40 °C, ou changer pour une colonne phényl-hexyle. Le coût est nul ou celui d'une colonne, **à durée d'analyse inchangée**, contre +70 % de durée et de pression pour la voie « efficacité ». La voie « sélectivité » est donc à privilégier.

**EF sanctionnés** : multiplier N par 1,30 au lieu de 1,70 — oubli du carré (−0,5) ; ne proposer aucune alternative à l'allongement de la colonne (−0,75) ; proposer d'augmenter le débit pour améliorer la résolution (−0,5, contresens).

---

### Sujet B2 — Corrigé

#### Question 1 (2 pts) — Droite d'étalonnage

- **(0,5 pt)** Méthode des moindres carrés : a = Σ(Cᵢ−C̄)(Aᵢ−Ā)/Σ(Cᵢ−C̄)², b = Ā − a·C̄.
- **(0,25 pt)** Moyennes : C̄ = 11,417 mg·L⁻¹ ; Ā = 210 725 mAU·s.
- **(0,75 pt)** **Pente a = 18 451 mAU·s·L·mg⁻¹** ; **ordonnée b = 75 mAU·s**.
  Équation : **Aire = 18 451 × C + 75**, avec **R² = 0,999999**.
- **(0,5 pt)** **Commentaire sur l'ordonnée** : b = 75 mAU·s représente 0,4 % de l'aire du premier point de gamme (18 450). Elle est **négligeable et non statistiquement significative** : la droite passe pratiquement par l'origine, ce qui traduit l'absence de biais systématique (pas de contamination du blanc, pas d'erreur d'intégration de la ligne de base).

**EF sanctionnés** : régression faite sur deux points seulement (−0,5) ; ne pas commenter l'ordonnée (−0,5) ; conclure que l'ordonnée non nulle invalide la méthode (−0,25).

#### Question 2 (1,5 pt) — Concentration de la boisson

- **(0,5 pt)** C_diluée = (Aire − b)/a = (231 700 − 75)/18 451 = 231 625/18 451 = **12,55 mg·L⁻¹**
- **(0,5 pt)** C_boisson = 12,55 × 25 = **313,8 mg·L⁻¹**, soit **≈ 314 mg·L⁻¹**.
- **(0,5 pt)** **Vérification de validité** : la valeur diluée (12,55 mg·L⁻¹) se situe bien à l'intérieur de la gamme d'étalonnage (1,0 à 30,0 mg·L⁻¹), entre le 4ᵉ et le 5ᵉ point. L'interpolation est donc licite — il ne s'agit pas d'une extrapolation.

**EF sanctionnés** : oublier le facteur de dilution 25 (−0,5) ; ne pas vérifier que la valeur est dans la gamme (−0,25) ; oublier les unités (−0,25).

#### Question 3 (2 pts) — Limites de détection et de quantification

- **(0,5 pt)** Formules : LD = 3,3 × s_y/x / a et LQ = 10 × s_y/x / a.
- **(0,5 pt)** LD = 3,3 × 1 480 / 18 451 = 4 884/18 451 = **0,265 mg·L⁻¹**
- **(0,5 pt)** LQ = 10 × 1 480 / 18 451 = 14 800/18 451 = **0,802 mg·L⁻¹**
- **(0,5 pt)** **Dimensionnement de la gamme** : le premier point de gamme (1,0 mg·L⁻¹) se situe à 1,25 fois la LQ. La gamme est donc **correctement dimensionnée mais avec une marge faible en bas** : on recommanderait de porter le premier point à 1,5 ou 2,0 mg·L⁻¹, ou de vérifier expérimentalement la justesse et la fidélité à 1,0 mg·L⁻¹ (l'ICH exige que la LQ soit confirmée expérimentalement et non seulement calculée).

**EF sanctionnés** : confondre les coefficients 3,3 et 10 (−0,5) ; utiliser σ du blanc au lieu de s_y/x sans le signaler (toléré si cohérent) ; ne pas conclure sur le dimensionnement (−0,5).

#### Question 4 (1 pt) — Conformité réglementaire

- **(0,5 pt)** Comparaison : 314 mg·L⁻¹ contre une limite de 150 mg·L⁻¹. Le rapport vaut 314/150 = **2,09**.
- **(0,5 pt)** **Conclusion : le produit est NON CONFORME**, avec une teneur supérieure de 109 % à la limite réglementaire. La conduite à tenir est de refaire l'analyse sur une seconde prise d'essai indépendante (confirmation), de vérifier l'identité du pic (temps de rétention et pureté spectrale DAD), puis, si la valeur est confirmée, d'émettre un rapport de non-conformité assorti de l'incertitude élargie.

**EF sanctionnés** : conclure à la conformité (−0,5) ; ne pas proposer de confirmation avant de rendre un résultat non conforme (−0,25).

#### Question 5 (1,5 pt) — Épaulement sur le flanc descendant

**Réponse attendue** *(1,5 pt — 0,5 par cause, deux attendues, + 0,5 pour la vérification)* :

- **(0,5 pt)** **Cause 1 — coélution partielle** : un second composé de la matrice (autre conservateur, par exemple l'acide sorbique, ou un produit de dégradation) élue juste après l'acide benzoïque et n'est pas résolu. C'est l'hypothèse la plus probable et la plus grave, car elle fausse l'aire intégrée.
- **(0,5 pt)** **Cause 2 — cause instrumentale ou chimique** : surcharge de colonne (échantillon trop concentré, injecter moins ou diluer davantage) ; solvant d'injection plus fort que la phase mobile initiale ; fritté d'entrée partiellement colmaté ou voie préférentielle dans le lit ; volume mort dans un raccord ; interaction avec les silanols résiduels pour un composé ionisable (l'acide benzoïque a un pKa de 4,20 : si le pH de la phase mobile est voisin de 4, les deux formes coexistent et le pic se déforme).
- **(0,5 pt)** **Vérification à conduire avant de rendre le résultat** : contrôler la **pureté spectrale du pic en DAD**, en comparant les spectres acquis au front, au sommet et à la queue du pic. Une divergence signe la coélution. En complément : réinjecter une solution étalon pure d'acide benzoïque pour vérifier si l'épaulement est présent (cause instrumentale) ou absent (coélution matricielle) ; tamponner la phase mobile à pH 2,5 pour bloquer l'ionisation.

**EF sanctionnés** : citer une seule cause (−0,5) ; ne proposer aucune vérification (−0,5) ; rendre le résultat sans réserve malgré l'épaulement (−0,5).

---

## PARTIE C — QCM (4 points)

*Barème : +0,25 par bonne réponse · −0,0625 par mauvaise réponse · 0 en l'absence de réponse · plancher 0.*

| N° | Réponse | Justification |
|---|---|---|
| 1 | **(tR − t₀)/t₀** | k' rapporte le temps passé dans la phase stationnaire au temps passé dans la phase mobile ; il est indépendant du débit et de la longueur de colonne. |
| 2 | **2 ≤ k' ≤ 10** | En dessous de 2 : coélution avec le front matriciel. Au-dessus de 10 : pic élargi, LQ dégradée, analyse inutilement longue. |
| 3 | **l'uracile** | Composé polaire non retenu en phase inverse. Le Blue Dextran sert en SEC, l'acétone à mesurer Vt. |
| 4 | **les deux solutés coéluent exactement** | α = 1 signifie k'₁ = k'₂. Le terme (α−1)/α s'annule : aucune efficacité, si grande soit-elle, ne séparera. |
| 5 | **N = 5,54 (tR/w½)²** | Le coefficient 5,54 correspond à la largeur à mi-hauteur ; le coefficient 16 s'applique à la largeur à la base. |
| 6 | **doubler la résolution** | Rs varie comme √N : quadrupler N multiplie Rs par √4 = 2. |
| 7 | **B/u** | La diffusion longitudinale est inversement proportionnelle à u : elle domine aux faibles débits, et de manière prépondérante en CPG. |
| 8 | **u_opt = √(B/C)** | Obtenu en annulant dH/du = −B/u² + C. La hauteur correspondante vaut H_min = A + 2√(BC). |
| 9 | **8,6** | Loi de Darcy : ΔP ∝ 1/dp². (5,0/1,7)² = 8,65. |
| 10 | **Rs ≥ 1,5** | Recouvrement des aires < 0,1 % : intégration exacte. Critère du System Suitability Test des pharmacopées. |
| 11 | **diminuer la polarité de l'éluant** | Sur silice (phase polaire), la force éluante croît avec la polarité. Rf = 0,92 signifie que l'éluant est trop fort. |
| 12 | **k' = (1 − Rf)/Rf** | Relation formelle montrant que CCM et chromatographie sur colonne obéissent à la même physique. Rf = 0,50 ⇔ k' = 1. |
| 13 | **les acides aminés et les amines primaires** | Formation du pourpre de Ruhemann. La proline, amine secondaire, donne une coloration jaune. |
| 14 | **diminuer le facteur de rétention k'** | En phase inverse, la force éluante croît avec la proportion de modificateur organique (règle des 10 %). |
| 15 | **le réfractomètre différentiel (RID)** | Toute variation de composition modifie l'indice de la phase mobile et produit une dérive rédhibitoire. |
| 16 | **les molécules les plus grosses sortent en premier** | Elles sont exclues des pores et ne parcourent que le volume interstitiel V₀. |

---

## Grille de report des notes

| Partie | Points obtenus | Barème |
|---|---|---|
| A — Synthèse (A1 ou A2) | ____ / 8 | 8 |
| B — Calcul (B1 ou B2) | ____ / 8 | 8 |
| C — QCM | ____ / 4 | 4 |
| **Total** | **____ / 20** | **20** |

---

## Erreurs les plus fréquemment observées — synthèse pour la séance de correction

1. **Confusion entre grandeur thermodynamique (α, k') et grandeur cinétique (N, H)**, qui conduit à proposer d'allonger la colonne face à une coélution — le réflexe exactement inverse de celui attendu.
2. **Oubli du carré** dans la conversion d'un facteur de résolution en facteur d'efficacité (Rs ∝ √N).
3. **Utilisation du coefficient 16 avec une largeur à mi-hauteur** au lieu de 5,54, qui surestime N d'un facteur 2,9.
4. **Omission du facteur de dilution** dans le calcul final d'une concentration.
5. **Valeurs numériques rendues sans unité** ou avec un nombre de chiffres significatifs incohérent : sanction systématique de 0,5 point sur l'ensemble de la copie.
6. **Absence d'interprétation critique** : un résultat numérique sans conclusion ne vaut que la moitié des points de la question.
