#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 4 — SPECTROPHOTOMETRIE MOLECULAIRE
 Pilote : regenere l'integralite du module dans le bon ordre.
   1. figures_module4.py  → 13 planches PNG 300 dpi + SVG
   2. docx_module4.py     → Cours, TD, TP (.docx)
   3. pptx_module4.py     → diaporama 16:9 (.pptx)
   4. html_module4.py     → version web interactive autonome
   5. audit_module4.py    → audit technique + audit oral transcrit
 Usage : python3 build_all.py
=============================================================================
"""
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
STEPS = [
    ("Figures scientifiques", "figures_module4.py"),
    ("Polycopiés Word (Cours / TD / TP)", "docx_module4.py"),
    ("Diaporama PowerPoint", "pptx_module4.py"),
    ("Version HTML interactive", "html_module4.py"),
    ("Audit technique et oral", "audit_module4.py"),
]


def main() -> int:
    print("=" * 74)
    print(" MODULE 4 — SPECTROPHOTOMÉTRIE MOLÉCULAIRE — génération complète")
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
    print("=" * 74)
    return 0


if __name__ == "__main__":
    sys.exit(main())
