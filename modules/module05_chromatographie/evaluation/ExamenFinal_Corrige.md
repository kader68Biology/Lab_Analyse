# Module 5 — Techniques de chromatographie

## Examen final — **Corrigé-barème détaillé**

**L3 Techniques de laboratoire en Biochimie-Génétique** · Semestre 5 · UEF 3.1
**Durée : 1 h 30** · Total 20 points

> *Ce document est destiné au correcteur. Il précise, pour chaque question, la réponse attendue, la répartition des points et les **erreurs fréquentes (EF)** à sanctionner. Les pénalités indiquées ne peuvent pas conduire à une note négative sur une question.*

---

## PARTIE A — Synthèse (10 points)

### Sujet A1 — Corrigé : dosage d'une fluoroquinolone dans le lait

#### Question 1 (2 pts) — Analyse du problème

**Réponse attendue** *(2 pts — les sept questions, 0,25 chacune, arrondi à 2)* :

- **Nature** : petite molécule organique, 331 g·mol⁻¹, non volatile, thermolabile.
- **Propriétés** : logP = 0,28 — molécule **modérément polaire**, donc retenue en phase inverse mais faiblement. Deux pKa (6,1 et 8,7) : **amphotère**, l'état de charge dépend fortement du pH, ce qui impose de tamponner la phase mobile. **Fluorescente** : atout majeur pour la détection.
- **Matrice** : lait de vache — matrice **très complexe** contenant 3 à 4 % de lipides, 3 % de protéines (caséines), du lactose et des sels. Elle exige une déprotéinisation et une délipidation.
- **Objectif** : quantifier en contexte réglementaire, avec preuve d'identification.
- **Concentration** : LMR à 100 µg·kg⁻¹, soit 0,1 mg·kg⁻¹ ; il faut pouvoir quantifier au moins jusqu'à la moitié de la LMR, donc une LQ ≤ 50 µg·kg⁻¹, voire ≤ 10 µg·kg⁻¹.
- **Contraintes** : contrôle officiel, donc méthode validée, accréditation ISO 17025, traçabilité complète, débit d'échantillons potentiellement élevé.
- **Niveau de preuve** : contrôle réglementaire — l'identification doit être **prouvée** (règlement (UE) 2021/808 : deux transitions MRM avec rapport dans la tolérance, ou fluorescence + confirmation MS).

**EF sanctionnés** : ne pas exploiter le logP et les pKa fournis (−0,5) ; oublier la complexité de la matrice (−0,5) ; ne pas relier la concentration cible au choix du détecteur (−0,25).

#### Question 2 (2 pts) — Choix de la technique séparative

**Réponse attendue** *(2 pts)* :

- **(1 pt)** **Choix retenu : HPLC ou UHPLC en phase inverse sur C18**, avec une phase mobile tamponnée à pH acide (par exemple acide formique 0,1 % ou tampon formiate d'ammonium 10 mM à pH 3,0) et un gradient eau/acétonitrile.
  **Justification** : avec logP = 0,28, la molécule est retenue en phase inverse. Le tampon acide est **indispensable** : à pH 3, la fonction acide (pKa 6,1) est protonée et non ionisée, ce qui supprime la traînée et fige l'état de charge, donc stabilise le temps de rétention. Sans tampon, une variation de pH de 0,3 unité déplacerait le pic et déformerait sa symétrie.
- **(0,5 pt)** **Option écartée n° 1 — la CPG** : la molécule n'est ni volatile ni thermostable ; une dérivatisation serait nécessaire, complexe et peu reproductible sur cette matrice. Écartée.
- **(0,5 pt)** **Option écartée n° 2 — la HILIC** : elle serait pertinente pour un composé de logP fortement négatif. Ici logP = 0,28 : la molécule est suffisamment apolaire pour être retenue en phase inverse, et la HILIC apporterait un temps d'équilibrage plus long sans bénéfice. Écartée.
  *Autres options écartées acceptées* : échange d'ions (praticable vu le caractère amphotère, mais moins robuste et mal compatible MS à cause du sel) ; CCM (aucune sensibilité au niveau du µg·kg⁻¹).

**EF sanctionnés** : ne pas justifier le tampon alors que deux pKa sont fournis (−0,75) ; n'écarter aucune option ou les écarter sans argument (−0,5 par option) ; proposer la CPG sans dérivatisation (−0,5).

#### Question 3 (1,5 pt) — Choix du détecteur

**Réponse attendue** *(1,5 pt)* :

- **(0,75 pt)** **Deux détecteurs recevables, à comparer.** La **fluorescence** exploite la fluorescence native de la molécule : limite de détection de l'ordre de 1 à 100 pg injectés, sélectivité double (λ_ex et λ_em), coût modéré, robustesse élevée. Le **LC-MS/MS en mode MRM** offre une LQ de l'ordre du pg·mL⁻¹, une sélectivité supérieure et surtout la **preuve d'identification** par deux transitions.
- **(0,5 pt)** **Choix argumenté** : en contexte de contrôle officiel, le **LC-MS/MS est requis** pour la confirmation, car le règlement impose une preuve d'identification que la fluorescence seule n'apporte pas. La fluorescence reste excellente comme méthode de criblage à haut débit, la MS/MS étant réservée à la confirmation des échantillons suspects — c'est le schéma « screening + confirmation » usuel.
- **(0,25 pt)** **Détecteurs écartés** : l'UV simple (sensibilité insuffisante et aucune sélectivité en matrice lait) ; l'ELSD et le RID (sensibilité très insuffisante, plusieurs ordres de grandeur au-dessus de la cible).

**EF sanctionnés** : proposer l'UV seul (−1) ; ne pas exploiter la fluorescence native pourtant indiquée dans l'énoncé (−0,5) ; ne pas mentionner l'exigence de preuve d'identification (−0,25).

#### Question 4 (2 pts) — Préparation d'échantillon

**Réponse attendue** *(2 pts)* :

- **(0,25 pt)** **Ajout de l'étalon interne marqué DÈS la pesée**, avant toute manipulation : c'est la condition pour qu'il subisse exactement les mêmes pertes que l'analyte.
- **(0,5 pt)** **Déprotéinisation** : ajouter 2 à 3 volumes d'acétonitrile froid (ou une solution d'acide trichloracétique), agiter au vortex, laisser 15 min à 4 °C. Les caséines précipitent. **Justification** : les protéines colmatent la colonne et provoquent d'importants effets de matrice en source ESI.
- **(0,25 pt)** **Centrifugation** 15 min à 10 000 g et 4 °C ; récupérer le surnageant.
- **(0,5 pt)** **Délipidation** : congélation à −20 °C pendant 1 h puis centrifugation à froid (les lipides figent et sont éliminés), ou extraction par l'hexane. **Justification** : les phospholipides sont la principale cause de suppression d'ionisation en ESI et encrassent durablement la colonne.
- **(0,25 pt)** **Purification et concentration par SPE** sur cartouche polymérique HLB : conditionnement au méthanol, équilibration à l'eau, chargement de l'extrait dilué, lavage à l'eau/méthanol 95:5, élution au méthanol.
- **(0,25 pt)** **Évaporation** sous azote et reprise dans la phase mobile initiale — jamais dans un solvant plus fort, sous peine de déformer les premiers pics — puis **filtration 0,22 µm** avant injection.

**EF sanctionnés** : ne pas déprotéiniser une matrice lait (−0,75) ; ignorer les lipides (−0,5) ; ajouter l'étalon interne juste avant injection (−0,5, erreur conceptuelle grave) ; reprendre l'extrait sec dans du méthanol pur (−0,25).

#### Question 5 (1,5 pt) — Mode d'étalonnage

**Réponse attendue** *(1,5 pt)* :

- **(0,5 pt)** **Étalonnage interne avec un étalon marqué isotopiquement (SIL-IS)**, de préférence ¹³C ou ¹⁵N plutôt que ²H, la droite étant établie sur le **rapport des aires** analyte/étalon interne.
- **(0,5 pt)** **Pourquoi c'est indispensable ici** : deux raisons cumulatives. D'abord les **pertes variables** au cours d'une préparation en cinq étapes (précipitation, centrifugation, délipidation, SPE, évaporation) : le rendement d'extraction n'est ni de 100 % ni parfaitement reproductible. Ensuite, et surtout, l'**effet de matrice** en source ESI : les phospholipides résiduels du lait suppriment l'ionisation, parfois de 50 à 80 %, de manière variable d'un échantillon à l'autre. Un étalonnage externe donnerait des résultats faux par défaut, sans aucun signal d'alerte.
- **(0,5 pt)** **Pourquoi l'analogue marqué et pas un analogue structural** : il coélue exactement avec l'analyte, donc il subit **rigoureusement la même suppression d'ionisation au même instant**. Le rapport des aires est alors insensible à l'effet de matrice. On complètera par un **étalonnage matriciel** (gamme préparée dans du lait blanc ayant subi toute la procédure).

**EF sanctionnés** : proposer un étalonnage externe (−1) ; proposer les ajouts dosés sans justifier (acceptable mais moins adapté au haut débit : −0,25) ; ne pas expliquer le mécanisme de compensation de l'effet de matrice (−0,5).

#### Question 6 (1 pt) — Validation ICH Q2(R1)

**Réponse attendue** *(1 pt)* :

- **(0,25 pt)** **Liste des critères** : spécificité, linéarité, domaine, justesse, fidélité (répétabilité et fidélité intermédiaire), limite de détection, limite de quantification, robustesse, stabilité.
- **(0,75 pt)** **Trois critères détaillés** (0,25 chacun) — exemples acceptés :
  - **Spécificité** : analyser au minimum 6 laits blancs d'origines différentes ; aucun pic interférent au temps de rétention de l'analyte supérieur à 20 % de la réponse à la LQ ; rapport des deux transitions MRM dans une tolérance de ± 20 à 30 %.
  - **Justesse** : dopage d'un lait blanc à trois niveaux (0,5 · 1,0 · 1,5 × LMR), trois répétitions par niveau, soit 9 déterminations. Critère : recouvrement compris entre **80 et 120 %** (matrice complexe, analyse de traces).
  - **Fidélité** : répétabilité sur n = 6 le même jour, CV ≤ 15 % (≤ 20 % à la LQ) ; fidélité intermédiaire sur 2 jours × 2 opérateurs, CV ≤ 15 %.
  - **LQ** : calculée par 10 σ/pente, puis **impérativement vérifiée expérimentalement** par l'analyse d'échantillons dopés à cette concentration, avec démonstration de la justesse et de la fidélité.

**EF sanctionnés** : citer moins de six critères (−0,25) ; donner des critères d'acceptation de dosage (98–102 %) au lieu de critères d'analyse de traces (−0,25) ; oublier que la LQ doit être vérifiée et non seulement calculée (−0,25).

---

### Sujet A2 — Corrigé : purification d'une protéine His-Tag

#### Question 1 (2,5 pts) — Principe de l'IMAC Ni-NTA

**Réponse attendue** *(2,5 pts)* :

- **(0,5 pt)** **Support** : bille poreuse d'agarose réticulée (ou de sépharose), de 45 à 165 µm, chimiquement inerte et fortement hydrophile, ce qui limite les adsorptions non spécifiques.
- **(0,5 pt)** **Bras espaceur et chélatant** : un bras espaceur relie la matrice au chélatant et éloigne le site de fixation de la surface de la bille, pour limiter l'encombrement stérique. Le chélatant est l'acide nitrilotriacétique (**NTA**), **tétradentate**, ou l'acide iminodiacétique (IDA), tridentate.
- **(0,75 pt)** **Coordination du métal** : le nickel divalent Ni²⁺ possède **six positions de coordination** dans une géométrie octaédrique. Le NTA en occupe **quatre**, laissant **deux positions libres** (occupées par des molécules d'eau en l'absence de protéine). L'IDA n'en occupant que trois, il laisse trois positions libres : il fixe plus fort mais bien moins sélectivement, et relargue davantage de métal.
- **(0,75 pt)** **Interaction avec l'étiquette** : les noyaux **imidazole** des résidus histidine de l'étiquette poly-histidine se coordinent aux positions libres du nickel par leur azote non protoné. La fixation nécessite un pH voisin de 8,0 (l'imidazole a un pKa de 6,0 : à pH acide il est protoné et ne coordine plus). Deux histidines adjacentes suffisent en principe, mais six à dix résidus assurent une avidité suffisante pour une capture quantitative.

**EF sanctionnés** : ne pas mentionner le nombre de positions de coordination (−0,5) ; dire que l'histidine se lie par covalence (−0,5) ; confondre NTA et EDTA (−0,5) ; omettre le rôle du pH (−0,25).

#### Question 2 (2,5 pts) — Tampon de fixation et incompatibilités

**Réponse attendue** *(2,5 pts)* :

- **(1 pt)** **Composition du tampon de fixation** et justification de chaque constituant :
  - **Phosphate de sodium 50 mM, pH 8,0** : maintient le pH au-dessus du pKa de l'imidazole (6,0), garantissant que les histidines sont déprotonées et coordinantes. Le Tris est également utilisable mais son pH varie fortement avec la température.
  - **NaCl 300 mM** : force ionique élevée qui **supprime les interactions électrostatiques non spécifiques** entre les protéines contaminantes et la matrice ou le chélatant chargé. C'est un constituant essentiel de la pureté.
  - **Imidazole 10 mM** : compétiteur à faible concentration qui **bloque les histidines isolées de surface** des protéines contaminantes, sans déplacer l'étiquette poly-histidine qui se fixe par avidité multipoint. Améliore considérablement la pureté de l'éluat.
  - **Glycérol 5 à 10 %** (facultatif) : stabilise la protéine et limite l'agrégation.
- **(1,5 pt)** **Trois incompatibilités majeures** (0,5 chacune, mécanisme exigé) :
  - **EDTA et EGTA** : chélatants hexadentates dont la constante de complexation du nickel (log K ≈ **18,6**) est très supérieure à celle du NTA immobilisé (log K ≈ **11,5**). Ils **arrachent quantitativement le Ni²⁺** de la résine, qui se décolore et perd toute capacité ; la protéine passe intégralement dans le flow-through. Solution : cocktails d'inhibiteurs de protéases **EDTA-free**.
  - **DTT et β-mercaptoéthanol au-delà de 1 mM** : les thiols **réduisent le Ni²⁺ en nickel métallique** et forment des complexes soufrés qui noircissent la résine. Solution : remplacer par le **TCEP**, compatible jusqu'à 5 mM.
  - **Agents complexants du métal en forte concentration** : citrate, glycine, ammoniaque, qui entrent en compétition avec le NTA. Également : détergents ioniques forts (SDS) qui dénaturent, et concentrations élevées de nickel libre.

**EF sanctionnés** : donner la composition sans justifier les constituants (−0,5) ; oublier l'imidazole 10 mM ou son rôle (−0,5) ; citer les incompatibilités sans le mécanisme chimique (−0,25 chacune) ; confondre l'effet de l'EDTA et celui du DTT (−0,5).

#### Question 3 (2 pts) — Enchaînement capture / intermédiaire / polissage

**Réponse attendue** *(2 pts)* :

- **(0,75 pt)** **Étape 1 — CAPTURE : IMAC Ni-NTA.** Objectif : concentrer la cible et éliminer le gros de la matrice en une seule étape. C'est ici que se réalise l'essentiel du facteur de purification (typiquement 15 à 25). Critères : capacité élevée, robustesse, tolérance à un extrait brut. Élution par gradient d'imidazole par paliers (100, 250, 500 mM), suivie d'un dessalage immédiat.
- **(0,5 pt)** **Étape 2 — PURIFICATION INTERMÉDIAIRE : chromatographie échangeuse d'ions.** Objectif : éliminer les contaminants restants dont les propriétés diffèrent de la cible par la charge — notamment les protéines d'*E. coli* riches en histidines co-purifiées à l'IMAC (SlyD, ArnA) et les acides nucléiques. Le choix Q ou SP dépend du pI de la protéine relativement au pH du tampon. Capacité élevée (50 à 150 mg·mL⁻¹).
- **(0,5 pt)** **Étape 3 — POLISSAGE : chromatographie d'exclusion stérique.** Objectif : éliminer les agrégats et les formes multimériques, homogénéiser la préparation et **échanger le tampon** vers celui de la formulation finale. Faible capacité (volume injecté ≤ 2 % du volume de colonne), donc toujours placée en dernier, sur un volume déjà réduit.
- **(0,25 pt)** **Logique générale** : la capacité requise décroît et la résolution requise croît d'une étape à l'autre. On ne place jamais une SEC en tête de chaîne, car son faible débit volumique la rendrait inexploitable sur un lysat brut. Option complémentaire : clivage de l'étiquette par une protéase (TEV, thrombine, Ulp1) suivi d'une **IMAC soustractive**, qui retient l'étiquette libre et la protéase étiquetée, laissant passer la protéine native.

**EF sanctionnés** : placer la SEC en première étape (−0,75) ; ne pas justifier le rôle de chaque étape (−0,25 chacune) ; oublier la fonction d'échange de tampon de la SEC (−0,25).

#### Question 4 (2 pts) — Contrôle par exclusion stérique

**Réponse attendue** *(2 pts)* :

- **(0,5 pt)** **Volumes à déterminer** : **V₀**, volume interstitiel, mesuré par injection de Blue Dextran 2000 ; **V_t**, volume total, mesuré à l'acétone ou à l'azoture de sodium. On en déduit **K_av = (Ve − V₀)/(V_t − V₀)**, qui doit être compris entre 0 et 1 pour que la lecture soit exploitable.
- **(0,5 pt)** **Calibration** : injection d'au moins cinq standards globulaires (thyroglobuline 669, ferritine 440, aldolase 158, BSA 66, ovalbumine 44, anhydrase carbonique 29 kDa), par groupes de deux ou trois masses bien séparées. Tracé de **log M = a − b·Ve**, avec R² ≥ 0,99. Le tampon doit contenir 150 à 300 mM de NaCl pour masquer les interactions électrostatiques résiduelles.
- **(0,5 pt)** **Mesure et calcul** : injection de l'échantillon (volume ≤ 2 % du volume de colonne, concentration ≤ 5 mg·mL⁻¹, filtré 0,22 µm). Lecture de la masse apparente sur la droite, intégration de toutes les aires, et calcul des pourcentages :
  **% monomère = 100 × A_monomère / ΣA** et **% HMWS = 100 × ΣA_agrégats / ΣA**.
- **(0,5 pt)** **Spécification et conclusion** : pour une étude structurale, on exige monomère ≥ 95 % et **agrégats ≤ 5 %**. Un pic éluant **avant** le monomère correspond à une espèce de masse supérieure : dimère, trimère ou agrégat de plus haut ordre. Si la spécification n'est pas atteinte, il faut refaire un polissage par SEC préparative et rechercher la cause de l'agrégation (agitation, interface air-liquide, cycles de congélation-décongélation, concentration excessive).

**EF sanctionnés** : oublier V₀ ou V_t (−0,5) ; injecter un volume supérieur à 2 % (−0,25) ; ne pas donner la spécification chiffrée (−0,25) ; affirmer que les agrégats sortent après le monomère (−0,5, contresens).

#### Question 5 (1 pt) — Masse relative et masse absolue

**Réponse attendue** *(1 pt)* :

- **(0,5 pt)** **Pourquoi la masse est relative** : la SEC ne mesure pas une masse mais un **volume hydrodynamique**. La conversion en masse molaire s'opère uniquement par l'intermédiaire d'une droite d'étalonnage établie avec des standards, ce qui suppose implicitement que l'échantillon présente **la même relation masse / volume hydrodynamique** que ces standards, donc la même forme et la même densité de solvatation. Exemple : le fibrinogène, de masse réelle 340 kDa mais de forme très allongée, présente un volume hydrodynamique équivalent à celui d'une globulaire de 700 à 800 kDa ; sa masse apparente est donc surestimée d'un facteur 2 à 2,5. Même phénomène pour une protéine fortement glycosylée ou intrinsèquement désordonnée.
- **(0,5 pt)** **Méthode donnant une masse absolue** : la **SEC-MALS**, qui couple la colonne à un détecteur de diffusion de lumière multi-angles et à un réfractomètre différentiel. La théorie de Zimm relie directement l'intensité diffusée à la masse molaire et à la concentration, **sans aucune hypothèse de forme ni recours à un étalonnage**. Elle fournit en outre le rayon de giration, donc une information de conformation.
  *Autres réponses acceptées* : ultracentrifugation analytique (AUC), spectrométrie de masse native, diffusion des neutrons ou des rayons X aux petits angles.

**EF sanctionnés** : ne pas expliquer le mécanisme (volume hydrodynamique) (−0,5) ; ne citer aucune méthode absolue (−0,5) ; citer la SDS-PAGE comme méthode absolue (−0,5, elle est également relative et dénaturante).

---

## PARTIE B — Calcul (6 points)

### Sujet B1 — Corrigé : bilan de purification

#### Question 1 (2,5 pts) — Tableau de bilan

- **(0,5 pt)** Formules : protéines totales = V × [protéines] ; activité totale = V × activité volumique ; **AS = activité totale / protéines totales** ; **FP = AS_étape / AS_lysat** ; **rendement = 100 × activité totale_étape / activité totale_lysat**.

- **(2 pts)** Tableau complet *(0,5 pt par ligne calculée, 0,5 pt pour la ligne lysat)* :

| Étape | V (mL) | Protéines (mg) | Activité (U) | AS (U·mg⁻¹) | FP | Rendement (%) |
|---|---|---|---|---|---|---|
| Lysat clarifié | 35,0 | 35,0 × 3,10 = **108,5** | 35,0 × 58,0 = **2 030** | 2 030/108,5 = **18,7** | **1,00** | **100** |
| Éluat IMAC | 7,0 | 7,0 × 0,65 = **4,55** | 7,0 × 246 = **1 722** | 1 722/4,55 = **378** | 378/18,7 = **20,2** | 100 × 1 722/2 030 = **84,8** |
| Pool SEC | 3,0 | 3,0 × 1,05 = **3,15** | 3,0 × 495 = **1 485** | 1 485/3,15 = **471** | 471/18,7 = **25,2** | 100 × 1 485/2 030 = **73,2** |

**EF sanctionnés** : calculer l'activité spécifique à partir des concentrations sans passer par les totaux (résultat identique mais raisonnement à vérifier ; tolérer si cohérent) ; calculer le rendement sur les protéines au lieu de l'activité (−0,5, erreur conceptuelle) ; rendement non cumulé mais étape par étape sans le préciser (−0,25) ; oublier les unités (−0,25).

#### Question 2 (1 pt) — Commentaire des deux étapes

**Réponse attendue** *(1 pt)* :

- **(0,5 pt)** **L'IMAC est l'étape déterminante** : elle porte à elle seule le facteur de purification de 1,0 à **20,2**, en éliminant 95,8 % des protéines totales (de 108,5 à 4,55 mg), tout en conservant **84,8 %** de l'activité. C'est un résultat très satisfaisant et typique d'une purification par étiquette d'affinité bien conduite.
- **(0,5 pt)** **La SEC apporte un gain de purification modeste** : le facteur ne progresse que de 20,2 à 25,2, soit un facteur 1,25. Mais son rôle n'est pas principalement purificateur : elle **élimine les agrégats**, homogénéise la préparation et **échange le tampon** en éliminant l'imidazole résiduel, qui absorbe fortement à 280 nm et déstabilise de nombreuses protéines. La perte de rendement associée (84,8 % → 73,2 %, soit 11,6 points) est modérée et acceptable au regard de ces bénéfices.

**EF sanctionnés** : conclure que la SEC est inutile parce qu'elle purifie peu (−0,5, elle remplit d'autres fonctions) ; ne pas chiffrer les commentaires (−0,25).

#### Question 3 (1 pt) — Pureté atteinte

- **(0,5 pt)** Pureté = AS_obtenue / AS_enzyme pure = 471 / 560 = **0,842**, soit **84,2 %**.
- **(0,5 pt)** **Conclusion** : l'objectif de 95 % **n'est pas atteint**. La préparation contient encore environ 16 % de protéines contaminantes, ou de protéine cible partiellement inactivée (mauvais repliement, oxydation, protéolyse partielle). Une étape supplémentaire est nécessaire — voir question 4.

**EF sanctionnés** : inverser le rapport (560/471) (−0,5) ; ne pas conclure par rapport à l'objectif (−0,25) ; ne pas envisager l'hypothèse d'une inactivation partielle (−0,25).

#### Question 4 (1,5 pt) — Contaminant à 70 kDa

**Réponse attendue** *(1,5 pt — 0,5 par hypothèse, 0,5 pour l'étape)* :

- **(0,5 pt)** **Hypothèse 1 — un chaperon bactérien, très probablement DnaK/Hsp70 (70 kDa)**. C'est le contaminant le plus classique des purifications de protéines recombinantes : le chaperon se lie aux protéines mal repliées ou partiellement dépliées et co-purifie avec elles. La masse de 70 kDa correspond exactement.
- **(0,5 pt)** **Hypothèse 2 — une protéine d'*E. coli* naturellement riche en histidines, co-purifiée à l'IMAC** (ArnA à 74 kDa, par exemple), ou un **dimère covalent partiel** de la protéine cible formé par un pont disulfure intermoléculaire (48 kDa × 2 = 96 kDa, ce qui correspond mal ; hypothèse moins probable mais recevable si l'étudiant l'argumente), ou encore une forme de la cible portant une modification.
- **(0,5 pt)** **Étape supplémentaire proposée** — plusieurs réponses acceptées :
  - **Identifier d'abord** la bande par spectrométrie de masse après digestion trypsique in-gel : on ne traite pas un contaminant que l'on n'a pas identifié.
  - Si c'est DnaK : **lavage de la colonne IMAC avec ATP 5 mM et MgCl₂ 10 mM**, qui provoque la libération du substrat par le chaperon — solution simple et très efficace.
  - Insérer une **chromatographie échangeuse d'ions** entre l'IMAC et la SEC (purification intermédiaire du triptyque), en choisissant Q ou SP selon le pI.
  - Réaliser une **IMAC soustractive** après clivage de l'étiquette.

**EF sanctionnés** : proposer une seule hypothèse (−0,5) ; proposer de refaire simplement la même IMAC (−0,5, sans effet sur un contaminant qui se fixe au nickel) ; ne pas proposer d'identifier le contaminant (−0,25).

---

### Sujet B2 — Corrigé : SEC et LC-MS/MS

#### Question 1 (1 pt) — Coefficients K_av

- **(0,25 pt)** Formule : K_av = (Ve − V₀)/(V_t − V₀), avec V_t − V₀ = 21,50 − 7,50 = 14,00 mL.
- **(0,25 pt)** Pic principal : K_av = (13,90 − 7,50)/14,00 = 6,40/14,00 = **0,457**
- **(0,25 pt)** Pic précoce : K_av = (11,20 − 7,50)/14,00 = 3,70/14,00 = **0,264**
- **(0,25 pt)** **Conclusion** : les deux valeurs sont comprises entre 0 et 1, donc les deux espèces se situent dans le **domaine de fractionnement** de la colonne. Les lectures sont exploitables — il ne s'agit ni d'une exclusion totale (K_av = 0), ni d'une perméation totale (K_av = 1), ni d'une interaction non stérique parasite (K_av > 1).

**EF sanctionnés** : utiliser V₀ au dénominateur (−0,5) ; ne pas conclure sur la validité (−0,25).

#### Question 2 (1,5 pt) — Masses molaires apparentes

- **(0,5 pt)** Pente locale du segment aldolase–BSA :
  log(158) = 2,1987 ; log(66) = 1,8195.
  b = (1,8195 − 2,1987)/(14,60 − 12,80) = (−0,3792)/1,80 = **−0,2107 mL⁻¹**
- **(0,5 pt)** **Pic principal** (Ve = 13,90 mL) :
  log M = 2,1987 − 0,2107 × (13,90 − 12,80) = 2,1987 − 0,2318 = 1,9669
  **M = 10^1,9669 = 92,7 kDa ≈ 93 kDa**
- **(0,5 pt)** **Pic précoce** (Ve = 11,20 mL) :
  log M = 2,1987 − 0,2107 × (11,20 − 12,80) = 2,1987 + 0,3371 = 2,5358
  **M = 10^2,5358 = 343 kDa**
  **Remarque à valoriser** : Ve = 11,20 mL se situe **en dehors** du segment défini par les deux standards (12,80 à 14,60 mL). Il s'agit donc d'une **extrapolation**, ce qui affaiblit la fiabilité de cette seconde valeur. Il faudrait injecter des standards plus lourds (ferritine 440 kDa, thyroglobuline 669 kDa) pour encadrer ce pic. L'étudiant qui signale ce point obtient le maximum.
  Le rapport 343/93 ≈ 3,7 suggère un **oligomère de haut ordre** (trimère ou tétramère) ou un agrégat de conformation étendue.

**EF sanctionnés** : erreur de signe sur la pente (−0,5) ; ne pas signaler l'extrapolation du second pic (−0,25) ; oublier l'unité kDa (−0,25).

#### Question 3 (0,5 pt) — Conformité

- **(0,5 pt)** Le pic précoce représente **6,9 %** de l'aire totale, valeur **supérieure à la spécification de 5 %** d'espèces de haut poids moléculaire. Le lot est donc **NON CONFORME** et ne peut être libéré. Conduite à tenir : repurification par SEC préparative, ou écartement du lot, et investigation de la cause de l'agrégation.

**EF sanctionnés** : conclure à la conformité (−0,5).

#### Question 4 (1 pt) — Droite d'étalonnage

- **(0,25 pt)** Méthode des moindres carrés sur le rapport des aires R en fonction de C.
- **(0,5 pt)** **Pente a = 0,020711 mL·ng⁻¹** ; **ordonnée b = −7,1 × 10⁻⁷ ≈ 0**.
  Équation : **R = 0,02071 × C**, avec **R² > 0,9999**.
- **(0,25 pt)** **Commentaire** : l'ordonnée à l'origine est totalement négligeable (elle représente 0,007 % de la réponse du premier point). La droite passe par l'origine, ce qui est le comportement attendu d'un étalonnage interne bien conduit : en l'absence d'analyte, le rapport des aires est nul.

**EF sanctionnés** : régression sur deux points (−0,25) ; ne pas commenter l'ordonnée (−0,25).

#### Question 5 (1 pt) — LD et LQ

- **(0,25 pt)** Formules : LD = 3,3 σ/a et LQ = 10 σ/a.
- **(0,375 pt)** LD = 3,3 × 0,00042 / 0,020711 = 0,001386/0,020711 = **0,067 ng·mL⁻¹**
- **(0,375 pt)** LQ = 10 × 0,00042 / 0,020711 = 0,0042/0,020711 = **0,203 ng·mL⁻¹**
- *Valorisation* : le premier point de gamme (0,5 ng·mL⁻¹) se situe à 2,5 fois la LQ calculée : la gamme est correctement dimensionnée. En bioanalyse, la LLOQ est conventionnellement fixée au premier point de gamme, sous réserve d'y démontrer une justesse de 80–120 % et un CV ≤ 20 %.

**EF sanctionnés** : intervertir les coefficients 3,3 et 10 (−0,5) ; oublier les unités (−0,25).

#### Question 6 (1 pt) — Concentration et validation de l'identification

- **(0,375 pt)** C = (R − b)/a = (0,3210 − 0)/0,020711 = **15,50 ng·mL⁻¹**.
  La valeur se situe dans la gamme (entre 10,0 et 25,0 ng·mL⁻¹) : l'interpolation est licite.
- **(0,375 pt)** **Rapport des transitions** : écart relatif = 100 × (0,355 − 0,412)/0,412 = −57/412 = **−13,8 %**.
- **(0,25 pt)** **Conclusion** : la tolérance réglementaire est de ± 20 à 30 % selon le référentiel (décision 2002/657/CE, règlement (UE) 2021/808). Avec un écart de **−13,8 %**, le critère est **respecté : l'identification est VALIDÉE**.
  **Réserve à formuler** : l'écart est significatif et mérite d'être surveillé. Un écart croissant au fil d'une série peut signaler une coélution interférente naissante, un vieillissement de la source ESI ou une dérive de l'énergie de collision. Il convient de vérifier le chromatogramme et de contrôler le rapport sur les échantillons de contrôle qualité de la série.

**EF sanctionnés** : conclure à la non-validation (−0,375) ; ne pas calculer l'écart relatif mais seulement la différence absolue (−0,25) ; ne pas vérifier que la concentration est dans la gamme (−0,25).

---

## PARTIE C — QCM (4 points)

*Barème : +0,25 par bonne réponse · −0,0625 par mauvaise réponse · 0 en l'absence de réponse · plancher 0.*

| N° | Réponse | Justification |
|---|---|---|
| 1 | **la sélectivité α** | Le terme (α−1)/α est très sensible près de α = 1 : passer de 1,02 à 1,10 multiplie Rs par 4,6, gratuitement. Rs ne varie qu'en √N. |
| 2 | **inverse de celui de la phase inverse** | En HILIC, la phase stationnaire est polaire et une couche d'eau s'y adsorbe : plus le soluté est polaire, plus il y est retenu. |
| 3 | **une résine échangeuse d'anions (Q, DEAE)** | pH 8,0 > pI 5,4 : la protéine porte une charge nette négative et se fixe sur un échangeur d'anions. |
| 4 | **(Ve − V₀)/(Vt − V₀)** | K_av normalise le volume d'élution entre exclusion totale (0) et perméation totale (1). |
| 5 | **une interaction non stérique parasite** | Le soluté est retenu au-delà du volume total par une interaction électrostatique ou hydrophobe. Remède : NaCl 150–300 mM ou 5–10 % d'isopropanol. |
| 6 | **l'arrachement du nickel et la perte totale de capacité** | log K(Ni-EDTA) = 18,6 contre log K(Ni-NTA) = 11,5 : l'EDTA décape la colonne. |
| 7 | **bloquer les histidines de surface des contaminants** | 10 mM ne déplace pas l'étiquette poly-histidine, qui se fixe par avidité multipoint, mais élimine les fixations non spécifiques. |
| 8 | **la protéine G** | La protéine A ne reconnaît pas les IgG3 humaines ; la protéine G reconnaît toutes les sous-classes, y compris les IgG murines. |
| 9 | **l'analyse de traces, en dessous de 1 mg·L⁻¹** | La vanne de split reste fermée : la quasi-totalité de l'échantillon entre en colonne. Exige un effet de solvant. |
| 10 | **remplacer les hydrogènes labiles par des groupements triméthylsilyle** | Le BSTFA masque les fonctions –OH, –COOH, –NH, rendant l'analyte volatil et thermostable. Milieu strictement anhydre. |
| 11 | **d'être transférable entre laboratoires** | L'indice normalise la rétention par rapport à une série de n-alcanes. Avec le spectre NIST, il constitue le double critère d'identification. |
| 12 | **l'ESI produit des ions multichargés** | Une protéine de 50 000 Da sous la charge +50 apparaît à m/z 1 000, ce qui la rend accessible à un analyseur de gamme limitée. |
| 13 | **Q1 fixé sur le précurseur, q2 fragmente, Q3 fixé sur un ion fils** | Le double filtrage rend très improbable qu'un interférent satisfasse les deux conditions : le bruit s'effondre. |
| 14 | **deux transitions, une quantifiante et une qualifiante** | Le rapport de leurs aires doit rester dans ± 20–30 % de celui de l'étalon : c'est le critère d'identification réglementaire. |
| 15 | **10 σ/pente** | La LD vaut 3,3 σ/pente. L'ICH exige en outre que la LQ soit vérifiée expérimentalement, et non seulement calculée. |
| 16 | **un étalon interne marqué isotopiquement ajouté dès la première étape** | Seul un analogue marqué coélue exactement et subit donc rigoureusement la même suppression d'ionisation. |

---

## Grille de report des notes

| Partie | Points obtenus | Barème |
|---|---|---|
| A — Synthèse (A1 ou A2) | ____ / 10 | 10 |
| B — Calcul (B1 ou B2) | ____ / 6 | 6 |
| C — QCM | ____ / 4 | 4 |
| **Total** | **____ / 20** | **20** |

**Note finale du module** = 0,20 × CC1 + 0,30 × TP + 0,50 × Examen final.

---

## Erreurs les plus fréquemment observées — synthèse pour la séance de correction

1. **Étalon interne ajouté juste avant injection** au lieu de l'être dès la première étape de préparation : erreur conceptuelle grave, puisque l'étalon ne compense alors plus les pertes d'extraction.
2. **Rendement de purification calculé sur les protéines totales** au lieu de l'activité : le rendement mesure la conservation de la molécule d'intérêt active, pas celle de la masse protéique totale.
3. **SEC placée en tête de chaîne de purification** : son faible débit volumique et sa contrainte de volume injecté (≤ 2 %) la rendent inexploitable sur un lysat brut. Elle est toujours l'étape de polissage.
4. **Ordre d'élution en SEC inversé** : les grosses molécules sortent en premier, étant exclues des pores.
5. **Extrapolation non signalée** hors du segment d'étalonnage : toute lecture hors gamme doit être identifiée comme telle et corrigée par l'ajout de standards encadrants.
6. **Confusion entre les coefficients 3,3 (LD) et 10 (LQ)**, et LQ calculée mais jamais vérifiée expérimentalement.
7. **Absence de conclusion critique** : un résultat numérique non interprété (conforme ? exploitable ? conduite à tenir ?) ne vaut que la moitié des points de la question.
