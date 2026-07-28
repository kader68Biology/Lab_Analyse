# Module 5 — Techniques de chromatographie (20 h)

**L3 Techniques de laboratoire en biochimie-génétique** — Semestre 5, UEF 3.1, 2 crédits ECTS
Volume : 8 h CM · 6 h TD · 6 h TP

Même chaîne de production que les modules 3 et 4 : un référentiel de contenu unique alimente les
polycopiés Word, le diaporama, la version web interactive et l'audit.

---

## Génération

```bash
pip install --break-system-packages python-docx python-pptx matplotlib numpy pillow reportlab markdown
cd scripts
python3 build_all.py          # tout régénérer (~15 s)
```

| Ordre | Script | Produit |
|---|---|---|
| 0 | `contenu_module5_chroma.py` | référentiel de contenu (importé par les autres) |
| 1 | `figures_module5_chroma.py` | `figures/` — 12 planches PNG 300 dpi + SVG |
| 2 | `docx_module5_chroma.py` | `output/` — 3 polycopiés `.docx` |
| 3 | `pptx_module5_chroma.py` | `output/` — diaporama 80 diapositives |
| 4 | `html_module5_chroma.py` | `web/` — page HTML autonome |
| 5 | `audit_module5_chroma.py` | `audit/` — audit technique + oral transcrit |

---

## Livrables

### `output/`
| Fichier | Contenu |
|---|---|
| `M5_Cours_Chromatographie.docx` | 9 chapitres, 12 figures, 88 tableaux/encadrés, glossaire (22 entrées), bibliographie APA (18 réf.) |
| `M5_TD_Chromatographie.docx` | 10 questions de synthèse, 10 exercices de calcul, 20 QCM — énoncés puis corrigés détaillés, barème |
| `M5_TP_Chromatographie.docx` | 3 TP de 3 h pour 5 binômes : matériel, réactifs chiffrés, sécurité, mode opératoire, grille de notation |
| `M5_Diaporama_Chromatographie.pptx` | 80 diapositives 16:9, barre de titre `#0d4f3c`, Calibri, ≤ 10 lignes/cadre, 0 chevauchement |

### `web/M5_Chroma_Cours_Interactif.html`
Fichier unique autonome (figures en base64, aucune ressource externe) : navigation latérale,
recherche plein texte, QCM auto-corrigé avec barème −0,25, corrections repliables,
**4 calculateurs** (grandeurs fondamentales k'/α/N/H/Rs · résolution de Purnell et stratégie
d'optimisation · équation de van Deemter · calibration SEC), suivi de progression `localStorage`,
mode sombre, mode impression.

### `audit/`
`M5_Audit_Oral_Transcrit.docx` / `.md` — deux parties :
1. **Audit technique** : inspection programmatique des fichiers réellement produits
   (marges 2,0 cm, Calibri 11 pt, interligne 1,15, hiérarchie de titres, en-têtes `#0d4f3c`,
   encadrés, ratio 16:9, densité de texte, chevauchements) → **44/44 critères conformes**.
2. **Audit oral transcrit** : narration mot à mot, chapitre par chapitre et bloc de
   diapositives par bloc (~45 min de lecture), utilisable en voix off ou en accessibilité.

### `evaluation/`
Voir `evaluation/README.md` — CC1 et examen final, sujets et corrigés-barèmes, en Markdown et PDF.
Audit dédié : **24/24 critères conformes**.

---

## Contenu scientifique

1. Définitions, principes, grandeurs fondamentales : `k' = (tR−t₀)/t₀`, `α`, `N`, `H`,
   `Rs = (√N/4)·((α−1)/α)·(k'/(1+k'))`, van Deemter `H = A + B/u + C·u`, conformité du système
2. CCM/TLC et HPTLC : phases stationnaires, série éluotropique, `Rf`, révélation, densitométrie
3. HPLC/UHPLC : architecture, phases greffées (C18, C8, phényl, cyano, amino, HILIC), phases
   mobiles, isocratique et gradient, les six modes chromatographiques
4. Détecteurs : UV-Vis, DAD et pureté de pic, fluorescence, RID, ELSD, Corona CAD, MS
5. Exclusion stérique : `K_av`, calibration `log M = f(Ve)`, `Mn`, `Mw`, polydispersité, agrégats
6. Affinité : IMAC Ni-NTA et His-Tag, GST, MBP, FLAG, Strep-tag, immunoaffinité, bilan de purification
7. CPG : colonnes capillaires, injecteurs split/splitless/on-column, FID/ECD/NPD/FPD/MS,
   dérivatisation (silylation, méthylation, acylation), indices de Kováts, headspace, SPME
8. LC-MS/MS : sources ESI et APCI, triple quadripôle, modes MRM/SRM, validation ICH Q2(R1)
9. Stratégie analytique : arbre décisionnel, préparation d'échantillon, modes d'étalonnage,
   dépannage HPLC, synthèse comparative, perspectives (SFC, LC×LC, monolithes, chromatographie verte)

**TP 1** CCM : acides aminés et colorants alimentaires, Rf, phase normale contre phase inverse ·
**TP 2** HPLC-RP : conformité du système, courbe de van Deemter expérimentale, dosage de la caféine ·
**TP 3** IMAC Ni-NTA : purification d'une protéine His-Tag, bilan complet, contrôle de pureté par SEC

---

## Charte graphique

| Élément | Valeur |
|---|---|
| Couleur principale | `#0d4f3c` (vert sombre chromatographie) |
| Corrigés-barèmes | `#a02c2c` (rouge sobre) |
| Polices | Calibri (corps), Calibri Light (titres) |
| Interligne | 1,15 |
| Marges | 2,0 cm |
| Encadrés | Points clés `#E4F1EC` · Protocoles `#FFF8E1` · À retenir `#E8F5E9` · Attention `#FBE9E9` |

---

## Personnalisation

Tout le contenu rédactionnel est centralisé dans **`scripts/contenu_module5_chroma.py`**
(`META`, `PROGRESSION`, `COURS`, `TD_SYNTHESE`, `TD_EXOS`, `QCM`, `TP`, `GRILLE_TP`, `BIBLIO`,
`GLOSSAIRE`). Modifier ce seul fichier puis relancer `build_all.py` met à jour les quatre formats
simultanément — aucune ressaisie.

> **Note sur le QCM** — les propositions sont rédigées dans la source avec la réponse exacte en
> première position, pour la lisibilité. Une permutation déterministe (graine fixe) est appliquée
> à l'import, de sorte que la bonne réponse n'est jamais systématiquement la proposition A dans
> les documents produits, tout en garantissant que les corrigés imprimés restent valides d'une
> exécution à l'autre.
