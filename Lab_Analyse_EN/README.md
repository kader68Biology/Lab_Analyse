# Lab_Analyse_EN

Laboratory analysis project — BSc year 3 (L3), Laboratory Techniques in Biochemistry–Genetics
(Semester 5, Core Teaching Unit UEF 3.1)

> English (en-US) edition of [`kader68Biology/Lab_Analyse`](https://github.com/kader68Biology/Lab_Analyse).
> Course volumes, ECTS credits and grading scales are faithful to the French originals.

## Available modules

| Module | Title | Teaching hours | ECTS | Status |
|--------|-------|----------------|------|--------|
| **Module 1** | Laboratory safety, metrology, solution preparation and dilutions | 20 h — 8 h lectures · 6 h tutorials · 6 h lab work | 2 | 📋 Planned |
| **Module 2** | Basic separation techniques | 20 h — 8 h lectures · 6 h tutorials · 6 h lab work | 2 | 📋 Planned |
| **Module 3** | Molecular spectrophotometry | 30 h — 12 h lectures · 9 h tutorials · 9 h lab work | 3 | ✅ Available |
| **Module 4** | Atomic spectroscopy | 16 h — 7 h lectures · 4 h tutorials · 5 h lab work | 2 | ✅ Available |
| **Module 5** | Chromatographic techniques | 20 h — 8 h lectures · 6 h tutorials · 6 h lab work | 2 | ✅ Available |
| **Module 6** | Electrophoretic techniques | 20 h — 8 h lectures · 6 h tutorials · 6 h lab work | 2 | ✅ Available |

**Total: 6 modules · 126 h · 13 ECTS**

---

## Repository layout

```
Lab_Analyse_EN/
├── .github/workflows/     # CI/CD workflows (Jekyll Pages)
├── modules/
│   ├── module01_lab_safety/                   # Module 1 (planned)
│   ├── module02_basic_separation/             # Module 2 (planned)
│   ├── module03_molecular_spectrophotometry/  # Module 3
│   ├── module04_atomic_spectroscopy/          # Module 4
│   ├── module05_chromatography/               # Module 5
│   └── module06_electrophoresis/              # Module 6
├── index.html               # Web portal for the modules
├── upload_local_pdf.sh      # PDF upload helper
├── attach_all_assets.sh     # Release asset attachment helper (all releases)
├── PLAN.md                  # Translation plan and progress checklist
└── notes.md                 # Detailed release notes
```

---

## Deliverables per module

Each module (3 to 6) contains:

- **Course handbook** (`.docx`) — complete chapters with figures, tables, glossary, APA bibliography
- **Tutorial handbook** (`.docx`) — synthesis questions, calculation exercises, MCQs with detailed answer keys
- **Lab manual** (`.docx`) — practical sessions with equipment, reagents, safety, grading grids
- **Slide deck** (`.pptx`) — 16:9 slides, no overlapping content
- **Interactive web version** (`.html`) — self-contained, base64 figures, search, self-marking MCQ, calculators, dark/print modes
- **Figures** (`.png`, `.svg`) — 300 dpi, publication-ready
- **Technical audit** (`.docx`, `.md`) — 44 criteria (format, content, graphic charter)
- **Assessment package** — continuous assessment + final exam with marked answer keys (24 audit criteria)

---

## Graphic charter

| Element | Color |
|---------|-------|
| Navy blue (titles, headers) | `#003366` |
| Module 3 — Molecular spectrophotometry | `#003366` |
| Module 4 — Atomic spectroscopy | `#5a2e0c` |
| Module 5 — Chromatography | `#0d4f3c` |
| Module 6 — Electrophoresis | `#6a1b9a` |
| Marked answer keys | `#a02c2c` |
| "Key points" callouts | `#E8F4FD` |
| "Protocol" callouts | `#FFF8E1` |
| "Take-home message" callouts | `#E8F5E9` |
| "Caution" callouts | `#FBE9E9` |

Fonts: Times New Roman 12 pt (DOCX), Calibri (PPTX) — 1.5 line spacing — 2.5 cm margins

---

## Regenerating a module

```bash
# Dependencies
pip install --break-system-packages python-docx python-pptx matplotlib numpy pillow reportlab markdown

# Example for Module 6
cd modules/module06_electrophoresis/scripts
python3 build_all.py          # course, tutorial, lab manual, slides, web, figures, audit (~17 s)

cd ../evaluation
python3 build_eval_pdf.py     # regenerates the 4 PDFs (~1 s)
python3 audit_eval.py         # verification → 24/24
```

Editing a `content_module*.py` file and re-running `build_all.py` updates **every format at
once**, with no re-keying.

---

## Deployment

The website is deployed automatically through **GitHub Pages** from the `main` branch:

- Workflow: `.github/workflows/jekyll-gh-pages.yml`
- Trigger: push to `main` or `workflow_dispatch`
- URL: `https://kader68Biology.github.io/Lab_Analyse_EN/`

---

## License

This project is released under the MIT License — see the [LICENSE](LICENSE) file for details.
The English translation is distributed under the same terms; see the translators' note appended
to the license file.
