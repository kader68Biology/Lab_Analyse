# Module 4 — Spectrophotométrie atomique

## Examen final — **Corrigé-barème détaillé**

**L3 Techniques de laboratoire en Biochimie-Génétique** · Session mai 2026
**Durée : 1 h 30** · Total 20 points

---

## Question de synthèse (10 points)

### Partie 1 — Choix de la technique (3,5 pts)

#### Question 1 (2 pts) — Comparaison des trois techniques

**Réponse attendue** *(2 pts — 0,4 par critère)* :

| Critère | UV-Visible | ETAAS | ICP-MS |
|---|---|---|---|
| LOD Cd urinaire | inapplicable (Cd n'absorbe pas en UV-visible moléculaire) | 0,005–0,05 µg/L | 0,001–0,01 µg/L |
| Spécificité | — | mono-élémentaire, sujette aux phosphates | excellente, isotopique |
| Débit | — | 2–4 éch/h | 30–60 éch/h (multi-élémentaire) |
| Coût | faible | modéré | élevé (300 k€ + argon) |
| Tolérance matrice urinaire | — | limitée (matrice salée,urée) | limitée (≤ 0,2 % sels sans dilution) |

**Conclusion** *(0,4 pt)* : l'UV-visible est inadapté (Cd non dosable par absorption moléculaire). Le choix se fait entre ETAAS et ICP-MS.

#### Question 2 (1,5 pt) — ETAAS vs ICP-MS

**Réponse attendue** *(1,5 pt — 0,5 par argument)* :

- **ICP-MS** est la technique de **choix** pour cette application car : (i) **multi-élémentaire** — la cohorte comprend d'autres expositions (Pb, Hg) qu'il faut documenter simultanément ; (ii) **sensibilité supérieure** d'un facteur 5–10 pour Cd ; (iii) **débit** 10 fois supérieur en mode multi-élémentaire ; (iv) **rapidité d'analyse** cruciale pour 12 échantillons.
- **ETAAS** reste une alternative acceptable si l'ICP-MS n'est pas disponible : (i) **moins coûteux** ; (ii) **bonne sensibilité** pour Cd (0,005 µg/L) ; (iii) **mono-élémentaire** ⇒ monter une analyse de 12 échantillons prendrait 3–4 h, contre 30 min en ICP-MS.
- **Décision** *(0,5 pt)* : en routine, on choisira l'ICP-MS. En l'absence, ETAAS avec modificateur Pd/Mg et correction Zeeman.

---

### Partie 2 — Préparation de l'échantillon (3 pts)

#### Question 3 (1,5 pt) — Minéralisation : pourquoi et quand ?

**Réponse attendue** *(1,5 pt)* :

- **(0,75 pt)** En **ICP-MS**, la minéralisation est **quasi indispensable** : la matrice urinaire (urée, créatinine, sels) encrasse le nébuliseur, dépose du carbone sur les cônes, génère des interférences polyatomiques carbonées (ArC⁺, ArCN⁺) et chlorées (ArCl⁺ sur ⁷⁵As). La minéralisation HNO₃/H₂O₂ détruit la matière organique et libère les métaux sous forme ionique dans HNO₃ 2 % final.
- **(0,75 pt)** En **ETAAS**, une simple **dilution** (1/5 à 1/10) dans le diluant Triton X-100 0,1 % + HNO₃ 0,2 % peut suffire : le programme thermique (séchage, pyrolyse, atomisation) **détruit thermiquement** la matrice organique. La minéralisation complète n'est nécessaire que pour les teneurs ultra-traces ou les matrices très chargées.

#### Question 4 (1,5 pt) — Protocole de minéralisation

**Réponse attendue** *(1,5 pt — 0,3 par étape)* :

1. **Pesée** : prélever 5,0 mL d'urine dans un réacteur en PTFE préalablement décontaminé (HNO₃ 10 % 24 h, rincé 5× à l'eau ultrapure).
2. **Ajout des réactifs** : 5,0 mL de HNO₃ 65 % qualité ultrapure + 2,0 mL de H₂O₂ 30 %. Laisser réagir 15 min à froid réacteur ouvert (dégazage, évite la surpression).
3. **Programme micro-ondes** : rampe 1 → 120 °C en 5 min (600 W) ; palier 1 → 120 °C 5 min ; rampe 2 → 190 °C en 8 min (1 000 W) ; palier 2 → 190 °C 15 min (digestat limpide et incolore).
4. **Refroidissement** : 20 min jusqu'à < 40 °C avant ouverture, sous hotte.
5. **Transvasage** : fiole jaugée 25,0 mL en polypropylène, rincer 3× le réacteur, ajouter le standard interne (Ge, Rh ou Re à 10 µg/L), compléter avec eau ultrapure → HNO₃ 2 % final.
6. **Témoins** : blanc de minéralisation + matériau de référence certifié, traités en parallèle.

---

### Partie 3 — Validation et expression du résultat (3,5 pts)

#### Question 5 (2 pts) — Critères de validation

**Réponse attendue** *(2 pts — 0,5 par paramètre)* :

- **LOD (limite de détection)** = 3,3 × s(blanc)/a, où s(blanc) est l'écart type sur ≥ 10 blancs indépendants et a la pente d'étalonnage. Critère : confirmée par un signal ≥ 3 × s(blanc) sur un étalon à 2–3 fois la LOD.
- **LOQ (limite de quantification)** = 10 × s(blanc)/a. Critère : RSD ≤ 20 % et récupération 80–120 % au niveau LOQ (vérifié sur 6 répétitions).
- **Justesse** : récupération 90–110 % sur matériau de référence certifié OU |z-score| < 2 (z = (C_mesurée − C_certifiée)/σ_certifiée).
- **Fidélité** : RSD ≤ 5 % en ICP-MS (≤ 10 % en ETAAS) sur 6 répétitions à 3 niveaux, et RSD ≤ 10–15 % en fidélité intermédiaire (3 jours × 2 opérateurs).

#### Question 6 (1,5 pt) — Rédaction et conformité

**Réponse attendue** *(1,5 pt)* :

- **Rédaction normalisée** *(0,75 pt)* : *« Cadmium urinaire = (4,8 ± 0,7) µg/g de créatinine (k = 2, niveau de confiance ~95 %), ICP-MS quadripolaire avec cellule de collision hélium (KED), référence normative NF EN ISO 17294-2. »*
- **Conformité** *(0,75 pt)* : l'intervalle de confiance s'étend de 4,1 à 5,5 µg/g créatinine. Il **chevauche** la valeur limite de 5 µg/g : on ne peut donc ni affirmer, ni exclure le dépassement. La **décision statistiquement rigoureuse** est de considérer le résultat comme non concluant et de demander un **contrôle sur un nouveau prélèvement**, idéalement par une méthode différente. Une conclusion hâtive (« conforme » ou « non conforme ») serait méthodologiquement incorrecte.

---

## Exercice de calcul (6 points)

### Question 1 (1 pt) — Correction du blanc

**Réponse attendue** *(1 pt)* :

- C_corrigée (solution finale diluée 1/10) = 8,42 − 0,31 = **8,11 µg/L** *(0,5 pt)*
- Dans le digestat non dilué : C_digestat = 8,11 × 10 = **81,1 µg/L** *(0,5 pt)*

### Question 2 (2 pts) — Masse et teneur

**Réponse attendue** *(2 pts)* :

- Volume du digestat = 25,0 mL = 0,0250 L
- m(Cu) = 81,1 × 0,0250 = **2,0275 µg** *(1 pt)*
- Teneur = 2,0275/0,2453 = **8,27 µg/g = 8,27 mg/kg de matière sèche** *(1 pt)*

### Question 3 (1,5 pt) — Récupération et z-score

**Réponse attendue** *(1,5 pt)* :

- Récupération = 100 × 12,4/12,8 = **96,9 %** *(0,5 pt)*. Critère 90–110 % : **conforme**.
- z-score = (12,4 − 12,8)/0,6 = **−0,67** *(0,5 pt)*. |z| = 0,67 < 2 : **satisfaisant**.
- Conclusion *(0,5 pt)* : la justesse est démontrée sur cette série. Les résultats des échantillons peuvent être validés et rapportés.

### Question 4 (1,5 pt) — Incertitude et rédaction

**Réponse attendue** *(1,5 pt)* :

- u_c(rel) = √(2,5² + 4,0² + 3,0² + 1,5²) = √(6,25 + 16,00 + 9,00 + 2,25) = √33,50 = **5,79 %** *(0,5 pt)*
- u_c(abs) = 5,79 % × 8,27 = 0,479 mg/kg
- U = 2 × 0,479 = **0,958 mg/kg ≈ 1,0 mg/kg** *(0,5 pt)*
- Rédaction *(0,5 pt)* : *« Cuivre hépatique = (8,3 ± 1,0) mg/kg de matière sèche (k = 2, niveau de confiance ~95 %), ICP-MS quadripolaire après minéralisation micro-ondes HNO₃/H₂O₂, standard interne ⁷⁴Ge. »*

---

## QCM (4 points) — Réponses et explications

| Q | Réponse | Explication |
|---|---|---|
| 1 | a | Δλ_D = 7,16 × 10⁻⁷ × λ₀ × √(T/M) |
| 2 | a | HCL : Ne ou Ar, ≈ 300 Pa |
| 3 | a | Modulation : rejeter l'émission continue de la flamme |
| 4 | a | T_pyrolyse = bord supérieur du plateau |
| 5 | b | Modificateur universel = Pd + Mg |
| 6 | b | Libérateur (La) ou tampon (Cs) |
| 7 | a | Zeeman : champ → dédoublement de la raie |
| 8 | a | Ajouts dosés : effet de matrice multiplicatif |
| 9 | a | E_ion(Ar) = 15,76 eV |
| 10 | a | NAZ : 6 000–6 500 K |
| 11 | a | KED (He) : supprime ⁴⁰Ar¹⁶O⁺ |
| 12 | a | Standard interne : absent + masse proche |
| 13 | a | Dilution isotopique : méthode primaire |
| 14 | a | LOD = 3,3σ/pente |
| 15 | a | Plomb : sang total (95 % érythrocytaire) |
| 16 | b | 2 < \|z\| < 3 : douteux |

---

## Grille de notation finale

| Section | Points max |
|---|---|
| Synthèse Q1–Q2 (choix technique) | 3,5 |
| Synthèse Q3–Q4 (préparation) | 3,0 |
| Synthèse Q5–Q6 (validation) | 3,5 |
| Calcul Q1–Q4 (cuivre hépatique) | 6,0 |
| QCM (16 items) | 4,0 |
| **TOTAL** | **20,0** |

**Mention** : ≥ 16 « Très bien » · 14–15,9 « Bien » · 12–13,9 « Assez bien » · 10–11,9 « Passable » · < 10 « Insuffisant ».

---

*Corrigé publié en accompagnement du sujet. Toute reproduction doit mentionner la source : Module 4 — Spectrophotométrie atomique, L3 Biochimie-Génétique, UEF 3.1.*
