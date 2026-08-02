# Module 6 — Techniques d'électrophorèse (20 h)

**L3 Techniques de laboratoire en biochimie-génétique** — Semestre 5, UEF 3.1, 2 crédits ECTS
Volume : 8 h CM · 6 h TD · 6 h TP

Même chaîne de production que les modules 3, 4 et 5 : un référentiel de contenu unique alimente les
polycopiés Word, le diaporama, la version web interactive et l'audit.

---

## Génération

```bash
pip install --break-system-packages python-docx python-pptx matplotlib numpy pillow reportlab markdown
cd scripts
python3 build_all.py          # tout régénérer (~17 s)
```

| Ordre | Script | Produit |
|---|---|---|
| 0 | `content_module6_electro.py` | référentiel de contenu (importé par les autres) |
| 1 | `figures_module6_electro.py` | `figures/` — 12 planches PNG 300 dpi + SVG |
| 2 | `docx_module6_electro.py` | `output/` — 3 polycopiés `.docx` |
| 3 | `pptx_module6_electro.py` | `output/` — diaporama 98 diapositives |
| 4 | `html_module6_electro.py` | `web/` — page HTML autonome |
| 5 | `audit_module6_electro.py` | `audit/` — audit technique + oral transcrit |

---

## Livrables

### `output/`
| Fichier | Contenu |
|---|---|
| `M6_Cours_Electrophorese.docx` | 8 chapitres, 12 figures, 84 tableaux/encadrés, ≈ 21 000 mots, glossaire (25 entrées), bibliographie APA (29 réf.) |
| `M6_TD_Electrophorese.docx` | 10 questions de synthèse, 10 exercices de calcul, 20 QCM — énoncés puis corrigés détaillés, barème (≈ 17 800 mots) |
| `M6_TP_Electrophorese.docx` | 3 TP de 3 h pour 5 binômes : matériel, réactifs chiffrés, sécurité électrique et chimique, mode opératoire, grille de notation (≈ 10 000 mots) |
| `M6_Diaporama_Electrophorese.pptx` | 98 diapositives 16:9, barre de titre `#003366`, Calibri, ≤ 10 lignes/cadre, **0 chevauchement** (vérification géométrique automatique de 307 cadres) |

### `web/M6_Electro_Cours_Interactif.html`
Fichier unique autonome (figures en base64, aucune ressource externe) : navigation latérale,
recherche plein texte, QCM auto-corrigé avec barème −0,25, corrections repliables,
**4 calculateurs** (mobilité électrophorétique v = qE/(6πηr) · effet Joule P = U·I et échauffement
du tampon · droite d'étalonnage log M = f(Rf) avec contrôle interpolation/extrapolation · gradient
de pH en IEF, pI et volts-heures), suivi de progression `localStorage`, mode sombre, mode
impression.

### `audit/`
`M6_Audit_Oral_Transcrit.docx` / `.md` — deux parties :
1. **Audit technique** : inspection programmatique des fichiers réellement produits
   (marges 2,5 cm, Times New Roman 12 pt, interligne 1,5, hiérarchie de titres, en-têtes `#003366`,
   encadrés, ratio 16:9, densité de texte, chevauchements) → **44/44 critères conformes**.
2. **Audit oral transcrit** : narration mot à mot, chapitre par chapitre et bloc de
   diapositives par bloc (~50 min de lecture), utilisable en voix off ou en accessibilité.

### `evaluation/`
Voir `evaluation/README.md` — CC1 et examen final, sujets et corrigés-barèmes, en Markdown et PDF.
Audit dédié : **24/24 critères conformes**.

---

## Contenu scientifique

1. **Définitions, principes physiques, forces et appareillage** : bilan des forces `F = qE` contre
   `F = 6πηrv`, vitesse `v = qE/(6πηr)`, mobilité `μ = v/E = q/(6πηr)`, rapport frontal Rf,
   facteurs influençant la mobilité, effet du pH et point isoélectrique, cuves horizontale et
   verticale, tampons de migration, effet Joule `P = U·I = R·I²`, sécurité électrique,
   électro-osmose
2. **Gel d'agarose** : structure et gélification thermoréversible, tamisage moléculaire (Ogston,
   reptation, reptation orientée), relation de Ferguson `log μ = log μ₀ − K_R·T`, choix de la
   concentration de 0,5 % à 3 %, protocole TAE 1× et comparaison critique TAE / TBE, tampon de
   charge et colorants de front, révélation (BET, GelRed, SYBR), diagnostic des anomalies
3. **Acides nucléiques et protéines végétales** : ADN double brin et droite `log M = f(Rf)`,
   conformères plasmidiques, ARN en conditions dénaturantes (agarose-formaldéhyde, MOPS pH 7),
   extraction des protéines de feuilles et de graines (paroi, vacuole, phénols, amidon, Rubisco),
   protocole TCA-acétone, électrophorèse des protéines végétales sur agarose, densitométrie
4. **SDS-PAGE — système discontinu de Laemmli** : polyacrylamide (%T, %C, toxicité CMR), triple
   effet du SDS (1,4 g·g⁻¹), gel de concentration 4–5 % à pH 6,8 et gel de résolution 8–15 % à
   pH 8,8, mécanisme de l'empilement par isotachophorèse transitoire, tampon de charge, coloration,
   droite d'étalonnage, écarts masse apparente / masse théorique, variantes de la PAGE
5. **IEF, isotachophorèse, immunoélectrophorèse, techniques planaires** : gradients d'ampholytes et
   gradients immobilisés (IPG), auto-focalisation au pI, volts-heures, isotachophorèse et fonction
   de Kohlrausch, variantes de l'immunoélectrophorèse (Ouchterlony, Laurell, immunofixation),
   comparaison avec la CCM et l'électrochromatographie
6. **Western blot** : famille des blots, transfert en cuve / semi-sec / rapide, nitrocellulose
   contre PVDF, contrôle au rouge Ponceau, agents de saturation et incompatibilités du lait,
   immunodétection indirecte, systèmes de révélation (ECL, chromogènes, fluorescence IR),
   quantification, contrôles de charge, diagnostic des anomalies
7. **2D-PAGE, électrophorèse capillaire et PFGE** : orthogonalité et capacité de pics `n₁ × n₂`,
   enchaînement IEF → SDS-PAGE, artefacts de carte 2D, modes capillaires (CZE, CGE, MEKC, cIEF,
   cITP, CEC), efficacité `N = μ·V/(2D)`, PFGE et temps de réorientation `t_r ∝ L^1,5–2`,
   configurations OFAGE/FIGE/CHEF
8. **Stratégie analytique** : sept questions préalables, arbre décisionnel analyte → technique,
   préparation de l'échantillon, synthèse comparative critique, validation d'une méthode
   électrophorétique, perspectives (lab-on-a-chip, Western capillaire, CE-MS, nanopore, chimie plus
   sûre)

**TP 1** Agarose : ADN plasmidique, produits de PCR et ARN totaux — droite d'étalonnage et
dimensionnement · **TP 2** Extraction des protéines de feuilles et de graines, dosage de Bradford
et SDS-PAGE Laemmli · **TP 3** Western blot de la grande sous-unité de la Rubisco : transfert
semi-sec, immunodétection ECL et analyse densitométrique

---

## Charte graphique

| Élément | Valeur |
|---|---|
| Couleur principale | `#003366` (bleu marine) |
| Couleur d'accent | `#6a1b9a` (violet électrophorèse) |
| Corrigés-barèmes | `#a02c2c` (rouge sobre) |
| Polices | Times New Roman 12 pt (DOCX) · Calibri (PPTX) |
| Interligne | 1,5 |
| Marges | 2,5 cm |
| Encadrés | Points clés `#E8F4FD` · Protocoles `#FFF8E1` · À retenir `#E8F5E9` · Attention `#FBE9E9` |

---

## Personnalisation

Tout le contenu rédactionnel est centralisé dans **`scripts/content_module6_electro.py`**
(`META`, `PROGRESSION`, `COURS`, `TD_SYNTHESE`, `TD_EXOS`, `QCM`, `TP`, `GRILLE_TP`, `BIBLIO`,
`GLOSSAIRE`). Modifier ce seul fichier puis relancer `build_all.py` met à jour les quatre formats
simultanément — aucune ressaisie.

> **Note sur le QCM** — les propositions sont rédigées dans la source avec la réponse exacte en
> première position, pour la lisibilité. Une permutation déterministe (graine fixe) est appliquée
> à l'import, de sorte que la bonne réponse n'est jamais systématiquement la proposition A dans
> les documents produits, tout en garantissant que les corrigés imprimés restent valides d'une
> exécution à l'autre.

> **Note sur les tableaux** — les largeurs de colonnes sont calculées automatiquement par la
> fonction `_widths()` de `docx_module6_electro.py`, proportionnellement au volume de texte de
> chaque colonne, avec un plancher de 1,8 cm et une normalisation stricte à la largeur utile de
> 16,0 cm. Combinée à une disposition `fixed` et à des marges de cellule explicites, cette
> approche garantit qu'aucune colonne ne tronque son contenu.
