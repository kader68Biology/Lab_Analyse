#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 1 — AUDIT DES ÉPREUVES D'ÉVALUATION (CC1 + Examen final)
 Vérifie la structure de contenu_eval_module1.EVAL et l'existence des PDF générés.
 Produit audit_eval_bilan.md et un résumé console.
 Usage : python3 audit_eval.py [--evaldir ../eval]
=============================================================================
"""
from __future__ import annotations
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from contenu_eval_module2 import EVAL   # noqa: E402
from contenu_module2 import META         # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
PREFIX = "M2"


def check(criteria: list, cond: bool, label: str, detail: str = ""):
    criteria.append((cond, label, detail))


def audit(evaldir: str) -> tuple[int, int, list]:
    crit = []
    check(crit, set(EVAL.keys()) >= {"cc1", "final"}, "Présence des deux épreuves (CC1 + final)")
    for code, exam in EVAL.items():
        tag = "CC1" if code == "cc1" else "EXAMEN FINAL"
        check(crit, isinstance(exam.get("total"), (int, float)), f"[{tag}] total numérique défini")
        check(crit, bool(exam.get("intitule")), f"[{tag}] intitulé renseigné")
        check(crit, bool(exam.get("duree")), f"[{tag}] durée renseignée")
        check(crit, bool(exam.get("documents")), f"[{tag}] documents autorisés précisés")
        check(crit, bool(exam.get("consignes")), f"[{tag}] consignes générales présentes")
        check(crit, bool(exam.get("bareme")), f"[{tag}] barème détaillé présent")
        eps = exam.get("epreuves", [])
        check(crit, len(eps) >= 5, f"[{tag}] nombre d'épreuves suffisant (≥5) : {len(eps)}")
        somme = 0
        types = set()
        has_ex = False
        ok_struct = True
        for i, ep in enumerate(eps, 1):
            types.add(ep.get("type"))
            if ep.get("type") not in ("qcm", "qcm_multi", "court", "exercice"):
                ok_struct = False
            if "pts" not in ep:
                ok_struct = False
            else:
                somme += ep["pts"]
            if ep["type"] == "qcm":
                if not isinstance(ep.get("props"), (list, tuple)) or len(ep["props"]) != 5:
                    ok_struct = False
                if not isinstance(ep.get("ok"), int) or not (0 <= ep["ok"] < len(ep["props"])):
                    ok_struct = False
                if not ep.get("just"):
                    ok_struct = False
            elif ep["type"] == "qcm_multi":
                if not isinstance(ep.get("ok"), list) or not ep["ok"]:
                    ok_struct = False
                else:
                    if any(k < 0 or k >= len(ep["props"]) for k in ep["ok"]):
                        ok_struct = False
                if not ep.get("just"):
                    ok_struct = False
            else:  # court / exercice
                if not ep.get("q") or not ep.get("corr"):
                    ok_struct = False
                has_ex = True
        check(crit, ok_struct, f"[{tag}] structure de chaque épreuve valide")
        check(crit, has_ex, f"[{tag}] au moins un exercice/court présent")
        check(crit, abs(somme - exam["total"]) < 1e-9,
              f"[{tag}] somme des points = total ({somme} vs {exam['total']})")

    # PDF générés
    expected = [f"{PREFIX}_CC1_Sujet.pdf", f"{PREFIX}_CC1_Corrige.pdf",
                f"{PREFIX}_ExamenFinal_Sujet.pdf", f"{PREFIX}_ExamenFinal_Corrige.pdf"]
    for f in expected:
        p = os.path.join(evaldir, f)
        check(crit, os.path.exists(p) and os.path.getsize(p) > 5000,
              f"PDF généré et non vide : {f}",
              f"{os.path.getsize(p)} octets" if os.path.exists(p) else "absent")
    return sum(1 for c in crit if c[0]), len(crit), crit


def main():
    ap = argparse.ArgumentParser(description="Audit des épreuves d.évaluation du Module 2")
    ap.add_argument("--evaldir", default=os.path.join(HERE, "..", "eval"))
    a = ap.parse_args()
    ed = os.path.abspath(a.evaldir)
    ok, total, crit = audit(ed)
    print(f"[Module 1] Audit des épreuves d'évaluation")
    for cond, label, detail in crit:
        print(f"  [{'OK' if cond else 'KO'}] {label}" + (f" — {detail}" if detail else ""))
    print(f"Bilan : {ok}/{total} critères conformes.")
    md = ["# Audit des épreuves d'évaluation — Module 1", "",
          f"*Bilan : **{ok}/{total}** critères conformes.*", "",
          "| Critère | État | Détail |", "| --- | --- | --- |"]
    for cond, label, detail in crit:
        md.append(f"| {label} | {'✅' if cond else '❌'} | {detail} |")
    with open(os.path.join(HERE, "..", "audit", "audit_eval_bilan.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print("Rapport : audit/audit_eval_bilan.md")


if __name__ == "__main__":
    main()
