#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 2 — CENTRIFUGATION ET FRACTIONNEMENT CELLULAIRE  (L3 Techniques de laboratoire, 20 h)
 Script 1/5 : GENERATEUR DE FIGURES SCIENTIFIQUES
-----------------------------------------------------------------------------
 Produit 12 planches (PNG 300 dpi + SVG) consommées par docx, pptx, html, audit.
 Dépendances : matplotlib >= 3.5, numpy >= 1.21
 Usage       : python3 figures_module2.py [--outdir ../figures]
=============================================================================
"""
from __future__ import annotations

import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch, Rectangle

# ---------------------------------------------------------------------------
# CHARTE GRAPHIQUE (identique au module 3/4)
# ---------------------------------------------------------------------------
NAVY = "#003366"
BLUE = "#1f77b4"
LBLUE = "#E8F4FD"
GREEN = "#2e7d32"
LGREEN = "#E8F5E9"
AMBER = "#f9a825"
LAMBER = "#FFF8E1"
RED = "#c62828"
LRED = "#FDECEA"
GREY = "#555555"
PURPLE = "#6a1b9a"
ORANGE = "#E65100"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 12,
    "axes.titleweight": "bold",
    "axes.labelsize": 11,
    "axes.edgecolor": "#333333",
    "axes.linewidth": 1.0,
    "figure.dpi": 110,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "legend.frameon": True,
    "legend.framealpha": 0.92,
    "mathtext.fontset": "dejavusans",
})

FIGS: dict[str, str] = {}


def _save(fig, outdir, name, caption):
    fig.savefig(os.path.join(outdir, f"{name}.png"))
    try:
        fig.savefig(os.path.join(outdir, f"{name}.svg"))
    except Exception:
        pass
    plt.close(fig)
    FIGS[name] = caption
    print(f"  [OK] {name}.png   — {caption}")


def _box(ax, x, y, w, h, label, fc, ec=NAVY, fs=9, tc="black", lw=1.6):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.01,rounding_size=0.02",
                                fc=fc, ec=ec, lw=lw, zorder=2))
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
            fontsize=fs, color=tc, zorder=3, linespacing=1.35)


def _arrow(ax, p1, p2, color=NAVY, lw=1.8, style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle=style, mutation_scale=14,
                                 color=color, lw=lw, linestyle=ls, zorder=4))


def _mktable(ax, head, rows, widths, fs=8.0, title=None):
    ax.axis("off")
    tb = ax.table(cellText=rows, colLabels=head, cellLoc="left", loc="center", colWidths=widths)
    tb.auto_set_font_size(False)
    tb.set_fontsize(fs)
    tb.scale(1, 1.5)
    for (r, c), cell in tb.get_celld().items():
        cell.set_edgecolor("#B0BEC5")
        if r == 0:
            cell.set_facecolor(NAVY)
            cell.set_text_props(color="white", fontweight="bold")
        elif r % 2 == 0:
            cell.set_facecolor("#F5F9FC")
    if title:
        ax.set_title(title, color=NAVY, fontsize=10.5)
    return tb


# =============================================================================
# FIG 1 — Principe de la centrifugation
# =============================================================================

# =============================================================================
# FIG 1 — Pictogrammes CLP
# =============================================================================
def fig01_securite_pictogrammes(outdir):
    fig, ax = plt.subplots(figsize=(12.6, 6.4))
    ax.set_xlim(0, 10); ax.set_ylim(0, 7); ax.axis("off")
    ax.set_title("Figure 1 — Pictogrammes de danger CLP (neuf symboles)", fontsize=12.5,
                 fontweight="bold", color=NAVY)
    pics = [
        ("Explosif", RED, "GHS01"), ("Inflammable", ORANGE, "GHS02"),
        ("Comburant", ORANGE, "GHS03"), ("Gaz sous pression", BLUE, "GHS04"),
        ("Corrosif", RED, "GHS05"), ("Toxique", PURPLE, "GHS06"),
        ("Dangereux santé", AMBER, "GHS07"), ("Nocif env.", GREEN, "GHS09"),
        ("Gravement nocif", PURPLE, "GHS06"),
    ]
    for i, (lab, c, code) in enumerate(pics):
        x = (i % 5) * 2.0 + 0.2
        y = 5.0 if i < 5 else 2.2
        ax.add_patch(Rectangle((x, y), 1.5, 1.5, fc="white", ec=c, lw=2.4))
        ax.text(x + 0.75, y + 0.75, code, ha="center", va="center", fontsize=9,
                color=c, fontweight="bold")
        ax.text(x + 0.75, y - 0.25, lab, ha="center", va="top", fontsize=8)
    ax.text(5, 0.4, "Lire avant manipulation · mention de danger (H) + conseil de prudence (P)",
            ha="center", fontsize=8, style="italic", color=GREY)
    _save(fig, outdir, "fig01_securite_pictogrammes",
          "Neuf pictogrammes CLP : explosif, inflammable, comburant, gaz, corrosif, toxique, santé, environnement, gravement nocif.")


# =============================================================================
# FIG 2 — Zonage du laboratoire
# =============================================================================
def fig02_zonage_laboratoire(outdir):
    fig, ax = plt.subplots(figsize=(12.6, 5.6))
    ax.set_xlim(0, 12); ax.set_ylim(0, 8); ax.axis("off")
    ax.set_title("Figure 2 — Zonage et circulation du laboratoire", fontsize=12.5,
                 fontweight="bold", color=NAVY)
    zones = [("Zone sale\n(entrée, effets)", 0.2, 5.3, LRED),
             ("Paillasse\ntechnique", 3.2, 5.3, LBLUE),
             ("Hotte à gaz\n(protection opérateur)", 6.4, 5.3, LAMBER),
             ("Zone protégée\n(flux laminaire)", 9.6, 5.3, LGREEN),
             ("Rejet\n(éviers, bacs)", 3.2, 1.5, LGREEN)]
    for lab, x, y, c in zones:
        ax.add_patch(Rectangle((x, y), 2.6, 2.4, fc=c, ec=NAVY, lw=1.6))
        ax.text(x + 1.3, y + 1.2, lab, ha="center", va="center", fontsize=8.5)
    arrows = [((2.8, 6.5), (3.2, 6.5)), ((5.8, 6.5), (6.4, 6.5)), ((9.0, 6.5), (9.6, 6.5)),
             ((4.5, 5.3), (4.5, 3.9)), ((4.5, 3.9), (4.5, 3.9))]
    ax.annotate("", xy=(3.2, 6.5), xytext=(2.8, 6.5), arrowprops=dict(arrowstyle="->", color=GREY))
    ax.annotate("", xy=(6.4, 6.5), xytext=(5.8, 6.5), arrowprops=dict(arrowstyle="->", color=GREY))
    ax.annotate("", xy=(9.6, 6.5), xytext=(9.0, 6.5), arrowprops=dict(arrowstyle="->", color=GREY))
    ax.annotate("", xy=(3.2, 3.9), xytext=(3.2, 5.2), arrowprops=dict(arrowstyle="->", color=GREY))
    ax.text(6, 1.0, "Flux : sale → technique → protégée → rejet. Jamais revenir en arrière avec le même matériel.",
            ha="center", fontsize=8.5, style="italic", color=NAVY)
    _save(fig, outdir, "fig02_zonage_laboratoire",
          "Circulation organisée par zones ; la hotte à gaz protège l'opérateur, le flux laminaire l'échantillon.")


# =============================================================================
# FIG 3 — Performances métrologiques
# =============================================================================
def fig03_metrologie_performances(outdir):
    fig, ax = plt.subplots(figsize=(12.6, 5.0))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    ax.set_title("Figure 3 — Fidélité, justesse, exactitude", fontsize=12.5,
                 fontweight="bold", color=NAVY)
    # target centre = valeur vraie
    cx, cy = 5, 5
    for r, c in [(4.4, "#cccccc"), (3.0, "#dddddd"), (1.8, "#eeeeee")]:
        ax.add_patch(plt.Circle((cx, cy), r, fc="none", ec=c, lw=1.5))
    ax.scatter([5, 5, 5], [5, 5, 5], color=NAVY, s=40, marker="*", zorder=5)
    # groupes
    ax.scatter([3.2, 2.8, 3.5, 3.0], [6.4, 6.8, 5.9, 6.1], color=RED, s=30)        # fidele non juste
    ax.scatter([5.1, 4.9, 5.0, 5.2], [4.9, 5.1, 5.0, 4.8], color=GREEN, s=30)      # exact
    ax.scatter([7.2, 7.6, 7.0, 7.4], [3.0, 2.6, 3.4, 2.8], color=BLUE, s=30)       # disperse
    ax.text(cx, 9.4, "Valeur de référence ★", ha="center", fontsize=9, color=NAVY, fontweight="bold")
    ax.annotate("Fidèle mais NON juste\n(biais constant)", xy=(3.2, 6.4), xytext=(0.2, 8.6),
                fontsize=8, color=RED, arrowprops=dict(arrowstyle="->", color=RED))
    ax.annotate("Exacte\n(fidèle + juste)", xy=(5.0, 5.0), xytext=(1.0, 1.2),
                fontsize=8, color=GREEN, arrowprops=dict(arrowstyle="->", color=GREEN))
    ax.annotate("Non fidèle\n(dispersée)", xy=(7.2, 3.0), xytext=(8.0, 1.2),
                fontsize=8, color=BLUE, arrowprops=dict(arrowstyle="->", color=BLUE))
    _save(fig, outdir, "fig03_metrologie_performances",
          "La justesse = écart à la vérité ; la fidélité = dispersion ; l'exactitude réunit les deux.")


# =============================================================================
# FIG 4 — Verrerie classe A vs B
# =============================================================================
def fig04_verrerie_classes(outdir):
    fig = plt.figure(figsize=(12.6, 5.4))
    gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.3], wspace=0.28)
    ax = fig.add_subplot(gs[0, 0]); ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    ax.set_title("(a) Aspect et marquage", fontsize=10.5, color=NAVY)
    # classe A
    ax.add_patch(Rectangle((1.5, 2), 1.6, 6, fc="#E1F0FB", ec=BLUE, lw=1.6))
    ax.plot([1.5, 3.1], [6.4, 6.4], color=BLUE, lw=1.5)
    ax.text(2.3, 6.7, "trait de jauge", ha="center", fontsize=7, color=BLUE)
    ax.text(2.3, 1.5, "Classe A : cercle + trait\ncalibrée individuellement", ha="center", fontsize=7.5)
    # classe B
    ax.add_patch(Rectangle((5.5, 2), 1.6, 6, fc="#FFF3E0", ec=AMBER, lw=1.6))
    ax.plot([5.5, 7.1], [6.0, 6.0], color=AMBER, lw=1.5, ls=":")
    ax.text(6.3, 6.3, "trait (B)", ha="center", fontsize=7, color=AMBER)
    ax.text(6.3, 1.5, "Classe B : tolérance double\nusage courant", ha="center", fontsize=7.5)

    ax2 = fig.add_subplot(gs[0, 1])
    head = ["Matériel", "Classe A", "Classe B"]
    rows = [["Fiole 100 mL", "± 0,10 mL", "± 0,20 mL"],
            ["Pipette 10 mL", "± 0,020 mL", "± 0,040 mL"],
            ["Pipette 1 mL", "± 0,007 mL", "± 0,015 mL"],
            ["Burette 25 mL", "± 0,03 mL", "± 0,06 mL"]]
    _mktable(ax2, head, rows, [0.36, 0.32, 0.32], 9.0, "(b) Tolérances comparées")
    _save(fig, outdir, "fig04_verrerie_classes",
          "La classe A est calibrée et précise ; elle est obligatoire en dosage quantitatif.")


# =============================================================================
# FIG 5 — Préparation d'une solution
# =============================================================================
def fig05_preparation_solution(outdir):
    fig, ax = plt.subplots(figsize=(12.6, 5.2))
    ax.set_xlim(0, 12); ax.set_ylim(0, 8); ax.axis("off")
    ax.set_title("Figure 5 — Mise en solution : dissoudre puis compléter au trait", fontsize=12.5,
                 fontweight="bold", color=NAVY)
    # beaker
    ax.add_patch(Rectangle((0.5, 1), 3.0, 4.0, fc="#E1F0FB", ec=BLUE, lw=1.6))
    ax.text(2.0, 2.0, "solvant + soluté", ha="center", fontsize=8, color=BLUE)
    ax.text(2.0, 1.2, "agiter", ha="center", fontsize=7, style="italic")
    _arrow(ax, (3.5, 3.0), (5.5, 3.0), NAVY, 2)
    # flask
    ax.add_patch(Rectangle((5.5, 1), 2.2, 5.0, fc="#E1F0FB", ec=BLUE, lw=1.6))
    ax.add_patch(Rectangle((6.4, 6.0, ), 0.4, 1.0, fc="#E1F0FB", ec=BLUE, lw=1.6))
    ax.plot([5.5, 7.7], [5.3, 5.3], color=BLUE, lw=2)
    ax.text(6.6, 5.6, "compléter au trait (20 °C)", ha="center", fontsize=7.5, color=BLUE)
    ax.text(6.6, 1.0, "fiole jaugée", ha="center", fontsize=8)
    _arrow(ax, (7.7, 3.5), (9.6, 3.5), NAVY, 2)
    ax.add_patch(Rectangle((9.6, 1.5), 2.0, 4.5, fc=LBLUE, ec=NAVY, lw=1.6))
    ax.text(10.6, 3.6, "C = n / V\nn = m / M", ha="center", fontsize=9, color=NAVY)
    ax.text(10.6, 1.0, "concentration", ha="center", fontsize=8)
    ax.text(6.0, 7.4, "Le volume n'est PAS additif : on complète APRÈS dissolution.",
            ha="center", fontsize=8.5, style="italic", color=RED)
    _save(fig, outdir, "fig05_preparation_solution",
          "Dissoudre dans un volume partiel, homogénéiser, puis compléter exactement au trait à 20 °C.")


# =============================================================================
# FIG 6 — Dilution C1V1 = C2V2
# =============================================================================
def fig06_dilution_C1V1(outdir):
    fig, ax = plt.subplots(figsize=(12.6, 4.8))
    ax.set_xlim(0, 12); ax.set_ylim(0, 8); ax.axis("off")
    ax.set_title("Figure 6 — Relation fondamentale de la dilution", fontsize=12.5,
                 fontweight="bold", color=NAVY)
    ax.add_patch(Rectangle((0.5, 1.5), 3.0, 4.5, fc=LAMBER, ec=AMBER, lw=1.6))
    ax.text(2.0, 5.0, "Stock C₁", ha="center", fontsize=9, color=AMBER, fontweight="bold")
    ax.text(2.0, 3.6, "prélever V₁", ha="center", fontsize=8)
    ax.text(2.0, 2.6, "ex. 1 mL", ha="center", fontsize=8)
    _arrow(ax, (3.5, 3.75), (5.5, 3.75), NAVY, 2)
    ax.add_patch(Rectangle((5.5, 1.5), 3.0, 4.5, fc=LBLUE, ec=BLUE, lw=1.6))
    ax.text(7.0, 5.0, "Final C₂", ha="center", fontsize=9, color=BLUE, fontweight="bold")
    ax.text(7.0, 3.6, "compléter à V₂", ha="center", fontsize=8)
    ax.text(7.0, 2.6, "ex. 10 mL (1+9)", ha="center", fontsize=8)
    ax.text(7.0, 1.9, "F = V₂/V₁ = 10", ha="center", fontsize=8, color=NAVY)
    _arrow(ax, (8.5, 3.75), (10.0, 3.75), NAVY, 2)
    ax.text(11.0, 4.2, "C₁·V₁", ha="center", fontsize=11, color=NAVY, fontweight="bold")
    ax.text(11.0, 3.4, "=", ha="center", fontsize=14)
    ax.text(11.0, 2.6, "C₂·V₂", ha="center", fontsize=11, color=NAVY, fontweight="bold")
    _save(fig, outdir, "fig06_dilution_C1V1",
          "C₁·V₁ = C₂·V₂ : la quantité de matière est conservée ; F = V₂/V₁ = C₁/C₂.")


# =============================================================================
# FIG 7 — Dilution en série
# =============================================================================
def fig07_dilution_successive(outdir):
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12.6, 4.8))
    ax.set_xlim(0, 12); ax.set_ylim(0, 6); ax.axis("off")
    ax.set_title("(a) Cascade de dilutions", fontsize=10.5, color=NAVY)
    xs = [0.5, 3.3, 6.1, 8.9]
    labs = ["Stock\nC", "1/10\nC/10", "1/100\nC/100", "1/1000\nC/1000"]
    facs = ["", "×10⁻¹", "×10⁻²", "×10⁻¹"]
    for i, (x, l) in enumerate(zip(xs, labs)):
        ax.add_patch(Rectangle((x, 1.5), 2.2, 3.0, fc=LBLUE, ec=BLUE, lw=1.4))
        ax.text(x + 1.1, 3.5, l, ha="center", fontsize=8.5)
        if i < 3:
            ax.text(x + 1.1, 1.1, facs[i+1], ha="center", fontsize=7.5, color=AMBER)
            _arrow(ax, (x + 2.2, 3.0), (x + 3.3, 3.0), NAVY, 1.6)
    ax.text(6, 0.4, "F_total = 10⁻¹ × 10⁻² × 10⁻¹ = 10⁻⁴", ha="center", fontsize=8.5, color=NAVY)
    # cumulative error
    f = np.arange(1, 6)
    ax2.plot(f, np.sqrt(f) * 1.0, "o-", color=GREEN, lw=2)
    ax2.set_xlabel("nombre d'étages de dilution")
    ax2.set_ylabel("incertitude relative cumulée (%)")
    ax2.set_title("(b) Erreur cumulée (1 %/étage)", fontsize=10.5, color=NAVY)
    ax2.grid(alpha=0.25, ls=":")
    _save(fig, outdir, "fig07_dilution_successive",
          "Série = produit des facteurs d'étage ; l'incertitude se cumule (racine des carrés).")


# =============================================================================
# FIG 8 — Étalonnage
# =============================================================================
def fig08_etallonage(outdir):
    fig, ax = plt.subplots(figsize=(12.6, 5.0))
    c = np.linspace(0, 100, 50)
    A = 0.025 * c + 0.001
    noise = np.random.default_rng(2).normal(0, 0.004, len(c))
    ax.plot(c, A + noise, ".", color=BLUE, ms=4, label="étalons mesurés")
    ax.plot(c, 0.025 * c + 0.001, color=NAVY, lw=2.4, label="droite d'étalonnage A = 0,025·c + 0,001")
    pts = np.array([0, 25, 50, 75, 100])
    ax.plot(pts, 0.025 * pts + 0.001, "s", color=AMBER, ms=7)
    ax.axhline(0, color=GREY, lw=0.8)
    # unknown
    ax.scatter([60], [0.301], color=RED, s=80, marker="X", zorder=6, label="inconnu (A=0,301)")
    ax.set_xlabel("concentration c (mg/L)")
    ax.set_ylabel("absorbance A")
    ax.set_title("Figure 8 — Gamme d'étalonnage et lecture de l'inconnu", fontsize=12.5,
                 fontweight="bold", color=NAVY)
    ax.legend(fontsize=8, loc="upper left")
    ax.grid(alpha=0.22, ls=":")
    ax.text(0.98, 0.04, "c = (A − ordonnée) / pente  →  0,300/0,025 = 12 mg/L (× facteur dilution)",
             transform=ax.transAxes, ha="right", fontsize=8, color=RED)
    _save(fig, outdir, "fig08_etallonage",
          "5 à 7 étalons + blanc + témoin ; droite A=f(c), R² ≥ 0,998 ; l'inconnu se lit sur la droite.")


# =============================================================================
# FIG 9 — Beer-Lambert
# =============================================================================
def fig09_beer_lambert(outdir):
    fig, ax = plt.subplots(figsize=(12.6, 4.6))
    c = np.linspace(0, 1, 100)
    ax.plot(c, 2.5 * c, color=NAVY, lw=2.4)
    ax.fill_between(c, 2.5 * c, alpha=0.12, color=LBLUE)
    ax.axvspan(0.7, 1.0, color=RED, alpha=0.12)
    ax.text(0.85, 2.0, "saturation\n(hors loi)", ha="center", fontsize=7.5, color=RED)
    ax.set_xlabel("concentration c (mol/L)")
    ax.set_ylabel("absorbance A")
    ax.set_title("Figure 9 — Loi de Beer-Lambert : A = ε·l·c (domaine linéaire)", fontsize=12.5,
                 fontweight="bold", color=NAVY)
    ax.grid(alpha=0.22, ls=":")
    ax.text(0.5, 1.0, "A = ε·l·c   ·   pente = ε·l", fontsize=9, color=BLUE)
    _save(fig, outdir, "fig09_beer_lambert",
          "A proportionnelle à c dans le domaine linéaire (R² ≥ 0,998) ; la loi sature au-delà.")


# =============================================================================
# FIG 10 — Incertitude
# =============================================================================
def fig10_incertitude(outdir):
    fig, ax = plt.subplots(figsize=(12.6, 4.6))
    comp = ["u balance\n0,5 mg", "u pipette\n1,0 mg", "u réactif\n0,3 mg"]
    vals = [0.5, 1.0, 0.3]
    ax.bar(comp, [v**2 for v in vals], color=[BLUE, GREEN, AMBER], alpha=0.8)
    ax.set_ylabel("contribution au carré (u²)")
    ax.set_title("Figure 10 — Combinaison quadratique des incertitudes", fontsize=12.5,
                 fontweight="bold", color=NAVY)
    uc = (0.5**2 + 1.0**2 + 0.3**2) ** 0.5
    U = 2 * uc
    ax.text(0.5, 1.1, f"u_c = √(Σu²) = {uc:.2f} mg", fontsize=9, color=NAVY)
    ax.text(1.3, 1.6, f"U = k·u_c = 2×{uc:.2f} = {U:.2f} mg", fontsize=9, color=RED)
    ax.grid(alpha=0.22, ls=":", axis="y")
    _save(fig, outdir, "fig10_incertitude",
          "Les composantes indépendantes se combinent quadratiquement ; U = k·u_c (k = 2 ≈ 95 %).")


# =============================================================================
# FIG 11 — Déchets
# =============================================================================
def fig11_dechets(outdir):
    fig, ax = plt.subplots(figsize=(12.6, 5.0))
    ax.set_xlim(0, 12); ax.set_ylim(0, 6); ax.axis("off")
    ax.set_title("Figure 11 — Filières de tri des déchets de laboratoire", fontsize=12.5,
                 fontweight="bold", color=NAVY)
    bins = [("Acides", RED), ("Bases", PURPLE), ("Solvants", ORANGE),
            ("Biologique (DASRI)", GREEN), ("Verre cassé", BLUE), ("Chimique solide", AMBER)]
    for i, (lab, c) in enumerate(bins):
        x = (i % 3) * 4.0 + 0.4
        y = 4.0 if i < 3 else 1.2
        ax.add_patch(Rectangle((x, y), 3.2, 2.4, fc="white", ec=c, lw=2.2))
        ax.text(x + 1.6, y + 1.2, lab, ha="center", va="center", fontsize=9, color=c, fontweight="bold")
    ax.text(6, 0.4, "Chaque déchet à sa filière dès la manipulation. Rejet à l'évier interdit sans neutralisation.",
            ha="center", fontsize=8.5, style="italic", color=GREY)
    _save(fig, outdir, "fig11_dechets",
          "Tri dès la manipulation : acides, bases, solvants, biologique, verre, solides chimiques.")


# =============================================================================
# FIG 12 — Arbre de conduite à tenir
# =============================================================================
def fig12_arbre_securite(outdir):
    fig, ax = plt.subplots(figsize=(13.2, 6.0))
    ax.set_xlim(0, 12); ax.set_ylim(0, 10); ax.axis("off")
    ax.set_title("Figure 12 — Conduite à tenir (PUI) face à un incident", fontsize=12.5,
                 fontweight="bold", color=NAVY)

    def node(x, y, w, h, t, c, tc="white", fs=8):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.3",
                                    fc=c, ec="black", lw=1))
        ax.text(x + w/2, y + h/2, t, ha="center", va="center", fontsize=fs, color=tc, linespacing=1.1)

    node(4.4, 8.6, 3.2, 1.1, "INCIDENT AU LABO", NAVY)
    node(4.4, 6.7, 3.2, 1.0, "Alerter + isoler la zone", AMBER, fs=8)
    node(0.5, 4.4, 3.4, 1.4, "Projection cutanée\n→ laver 15 min à l'eau", BLUE)
    node(4.4, 4.4, 3.4, 1.4, "Projection oculaire\n→ lave-œil 15 min, écarter paupières", RED)
    node(8.3, 4.4, 3.4, 1.4, "Fuite / déversement\n→ neutraliser, ventiler", GREEN)
    node(1.0, 1.8, 4.0, 1.2, "Secourir + déclarer\nsuivre PUI", NAVY)
    node(7.0, 1.8, 4.0, 1.2, "Consigner dans le\ncahier + fiche d'incident", PURPLE)
    for (x1, y1, x2, y2) in [(6.0, 8.6, 6.0, 7.7), (6.0, 6.7, 2.2, 5.8),
                              (6.0, 6.7, 6.1, 5.8), (6.0, 6.7, 10.0, 5.8),
                              (2.2, 4.4, 3.0, 3.0), (10.0, 4.4, 9.0, 3.0)]:
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", color=GREY, lw=1.3))
    _save(fig, outdir, "fig12_arbre_securite",
          "PUI : alerter, isoler, secourir, déclarer ; laver abondamment ; consigner dans le cahier.")


# =============================================================================
BUILDERS = [fig01_securite_pictogrammes, fig02_zonage_laboratoire, fig03_metrologie_performances,
            fig04_verrerie_classes, fig05_preparation_solution, fig06_dilution_C1V1,
            fig07_dilution_successive, fig08_etallonage, fig09_beer_lambert, fig10_incertitude,
            fig11_dechets, fig12_arbre_securite]


def build_all(outdir: str) -> dict[str, str]:
    os.makedirs(outdir, exist_ok=True)
    print(f"[Module 1] Génération de {len(BUILDERS)} planches dans {outdir}")
    for f in BUILDERS:
        f(outdir)
    print(f"[Module 1] Terminé : {len(FIGS)} figures.")
    return FIGS


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Figures du Module 1 — Sécurité, métrologie, solutions")
    here = os.path.dirname(os.path.abspath(__file__))
    p.add_argument("--outdir", default=os.path.join(here, "..", "figures"))
    a = p.parse_args()
    build_all(os.path.abspath(a.outdir))
