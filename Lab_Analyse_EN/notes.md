## Module 6 — Electrophoretic techniques (20 h)

**BSc Year 3 — Laboratory Techniques in Biochemistry–Genetics** · Semester 5 · UEF 3.1
Teaching hours: 20 h (8 h lectures · 6 h tutorials · 6 h lab work) — 2 ECTS credits

This release marks the integration of **module 6** into `main` (PR #6). The repository now covers
four instrumental analysis modules: molecular spectrophotometry (M3), atomic spectroscopy (M4),
chromatography (M5) and electrophoresis (M6).

As with the previous modules, module 6 is produced by a fully scripted chain built on a **single
content repository** (`scripts/content_module6_electro.py`) that simultaneously feeds the Word
handbooks, the slide deck, the interactive web version and the audit.

---

### Assessment package PDFs

The four print-ready PDFs, downloadable directly from the repository at the revision of this
release:

| File | Assessment | Pages |
|---|---|---|
| `M6_CA1_Paper.pdf` | Continuous assessment no. 1 — question paper | 5 |
| `M6_CA1_Solutions.pdf` | Continuous assessment no. 1 — marked answer key | 10 |
| `M6_FinalExam_Paper.pdf` | Final exam — question paper | 6 |
| `M6_FinalExam_Solutions.pdf` | Final exam — marked answer key | 12 |

### Assessment scheme

| Assessment | Syllabus covered | Duration | Marking scheme |
|---|---|---|---|
| Continuous assessment no. 1 | Chapters 1 to 4 | 1 h 30 | Synthesis 8 · Calculation 8 · MCQ 4 — **20 pts** |
| Final exam | Chapters 1 to 8 | 1 h 30 | Synthesis 10 · Calculation 6 · MCQ 4 — **20 pts** |

Each assessment offers **two topics to choose from** in part A (synthesis) and **two topics to
choose from** in part B (calculation); the 16-item single-answer MCQ is common to all candidates
(+0.25 / −0.0625 / 0, floored at 0).

```
Final module mark = 0.20 × CA1 + 0.30 × lab reports + 0.50 × Final exam
```

The answer keys are **marked answer keys** usable directly by the examiner: the expected answer is
broken down into separately marked elements, points are allocated to the nearest quarter point,
common errors are listed with their penalties, and a final summary of the most frequent errors is
provided for the feedback session.

---

### Module content

**Lectures — 8 chapters**

1. Definitions, physical principles, forces and instrumentation — balance of `F = qE` against
   `F = 6πηrv`, velocity `v = qE/(6πηr)`, mobility `μ = q/(6πηr)`, R<sub>f</sub>, effect of pH and
   pI, horizontal and vertical tanks, Joule heating `P = U·I = R·I²`, electrical safety,
   electro-endosmosis
2. Agarose gel — thermoreversible gelation, molecular sieving (Ogston, reptation, oriented
   reptation), Ferguson relationship, choosing 0.5% to 3%, TAE versus TBE, staining, troubleshooting
3. Nucleic acids and plant proteins — the `log M = f(R_f)` line, plasmid conformers, RNA under
   denaturing conditions, TCA–acetone extraction, difficult plant matrices, densitometry
4. SDS-PAGE, the discontinuous Laemmli system — %T and %C, the threefold effect of SDS
   (1.4 g·g⁻¹), 4–5% stacking gels at pH 6.8 and 8–15% resolving gels at pH 8.8, stacking by
   transient isotachophoresis, molecular-mass discrepancies
5. IEF, isotachophoresis, immunoelectrophoresis — carrier ampholytes and immobilized gradients,
   volt-hours, Kohlrausch regulating function, Ouchterlony, Laurell, immunofixation
6. Western blotting — tank / semi-dry / rapid transfer, nitrocellulose versus PVDF, Ponceau S,
   blocking, indirect immunodetection, ECL, quantification and loading controls
7. 2D-PAGE, capillary electrophoresis and PFGE — peak capacity `n₁ × n₂`, CZE/CGE/MEKC/cIEF modes,
   efficiency `N = μ·V/(2D)`, reorientation time `t_r ∝ L^1.5–2`, OFAGE / FIGE / CHEF
8. Analytical strategy — analyte → technique decision tree, method validation, outlook

**Laboratory sessions** — Lab 1 agarose (plasmid DNA, PCR products, total RNA) · Lab 2 extraction
of leaf and seed proteins, Bradford assay and Laemmli SDS-PAGE · Lab 3 Western blot of the Rubisco
large subunit, semi-dry transfer, ECL and densitometry.

### Deliverables committed to the repository

| Deliverable | Path | Details |
|---|---|---|
| Course handbook | `modules/module06_electrophoresis/output/M6_Course_Electrophoresis.docx` | 8 chapters, 12 figures, 84 tables and callouts, glossary (25 entries), APA bibliography (29 refs.) |
| Tutorial handbook | `.../output/M6_Tutorials_Electrophoresis.docx` | 10 synthesis questions, 10 calculation exercises, 20 MCQ items, questions then detailed answer keys |
| Lab manual | `.../output/M6_LabManual_Electrophoresis.docx` | 3 sessions of 3 h for 5 pairs: equipment, quantified reagents, safety, procedure, grading grid |
| Slide deck | `.../output/M6_Slides_Electrophoresis.pptx` | 98 slides in 16:9, ≤ 10 lines per frame, **0 overlaps** |
| Web version | `.../web/M6_Electro_Interactive_Course.html` | self-contained file (base64 figures): side navigation, full-text search, self-marking MCQ, **4 calculators**, `localStorage` progress, dark mode and print mode |
| Figures | `.../figures/` | 12 scientific plates, PNG 300 dpi + SVG |
| Audit | `.../audit/M6_Audit_Oral_Transcript.docx` / `.md` | technical audit + transcribed narration |

### Quality control

| Audit | Scope | Score |
|---|---|---|
| Technical audit (`scripts/audit_module6_electro.py`) | A4 format, 2.5 cm margins, Times New Roman 12 pt, 1.5 line spacing, heading hierarchy, `#003366` headers, callouts, illustrations, text volume, 16:9 ratio, density, overlaps | **44/44** |
| Assessment audit (`evaluation/audit_eval.py`) | presence and size of sources and PDFs, structure of the papers (parts A/B/C), consistency of the marking scheme | **24/24** |

All four modules in the repository score 44/44 and 24/24.

### Graphic charter

Navy blue `#003366` · electrophoresis purple accent `#6a1b9a` · marked answer keys in muted red
`#a02c2c` · Times New Roman 12 pt (DOCX) and Calibri (PPTX) · 1.5 line spacing · 2.5 cm margins ·
callouts: Key points `#E8F4FD`, Protocols `#FFF8E1`, Take-home message `#E8F5E9`,
Caution `#FBE9E9`.

### Regenerating the module

```bash
pip install --break-system-packages python-docx python-pptx matplotlib numpy pillow reportlab markdown

cd modules/module06_electrophoresis/scripts
python3 build_all.py          # course, tutorials, lab manual, slides, web, figures, audit (~17 s)

cd ../evaluation
python3 build_eval_pdf.py     # regenerates the 4 PDFs attached to this release (~1 s)
python3 audit_eval.py         # verification → 24/24
```

Editing the single `content_module6_electro.py` file and re-running `build_all.py` updates all four
formats simultaneously — no re-keying is needed.
