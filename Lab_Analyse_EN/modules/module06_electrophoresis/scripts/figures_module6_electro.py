#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 6 — TECHNIQUES D'ELECTROPHORESE  (L3 Techniques de laboratoire)
 Script 1/5 : GENERATEUR DE FIGURES SCIENTIFIQUES
-----------------------------------------------------------------------------
 Produit 12 planches (PNG 300 dpi + SVG) utilisees par les scripts DOCX,
 PPTX et par la version HTML interactive.
 Charte : bleu marine #003366, accent violet electrophorese #6a1b9a.
 Les planches utilisent des gridspec explicites afin qu'aucun libelle ne
 chevauche un autre element et qu'aucun texte ne soit tronque.
 Dependances : matplotlib >= 3.5, numpy >= 1.21
 Usage       : python3 figures_module6_electro.py [--outdir ../figures]
=============================================================================
"""
from __future__ import annotations

import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import (Circle, Ellipse, FancyArrowPatch, FancyBboxPatch,
                                Polygon, Rectangle, Wedge)

# ----------------------------------------------------------------------------
# CHARTE GRAPHIQUE COMMUNE (identique a la charte DOCX/PPTX du module 6)
# ----------------------------------------------------------------------------
NAVY = "#003366"       # bleu marine — couleur principale du module
LNAVY = "#E8F1FA"
PURPLE = "#6a1b9a"     # accent electrophorese
LPURPLE = "#F3E5F5"
TEAL = "#00796b"
GREEN = "#2e7d32"
LGREEN = "#E8F5E9"
AMBER = "#f9a825"
LAMBER = "#FFF8E1"
RED = "#a02c2c"        # rouge sobre des corriges
LRED = "#FBE9E9"
GREY = "#555555"
BLUE = "#1f6fb4"
ORANGE = "#e07b26"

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

FIGS: dict[str, str] = {}   # nom_fichier -> legende


def _save(fig, outdir: str, name: str, caption: str) -> str:
    png = os.path.join(outdir, f"{name}.png")
    fig.savefig(png)
    try:
        fig.savefig(os.path.join(outdir, f"{name}.svg"))
    except Exception:
        pass
    plt.close(fig)
    FIGS[name] = caption
    print(f"  [OK] {name}.png   — {caption}")
    return png


def _box(ax, x, y, w, h, label, fc, ec=NAVY, fs=9, tc="black", rad=0.02, lw=1.6):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle=f"round,pad=0.01,rounding_size={rad}",
                                fc=fc, ec=ec, lw=lw, zorder=2))
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
            fontsize=fs, color=tc, zorder=3, linespacing=1.35)


def _arrow(ax, p1, p2, color=NAVY, lw=1.8, style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle=style, mutation_scale=14,
                                 color=color, lw=lw, linestyle=ls, zorder=4))


def _table(ax, head, rows, colw, title, fs=8.0):
    tb = ax.table(cellText=rows, colLabels=head, cellLoc="left", loc="center",
                  colWidths=colw)
    tb.auto_set_font_size(False)
    tb.set_fontsize(fs)
    tb.scale(1, 1.75)
    for (r, c), cell in tb.get_celld().items():
        cell.set_edgecolor("#B0BEC5")
        if r == 0:
            cell.set_facecolor(NAVY)
            cell.set_text_props(color="white", fontweight="bold")
        elif r % 2 == 0:
            cell.set_facecolor("#F2F6FA")
    if title:
        ax.set_title(title, color=NAVY, fontsize=10.5)
    return tb


def _lane(ax, x, w, bands, ymax, color="#222222", label=None):
    """Dessine une piste de gel avec ses bandes (liste de (y, intensite))."""
    ax.add_patch(Rectangle((x, 0), w, ymax, fc="#f7f9fb", ec="#B0BEC5", lw=0.8, zorder=1))
    for y, inten in bands:
        h = 0.014 * ymax * (0.6 + 0.9 * inten)
        ax.add_patch(Rectangle((x + 0.06 * w, y - h / 2), w * 0.88, h,
                               fc=color, ec="none", alpha=min(1.0, 0.35 + 0.65 * inten),
                               zorder=3))
    if label:
        ax.text(x + w / 2, ymax * 1.02, label, ha="center", va="bottom",
                fontsize=8.0, color=NAVY, fontweight="bold")


# =============================================================================
# FIG 1 — Principe general de l'electrophorese
# =============================================================================
def fig01_principe_electrophorese(outdir):
    fig = plt.figure(figsize=(13.2, 7.1))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.05, 1.0], width_ratios=[1.25, 1.0],
                          hspace=0.38, wspace=0.22,
                          left=0.05, right=0.98, top=0.885, bottom=0.075)

    # ---------------------------------------------------- (a) schema de la cuve
    ax = fig.add_subplot(gs[0, :])
    ax.set_xlim(0, 12); ax.set_ylim(0, 4.3); ax.axis("off")
    ax.set_title("(a) Migration différentielle dans un champ électrique",
                 color=NAVY, fontsize=11, pad=10, loc="left")

    ax.add_patch(FancyBboxPatch((0.5, 0.5), 11.0, 2.6,
                                boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc="#EAF2FB", ec=NAVY, lw=2.0, zorder=1))
    ax.add_patch(Rectangle((0.72, 0.75), 0.20, 2.1, fc="#222222", ec="none", zorder=3))
    ax.add_patch(Rectangle((11.08, 0.75), 0.20, 2.1, fc=RED, ec="none", zorder=3))
    ax.text(0.82, 3.22, "CATHODE (−)", ha="center", fontsize=9.5, color="#222222",
            fontweight="bold")
    ax.text(11.18, 3.22, "ANODE (+)", ha="center", fontsize=9.5, color=RED, fontweight="bold")

    ax.add_patch(Rectangle((1.6, 1.0), 8.6, 1.6, fc="#FAFBFC", ec="#9AA5B1", lw=1.2, zorder=2))
    for yy in (2.30, 1.70, 1.10):
        ax.add_patch(Rectangle((1.72, yy - 0.16), 0.34, 0.32, fc="#D5DEE8",
                               ec="#7A8794", lw=0.8, zorder=3))

    esp = [(2.30, 6.7, "#c62828", "petite, très chargée — μ élevée"),
           (1.70, 5.1, PURPLE, "intermédiaire"),
           (1.10, 3.5, TEAL, "grande, peu chargée — μ faible")]
    for y, xend, col, lab in esp:
        _arrow(ax, (2.15, y), (xend, y), color=col, lw=2.4)
        ax.add_patch(Ellipse((xend + 0.26, y), 0.42, 0.25, fc=col, ec="white", lw=1.0, zorder=5))
        ax.text(xend + 0.58, y, lab, va="center", ha="left", fontsize=8.6, color=col)

    ax.text(6.0, 0.70, "sens de migration des anions  →", ha="center", fontsize=9,
            color=NAVY, style="italic")
    ax.text(6.0, 3.85, "v = q·E / (6πηr)          μ = v/E = q/(6πηr)", ha="center",
            fontsize=13, color=NAVY, fontweight="bold")

    # --------------------------------------------------- (b) bilan des forces
    ax2 = fig.add_subplot(gs[1, 0])
    ax2.set_xlim(0, 10); ax2.set_ylim(0, 5.4); ax2.axis("off")
    ax2.set_title("(b) Bilan des forces en régime permanent", color=NAVY, fontsize=10.5,
                  pad=8, loc="left")

    ax2.add_patch(Circle((5.0, 2.9), 0.82, fc=LPURPLE, ec=PURPLE, lw=2.2, zorder=3))
    ax2.text(5.0, 2.9, "q\nr", ha="center", va="center", fontsize=12, color=PURPLE,
             fontweight="bold", linespacing=1.1)
    _arrow(ax2, (5.9, 2.9), (8.7, 2.9), color=RED, lw=3.0)
    ax2.text(7.30, 3.38, "$F_{elec} = qE$", ha="center", fontsize=11.5, color=RED,
             fontweight="bold")
    _arrow(ax2, (4.1, 2.9), (1.3, 2.9), color=BLUE, lw=3.0)
    ax2.text(2.70, 3.38, "$F_{frot} = 6\\pi\\eta r v$", ha="center", fontsize=11.5,
             color=BLUE, fontweight="bold")
    ax2.text(5.0, 1.42, "À l'équilibre :  $qE = 6\\pi\\eta r v$", ha="center", fontsize=11,
             color=NAVY)
    ax2.text(5.0, 0.50, "$v = qE\\,/\\,(6\\pi\\eta r)$", ha="center",
             fontsize=13.5, color=NAVY, fontweight="bold")
    ax2.text(5.0, 4.85, "Régime permanent atteint en moins d'une microseconde", ha="center",
             fontsize=8.6, color=GREY, style="italic")

    # ------------------------------------------ (c) mobilite vs charge/taille
    ax3 = fig.add_subplot(gs[1, 1])
    r = np.linspace(1.0, 8.0, 200)
    for q, col, lab in ((1, TEAL, "q = 1 e"), (3, PURPLE, "q = 3 e"), (6, RED, "q = 6 e")):
        mu = q * 1.602e-19 / (6 * np.pi * 1.002e-3 * r * 1e-9) * 1e9
        ax3.plot(r, mu, lw=2.2, color=col, label=lab)
    ax3.set_xlabel("Rayon de Stokes r (nm)")
    ax3.set_ylabel("μ (10⁻⁹ m²·V⁻¹·s⁻¹)")
    ax3.set_title("(c) Effet de la charge et du rayon", color=NAVY,
                  fontsize=10.5, pad=8, loc="left")
    ax3.grid(alpha=0.28, ls=":")
    ax3.legend(fontsize=8.6, loc="upper right")
    ax3.set_ylim(0, 30)

    fig.suptitle("Figure 1 — Principe de l'électrophorèse : forces, vitesse de migration et "
                 "mobilité électrophorétique",
                 fontsize=13, fontweight="bold", color=NAVY, y=0.972)
    return _save(fig, outdir, "fig01_principe_electrophorese",
                 "Principe de l'électrophorèse : migration différentielle, bilan des forces "
                 "qE = 6πηrv et mobilité électrophorétique.")


# =============================================================================
# FIG 2 — Tamisage moleculaire et regimes de migration
# =============================================================================
def fig02_forces_mobilite(outdir):
    fig = plt.figure(figsize=(13.6, 6.7))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.05, 1.0, 1.05], wspace=0.30,
                          left=0.05, right=0.985, top=0.855, bottom=0.115)

    # ------------------------------------------------ (a) regimes de migration
    ax = fig.add_subplot(gs[0, 0])
    ax.set_xlim(0, 10.4); ax.set_ylim(0, 10.6); ax.axis("off")
    ax.set_title("(a) Les trois régimes de migration", color=NAVY, fontsize=10.5,
                 pad=10, loc="left")

    for yb, lab, col in ((7.4, "OGSTON\nmolécule < pore", TEAL),
                         (4.0, "REPTATION\nmolécule > pore", PURPLE),
                         (0.6, "REPTATION ORIENTÉE\nmolécule ≫ pore", RED)):
        ax.add_patch(Rectangle((0.2, yb), 6.0, 2.6, fc="#FAFBFC", ec="#C5CDD6", lw=1.0))
        for i in range(7):
            for j in range(4):
                ax.add_patch(Circle((0.62 + i * 0.82, yb + 0.42 + j * 0.62), 0.13,
                                    fc="#C9D4DF", ec="none", zorder=2))
        ax.text(6.45, yb + 1.3, lab, va="center", ha="left", fontsize=8.4, color=col,
                fontweight="bold", linespacing=1.35)

    ax.add_patch(Circle((2.0, 8.7), 0.28, fc=TEAL, ec="white", lw=1.0, zorder=5))
    _arrow(ax, (2.4, 8.7), (5.2, 8.7), color=TEAL, lw=2.0)
    t = np.linspace(0, 1, 60)
    ax.plot(1.1 + 3.4 * t, 5.3 + 0.40 * np.sin(9 * np.pi * t), lw=3.0, color=PURPLE,
            solid_capstyle="round", zorder=5)
    _arrow(ax, (4.75, 5.3), (5.7, 5.3), color=PURPLE, lw=2.0)
    ax.plot([1.1, 5.2], [1.9, 1.9], lw=3.4, color=RED, solid_capstyle="round", zorder=5)
    _arrow(ax, (5.35, 1.9), (6.0, 1.9), color=RED, lw=2.0)

    # ------------------------------------- (b) trace de Ferguson
    ax2 = fig.add_subplot(gs[0, 1])
    T = np.linspace(3, 16, 100)
    for KR, mu0, col, lab in ((0.075, 7.5, PURPLE, "Grande (K$_R$ = 0,075)"),
                              (0.040, 7.5, TEAL, "Petite (K$_R$ = 0,040)"),
                              (0.040, 3.2, ORANGE, "Petite, moins chargée")):
        ax2.plot(T, np.log10(mu0) - KR * T, lw=2.3, color=col, label=lab)
    ax2.set_xlabel("Concentration du gel T (% m/v)")
    ax2.set_ylabel("log₁₀ μ  (μ en 10⁻⁵ cm²·V⁻¹·s⁻¹)")
    ax2.set_title("(b) Tracé de Ferguson : charge ou taille ?", color=NAVY, fontsize=10.5,
                  pad=10, loc="left")
    ax2.grid(alpha=0.28, ls=":")
    ax2.legend(fontsize=8.0, loc="lower left")
    ax2.set_ylim(-0.45, 1.35)
    ax2.text(0.97, 0.96, "log μ = log μ₀ − K$_R$·T", transform=ax2.transAxes,
             ha="right", va="top", fontsize=10, color=NAVY, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.35", fc=LNAVY, ec=NAVY, lw=1.2))
    ax2.text(0.97, 0.32, "Même μ₀ ⇒ même rapport q/f\nPentes ≠ ⇒ tailles ≠",
             transform=ax2.transAxes, ha="right", va="bottom", fontsize=7.8, color=GREY,
             linespacing=1.4)

    # ---------------------------- (c) mobilite relative vs taille de l'ADN
    ax3 = fig.add_subplot(gs[0, 2])
    N = np.logspace(2, 6.2, 400)
    mu_rel = 1.0 / (1.0 + (N / 900.0) ** 0.95)
    plateau = mu_rel[np.argmin(np.abs(N - 4.5e4))]
    mu_rel = np.where(N > 4.5e4, plateau * 0.98, mu_rel)
    ax3.semilogx(N, mu_rel, lw=2.6, color=NAVY, zorder=4)
    ax3.axvspan(1e2, 4.5e4, color=LGREEN, alpha=0.55, zorder=0)
    ax3.axvspan(4.5e4, 2e6, color=LRED, alpha=0.55, zorder=0)
    ax3.text(2.0e3, 0.84, "SÉPARATION\npossible", ha="center", fontsize=9.2, color=GREEN,
             fontweight="bold", linespacing=1.35)
    ax3.text(3.2e5, 0.42, "SATURATION\nPFGE requise", ha="center", fontsize=9.2, color=RED,
             fontweight="bold", linespacing=1.35)
    ax3.axvline(4.5e4, color=RED, ls="--", lw=1.6)
    ax3.annotate("≈ 50 kb", xy=(4.5e4, 0.20), xytext=(1.3e5, 0.14), fontsize=8.6, color=RED,
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.3))
    ax3.set_xlabel("Taille du fragment d'ADN (pb)")
    ax3.set_ylabel("Mobilité relative")
    ax3.set_ylim(0, 1.05)
    ax3.set_title("(c) Limite en champ constant", color=NAVY,
                  fontsize=10.5, pad=10, loc="left")
    ax3.grid(alpha=0.25, ls=":", which="both")

    fig.suptitle("Figure 2 — Tamisage moléculaire : régimes de migration, relation de Ferguson "
                 "et limite de taille",
                 fontsize=13, fontweight="bold", color=NAVY, y=0.965)
    return _save(fig, outdir, "fig02_forces_mobilite",
                 "Tamisage moléculaire : régimes d'Ogston, de reptation et de reptation orientée, "
                 "relation de Ferguson et saturation au-delà de 50 kb.")


# =============================================================================
# FIG 3 — Appareillage : cuves horizontale et verticale
# =============================================================================
def fig03_appareillage_cuves(outdir):
    fig = plt.figure(figsize=(13.8, 6.8))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.05, 1.05, 1.0], wspace=0.18,
                          left=0.025, right=0.985, top=0.855, bottom=0.05)

    # ----------------------------------------------- (a) cuve horizontale
    ax = fig.add_subplot(gs[0, 0])
    ax.set_xlim(0, 10); ax.set_ylim(0, 9.8); ax.axis("off")
    ax.set_title("(a) Cuve horizontale « submarine » — agarose", color=NAVY, fontsize=10.5,
                 pad=10, loc="left")

    ax.add_patch(FancyBboxPatch((0.5, 2.2), 9.0, 4.0,
                                boxstyle="round,pad=0.02,rounding_size=0.1",
                                fc="white", ec=NAVY, lw=2.0))
    ax.add_patch(Rectangle((0.62, 2.35), 8.76, 2.6, fc="#DCEBF9", ec="none", alpha=0.85))
    ax.add_patch(Rectangle((2.3, 2.6), 5.4, 1.35, fc="#F5F7F9", ec="#8FA0B0", lw=1.3))
    for i in range(6):
        ax.add_patch(Rectangle((2.55 + i * 0.42, 3.60), 0.24, 0.30, fc="#C3CFDB",
                               ec="#7A8794", lw=0.7))
    ax.text(5.0, 3.10, "gel d'agarose 0,5–3 %", ha="center", fontsize=8.4, color=GREY)
    ax.text(5.0, 4.55, "tampon 3–5 mm au-dessus du gel", ha="center", fontsize=8.0,
            color=BLUE, style="italic")
    ax.add_patch(Rectangle((0.95, 2.5), 0.14, 2.2, fc="#222222", zorder=4))
    ax.add_patch(Rectangle((8.9, 2.5), 0.14, 2.2, fc=RED, zorder=4))
    ax.text(1.02, 1.82, "(−)", ha="center", fontsize=10, fontweight="bold")
    ax.text(8.97, 1.82, "(+)", ha="center", fontsize=10, fontweight="bold", color=RED)
    _arrow(ax, (3.3, 1.95), (7.0, 1.95), color=PURPLE, lw=2.0)
    ax.text(5.15, 1.30, "migration de l'ADN", ha="center", fontsize=8.6, color=PURPLE)
    ax.add_patch(FancyBboxPatch((2.9, 7.1), 4.2, 2.0,
                                boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc="#ECEFF1", ec=NAVY, lw=1.8))
    ax.text(5.0, 8.52, "GÉNÉRATEUR CC", ha="center", fontsize=9.5, color=NAVY,
            fontweight="bold")
    ax.text(5.0, 7.75, "80–150 V · 40–90 mA\ncouvercle de sécurité", ha="center", fontsize=8.2,
            color=GREY, linespacing=1.35)
    ax.plot([3.5, 1.02], [7.1, 4.75], color="#222222", lw=1.6)
    ax.plot([6.5, 8.97], [7.1, 4.75], color=RED, lw=1.6)

    # ----------------------------------------------- (b) cuve verticale
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_xlim(0, 10); ax2.set_ylim(0, 9.8); ax2.axis("off")
    ax2.set_title("(b) Cuve verticale — polyacrylamide (SDS-PAGE)", color=NAVY, fontsize=10.5,
                  pad=10, loc="left")

    ax2.add_patch(FancyBboxPatch((1.0, 0.9), 8.0, 7.0,
                                 boxstyle="round,pad=0.02,rounding_size=0.1",
                                 fc="white", ec=NAVY, lw=2.0))
    ax2.add_patch(Rectangle((1.15, 1.05), 7.7, 3.3, fc="#DCEBF9", ec="none", alpha=0.8))
    ax2.text(5.0, 1.32, "chambre externe (tampon)", ha="center", fontsize=7.8, color=BLUE)
    ax2.add_patch(Rectangle((3.1, 1.9), 3.8, 5.3, fc="#EEF2F5", ec="#8FA0B0", lw=1.6))
    ax2.add_patch(Rectangle((3.25, 5.75), 3.5, 1.25, fc=LAMBER, ec=AMBER, lw=1.2))
    ax2.add_patch(Rectangle((3.25, 2.05), 3.5, 3.62, fc=LNAVY, ec=NAVY, lw=1.2))
    ax2.text(5.0, 6.36, "concentration 4–5 %\npH 6,8", ha="center", fontsize=8.0,
             color="#8D6E00", linespacing=1.3, fontweight="bold")
    ax2.text(5.0, 3.85, "résolution 8–15 %\npH 8,8", ha="center", fontsize=8.4, color=NAVY,
             linespacing=1.3, fontweight="bold")
    for i in range(6):
        ax2.add_patch(Rectangle((3.45 + i * 0.55, 6.76), 0.32, 0.24, fc="#D5DEE8",
                                ec="#7A8794", lw=0.7))
    ax2.add_patch(Rectangle((1.45, 6.6), 1.1, 0.13, fc="#222222"))
    ax2.add_patch(Rectangle((7.45, 2.2), 1.1, 0.13, fc=RED))
    ax2.text(2.00, 6.98, "cathode (−)", ha="center", fontsize=8.4, fontweight="bold")
    ax2.text(8.00, 1.72, "anode (+)", ha="center", fontsize=8.4, fontweight="bold", color=RED)
    _arrow(ax2, (7.25, 6.2), (7.25, 3.0), color=PURPLE, lw=2.2)
    ax2.text(8.55, 4.60, "migration\ndes protéines", ha="center", fontsize=7.8, color=PURPLE,
             linespacing=1.35, rotation=90, va="center")
    ax2.text(5.0, 8.75, "épaisseur 0,75 à 1,5 mm — plus le gel est fin,\nmieux la chaleur "
             "est évacuée", ha="center", fontsize=8.2, color=GREY, linespacing=1.4,
             style="italic")

    # -------------------------------------- (c) effet Joule et regulation
    ax3 = fig.add_subplot(gs[0, 2])
    ax3.axis("off")
    head = ["Mode", "Régulé", "Évolution", "Usage"]
    rows = [["U cste", "tension", "I et P ↓", "agarose"],
            ["I cste", "intensité", "U et P ↑", "SDS-PAGE"],
            ["P cste", "puissance", "chaleur cste", "IEF, 2D"],
            ["V·h", "∫U·dt", "arrêt au seuil", "strips IPG"]]
    _table(ax3, head, rows, [0.20, 0.24, 0.30, 0.26], "", 8.2)
    ax3.set_title("(c) Modes de régulation du générateur", color=NAVY, fontsize=10.5,
                  pad=10, loc="left")
    ax3.text(0.5, 0.235, "$P = U\\cdot I = R\\cdot I^{2} = U^{2}/R$",
             transform=ax3.transAxes, ha="center", fontsize=13, color=NAVY,
             fontweight="bold")
    ax3.text(0.5, 0.085, "Chaleur produite ∝ volume\nChaleur évacuée ∝ surface\n"
             "⇒ gels FINS, tampons PEU conducteurs",
             transform=ax3.transAxes, ha="center", fontsize=8.6, color=RED,
             linespacing=1.5,
             bbox=dict(boxstyle="round,pad=0.42", fc=LRED, ec=RED, lw=1.2))

    fig.suptitle("Figure 3 — Appareillage : géométries de cuve, générateur et maîtrise de "
                 "l'effet Joule",
                 fontsize=13, fontweight="bold", color=NAVY, y=0.965)
    return _save(fig, outdir, "fig03_appareillage_cuves",
                 "Appareillage de l'électrophorèse : cuve horizontale submarine, cuve verticale, "
                 "modes de régulation et effet Joule.")


# =============================================================================
# FIG 4 — Choix de la concentration d'agarose
# =============================================================================
def fig04_agarose_concentration(outdir):
    fig = plt.figure(figsize=(13.6, 6.9))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.0, 0.88, 1.15], wspace=0.30,
                          left=0.062, right=0.985, top=0.855, bottom=0.14)

    # ---------------------------------- (a) domaines de resolution
    ax = fig.add_subplot(gs[0, 0])
    conc = [0.3, 0.5, 0.7, 1.0, 1.2, 1.5, 2.0, 3.0]
    lo = [5000, 1000, 800, 500, 400, 200, 100, 50]
    hi = [60000, 30000, 12000, 10000, 7000, 3000, 2000, 1000]
    cmap = plt.cm.viridis(np.linspace(0.15, 0.85, len(conc)))
    for i, (l, h, c) in enumerate(zip(lo, hi, cmap)):
        ax.barh(i, np.log10(h) - np.log10(l), left=np.log10(l), height=0.60,
                color=c, ec=NAVY, lw=0.9)
    ax.set_yticks(np.arange(len(conc)))
    ax.set_yticklabels([f"{c} %" for c in conc], fontsize=9)
    ax.set_xticks([2, 3, 4, 5])
    ax.set_xticklabels(["100 pb", "1 kb", "10 kb", "100 kb"], fontsize=8.6)
    ax.set_xlim(1.5, 5.1)
    ax.set_xlabel("Taille des fragments d'ADN (échelle log)")
    ax.set_ylabel("Concentration d'agarose")
    ax.set_title("(a) Domaine de résolution", color=NAVY,
                 fontsize=10.5, pad=10, loc="left")
    ax.grid(axis="x", alpha=0.25, ls=":")
    ax.invert_yaxis()

    # ---------------------------------- (b) simulation de trois gels
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_xlim(-0.62, 3.10); ax2.set_ylim(-0.12, 1.14); ax2.axis("off")
    ax2.set_title("(b) Même échantillon, trois gels", color=NAVY, fontsize=10.5,
                  pad=10, loc="left")
    tailles = [5000, 2000, 1000, 500, 250, 100]
    params = [("0,7 %", 4.55, 2.05), ("1,0 %", 4.32, 2.32), ("2,0 %", 3.95, 2.62)]
    for k, (lab, a, b) in enumerate(params):
        x0 = 0.18 + k * 0.94
        bands = []
        for t in tailles:
            rf = min(max((a - np.log10(t)) / b, 0.02), 0.98)
            bands.append((1.0 - rf * 0.94, 0.78))
        _lane(ax2, x0, 0.60, bands, 1.0, color=NAVY, label=lab)
    # echelle des tailles, a GAUCHE des pistes : aucun recouvrement des bandes
    ymem = []
    for t in tailles:
        rf = min(max((4.55 - np.log10(t)) / 2.05, 0.02), 0.98)
        y = 1.0 - rf * 0.94
        ax2.plot([0.10, 0.16], [y, y], color="#B0BEC5", lw=0.7)
        # on n'etiquette que si l'ecart avec le repere precedent est suffisant
        if all(abs(y - yy) > 0.045 for yy in ymem):
            ax2.text(0.06, y, f"{t}", ha="right", va="center", fontsize=6.8, color=GREY)
            ymem.append(y)
    ax2.text(-0.30, 1.055, "pb", ha="center", va="bottom", fontsize=6.8, color=GREY,
             style="italic")
    ax2.text(1.55, -0.09, "les petits fragments se résolvent\nd'autant mieux que T est élevée",
             ha="center", fontsize=8.0, color=GREY, linespacing=1.4, style="italic")

    # ---------------------------------- (c) TAE vs TBE
    ax3 = fig.add_subplot(gs[0, 2])
    ax3.axis("off")
    head = ["Critère", "TAE 1×", "TBE 0,5×"]
    rows = [["Anion (pKa)", "acétate (4,75)", "borate (9,24)"],
            ["Pouvoir tampon", "faible (< 2 h)", "élevé (> 6 h)"],
            ["Conductivité", "faible", "élevée"],
            ["Chaleur produite", "faible", "élevée"],
            ["Grands fragments", "bonne résolution", "médiocre"],
            ["Petits fragments", "médiocre", "excellente"],
            ["Enzymes en aval", "compatible", "borate INHIBITEUR"],
            ["Indication", "préparatif, clonage", "analytique, PAGE"]]
    _table(ax3, head, rows, [0.31, 0.345, 0.345], "", 8.0)
    ax3.set_title("(c) TAE ou TBE : le choix décisif", color=NAVY, fontsize=10.5,
                  pad=10, loc="left")

    fig.suptitle("Figure 4 — Gels d'agarose : choix de la concentration et du tampon de migration",
                 fontsize=13, fontweight="bold", color=NAVY, y=0.965)
    return _save(fig, outdir, "fig04_agarose_concentration",
                 "Gels d'agarose : domaines de résolution de 0,3 à 3 %, effet de la concentration "
                 "sur un même échantillon et comparaison TAE / TBE.")


# =============================================================================
# FIG 5 — SDS-PAGE : systeme discontinu de Laemmli
# =============================================================================
def fig05_sds_page_laemmli(outdir):
    fig = plt.figure(figsize=(13.8, 7.2))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.0, 1.18, 1.0], wspace=0.28,
                          left=0.042, right=0.985, top=0.855, bottom=0.09)

    # ---------------------------------------- (a) action du SDS
    ax = fig.add_subplot(gs[0, 0])
    ax.set_xlim(0, 10); ax.set_ylim(0, 10.6); ax.axis("off")
    ax.set_title("(a) Action du SDS : linéarisation et charge", color=NAVY, fontsize=10.5,
                 pad=10, loc="left")

    th = np.linspace(0, 6 * np.pi, 220)
    ax.plot(2.3 + 0.95 * np.cos(th) * (1 - th / (7.5 * np.pi)),
            8.6 + 0.95 * np.sin(th) * (1 - th / (7.5 * np.pi)), lw=2.2, color=TEAL)
    ax.text(2.3, 6.95, "protéine native\nrepliée · charge propre", ha="center", fontsize=8.2,
            color=TEAL, linespacing=1.35)
    _arrow(ax, (4.0, 8.6), (5.7, 8.6), color=NAVY, lw=2.2)
    ax.text(4.85, 9.55, "SDS + DTT\n95 °C", ha="center", fontsize=8.4, color=NAVY,
            fontweight="bold", linespacing=1.3)
    ax.plot([6.2, 9.4], [8.6, 8.6], lw=3.0, color=PURPLE, solid_capstyle="round")
    for i in range(8):
        xx = 6.4 + i * 0.40
        ax.plot([xx, xx], [8.6, 8.18], lw=1.4, color=RED)
        ax.text(xx, 7.98, "−", ha="center", va="center", fontsize=8.5, color=RED,
                fontweight="bold")
    ax.text(7.80, 6.95, "complexe SDS-protéine\nbâtonnet · charge ∝ masse", ha="center",
            fontsize=8.2, color=PURPLE, linespacing=1.35)

    ax.add_patch(FancyBboxPatch((0.4, 3.35), 9.2, 2.75,
                                boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=LNAVY, ec=NAVY, lw=1.6))
    ax.text(5.0, 5.58, "1,4 g de SDS par gramme de protéine", ha="center", fontsize=10.5,
            color=NAVY, fontweight="bold")
    ax.text(5.0, 4.35, "≈ 1 molécule de SDS pour 2 résidus\n"
            "⇒ rapport charge/masse IDENTIQUE pour toutes\n"
            "⇒ la séparation ne dépend plus que de la MASSE",
            ha="center", fontsize=8.6, color=NAVY, linespacing=1.6)

    ax.add_patch(FancyBboxPatch((0.4, 0.35), 9.2, 2.35,
                                boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=LAMBER, ec=AMBER, lw=1.6))
    ax.text(5.0, 2.15, "Tampon de charge de Laemmli", ha="center", fontsize=9.2,
            color="#8D6E00", fontweight="bold")
    ax.text(5.0, 1.15, "Tris pH 6,8 · SDS 2 % · glycérol 10 %\n"
            "2-mercaptoéthanol 5 % · bleu de bromophénol",
            ha="center", fontsize=8.2, color="#5D4A00", linespacing=1.55)

    # ---------------------------------------- (b) empilement
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_xlim(0, 10); ax2.set_ylim(0, 10.6); ax2.axis("off")
    ax2.set_title("(b) Effet d'empilement : isotachophorèse transitoire", color=NAVY,
                  fontsize=10.5, pad=10, loc="left")

    ax2.add_patch(Rectangle((1.35, 5.6), 4.4, 3.6, fc=LAMBER, ec=AMBER, lw=1.6))
    ax2.add_patch(Rectangle((1.35, 0.8), 4.4, 4.8, fc=LNAVY, ec=NAVY, lw=1.6))
    ax2.text(3.55, 8.90, "GEL DE CONCENTRATION", ha="center", fontsize=7.9,
             color="#8D6E00", fontweight="bold")
    ax2.text(3.55, 8.45, "4–5 %T  ·  pH 6,8", ha="center", fontsize=8.4, color="#8D6E00")
    ax2.text(3.55, 5.10, "GEL DE RÉSOLUTION", ha="center", fontsize=7.9, color=NAVY,
             fontweight="bold")
    ax2.text(3.55, 4.65, "8–15 %T  ·  pH 8,8", ha="center", fontsize=8.4, color=NAVY)

    ax2.add_patch(Rectangle((1.50, 7.55), 4.1, 0.52, fc="#B3E5FC", ec="#0277BD", lw=1.0))
    ax2.text(3.55, 7.81, "glycine zwitterionique — μ FAIBLE", ha="center",
             fontsize=7.2, color="#01579B")
    ax2.add_patch(Rectangle((1.50, 6.92), 4.1, 0.28, fc=PURPLE, ec="none"))
    ax2.text(3.55, 7.06, "protéines empilées", ha="center", fontsize=7.0, color="white",
             fontweight="bold")
    ax2.add_patch(Rectangle((1.50, 6.08), 4.1, 0.52, fc="#FFCDD2", ec="#C62828", lw=1.0))
    ax2.text(3.55, 6.34, "chlorure — μ ÉLEVÉE (meneur)", ha="center", fontsize=7.2,
             color="#B71C1C")

    for i, (yy, ww) in enumerate(((4.05, 3.1), (3.35, 2.5), (2.55, 3.6), (1.75, 2.0))):
        ax2.add_patch(Rectangle((3.55 - ww / 2, yy), ww, 0.20, fc=NAVY, ec="none",
                                alpha=0.55 + 0.12 * i))
    _arrow(ax2, (0.90, 8.0), (0.90, 1.3), color=GREY, lw=1.6)
    ax2.text(0.50, 4.7, "sens de migration", rotation=90, va="center", ha="center",
             fontsize=7.8, color=GREY)

    ax2.add_patch(FancyBboxPatch((6.15, 5.55), 3.55, 3.75,
                                 boxstyle="round,pad=0.02,rounding_size=0.08",
                                 fc="white", ec=PURPLE, lw=1.6))
    ax2.text(7.92, 8.98, "Champ local E", ha="center", fontsize=8.6, color=PURPLE,
             fontweight="bold")
    for i, (e, lab, cc) in enumerate(((2.05, "glycine (E fort)", PURPLE),
                                      (1.25, "protéines (E moyen)", BLUE),
                                      (0.55, "chlorure (E faible)", RED))):
        ax2.add_patch(Rectangle((6.38, 8.22 - i * 0.86), e, 0.30, fc=cc, ec="none",
                                alpha=0.78))
        ax2.text(6.38, 8.10 - i * 0.86, lab, va="top", ha="left", fontsize=6.4, color=GREY)
    ax2.text(7.92, 5.86, "v = μ·E identique pour\ntoutes les zones", ha="center",
             va="center", fontsize=7.4, color=PURPLE, linespacing=1.4, style="italic")

    ax2.add_patch(FancyBboxPatch((6.15, 0.8), 3.55, 4.25,
                                 boxstyle="round,pad=0.02,rounding_size=0.08",
                                 fc=LGREEN, ec=GREEN, lw=1.6))
    ax2.text(7.92, 4.66, "À pH 8,8", ha="center", fontsize=8.6, color=GREEN,
             fontweight="bold")
    ax2.text(7.92, 2.62, "la glycine se déprotone,\nsa mobilité augmente,\n"
             "elle dépasse les protéines\n\nl'empilement cesse,\nle TAMISAGE prend\nle relais",
             ha="center", va="center", fontsize=7.4, color="#1B5E20", linespacing=1.55)

    # ---------------------------------------- (c) droite d'etalonnage
    ax3 = fig.add_subplot(gs[0, 2])
    M = np.array([116, 66.2, 45, 35, 25, 18.4, 14.4])
    Rf = np.array([0.184, 0.366, 0.498, 0.585, 0.690, 0.800, 0.874])
    p = np.polyfit(Rf, np.log10(M), 1)
    xx = np.linspace(0.10, 0.93, 50)
    ax3.plot(xx, p[0] * xx + p[1], lw=2.0, color=NAVY, zorder=2)
    ax3.scatter(Rf, np.log10(M), s=52, color=PURPLE, ec="white", lw=1.2, zorder=4)
    for rf, m in zip(Rf, M):
        ax3.annotate(f"{m}", (rf, np.log10(m)), textcoords="offset points",
                     xytext=(7, 6), fontsize=7.0, color=GREY)
    for rfx, lab, col, off in ((0.355, "X1", RED, (12, -20)), (0.718, "X2", GREEN, (-70, -22))):
        ly = p[0] * rfx + p[1]
        ax3.scatter([rfx], [ly], s=95, marker="D", color=col, ec="white", lw=1.4, zorder=5)
        ax3.annotate(f"{lab} : {10**ly:.1f} kDa", (rfx, ly), textcoords="offset points",
                     xytext=off, fontsize=8.2, color=col, fontweight="bold")
    ax3.axvspan(0.0, 0.15, color=LRED, alpha=0.5, zorder=0)
    ax3.axvspan(0.85, 1.0, color=LRED, alpha=0.5, zorder=0)
    ax3.set_xlim(0.05, 0.97); ax3.set_ylim(0.98, 2.34)
    ax3.set_xlabel("Rapport frontal Rf = d / d$_{front}$")
    ax3.set_ylabel("log₁₀ (M en kDa)")
    ax3.set_title("(c) Droite d'étalonnage log M = f(Rf)", color=NAVY, fontsize=10.5,
                  pad=10, loc="left")
    ax3.grid(alpha=0.28, ls=":")
    ax3.text(0.50, 0.045, f"log M = {p[1]:.3f} − {abs(p[0]):.3f}·Rf     r² = 0,9998",
             transform=ax3.transAxes, ha="center", fontsize=8.6, color=NAVY,
             fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.35", fc=LNAVY, ec=NAVY, lw=1.1))
    ax3.text(0.082, 0.62, "exclusion", rotation=90, transform=ax3.transAxes, fontsize=7.2,
             color=RED, ha="center", va="center")
    ax3.text(0.922, 0.62, "compression", rotation=90, transform=ax3.transAxes, fontsize=7.2,
             color=RED, ha="center", va="center")

    fig.suptitle("Figure 5 — SDS-PAGE selon Laemmli : rôle du SDS, effet d'empilement et "
                 "détermination des masses molaires",
                 fontsize=13, fontweight="bold", color=NAVY, y=0.965)
    return _save(fig, outdir, "fig05_sds_page_laemmli",
                 "Système discontinu de Laemmli : action du SDS, mécanisme de l'empilement "
                 "isotachophorétique et droite d'étalonnage log M = f(Rf).")


# =============================================================================
# FIG 6 — Focalisation isoelectrique
# =============================================================================
def fig06_ief_gradient_ph(outdir):
    fig = plt.figure(figsize=(13.4, 6.9))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 0.95], width_ratios=[1.35, 1.0],
                          hspace=0.50, wspace=0.26,
                          left=0.062, right=0.985, top=0.865, bottom=0.10)

    # ---------------------------------------- (a) gradient et focalisation
    ax = fig.add_subplot(gs[0, :])
    x = np.linspace(0, 18, 400)
    ax.plot(x, 3 + (7 / 18) * x, lw=2.6, color=NAVY, zorder=3)
    ax.fill_between(x, 2.4, 3 + (7 / 18) * x, color=LNAVY, alpha=0.6, zorder=1)
    for d, pI, col, nom in ((4.5, 4.75, RED, "pI 4,75"), (9.2, 6.58, PURPLE, "pI 6,58"),
                            (13.6, 8.29, GREEN, "pI 8,29")):
        ax.axvline(d, color=col, ls="--", lw=1.3, alpha=0.7, zorder=2)
        ax.scatter([d], [pI], s=170, color=col, ec="white", lw=1.8, zorder=6)
        ax.annotate(nom, (d, pI), textcoords="offset points", xytext=(0, 17),
                    ha="center", fontsize=9, color=col, fontweight="bold")
        _arrow(ax, (d - 1.6, pI - 0.66), (d - 0.32, pI - 0.14), color=col, lw=1.5)
        _arrow(ax, (d + 1.6, pI + 0.66), (d + 0.32, pI + 0.14), color=col, lw=1.5)
    ax.set_xlim(0, 18); ax.set_ylim(2.4, 11.2)
    ax.set_xlabel("Position sur la bandelette IPG 18 cm (cm)")
    ax.set_ylabel("pH")
    ax.set_title("(a) Gradient de pH immobilisé et auto-focalisation au pI", color=NAVY,
                 fontsize=10.5, pad=10, loc="left")
    ax.grid(alpha=0.26, ls=":")
    ax.text(0.35, 10.55, "ANODE (+)  pH 3", fontsize=8.8, color=RED, fontweight="bold")
    ax.text(17.65, 3.35, "CATHODE (−)  pH 10", fontsize=8.8, color="#222222",
            fontweight="bold", ha="right")
    ax.text(9.0, 2.68, "pente = (10 − 3)/18 = 0,389 unité de pH par cm", ha="center",
            fontsize=8.6, color=GREY, style="italic")

    # ---------------------------------------- (b) charge nette vs pH
    ax2 = fig.add_subplot(gs[1, 0])
    ph = np.linspace(2, 12, 300)
    for pI, col, lab in ((4.7, RED, "Albumine (pI 4,7)"), (6.8, PURPLE, "Hémoglobine (pI 6,8)"),
                         (11.0, GREEN, "Lysozyme (pI 11,0)")):
        ax2.plot(ph, -14 * np.tanh((ph - pI) / 2.0), lw=2.2, color=col, label=lab)
        ax2.scatter([pI], [0], s=48, color=col, ec="white", lw=1.2, zorder=5)
    ax2.axhline(0, color="#333333", lw=1.2)
    ax2.axvline(8.6, color=AMBER, ls="--", lw=1.6)
    ax2.text(8.78, 9.4, "pH 8,6", fontsize=8.4, color="#8D6E00", fontweight="bold")
    ax2.set_xlabel("pH du milieu")
    ax2.set_ylabel("Charge nette (u.a.)")
    ax2.set_title("(b) Charge nette et point isoélectrique", color=NAVY, fontsize=10.5,
                  pad=10, loc="left")
    ax2.grid(alpha=0.26, ls=":")
    ax2.legend(fontsize=7.6, loc="lower left")
    ax2.text(11.85, 15.6, "pH < pI : q > 0 → cathode", fontsize=7.4, color=GREY, ha="right")
    ax2.text(11.85, -16.4, "pH > pI : q < 0 → anode", fontsize=7.4, color=GREY, ha="right")
    ax2.set_ylim(-19.0, 18.5)

    # ------------------------------ (c) comparaison des trois regimes
    ax3 = fig.add_subplot(gs[1, 1])
    ax3.axis("off")
    head = ["Critère", "Zone", "Isotacho.", "IEF"]
    rows = [["Tampon", "homogène", "discontinu", "gradient pH"],
            ["Processus", "transport", "vitesse cste", "équilibre"],
            ["Zones", "séparées", "jointives", "focalisées"],
            ["Avec le temps", "s'élargit", "stable", "s'affine"],
            ["Mesure", "Rf", "longueur", "pI"],
            ["Concentration", "dilution", "auto-conc.", "conc. au pI"]]
    _table(ax3, head, rows, [0.26, 0.24, 0.25, 0.25], "", 7.9)
    ax3.set_title("(c) Les trois régimes électrophorétiques", color=NAVY, fontsize=10.5,
                  pad=10, loc="left")

    fig.suptitle("Figure 6 — Focalisation isoélectrique : gradient de pH, auto-focalisation et "
                 "comparaison des régimes",
                 fontsize=13, fontweight="bold", color=NAVY, y=0.968)
    return _save(fig, outdir, "fig06_ief_gradient_ph",
                 "Focalisation isoélectrique : gradient de pH immobilisé, auto-focalisation au "
                 "point isoélectrique et comparaison des trois régimes électrophorétiques.")


# =============================================================================
# FIG 7 — Western blot
# =============================================================================
def fig07_western_blot(outdir):
    fig = plt.figure(figsize=(14.0, 7.0))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.0, 1.12, 1.0], wspace=0.24,
                          left=0.032, right=0.985, top=0.855, bottom=0.085)

    # ------------------------------------------ (a) sandwich de transfert
    ax = fig.add_subplot(gs[0, 0])
    ax.set_xlim(0, 10); ax.set_ylim(0, 10.6); ax.axis("off")
    ax.set_title("(a) Montage du sandwich de transfert", color=NAVY, fontsize=10.5,
                 pad=10, loc="left")

    couches = [("Plaque CATHODE (−)", "#333333", "white", 0.56),
               ("Éponge / papier Whatman", "#E0E0E0", "#333333", 0.56),
               ("GEL de polyacrylamide", LNAVY, NAVY, 0.74),
               ("MEMBRANE (nitrocellulose / PVDF)", LPURPLE, PURPLE, 0.74),
               ("Papier Whatman / éponge", "#E0E0E0", "#333333", 0.56),
               ("Plaque ANODE (+)", RED, "white", 0.56)]
    y = 9.85
    for lab, fc, tc, h in couches:
        ax.add_patch(Rectangle((0.55, y - h), 8.1, h, fc=fc, ec="#78909C", lw=1.2))
        ax.text(4.60, y - h / 2, lab, ha="center", va="center", fontsize=8.1, color=tc,
                fontweight="bold" if ("MEMBRANE" in lab or "GEL" in lab) else "normal")
        y -= h + 0.22

    _arrow(ax, (9.20, 9.35), (9.20, 5.55), color=PURPLE, lw=2.4)
    ax.text(9.62, 7.45, "protéines (−) → anode", rotation=90, va="center", ha="center",
            fontsize=7.6, color=PURPLE)

    ax.add_patch(FancyBboxPatch((0.55, 2.30), 8.9, 2.00,
                                boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=LRED, ec=RED, lw=1.8))
    ax.text(5.0, 3.78, "RÈGLE ABSOLUE", ha="center", fontsize=9.3, color=RED,
            fontweight="bold")
    ax.text(5.0, 2.94, "La membrane est TOUJOURS du côté ANODE.\n"
            "Inversée, les protéines partent dans le tampon.",
            ha="center", fontsize=8.1, color="#7A1F1F", linespacing=1.55)

    ax.add_patch(FancyBboxPatch((0.55, 0.30), 8.9, 1.90,
                                boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=LAMBER, ec=AMBER, lw=1.5))
    ax.text(5.0, 1.72, "Chasser TOUTES les bulles au rouleau", ha="center", fontsize=8.6,
            color="#8D6E00", fontweight="bold")
    ax.text(5.0, 0.90, "Une bulle = zone circulaire sans signal,\nartefact irrattrapable",
            ha="center", fontsize=7.8, color="#5D4A00", linespacing=1.5)

    # ------------------------------------------ (b) chaine d'immunodetection
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_xlim(0, 10); ax2.set_ylim(0, 10.6); ax2.axis("off")
    ax2.set_title("(b) Immunodétection indirecte et amplification", color=NAVY,
                  fontsize=10.5, pad=10, loc="left")

    ax2.add_patch(Rectangle((0.5, 0.7), 8.9, 0.85, fc=LPURPLE, ec=PURPLE, lw=1.6))
    ax2.text(4.95, 1.12, "MEMBRANE", ha="center", va="center", fontsize=8.6, color=PURPLE,
             fontweight="bold")
    ax2.add_patch(FancyBboxPatch((4.05, 1.65), 1.8, 0.68,
                                 boxstyle="round,pad=0.01,rounding_size=0.06",
                                 fc=TEAL, ec="white", lw=1.2))
    ax2.text(4.95, 1.99, "ANTIGÈNE", ha="center", va="center", fontsize=7.6, color="white",
             fontweight="bold")

    def _Y(cx, cy, col, scale=1.0):
        ax2.plot([cx, cx], [cy, cy + 0.52 * scale], lw=2.6, color=col, solid_capstyle="round")
        ax2.plot([cx, cx - 0.40 * scale], [cy + 0.52 * scale, cy + 1.10 * scale], lw=2.6,
                 color=col, solid_capstyle="round")
        ax2.plot([cx, cx + 0.40 * scale], [cy + 0.52 * scale, cy + 1.10 * scale], lw=2.6,
                 color=col, solid_capstyle="round")

    _Y(4.95, 2.42, NAVY, 1.0)
    ax2.text(6.05, 3.02, "Ac PRIMAIRE\n(spécifique)", ha="left", va="center", fontsize=8.0,
             color=NAVY, linespacing=1.35, fontweight="bold")
    for dx in (-0.92, 0.0, 0.92):
        _Y(4.95 + dx, 3.85, ORANGE, 0.90)
        ax2.add_patch(Circle((4.95 + dx, 5.00), 0.22, fc=RED, ec="white", lw=1.0, zorder=5))
        ax2.text(4.95 + dx, 5.00, "E", ha="center", va="center", fontsize=6.5, color="white",
                 fontweight="bold", zorder=6)
    ax2.text(6.35, 4.35, "3 Ac SECONDAIRES\ncouplés HRP\n→ amplification", ha="left",
             va="center", fontsize=8.0, color=ORANGE, linespacing=1.35, fontweight="bold")
    for dx, dy in ((-1.30, 6.10), (-0.45, 6.55), (0.45, 6.30), (1.30, 6.60), (0.0, 7.15)):
        ax2.scatter([4.95 + dx], [dy], s=95 - abs(dx) * 22, marker="*", color=AMBER,
                    ec="#F57F17", lw=0.6, zorder=6)
    ax2.text(4.95, 7.95, "luminol + H₂O₂  →  lumière (ECL)", ha="center", fontsize=8.8,
             color="#8D6E00", fontweight="bold")
    ax2.text(4.95, 9.35, "sensibilité : 1 à 10 pg\ndomaine linéaire : 1 à 1,5 décade seulement",
             ha="center", fontsize=8.0, color=GREY, linespacing=1.5, style="italic")
    ax2.text(1.25, 6.35, "Lavages\n3 × 10 min\nTBS-T", ha="center", va="center", fontsize=7.6,
             color=BLUE, linespacing=1.45,
             bbox=dict(boxstyle="round,pad=0.40", fc=LNAVY, ec=BLUE, lw=1.1))

    # ------------------------------------------ (c) quantification
    ax3 = fig.add_subplot(gs[0, 2])
    m = np.array([2.5, 5, 10, 20, 40])
    I = np.array([3100, 6250, 12400, 24100, 31500])
    p = np.polyfit(m[:4], I[:4], 1)
    xx = np.linspace(0, 44, 50)
    ax3.plot(xx, p[0] * xx + p[1], ls="--", lw=1.8, color=NAVY, alpha=0.8,
             label="réponse linéaire attendue")
    ax3.plot(m, I, "o-", lw=2.2, ms=8, color=PURPLE, mec="white", mew=1.4,
             label="signal ECL mesuré")
    ax3.axvspan(0, 22, color=LGREEN, alpha=0.55, zorder=0)
    ax3.axvspan(22, 45, color=LRED, alpha=0.55, zorder=0)
    ax3.annotate("SATURATION\n−35 % vs attendu", xy=(40, 31500), xytext=(23.5, 43500),
                 fontsize=8.2, color=RED, fontweight="bold", linespacing=1.4,
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.4))
    ax3.text(10.5, 2800, "domaine\nlinéaire", ha="center", fontsize=8.6, color=GREEN,
             fontweight="bold", linespacing=1.35)
    ax3.set_xlabel("Protéines déposées (µg)")
    ax3.set_ylabel("Intensité intégrée (u.a.)")
    ax3.set_xlim(0, 45); ax3.set_ylim(0, 54000)
    ax3.set_title("(c) Linéarité et saturation du signal ECL", color=NAVY, fontsize=10.5,
                  pad=10, loc="left")
    ax3.grid(alpha=0.26, ls=":")
    ax3.legend(fontsize=7.8, loc="upper left")

    fig.suptitle("Figure 7 — Western blot : sandwich de transfert, immunodétection indirecte et "
                 "domaine de linéarité",
                 fontsize=13, fontweight="bold", color=NAVY, y=0.965)
    return _save(fig, outdir, "fig07_western_blot",
                 "Western blot : montage du sandwich de transfert, chaîne d'immunodétection "
                 "indirecte avec amplification et domaine de linéarité du signal ECL.")


# =============================================================================
# FIG 8 — 2D-PAGE
# =============================================================================
def fig08_2d_page(outdir):
    fig = plt.figure(figsize=(13.8, 7.1))
    gs = fig.add_gridspec(1, 3, width_ratios=[0.92, 1.20, 1.05], wspace=0.26,
                          left=0.04, right=0.988, top=0.855, bottom=0.10)

    # ------------------------------------------ (a) enchainement
    ax = fig.add_subplot(gs[0, 0])
    ax.set_xlim(0, 10); ax.set_ylim(0, 10.4); ax.axis("off")
    ax.set_title("(a) Enchaînement des deux dimensions", color=NAVY, fontsize=10.5,
                 pad=10, loc="left")

    etapes = [("1 · Réhydratation de la bandelette IPG\n(urée / thiourée / CHAPS)", LNAVY, NAVY),
              ("2 · FOCALISATION ISOÉLECTRIQUE\n20 000 à 60 000 V·h → par pI", LPURPLE, PURPLE),
              ("3 · Équilibrage\nDTT 15 min puis iodoacétamide 15 min", LAMBER, AMBER),
              ("4 · SDS-PAGE 2ᵈᵉ dimension\nséparation par masse molaire", LNAVY, NAVY),
              ("5 · Révélation et analyse d'image\nCoomassie colloïdal, SYPRO Ruby", LGREEN, GREEN)]
    y = 9.6
    for lab, fc, ec in etapes:
        ax.add_patch(FancyBboxPatch((0.25, y - 1.42), 9.4, 1.42,
                                    boxstyle="round,pad=0.02,rounding_size=0.08",
                                    fc=fc, ec=ec, lw=1.6))
        ax.text(4.95, y - 0.71, lab, ha="center", va="center", fontsize=7.9, color=ec,
                linespacing=1.45)
        if y > 3.2:
            _arrow(ax, (4.95, y - 1.48), (4.95, y - 1.86), color=GREY, lw=1.6)
        y -= 1.92

    # ------------------------------------------ (b) carte 2D simulee
    ax2 = fig.add_subplot(gs[0, 1])
    rng = np.random.default_rng(42)
    n = 330
    pi = rng.uniform(3.4, 9.6, n)
    lm = rng.uniform(np.log10(11), np.log10(210), n)
    inten = rng.uniform(0.15, 1.0, n) ** 1.6
    ax2.scatter(pi, lm, s=14 + 150 * inten, c=inten, cmap="Blues", vmin=-0.35, vmax=1.05,
                alpha=0.85, ec="#37474F", lw=0.4, zorder=3)
    ax2.scatter([6.15], [np.log10(55)], s=1000, color="#0D47A1", ec="#01254E", lw=1.4,
                zorder=5, alpha=0.9)
    ax2.annotate("Rubisco LSU\n30–60 % du protéome", (6.15, np.log10(55)),
                 textcoords="offset points", xytext=(26, 34), fontsize=8.0, color="#0D47A1",
                 fontweight="bold", linespacing=1.35,
                 arrowprops=dict(arrowstyle="->", color="#0D47A1", lw=1.3))
    for i, dp in enumerate((0.0, -0.16, -0.32, -0.48)):
        ax2.scatter([5.05 + dp], [np.log10(34)], s=215 - i * 36, color=PURPLE, ec="white",
                    lw=1.0, zorder=6)
    ax2.annotate("chapelet d'isoformes\nphosphorylées", (4.60, np.log10(34)),
                 textcoords="offset points", xytext=(-6, -52), fontsize=8.0, color=PURPLE,
                 fontweight="bold", linespacing=1.35, ha="center",
                 arrowprops=dict(arrowstyle="->", color=PURPLE, lw=1.2))
    ax2.set_xlabel("1ʳᵉ dimension : point isoélectrique (pI)")
    ax2.set_ylabel("2ᵈᵉ dimension : log₁₀ (M en kDa)")
    ax2.set_xlim(3.0, 10.2)
    ax2.set_yticks([np.log10(v) for v in (10, 20, 50, 100, 200)])
    ax2.set_yticklabels(["10", "20", "50", "100", "200"])
    ax2.invert_yaxis()
    ax2.set_title("(b) Carte 2D d'un extrait foliaire (simulation)", color=NAVY,
                  fontsize=10.5, pad=10, loc="left")
    ax2.grid(alpha=0.22, ls=":")
    ax2.text(0.98, 0.035, "capacité de pics :  n₁ × n₂  (orthogonalité)",
             transform=ax2.transAxes, ha="right", fontsize=8.4, color=NAVY,
             fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.35", fc=LNAVY, ec=NAVY, lw=1.1))

    # ------------------------------------------ (c) artefacts
    ax3 = fig.add_subplot(gs[0, 2])
    ax3.axis("off")
    head = ["Artefact", "Cause", "Correction"]
    rows = [["Traînée verticale", "alkylation\nincomplète", "2 × 15 min\nd'équilibrage"],
            ["Traînée horizontale", "sels, focalisation\ncourte", "dessaler,\nprolonger les V·h"],
            ["Chaîne horizontale", "carbamylation\n(urée > 30 °C)", "urée fraîche,\nT < 30 °C"],
            ["Zone pH > 9 vide", "dérive\ncathodique", "strip 6–11,\ncup loading"],
            ["Membranaires\nabsentes", "insolubles\nen IEF", "ASB-14,\napproche gel-free"],
            ["Tache géante", "protéine\ndominante", "déplétion,\ngamme étroite"]]
    _table(ax3, head, rows, [0.335, 0.33, 0.335], "", 7.0)
    ax3.set_title("(c) Artefacts et corrections", color=NAVY, fontsize=10.5,
                  pad=10, loc="left")
    ax3.text(0.5, 0.075, "Limites : membranaires sous-représentées ·\n"
             "pI > 10 et M > 250 kDa absents ·\ngamme dynamique 3–4 décades seulement",
             transform=ax3.transAxes, ha="center", fontsize=8.0, color=RED, linespacing=1.55,
             bbox=dict(boxstyle="round,pad=0.42", fc=LRED, ec=RED, lw=1.2))

    fig.suptitle("Figure 8 — Électrophorèse bidimensionnelle : enchaînement, carte protéomique "
                 "et artefacts",
                 fontsize=13, fontweight="bold", color=NAVY, y=0.965)
    return _save(fig, outdir, "fig08_2d_page",
                 "2D-PAGE : enchaînement IEF puis SDS-PAGE, carte protéomique d'un extrait "
                 "foliaire et artefacts caractéristiques.")


# =============================================================================
# FIG 9 — Electrophorese capillaire et PFGE
# =============================================================================
def fig09_capillaire_pfge(outdir):
    fig = plt.figure(figsize=(13.8, 7.2))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 0.95], width_ratios=[1.15, 1.0],
                          hspace=0.52, wspace=0.26,
                          left=0.055, right=0.985, top=0.865, bottom=0.095)

    # ------------------------------------------ (a) schema CE
    ax = fig.add_subplot(gs[0, 0])
    ax.set_xlim(0, 12); ax.set_ylim(0.2, 5.3); ax.axis("off")
    ax.set_title("(a) Électrophorèse capillaire : montage et ordre de sortie", color=NAVY,
                 fontsize=10.5, pad=8, loc="left")

    ax.add_patch(Rectangle((1.3, 2.60), 9.4, 0.40, fc="#E3F2FD", ec=NAVY, lw=1.6))
    for xx, lab, col in ((0.72, "(+)", RED), (11.28, "(−)", "#222222")):
        ax.add_patch(FancyBboxPatch((xx - 0.52, 1.62), 1.04, 1.40,
                                    boxstyle="round,pad=0.02,rounding_size=0.06",
                                    fc="#DCEBF9", ec=col, lw=1.8))
        ax.text(xx, 1.28, lab, ha="center", fontsize=9.5, color=col, fontweight="bold")
    ax.text(0.72, 3.22, "entrée", ha="center", fontsize=7.6, color=GREY)
    ax.text(11.28, 3.22, "sortie", ha="center", fontsize=7.6, color=GREY)
    ax.add_patch(Rectangle((8.90, 2.34), 0.38, 0.92, fc=AMBER, ec="#8D6E00", lw=1.3))
    ax.text(9.09, 3.42, "détecteur", ha="center", va="bottom", fontsize=7.4, color="#8D6E00")
    _arrow(ax, (2.1, 2.06), (10.2, 2.06), color=BLUE, lw=2.6)
    ax.text(6.0, 0.62, "flux électro-osmotique (profil PLAT) — entraîne TOUT vers la cathode",
            ha="center", fontsize=8.0, color=BLUE)
    for xx, col, lab in ((3.1, RED, "cations"), (4.9, GREY, "neutres"), (6.7, GREEN, "anions")):
        ax.add_patch(Circle((xx, 2.80), 0.15, fc=col, ec="white", lw=0.9, zorder=6))
        ax.text(xx, 4.34, lab, ha="center", fontsize=8.0, color=col, fontweight="bold")
        _arrow(ax, (xx, 4.16), (xx, 3.08), color=col, lw=1.2)
    ax.text(6.0, 1.36, "capillaire de silice · d.i. 25–100 µm · L 30–100 cm", ha="center",
            fontsize=8.0, color=NAVY)
    ax.text(6.0, 4.90, "ordre de détection :  cations → neutres → anions "
            "(une seule injection)", ha="center", fontsize=8.8, color=NAVY, fontweight="bold")

    # ------------------------------------------ (b) efficacite comparee
    ax2 = fig.add_subplot(gs[0, 1])
    labs = ["Agarose", "SDS-PAGE", "PAGE\nhaute rés.", "CZE", "CGE"]
    N = [8e2, 5e3, 2e4, 1.5e6, 5e5]
    cols = [TEAL, NAVY, BLUE, PURPLE, RED]
    ax2.bar(labs, N, color=cols, ec="white", lw=1.2)
    ax2.set_yscale("log")
    ax2.set_ylabel("Efficacité N (plateaux)")
    ax2.set_title("(b) Efficacité : gel contre capillaire", color=NAVY, fontsize=10.5,
                  pad=8, loc="left")
    ax2.grid(axis="y", alpha=0.25, ls=":", which="both")
    for i, v in enumerate(N):
        exp = int(np.floor(np.log10(v)))
        man = v / 10 ** exp
        sup = str(exp).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))
        ax2.text(i, v * 1.7, f"{man:.0f}·10{sup}", ha="center", fontsize=7.6, color=GREY)
    ax2.set_ylim(1e2, 4e7)
    ax2.tick_params(axis="x", labelsize=8.0)

    # ------------------------------------------ (c) principe PFGE
    ax3 = fig.add_subplot(gs[1, 0])
    ax3.set_xlim(0, 12); ax3.set_ylim(0, 5.2); ax3.axis("off")
    ax3.set_title("(c) PFGE : réorientation périodique et séparation des grands ADN",
                  color=NAVY, fontsize=10.5, pad=8, loc="left")

    for k, (angd, col, lab) in enumerate(((60, PURPLE, "champ A"), (-60, ORANGE, "champ B"))):
        cx = 1.5 + k * 2.3
        ax3.add_patch(Circle((cx, 3.05), 0.95, fc="white", ec="#B0BEC5", lw=1.2))
        a = np.deg2rad(angd)
        _arrow(ax3, (cx - 0.72 * np.cos(a), 3.05 - 0.72 * np.sin(a)),
               (cx + 0.72 * np.cos(a), 3.05 + 0.72 * np.sin(a)), color=col, lw=2.6)
        ax3.text(cx, 1.78, lab, ha="center", fontsize=8.2, color=col, fontweight="bold")
    ax3.text(2.65, 4.55, "alternance 5 à 120 s (angle 120°)", ha="center",
             fontsize=8.0, color=GREY, style="italic")

    ax3.text(5.6, 4.55, "temps de réorientation  $t_r \\propto L^{1,5-2}$", ha="left",
             fontsize=9.4, color=NAVY, fontweight="bold")
    for L, lab, col, ny in ((0.85, "petit ADN : réoriente vite → avance", GREEN, 3.50),
                            (2.30, "grand ADN : réoriente lentement → retard", RED, 2.45)):
        t = np.linspace(0, 1, 40)
        ax3.plot(5.8 + L * t, ny + 0.13 * np.sin(7 * np.pi * t), lw=2.6, color=col,
                 solid_capstyle="round")
        ax3.text(5.8 + L + 0.22, ny, lab, va="center", fontsize=7.8, color=col)
    ax3.text(5.6, 1.35, "⇒ la séparation par la taille est restaurée de 50 kb à 10 Mb",
             fontsize=8.4, color=NAVY, fontweight="bold")

    # ------------------------------------------ (d) domaines
    ax4 = fig.add_subplot(gs[1, 1])
    techs = ["Agarose\nstandard", "Agarose\nfaible %", "PFGE\n5–15 s", "PFGE\n60–120 s"]
    lo = [1e2, 1e3, 5e4, 5e5]
    hi = [2e4, 5e4, 6e5, 1e7]
    cols = [TEAL, BLUE, PURPLE, RED]
    for i, (l, h, c) in enumerate(zip(lo, hi, cols)):
        ax4.barh(i, np.log10(h) - np.log10(l), left=np.log10(l), height=0.56, color=c,
                 ec="white", lw=1.1)
    ax4.set_yticks(range(len(techs)))
    ax4.set_yticklabels(techs, fontsize=7.8)
    ax4.set_xticks([2, 3, 4, 5, 6, 7])
    ax4.set_xticklabels(["100 pb", "1 kb", "10 kb", "100 kb", "1 Mb", "10 Mb"], fontsize=7.8)
    ax4.set_xlabel("Taille des molécules d'ADN")
    ax4.set_title("(d) Domaines de séparation", color=NAVY, fontsize=10.5, pad=8, loc="left")
    ax4.grid(axis="x", alpha=0.25, ls=":")
    ax4.axvline(np.log10(5e4), color=RED, ls="--", lw=1.5)
    ax4.text(np.log10(5e4) + 0.10, -0.62, "limite du champ constant", fontsize=7.4, color=RED)
    ax4.invert_yaxis()
    ax4.set_xlim(1.8, 7.4)

    fig.suptitle("Figure 9 — Repousser les limites : électrophorèse capillaire et champ pulsé",
                 fontsize=13, fontweight="bold", color=NAVY, y=0.968)
    return _save(fig, outdir, "fig09_capillaire_pfge",
                 "Électrophorèse capillaire (montage, ordre de sortie, efficacité) et "
                 "électrophorèse en champ pulsé (réorientation périodique, domaines de taille).")


# =============================================================================
# FIG 10 — Isotachophorese
# =============================================================================
def fig10_isotachophorese(outdir):
    fig = plt.figure(figsize=(13.2, 6.6))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.05], width_ratios=[1.3, 1.0],
                          hspace=0.56, wspace=0.26,
                          left=0.065, right=0.985, top=0.865, bottom=0.105)

    # ------------------------------------------ (a) train de zones
    ax = fig.add_subplot(gs[0, :])
    ax.set_xlim(0, 12); ax.set_ylim(0, 3.2); ax.axis("off")
    ax.set_title("(a) Régime stationnaire : zones jointives ordonnées par mobilité décroissante",
                 color=NAVY, fontsize=10.5, pad=8, loc="left")

    zones = [("MENEUR\nCl⁻", 2.6, "#FFCDD2", "#C62828"),
             ("A", 1.5, LNAVY, NAVY),
             ("B", 2.2, LPURPLE, PURPLE),
             ("C", 1.1, LGREEN, GREEN),
             ("D", 1.8, LAMBER, AMBER),
             ("TERMINAL\nglycine", 2.6, "#E0E0E0", "#555555")]
    x = 0.4
    for lab, w, fc, ec in zones:
        ax.add_patch(Rectangle((x, 1.05), w, 1.0, fc=fc, ec=ec, lw=1.8))
        ax.text(x + w / 2, 1.55, lab, ha="center", va="center", fontsize=8.4, color=ec,
                fontweight="bold", linespacing=1.25)
        if lab in ("A", "B", "C", "D"):
            ax.text(x + w / 2, 0.76, f"L = {w:.1f}", ha="center", fontsize=7.4, color=GREY)
        x += w
    _arrow(ax, (0.4, 2.50), (11.6, 2.50), color=NAVY, lw=2.0)
    ax.text(6.0, 2.78, "toutes les zones migrent à la MÊME vitesse v", ha="center",
            fontsize=9.4, color=NAVY, fontweight="bold")
    ax.text(6.0, 0.22, "la LONGUEUR de chaque zone est proportionnelle à la QUANTITÉ de "
            "l'analyte", ha="center", fontsize=8.4, color=GREY, style="italic")

    # ------------------------------------------ (b) champ auto-ajuste
    ax2 = fig.add_subplot(gs[1, 0])
    xs = np.array([0, 2.6, 2.6, 4.1, 4.1, 6.3, 6.3, 7.4, 7.4, 9.2, 9.2, 11.8])
    Ev = np.array([1.0, 1.0, 1.7, 1.7, 2.1, 2.1, 2.6, 2.6, 3.1, 3.1, 4.0, 4.0])
    ax2.step(xs, Ev, where="post", lw=2.6, color=PURPLE)
    ax2.fill_between(xs, 0, Ev, step="post", color=LPURPLE, alpha=0.65)
    ax2.set_xlabel("Position dans le train de zones (avant → arrière)")
    ax2.set_ylabel("Champ électrique local E")
    ax2.set_title("(b) Le champ local s'auto-ajuste : E ∝ 1/μ", color=NAVY, fontsize=10.5,
                  pad=8, loc="left")
    ax2.grid(alpha=0.26, ls=":")
    ax2.set_ylim(0, 5.4)
    ax2.text(0.9, 4.85, "μ élevée → E faible", fontsize=8.2, color=RED)
    ax2.text(9.9, 1.15, "μ faible\n→ E fort", fontsize=8.2, color=GREY, ha="center",
             linespacing=1.35)
    ax2.text(0.5, 0.055, "v = μ₁·E₁ = μ₂·E₂ = … = μₙ·Eₙ", transform=ax2.transAxes,
             ha="center", fontsize=9.6, color=PURPLE, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.35", fc="white", ec=PURPLE, lw=1.2))

    # ------------------------------------------ (c) auto-correction
    ax3 = fig.add_subplot(gs[1, 1])
    ax3.set_xlim(0, 10); ax3.set_ylim(0, 6.2); ax3.axis("off")
    ax3.set_title("(c) Mécanisme auto-correcteur", color=NAVY, fontsize=10.5, pad=8,
                  loc="left")

    ax3.add_patch(FancyBboxPatch((0.2, 3.55), 9.6, 2.20,
                                 boxstyle="round,pad=0.02,rounding_size=0.08",
                                 fc=LGREEN, ec=GREEN, lw=1.6))
    ax3.text(5.0, 5.18, "Molécule EN RETARD", ha="center", fontsize=9.0, color=GREEN,
             fontweight="bold")
    ax3.text(5.0, 4.22, "→ entre dans la zone de champ FORT\n→ accélérée → rattrape le train",
             ha="center", fontsize=8.2, color="#1B5E20", linespacing=1.55)

    ax3.add_patch(FancyBboxPatch((0.2, 1.00), 9.6, 2.20,
                                 boxstyle="round,pad=0.02,rounding_size=0.08",
                                 fc=LNAVY, ec=NAVY, lw=1.6))
    ax3.text(5.0, 2.63, "Molécule EN AVANCE", ha="center", fontsize=9.0, color=NAVY,
             fontweight="bold")
    ax3.text(5.0, 1.67, "→ entre dans la zone de champ FAIBLE\n→ ralentie → réintègre le train",
             ha="center", fontsize=8.2, color="#0D47A1", linespacing=1.55)

    ax3.text(5.0, 0.35, "C'est ce qui opère dans le gel de concentration de Laemmli",
             ha="center", fontsize=8.4, color=PURPLE, fontweight="bold", style="italic")

    fig.suptitle("Figure 10 — Isotachophorèse : zones jointives, champ auto-ajusté et "
                 "concentration automatique",
                 fontsize=13, fontweight="bold", color=NAVY, y=0.968)
    return _save(fig, outdir, "fig10_isotachophorese",
                 "Isotachophorèse : train de zones jointives, auto-ajustement du champ local et "
                 "mécanisme auto-correcteur à l'origine de l'empilement de Laemmli.")


# =============================================================================
# FIG 11 — Arbre decisionnel
# =============================================================================
def fig11_arbre_decisionnel(outdir):
    fig = plt.figure(figsize=(15.4, 8.4))
    ax = fig.add_axes([0.010, 0.015, 0.980, 0.895])
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")

    _box(ax, 34.0, 91.0, 32.0, 6.8, "NATURE DE L'ANALYTE ?", LNAVY, NAVY, 12.0, NAVY)

    _box(ax, 2.0, 80.5, 45.0, 6.0, "ACIDE NUCLÉIQUE", "#E3F2FD", BLUE, 11.0, BLUE)
    _box(ax, 53.0, 80.5, 45.0, 6.0, "PROTÉINE / PEPTIDE", LPURPLE, PURPLE, 11.0, PURPLE)
    _arrow(ax, (42.0, 91.0), (26.0, 86.8), color=NAVY, lw=1.8)
    _arrow(ax, (58.0, 91.0), (74.0, 86.8), color=NAVY, lw=1.8)

    # ---- geometrie en 4 colonnes par branche : aucune fleche ne traverse un cadre
    CW, GAP = 10.2, 1.4
    Y_Q, H_Q = 62.0, 11.5      # ligne « question »
    Y_S, H_S = 40.0, 14.5      # ligne « solution »

    def _branche(x0, couleur_q, fond_q, questions, solutions, y_src):
        for i, (q, sol) in enumerate(zip(questions, solutions)):
            x = x0 + i * (CW + GAP)
            cx = x + CW / 2
            _box(ax, x, Y_Q, CW, H_Q, q, fond_q, couleur_q, 8.0, couleur_q)
            _box(ax, x, Y_S, CW, H_S, sol, LGREEN, GREEN, 7.8, "#1B5E20")
            # branche → question (segment brise : aucun croisement de cadre)
            ax.plot([cx, cx], [y_src - 1.0, Y_Q + H_Q + 1.6], color=couleur_q, lw=1.3,
                    zorder=1)
            _arrow(ax, (cx, Y_Q + H_Q + 1.6), (cx, Y_Q + H_Q), color=couleur_q, lw=1.3)
            # question → solution
            _arrow(ax, (cx, Y_Q), (cx, Y_S + H_S), color=GREEN, lw=1.5)

    q_an = ["ADN linéaire\n0,1 – 20 kb\nTAILLE",
            "ADN\n5 – 1 000 pb\nHAUTE RÉSOLUTION",
            "ADN > 50 kb\nchromosomes\nTAILLE",
            "ARN totaux\nINTÉGRITÉ\net taille"]
    s_an = ["AGAROSE 0,7–2 %\nTAE ou TBE 0,5×\nGelRed / SYBR Safe\n5–10 V·cm⁻¹",
            "PAGE NATIVE 6–12 %\nTBE 0,5×\nSYBR Gold ou argent\nrésolution 1 pb",
            "PFGE — CHEF\nblocs d'agarose 1 %\npulses 5–120 s\n20 à 48 h",
            "AGAROSE 1,2 %\nformaldéhyde, MOPS\npH 7,0\nrapport 25S/18S"]
    q_pr = ["MASSE MOLAIRE\nprotéine\ndénaturée",
            "IDENTIFICATION\nspécifique\nd'une cible",
            "POINT\nISOÉLECTRIQUE\net isoformes",
            "COMPLEXE NATIF\nou activité\nenzymatique"]
    s_pr = ["SDS-PAGE Laemmli\n8–15 %T, Tris-glycine\nCoomassie, argent\nStain-Free",
            "SDS-PAGE puis\nWESTERN BLOT\nPVDF / nitrocellulose\nECL ou IR",
            "IEF sur strip IPG\npuis 2D-PAGE\nSYPRO Ruby\nCoomassie colloïdal",
            "PAGE NATIVE\nou BLUE-NATIVE\nzymogramme\nmigration à 4 °C"]

    _branche(1.6, BLUE, "#E8F4FD", q_an, s_an, Y_Q + H_Q + 7.0)
    _branche(52.6, PURPLE, LPURPLE, q_pr, s_pr, Y_Q + H_Q + 7.0)

    # barres de distribution horizontales (evitent tout croisement oblique)
    for x0, col in ((1.6, BLUE), (52.6, PURPLE)):
        xa = x0 + CW / 2
        xb = x0 + 3 * (CW + GAP) + CW / 2
        ax.plot([xa, xb], [Y_Q + H_Q + 7.0, Y_Q + H_Q + 7.0], color=col, lw=1.5, zorder=1)
        ax.plot([(xa + xb) / 2, (xa + xb) / 2], [80.5, Y_Q + H_Q + 7.0], color=col, lw=1.5,
                zorder=1)

    _box(ax, 1.6, 24.0, 45.0, 11.5,
         "BESOIN DE RAPIDITÉ, D'AUTOMATISATION ET\nDE QUANTIFICATION SUR 3 À 4 DÉCADES ?\n"
         "→  ÉLECTROPHORÈSE CAPILLAIRE  (CZE · CGE-SDS · cIEF)\n"
         "2 à 30 min · 10⁵ à 10⁶ plateaux · détection en ligne",
         LAMBER, AMBER, 8.8, "#8D6E00")
    _box(ax, 52.6, 24.0, 45.0, 11.5,
         "BESOIN DE RÉCUPÉRER L'ANALYTE (PRÉPARATIF) ?\n"
         "→  AGAROSE bas point de fusion, excision et fusion\n"
         "→  PAGE + électroélution\n"
         "→  jamais l'électrophorèse capillaire (nanolitres)",
         LAMBER, AMBER, 8.8, "#8D6E00")

    _box(ax, 1.6, 8.0, 96.0, 12.5,
         "DANS TOUS LES CAS — trois décisions indissociables\n"
         "1 · fixer le TAMPON et son pH, qui déterminent l'état de charge des analytes\n"
         "2 · dimensionner le RÉGIME ÉLECTRIQUE en fonction de l'évacuation de la chaleur "
         "(P = U·I)\n"
         "3 · choisir une RÉVÉLATION dont la sensibilité et la linéarité correspondent à "
         "l'usage prévu du résultat",
         LRED, RED, 9.0, RED)

    fig.suptitle("Figure 11 — Arbre décisionnel : de la nature de l'analyte à la technique "
                 "électrophorétique",
                 fontsize=13.5, fontweight="bold", color=NAVY, y=0.975)
    return _save(fig, outdir, "fig11_arbre_decisionnel",
                 "Arbre décisionnel complet reliant la nature de l'analyte au support, au tampon "
                 "et au mode de révélation.")


# =============================================================================
# FIG 12 — Synthese comparative
# =============================================================================
def fig12_synthese_comparative(outdir):
    fig = plt.figure(figsize=(14.6, 7.1))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.55], wspace=0.24,
                          left=0.045, right=0.985, top=0.865, bottom=0.115)

    crit = ["Résolution", "Sensibilité", "Rapidité", "Quantification",
            "Simplicité", "Coût\n(inversé)"]
    ang = np.linspace(0, 2 * np.pi, len(crit), endpoint=False).tolist()
    ang += ang[:1]
    ax = fig.add_subplot(gs[0, 0], polar=True)
    data = {"Agarose": [2, 2, 4, 2, 5, 5],
            "SDS-PAGE": [3, 3, 3, 3, 4, 4],
            "Western blot": [3, 5, 1, 3, 2, 2],
            "2D-PAGE": [5, 4, 1, 3, 1, 2],
            "CE / CGE": [5, 5, 5, 5, 3, 1]}
    cols = {"Agarose": TEAL, "SDS-PAGE": NAVY, "Western blot": PURPLE,
            "2D-PAGE": ORANGE, "CE / CGE": RED}
    for k, v in data.items():
        vv = v + v[:1]
        ax.plot(ang, vv, lw=2.0, color=cols[k], label=k)
        ax.fill(ang, vv, color=cols[k], alpha=0.10)
    ax.set_xticks(ang[:-1])
    ax.set_xticklabels(crit, fontsize=8.4)
    ax.set_yticks([1, 2, 3, 4, 5])
    ax.set_yticklabels(["1", "2", "3", "4", "5"], fontsize=7)
    ax.set_ylim(0, 5.4)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.22), fontsize=8, ncol=3)
    ax.set_title("(a) Profil comparatif (score 1–5)", color=NAVY, fontsize=10.5, pad=24)

    ax2 = fig.add_subplot(gs[0, 1])
    ax2.axis("off")
    head = ["Technique", "Analytes", "Résolution", "Sensibilité", "Durée", "Limite majeure"]
    rows = [["Agarose", "ADN, ARN", "2–5 % taille", "1–10 ng", "30 min–2 h",
             "médiocre < 200 pb"],
            ["PAGE native ADN", "ADN 5–1000 pb", "1 pb / 100", "0,1–1 ng", "1–3 h",
             "gamme étroite"],
            ["SDS-PAGE", "protéines", "1–5 kDa", "10–100 ng", "1–3 h",
             "masse apparente seule"],
            ["Tris-tricine", "peptides < 20 kDa", "0,5 kDa", "10–50 ng", "2–4 h",
             "basses masses seulement"],
            ["Western blot", "protéine ciblée", "= SDS-PAGE", "1–10 pg", "2 jours",
             "dépend de l'anticorps"],
            ["IEF (IPG)", "protéines", "0,01 unité pI", "10–50 ng", "4–20 h",
             "sensible aux sels"],
            ["2D-PAGE", "protéome", "1 500–3 000 taches", "1–10 ng", "2–3 jours",
             "biais membranaires"],
            ["Blue-Native", "complexes natifs", "modérée", "50–200 ng", "3–6 h",
             "masses relatives"],
            ["CE (CZE / CGE)", "quasi tous", "10⁵–10⁶ plateaux", "10⁻¹⁵ mol", "2–30 min",
             "non préparative, coût"],
            ["PFGE (CHEF)", "ADN 50 kb–10 Mb", "50 kb / 1 Mb", "10–50 ng", "20–48 h",
             "durée, blocs d'agarose"]]
    _table(ax2, head, rows, [0.155, 0.175, 0.155, 0.125, 0.125, 0.265], "", 7.6)
    ax2.set_title("(b) Synthèse critique des techniques du module", color=NAVY,
                  fontsize=10.5, pad=16)

    fig.suptitle("Figure 12 — Synthèse comparative critique des techniques électrophorétiques",
                 fontsize=13, fontweight="bold", color=NAVY, y=0.968)
    return _save(fig, outdir, "fig12_synthese_comparative",
                 "Synthèse comparative des techniques électrophorétiques : profil radar et "
                 "tableau critique.")


# =============================================================================
BUILDERS = [fig01_principe_electrophorese, fig02_forces_mobilite, fig03_appareillage_cuves,
            fig04_agarose_concentration, fig05_sds_page_laemmli, fig06_ief_gradient_ph,
            fig07_western_blot, fig08_2d_page, fig09_capillaire_pfge, fig10_isotachophorese,
            fig11_arbre_decisionnel, fig12_synthese_comparative]


def build_all(outdir: str) -> dict[str, str]:
    os.makedirs(outdir, exist_ok=True)
    print(f"[Module 6] Génération de {len(BUILDERS)} planches dans {outdir}")
    for f in BUILDERS:
        f(outdir)
    print(f"[Module 6] Terminé : {len(FIGS)} figures.")
    return FIGS


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Figures du Module 6 — Techniques d'électrophorèse")
    here = os.path.dirname(os.path.abspath(__file__))
    p.add_argument("--outdir", default=os.path.join(here, "..", "figures"))
    a = p.parse_args()
    build_all(os.path.abspath(a.outdir))
