# Module 1 — Sécurité au laboratoire, métrologie, préparation des solutions et dilutions

**Licence 3 — Techniques de laboratoire en biochimie-génétique**
Volume : 16 h (6 h CM · 4 h TD · 6 h TP) — 2 crédits ECTS

## Contenu pédagogique

Cours magistral structuré en **8 chapitres** :

1. Sécurité au laboratoire : risques, CLP, EPI, FDS, conduite à tenir, PUI
2. Organisation et zonage du laboratoire
3. Métrologie : grandeurs, unités SI, justesse, fidélité, incertitude
4. Verrerie et matériel de mesure (classes A/B, calibration par pesée)
5. Préparation des solutions : molarité, molalité, normalité, pourcentages
6. Dilutions : C1·V1 = C2·V2, séries, dilutions successives et par pesée
7. Étalonnage, gamme de concentrations, droite de Beer-Lambert
8. Gestion de la qualité : BPL, traçabilité, cahier, contrôle qualité

Travaux dirigés : **10 questions de synthèse · 10 exercices de calcul · 20 QCM** à réponse unique.
Travaux pratiques : **3 TP** dimensionnés pour **5 binômes (10 étudiants)**, avec matériel et réactifs
quantifiés, consignes de sécurité (hotte, EPI, tri des déchets), mode opératoire, résultats attendus et
grille d'évaluation.

## Génération des livrables

Le dépôt est **autonome** : `build_all.py` régénère l'ensemble à partir du référentiel
`contenu_module1.py` (source unique de vérité).

```bash
cd modules/module01_Laboratoire/scripts
python3 build_all.py                 # tout (figures + docx + pptx + html + audit)
python3 build_all.py --only figures  # seulement les 12 planches PNG/SVG
python3 build_all.py --only docx     # Cours, TD, TP (.docx)
python3 build_all.py --only pptx     # diaporama 16:9 (.pptx)
python3 build_all.py --only html     # page web interactive (.html autonome)
python3 build_all.py --only audit    # audit technique + audit oral transcrit
```

Dépendances Python : `numpy`, `matplotlib`, `python-docx`, `python-pptx`.

## Arborescence produite

```
module01_Laboratoire/
├── figures/   # 12 planches scientifiques (PNG 300 dpi + SVG vectoriel)
├── output/    # M1_Cours_Securite.docx · M1_TD_Securite.docx · M1_TP_Securite.docx · M1_Diaporama_Securite.pptx
├── web/       # M1_Cours_Interactif.html (recherche, QCM auto-corrigé, 4 calculateurs, progression)
├── audit/     # M1_Audit_Oral_Transcrit.docx + .md
└── scripts/   # contenu_module1.py · figures_module1.py · docx_module1.py · pptx_module1.py · html_module1.py · audit_module1.py · build_all.py
```

## Charte graphique commune (3 supports)

- **DOCX** : A4, marges 2,5 cm, Times New Roman 12 pt, interligne 1,5 ; titres 14/13 pt bleu marine
  `#003366` ; tableaux à en-têtes marine ; encadrés colorés (points clés bleu, protocoles jaune, à
  retenir vert, attention rouge) ; pied de page avec champ `PAGE` ; page de garde.
- **PPTX** : 16:9, Calibri ; barre de titre 27 pt, sections 34–44 pt ; max 10 lignes/cadre ;
  diapositives « Question de réflexion » (fond bleu) et récapitulatives vertes ; contrôle
  anti-chevauchement géométrique (0 anomalie sur 278 cadres).
- **HTML** : sommaire latéral, recherche plein texte, QCM auto-corrigé (barème −0,25), 4 calculateurs
  interactifs (dilution C1V1=C2V2, molarité/% m/v, étalonnage Beer-Lambert, incertitude combinée),
  progression persistante (localStorage), mode sombre et impression.

## Audit de qualité

Le script `audit_module1.py` inspecte programmatiquement les fichiers produits et produit un **audit
oral transcrit en texte**. Bilan type : **44/44 critères conformes**.
