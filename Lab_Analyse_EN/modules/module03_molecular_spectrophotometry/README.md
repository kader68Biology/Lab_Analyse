# Module 3 — Molecular spectrophotometry (30 h)

**L3 Laboratory Techniques in Biochemistry–Genetics** — Semester 5, UEF 3.1, 3 ECTS credits
Hours: 12 h lectures · 9 h tutorials · 9 h laboratory work

Fully scripted production chain: a single content reference feeds the Word handbooks, the slide
deck, the interactive web version and the audit.

---

## Generation

```bash
pip install python-docx python-pptx matplotlib numpy pillow
cd scripts
python3 build_all.py          # regenerate everything (~25 s)
```

Or step by step:

| Order | Script | Produces |
|---|---|---|
| 0 | `content_module3.py` | content reference (no output, imported by the others) |
| 1 | `figures_module3.py` | `figures/` — 13 plates, PNG 300 dpi + SVG |
| 2 | `docx_module3.py` | `output/` — 3 `.docx` handbooks |
| 3 | `pptx_module3.py` | `output/` — 84-slide `.pptx` deck |
| 4 | `html_module3.py` | `web/` — self-contained HTML page |
| 5 | `audit_module3.py` | `audit/` — technical audit + transcribed spoken audit |

---

## Deliverables

### `output/`
| File | Content |
|---|---|
| `M3_Course_Spectrophotometry.docx` | 9 chapters, 13 figures, 44 tables/callouts, glossary, APA bibliography (15 refs.) |
| `M3_Tutorials_Spectrophotometry.docx` | 10 synthesis questions, 10 calculation exercises, 20 MCQ items — statements then detailed answer keys, marking scheme |
| `M3_LabManual_Spectrophotometry.docx` | 3 lab sessions of 3 h sized for 5 pairs: equipment, quantified reagents, safety, procedure, marking grid |
| `M3_Slides_Spectrophotometry.pptx` | 84 slides in 16:9, #003366 title bar, Calibri, ≤ 10 lines/frame, 0 overlaps |

### `web/M3_Interactive_Course.html`
A single self-contained file (base64 figures): side navigation, full-text search, self-marking MCQ
with the −0.25 penalty, collapsible answer keys, **4 calculators**
(Beer–Lambert · DNA ratios · FRET · SPR), `localStorage` progress tracking, dark mode, print mode.

### `audit/`
`M3_Audit_Oral_Transcript.docx` / `.md` — two parts:
1. **Technical audit**: programmatic inspection of the files actually produced
   (margins, fonts, line spacing, heading hierarchy, #003366 headers, callouts,
   16:9 ratio, text density, overlaps) → **44/44 criteria compliant**.
2. **Transcribed spoken audit**: word-for-word narration, chapter by chapter and slide block by
   slide block (~45 min of reading), usable as a voice-over or for accessibility.

---

## Scientific content

1. Definition, physical principles and fundamental quantities
2. Beer–Lambert law: derivation, validity `0.2 < A < 0.8`, deviations
3. Instrument architecture and metrology
4. Nucleic acid quantification: A₂₆₀, A₂₆₀/A₂₈₀ and A₂₆₀/A₂₃₀ ratios
5. Protein quantification: A₂₈₀, Bradford, Lowry, BCA
6. Spectrofluorimetry: Jablonski, Stokes, labels (SYBR, DAPI, FITC, GFP)
7. FRET: Förster theory, `E = R₀⁶/(R₀⁶+r⁶)`, protein–protein interactions
8. Circular dichroism: 208/222 nm and 218 nm signatures, Tm
9. SPR (kon/koff/KD), decision tree, outlook (UHPLC-DAD, Orbitrap, HR-ICP-MS, BLI)

**Lab 1** Beer–Lambert + Bradford · **Lab 2** genomic DNA (spectra, ratios, repurification,
fluorimetry, gel) · **Lab 3** spectrofluorimetry (Stokes, inner filter, SYBR, Stern–Volmer,
FAM/BHQ FRET)

---

## Customization

All the written content is centralized in **`scripts/content_module3.py`**
(`COURS`, `TD_SYNTHESE`, `TD_EXOS`, `QCM`, `TP`, `BIBLIO`, `META`).
Editing this single file and re-running `build_all.py` updates all four formats
simultaneously — no re-keying.
