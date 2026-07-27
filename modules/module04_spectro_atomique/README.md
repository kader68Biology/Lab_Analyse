# Module 4 — Spectrophotométrie atomique (16 h)

**L3 Techniques de laboratoire en biochimie-génétique** — Semestre 5, UEF 3.1, 2 crédits ECTS
Volume : 7 h CM · 4 h TD · 5 h TP

Même chaîne de production que le module 3 : un référentiel de contenu unique alimente les
polycopiés Word, le diaporama, la version web interactive et l'audit.

---

## Génération

```bash
pip install python-docx python-pptx matplotlib numpy pillow
cd scripts
python3 build_all.py          # tout régénérer (~15 s)
```

| Ordre | Script | Produit |
|---|---|---|
| 0 | `contenu_module4.py` | référentiel de contenu (importé par les autres) |
| 1 | `figures_module4.py` | `figures/` — 12 planches PNG 300 dpi + SVG |
| 2 | `docx_module4.py` | `output/` — 3 polycopiés `.docx` |
| 3 | `pptx_module4.py` | `output/` — diaporama 65 diapositives |
| 4 | `html_module4.py` | `web/` — page HTML autonome |
| 5 | `audit_module4.py` | `audit/` — audit technique + oral transcrit |

---

## Livrables

### `output/`
| Fichier | Contenu |
|---|---|
| `M4_Cours_Spectro_Atomique.docx` | 8 chapitres, 12 figures, 40 tableaux/encadrés, glossaire, bibliographie APA (14 réf.) |
| `M4_TD_Spectro_Atomique.docx` | 8 questions de synthèse, 8 exercices de calcul, 20 QCM — énoncés puis corrigés détaillés |
| `M4_TP_Spectro_Atomique.docx` | 2 TP de 2 h 30 pour 5 binômes : matériel, réactifs chiffrés, sécurité gaz/acides/sang |
| `M4_Diaporama_Spectro_Atomique.pptx` | 65 diapositives 16:9, Calibri, ≤ 10 lignes/cadre, 0 chevauchement |

### `web/M4_Cours_Interactif.html`
Fichier autonome : navigation, recherche plein texte, QCM auto-corrigé (barème −0,25),
corrections repliables, **4 calculateurs** (Boltzmann · étalonnage LOD/LOQ · ajouts dosés ·
validation avec z-score et incertitude), progression `localStorage`, mode sombre et impression.

### `audit/`
`M4_Audit_Oral_Transcrit.docx` / `.md` :
1. **Audit technique** — inspection programmatique des fichiers produits → **44/44 conformes**
2. **Audit oral transcrit** — narration mot à mot (~40 min), chapitre par chapitre et bloc de
   diapositives par bloc

---

## Contenu scientifique

1. Principes : niveaux atomiques, raies fines (~10⁻⁵ nm), Boltzmann
2. Instrumentation SAA : lampe HCL, modulation, monochromateur après atomiseur
3. Atomisation : flamme air-C₂H₂ (2 300 °C) vs four graphite (2 700 °C), programme thermique
4. Interférences : chimiques, ionisation, fond — correction Zeeman/D₂, ajouts dosés
5. ICP-AES : torche, plasma Ar, zones thermiques, multi-élémentaire
6. ICP-MS : ppt–ppq, isotopie, dilution isotopique, cellule CRC
7. Applications : oligo-éléments (Zn, Fe, Cu, Mn, Se), toxicologie (Pb, Cd, Hg, As)
8. Préparation HNO₃/H₂O₂, standards internes (Sc, Ge, Y, Rh, In, Re), validation

**TP 1** Zinc sérique par FAAS (étalonnage + ajouts dosés) ·
**TP 2** Plombémie par ETAAS (courbe de pyrolyse, modificateur Pd/Mg, validation)

---

## Personnalisation

Tout le contenu rédactionnel est dans **`scripts/contenu_module4.py`**
(`COURS`, `TD_SYNTHESE`, `TD_EXOS`, `QCM`, `TP`, `BIBLIO`, `META`).
Modifier ce seul fichier puis relancer `build_all.py` met à jour les quatre formats.
