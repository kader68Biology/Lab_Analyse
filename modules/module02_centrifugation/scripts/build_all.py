#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 2 — TECHNIQUES DE CENTRIFUGATION
 Script 7/7 : ORCHESTRATEUR GLOBAL
-----------------------------------------------------------------------------
 Exécute dans l'ordre :
   1. figures_module2_centri.py   → 12 planches PNG + SVG
   2. docx_module2_centri.py      → 3 polycopiés Word
   3. pptx_module2_centri.py      → diaporama 16:9 (70 diapositives)
   4. html_module2_centri.py      → page web interactive autonome
   5. audit_module2_centri.py     → audit technique 44/44 + oral
-----------------------------------------------------------------------------
 Usage :
   python build_all.py
=============================================================================
"""
import subprocess
import sys
from pathlib import Path

SCRIPTS = [
    "figures_module2_centri.py",
    "docx_module2_centri.py",
    "pptx_module2_centri.py",
    "html_module2_centri.py",
    "audit_module2_centri.py",
]

def main():
    base = Path(__file__).parent
    print("=" * 70)
    print("  MODULE 2 — CENTRIFUGATION : BUILD COMPLET")
    print("=" * 70)
    for script in SCRIPTS:
        path = base / script
        if not path.exists():
            print(f"❌ Script manquant : {script}")
            sys.exit(1)
        print(f"\n▶ Exécution de {script} ...")
        try:
            subprocess.check_call([sys.executable, str(path)])
        except subprocess.CalledProcessError as e:
            print(f"❌ Échec de {script} (code {e.returncode})")
            sys.exit(e.returncode)
    print("\n" + "=" * 70)
    print("✅ BUILD TERMINÉ AVEC SUCCÈS — 44/44 + 24/24 attendus")
    print("=" * 70)

if __name__ == "__main__":
    main()