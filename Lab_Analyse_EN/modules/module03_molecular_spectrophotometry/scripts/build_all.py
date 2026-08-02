#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 3 — MOLECULAR SPECTROPHOTOMETRY
 Driver : regenerates the whole module in the right order.
   1. figures_module3.py  → 13 plates, PNG 300 dpi + SVG
   2. docx_module3.py     → Course, Tutorials, Lab manual (.docx)
   3. pptx_module3.py     → 16:9 slide deck (.pptx)
   4. html_module3.py     → self-contained interactive web version
   5. audit_module3.py    → technical audit + transcribed spoken audit
 Usage : python3 build_all.py
=============================================================================
"""
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
STEPS = [
    ("Scientific figures", "figures_module3.py"),
    ("Word handbooks (Course / Tutorials / Lab)", "docx_module3.py"),
    ("PowerPoint slide deck", "pptx_module3.py"),
    ("Interactive HTML version", "html_module3.py"),
    ("Technical and spoken audit", "audit_module3.py"),
]


def main() -> int:
    print("=" * 74)
    print(" MODULE 3 — MOLECULAR SPECTROPHOTOMETRY — full generation")
    print("=" * 74)
    t0 = time.time()
    for i, (label, script) in enumerate(STEPS, 1):
        print(f"\n[{i}/{len(STEPS)}] {label}")
        print("-" * 74)
        r = subprocess.run([sys.executable, os.path.join(HERE, script)],
                           cwd=HERE, text=True)
        if r.returncode != 0:
            print(f"\n[FAILED] {script} (code {r.returncode})")
            return r.returncode
    print("\n" + "=" * 74)
    print(f" Generation completed in {time.time() - t0:.1f} s")
    print(" Deliverables : ../figures  ../output  ../web  ../audit")
    print("=" * 74)
    return 0


if __name__ == "__main__":
    sys.exit(main())
