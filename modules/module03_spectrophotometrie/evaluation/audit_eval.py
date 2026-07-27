#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 3 — AUDIT  (L3 Techniques de laboratoire)
 Script : audit technique des livrables d'évaluation
-----------------------------------------------------------------------------
 Vérifie que tous les PDF et Markdown existent, ont une taille minimale,
 et que la structure attendue (sujets + corrigés) est complète.
 Imprime un rapport synthétique avec score de conformité.
=============================================================================
"""
from __future__ import annotations
import sys
from pathlib import Path

EVAL_DIR = Path(__file__).parent
OUTPUT_DIR = EVAL_DIR / "output"

EXPECTED = [
    ("CC1_Sujet.md", "M3_CC1_Sujet.pdf", "Contrôle continu n°1 — Sujet"),
    ("CC1_Corrige.md", "M3_CC1_Corrige.pdf", "Contrôle continu n°1 — Corrigé"),
    ("CC2_Sujet.md", "M3_CC2_Sujet.pdf", "Contrôle continu n°2 — Sujet"),
    ("CC2_Corrige.md", "M3_CC2_Corrige.pdf", "Contrôle continu n°2 — Corrigé"),
    ("ExamenFinal_Sujet.md", "M3_ExamenFinal_Sujet.pdf", "Examen final — Sujet"),
    ("ExamenFinal_Corrige.md", "M3_ExamenFinal_Corrige.pdf", "Examen final — Corrigé"),
]

CRITERIA = {
    "Présence du Markdown": lambda md, pdf: md.exists(),
    "Présence du PDF": lambda md, pdf: pdf.exists(),
    "Taille Markdown > 1 ko": lambda md, pdf: md.stat().st_size > 1024 if md.exists() else False,
    "Taille PDF > 5 ko": lambda md, pdf: pdf.stat().st_size > 5120 if pdf.exists() else False,
}


def main() -> int:
    print("=" * 70)
    print("AUDIT — Module 3 : Évaluation")
    print("=" * 70)
    total_checks = 0
    total_passed = 0
    issues: list[str] = []
    for md_name, pdf_name, label in EXPECTED:
        md = EVAL_DIR / md_name
        pdf = OUTPUT_DIR / pdf_name
        print(f"\n• {label}")
        print(f"  Markdown : {md_name}  ({md.stat().st_size if md.exists() else 0} octets)")
        print(f"  PDF      : {pdf_name}  ({pdf.stat().st_size if pdf.exists() else 0} octets)")
        for crit, fn in CRITERIA.items():
            total_checks += 1
            ok = fn(md, pdf)
            mark = "✔" if ok else "✘"
            if ok:
                total_passed += 1
            else:
                issues.append(f"{label} : {crit}")
            print(f"    {mark} {crit}")
    print()
    print("=" * 70)
    print(f"Score : {total_passed}/{total_checks} critères conformes "
          f"({100 * total_passed / total_checks:.1f} %)")
    print("=" * 70)
    if issues:
        print("\nAnomalies à corriger :")
        for i in issues:
            print(f"  - {i}")
        return 1
    print("\nAudit conforme : tous les livrables d'évaluation sont en place.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
