# Module 2 — Centrifugation et fractionnement cellulaire

**Licence 3 — Techniques de laboratoire en biochimie-génétique**
Volume : 20 h (8 h CM · 4 h TD · 8 h TP) — 2 crédits ECTS

## Contenu pédagogique

Cours magistral structuré en **8 chapitres** :

1. Définitions, principes généraux et types de centrifugeuse
2. Principes physiques : F = m·ω²·r, RCF et facteur k
3. Classification : basse vitesse, haute vitesse, ultracentrifugation
4. Les rotors : angle fixe, balancé, vertical
5. Les gradients de densité (saccharose, CsCl, Ficoll, Percoll, iodixanol)
6. Séparation par vitesse de sédimentation vs isopycnique
7. Protocole de fractionnement subcellulaire d'hépatocytes
8. Sécurité : équilibrage, vitesse maximale, vide

Travaux dirigés : **10 questions de synthèse · 10 exercices de calcul · 20 QCM** à réponse unique.
Travaux pratiques : **3 TP** dimensionnés pour **5 binômes (10 étudiants)**, avec matériel et
réactifs quantifiés, consignes de sécurité, mode opératoire, résultats attendus et grille d'évaluation.

## Génération des livrables

Le dépôt est **autonome** : il suffit d'exécuter `build_all.py` pour régénérer l'ensemble à partir
du référentiel de contenu `contenu_module2.py` (source unique de vérité).

```bash
cd modules/module02_centrifugation/scripts
python3 build_all.py                 # tout (figures + docx + pptx + html + audit)
python3 build_all.py --only figures  # seulement les 12 planches PNG/SVG
python3 build_all.py --only docx     # Cours, TD, TP (.docx)
python3 build_all.py --only pptx     # diaporama 16:9 (.pptx)
python3 build_all.py --only html     # page web interactive (.html autonome)
python3 build_all.py --only audit    # audit technique + audit oral transcrit
```

Dépendances Python : `numpy`, `matplotlib`, `python-docx`, `python-pptx` (les figures et le diaporama
sont générés par script, pas de logiciel tiers).

## Arborescence produite

```
module02_centrifugation/
├── figures/        # 12 planches scientifiques (PNG 300 dpi + SVG vectoriel)
├── output/         # M2_Cours_Centrifugation.docx · M2_TD_Centrifugation.docx · M2_TP_Centrifugation.docx · M2_Diaporama_Centrifugation.pptx
├── web/            # M2_Cours_Interactif.html (recherche, QCM auto-corrigé, 4 calculateurs, progression)
├── audit/          # M2_Audit_Oral_Transcrit.docx + .md (audit technique + audit oral)
└── scripts/        # contenu_module2.py · figures_module2.py · docx_module2.py · pptx_module2.py · html_module2.py · audit_module2.py · build_all.py
```

## Charte graphique commune (3 supports)

- **DOCX** : A4, marges 2,5 cm, Times New Roman 12 pt, interligne 1,5 ; titres 14/13 pt bleu marine
  `#003366` ; tableaux à en-têtes marine fond blanc ; encadrés colorés (points clés bleu, protocoles
  jaune, à retenir vert, attention rouge) ; pied de page avec champ `PAGE` ; page de garde.
- **PPTX** : 16:9, Calibri ; barre de titre 27 pt, sections 34–44 pt ; max 10 lignes/cadre ;
  diapositives « Question de réflexion » (fond bleu) et récapitulatives vertes ; contrôle
  anti-chevauchement géométrique (0 anomalie sur 263 cadres).
- **HTML** : sommaire latéral, recherche plein texte, QCM auto-corrigé (barème −0,25), 4 calculateurs
  interactifs (RCF, facteur k, position isopycnique, activité spécifique), progression persistante
  (localStorage), mode sombre et impression.

## Audit de qualité

Le script `audit_module2.py` inspecte programmatiquement les fichiers produits (polices, marges,
hiérarchie de titres, en-têtes de tableaux, encadrés, images, format 16:9, densité de texte,
chevauchements) et produit un **audit oral transcrit en texte** (commentaire mot à mot du cours et du
diaporama, ~45 min de lecture). Bilan type : **44/44 critères conformes**.
