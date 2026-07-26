# Module 3 — Spectrophotométrie moléculaire (30 h)

**L3 Techniques de laboratoire en biochimie-génétique** — Semestre 5, UEF 3.1, 3 crédits ECTS
Volume : 12 h CM · 9 h TD · 9 h TP

Chaîne de production entièrement scriptée : un référentiel de contenu unique alimente les
polycopiés Word, le diaporama, la version web interactive et l'audit.

---

## Génération

```bash
pip install python-docx python-pptx matplotlib numpy pillow
cd scripts
python3 build_all.py          # tout régénérer (~25 s)
```

Ou étape par étape :

| Ordre | Script | Produit |
|---|---|---|
| 0 | `contenu_module3.py` | référentiel de contenu (aucune sortie, importé par les autres) |
| 1 | `figures_module3.py` | `figures/` — 13 planches PNG 300 dpi + SVG |
| 2 | `docx_module3.py` | `output/` — 3 polycopiés `.docx` |
| 3 | `pptx_module3.py` | `output/` — diaporama `.pptx` 84 diapositives |
| 4 | `html_module3.py` | `web/` — page HTML autonome |
| 5 | `audit_module3.py` | `audit/` — audit technique + audit oral transcrit |

---

## Livrables

### `output/`
| Fichier | Contenu |
|---|---|
| `M3_Cours_Spectrophotometrie.docx` | 9 chapitres, 13 figures, 44 tableaux/encadrés, glossaire, bibliographie APA (15 réf.) |
| `M3_TD_Spectrophotometrie.docx` | 10 questions de synthèse, 10 exercices de calcul, 20 QCM — énoncés puis corrigés détaillés, barème |
| `M3_TP_Spectrophotometrie.docx` | 3 TP de 3 h dimensionnés pour 5 binômes : matériel, réactifs chiffrés, sécurité, mode opératoire, grille de notation |
| `M3_Diaporama_Spectrophotometrie.pptx` | 84 diapositives 16:9, barre de titre #003366, Calibri, ≤ 10 lignes/cadre, 0 chevauchement |

### `web/M3_Cours_Interactif.html`
Fichier unique autonome (figures en base64) : navigation latérale, recherche plein texte,
QCM auto-corrigé avec barème −0,25, corrections repliables, **4 calculateurs**
(Beer-Lambert · ratios ADN · FRET · SPR), suivi de progression `localStorage`,
mode sombre, mode impression.

### `audit/`
`M3_Audit_Oral_Transcrit.docx` / `.md` — deux parties :
1. **Audit technique** : inspection programmatique des fichiers réellement produits
   (marges, polices, interligne, hiérarchie de titres, en-têtes #003366, encadrés,
   ratio 16:9, densité de texte, chevauchements) → **44/44 critères conformes**.
2. **Audit oral transcrit** : narration mot à mot, chapitre par chapitre et bloc de
   diapositives par bloc (~45 min de lecture), utilisable en voix off ou en accessibilité.

---

## Contenu scientifique

1. Définition, principes physiques et grandeurs fondamentales
2. Loi de Beer-Lambert : démonstration, validité `0,2 < A < 0,8`, déviations
3. Architecture instrumentale et métrologie
4. Dosage des acides nucléiques : A₂₆₀, ratios A₂₆₀/A₂₈₀ et A₂₆₀/A₂₃₀
5. Dosage des protéines : A₂₈₀, Bradford, Lowry, BCA
6. Spectrofluorimétrie : Jablonski, Stokes, marqueurs (SYBR, DAPI, FITC, GFP)
7. FRET : théorie de Förster, `E = R₀⁶/(R₀⁶+r⁶)`, interactions protéine-protéine
8. Dichroïsme circulaire : signatures 208/222 nm et 218 nm, Tm
9. SPR (kon/koff/KD), arbre décisionnel, perspectives (UHPLC-DAD, Orbitrap, HR-ICP-MS, BLI)

**TP 1** Beer-Lambert + Bradford · **TP 2** ADN génomique (spectres, ratios, repurification,
fluorimétrie, gel) · **TP 3** spectrofluorimétrie (Stokes, filtre interne, SYBR, Stern-Volmer, FRET FAM/BHQ)

---

## Personnalisation

Tout le contenu rédactionnel est centralisé dans **`scripts/contenu_module3.py`**
(`COURS`, `TD_SYNTHESE`, `TD_EXOS`, `QCM`, `TP`, `BIBLIO`, `META`).
Modifier ce seul fichier puis relancer `build_all.py` met à jour les quatre formats
simultanément — aucune ressaisie.
