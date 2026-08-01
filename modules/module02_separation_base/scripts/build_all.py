#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 2 — CENTRIFUGATION ET FRACTIONNEMENT CELLULAIRE (L3, 20 h)
 Script maître : génère l'ensemble des livrables
-----------------------------------------------------------------------------
  python3 build_all.py         -> figures + docx + pptx + html + audit
  python3 build_all.py --only figures
  python3 build_all.py --only docx|pptx|html|audit
=============================================================================
"""
from __future__ import annotations
import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MODULE = os.path.basename(os.path.dirname(HERE))


def run(script: str, extra=None):
    cmd = [sys.executable, os.path.join(HERE, script)]
    if extra:
        cmd += extra
    print(f"\n=== {script} ===")
    subprocess.run(cmd, check=True)


def main():
    ap = argparse.ArgumentParser(description=f"Build du {MODULE}")
    ap.add_argument("--only", default="all",
                    help="figures|docx|pptx|html|audit|all")
    a = ap.parse_args()
    o = a.only.lower()

    if o in ("all", "figures"):
        run("figures_module2.py", ["--outdir", os.path.join(HERE, "..", "figures")])
    if o in ("all", "docx"):
        run("docx_module2.py", ["--outdir", os.path.join(HERE, "..", "output")])
    if o in ("all", "pptx"):
        run("pptx_module2.py", ["--outdir", os.path.join(HERE, "..", "output")])
    if o in ("all", "html"):
        run("html_module2.py", ["--outdir", os.path.join(HERE, "..", "web")])
    if o in ("all", "audit"):
        run("audit_module2.py", ["--outdir", os.path.join(HERE, "..", "audit")])
    if o in ("all", "eval"):
        run("build_eval_pdf.py", ["--outdir", os.path.join(HERE, "..", "eval")])
    if o in ("all", "auditeval"):
        run("audit_eval.py", ["--evaldir", os.path.join(HERE, "..", "eval")])
    print(f"\n[{MODULE}] Terminé. Livrables dans figures/, output/, web/, audit/.")


if __name__ == "__main__":
    main()
