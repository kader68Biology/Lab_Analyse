# Module 6 — Techniques d'électrophorèse

## Examen final — **Corrigé-barème détaillé**

**L3 Techniques de laboratoire en Biochimie-Génétique** · Semestre 5 · UEF 3.1
**Durée : 1 h 30** · Total 20 points

> *Ce document est destiné au correcteur. Il précise, pour chaque question, la réponse attendue, la répartition des points et les **erreurs fréquentes (EF)** à sanctionner. Les pénalités indiquées ne peuvent pas conduire à une note négative sur une question.*

---

## PARTIE A — Synthèse (10 points)

### Sujet A1 — Corrigé

#### Question 1 (2,5 pts) — Extraction protéique adaptée à la feuille de blé

**Réponse attendue** *(2,5 pts)* :

- **(0,75 pt)** **Méthode de référence : précipitation TCA-acétone.** Broyage de la feuille à l'azote liquide au mortier jusqu'à obtenir une poudre fine, sans jamais laisser décongeler ; précipitation une nuit à −20 °C dans l'acétone contenant 10 % de TCA et 0,07 % de 2-mercaptoéthanol ; centrifugation à 15 000 g et 4 °C ; lavages successifs à l'acétone froide jusqu'au blanchiment du culot ; séchage bref ; reprise en tampon urée 7 M / thiourée 2 M / CHAPS 4 % / DTT 40 mM.

- **(1,5 pt)** **Justification des additifs, additif par difficulté** *(0,3 pt par couple correctement relié)* :

| Difficulté de la matrice | Additif ou opération | Rôle |
|---|---|---|
| **Paroi cellulosique** rigide | broyage à l'azote liquide | lyse mécanique ; un broyage insuffisant est la première cause de faible rendement |
| **Vacuole acide (pH 5) riche en protéases** | TCA + travail à froid + inhibiteurs | dénature et inactive les protéases dès la première seconde |
| **Composés phénoliques** oxydés en quinones | PVPP 2 % et 2-mercaptoéthanol (ou ascorbate) | la PVPP adsorbe les phénols, le réducteur empêche leur oxydation en quinones qui forment des adduits covalents et des traînées |
| **Polysaccharides et amidon** | précipitation TCA-acétone | élimine les interférents visqueux qui empêchent un dépôt propre |
| **Insolubilité au pI et agrégation** | urée 7 M, thiourée 2 M, CHAPS 4 % | chaotropes et détergent zwitterionique maintenant les protéines solubles sans introduire de charge |

- **(0,25 pt)** **Mention de la Rubisco** : elle représente 30 à 60 % des protéines solubles foliaires et sature le gel. Signaler la possibilité d'une déplétion préalable, en notant qu'elle entraîne une perte non spécifique et doit être appliquée identiquement à toutes les conditions.

**EF sanctionnés** : proposer une simple extraction en tampon Tris sans additif (−1) ; citer les additifs sans les relier à une difficulté précise (−0,75) ; oublier totalement les composés phénoliques (−0,5) ; oublier la Rubisco (−0,25) ; proposer d'ajouter du SDS au tampon d'extraction destiné à une IEF ultérieure (−0,5, erreur rédhibitoire).

#### Question 2 (2,5 pts) — Confirmation de la masse et de l'identité

**Réponse attendue** *(2,5 pts)* :

- **(0,5 pt)** **Technique : SDS-PAGE dénaturante suivie d'un Western blot.** La SDS-PAGE seule ne donnerait qu'une présomption de masse ; c'est l'immunodétection qui apporte l'identité.
- **(0,5 pt)** **Conditions du gel** : système discontinu de **Laemmli** ; gel de résolution à **12 %T** (domaine 12–70 kDa, adapté à une cible de 34 kDa) ; gel de concentration à 4–5 %T à pH 6,8 ; tampon de migration **Tris-glycine-SDS** (Tris 25 mM, glycine 192 mM, SDS 0,1 %, pH 8,3) ; échantillon en tampon de charge de Laemmli avec réducteur, chauffé 5 min à 95 °C ; marqueur de masse préteint obligatoire.
- **(0,75 pt)** **Transfert** : sandwich monté avec la **membrane du côté anode** ; transfert semi-sec (15 à 30 min) ou en cuve (1 h à 100 V avec refroidissement) en tampon de Towbin ; membrane de nitrocellulose ou PVDF, cette dernière étant activée 30 s au méthanol pur ; contrôle systématique du transfert au **rouge Ponceau**, photographié avant décoloration.
- **(0,75 pt)** **Immunodétection** : saturation 1 h en TBS-T + lait 5 % (ou BSA si l'on cherche une forme phosphorylée) ; anticorps primaire anti-peptide dilué au 1/2 000 à 1/5 000, une nuit à 4 °C de préférence ; trois lavages de 10 min en TBS-T ; anticorps secondaire anti-lapin couplé HRP au 1/10 000, 1 h ; quatre lavages ; révélation ECL avec **série de temps d'exposition croissants**.

**EF sanctionnés** : ne pas préciser le %T ou en choisir un inadapté, par exemple 6 % pour 34 kDa (−0,5) ; oublier le marqueur de masse (−0,25) ; inverser gel et membrane dans le sandwich (−0,75, erreur rédhibitoire) ; omettre le contrôle Ponceau (−0,25) ; ne pas mentionner la série d'expositions (−0,25).

#### Question 3 (2,5 pts) — Contrôles indispensables à une quantification défendable

**Réponse attendue** *(2,5 pts — 0,5 pt par contrôle)* :

- **(0,5 pt)** **Marqueur de masse préteint** visible sur l'image finale, attestant que la bande se situe bien à la masse attendue.
- **(0,5 pt)** **Contrôle de charge sur la MÊME membrane** — jamais sur un gel parallèle, qui n'a ni la même efficacité de transfert ni le même dépôt réel. **Discussion attendue et spécifiquement valorisée** : la β-actine et la GAPDH sont des choix discutables sous stress hydrique, car leur expression est connue pour varier avec le stress abiotique chez les végétaux. La Rubisco est également inadaptée, son abondance variant fortement avec l'éclairement et l'âge de la feuille. **La solution recommandée est la normalisation sur la protéine TOTALE**, par coloration Stain-Free ou par le rouge Ponceau numérisé avant immunodétection.
- **(0,5 pt)** **Contrôle négatif de spécificité** : révélation d'une piste avec l'anticorps secondaire seul ; idéalement, compétition par le peptide immunogène, ou mieux, un échantillon invalidé pour le gène.
- **(0,5 pt)** **Vérification de la linéarité et absence de saturation** : construire une gamme de charge croissante (par exemple 2, 4, 8, 16, 32 µg) et vérifier la proportionnalité de la réponse ; acquérir une série de temps d'exposition et retenir l'image ne présentant **aucun pixel saturé**.
- **(0,5 pt)** **Réplication biologique** : au minimum trois répétitions biologiques indépendantes, avec moyenne, écart-type et test statistique approprié. Un blot unique n'autorise aucune conclusion statistique.

**EF sanctionnés** : ne citer que le contrôle de charge (−1,5) ; proposer un contrôle de charge sur gel parallèle (−0,5) ; ne pas discuter la pertinence de l'actine dans le contexte du stress (−0,5, cette discussion étant explicitement demandée) ; oublier la réplication biologique (−0,5) ; confondre réplicats techniques et réplicats biologiques (−0,25).

#### Question 4 (1,5 pt) — Recherche des isoformes post-traductionnelles

**Réponse attendue** *(1,5 pt)* :

- **(0,5 pt)** **Technique : électrophorèse bidimensionnelle** — focalisation isoélectrique sur bandelette IPG en première dimension, puis SDS-PAGE en seconde dimension. Compte tenu du pI théorique de 5,1, une bandelette **4–7 linéaire** est adaptée, voire une bandelette « zoom » 4,5–5,5 pour maximiser la résolution.
- **(0,5 pt)** **Forme d'apparition** : les isoformes apparaissent sous forme d'un **chapelet horizontal de taches de même masse molaire et de pI décalés**. Chaque groupement phosphate ajouté décale le pI d'environ **0,05 à 0,1 unité** vers l'acide, la charge négative supplémentaire abaissant le pI.
- **(0,5 pt)** **Deux artefacts et leur prévention** *(0,25 pt chacun)* :
  – **Carbamylation** : l'urée chauffée au-delà de 30 °C libère de l'isocyanate qui modifie les amines et crée des chaînes horizontales régulières — artefact qui **imite exactement** un chapelet d'isoformes, d'où sa gravité ici. Prévention : urée fraîchement préparée, température maintenue sous 30 °C.
  – **Traînées verticales** : réduction ou alkylation incomplète. Prévention : équilibrer la bandelette 15 min au DTT puis 15 min à l'iodoacétamide.
  *(Accepter aussi : traînées horizontales par excès de sels ou focalisation insuffisante en volts-heures.)*

**EF sanctionnés** : proposer une SDS-PAGE simple (−0,5, elle ne sépare pas les isoformes de même masse) ; ne pas décrire la forme en chapelet horizontal (−0,5) ; ne pas signaler que la carbamylation imite les isoformes (−0,25, c'est le point critique ici).

#### Question 5 (1 pt) — Discussion critique et alternative

**Réponse attendue** *(1 pt)* :

- **(0,5 pt)** **Limites de la stratégie** — attendre au moins deux limites parmi : la 2D-PAGE sous-représente les protéines membranaires et échoue au-delà de pI 10 ; sa gamme dynamique de 3 à 4 décades ne couvre pas les 7 décades d'abondance du protéome ; sa variabilité inter-gels est élevée ; le Western blot dépend entièrement de la qualité de l'anticorps, un polyclonal anti-peptide pouvant présenter des réactions croisées ; l'ECL n'est linéaire que sur une décade ; enfin, une masse apparente en SDS-PAGE reste une présomption, non une preuve d'identité.
- **(0,5 pt)** **Alternative ou complément** — attendre une proposition argumentée parmi :
  – la **2D-DIGE**, qui marque les conditions avec Cy3 et Cy5 et un standard interne Cy2, puis les fait comigrer sur le **même gel**, ce qui supprime la variabilité inter-gels ;
  – l'**identification par spectrométrie de masse** après excision et digestion trypsique de la tache, seule méthode donnant une identité formelle et localisant les modifications ;
  – la **protéomique shotgun** (nanoLC-MS/MS avec marquage isobare TMT), qui identifie cinq à dix fois plus de protéines, avec la réserve qu'elle visualise moins aisément les isoformes ;
  – la **détection en fluorescence infrarouge** au lieu de l'ECL, pour une gamme linéaire de 3 à 4 décades et un multiplexage cible/contrôle.

**EF sanctionnés** : ne citer aucune limite (−0,5) ; proposer une alternative sans justification (−0,25) ; se contenter d'affirmer que la méthode est « fiable » (−0,5).

---

### Sujet A2 — Corrigé

#### Question 1 (3 pts) — Comparaison des trois régimes

**Réponse attendue** *(3 pts — 0,5 pt par critère correctement traité pour les trois techniques)* :

| Critère | Électrophorèse de zone | Isotachophorèse | Focalisation isoélectrique |
|---|---|---|---|
| **Tampon** | unique et homogène | discontinu : électrolyte meneur + terminal | gradient de pH |
| **Nature du processus** | transport cinétique | transport à vitesse commune imposée | **équilibre** |
| **Aspect du résultat** | zones séparées par du tampon | zones **jointives**, ordonnées par mobilité décroissante | bandes fines focalisées |
| **Évolution avec le temps** | s'élargit par diffusion | état stationnaire stable | **s'affine** |
| **Grandeur mesurée** | mobilité ou Rf | **longueur** de zone | **pI** |
| **Effet sur la concentration** | dilution progressive | **auto-concentration** (fonction de Kohlrausch) | concentration au pI |

*Accepter également les critères « quantification » (aire / longueur / intensité) et « application typique » (SDS-PAGE et agarose / préconcentration et ions inorganiques / protéomique et isoformes).*

**EF sanctionnés** : traiter moins de six critères (−0,5 par critère manquant) ; présenter en texte non structuré sans perte si le contenu est complet ; confondre isotachophorèse et IEF (−1) ; affirmer que l'électrophorèse de zone concentre l'échantillon (−0,5).

#### Question 2 (2,5 pts) — Pourquoi la résolution de l'IEF s'améliore

**Réponse attendue** *(2,5 pts)* :

- **(0,75 pt)** **Position d'équilibre** : dans un gradient de pH, une protéine migre jusqu'à la position où **pH = pI**. Là, sa charge nette s'annule et la force électrique disparaît. Contrairement à l'électrophorèse de zone, cette position **ne dépend pas du temps** : elle est fixée par le gradient.
- **(1 pt)** **Mécanisme d'auto-correction** — explicitation attendue dans les deux sens :
  – une molécule qui diffuse **vers l'anode** entre dans un milieu **plus acide** que son pI, acquiert une **charge positive** et est ramenée vers la cathode, donc vers sa position d'équilibre ;
  – une molécule qui diffuse **vers la cathode** entre dans un milieu **plus basique**, acquiert une **charge négative** et est ramenée vers l'anode.
  Le flux diffusif est donc contré en permanence par une force de rappel électrique. La bande s'affine jusqu'à ce que les deux s'équilibrent, ce qui définit une largeur stationnaire d'autant plus faible que le champ est intense et la pente du gradient faible.
- **(0,75 pt)** **Conséquence sur la quantification en volts-heures** : puisque le résultat dépend de l'intégrale du champ dans le temps et non de la durée seule, deux focalisations menées l'une à 4 000 V pendant 5 h et l'autre à 2 000 V pendant 10 h sont **équivalentes** — toutes deux cumulent 20 000 V·h. C'est donc le produit ∫U·dt qui constitue la grandeur pertinente. Valeurs usuelles : 20 000 à 60 000 V·h selon la longueur de la bandelette. Une focalisation insuffisante en volts-heures donne des bandes floues et des pI faux.

**EF sanctionnés** : n'expliciter qu'un seul sens de diffusion (−0,5) ; affirmer que la protéine « ne bouge plus du tout » sans mentionner la diffusion contrée (−0,5) ; ne pas relier les volts-heures à l'intégrale du champ (−0,5) ; confondre avec l'isotachophorèse (−1).

#### Question 3 (2,5 pts) — Limite des 50 kb et principe de la PFGE

**Réponse attendue** *(2,5 pts)* :

- **(1 pt)** **Origine de la limite** : au-delà de 20 à 50 kb, l'ADN entre en régime de **reptation orientée avec étirement**. La molécule s'aligne complètement sur la direction du champ, se comporte comme une aiguille progressant dans un tube virtuel, et sa mobilité **cesse de dépendre de sa longueur**. Toutes les grandes molécules migrent alors à la même vitesse et forment une **bande unique de compression**. La séparation par la taille est perdue.
- **(1 pt)** **Principe de la PFGE** (Schwartz et Cantor, 1984) : on **alterne périodiquement la direction du champ électrique**. À chaque changement d'orientation, la molécule doit se **réorienter** avant de pouvoir progresser à nouveau. Or ce temps de réorientation croît fortement avec la longueur : **t_r ∝ L^α avec α ≈ 1,5 à 2**. Les petites molécules se réorientent presque instantanément et perdent peu de temps par cycle ; les grandes perdent une fraction importante de chaque cycle. La dépendance à la taille est ainsi **restaurée**, et la séparation devient possible de 50 kb à 10 Mb.
- **(0,5 pt)** **Mise en œuvre** — attendre au moins deux éléments : le temps de pulsation doit être du même ordre que le temps de réorientation des molécules à résoudre (5 à 15 s pour 50–500 kb, 60 à 120 s pour 1–5 Mb) ; la configuration **CHEF** (hexagone de 24 électrodes, angle de 120°) donne des pistes parfaitement droites ; l'échantillon doit être préparé en **blocs d'agarose**, car un ADN de plusieurs mégabases est fragmenté par le simple cisaillement d'un pipetage ; les migrations durent 20 à 48 h.

**EF sanctionnés** : affirmer que les grandes molécules « ne migrent plus » (−0,5, elles migrent, toutes à la même vitesse) ; ne pas donner la relation t_r ∝ L^α (−0,5) ; ne pas mentionner la préparation en blocs (−0,25) ; confondre champ pulsé et champ alternatif sinusoïdal (−0,5).

#### Question 4 (2 pts) — Le capillaire et le rapport surface/volume

**Réponse attendue** *(2 pts)* :

- **(0,75 pt)** **Raisonnement quantitatif attendu** : dans un gel plan de 10 × 8 × 0,1 cm, le volume vaut 8 cm³ et la surface d'échange utile environ 160 cm², soit un rapport **S/V ≈ 20 cm⁻¹**. Dans un capillaire de 50 µm de diamètre interne et 50 cm de longueur, le volume vaut π·(25 × 10⁻⁴)² × 50 ≈ 9,8 × 10⁻⁴ cm³ et la surface latérale π × 50 × 10⁻⁴ × 50 ≈ 0,79 cm², soit **S/V ≈ 800 cm⁻¹** — **quarante fois supérieur**. De plus, la distance maximale que la chaleur doit parcourir pour atteindre la paroi n'est que de **25 µm** contre 500 µm dans le gel. L'évacuation thermique est donc excellente, ce qui autorise des champs 30 à 50 fois plus intenses sans échauffement notable.

- **(0,75 pt)** **Trois conséquences** *(0,25 pt chacune)* :
  – **Durée** : la vitesse étant proportionnelle au champ, une séparation qui exige deux heures en gel s'accomplit en 3 à 5 minutes.
  – **Efficacité** : N = μ·V/(2D) est proportionnel à la tension appliquée ; on passe de 10³–10⁴ plateaux en gel à **10⁵–10⁶** en capillaire. Le profil d'écoulement électro-osmotique est en outre **plat** et non parabolique, ce qui supprime la dispersion hydrodynamique.
  – **Détection et quantification** : la détection s'effectue **en ligne et en temps réel** (UV, fluorescence induite par laser, spectrométrie de masse), donnant un signal quantitatif sur 3 à 4 décades contre 1 à 2 pour la densitométrie d'un gel coloré. Automatisation complète possible.

- **(0,5 pt)** **Deux limites structurelles** *(0,25 pt chacune)* :
  – **Caractère non préparatif** : on injecte 1 à 50 nL, ce qui interdit toute récupération d'analyte.
  – **Trajet optique de détection** égal au diamètre du capillaire, soit 50 µm au lieu du centimètre d'une cuve, ce qui dégrade la limite de détection en absorbance d'un facteur 200 — d'où le recours fréquent à la fluorescence laser.
  *(Accepter aussi : faible parallélisme, un échantillon à la fois hors systèmes multicapillaires ; coût d'investissement de 40 à 120 k€ ; adsorption pariétale des protéines basiques.)*

**EF sanctionnés** : donner une explication purement qualitative sans aucun chiffrage du rapport S/V (−0,75, le raisonnement quantitatif étant explicitement demandé) ; citer moins de trois conséquences (−0,25 par manque) ; citer moins de deux limites (−0,25 par manque) ; affirmer que le capillaire ne produit pas d'effet Joule (−0,5, il en produit, mais l'évacue).

---

## PARTIE B — Exercice de calcul (6 points)

### Sujet B1 — Corrigé

#### Question 1 (1,5 pt) — Droite d'étalonnage

**Réponse attendue** :

- **(0,5 pt)** **Rapports frontaux** (d_front = 68,0 mm) :

| M (kDa) | 250 | 130 | 95 | 72 | 55 | 36 | 28 |
|---|---|---|---|---|---|---|---|
| d (mm) | 10,5 | 24,3 | 30,9 | 36,4 | 42,0 | 50,8 | 56,4 |
| **Rf** | 0,154 | 0,357 | 0,454 | 0,535 | 0,618 | 0,747 | 0,829 |
| **log₁₀ M** | 2,398 | 2,114 | 1,978 | 1,857 | 1,740 | 1,556 | 1,447 |

- **(0,75 pt)** **Régression** : log₁₀(M) = **2,618 − 1,416·Rf**, avec **r² = 0,9999**.
  *Méthode par deux points (130 kDa à Rf = 0,357 et 36 kDa à Rf = 0,747) : pente = (1,556 − 2,114)/(0,747 − 0,357) = −0,558/0,390 = −1,431 ; ordonnée = 2,114 + 1,431 × 0,357 = 2,625. Les deux méthodes concordent à 1 % : les deux sont acceptées.*

- **(0,25 pt)** **Commentaire** : r² = 0,9999 est excellent (critère : r² ≥ 0,99). Les Rf couvrent 0,154 à 0,829, soit très exactement le domaine de linéarité 0,15–0,85 : l'étalonnage est optimal.

**EF sanctionnés** : régresser M au lieu de log M (−1) ; ne pas calculer r² (−0,25) ; ne pas vérifier que la gamme couvre le domaine de linéarité (−0,25).

#### Question 2 (1,5 pt) — Masses molaires apparentes

**Réponse attendue** :

- **(0,75 pt)** **Bande P1** : Rf = 27,6/68,0 = **0,406**
  log₁₀(M) = 2,618 − 1,416 × 0,406 = 2,618 − 0,575 = 2,043 ⟹ **M ≈ 110 kDa**
- **(0,75 pt)** **Bande P2** : Rf = 45,5/68,0 = **0,669**
  log₁₀(M) = 2,618 − 1,416 × 0,669 = 2,618 − 0,947 = 1,671 ⟹ **M ≈ 47 kDa**

*Tolérer 108–113 kDa et 46–48 kDa selon la méthode de régression employée. Arrondi à deux chiffres significatifs attendu.*

**EF sanctionnés** : oublier de diviser par le front (−0,5 par bande) ; annoncer des valeurs non arrondies du type « 110,4 kDa » (−0,25).

#### Question 3 (1,5 pt) — Interprétation des deux bandes

**Réponse attendue** *(1,5 pt — 0,75 pt par bande, hypothèse + expérience)* :

- **(0,75 pt)** **Bande P2 à 47 kDa contre 34 kDa prédits** — écart de **+38 %**, très supérieur à l'incertitude usuelle de 5 à 10 % de la SDS-PAGE. Hypothèses recevables :
  – **modification post-traductionnelle**, glycosylation en premier lieu : les glycanes ajoutent de la masse et du volume sans fixer de SDS, donc sans ajouter de charge, ce qui ralentit la migration et **surestime** la masse. *Expérience : traitement par la **PNGase F** ; si la bande descend vers 34 kDa, la N-glycosylation est démontrée.*
  – **composition en acides aminés atypique** : un fort excès de résidus acides ralentit également la migration. *Expérience : comparer à la masse déduite de la séquence et confirmer par spectrométrie de masse.*
  – *(Accepter aussi : phosphorylations multiples, testables par la phosphatase alcaline.)*

- **(0,75 pt)** **Bande P1 à 110 kDa** — soit environ **2,3 fois** la masse de P2, donc compatible avec un **dimère** incomplètement dissocié. Hypothèses recevables :
  – **dimère lié par des ponts disulfure intercaténaires**, non totalement réduit. *Expérience : augmenter la concentration de réducteur et prolonger le chauffage, ou comparer les profils réduit et non réduit ; si P1 disparaît au profit de P2, l'hypothèse est confirmée.*
  – **agrégat** formé par surchauffe, notamment si la protéine possède des domaines hydrophobes. *Expérience : chauffer 10 min à 37 °C au lieu de 95 °C.*
  – **réaction croisée** de l'anticorps polyclonal avec une protéine apparentée. *Expérience : compétition par le peptide immunogène, ou contrôle sur un échantillon invalidé pour le gène.*

**EF sanctionnés** : conclure que l'anticorps est simplement « mauvais » sans hypothèse argumentée (−0,75) ; ne proposer aucune expérience de test (−0,375 par bande) ; ne pas remarquer le rapport ≈ 2 entre les deux bandes (−0,25).

#### Question 4 (1 pt) — Quantification normalisée

**Réponse attendue** :

- **(0,5 pt)** **Rapports cible/actine** :
  – Témoin : 8 600 / 31 200 = **0,2756**
  – Traité 12 h : 21 400 / 29 800 = **0,7181**
  – Traité 24 h : 34 700 / 32 500 = **1,0677**
- **(0,25 pt)** **Valeurs normalisées** (témoin posé à 1,00) :
  – Témoin : **1,00** · Traité 12 h : 0,7181/0,2756 = **2,61** · Traité 24 h : 1,0677/0,2756 = **3,87**
- **(0,25 pt)** **Conclusion** : l'accumulation de la protéine est multipliée par **2,6** après 12 h de traitement et par **3,9** après 24 h. La réponse est **progressive et dose-dépendante du temps**. *(À comparer aux rapports bruts non normalisés, 2,49 et 4,03 : les écarts sont ici modestes car le signal d'actine varie peu, de 29 800 à 32 500, soit ±4 %, ce qui atteste d'un dépôt homogène.)*

**EF sanctionnés** : ne pas normaliser sur le contrôle de charge (−0,5) ; oublier de rapporter au témoin (−0,25) ; conclure sans exprimer le facteur d'induction (−0,25).

#### Question 5 (0,5 pt) — Validité de la quantification

**Réponse attendue** :

- **(0,25 pt)** **Régression sur les quatre premiers points** (2 à 16 µg) : I = 1 173 × m + 191, avec r² = 0,9998. La linéarité y est excellente.
  **Valeur prédite à 32 µg** : 1 173 × 32 + 191 = **37 700**. **Valeur mesurée** : 26 400, soit un écart de **−30 %**. Le point à 32 µg **sature** ; en l'incluant, r² tombe à 0,950.
- **(0,25 pt)** **Conclusion** : le domaine de linéarité s'étend de 2 à 16 µg. Les valeurs de la question 4 ayant été obtenues à **16 µg**, elles se situent à la **borne supérieure** du domaine linéaire. La quantification est donc **tout juste valide**, mais sans marge. Il faut noter que le signal du traité 24 h (34 700) est proche du signal saturant observé (26 400 à 32 µg n'est pas directement comparable, mais la tendance est nette) : par prudence, il conviendrait de refaire l'expérience en chargeant 4 à 8 µg pour les échantillons traités, ou de réduire le temps d'exposition. Le facteur 3,9 est vraisemblablement **sous-estimé**.

**EF sanctionnés** : conclure que la quantification est valide sans calcul de l'écart (−0,25) ; inclure le point à 32 µg dans la régression sans le signaler (−0,25).

---

### Sujet B2 — Corrigé

#### Question 1 (2 pts) — Génotypage sur agarose

**Réponse attendue** :

- **(0,75 pt)** **Allèle 214 pb** : log₁₀(214) = 2,3304
  Rf = (4,05 − 2,3304)/2,55 = 1,7196/2,55 = **0,6744**
  d = 0,6744 × 70 = **47,2 mm**
- **(0,75 pt)** **Allèle 226 pb** : log₁₀(226) = 2,3541
  Rf = (4,05 − 2,3541)/2,55 = 1,6959/2,55 = **0,6651**
  d = 0,6651 × 70 = **46,6 mm**
- **(0,5 pt)** **Écart et conclusion** : Δd = 47,2 − 46,6 = **0,65 mm**, soit moins d'un millimètre.
  Une bande d'agarose faisant typiquement **2 à 3 mm de largeur**, les deux bandes seraient **totalement confondues**. La séparation est **impossible** sur ce gel. On peut le formuler autrement : l'écart relatif de taille est de 12/214 = 5,6 %, alors que la résolution pratique d'un gel d'agarose est de l'ordre de 5 à 10 % — on est donc à la limite absolue, et en pratique en dessous.

**EF sanctionnés** : oublier de convertir le Rf en millimètres (−0,5) ; conclure à la faisabilité (−0,5) ; ne pas comparer l'écart à la largeur d'une bande (−0,25).

#### Question 2 (1 pt) — Alternative pour le génotypage

**Réponse attendue** *(1 pt — accepter l'une des deux propositions, correctement justifiée)* :

- **(0,5 pt)** **Solution retenue** :
  – **PAGE native à 8–10 % en TBE 0,5×** : la résolution du polyacrylamide atteint 1 pb sur 100, soit largement de quoi distinguer 214 de 226 pb. Migration lente, à 4 °C, révélation au SYBR Gold ou au nitrate d'argent. C'est la réponse orthodoxe en travaux pratiques.
  – **Électrophorèse capillaire sur séquenceur avec amorces marquées par un fluorophore** : c'est la méthode de référence du génotypage réel. Elle résout la paire de bases unique et donne une taille au dixième de paire de bases près, avec détection en ligne, automatisation et quantification. C'est la meilleure réponse.
- **(0,5 pt)** **Justification** attendue : elle doit relier explicitement le pouvoir de résolution requis (12 pb sur 214, soit 5,6 %) à celui de la technique proposée (1 % pour la PAGE, moins de 0,5 % pour la CGE).

*Accepter également, avec justification : un agarose haute résolution de type MetaPhor à 3–4 %, en signalant qu'il est à la limite de ses capacités.*

**EF sanctionnés** : proposer d'augmenter simplement la concentration d'agarose ordinaire (−0,5) ; proposer une technique sans justifier par la résolution requise (−0,5).

#### Question 3 (1,5 pt) — Isoformes en IEF, bandelette standard

**Réponse attendue** :

- **(0,5 pt)** **Pente du gradient** : Δ(pH)/Δx = (10,0 − 3,0)/18,0 = 7,0/18,0 = **0,389 unité de pH par cm**, soit 0,0389 par mm.
- **(0,5 pt)** **Écart de position** : Δ(pI) = 5,49 − 5,42 = **0,07 unité**
  Δx = 0,07 / 0,389 = **0,18 cm = 1,8 mm**
- **(0,5 pt)** **Conclusion** : avec un pouvoir de résolution spatial de 1,0 mm, un écart de 1,8 mm est **théoriquement discernable mais très marginal**. En pratique, les deux bandes apparaîtraient à peine épaulées, et toute imperfection de focalisation ou de manipulation les confondrait. La séparation n'est **pas fiable** sur cette bandelette.

**EF sanctionnés** : erreur de conversion cm/mm (−0,5) ; conclure à une séparation « facile » (−0,5) ; ne pas comparer à la résolution spatiale annoncée (−0,25).

#### Question 4 (1 pt) — Bandelette adaptée et gain chiffré

**Réponse attendue** :

- **(0,5 pt)** **Proposition** : une bandelette **« zoom » de gamme étroite pH 5,0–6,0** et de longueur **24 cm**.
  Nouvelle pente : (6,0 − 5,0)/24,0 = **0,0417 unité de pH par cm**.
- **(0,5 pt)** **Gain chiffré** : Δx = 0,07/0,0417 = **1,68 cm = 16,8 mm**, contre 1,8 mm précédemment.
  L'écart est donc multiplié par **9,3**. Avec près de 17 mm entre les deux bandes, la séparation devient **parfaitement nette et robuste**. C'est exactement l'usage des bandelettes zoom, indispensables à l'étude des isoformes phosphorylées, chaque groupement phosphate décalant le pI de 0,05 à 0,1 unité.

*Accepter toute gamme étroite encadrant 5,42–5,49 (4,5–5,5 ; 5–6) et toute longueur de 18 ou 24 cm, dès lors que le gain est correctement chiffré.*

**EF sanctionnés** : proposer une bandelette sans chiffrer le gain (−0,5) ; proposer une gamme n'encadrant pas les deux pI (−0,5) ; se contenter d'allonger la bandelette sans réduire la gamme (−0,25, le gain n'est alors que de 24/18 = 1,3).

#### Question 5 (0,5 pt) — Contrôle d'intégrité d'un ADN de haute masse

**Réponse attendue** :

- **(0,25 pt)** **Le gel à 0,5 % en champ constant ne convient PAS** pour dimensionner : au-delà de 50 kb, l'ADN entre en reptation orientée et toutes les molécules migrent à la même vitesse, formant une bande unique de compression. Le gel ne fournirait qu'un test **qualitatif** d'intégrité — une bande compacte au sommet contre une traînée descendante signalant une dégradation — mais aucune mesure de taille, alors que la gamme visée est de 150 kb à 1 Mb.
- **(0,25 pt)** **Conditions appropriées** : **PFGE en configuration CHEF**, agarose 1 %, échantillon préparé en **blocs d'agarose** (un ADN de cette taille est fragmenté par le simple pipetage), angle de 120°. Temps de pulsation à ajuster à la gamme visée : de l'ordre de **20 à 60 s** pour couvrir 150 kb à 1 Mb *(accepter 10 à 90 s)*, pour une migration de 20 à 48 h. Marqueur : concatémères de lambda ou chromosomes de levure.

**EF sanctionnés** : conclure que le gel à 0,5 % convient (−0,25) ; ne pas donner d'ordre de grandeur du temps de pulsation (−0,125) ; oublier la préparation en blocs (−0,125).

---

## PARTIE C — QCM commun (4 points)

**Barème** : +0,25 par bonne réponse · −0,0625 par mauvaise réponse · 0 par absence de réponse · **note plancher 0**.

| N° | Réponse | Justification |
|---|---|---|
| 1 | **log₁₀(M) = a − b·Rf** | La distance de migration varie linéairement avec le logarithme de la masse, non avec la masse. |
| 2 | **Rf = 0,15 à 0,85** | En dessous, exclusion en haut de gel ; au-dessus, compression près du front. |
| 3 | **pH local = pI** | La charge nette s'annule, la force électrique disparaît, la migration cesse. |
| 4 | **isocyanate et carbamylation** | La décomposition thermique de l'urée modifie les amines, décale le pI et crée des chaînes d'artefacts. |
| 5 | **côté anodique** | Les complexes SDS-protéine sont négatifs et migrent vers l'anode : la membrane doit être sur leur trajet. |
| 6 | **méthanol pur 30 s** | Le PVDF est hydrophobe et n'est pas mouillé par l'eau ; sans activation, rien ne s'y fixe. |
| 7 | **phosphoprotéine / anti-phospho** | Le lait contient de la caséine (phosphoprotéine) et de la phosphatase alcaline endogène. |
| 8 | **1 à 1,5 décade** | C'est la limite majeure de l'ECL, d'où la nécessité de vérifier l'absence de saturation. |
| 9 | **IEF puis SDS-PAGE** | L'inverse est impossible : le SDS détruirait le gradient de pH et masquerait la charge propre. |
| 10 | **n₁ × n₂** | Les dimensions étant orthogonales, les capacités se multiplient au lieu de s'additionner. |
| 11 | **carbamylation** | Chapelet horizontal régulier de taches de même masse : signature caractéristique de l'urée surchauffée. |
| 12 | **rapport surface/volume élevé** | ≈ 800 cm⁻¹ contre 20 cm⁻¹ pour un gel plan, soit 40 fois plus : l'évacuation thermique est excellente. |
| 13 | **cations, neutres, anions** | Le flux électro-osmotique domine et entraîne tout vers la cathode ; les mobilités propres modulent l'ordre. |
| 14 | **orientation en champ constant** | Au-delà de 50 kb, la molécule s'aligne et sa mobilité cesse de dépendre de sa longueur. |
| 15 | **120°** | Contour-clamped homogeneous electric field : hexagone de 24 électrodes, pistes parfaitement droites. |
| 16 | **image non saturée + contrôle sur la même membrane + linéarité** | Les trois conditions sont cumulatives et non alternatives. |

**Correction du QCM** : *note = max(0 ; 0,25 × nombre de bonnes réponses − 0,0625 × nombre de mauvaises réponses)*.

---

## Synthèse des erreurs les plus fréquentes

*Document destiné à la séance de correction collective.*

1. **Régresser la masse au lieu de son logarithme.** C'est l'erreur conceptuelle la plus lourdement sanctionnée, car elle traduit une incompréhension du mécanisme de tamisage. La relation linéaire porte sur log₁₀(M), jamais sur M.

2. **Extrapoler hors de la gamme des marqueurs.** Une bande située au-dessus du plus gros marqueur ou en dessous du plus petit ne peut pas être dimensionnée. Il faut le signaler explicitement et proposer un gel adapté.

3. **Oublier de normaliser un signal de Western blot.** Un rapport brut entre conditions n'a aucune valeur si les dépôts et les transferts diffèrent. Et la normalisation doit se faire sur la même membrane.

4. **Ignorer la saturation du signal ECL.** Beaucoup d'étudiants acceptent une valeur densitométrique sans vérifier qu'elle appartient au domaine linéaire. La conséquence est une sous-estimation systématique des échantillons les plus intenses, donc une conclusion faussée dans le sens de la prudence apparente — ce qui la rend d'autant plus insidieuse.

5. **Confondre masse apparente et masse réelle.** Un écart de 38 % entre la masse observée et la masse prédite n'invalide pas nécessairement l'expérience : il appelle une hypothèse (glycosylation, composition atypique) et une expérience de test (PNGase F, spectrométrie de masse).

6. **Répondre qualitativement à une question qui demande un chiffrage.** Plusieurs questions de cette épreuve exigent explicitement un raisonnement quantitatif — le rapport surface/volume du capillaire, le gain apporté par une bandelette zoom, l'écart en millimètres entre deux allèles. Une réponse purement descriptive perd systématiquement la moitié des points.

7. **Omettre la discussion critique.** Les barèmes de la partie A accordent régulièrement 1 à 1,5 point à la discussion des limites et à la proposition d'une alternative. Ne pas la traiter, c'est renoncer à 10 à 15 % de la note de l'épreuve.

8. **Valeurs numériques sans unité** — sanctionnées de 0,5 point par la charte du module, rappelée en tête de sujet.

---

## Rappel de la pondération du module

```
Note finale = 0,20 × CC1 + 0,30 × comptes rendus de TP + 0,50 × Examen final
```

*Fin du corrigé-barème de l'examen final.*
