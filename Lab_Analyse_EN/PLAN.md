# Lab_Analyse_EN — Translation plan and progress

Full academic English (en-US) translation of `kader68Biology/Lab_Analyse`
(L3 Laboratory Techniques in Biochemistry–Genetics, Semester 5, UEF 3.1).

**Rules kept across every module**

- Graphic charter unchanged: `#003366` navy, `#5a2e0c`, `#0d4f3c`, `#6a1b9a`, `#a02c2c`,
  callout fills `#E8F4FD` / `#FFF8E1` / `#E8F5E9` / `#FBE9E9`.
- Times New Roman 12 pt (DOCX), Calibri (PPTX), 1.5 line spacing, 2.5 cm margins,
  16:9 slides, no overlapping frames.
- ECTS credits, teaching hours and grading scales are identical to the French originals.
- Terminology rigor: Beer–Lambert law, Laemmli system, electro-endosmosis, Jablonski
  diagram, van Deemter equation, Förster resonance energy transfer, etc.
- Every module must reach **44/44** technical audit criteria and, where an evaluation
  package exists, **24/24** evaluation audit criteria before its commit.
- The French repository is never modified.

## Directory renaming (French → ASCII English slug)

| French | English |
|---|---|
| `module01_Sécurité_laboratoire` | `module01_lab_safety` |
| `module02_separation_base` | `module02_basic_separation` |
| `module03_spectrophotometrie` | `module03_molecular_spectrophotometry` |
| `module04_spectro_atomique` | `module04_atomic_spectroscopy` |
| `module05_chromatographie` | `module05_chromatography` |
| `module06_electrophorese` | `module06_electrophoresis` |

Script renaming: `contenu_module*.py` → `content_module*.py`.
Evaluation sources: `*_Sujet.md` → `*_Paper.md`, `*_Corrige.md` → `*_Solutions.md`,
`ExamenFinal_*` → `FinalExam_*`.

## Checklist

### Stage 0 — Scaffolding
- [x] Create `Lab_Analyse_EN/` skeleton with English ASCII module slugs
- [x] Rename content and evaluation source files
- [x] Rewire all `contenu_module*` imports to `content_module*`
- [x] Translate top-level `README.md`
- [x] Translate `index.html` portal (`lang="en"`)
- [x] Translate `notes.md` release notes
- [x] MIT `LICENSE` kept verbatim + translators' note line
- [x] Translate `module01_lab_safety/README.md` (planned module)
- [x] Translate `module02_basic_separation/README.md` (planned module)
- [x] Port release helper scripts with English paths

### Stage 1 — Module 3 · Molecular spectrophotometry (30 h, 3 ECTS) — DONE
- [x] `content_module3.py` — metadata, schedule, 9 chapters, tutorials, labs, MCQ, glossary, bibliography
- [x] `figures_module3.py` — 13 plates, all matplotlib labels in English
- [x] `docx_module3.py` — Course / Tutorial / Lab manual strings
- [x] `pptx_module3.py` — slide deck strings (84 slides, 0 overlaps)
- [x] `html_module3.py` — interactive web version strings
- [x] `audit_module3.py` — audit criteria and full spoken transcript
- [x] `build_all.py` green, audit **44/44**
- [x] Module `README.md` translated
- [x] Commit `M3` + PR opened and merged

### Stage 2 — Module 4 · Atomic spectroscopy (16 h, 2 ECTS)
- [ ] `content_module4.py`
- [ ] `figures_module4.py` (12 plates)
- [ ] `docx_module4.py` / `pptx_module4.py` / `html_module4.py` / `audit_module4.py`
- [ ] `build_all.py` green, audit **44/44**
- [ ] Commit `M4` + PR opened and merged

### Stage 3 — Module 5 · Chromatography (20 h, 2 ECTS)
- [ ] `content_module5_chroma.py`
- [ ] `figures_module5_chroma.py` (12 plates)
- [ ] `docx_` / `pptx_` / `html_` / `audit_` scripts
- [ ] Evaluation: `CC1_Paper.md`, `CC1_Solutions.md`, `FinalExam_Paper.md`, `FinalExam_Solutions.md`
- [ ] `build_eval_pdf.py` + `audit_eval.py` → **24/24**
- [ ] `build_all.py` green, audit **44/44**
- [ ] Commit `M5` + PR opened and merged

### Stage 4 — Module 6 · Electrophoresis (20 h, 2 ECTS)
- [ ] `content_module6_electro.py`
- [ ] `figures_module6_electro.py` (12 plates)
- [ ] `docx_` / `pptx_` / `html_` / `audit_` scripts
- [ ] Evaluation sources + `build_eval_pdf.py` → **24/24**
- [ ] `build_all.py` green, audit **44/44**
- [ ] Commit `M6` + PR opened and merged

### Stage 5 — Publication
- [ ] Push standalone `kader68Biology/Lab_Analyse_EN` repository
- [ ] Releases `v1.0-en` … with regenerated English evaluation PDFs
      (`attach_all_assets.sh` adapted to the English paths)

## Resuming work

Each module is self-contained. To resume, pick the first unchecked stage and run:

```bash
cd modules/<module_slug>/scripts && python3 build_all.py     # → 44/44
cd ../evaluation && python3 build_eval_pdf.py && python3 audit_eval.py   # → 24/24
```
