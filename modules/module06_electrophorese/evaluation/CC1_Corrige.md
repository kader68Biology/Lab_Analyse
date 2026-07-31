# Module 6 — Techniques d'électrophorèse

## Contrôle continu n° 1 — **Corrigé-barème détaillé**

**L3 Techniques de laboratoire en Biochimie-Génétique** · Semestre 5 · UEF 3.1
**Durée : 1 h 30** · Total 20 points

> *Ce document est destiné au correcteur. Il précise, pour chaque question, la réponse attendue, la répartition des points et les **erreurs fréquentes (EF)** à sanctionner. Les pénalités indiquées ne peuvent pas conduire à une note négative sur une question.*

---

## PARTIE A — Synthèse (8 points)

### Sujet A1 — Corrigé

#### Question 1 (2 pts) — Bilan des forces et vitesse de migration

**Réponse attendue** *(2 pts)* :

- **(0,5 pt)** **Force motrice** — force électrique ou force de Coulomb : **F_élec = q·E**, en newtons (N), avec q en coulombs (C) et E en volts par mètre (V·m⁻¹). Elle est dirigée selon le champ pour une charge positive, en sens inverse pour une charge négative.
- **(0,5 pt)** **Force résistante** — force de friction visqueuse obéissant à la loi de Stokes pour une sphère en régime laminaire : **F_frot = f·v = 6π·η·r·v**, en newtons, avec η en Pa·s et r en mètres. Elle croît proportionnellement à la vitesse.
- **(0,5 pt)** **Équilibre** : le régime permanent est atteint en moins d'une microseconde, de sorte que la particule migre à vitesse constante pendant toute l'expérience. On écrit alors **q·E = 6πηr·v**.
- **(0,5 pt)** **Résultat** : **v = q·E / (6πηr)**, en m·s⁻¹. La vitesse croît avec la charge et le champ, décroît avec la taille et la viscosité.

**EF sanctionnés** : omettre le facteur 6π (−0,5) ; écrire F_frot = ηrv sans le coefficient (−0,25) ; ne pas mentionner que l'équilibre est atteint quasi instantanément (−0,25) ; oublier les unités (−0,25 par force).

#### Question 2 (1,5 pt) — Définition et intérêt de la mobilité

**Réponse attendue** *(1,5 pt)* :

- **(0,5 pt)** **μ = v/E = q/(6πηr) = q/f**, en **m²·V⁻¹·s⁻¹** (la littérature emploie fréquemment le cm²·V⁻¹·s⁻¹, avec 1 m²·V⁻¹·s⁻¹ = 10⁴ cm²·V⁻¹·s⁻¹).
- **(0,5 pt)** **Justification** : la vitesse v dépend du champ appliqué, donc des réglages expérimentaux (tension, longueur de la cuve) ; elle ne caractérise pas l'espèce. La mobilité, en revanche, est une **grandeur intrinsèque** de l'espèce dans un milieu donné, à température et pH fixés, et **indépendante de la tension et de la longueur du support**. C'est donc la grandeur de **transfert de méthode** d'un appareil à un autre.
- **(0,5 pt)** **Analogie chromatographique** : le **facteur de rétention k'**, lui aussi indépendant du débit et de la longueur de la colonne, joue exactement ce rôle au module 5. *(Accepter également : en pratique, on mesure le rapport frontal Rf, analogue au Rf de la CCM.)*

**EF sanctionnés** : donner une unité fausse, notamment m·s⁻¹ ou V·m⁻¹ (−0,5) ; ne pas justifier l'indépendance vis-à-vis du champ (−0,5) ; citer le temps de rétention tR au lieu de k' (−0,25, car tR dépend du débit).

#### Question 3 (2,5 pts) — Impossibilité de séparer l'ADN en solution libre

**Réponse attendue** *(2,5 pts)* :

- **(1 pt)** **Invariance du rapport charge/masse** : le squelette phosphodiester porte exactement **un groupement phosphate par nucléotide**, dont le premier pKa vaut environ 1 ; à pH 8,3, tous sont déprotonés et portent **une charge élémentaire négative**. La masse moyenne d'un nucléotide dans un duplex vaut **≈ 330 g·mol⁻¹**, soit **660 g·mol⁻¹ par paire de bases pour deux charges**. Un fragment de N paires de bases porte donc q = 2N·e et présente M = 660·N g·mol⁻¹ : le rapport **q/M = 2e/660 est une constante indépendante de N**.
- **(0,75 pt)** **Conséquence sur la mobilité** : puisque μ = q/f et que le coefficient de friction croît lui aussi avec la taille, l'écrantage électrostatique par les contre-ions condensés (condensation de Manning) compense l'augmentation de friction. La mesure confirme **μ ≈ 3,0 × 10⁻⁸ m²·V⁻¹·s⁻¹ pour tous les fragments au-delà d'environ 400 pb**.
- **(0,75 pt)** **Conclusion** : en solution libre, un fragment de 100 pb et un fragment de 10 000 pb migrent **à la même vitesse** et ne se séparent jamais. C'est le **tamisage par le gel**, et lui seul, qui introduit la dépendance à la taille. Formulation attendue : *en solution libre l'ADN ne se sépare pas, c'est le gel qui sépare*.

**EF sanctionnés** : absence totale de valeurs numériques (−0,75) ; affirmer que l'ADN est neutre (−1) ; confondre charge par nucléotide et charge par paire de bases sans conséquence sur le raisonnement (−0,25) ; conclure que l'ADN ne migre pas du tout (−0,75 — il migre, mais tous les fragments à la même vitesse).

#### Question 4 (2 pts) — Les trois régimes de migration

**Réponse attendue** *(2 pts — 0,5 pt par régime, 0,5 pt pour la conclusion)* :

- **(0,5 pt)** **Régime d'Ogston** (molécule ≪ pore) : la molécule reste en pelote et se faufile dans les pores accessibles. Le retard suit la **relation de Ferguson : log μ = log μ₀ − K_R·T**, où K_R croît comme le carré du rayon.
- **(0,5 pt)** **Régime de reptation** (molécule > pore) : la molécule se déforme en serpent et progresse dans un tube virtuel en s'engageant par une extrémité. La mobilité devient **inversement proportionnelle à la longueur : μ ∝ 1/N**. C'est ce régime qui produit la relation log M = a − b·d exploitée en pratique.
- **(0,5 pt)** **Régime de reptation orientée avec étirement** (molécule ≫ pore, champ élevé) : la molécule s'aligne complètement sur le champ et se comporte comme une aiguille ; **la mobilité redevient indépendante de la longueur**.
- **(0,5 pt)** **Conclusion** : au-delà de 20 à 50 kb, toutes les molécules migrent à la même vitesse et forment une **bande unique de compression** : la séparation cesse. C'est cette saturation qui a rendu nécessaire l'invention de la **PFGE**, qui restaure la séparation en alternant la direction du champ.

**EF sanctionnés** : inverser Ogston et reptation (−0,5) ; ne pas citer la relation de Ferguson (−0,25) ; oublier de mentionner la PFGE comme solution (−0,25) ; affirmer que les grandes molécules « ne migrent plus » au lieu de « migrent toutes à la même vitesse » (−0,25).

---

### Sujet A2 — Corrigé

#### Question 1 (2,5 pts) — Les trois effets du SDS

**Réponse attendue** *(2,5 pts)* :

- **(0,5 pt)** **Dénaturation** : les chaînes hydrocarbonées du détergent s'insèrent dans le cœur hydrophobe et détruisent les structures **tertiaire et quaternaire**. Combiné au chauffage à 95 °C et à un réducteur des ponts disulfure (2-mercaptoéthanol ou DTT), le SDS déplie complètement la chaîne polypeptidique.
- **(0,75 pt)** **Charge proportionnelle à la masse** : le SDS se fixe dans un rapport constant de **1,4 g de SDS par gramme de protéine**, soit approximativement **une molécule de SDS pour deux résidus d'acides aminés**. La charge intrinsèque de la protéine devient **négligeable** devant celle apportée par le détergent.
- **(0,5 pt)** **Conformation commune** : le complexe adopte une forme de **bâtonnet allongé** dont la longueur est proportionnelle au nombre de résidus ; le coefficient de friction devient lui aussi une fonction simple de la masse.
- **(0,75 pt)** **Conséquence** : toutes les protéines acquièrent le **même rapport charge/masse**, donc la même mobilité en solution libre. Comme pour l'ADN, **seul le tamisage sépare** — et il sépare selon la **masse molaire**, indépendamment de la charge et de la forme natives. D'où la relation **log₁₀(M) = a − b·Rf**, valable pour 0,15 < Rf < 0,85.

**EF sanctionnés** : donner un rapport de fixation faux ou absent (−0,5) ; ne pas conclure sur l'uniformisation du rapport charge/masse (−0,75) ; confondre le rôle du SDS et celui du réducteur (−0,25) ; affirmer que le SDS sépare (−0,5 : c'est le gel qui sépare).

#### Question 2 (2 pts) — Les trois discontinuités

**Réponse attendue** *(2 pts)* :

- **(0,75 pt)** Le système est discontinu à trois titres : **discontinuité de porosité** (4–5 %T puis 8–15 %T), **discontinuité de pH** (6,8 puis 8,8), **discontinuité de nature ionique** (chlorure du Tris-HCl dans le gel, glycine du tampon de cuve).
- **(0,625 pt)** **Gel de concentration** : 4 à 5 %T, tampon Tris-HCl 0,125 M à **pH 6,8**, hauteur de 1 à 1,5 cm au-dessus des puits, grande taille de pore donc **aucun tamisage**, rôle = **empiler** l'échantillon.
- **(0,625 pt)** **Gel de résolution** : 8 à 15 %T (ou gradient), tampon Tris-HCl 0,375 M à **pH 8,8**, hauteur de 5 à 8 cm, petite taille de pore donc **tamisage sélectif**, rôle = **séparer** selon la masse molaire.

**EF sanctionnés** : intervertir les deux pH (−0,75, erreur grave car elle rend l'empilement inexplicable) ; ne citer que la discontinuité de porosité (−0,5) ; omettre les valeurs de %T (−0,25).

#### Question 3 (2,5 pts) — Mécanisme de l'empilement

**Réponse attendue** *(2,5 pts)* :

- **(0,75 pt)** **La glycine** possède un pKa d'amine de **9,6**. Dans le tampon de cuve à pH 8,3 elle est en partie anionique ; en pénétrant dans le gel de concentration à **pH 6,8**, très inférieur à 9,6, elle bascule en forme **zwitterionique** de charge nette quasi nulle. Sa mobilité effective s'effondre : c'est **l'ion traînant**.
- **(0,5 pt)** **Le chlorure** du Tris-HCl est totalement dissocié et de mobilité élevée à tout pH : c'est **l'ion meneur**. Les complexes SDS-protéine, de mobilité intermédiaire, sont **pris en sandwich** entre les deux.
- **(0,75 pt)** **Isotachophorèse** : la conservation du courant impose à toutes les zones de migrer à la **même vitesse**, soit **v = μ_L·E_L = μ_p·E_p = μ_T·E_T**. Comme μ_L > μ_p > μ_T, il vient nécessairement **E_L < E_p < E_T** : le champ s'auto-organise en gradient croissant vers l'arrière. Le système est **auto-correcteur** — une protéine en retard entre dans le champ intense et accélère, une protéine en avance entre dans le champ faible et ralentit.
- **(0,5 pt)** **Quantification** : un dépôt de 20 µL occupe environ 4 mm de hauteur de puits ; sans empilement la bande finale ferait au moins cette largeur. Avec empilement, les protéines entrent dans le gel de résolution sur **0,05 à 0,1 mm** et donnent des bandes de 0,3 à 0,5 mm. Le **gain est d'un facteur 10 à 20** sur la résolution, obtenu sans aucun matériel supplémentaire.

**EF sanctionnés** : ne pas citer la relation v = μ·E (−0,5) ; ne pas mentionner le pKa de la glycine (−0,5) ; intervertir ion meneur et ion traînant (−0,75) ; absence de toute quantification du gain (−0,5) ; décrire l'empilement comme un simple « ralentissement à l'interface » (−0,75).

#### Question 4 (1 pt) — Fin de l'empilement

**Réponse attendue** *(1 pt — 0,5 pt par événement)* :

- **(0,5 pt)** **Changement de pH** : à pH 8,8, proche du pKa de 9,6, une fraction notable de la glycine se **déprotone** et devient anionique ; sa mobilité augmente brutalement, elle **dépasse les protéines** et cesse de les contraindre par l'arrière. L'isotachophorèse prend fin.
- **(0,5 pt)** **Chute de la taille de pore** : le passage à 8–15 %T freine les protéines d'autant plus qu'elles sont grosses. Le **tamisage relaie l'empilement** : la séparation par la masse commence.

**EF sanctionnés** : ne citer qu'un seul des deux événements (−0,5) ; affirmer que la glycine « se protone » à pH 8,8 (−0,25, erreur de sens) ; ne pas conclure sur le relais du tamisage (−0,25).

---

## PARTIE B — Exercice de calcul (8 points)

### Sujet B1 — Corrigé

#### Question 1 (1,5 pt) — Champ électrique

**Réponse attendue** :

- **(0,5 pt)** E = U/L = 100 / 0,080 = **1 250 V·m⁻¹**
- **(0,5 pt)** Soit E = 100 / 8,0 = **12,5 V·cm⁻¹**
- **(0,5 pt)** **Commentaire** : cette valeur **dépasse** la recommandation usuelle de 5 à 10 V·cm⁻¹ pour un gel d'agarose. Un échauffement notable et un sourire des bandes sont à craindre.

**EF sanctionnés** : erreur de conversion cm/m (−0,5) ; absence de commentaire critique (−0,5) ; conclure que le réglage est conforme (−0,5).

#### Question 2 (2 pts) — Coefficient de friction et vitesse

**Réponse attendue** :

- **(0,75 pt)** f = 6π·η·r = 6 × 3,1416 × 1,002 × 10⁻³ × 2,8 × 10⁻⁹
  = 18,850 × 1,002 × 10⁻³ × 2,8 × 10⁻⁹ = **5,29 × 10⁻¹¹ kg·s⁻¹**
- **(0,25 pt)** q = 2 × 1,602 × 10⁻¹⁹ = **3,204 × 10⁻¹⁹ C**
- **(0,5 pt)** v = q·E/f = (3,204 × 10⁻¹⁹ × 1 250) / (5,29 × 10⁻¹¹) = 4,005 × 10⁻¹⁶ / 5,29 × 10⁻¹¹
  = **7,57 × 10⁻⁶ m·s⁻¹**
- **(0,5 pt)** Conversion : 7,57 × 10⁻⁶ × 100 × 3 600 = **2,73 cm·h⁻¹**

**EF sanctionnés** : oublier de convertir r en mètres (−0,75) ; oublier le facteur 2 sur la charge (−0,25) ; erreur de conversion en cm·h⁻¹ (−0,5) ; résultat sans unité (−0,5).

#### Question 3 (1,5 pt) — Mobilité

**Réponse attendue** :

- **(0,5 pt)** μ = v/E = 7,57 × 10⁻⁶ / 1 250 = **6,06 × 10⁻⁹ m²·V⁻¹·s⁻¹**
- **(0,25 pt)** Vérification directe : μ = q/f = 3,204 × 10⁻¹⁹ / 5,29 × 10⁻¹¹ = 6,06 × 10⁻⁹ m²·V⁻¹·s⁻¹ — **la mobilité ne dépend effectivement pas du champ**.
- **(0,25 pt)** Conversion : **6,06 × 10⁻⁵ cm²·V⁻¹·s⁻¹**
- **(0,5 pt)** **Comparaison** : le cours donne μ ≈ 6,0 × 10⁻⁹ m²·V⁻¹·s⁻¹ pour la sérum-albumine bovine (66 kDa, r ≈ 3,5 nm). Notre valeur est **du même ordre de grandeur**, ce qui est parfaitement cohérent pour une protéine globulaire de taille voisine.

**EF sanctionnés** : ne pas faire la vérification par q/f (−0,25) ; absence de comparaison aux ordres de grandeur du cours (−0,5) ; erreur de facteur 10⁴ dans la conversion (−0,25).

#### Question 4 (1 pt) — Distance parcourue

**Réponse attendue** :

- **(0,5 pt)** d = v × t = 7,57 × 10⁻⁶ × 90 × 60 = 7,57 × 10⁻⁶ × 5 400 = 4,09 × 10⁻² m = **4,09 cm**
- **(0,5 pt)** **Interprétation** : sur un gel de 8,0 cm de longueur utile, la protéine aurait parcouru **51 % du trajet**, soit très exactement le milieu du gel. La migration est donc **parfaitement exploitable** : on se situe dans la fenêtre optimale du tiers aux deux tiers, où la relation log M = f(Rf) est linéaire.

**EF sanctionnés** : oublier de convertir les minutes en secondes (−0,5) ; conclure sans rapporter la distance à la longueur du gel (−0,25).

#### Question 5 (1,5 pt) — Effet Joule

**Réponse attendue** :

- **(0,25 pt)** R = U/I = 100 / 0,052 = **1 923 Ω** ≈ 1,92 kΩ
- **(0,25 pt)** P = U·I = 100 × 0,052 = **5,20 W** *(vérification : R·I² = 1 923 × 0,052² = 5,20 W)*
- **(0,5 pt)** W = P·t = 5,20 × 5 400 = **28 080 J = 28,1 kJ**
- **(0,5 pt)** ΔT = W/(m·c) = 28 080 / (0,700 × 4 185) = 28 080 / 2 930 = **9,58 °C**, soit près de **10 °C**

**EF sanctionnés** : oublier de convertir les mA en A (−0,5, erreur de facteur 1000) ; oublier de convertir le volume en masse (−0,25) ; ne pas vérifier P par les deux formules (−0,25) ; résultats sans unités (−0,25).

#### Question 6 (0,5 pt) — Conduite à tenir

**Réponse attendue** :

- **(0,25 pt)** **Diagnostic** : une élévation de près de 10 °C est **critique**. La viscosité de l'eau chutant d'environ 2,5 % par degré, elle diminuerait d'environ 25 %, et les mobilités augmenteraient d'autant — mais de façon **non uniforme**, le centre du gel chauffant davantage que les bords. Un sourire des bandes marqué est certain.
- **(0,25 pt)** **Modification chiffrée** — accepter toute proposition correctement chiffrée, par exemple :
  – réduire la tension à **70 V** : P = U²/R = 70²/1 923 = **2,55 W**, soit une réduction de 51 %, et E = 8,8 V·cm⁻¹, désormais conforme ;
  – ou diluer le tampon de moitié : R double, donc P est divisée par deux à tension constante ;
  – ou migrer en chambre froide à 4 °C, ce qui n'agit pas sur P mais améliore l'évacuation.

**EF sanctionnés** : proposition non chiffrée (−0,25) ; proposer d'augmenter la tension pour raccourcir la migration (−0,25).

---

### Sujet B2 — Corrigé

#### Question 1 (1,5 pt) — Rapports frontaux

**Réponse attendue** :

- **(0,5 pt)** **Définition** : Rf = distance de migration de la bande / distance de migration du front, les deux distances étant mesurées **depuis le bord inférieur du puits**. Le repère de front est le **bleu de bromophénol** du tampon de charge. Rf est **sans dimension** et compris entre 0 et 1.
- **(1 pt)** **Calculs** (d_front = 64,0 mm) :

| Taille (pb) | 10 000 | 6 000 | 4 000 | 3 000 | 2 000 | 1 500 | 1 000 | 750 | 500 |
|---|---|---|---|---|---|---|---|---|---|
| d (mm) | 9,1 | 15,0 | 20,4 | 23,6 | 28,5 | 32,3 | 37,0 | 40,5 | 45,7 |
| **Rf** | 0,142 | 0,234 | 0,319 | 0,369 | 0,445 | 0,505 | 0,578 | 0,633 | 0,714 |
| **log₁₀(taille)** | 4,000 | 3,778 | 3,602 | 3,477 | 3,301 | 3,176 | 3,000 | 2,875 | 2,699 |

**EF sanctionnés** : mesurer les distances depuis le haut du gel (−0,5) ; attribuer une unité au Rf (−0,25) ; plus de deux erreurs de calcul (−0,5).

#### Question 2 (2 pts) — Droite d'étalonnage

**Réponse attendue** :

- **(1 pt)** **Méthode par deux points** (par exemple 4 000 pb à Rf = 0,319 et 1 000 pb à Rf = 0,578) :
  pente b = (3,000 − 3,602)/(0,578 − 0,319) = −0,602/0,259 = **−2,324**
  ordonnée a = 3,602 − (−2,324 × 0,319) = 3,602 + 0,741 = **4,343**
  soit log₁₀(taille) = 4,343 − 2,324·Rf
- **(0,5 pt)** **Régression complète sur les neuf points** : log₁₀(taille) = **4,319 − 2,276·Rf**, avec **r² = 0,9998**. Les deux méthodes concordent à environ 2 % : les deux sont acceptées.
- **(0,5 pt)** **Commentaire** : r² = 0,9998 est **excellent** (critère usuel : r² ≥ 0,99). L'ajustement valide l'exploitation quantitative. On notera que les Rf couvrent 0,142 à 0,714, soit pratiquement tout le domaine de linéarité 0,15–0,85.

**EF sanctionnés** : oublier le logarithme et régresser la taille brute (−1, erreur conceptuelle majeure) ; ne pas calculer ou commenter r² (−0,5) ; utiliser le logarithme népérien sans le signaler (−0,25, le résultat reste cohérent si la conversion est faite).

#### Question 3 (2,5 pts) — Taille des trois fragments

**Réponse attendue** *(avec la régression complète ; tolérer ±4 % avec la méthode par deux points)* :

- **(0,75 pt)** **Fragment X** : Rf = 23,5/64,0 = **0,367**
  log₁₀(M) = 4,319 − 2,276 × 0,367 = 4,319 − 0,835 = 3,484 ⟹ **M ≈ 3 050 pb, soit ≈ 3,0 kb**
- **(0,75 pt)** **Fragment Y** : Rf = 35,8/64,0 = **0,559**
  log₁₀(M) = 4,319 − 2,276 × 0,559 = 4,319 − 1,272 = 3,047 ⟹ **M ≈ 1 110 pb, soit ≈ 1,1 kb**
- **(0,75 pt)** **Fragment Z** : Rf = 49,0/64,0 = **0,766**
  log₁₀(M) = 4,319 − 2,276 × 0,766 = 4,319 − 1,743 = 2,576 ⟹ **M ≈ 377 pb, soit ≈ 0,38 kb**
- **(0,25 pt)** **Chiffres significatifs** : la méthode ayant une incertitude de l'ordre de 3 à 5 %, il faut arrondir à **deux chiffres significatifs** : 3,0 kb · 1,1 kb · 0,38 kb. Annoncer « 3 045 pb » suggérerait une précision que la méthode ne possède pas.

**EF sanctionnés** : annoncer les valeurs brutes de la calculatrice sans arrondi (−0,25) ; extrapoler hors gamme sans le signaler (−0,25) ; erreur de sens sur le signe de la pente (−0,5 par fragment).

#### Question 4 (1,5 pt) — Cohérence avec la taille annoncée

**Réponse attendue** :

- **(0,5 pt)** **Somme des trois fragments** : 3 050 + 1 110 + 377 = **4 537 pb**
- **(0,5 pt)** **Comparaison** : la valeur annoncée est de **4 550 pb**. L'écart est de 13 pb, soit **0,3 %** — parfaitement négligeable devant l'incertitude de la méthode, qui est de 3 à 5 %.
- **(0,5 pt)** **Conclusion** : la somme est **totalement compatible** avec la taille annoncée. Ce contrôle de cohérence est une **bonne pratique systématique** : il valide simultanément la droite d'étalonnage, la complétude de la digestion et l'absence de fragment non détecté. Un déficit important suggérerait un fragment sorti du gel (trop petit) ou resté dans le puits (trop grand) ; un excédent suggérerait une digestion partielle produisant des fragments surnuméraires.

**EF sanctionnés** : ne pas calculer l'écart relatif (−0,25) ; conclure à une incompatibilité sur un écart de 0,3 % (−0,5, absence de sens de l'incertitude) ; ne pas mentionner l'intérêt méthodologique du contrôle (−0,25).

#### Question 5 (0,5 pt) — Bande à 6,0 mm

**Réponse attendue** :

- **(0,25 pt)** Rf = 6,0/64,0 = 0,094 ⟹ log₁₀(M) = 4,319 − 2,276 × 0,094 = 4,105 ⟹ **M ≈ 12 700 pb**
- **(0,25 pt)** **Cette valeur n'est PAS exploitable** : Rf = 0,094 se situe **en dehors du domaine de linéarité** (0,15 < Rf < 0,85) et surtout **hors de la gamme des marqueurs** (0,142 à 0,714). Il s'agit d'une **extrapolation**, ce qui est méthodologiquement proscrit. Interprétation qualitative seulement : il s'agit vraisemblablement d'ADN non digéré ou partiellement digéré, ce qui suggère une digestion incomplète. Pour la dimensionner, il faudrait un gel moins concentré (0,7 %) et un marqueur couvrant les grandes tailles.

**EF sanctionnés** : donner la valeur sans signaler l'extrapolation (−0,25) ; ne pas proposer d'interprétation biologique (−0,125).

---

## PARTIE C — QCM commun (4 points)

**Barème** : +0,25 par bonne réponse · −0,0625 par mauvaise réponse · 0 par absence de réponse · **note plancher 0**.

| N° | Réponse | Justification |
|---|---|---|
| 1 | **v = qE/(6πηr)** | Équilibre entre la force de Coulomb qE et la friction de Stokes 6πηr·v. |
| 2 | **μ = v/E** | La mobilité est la vitesse rapportée au champ ; grandeur intrinsèque. |
| 3 | **m²·V⁻¹·s⁻¹** | Dimensionnellement : (m·s⁻¹)/(V·m⁻¹) = m²·V⁻¹·s⁻¹. |
| 4 | **négative, migre vers l'anode** | pH 8,6 > pI 5,2 : les fonctions acides sont déprotonées, la charge nette est négative. |
| 5 | **P = U·I = R·I²** | Loi de Joule combinée à la loi d'Ohm U = R·I. |
| 6 | **5 à 10 V·cm⁻¹** | Au-delà, l'effet Joule provoque le sourire des bandes et peut faire fondre le gel. |
| 7 | **gradient thermique transversal** | Le centre du gel, moins bien refroidi, a une viscosité plus faible et migre plus vite. |
| 8 | **2,0 %** | Le domaine optimal d'un gel à 2 % est 0,1 à 2 kb ; 0,3 et 0,7 % sont réservés aux grands fragments. |
| 9 | **inhibe ligases et polymérases** | Le borate complexe les diols cis et bloque les enzymes : proscrit avant un clonage. |
| 10 | **plusieurs conformères** | Superenroulé, linéaire, circulaire relâché et multimères migrent différemment. |
| 11 | **hydrolyse alcaline par le 2'-OH** | L'hydroxyle en 2' du ribose attaque la liaison phosphodiester ; l'ADN, dépourvu de ce 2'-OH, ne craint rien. |
| 12 | **grande sous-unité de la Rubisco** | 30 à 60 % des protéines solubles foliaires ; protéine la plus abondante de la biosphère. |
| 13 | **adsorber les composés phénoliques** | La PVPP les piège avant qu'ils ne soient oxydés en quinones et ne forment des adduits protéiques. |
| 14 | **1,4 g par gramme** | Soit environ une molécule de SDS pour deux résidus ; ce rapport constant uniformise la charge/masse. |
| 15 | **4 à 5 % à pH 6,8** | Grande porosité (aucun tamisage) et pH imposant la forme zwitterionique de la glycine. |
| 16 | **isotachophorèse transitoire** | Chlorure meneur, glycine traînante, protéines intermédiaires ; le champ s'auto-ajuste. |

**Correction du QCM** : la grille est fournie séparément au correcteur. Le décompte s'effectue par : *note = max(0 ; 0,25 × nombre de bonnes réponses − 0,0625 × nombre de mauvaises réponses)*.

---

## Synthèse des erreurs les plus fréquentes

*Document destiné à la séance de correction collective.*

1. **Oubli des conversions d'unités** — le rayon en nm au lieu de m, l'intensité en mA au lieu de A, le volume en mL au lieu de kg. C'est de très loin l'erreur la plus fréquente et la plus coûteuse : elle produit des résultats faux de plusieurs ordres de grandeur. Rappel : toujours convertir en unités SI **avant** d'appliquer une formule.

2. **Confusion vitesse / mobilité** — la vitesse dépend du champ, la mobilité non. Beaucoup d'étudiants annoncent une « mobilité » en m·s⁻¹.

3. **Régression sur la taille brute au lieu du logarithme** — erreur conceptuelle majeure. La relation linéaire porte sur **log₁₀(taille)**, jamais sur la taille elle-même.

4. **Extrapolation hors gamme des marqueurs** — les étudiants interpolent volontiers une bande située au-dessus du plus gros marqueur ou en dessous du plus petit. C'est méthodologiquement interdit, et il faut le signaler explicitement.

5. **Interversion des pH 6,8 et 8,8** dans le système de Laemmli — cette inversion rend le mécanisme de l'empilement inexplicable, et se voit immédiatement dans la copie.

6. **Interversion ion meneur / ion traînant** — le chlorure est le meneur (mobile), la glycine le traînant (zwitterionique à pH 6,8).

7. **Absence de commentaire critique** — de nombreuses copies donnent un résultat numérique juste sans le confronter aux ordres de grandeur du cours ni aux recommandations pratiques. Les barèmes accordent systématiquement des points à cette confrontation : ne pas la faire, c'est perdre jusqu'à un tiers de la note d'un exercice.

8. **Valeurs numériques sans unité** — sanctionnées de 0,5 point par la charte du module, rappelée en tête de sujet.

---

## Rappel de la pondération du module

```
Note finale = 0,20 × CC1 + 0,30 × comptes rendus de TP + 0,50 × Examen final
```

*Fin du corrigé-barème du contrôle continu n° 1.*
