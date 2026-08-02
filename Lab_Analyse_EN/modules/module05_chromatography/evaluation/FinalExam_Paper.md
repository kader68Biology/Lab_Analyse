# Module 5 — Techniques de chromatographie

## Examen final — Énoncé

**L3 Techniques de laboratoire en Biochimie-Génétique** · Semestre 5 · UEF 3.1
**Durée : 1 h 30** · **Documents non autorisés** · **Calculatrice simple tolérée**

> *Programme évalué : l'intégralité du module — chapitres 1 à 9, y compris chromatographie d'affinité, CPG, LC-MS/MS et arbre décisionnel.*
> *Barème : Partie A (synthèse) 10 pts · Partie B (calcul) 6 pts · Partie C (QCM) 4 pts — Total 20 pts*
> *Traiter UN sujet au choix en partie A (A1 ou A2) et UN sujet au choix en partie B (B1 ou B2) ; le QCM est commun.*

---

## PARTIE A — Question de synthèse (10 points)

### Sujet A1 — Stratégie analytique complète : du problème posé au résultat validé

Un laboratoire de contrôle doit doser un résidu d'antibiotique (une fluoroquinolone, masse molaire 331 g·mol⁻¹, logP = 0,28, pKa₁ = 6,1 et pKa₂ = 8,7, fluorescente) dans du lait de vache, à une teneur maximale de résidus fixée à 100 µg·kg⁻¹ par la réglementation européenne.

1. **Analyser** le problème analytique en appliquant la grille des sept questions préalables vues en cours. *(2 pts)*

2. **Choisir et justifier** la technique séparative et le mode chromatographique, en discutant explicitement au moins deux options écartées. *(2 pts)*

3. **Choisir et justifier** le ou les détecteurs, en comparant les performances attendues. *(1,5 pt)*

4. **Décrire** la préparation d'échantillon adaptée à cette matrice, étape par étape, en justifiant chaque choix. *(2 pts)*

5. **Définir** le mode d'étalonnage retenu et expliquer pourquoi il est indispensable ici. *(1,5 pt)*

6. **Lister** les critères de validation ICH Q2(R1) à démontrer et donner, pour trois d'entre eux, le protocole et le critère d'acceptation. *(1 pt)*

---

### Sujet A2 — Purification d'une protéine recombinante et contrôle de qualité

Une protéine recombinante étiquetée His₆, de masse théorique 48 kDa, est exprimée chez *Escherichia coli*. Elle doit être purifiée à plus de 95 % pour une étude structurale, avec un taux d'agrégats inférieur à 5 %.

1. **Décrire** le principe physico-chimique de l'IMAC sur Ni-NTA : nature du support, rôle du chélatant, coordination du métal, interaction avec l'étiquette. *(2,5 pts)*

2. **Rédiger** la composition du tampon de fixation en justifiant chacun de ses constituants, et **expliciter** les trois incompatibilités majeures à proscrire, avec le mécanisme chimique de chacune. *(2,5 pts)*

3. **Proposer** un enchaînement complet de purification selon le triptyque industriel capture / purification intermédiaire / polissage. Justifier le rôle de chaque étape. *(2 pts)*

4. **Décrire** le contrôle de la masse molaire et du taux d'agrégats par exclusion stérique : volumes à déterminer, calibration, calcul, spécification. *(2 pts)*

5. **Expliquer** pourquoi la masse obtenue en SEC est dite relative, et citer une méthode donnant une masse absolue. *(1 pt)*

---

## PARTIE B — Exercice de calcul (6 points)

### Sujet B1 — Bilan de purification par affinité et exclusion stérique

Purification d'une déshydrogénase recombinante His₆ :

| Étape | Volume (mL) | Protéines (mg·mL⁻¹) | Activité (U·mL⁻¹) |
|---|---|---|---|
| Lysat clarifié | 35,0 | 3,10 | 58,0 |
| Éluat IMAC Ni-NTA | 7,0 | 0,65 | 246 |
| Pool SEC Superdex 200 | 3,0 | 1,05 | 495 |

1. Dresser le tableau de bilan complet : protéines totales, activité totale, activité spécifique, facteur de purification et rendement cumulé pour chaque étape. *(2,5 pts)*

2. Commenter l'efficacité de chacune des deux étapes de purification. *(1 pt)*

3. L'activité spécifique de l'enzyme pure est de 560 U·mg⁻¹. Calculer la pureté atteinte et conclure au regard d'un objectif de 95 %. *(1 pt)*

4. Le gel SDS-PAGE du pool final montre une bande majoritaire à 48 kDa et une bande faible à 70 kDa. Proposer deux hypothèses sur la nature de ce contaminant et une étape supplémentaire permettant de l'éliminer. *(1,5 pt)*

---

### Sujet B2 — Exclusion stérique et quantification LC-MS/MS

**Partie 1 — Chromatographie d'exclusion stérique (3 pts)**

Une colonne Superdex 200 est caractérisée : Blue Dextran élue à V₀ = 7,50 mL, acétone à V_t = 21,50 mL.
Deux standards : aldolase 158 kDa à Ve = 12,80 mL et albumine bovine 66 kDa à Ve = 14,60 mL.
L'échantillon présente deux pics : le pic principal à Ve = 13,90 mL (93,1 % de l'aire) et un pic précoce à Ve = 11,20 mL (6,9 % de l'aire).

1. Calculer K_av pour le pic principal et pour le pic précoce. Conclure sur leur validité. *(1 pt)*

2. Déterminer la masse molaire apparente des deux espèces par interpolation sur le segment aldolase–BSA. *(1,5 pt)*

3. Le lot est-il conforme à une spécification biopharmaceutique de 5 % maximum d'espèces de haut poids moléculaire ? *(0,5 pt)*

**Partie 2 — Quantification par LC-MS/MS (3 pts)**

Dosage d'un médicament dans le plasma par LC-MS/MS en mode MRM, avec étalon interne marqué ¹³C₃.
Gamme (rapport d'aires analyte/étalon interne) :

| C (ng·mL⁻¹) | 0,5 | 1,0 | 2,5 | 5,0 | 10,0 | 25,0 |
|---|---|---|---|---|---|---|
| R | 0,0104 | 0,0207 | 0,0518 | 0,1035 | 0,2071 | 0,5178 |

L'écart type de la réponse du blanc vaut σ = 0,00042.
Un échantillon patient donne R = 0,3210.

4. Établir l'équation de la droite d'étalonnage. *(1 pt)*

5. Calculer la limite de détection et la limite de quantification. *(1 pt)*

6. Calculer la concentration de l'échantillon patient. Le rapport des transitions qualifiante/quantifiante vaut 0,412 sur l'étalon et 0,355 sur l'échantillon : l'identification est-elle validée ? *(1 pt)*

---

## PARTIE C — QCM commun (4 points)

*16 questions à réponse unique. Barème : +0,25 par bonne réponse, −0,0625 par mauvaise, 0 par absence. Plancher 0.*

1. Dans l'équation de Purnell, le levier le plus efficace pour améliorer une résolution insuffisante est :
   - [ ] l'efficacité N
   - [x] la sélectivité α
   - [ ] la rétention k'
   - [ ] le débit de la phase mobile

2. En HILIC, l'ordre d'élution est :
   - [ ] identique à celui de la phase inverse
   - [x] inverse de celui de la phase inverse : les plus polaires sont les plus retenus
   - [ ] fonction de la masse molaire uniquement
   - [ ] fonction de la charge uniquement

3. Une protéine de point isoélectrique 5,4 est chromatographiée dans un tampon à pH 8,0. Elle se fixe sur :
   - [x] une résine échangeuse d'anions (Q, DEAE)
   - [ ] une résine échangeuse de cations (SP, CM)
   - [ ] une colonne C18
   - [ ] aucune, elle est neutre

4. Le coefficient K_av en SEC vaut :
   - [x] (Ve − V₀)/(Vt − V₀)
   - [ ] Ve/V₀
   - [ ] (Vt − Ve)/V₀
   - [ ] V₀/Ve

5. Un K_av supérieur à 1 en SEC signale :
   - [ ] une exclusion totale
   - [x] une interaction non stérique parasite avec la matrice du gel
   - [ ] une colonne trop longue
   - [ ] une masse molaire très élevée

6. La présence d'EDTA à 5 mM dans un tampon de lyse déposé sur une colonne Ni-NTA provoque :
   - [x] l'arrachement du nickel et la perte totale de capacité de fixation
   - [ ] une amélioration de la pureté de l'éluat
   - [ ] une augmentation de la capacité de la résine
   - [ ] aucun effet notable

7. L'imidazole présent à 10 mM dans le tampon de fixation d'une IMAC sert à :
   - [ ] éluer la protéine cible
   - [x] bloquer les histidines de surface des protéines contaminantes
   - [ ] stabiliser le pH
   - [ ] chélater le nickel

8. Pour purifier un anticorps monoclonal humain de sous-classe IgG3, on utilise :
   - [ ] la protéine A
   - [x] la protéine G
   - [ ] le Ni-NTA
   - [ ] l'amylose réticulé

9. En CPG, le mode d'injection splitless est indiqué pour :
   - [x] l'analyse de traces, en dessous de 1 mg·L⁻¹
   - [ ] les échantillons très concentrés
   - [ ] réduire la durée d'analyse
   - [ ] les composés strictement non volatils

10. La silylation au BSTFA vise à :
    - [x] remplacer les hydrogènes labiles par des groupements triméthylsilyle pour rendre l'analyte volatil
    - [ ] méthyler les acides carboxyliques
    - [ ] oxyder les alcools en cétones
    - [ ] introduire un atome de fluor pour la détection ECD

11. L'indice de rétention de Kováts a pour intérêt principal :
    - [x] d'être transférable entre laboratoires, contrairement au temps de rétention brut
    - [ ] d'améliorer la résolution
    - [ ] de réduire la durée d'analyse
    - [ ] de supprimer la discrimination à l'injection

12. En source électrospray, une protéine de 50 000 Da est détectée à m/z ≈ 1 000 parce que :
    - [x] l'ESI produit des ions multichargés, ici [M+50H]⁵⁰⁺
    - [ ] la protéine se fragmente en source
    - [ ] l'analyseur mesure la masse divisée par 50
    - [ ] la protéine est hydrolysée avant ionisation

13. En mode MRM sur triple quadripôle :
    - [x] Q1 est fixé sur le précurseur, q2 fragmente, Q3 est fixé sur un ion fils
    - [ ] Q1 et Q3 balaient simultanément
    - [ ] Q1 est fixé et Q3 balaie toute la gamme
    - [ ] seul Q1 est utilisé comme filtre

14. Une méthode MRM validée exige au minimum, par analyte :
    - [ ] une seule transition
    - [x] deux transitions, une quantifiante et une qualifiante
    - [ ] quatre transitions
    - [ ] aucune transition, le temps de rétention suffit

15. La limite de quantification selon l'ICH Q2(R1) se calcule par :
    - [ ] 3,3 σ/pente
    - [x] 10 σ/pente
    - [ ] 2 σ/pente
    - [ ] σ/pente

16. L'effet de matrice en LC-MS/MS se corrige efficacement par :
    - [x] un étalon interne marqué isotopiquement ajouté dès la première étape de préparation
    - [ ] une dilution au 1/2 de l'échantillon
    - [ ] l'augmentation du débit de la phase mobile
    - [ ] le passage en mode full scan

---

## Consignes et barème synthétique

| Partie | Type | Points | Critères |
|---|---|---|---|
| A — Synthèse | 1 question au choix | 10 | Exactitude 50 % · Structure et argumentation 30 % · Vocabulaire et unités 20 % |
| B — Calcul | 1 exercice au choix | 6 | Formule 1 · Application + unités 2,5 · Chiffres significatifs 0,5 · Interprétation 2 |
| C — QCM | 16 questions communes | 4 | +0,25 / −0,0625 / 0 — plancher 0 |
| **Total** | | **20** | Note ramenée sur 20, comptant pour 50 % de la note du module |

**Rappel de la pondération du module** : Note finale = 0,20 × CC1 + 0,30 × comptes rendus de TP + 0,50 × Examen final.

---
*Fin de l'énoncé. Durée 1 h 30. Toute valeur numérique doit être accompagnée de son unité et d'un nombre de chiffres significatifs cohérent avec les données. Calculatrice simple autorisée. Téléphones portables interdits.*
