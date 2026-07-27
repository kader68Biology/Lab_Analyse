# Module 4 — Spectrophotométrie atomique

## Contrôle continu n° 1 — **Corrigé-barème détaillé**

**L3 Techniques de laboratoire en Biochimie-Génétique** · Semestre 5 · UEF 3.1
**Durée : 1 h 00** · Total 20 points

---

## PARTIE A — Synthèse (8 points)

### Sujet A1 — Corrigé

#### Question 1 (2 pts) — Finesse des raies atomiques

**Réponse attendue** *(2 pts)* :

- **(0,75 pt)** Un atome libre en phase gazeuse ne possède ni liaison, ni vibration, ni rotation : ses seuls états sont des niveaux électroniques discrets. Une transition met donc en jeu une énergie parfaitement définie — la largeur naturelle, imposée par le principe d'incertitude de Heisenberg, vaut environ 10⁻⁵ nm.
- **(0,5 pt)** L'effet Doppler (agitation thermique) élargit la raie à 2–5 × 10⁻³ nm. L'élargissement de Lorentz (collisions) contribue également. Le profil observé est la convolution, appelée **profil de Voigt**.
- **(0,5 pt)** Formule Doppler : Δλ_D = 7,16 × 10⁻⁷ × λ₀ × √(T/M). Pour Zn à 213,9 nm à 2 300 K : Δλ_D ≈ 2 × 10⁻³ nm.
- **(0,25 pt)** **EF sanctionnés** : confondre bande moléculaire (20–80 nm) et raie atomique (−0,5 pt) ; ne pas mentionner le profil de Voigt (−0,5 pt).

#### Question 2 (3 pts) — Boltzmann

**Réponse attendue** *(3 pts)* :

- **(0,5 pt)** Loi : N_j/N₀ = (g_j/g₀) × exp(−ΔE/k_B T). La fraction excitée dépend de ΔE (donc λ) et de T.
- **(1 pt)** Application numérique : pour le **sodium** (589,0 nm, ΔE ≈ 2,10 eV) à 2 573 K : N_j/N₀ ≈ 1,7 × 10⁻⁴. Pour le **zinc** (213,9 nm, ΔE ≈ 5,80 eV) à 2 573 K : N_j/N₀ ≈ 6 × 10⁻¹¹.
- **(0,75 pt)** Conclusion en flamme : la fraction excitée est **négligeable** pour le zinc et faible pour le sodium. Or l'émission est proportionnelle à cette fraction, et l'absorption à (1 − fraction), très proche de 1. La population fondamentale étant 99,999 999 99 % (Zn), l'**absorption** est la technique de choix en flamme.
- **(0,75 pt)** À 7 000 K (plasma) : la fraction excitée du Zn atteint 6,5 × 10⁻⁵ et celle du Na 6,3 × 10⁻², valeurs mesurables. L'**émission** (ICP-AES) devient exploitable, avec l'avantage décisif du multi-élémentaire simultané.

#### Question 3 (1,5 pt) — Lampe HCL

**Réponse attendue** *(1,5 pt)* :

- **(0,75 pt)** La HCL est constituée d'une cathode creuse en métal à doser, d'une anode tungstène, scellée sous 300 Pa de Ne ou Ar. Sous 300–500 V, le gaz s'ionise, les ions positifs bombardent la cathode, arrachent des atomes métalliques par pulvérisation cathodique, qui se désexcitent en émettant les raies de l'élément.
- **(0,5 pt)** La lampe fonctionne à basse pression et température modérée : sa raie d'émission est **plus fine** que la raie d'absorption élargie dans l'atomiseur. La loi de Beer-Lambert reste donc applicable.
- **(0,25 pt)** Une lampe D₂ émet un **continuum** : même filtrée par un monochromateur de 0,1 nm, sa bande passante reste 20–50 fois trop large pour sonder une raie atomique. La mesure serait non linéaire et très peu sensible.

#### Question 4 (1,5 pt) — Conséquences structurelles

**Réponse attendue** *(1,5 pt)* :

- **(0,75 pt)** **Mono-élémentaire** : une lampe par élément ⇒ impossible de mesurer simultanément plusieurs analytes sur le même échantillon.
- **(0,75 pt)** **Séquentielle** : pour doser N éléments sur un échantillon, il faut N montages/démontages de lampe, N stabilisations (15–30 min chacune), N passages ⇒ durée et coût prohibitifs pour les bilans multi-élémentaires. C'est la motivation principale du passage à l'ICP-AES/ICP-MS dès qu'on a plus de 3–4 éléments à doser.

---

### Sujet A2 — Corrigé

#### Question 1 (2,5 pts) — Comparaison FAAS / ETAAS

**Réponse attendue** *(2,5 pts — 0,5 par critère)* :

| Critère | FAAS | ETAAS |
|---|---|---|
| Sensibilité (LOD) | 1–100 µg/L | 0,005–1 µg/L (×100–1000) |
| Précision (RSD) | 0,3–1 % | 2–8 % |
| Volume | 1–5 mL | 5–50 µL |
| Débit | 10–15 éch/h | 2–4 éch/h |
| Coût par analyse | faible | plus élevé (tube graphite, argon) |

**Conclusion** : FAAS pour teneurs élevées + précision ; ETAAS pour traces + microvolumes + matrices complexes.

#### Question 2 (2,5 pts) — Programme thermique

**Réponse attendue** *(2,5 pts — 0,6 par phase + 0,1 cohérence)* :

1. **(0,6 pt)** **Séchage** : 110–130 °C, rampe 5 °C/s. Évaporation du solvant. Une rampe trop rapide ⇒ ébullition et projection hors du tube.
2. **(0,6 pt)** **Pyrolyse** : 300–1 200 °C. Destruction de la matrice organique et volatilisation des sels. Étape critique : compromis entre élimination de la matrice et conservation de l'analyte.
3. **(0,6 pt)** **Atomisation** : 1 800–2 700 °C, rampe 2 000 °C/s, **arrêt du flux d'argon** pendant 3–5 s pour confiner la vapeur atomique. Signal enregistré.
4. **(0,6 pt)** **Nettoyage** : 2 500–2 700 °C. Élimination des résidus et prévention de l'effet mémoire.
5. **(0,1 pt)** Cohérence : respecter l'ordre indiqué ; ne jamais inverser séchage et pyrolyse.

#### Question 3 (2 pts) — Courbe de pyrolyse et modificateur

**Réponse attendue** *(2 pts)* :

- **(1 pt)** Courbe de pyrolyse : on fixe la température d'atomisation à une valeur élevée, puis on mesure l'absorbance pour des températures de pyrolyse croissantes (paliers de 100 °C). Le tracé montre un plateau puis une chute. La température optimale est la valeur la plus élevée du plateau (généralement 50–100 °C avant le décrochement), car elle élimine le maximum de matrice sans perte d'analyte.
- **(0,5 pt)** Modificateur Pd/Mg(NO₃)₂ : déplace le plateau de pyrolyse de 200 à 400 °C vers le haut, en formant un composé thermostable avec l'analyte (Pb, Cd, As, Se, Sb, Tl). Permet d'atteindre 1 000–1 200 °C de pyrolyse, soit une bien meilleure élimination de la matrice.
- **(0,5 pt)** Symétriquement, on trace la courbe d'atomisation à pyrolyse fixée : on retient la température la plus basse du plateau pour préserver la durée de vie du tube.

#### Question 4 (1 pt) — Choix d'application

**Réponse attendue** *(1 pt — 0,33 par cas)* :

- **(a) Calcium sérique à 100 mg/L** : **FAAS** (teneur élevée, précision clinique requise, ajouter LaCl₃ 1 % pour libérer Ca²⁺ des phosphates).
- **(b) Plombémie à 30 µg/L** : **ETAAS** avec correction Zeeman et modificateur Pd/Mg (LOD 0,1 µg/L, méthode de référence pour le saturnisme). Alternative moderne : ICP-MS.
- **(c) Zinc dans 50 µL de LCR** : **ETAAS** obligatoire (volume trop faible pour la flamme), dépôt de 20 µL en triplicat, modificateur si nécessaire.

---

## PARTIE B — Calcul (8 points)

### Sujet B1 — Corrigé (Boltzmann appliqué à As)

#### Question 1 (1,5 pt) — Énergie de transition

**Réponse attendue** *(1,5 pt)* :

- ΔE = h·c/λ = (6,626 × 10⁻³⁴ × 2,998 × 10⁸) / (193,7 × 10⁻⁹) = 1,026 × 10⁻¹⁸ J *(0,75 pt)*
- ΔE = 1,026 × 10⁻¹⁸ / 1,602 × 10⁻¹⁹ = **6,40 eV** *(0,75 pt)*

#### Question 2 (2 pts) — Flamme à 2 573 K

**Réponse attendue** *(2 pts)* :

- Exposant = −ΔE/(k_B T) = −1,026 × 10⁻¹⁸ / (1,381 × 10⁻²³ × 2 573) = −28,86 *(0,75 pt)*
- N_j/N₀ = 4 × e⁻²⁸'⁸⁶ = 4 × 3,07 × 10⁻¹³ = **1,23 × 10⁻¹²** *(0,75 pt)*
- Conclusion *(0,5 pt)* : moins d'un atome sur 800 milliards est excité. L'**émission** est totalement inexploitable en flamme. **Absorption** atomique = technique de choix.

#### Question 3 (2 pts) — Plasma à 7 000 K

**Réponse attendue** *(2 pts)* :

- Exposant = −1,026 × 10⁻¹⁸ / (1,381 × 10⁻²³ × 7 000) = −10,61 *(0,75 pt)*
- N_j/N₀ = 4 × e⁻¹⁰'⁶¹ = 4 × 2,42 × 10⁻⁵ = **9,68 × 10⁻⁵** *(0,75 pt)*
- Conclusion *(0,5 pt)* : la fraction excitée a été multipliée par **80 millions**. L'émission devient exploitable. **ICP-AES ou ICP-MS** sont les techniques de choix.

#### Question 4 (2,5 pts) — Intérêt respectif pour As dans le sérum

**Réponse attendue** *(2,5 pts)* :

- **(0,5 pt)** SAA flamme : impossible — la raie à 193,7 nm est dans l'UV du vide, l'O₂ de l'air absorbe. Même en SAA four, la sensibilité est limite.
- **(0,75 pt)** ETAAS : possible, mais la génération d'hydrures (AAS-HG) est préférable : AsH₃ généré chimiquement, séparé du liquide et atomisé dans une cellule de quartz chauffée, donne une LOD ≈ 0,01 µg/L. Souffre des interférences des métaux de transition.
- **(0,75 pt)** ICP-AES : possible (raie 228,812 nm, interférée par Cd 228,802 nm). LOD ≈ 5 µg/L, donc limite pour les teneurs sériques usuelles (qq µg/L).
- **(0,5 pt)** ICP-MS : technique de référence actuelle. LOD au ng/L pour ⁷⁵As avec cellule de réaction (mode H₂ ou O₂), résout l'interférence ArCl⁺, robuste et rapide.

---

### Sujet B2 — Corrigé (Étalonnage FAAS et ajouts dosés)

#### Question 1 (3 pts) — Régression linéaire

**Réponse attendue** *(3 pts)* :

- n = 6, Σx = 5,20, Σy = 1,255, Σx² = 7,93, Σy² = 0,464 18, Σxy = 1,946 5 *(calculs détaillés dans la marge)*

Reprenons proprement :
- Σx = 0 + 0,20 + 0,50 + 1,00 + 1,50 + 2,00 = 5,20
- Σy = 0,002 + 0,049 + 0,120 + 0,243 + 0,360 + 0,481 = 1,255
- x̄ = 0,8667 ; ȳ = 0,2092
- Σx² = 0 + 0,04 + 0,25 + 1,00 + 2,25 + 4,00 = 7,540
- Sxx = 7,540 − 5,20²/6 = 7,540 − 4,5067 = 3,0333
- Σy² = 0,000004 + 0,002401 + 0,014400 + 0,059049 + 0,129600 + 0,231361 = 0,436815
- Syy = 0,436815 − 1,255²/6 = 0,436815 − 0,262504 = 0,174311
- Σxy = 0 + 0,20·0,049 + 0,50·0,120 + 1,00·0,243 + 1,50·0,360 + 2,00·0,481
  = 0 + 0,0098 + 0,0600 + 0,2430 + 0,5400 + 0,9620 = 1,8148
- Sxy = 1,8148 − 5,20 × 1,255/6 = 1,8148 − 1,0877 = 0,7271

- **Pente** *(0,75 pt)* : a = Sxy/Sxx = 0,7271/3,0333 = **0,2397 L·mg⁻¹**
- **Ordonnée** *(0,75 pt)* : b = ȳ − a·x̄ = 0,2092 − 0,2397 × 0,8667 = 0,2092 − 0,2077 = **0,0015**
- **R²** *(0,75 pt)* : R² = (Sxy)²/(Sxx·Syy) = (0,7271)²/(3,0333 × 0,174311) = 0,5287/0,5287 = **0,99996** (très proche de 1)
- **s_y/x** *(0,75 pt)* : = √((Syy − a·Sxy)/(n−2)) = √((0,174311 − 0,2397 × 0,7271)/4) = √((0,174311 − 0,174306)/4) = √(0,0000050/4) = √(0,00000126) = **0,00112**

#### Question 2 (1,5 pt) — Concentration du sérum

**Réponse attendue** *(1,5 pt)* :

- C_diluée = (A − b)/a = (0,184 − 0,0015)/0,2397 = 0,1825/0,2397 = **0,7613 mg/L** *(0,5 pt)*
- C_sérum = 0,7613 × 5 = **3,807 mg/L** *(0,5 pt)*
- C_sérum en µmol/L = (3,807/65,38) × 1 000 = **58,2 µmol/L** *(0,5 pt)*

#### Question 3 (1,5 pt) — Interprétation

**Réponse attendue** *(1,5 pt)* :

- 58,2 µmol/L est **très supérieur** à l'intervalle de référence 11–18 µmol/L (facteur ~3,5 au-dessus de la borne supérieure). Avant de conclure à une pathologie, **deux causes analytiques doivent être exclues** :
  - **(0,75 pt)** **Hémolyse** : l'érythrocyte contient environ 10 fois plus de zinc que le plasma. Une hémolyse même discrète (sérum rosé) multiplie le résultat. Vérifier l'aspect du sérum, doser l'hémoglobine libre si besoin, demander un nouveau prélèvement.
  - **(0,75 pt)** **Contamination pré-analytique** : un tube de prélèvement ordinaire peut relarguer plusieurs µg/L de Zn. Utiliser des tubes certifiés « trace element free » (bouchon bleu marine), vérifier le blanc dispositif.

#### Question 4 (2 pts) — Ajouts dosés

**Réponse attendue** *(2 pts)* :

- Régression linéaire des ajouts : x = ajout, y = absorbance
  - Σx = 0+1+2+3+4 = 10 ; Σy = 0,184+0,232+0,278+0,326+0,373 = 1,393
  - x̄ = 2,0 ; ȳ = 0,2786
  - Sxx = 0+1+4+9+16 − 100/5 = 30 − 20 = 10
  - Sxy = 0+0,232+0,556+0,978+1,492 − 10×1,393/5 = 3,258 − 2,786 = 0,472
  - pente a = 0,472/10 = 0,0472 L·µg⁻¹
  - ordonnée b = 0,2786 − 0,0472×2,0 = 0,2786 − 0,0944 = 0,1842
- **Concentration par ajouts dosés** *(1 pt)* : C_x = |b/a| = 0,1842/0,0472 = **3,90 µg/L dans la solution diluée**, soit C_sérum = 3,90 × 5 = **19,5 µg/L = 0,0195 mg/L** = **0,30 µmol/L** (à 5 chiffres).
- **Comparaison** *(0,5 pt)* : l'écart entre étalonnage externe (58,2 µmol/L) et ajouts dosés (0,30 µmol/L) est **de plus de 2 ordres de grandeur** ! Cela traduit un **effet de matrice majeur** ou un problème de contamination/dilution ; il faut suspecter une erreur de dilution ou de préparation.
- **Conclusion** : résultat incohérent ; la discordance massive impose de **recommencer** l'analyse avec vérification méticuleuse des dilutions et un blanc dispositif.

*Remarque pour le correcteur* : un tel écart dans l'énoncé signale volontairement une erreur de manipulation typique d'un étudiant. Le barème valorise la démarche de détection (1 pt) et le calcul (1 pt). Les étudiants qui ne détectent pas l'incohérence sont sanctionnés.

---

## PARTIE C — QCM commun (4 points)

| Q | Réponse | Explication |
|---|---|---|
| 1 | a | Largeur naturelle ≈ 10⁻⁵ nm (Heisenberg) |
| 2 | a | Air-C₂H₂ : 2 300 °C |
| 3 | a | HCL : raie plus fine que la raie d'absorption |
| 4 | b | ETAAS : 90–100 % d'atomisation |
| 5 | a | Ar interrompu pendant l'atomisation |
| 6 | a | Pd/Mg : stabilise l'analyte |
| 7 | a | Lanthane = libérateur pour phosphates/Ca |
| 8 | a | Zeeman = fond spectral uniquement |
| 9 | a | Cs : réprime l'ionisation |
| 10 | a | Plasmagène : 12–18 L/min |
| 11 | a | NAZ : 6 000–6 500 K |
| 12 | a | Ar : E_ion = 15,76 eV > tous analytes |
| 13 | a | ICP-MS : 8–9 décades |
| 14 | a | ⁴⁰Ar¹⁶O⁺ interférence ⁵⁶Fe⁺ |
| 15 | a | KED : section efficace différente |
| 16 | a | Pb sur sang total (>95 % érythrocytaire) |

---

## Grille de notation finale

| Partie | Points |
|---|---|
| A — Synthèse | 8 |
| B — Calcul | 8 |
| C — QCM | 4 |
| **TOTAL** | **20** |

**Mention** : ≥ 16 « Très bien » · 14–15,9 « Bien » · 12–13,9 « Assez bien » · 10–11,9 « Passable » · < 10 « Insuffisant ».

*Document reproductible à des fins pédagogiques.*
