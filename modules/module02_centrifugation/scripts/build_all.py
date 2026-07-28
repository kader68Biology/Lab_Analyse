#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 5 — TECHNIQUES DE CHROMATOGRAPHIE
 Pilote : regenere l'integralite du module dans le bon ordre.
   1. figures_module5_chroma.py  → 12 planches PNG 300 dpi + SVG
   2. docx_module5_chroma.py     → Cours, TD, TP (.docx)
   3. pptx_module5_chroma.py     → diaporama 16:9 (.pptx)
   4. html_module5_chroma.py     → version web interactive autonome
   5. audit_module5_chroma.py    → audit technique (44 criteres) + audit oral
 Usage : python3 build_all.py
=============================================================================
"""
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
STEPS = [
    ("Figures scientifiques", "figures_module5_chroma.py"),
    ("Polycopiés Word (Cours / TD / TP)", "docx_module5_chroma.py"),
    ("Diaporama PowerPoint", "pptx_module5_chroma.py"),
    ("Version HTML interactive", "html_module5_chroma.py"),
    ("Audit technique et oral", "audit_module5_chroma.py"),
]


def main() -> int:
    print("=" * 74)
    print(" MODULE 5 — TECHNIQUES DE CHROMATOGRAPHIE — génération complète")
    print("=" * 74)
    t0 = time.time()
    for i, (label, script) in enumerate(STEPS, 1):
        print(f"\n[{i}/{len(STEPS)}] {label}")
        print("-" * 74)
        r = subprocess.run([sys.executable, os.path.join(HERE, script)],
                           cwd=HERE, text=True)
        if r.returncode != 0:
            print(f"\n[ÉCHEC] {script} (code {r.returncode})")
            return r.returncode
    print("\n" + "=" * 74)
    print(f" Génération terminée en {time.time() - t0:.1f} s")
    print(" Livrables : ../figures  ../output  ../web  ../audit")
    print(" Évaluation : cd ../evaluation && python3 build_eval_pdf.py && python3 audit_eval.py")
    print("=" * 74)
    return 0


if __name__ == "__main__":
    sys.exit(main())
