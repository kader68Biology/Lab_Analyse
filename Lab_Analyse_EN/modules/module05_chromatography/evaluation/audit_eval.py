#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 5 — AUDIT DES LIVRABLES D'EVALUATION  (L3 Techniques de laboratoire)
-----------------------------------------------------------------------------
 Verifie, pour chacun des quatre documents d'evaluation (CC1 sujet et corrige,
 examen final sujet et corrige), six criteres inspectes dans les fichiers
 reellement produits :
   1. presence de la source Markdown
   2. presence du PDF genere
   3. taille de la source Markdown superieure a 1 ko
   4. taille du PDF superieure a 5 ko
   5. structure attendue du document (parties A / B / C et bareme)
   6. coherence du bareme (total de 20 points annonce)
 Score attendu : 24 criteres conformes (6 x 4).
 Usage : python3 audit_eval.py
=============================================================================
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

EVAL_DIR = Path(__file__).parent
OUTPUT_DIR = EVAL_DIR / "output"

EXPECTED = [
    ("CC1_Sujet.md", "M5_CC1_Sujet.pdf", "Contrôle continu n°1 — Sujet", "sujet"),
    ("CC1_Corrige.md", "M5_CC1_Corrige.pdf", "Contrôle continu n°1 — Corrigé", "corrige"),
    ("ExamenFinal_Sujet.md", "M5_ExamenFinal_Sujet.pdf", "Examen final — Sujet", "sujet"),
    ("ExamenFinal_Corrige.md", "M5_ExamenFinal_Corrige.pdf", "Examen final — Corrigé", "corrige"),
]


def _structure_ok(md: Path, kind: str) -> tuple[bool, str]:
    """Verifie que le document contient les trois parties et le bareme."""
    if not md.exists():
        return False, "fichier absent"
    txt = md.read_text(encoding="utf-8")
    manques = []
    for motif, libelle in (("PARTIE A", "partie A (synthèse)"),
                           ("PARTIE B", "partie B (calcul)"),
                           ("PARTIE C", "partie C (QCM)")):
        if motif not in txt:
            manques.append(libelle)
    if "arème" not in txt and "arème" not in txt:
        manques.append("barème")
    if kind == "sujet":
        # un sujet doit proposer 16 items de QCM numerotes
        n_qcm = len(re.findall(r"^\d{1,2}\. ", txt, flags=re.M))
        if n_qcm < 16:
            manques.append(f"QCM incomplet ({n_qcm} items)")
    else:
        # un corrige doit signaler les erreurs frequentes et detailler le bareme
        if "EF sanctionnés" not in txt and "Erreurs" not in txt:
            manques.append("erreurs fréquentes non signalées")
        if "Justification" not in txt:
            manques.append("justifications du QCM")
    return (not manques), ("structure complète" if not manques
                           else "manque : " + ", ".join(manques))


def _bareme_ok(md: Path) -> tuple[bool, str]:
    """Verifie la coherence du bareme : total de 20 points annonce."""
    if not md.exists():
        return False, "fichier absent"
    txt = md.read_text(encoding="utf-8")
    if "20 points" in txt or "/ 20" in txt or "**20**" in txt:
        # verifie egalement la ponderation du module
        pond = ("20 %" in txt) or ("50 %" in txt) or ("30 %" in txt)
        return True, "total 20 pts" + (" · pondération rappelée" if pond else "")
    return False, "total de 20 points non retrouvé"


CRITERIA = [
    ("Présence de la source Markdown",
     lambda md, pdf, k: (md.exists(), f"{md.name}" if md.exists() else "absent")),
    ("Présence du PDF généré",
     lambda md, pdf, k: (pdf.exists(), f"{pdf.name}" if pdf.exists() else "absent")),
    ("Taille de la source Markdown > 1 ko",
     lambda md, pdf, k: ((md.stat().st_size > 1024) if md.exists() else False,
                         f"{md.stat().st_size / 1024:.1f} ko" if md.exists() else "0 ko")),
    ("Taille du PDF > 5 ko",
     lambda md, pdf, k: ((pdf.stat().st_size > 5120) if pdf.exists() else False,
                         f"{pdf.stat().st_size / 1024:.1f} ko" if pdf.exists() else "0 ko")),
    ("Structure du document (parties A / B / C)",
     lambda md, pdf, k: _structure_ok(md, k)),
    ("Cohérence du barème (total 20 points)",
     lambda md, pdf, k: _bareme_ok(md)),
]


def main() -> int:
    print("=" * 74)
    print(" AUDIT — MODULE 5 : LIVRABLES D'ÉVALUATION")
    print("=" * 74)
    total = 0
    passed = 0
    issues: list[str] = []

    for md_name, pdf_name, label, kind in EXPECTED:
        md = EVAL_DIR / md_name
        pdf = OUTPUT_DIR / pdf_name
        print(f"\n• {label}")
        print(f"  Source  : {md_name}")
        print(f"  Sortie  : output/{pdf_name}")
        for crit, fn in CRITERIA:
            total += 1
            ok, detail = fn(md, pdf, kind)
            if ok:
                passed += 1
            print(f"    {'✔' if ok else '✘'} {crit:<42} — {detail}")
            if not ok:
                issues.append(f"{label} : {crit} ({detail})")

    print()
    print("=" * 74)
    print(f" Score : {passed}/{total} critères conformes "
          f"({100 * passed / total:.1f} %)")
    if not issues:
        print(f" VERDICT : CONFORME — les {total} critères d'évaluation sont satisfaits.")
    else:
        print(f" VERDICT : NON CONFORME — {len(issues)} critère(s) à corriger.")
    print("=" * 74)

    if issues:
        print("\nAnomalies à corriger :")
        for i in issues:
            print(f"  - {i}")
        return 1
    print("\nRappel de la pondération du module 5 :")
    print("  Note finale = 0,20 × CC1 + 0,30 × comptes rendus de TP + 0,50 × Examen final")
    return 0


if __name__ == "__main__":
    sys.exit(main())
