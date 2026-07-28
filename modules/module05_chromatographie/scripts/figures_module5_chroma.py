#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 5 — TECHNIQUES DE CHROMATOGRAPHIE  (L3 Techniques de laboratoire)
 Script 1/5 : GENERATEUR DE FIGURES SCIENTIFIQUES
-----------------------------------------------------------------------------
 Produit 12 planches (PNG 300 dpi + SVG) utilisees par les scripts DOCX,
 PPTX et par la version HTML interactive.
 Charte : vert sombre chromatographie #0d4f3c.
 Dependances : matplotlib >= 3.5, numpy >= 1.21
 Usage       : python3 figures_module5_chroma.py [--outdir ../figures]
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
# CHARTE GRAPHIQUE COMMUNE (identique a la charte DOCX/PPTX du module 5)
# ----------------------------------------------------------------------------
GREEN = "#0d4f3c"      # vert sombre — couleur principale du module
LGREEN = "#E4F1EC"
TEAL = "#178f6d"
BLUE = "#1f6fb4"
LBLUE = "#E8F1FA"
AMBER = "#f9a825"
LAMBER = "#FFF8E1"
RED = "#a02c2c"        # rouge sobre des corriges
LRED = "#FBE9E9"
GREY = "#555555"
PURPLE = "#6a1b9a"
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

FIGS: dict[str, str] = {}   # nom_fichier -> legende (reutilisee par les autres scripts)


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


def _box(ax, x, y, w, h, label, fc, ec=GREEN, fs=9, tc="black", rad=0.02, lw=1.6):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle=f"round,pad=0.01,rounding_size={rad}",
                                fc=fc, ec=ec, lw=lw, zorder=2))
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
            fontsize=fs, color=tc, zorder=3, linespacing=1.35)


def _arrow(ax, p1, p2, color=GREEN, lw=1.8, style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle=style, mutation_scale=14,
                                 color=color, lw=lw, linestyle=ls, zorder=4))


def _gauss(x, mu, sigma, a=1.0):
    return a * np.exp(-((x - mu) ** 2) / (2 * sigma ** 2))


def _table(ax, head, rows, colw, title, fs=8.0):
    tb = ax.table(cellText=rows, colLabels=head, cellLoc="left", loc="center",
                  colWidths=colw)
    tb.auto_set_font_size(False)
    tb.set_fontsize(fs)
    tb.scale(1, 1.75)
    for (r, c), cell in tb.get_celld().items():
        cell.set_edgecolor("#B0BEC5")
        if r == 0:
            cell.set_facecolor(GREEN)
            cell.set_text_props(color="white", fontweight="bold")
        elif r % 2 == 0:
            cell.set_facecolor("#F2F8F5")
    if title:
        ax.set_title(title, color=GREEN, fontsize=10.5)
    return tb


# =============================================================================
# FIG 1 — Principe general d'une separation chromatographique
# =============================================================================
def fig01_principe_chromatographie(outdir):
    fig = plt.figure(figsize=(12, 6.4))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.15, 1], width_ratios=[1.25, 1],
                          hspace=0.38, wspace=0.22)

    # (a) migration differentielle dans la colonne
    ax = fig.add_subplot(gs[0, :])
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3.3)
    # geometrie de la colonne : bornes internes strictes pour les bandes
    COL_W, COL_BOT, COL_TOP = 1.5, 0.35, 2.70
    BAND_W = 1.30                      # < COL_W : la bande reste dans la colonne
    stages = [(0.4, "t = 0\ninjection"), (2.6, "t₁"), (4.8, "t₂"), (7.0, "t₃\nélution")]
    # positions des centres de bande (None = deja sorti de la colonne)
    posA = [2.45, 1.80, 1.10, 0.55]
    posB = [2.45, 1.35, 0.55, None]
    wA = [0.09, 0.14, 0.19, 0.24]
    wB = [0.09, 0.16, 0.22, 0.30]
    for k, (x0, lab) in enumerate(stages):
        ax.add_patch(Rectangle((x0, COL_BOT), COL_W, COL_TOP - COL_BOT,
                               fc="#F2F8F5", ec=GREEN, lw=1.8, zorder=1))
        # billes de phase stationnaire
        rng = np.random.default_rng(7 + k)
        for _ in range(90):
            bx = x0 + 0.08 + rng.random() * (COL_W - 0.16)
            by = COL_BOT + 0.07 + rng.random() * (COL_TOP - COL_BOT - 0.14)
            ax.add_patch(Circle((bx, by), 0.045, fc="#cfe3da", ec="#9dbfb2", lw=0.4, zorder=2))
        xc = x0 + COL_W / 2
        if k == 0:
            # a l'injection les deux solutes sont confondus en une bande unique
            ax.add_patch(Ellipse((xc, posA[0]), BAND_W, wA[0] * 2,
                                 fc=PURPLE, ec="none", alpha=0.80, zorder=3))
            ax.text(xc, posA[0] - 0.30, "A + B", ha="center", fontsize=7.4,
                    color=PURPLE, fontweight="bold", zorder=4)
        else:
            for pos, w, col in ((posA[k], wA[k], BLUE), (posB[k], wB[k], RED)):
                if pos is None:
                    continue
                # bornage strict : la bande reste entierement dans la colonne
                half = w
                yc = min(max(pos, COL_BOT + half + 0.03), COL_TOP - half - 0.03)
                ax.add_patch(Ellipse((xc, yc), BAND_W, half * 2,
                                     fc=col, ec="none", alpha=0.78, zorder=3))
        ax.text(xc, 0.03, lab, ha="center", va="top", fontsize=8.6,
                color=GREY, linespacing=1.3)
        if k < 3:
            _arrow(ax, (x0 + COL_W + 0.10, 1.5), (x0 + COL_W + 0.62, 1.5), color=GREY, lw=1.4)
    # le solute B est sorti de la derniere colonne : goutte collectee
    xlast = stages[3][0] + COL_W / 2
    ax.add_patch(Ellipse((xlast, 0.12), 0.34, 0.16, fc=RED, ec="none", alpha=0.78, zorder=3))
    ax.text(xlast + 0.30, 0.12, "B élué", fontsize=7.2, color=RED, va="center")
    ax.text(0.4, 2.98, "Phase mobile ↓   ·   Phase stationnaire = billes poreuses",
            fontsize=9.5, color=GREEN, fontweight="bold")
    # legende, a droite des colonnes (x > 8,7 : aucune superposition)
    ax.add_patch(Ellipse((9.00, 2.50), 0.42, 0.20, fc=BLUE, alpha=0.78))
    ax.text(9.28, 2.50, "Soluté A — faible k'\nélué le premier", fontsize=8.2, va="center",
            linespacing=1.3)
    ax.add_patch(Ellipse((9.00, 1.70), 0.42, 0.20, fc=RED, alpha=0.78))
    ax.text(9.28, 1.70, "Soluté B — fort k'\nélué le second", fontsize=8.2, va="center",
            linespacing=1.3)
    ax.text(8.80, 1.00, "La bande s'élargit\nau cours de la migration\n(van Deemter)",
            fontsize=8.0, color=GREY, style="italic", linespacing=1.35, va="top")
    ax.set_title("(a) Migration différentielle : la séparation résulte d'une différence de vitesse",
                 color=GREEN, fontsize=11, loc="left")

    # (b) chromatogramme et grandeurs
    ax2 = fig.add_subplot(gs[1, 0])
    t = np.linspace(0, 10, 2000)
    y = (_gauss(t, 1.2, 0.10, 0.55) + _gauss(t, 4.8, 0.16, 1.00)
         + _gauss(t, 5.9, 0.19, 0.82))
    ax2.plot(t, y, color=GREEN, lw=2.0)
    ax2.fill_between(t, 0, y, color=LGREEN, alpha=0.7)
    ax2.axvline(1.2, color=GREY, ls=":", lw=1.2)
    ax2.annotate("t₀\n(uracile)", xy=(1.2, 0.60), xytext=(0.15, 0.92), fontsize=8.4,
                 color=GREY, ha="left")
    for tr, lab, col in [(4.8, "t$_{R1}$", BLUE), (5.9, "t$_{R2}$", RED)]:
        ax2.axvline(tr, color=col, ls="--", lw=1.1, alpha=0.75)
        ax2.text(tr, 1.10, lab, ha="center", fontsize=9, color=col, fontweight="bold")
    ax2.annotate("", xy=(1.2, 0.35), xytext=(4.8, 0.35),
                 arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.3))
    ax2.text(3.0, 0.40, "t'$_{R1}$ = t$_{R1}$ − t₀", ha="center", fontsize=8.4, color=BLUE)
    # largeur a mi-hauteur du pic 2
    ax2.annotate("", xy=(5.9 - 0.188, 0.41), xytext=(5.9 + 0.188, 0.41),
                 arrowprops=dict(arrowstyle="<->", color=RED, lw=1.3))
    ax2.text(6.75, 0.45, "w$_{1/2}$", fontsize=8.6, color=RED)
    ax2.set_xlabel("Temps (min)")
    ax2.set_ylabel("Signal du détecteur")
    ax2.set_ylim(0, 1.28)
    ax2.set_xlim(0, 9)
    ax2.set_title("(b) Chromatogramme : lecture des grandeurs", color=GREEN, fontsize=10.5)

    # (c) formules
    ax3 = fig.add_subplot(gs[1, 1])
    ax3.axis("off")
    ax3.set_xlim(0, 10)
    ax3.set_ylim(0, 10)
    _box(ax3, 0.2, 7.6, 9.6, 2.1,
         "$k' = \\dfrac{t_R - t_0}{t_0}$          $\\alpha = \\dfrac{k'_2}{k'_1} \\geq 1$",
         LGREEN, GREEN, 13)
    _box(ax3, 0.2, 5.0, 9.6, 2.1,
         "$N = 5{,}54\\left(\\dfrac{t_R}{w_{1/2}}\\right)^2$          $H = \\dfrac{L}{N}$",
         LBLUE, BLUE, 13)
    _box(ax3, 0.2, 2.4, 9.6, 2.1,
         "$R_s = \\dfrac{\\sqrt{N}}{4}\\cdot\\dfrac{\\alpha-1}{\\alpha}\\cdot\\dfrac{k'}{1+k'}$",
         LAMBER, AMBER, 13)
    _box(ax3, 0.2, 0.2, 9.6, 1.8,
         "Cible universelle :  $R_s \\geq 1{,}5$  et  $2 \\leq k' \\leq 10$",
         LRED, RED, 11.5)
    ax3.set_title("(c) Grandeurs fondamentales", color=GREEN, fontsize=10.5)

    fig.suptitle("Figure 1 — Principe général d'une séparation chromatographique et grandeurs "
                 "fondamentales", fontsize=12.5, fontweight="bold", color=GREEN, y=0.99)
    return _save(fig, outdir, "fig01_principe_chromatographie",
                 "Principe général d'une séparation chromatographique : migration différentielle, "
                 "chromatogramme et grandeurs fondamentales.")


# =============================================================================
# FIG 2 — Equation de van Deemter
# =============================================================================
def fig02_van_deemter(outdir):
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.3),
                                  gridspec_kw={"width_ratios": [1.25, 1]})

    u = np.linspace(0.12, 5.0, 600)
    A, B, C = 8.0, 6.6, 1.72
    H = A + B / u + C * u
    uopt = np.sqrt(B / C)
    Hmin = A + 2 * np.sqrt(B * C)

    ax.plot(u, H, color=GREEN, lw=2.6, label="H = A + B/u + C·u", zorder=5)
    ax.plot(u, np.full_like(u, A), color=PURPLE, lw=1.6, ls="--",
            label=f"A = {A:.1f} µm — diffusion turbulente")
    ax.plot(u, B / u, color=BLUE, lw=1.6, ls="-.", label="B/u — diffusion longitudinale")
    ax.plot(u, C * u, color=ORANGE, lw=1.6, ls=":", label="C·u — transfert de masse")
    ax.plot([uopt], [Hmin], "o", color=RED, ms=10, zorder=6)
    ax.annotate(f"u$_{{opt}}$ = √(B/C) = {uopt:.2f} mm·s⁻¹\nH$_{{min}}$ = A + 2√(BC) = {Hmin:.1f} µm",
                xy=(uopt, Hmin), xytext=(uopt + 0.75, Hmin + 11),
                fontsize=9.2, color=RED, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=RED, lw=1.4))
    ax.axvline(uopt, color=RED, ls=":", lw=1.0, alpha=0.6)

    # courbe UHPLC (dp reduit)
    A2, B2, C2 = 3.0, 6.6, 0.30
    H2 = A2 + B2 / u + C2 * u
    ax.plot(u, H2, color=TEAL, lw=2.2, ls="-", alpha=0.9,
            label="UHPLC dp = 1,7 µm (A et C réduits)")
    ax.fill_between(u, H2, H, where=(H2 < H), color=TEAL, alpha=0.09)

    ax.set_xlabel("Vitesse linéaire de la phase mobile u (mm·s⁻¹)")
    ax.set_ylabel("Hauteur de plateau H (µm)")
    ax.set_ylim(0, 48)
    ax.set_xlim(0, 5)
    ax.legend(fontsize=8.3, loc="upper right")
    ax.grid(alpha=0.25, ls=":")
    ax.set_title("(a) Courbe H = f(u) et décomposition en trois termes",
                 color=GREEN, fontsize=11)

    ax2.axis("off")
    head = ["Terme", "Origine physique", "Expression", "Dépendance"]
    rows = [["A", "chemins multiples entre\nles particules", "A = 2λ·d$_p$",
             "indépendant de u\n∝ d$_p$"],
            ["B/u", "diffusion axiale\n(loi de Fick)", "B = 2γ·D$_M$",
             "domine à faible u\nmajeur en CPG"],
            ["C·u", "équilibre non instantané\nentre les deux phases",
             "C$_S$ ∝ d$_f^2$/D$_S$\nC$_M$ ∝ d$_p^2$/D$_M$",
             "domine à fort u\n∝ d$_p^2$"]]
    _table(ax2, head, rows, [0.10, 0.34, 0.26, 0.30],
           "(b) Les trois contributions à l'élargissement", 8.4)
    ax2.text(0.5, 0.045,
             "Conséquence UHPLC : d$_p$ ÷ 2,9  →  A et C fortement réduits\n"
             "→ branche droite aplatie → analyse rapide sans perte d'efficacité\n"
             "Prix à payer : ΔP × 8,6 (loi de Darcy ΔP ∝ η·L·u/d$_p^2$)",
             ha="center", va="bottom", fontsize=9, color=RED, fontweight="bold",
             transform=ax2.transAxes,
             bbox=dict(boxstyle="round,pad=0.5", fc=LRED, ec=RED, lw=1.3))

    fig.suptitle("Figure 2 — Équation de van Deemter H = A + B/u + C·u",
                 fontsize=12.5, fontweight="bold", color=GREEN)
    return _save(fig, outdir, "fig02_van_deemter",
                 "Équation de van Deemter : décomposition de l'élargissement des pics et vitesse "
                 "linéaire optimale.")


# =============================================================================
# FIG 3 — Plaque CCM et calcul du Rf
# =============================================================================
def fig03_ccm_plaque(outdir):
    fig = plt.figure(figsize=(12.4, 5.8))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.0, 1.15, 1.05], wspace=0.28)

    # (a) plaque developpee
    ax = fig.add_subplot(gs[0, 0])
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 10.6)
    ax.axis("off")
    ax.add_patch(Rectangle((0.5, 0.4), 5.0, 9.8, fc="#FCFCF8", ec="#8a8a8a", lw=1.6))
    # ligne de depot et front
    ax.plot([0.5, 5.5], [1.6, 1.6], color=GREY, lw=1.0, ls="--")
    ax.text(0.35, 1.6, "dépôt", ha="right", va="center", fontsize=8, color=GREY)
    ax.plot([0.5, 5.5], [9.2, 9.2], color=RED, lw=1.2, ls="--")
    ax.text(0.35, 9.2, "front", ha="right", va="center", fontsize=8, color=RED)
    # taches
    pistes = [(1.3, [0.38], ["Ala"], [BLUE]),
              (2.2, [0.69], ["Leu"], [TEAL]),
              (3.1, [0.15], ["Lys"], [PURPLE]),
              (4.2, [0.375, 0.70], ["", ""], [BLUE, TEAL])]
    for x, rfs, labs, cols in pistes:
        for rf, col in zip(rfs, cols):
            y = 1.6 + rf * (9.2 - 1.6)
            ax.add_patch(Ellipse((x, y), 0.62, 0.44, fc=col, ec=col, alpha=0.55, lw=1.2))
            ax.plot(x, y, "+", color="black", ms=6, mew=1.2)
    for x, lab in [(1.3, "Ala"), (2.2, "Leu"), (3.1, "Lys"), (4.2, "X")]:
        ax.text(x, 1.05, lab, ha="center", fontsize=9, fontweight="bold", color=GREEN)
    # cotes
    ax.annotate("", xy=(5.15, 1.6), xytext=(5.15, 9.2),
                arrowprops=dict(arrowstyle="<->", color=RED, lw=1.3))
    ax.text(5.3, 5.4, "d$_{front}$\n= 8,0 cm", fontsize=8.2, color=RED, va="center",
            rotation=90, ha="center")
    yA = 1.6 + 0.38 * 7.6
    ax.annotate("", xy=(0.72, 1.6), xytext=(0.72, yA),
                arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.3))
    ax.text(0.90, (1.6 + yA) / 2, "d$_{Ala}$", fontsize=8.2, color=BLUE, va="center")
    ax.set_title("(a) Plaque développée\net révélée à la ninhydrine", color=GREEN, fontsize=10.5)

    # (b) tableau Rf / k'
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.axis("off")
    head = ["Composé", "d (cm)", "Rf", "hRf", "k' = (1−Rf)/Rf"]
    rows = [["Alanine", "3,04", "0,380", "38", "1,63"],
            ["Leucine", "5,52", "0,690", "69", "0,449"],
            ["Lysine", "1,20", "0,150", "15", "5,67"],
            ["X — tache 1", "3,00", "0,375", "38", "1,67"],
            ["X — tache 2", "5,60", "0,700", "70", "0,429"]]
    _table(ax2, head, rows, [0.26, 0.16, 0.16, 0.13, 0.29],
           "(b) Exploitation quantitative", 8.4)
    ax2.text(0.5, 0.10, "Identification : X = alanine + leucine\n"
                        "(co-migration sur la même plaque, écart ≤ 0,01)",
             ha="center", fontsize=9, color=GREEN, fontweight="bold",
             transform=ax2.transAxes,
             bbox=dict(boxstyle="round,pad=0.45", fc=LGREEN, ec=GREEN, lw=1.2))

    # (c) fenetre optimale de Rf
    ax3 = fig.add_subplot(gs[0, 2])
    rf = np.linspace(0.02, 0.98, 400)
    kp = (1 - rf) / rf
    ax3.plot(rf, kp, color=GREEN, lw=2.4)
    ax3.axvspan(0.30, 0.50, color=LGREEN, alpha=0.95, label="fenêtre optimale 0,30–0,50")
    ax3.axvspan(0.0, 0.10, color=LRED, alpha=0.7)
    ax3.axvspan(0.85, 1.0, color=LRED, alpha=0.7)
    ax3.text(0.05, 7.5, "trop\nretenu", fontsize=8, color=RED, ha="center")
    ax3.text(0.93, 7.5, "non\nretenu", fontsize=8, color=RED, ha="center")
    ax3.text(0.40, 6.2, "zone de\nrésolution\nmaximale", fontsize=8.6, color=GREEN,
             ha="center", fontweight="bold")
    ax3.set_xlabel("Rapport frontal Rf")
    ax3.set_ylabel("Facteur de rétention k' équivalent")
    ax3.set_ylim(0, 10)
    ax3.set_xlim(0, 1)
    ax3.grid(alpha=0.25, ls=":")
    ax3.set_title("(c) Relation k' = (1−Rf)/Rf", color=GREEN, fontsize=10.5)

    fig.suptitle("Figure 3 — Chromatographie sur couche mince : plaque, rapport frontal et fenêtre "
                 "optimale", fontsize=12.5, fontweight="bold", color=GREEN)
    return _save(fig, outdir, "fig03_ccm_plaque",
                 "Plaque de CCM développée, calcul des rapports frontaux et fenêtre optimale "
                 "0,30 < Rf < 0,50.")


# =============================================================================
# FIG 4 — Architecture d'une chaine HPLC
# =============================================================================
def fig04_hplc_architecture(outdir):
    fig, (ax, ax2) = plt.subplots(2, 1, figsize=(12.6, 7.4),
                                  gridspec_kw={"height_ratios": [1.35, 1]})
    ax.axis("off")
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 8.4)

    # reservoirs
    for i, (lab, col) in enumerate([("Voie A\neau / tampon", LBLUE),
                                    ("Voie B\nACN / MeOH", LAMBER)]):
        _box(ax, 0.3, 5.6 - i * 2.5, 2.3, 1.9, lab, col, GREEN, 8.5)
    _arrow(ax, (2.7, 6.55), (3.5, 5.6))
    _arrow(ax, (2.7, 4.05), (3.5, 5.0))
    _box(ax, 3.5, 4.5, 1.9, 1.8, "Dégazeur\nà membrane", "#F2F8F5", GREEN, 8.5)
    _arrow(ax, (5.5, 5.4), (6.3, 5.4))
    _box(ax, 6.3, 4.3, 2.4, 2.2, "POMPE\nbinaire HP\nou quaternaire BP",
         LGREEN, GREEN, 8.7)
    ax.text(7.5, 3.95, "0,1–5 mL·min⁻¹\n≤ 400 / 1 500 bar", ha="center", va="top",
            fontsize=7.6, color=GREY)
    _arrow(ax, (8.8, 5.4), (9.6, 5.4))
    _box(ax, 9.6, 4.3, 2.3, 2.2, "INJECTEUR\nvanne 6 voies\nboucle calibrée",
         LGREEN, GREEN, 8.7)
    ax.text(10.75, 3.95, "1–100 µL\nCV ≤ 1 %", ha="center", va="top", fontsize=7.6, color=GREY)
    _arrow(ax, (11.9, 5.4), (12.7, 5.4))
    # four + colonne
    ax.add_patch(FancyBboxPatch((12.7, 3.6), 3.6, 3.3,
                                boxstyle="round,pad=0.02,rounding_size=0.06",
                                fc="#FAFAF5", ec=GREY, lw=1.4, ls="--", zorder=1))
    ax.text(14.5, 7.05, "FOUR ± 0,1 °C", ha="center", va="bottom", fontsize=8.2,
            color=GREY, fontweight="bold")
    _box(ax, 12.95, 5.5, 1.0, 1.0, "pré-\ncol.", "#E0EFE7", GREEN, 7.4)
    _box(ax, 13.2, 4.0, 2.9, 1.2, "COLONNE C18\n150 × 4,6 mm · 5 µm", LGREEN, GREEN, 8.4)
    _arrow(ax, (16.3, 5.4), (17.1, 5.4))
    _box(ax, 17.1, 4.3, 2.5, 2.2, "DÉTECTEUR\nUV-DAD / FLD\nRID / ELSD / MS",
         LBLUE, BLUE, 8.7)
    _arrow(ax, (18.35, 4.3), (18.35, 3.2), color=BLUE)
    _box(ax, 16.4, 1.4, 3.4, 1.8, "ACQUISITION\nintégration · étalonnage\naudit trail",
         "#EFEFEF", GREY, 8.4)
    # dechets
    _box(ax, 12.6, 1.4, 2.6, 1.4, "Déchets\nsolvants", LRED, RED, 8.2)
    _arrow(ax, (17.1, 4.6), (15.2, 2.3), color=RED, ls="--", lw=1.3)

    ax.text(0.3, 7.9, "Chaîne HPLC — sept modules fonctionnels",
            fontsize=11, color=GREEN, fontweight="bold")
    ax.text(0.3, 0.9, "Volume extra-colonne (tubulures, cellule) : σ²$_{tube}$ = π·r⁴·L/(24·D$_M$) "
                      "— critique en UHPLC : d.i. 0,17 mm maximum entre colonne et détecteur",
            fontsize=8.6, color=RED, style="italic")

    # bandeau bas : comparatif HPLC / UHPLC
    ax2.axis("off")
    head = ["Paramètre", "HPLC 5 µm", "UHPLC 1,7 µm", "Facteur"]
    rows = [["Colonne", "150 × 4,6 mm", "50 × 2,1 mm", "L ÷ 3"],
            ["Débit", "1,0 mL·min⁻¹", "0,4 mL·min⁻¹", "÷ 2,5"],
            ["Pression", "150 bar", "700 bar", "× 4,7"],
            ["Durée d'analyse", "20 min", "3 min", "÷ 6,7"],
            ["Solvant / injection", "20 mL", "1,2 mL", "÷ 17"],
            ["Largeur de pic w½", "12 s", "1,8 s", "÷ 6,7"],
            ["Fréquence d'acquisition", "5 Hz", "40 Hz", "× 8"]]
    _table(ax2, head, rows, [0.30, 0.24, 0.24, 0.16],
           "Transposition HPLC → UHPLC à séparation équivalente", 8.6)

    fig.suptitle("Figure 4 — Architecture d'une chaîne HPLC/UHPLC",
                 fontsize=12.5, fontweight="bold", color=GREEN, y=0.995)
    return _save(fig, outdir, "fig04_hplc_architecture",
                 "Architecture d'une chaîne HPLC : des réservoirs au traitement des données, et "
                 "transposition vers l'UHPLC.")


# =============================================================================
# FIG 5 — Detecteur a barrette de diodes : donnees 3D
# =============================================================================
def fig05_dad_3d(outdir):
    from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
    fig = plt.figure(figsize=(12.6, 5.6))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.25, 1.0, 1.0], wspace=0.24)

    t = np.linspace(0, 8, 160)
    lam = np.linspace(210, 360, 140)
    T, L = np.meshgrid(t, lam)
    # trois analytes de spectres distincts
    Z = (_gauss(T, 2.4, 0.20) * (_gauss(L, 254, 16) + 0.55 * _gauss(L, 292, 12))
         + 0.85 * _gauss(T, 4.3, 0.22) * (_gauss(L, 273, 18) + 0.35 * _gauss(L, 226, 12))
         + 0.65 * _gauss(T, 6.0, 0.26) * (_gauss(L, 310, 22) + 0.40 * _gauss(L, 240, 14)))

    ax = fig.add_subplot(gs[0, 0], projection="3d")
    ax.plot_surface(T, L, Z, cmap="viridis", rstride=3, cstride=3,
                    linewidth=0.15, antialiased=True, alpha=0.95)
    ax.set_xlabel("temps (min)", fontsize=8.5, labelpad=-2)
    ax.set_ylabel("λ (nm)", fontsize=8.5, labelpad=-2)
    ax.set_zlabel("A (mAU)", fontsize=8.5, labelpad=-4)
    ax.tick_params(labelsize=7)
    ax.view_init(elev=32, azim=-58)
    ax.set_title("(a) Matrice 3D absorbance = f(t, λ)", color=GREEN, fontsize=10.5, pad=0)

    # (b) chromatogrammes extraits
    ax2 = fig.add_subplot(gs[0, 1])
    for wl, col, lab in [(254, BLUE, "254 nm"), (273, GREEN, "273 nm"), (310, ORANGE, "310 nm")]:
        idx = np.argmin(np.abs(lam - wl))
        ax2.plot(t, Z[idx, :], color=col, lw=1.9, label=lab)
    ax2.set_xlabel("Temps (min)")
    ax2.set_ylabel("Absorbance (mAU)")
    ax2.legend(fontsize=8.2, title="λ extraite", title_fontsize=8)
    ax2.grid(alpha=0.25, ls=":")
    ax2.set_title("(b) Chromatogrammes extraits a posteriori\nsans réinjection",
                  color=GREEN, fontsize=10.5)

    # (c) purete de pic
    ax3 = fig.add_subplot(gs[0, 2])
    idx_front = np.argmin(np.abs(t - 4.10))
    idx_top = np.argmin(np.abs(t - 4.30))
    idx_queue = np.argmin(np.abs(t - 4.52))
    for i, (col, lab, ls) in [(idx_front, (BLUE, "front du pic", "--")),
                              (idx_top, (GREEN, "sommet", "-")),
                              (idx_queue, (RED, "queue du pic", ":"))]:
        s = Z[:, i]
        ax3.plot(lam, s / s.max(), color=col, lw=1.9, ls=ls, label=lab)
    ax3.set_xlabel("Longueur d'onde (nm)")
    ax3.set_ylabel("Absorbance normalisée")
    ax3.legend(fontsize=8.2)
    ax3.grid(alpha=0.25, ls=":")
    ax3.set_title("(c) Contrôle de pureté de pic\nspectres superposables = pic pur",
                  color=GREEN, fontsize=10.5)
    ax3.text(0.5, -0.30, "Divergence des spectres → coélution invisible\n"
                         "sur un chromatogramme monochromatique\n"
                         "→ preuve de spécificité exigée par l'ICH Q2(R1)",
             transform=ax3.transAxes, ha="center", va="top", fontsize=8.4, color=RED,
             bbox=dict(boxstyle="round,pad=0.4", fc=LRED, ec=RED, lw=1.1))

    fig.suptitle("Figure 5 — Détecteur à barrette de diodes (DAD) : données tridimensionnelles",
                 fontsize=12.5, fontweight="bold", color=GREEN)
    return _save(fig, outdir, "fig05_dad_3d",
                 "Détecteur à barrette de diodes : matrice 3D, extraction de chromatogrammes et "
                 "contrôle de pureté de pic.")


# =============================================================================
# FIG 6 — Calibration SEC
# =============================================================================
def fig06_sec_calibration(outdir):
    fig = plt.figure(figsize=(12.6, 6.0))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.05, 1.15, 0.95], wspace=0.28,
                          top=0.80, bottom=0.11)

    stds = [("Thyroglobuline", 669, 9.60), ("Ferritine", 440, 10.90),
            ("Aldolase", 158, 13.10), ("BSA", 66, 15.00),
            ("Ovalbumine", 44, 16.10), ("Anh. carbonique", 29, 17.40)]
    V0, Vt = 8.00, 22.00
    ve = np.array([s[2] for s in stds])
    mm = np.array([s[1] for s in stds])
    logm = np.log10(mm)
    a, b = np.polyfit(ve, logm, 1)
    r2 = 1 - np.sum((logm - (a * ve + b)) ** 2) / np.sum((logm - logm.mean()) ** 2)

    # (a) chromatogramme SEC
    ax = fig.add_subplot(gs[0, 0])
    v = np.linspace(7, 23, 1400)
    sig = (0.28 * _gauss(v, 11.50, 0.30) + 1.00 * _gauss(v, 14.20, 0.34)
           + 0.10 * _gauss(v, 18.6, 0.30))
    ax.plot(v, sig, color=GREEN, lw=2.1)
    ax.fill_between(v, 0, sig, color=LGREEN, alpha=0.75)
    ax.axvline(V0, color=GREY, ls="--", lw=1.2)
    ax.text(V0, 1.10, "V₀\n(Blue Dextran)", fontsize=7.8, color=GREY, ha="center")
    ax.axvline(Vt, color=GREY, ls="--", lw=1.2)
    ax.text(Vt, 1.10, "Vt\n(acétone)", fontsize=7.8, color=GREY, ha="center")
    ax.annotate("agrégats\n6,5 %", xy=(11.5, 0.30), xytext=(9.1, 0.66), fontsize=8.4,
                color=RED, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=RED, lw=1.2))
    ax.annotate("monomère\n93,5 % — 95 kDa", xy=(14.2, 1.00), xytext=(15.6, 0.86),
                fontsize=8.4, color=GREEN, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.2))
    ax.set_xlabel("Volume d'élution Ve (mL)")
    ax.set_ylabel("A₂₈₀ (normalisée)")
    ax.set_ylim(0, 1.30)
    ax.set_title("(a) Chromatogramme SEC :\nles grosses molécules sortent d'abord",
                 color=GREEN, fontsize=10.5)

    # (b) droite de calibration
    ax2 = fig.add_subplot(gs[0, 1])
    xx = np.linspace(9.0, 18.2, 100)
    ax2.plot(xx, a * xx + b, color=GREEN, lw=2.0, zorder=2)
    ax2.plot(ve, logm, "o", color=BLUE, ms=8, zorder=4, label="standards globulaires")
    for name, m, x in stds:
        ax2.annotate(f"{name}\n{m} kDa", xy=(x, np.log10(m)), xytext=(x + 0.25, np.log10(m) + 0.13),
                     fontsize=7.2, color=GREY)
    # echantillon : interpolation sur le segment encadrant (aldolase-BSA),
    # methode retenue dans l'exercice 7 du fascicule de TD
    ve_x = 14.20
    (v1, m1), (v2, m2) = (13.10, 158.0), (15.00, 66.0)
    pente_loc = (np.log10(m2) - np.log10(m1)) / (v2 - v1)
    logm_x = np.log10(m1) + pente_loc * (ve_x - v1)
    ax2.plot([ve_x, ve_x], [1.2, logm_x], color=RED, ls=":", lw=1.4)
    ax2.plot([9.0, ve_x], [logm_x, logm_x], color=RED, ls=":", lw=1.4)
    ax2.plot(ve_x, logm_x, "D", color=RED, ms=9, zorder=5, label="échantillon P")
    ax2.text(9.15, logm_x + 0.07, f"M = {10**logm_x:.0f} kDa\n(interpolation locale)",
             fontsize=8.4, color=RED, fontweight="bold", linespacing=1.3)
    ax2.axvspan(7, V0, color=LRED, alpha=0.5)
    ax2.axvspan(Vt, 23, color=LRED, alpha=0.5)
    ax2.text(0.03, 0.05, f"log M = {b:.3f} − {abs(a):.4f}·Ve\nR² = {r2:.4f}",
             transform=ax2.transAxes, fontsize=8.8, color=GREEN, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.4", fc=LGREEN, ec=GREEN, lw=1.1))
    ax2.set_xlabel("Volume d'élution Ve (mL)")
    ax2.set_ylabel("log₁₀ M (M en kDa)")
    ax2.set_xlim(9.0, 18.5)
    ax2.set_ylim(1.2, 3.05)
    ax2.legend(fontsize=8, loc="upper right")
    ax2.grid(alpha=0.25, ls=":")
    ax2.set_title("(b) Droite de calibration log M = f(Ve)", color=GREEN, fontsize=10.5)

    # (c) formules et polydispersite
    ax3 = fig.add_subplot(gs[0, 2])
    ax3.axis("off")
    ax3.set_xlim(0, 10)
    ax3.set_ylim(0, 10)
    _box(ax3, 0.1, 7.5, 9.8, 2.3, "", LGREEN, GREEN, 10.5)
    ax3.text(5.0, 8.95, "$K_{av} = \\dfrac{V_e - V_0}{V_t - V_0}$", ha="center",
             va="center", fontsize=12.5)
    ax3.text(5.0, 7.95, "0 = exclusion  ·  1 = perméation totale", ha="center",
             va="center", fontsize=8.0)
    _box(ax3, 0.1, 5.0, 9.8, 2.3,
         "$M_n = \\dfrac{\\sum h_i}{\\sum h_i/M_i}$      "
         "$M_w = \\dfrac{\\sum h_i M_i}{\\sum h_i}$",
         LBLUE, BLUE, 11)
    _box(ax3, 0.1, 2.9, 9.8, 1.7,
         "Polydispersité  Ð = $M_w / M_n \\geq 1$", LAMBER, AMBER, 11.5)
    _box(ax3, 0.1, 0.2, 9.8, 2.3,
         "Spécification biopharmaceutique :\nmonomère ≥ 95 %  ·  agrégats ≤ 5 %\n"
         "Ici 6,5 % → LOT NON CONFORME", LRED, RED, 9.0)
    ax3.set_title("(c) Grandeurs de la SEC", color=GREEN, fontsize=10.5)

    fig.suptitle("Figure 6 — Chromatographie d'exclusion stérique : calibration en masse et "
                 "quantification des agrégats", fontsize=12.5, fontweight="bold", color=GREEN)
    return _save(fig, outdir, "fig06_sec_calibration",
                 "SEC : chromatogramme, droite de calibration log M = f(Ve) et quantification des "
                 "agrégats.")


# =============================================================================
# FIG 7 — Affinite IMAC His-Tag
# =============================================================================
def fig07_affinite_his_tag(outdir):
    fig = plt.figure(figsize=(12.6, 6.2))
    gs = fig.add_gridspec(2, 2, width_ratios=[1.15, 1.0], height_ratios=[1.25, 1.0],
                          hspace=0.34, wspace=0.20)

    # (a) chelation Ni-NTA / His-Tag
    ax = fig.add_subplot(gs[0, 0])
    ax.axis("off")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    # bille de support
    ax.add_patch(Circle((1.35, 3.30), 1.55, fc="#DCE9E3", ec=GREEN, lw=2.0))
    ax.text(1.35, 3.30, "Bille\nagarose", ha="center", va="center", fontsize=8.4, color=GREEN)
    # bras espaceur + NTA (label sous le trait, sans recouvrement)
    ax.plot([2.90, 4.20], [3.30, 3.30], color=GREY, lw=2.4)
    ax.text(3.55, 3.60, "bras espaceur", fontsize=7.2, color=GREY, ha="center", va="bottom")
    _box(ax, 4.20, 2.70, 1.30, 1.20, "NTA", LGREEN, GREEN, 9.2)
    # metal
    NIX, NIY, NIR = 6.55, 3.30, 0.56
    ax.plot([5.50, NIX - NIR], [3.30, 3.30], color=GREEN, lw=1.6)
    ax.add_patch(Circle((NIX, NIY), NIR, fc=TEAL, ec=GREEN, lw=1.8, zorder=4))
    ax.text(NIX, NIY, "Ni²⁺", ha="center", va="center", fontsize=9.5,
            color="white", fontweight="bold", zorder=5)
    # 4 sites de coordination occupes par le NTA (vers la gauche/bas)
    for ang in (145, 180, 215, 250):
        x2 = NIX + 1.02 * np.cos(np.radians(ang))
        y2 = NIY + 1.02 * np.sin(np.radians(ang))
        ax.plot([NIX + NIR * np.cos(np.radians(ang)), x2],
                [NIY + NIR * np.sin(np.radians(ang)), y2],
                color=GREEN, lw=1.3, ls="--")
    ax.text(5.20, 1.55, "4 sites occupés\npar le NTA", fontsize=7.2, color=GREEN,
            ha="center", va="top")
    # 2 sites libres : histidines du tag (vers la droite)
    his_pos = []
    for ang in (38, 322):
        x2 = NIX + 1.42 * np.cos(np.radians(ang))
        y2 = NIY + 1.42 * np.sin(np.radians(ang))
        ax.plot([NIX + NIR * np.cos(np.radians(ang)), x2 - 0.34 * np.cos(np.radians(ang))],
                [NIY + NIR * np.sin(np.radians(ang)), y2 - 0.34 * np.sin(np.radians(ang))],
                color=RED, lw=1.9)
        ax.add_patch(Circle((x2, y2), 0.34, fc=LRED, ec=RED, lw=1.5, zorder=4))
        ax.text(x2, y2, "His", ha="center", va="center", fontsize=6.8, color=RED, zorder=5)
        his_pos.append((x2, y2))
    ax.text(7.55, 1.55, "2 sites libres →\ncoordination des\nimidazoles His", fontsize=7.2,
            color=RED, ha="center", va="top")
    # chaine His-Tag reliant les deux His puis la proteine
    xs = np.linspace(his_pos[0][0] + 0.30, 9.05, 60)
    ax.plot(xs, 3.30 + 0.75 + 0.20 * np.sin(np.linspace(0, 4 * np.pi, 60)),
            color=RED, lw=2.0)
    ax.plot([his_pos[1][0] + 0.28, 8.30], [his_pos[1][1], 3.30 + 0.55],
            color=RED, lw=2.0)
    ax.text(8.55, 5.05, "His₆-Tag", fontsize=8.2, color=RED, fontweight="bold", ha="center")
    # proteine
    ax.add_patch(Ellipse((10.45, 4.05), 2.55, 2.0, fc=LBLUE, ec=BLUE, lw=2.0, zorder=3))
    ax.text(10.45, 4.05, "Protéine\nd'intérêt", ha="center", va="center", fontsize=8.4,
            color=BLUE, zorder=4)
    ax.text(0.15, 6.35, "Support — bras — NTA — Ni²⁺ — His-Tag — protéine",
            fontsize=9.6, color=GREEN, fontweight="bold")
    ax.set_title("(a) Principe de l'IMAC Ni-NTA", color=GREEN, fontsize=11, loc="left")

    # (b) chromatogramme de purification
    ax2 = fig.add_subplot(gs[0, 1])
    v = np.linspace(0, 42, 1600)
    imid = np.piecewise(v, [v < 12, (v >= 12) & (v < 20), (v >= 20) & (v < 27),
                            (v >= 27) & (v < 34), v >= 34],
                        [10, 20, 40, 250, 500])
    a280 = (2.4 * _gauss(v, 4.5, 1.5) + 0.45 * _gauss(v, 14.5, 1.1)
            + 0.22 * _gauss(v, 22.5, 0.9) + 1.55 * _gauss(v, 29.5, 1.0)
            + 0.18 * _gauss(v, 36.0, 0.9))
    ax2.plot(v, a280, color=GREEN, lw=2.0, label="A₂₈₀")
    ax2.fill_between(v, 0, a280, color=LGREEN, alpha=0.6)
    axb = ax2.twinx()
    axb.plot(v, imid, color=ORANGE, lw=1.8, ls="--", label="imidazole")
    axb.set_ylabel("Imidazole (mM)", color=ORANGE, fontsize=9)
    axb.tick_params(axis="y", labelcolor=ORANGE, labelsize=8)
    axb.set_ylim(0, 560)
    for x, lab, col in [(4.5, "flow-through\n(non fixé)", GREY), (14.5, "lavage\n20 mM", GREY),
                        (29.5, "ÉLUTION\n250 mM", RED)]:
        ax2.annotate(lab, xy=(x, 0.1), xytext=(x, 2.75), fontsize=7.8, color=col,
                     ha="center", fontweight="bold" if col == RED else "normal")
    ax2.set_xlabel("Volume élué (mL)")
    ax2.set_ylabel("A₂₈₀", color=GREEN)
    ax2.set_ylim(0, 3.1)
    ax2.set_title("(b) Chromatogramme d'une purification IMAC", color=GREEN, fontsize=10.5)

    # (c) tableau des etiquettes
    ax3 = fig.add_subplot(gs[1, 0])
    ax3.axis("off")
    head = ["Étiquette", "Taille", "Ligand immobilisé", "Élution"]
    rows = [["His₆–His₁₀", "0,8–1,4 kDa", "Ni-NTA, Co-TALON", "imidazole 250–500 mM"],
            ["GST", "26 kDa", "glutathion immobilisé", "glutathion réduit 20 mM"],
            ["MBP", "42 kDa", "amylose réticulé", "maltose 10 mM"],
            ["FLAG", "1 kDa", "anticorps M1/M2", "peptide FLAG ou EDTA"],
            ["Strep-tag II", "1 kDa", "Strep-Tactin", "desthiobiotine 2,5 mM"]]
    _table(ax3, head, rows, [0.19, 0.17, 0.31, 0.33],
           "(c) Étiquettes de purification par affinité", 7.8)

    # (d) incompatibilites
    ax4 = fig.add_subplot(gs[1, 1])
    ax4.axis("off")
    ax4.set_xlim(0, 10)
    ax4.set_ylim(0, 10)
    _box(ax4, 0.1, 6.9, 9.8, 2.7,
         "EDTA / EGTA  ✖\nlog K(Ni-EDTA) = 18,6 > log K(Ni-NTA) = 11,5\n"
         "→ décapage complet de la colonne", LRED, RED, 9)
    _box(ax4, 0.1, 3.8, 9.8, 2.7,
         "DTT / β-mercaptoéthanol > 1 mM  ✖\nréduction du Ni²⁺, noircissement\n"
         "→ remplacer par TCEP 1–5 mM", LRED, RED, 9)
    _box(ax4, 0.1, 0.6, 9.8, 2.7,
         "Imidazole 10 mM dans le tampon de fixation  ✔\nbloque les His de surface des "
         "contaminants\n→ pureté nettement améliorée", LGREEN, GREEN, 9)
    ax4.set_title("(d) Points de vigilance", color=GREEN, fontsize=10.5)

    fig.suptitle("Figure 7 — Chromatographie d'affinité : IMAC Ni-NTA et étiquettes de purification",
                 fontsize=12.5, fontweight="bold", color=GREEN, y=0.995)
    return _save(fig, outdir, "fig07_affinite_his_tag",
                 "Chromatographie d'affinité IMAC : chélation Ni-NTA/His-Tag, chromatogramme de "
                 "purification et incompatibilités.")


# =============================================================================
# FIG 8 — Injecteurs de CPG
# =============================================================================
def fig08_gc_injecteur(outdir):
    fig, axes = plt.subplots(1, 3, figsize=(12.8, 5.4))

    def draw_injector(ax, titre, split_open, on_col=False):
        ax.axis("off")
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        # corps de l'injecteur
        ax.add_patch(FancyBboxPatch((2.6, 2.0), 4.0, 6.0,
                                    boxstyle="round,pad=0.02,rounding_size=0.15",
                                    fc="#F5F5F0", ec=GREY, lw=2.0))
        # liner
        ax.add_patch(Rectangle((3.6, 2.6), 2.0, 4.6, fc="#EAF2EE", ec=GREEN, lw=1.5))
        ax.text(4.6, 7.55, "insert (liner)", fontsize=7.4, color=GREEN, ha="center",
                va="bottom")
        # seringue
        ax.plot([4.6, 4.6], [8.05, 9.35], color=GREY, lw=3.5)
        ax.add_patch(Rectangle((4.28, 8.85), 0.65, 0.85, fc="#DDD", ec=GREY, lw=1.2))
        ax.text(5.15, 9.28, "seringue", fontsize=7.4, color=GREY, va="center")
        if on_col:
            ax.plot([4.6, 4.6], [8.05, 2.1], color=RED, lw=1.6, ls="-")
            # annotation deportee a gauche : n'entre pas en conflit avec la purge split
            ax.annotate("aiguille jusque\ndans la colonne", xy=(4.6, 4.3),
                        xytext=(1.55, 4.05), fontsize=7.2, color=RED, ha="center",
                        arrowprops=dict(arrowstyle="->", color=RED, lw=1.0))
        # gaz vecteur
        _arrow(ax, (1.15, 6.6), (2.6, 6.6), color=BLUE, lw=2.0)
        ax.text(1.10, 7.00, "gaz vecteur", fontsize=7.4, color=BLUE, va="bottom")
        # septum purge (en haut)
        _arrow(ax, (6.25, 7.70), (7.85, 7.70), color=GREY, lw=1.2, style="->")
        ax.text(7.95, 7.70, "purge\nseptum", fontsize=6.8, color=GREY, va="center")
        # sortie split (plus bas, bien separee de la purge septum)
        if split_open:
            _arrow(ax, (6.6, 5.85), (8.30, 5.85), color=RED, lw=2.4)
            ax.text(7.45, 5.35, "purge SPLIT\n(vanne ouverte)", fontsize=7.2, color=RED,
                    ha="center", va="top")
        else:
            ax.plot([6.6, 8.05], [5.85, 5.85], color=GREY, lw=1.6, ls="--", alpha=0.6)
            ax.plot([7.85, 8.35], [5.60, 6.10], color=RED, lw=2.2)
            ax.plot([7.85, 8.35], [6.10, 5.60], color=RED, lw=2.2)
            ax.text(7.55, 5.20, "vanne FERMÉE", fontsize=7.2, color=RED, ha="center",
                    va="top")
        # colonne
        ax.add_patch(Rectangle((4.38, 0.35), 0.46, 1.65, fc=LGREEN, ec=GREEN, lw=1.5))
        ax.text(5.10, 1.05, "colonne\ncapillaire", fontsize=7.2, color=GREEN, va="center")
        ax.set_title(titre, color=GREEN, fontsize=10.5)

    draw_injector(axes[0], "(a) SPLIT", True)
    axes[0].text(5, -0.75, "Rapport 1:10 à 1:500\nC > 10 mg·L⁻¹\n"
                           "Bande étroite, pics fins\n⚠ discrimination des lourds",
                 ha="center", va="top", fontsize=8.4, color=GREY,
                 bbox=dict(boxstyle="round,pad=0.4", fc=LBLUE, ec=BLUE, lw=1.1))

    draw_injector(axes[1], "(b) SPLITLESS", False)
    axes[1].text(5, -0.75, "Vanne fermée 0,5–2 min\nC < 1 mg·L⁻¹ (traces)\n"
                           "Sensibilité maximale\n⚠ exige un effet de solvant\n"
                           "(four initial 20 °C < T$_{éb}$ solvant)",
                 ha="center", va="top", fontsize=8.4, color=GREY,
                 bbox=dict(boxstyle="round,pad=0.4", fc=LAMBER, ec=AMBER, lw=1.1))

    draw_injector(axes[2], "(c) ON-COLUMN", False, on_col=True)
    axes[2].text(5, -0.75, "Dépôt direct du liquide\nTraces, composés thermolabiles\n"
                           "Aucune discrimination\n⚠ exige des extraits très propres\n"
                           "(pré-colonne de garde obligatoire)",
                 ha="center", va="top", fontsize=8.4, color=GREY,
                 bbox=dict(boxstyle="round,pad=0.4", fc=LGREEN, ec=GREEN, lw=1.1))

    fig.suptitle("Figure 8 — Modes d'injection en chromatographie en phase gazeuse",
                 fontsize=12.5, fontweight="bold", color=GREEN, y=1.0)
    fig.subplots_adjust(bottom=0.24)
    return _save(fig, outdir, "fig08_gc_injecteur",
                 "Modes d'injection en CPG : split, splitless et on-column.")


# =============================================================================
# FIG 9 — Source electrospray (ESI)
# =============================================================================
def fig09_esi_source(outdir):
    fig = plt.figure(figsize=(12.6, 5.8))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.5, 1], width_ratios=[1.55, 1],
                          hspace=0.36, wspace=0.20)

    ax = fig.add_subplot(gs[0, :])
    ax.axis("off")
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 8.2)

    AXIS = 4.30                       # axe du jet : degage la bande de legendes du bas
    # capillaire
    ax.add_patch(Rectangle((0.4, AXIS - 0.38), 3.4, 0.76, fc="#DDDDDD", ec=GREY, lw=1.5))
    ax.text(2.1, AXIS + 0.52, "capillaire LC  ·  + 3 à 5 kV", ha="center", va="bottom",
            fontsize=8.2, color=GREEN, fontweight="bold")
    ax.text(2.1, AXIS - 0.55, "effluent HPLC 0,2–1 mL·min⁻¹", ha="center", va="top",
            fontsize=7.6, color=GREY)
    # gaz de nebulisation : fleches nettement au-dessus et en dessous du jet
    for dy in (1.55, -1.55):
        ax.annotate("", xy=(5.0, AXIS + dy * 0.42), xytext=(1.2, AXIS + dy),
                    arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.3, alpha=0.55))
    ax.text(1.2, 6.85, "gaz de nébulisation et de désolvatation (N₂, 250–450 °C)",
            fontsize=8, color=BLUE, va="top")

    # cone de Taylor
    ax.add_patch(Polygon([[3.8, AXIS - 0.36], [3.8, AXIS + 0.36], [5.3, AXIS]],
                         closed=True, fc=LBLUE, ec=BLUE, lw=1.6))
    ax.annotate("cône de Taylor", xy=(4.55, AXIS - 0.10), xytext=(5.30, AXIS - 1.55),
                fontsize=7.5, color=BLUE, ha="center",
                arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.0))

    # gouttelettes decroissantes — dispersion bornee autour de l'axe
    rng = np.random.default_rng(3)
    stages = [(6.3, 0.42, 7, 0.62), (8.6, 0.29, 10, 0.72),
              (10.9, 0.18, 13, 0.80), (13.1, 0.10, 15, 0.86)]
    for cx, r, n, spread in stages:
        for _ in range(n):
            dx = np.clip(rng.normal(0, 0.55), -0.95, 0.95)
            dy = np.clip(rng.normal(0, spread), -1.05, 1.05)
            ax.add_patch(Circle((cx + dx, AXIS + dy), r * (0.75 + 0.5 * rng.random()),
                                fc=LBLUE, ec=BLUE, lw=0.9, alpha=0.8))
    # ions desolvates, confines dans une fenetre etroite
    for _ in range(8):
        x = 14.8 + rng.random() * 1.5
        y = AXIS - 0.85 + rng.random() * 1.7
        ax.text(x, y, "+", fontsize=12.5, color=RED, fontweight="bold", ha="center",
                va="center")

    # bande de legendes, entierement sous le jet (y = 2,20) : aucun recouvrement
    for x, txt, col in [(6.3, "gouttelettes\nchargées", BLUE),
                        (9.7, "évaporation du solvant\n→ densité de charge ↑", BLUE),
                        (13.0, "limite de Rayleigh\n→ explosion coulombienne", RED),
                        (15.6, "ions désolvatés\n[M+H]⁺", RED)]:
        ax.text(x, 2.20, txt, fontsize=7.5, color=col, ha="center", va="top",
                linespacing=1.35,
                fontweight="bold" if "désolvatés" in txt else "normal")

    # cone d'echantillonnage + analyseur
    ax.add_patch(Polygon([[17.0, AXIS - 1.35], [17.0, AXIS + 1.35],
                          [17.9, AXIS + 0.30], [17.9, AXIS - 0.30]],
                         closed=True, fc="#D8D8D8", ec=GREY, lw=1.6))
    ax.text(17.4, AXIS + 1.55, "cône", fontsize=7.6, color=GREY, ha="center", va="bottom")
    _box(ax, 18.2, AXIS - 1.05, 1.6, 2.1, "vers\nMS\n10⁻⁵ mbar", LGREEN, GREEN, 7.8)
    ax.text(0.4, 7.75, "Source électrospray (ESI) — ionisation douce à pression atmosphérique",
            fontsize=11, color=GREEN, fontweight="bold", va="top")

    # (b) modes positif/negatif
    ax2 = fig.add_subplot(gs[1, 0])
    ax2.axis("off")
    head = ["Mode", "Analytes", "Phase mobile", "Ion observé"]
    rows = [["ESI positif", "bases : amines, alcaloïdes,\npeptides", "0,1 % acide formique",
             "[M+H]⁺, [M+Na]⁺,\n[M+nH]ⁿ⁺ (protéines)"],
            ["ESI négatif", "acides : phénols, sulfates,\nphosphates", "acétate d'ammonium,\n"
             "0,01 % NH₄OH", "[M−H]⁻, [M+HCOO]⁻"],
            ["APCI", "apolaires : stéroïdes,\nvitamines liposolubles", "indifférente,\n"
             "débit élevé toléré", "[M+H]⁺ (peu de\nmultichargés)"]]
    _table(ax2, head, rows, [0.16, 0.30, 0.26, 0.28], "(b) Modes d'ionisation", 8.0)

    # (c) effet de matrice
    ax3 = fig.add_subplot(gs[1, 1])
    ax3.axis("off")
    ax3.set_xlim(0, 10)
    ax3.set_ylim(0, 10)
    _box(ax3, 0.1, 5.3, 9.8, 4.4,
         "EFFET DE MATRICE\nLes composés coélués (sels, phospholipides)\n"
         "entrent en compétition pour la charge\n→ suppression (ou exaltation) du signal",
         LRED, RED, 9)
    _box(ax3, 0.1, 0.3, 9.8, 4.4,
         "MF = réponse en matrice / réponse en solvant\n"
         "Correction : étalon interne marqué (SIL-IS)\n"
         "$^{13}$C ou $^{15}$N de préférence à $^{2}$H\n"
         "→ coélution exacte, suppression identique",
         LGREEN, GREEN, 9)
    ax3.set_title("(c) Talon d'Achille de l'ESI", color=GREEN, fontsize=10.5)

    fig.suptitle("Figure 9 — Source d'ionisation par électronébulisation (ESI)",
                 fontsize=12.5, fontweight="bold", color=GREEN, y=0.995)
    return _save(fig, outdir, "fig09_esi_source",
                 "Source électrospray : formation des ions, modes d'ionisation et effet de matrice.")


# =============================================================================
# FIG 10 — Triple quadripole et mode MRM
# =============================================================================
def fig10_triple_quad(outdir):
    fig = plt.figure(figsize=(12.6, 6.2))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.25, 1.0], width_ratios=[1.0, 1.0],
                          hspace=0.40, wspace=0.22)

    ax = fig.add_subplot(gs[0, :])
    ax.axis("off")
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 7)

    _box(ax, 0.3, 2.6, 2.4, 2.0, "SOURCE\nESI", LBLUE, BLUE, 9.5)
    _arrow(ax, (2.8, 3.6), (3.6, 3.6))

    # Q1
    for dy in (0.7, -0.7):
        ax.add_patch(Rectangle((3.6, 3.6 + dy - 0.22), 3.4, 0.44,
                               fc="#CFE0D8", ec=GREEN, lw=1.5))
    ax.text(5.3, 5.3, "Q1", fontsize=13, color=GREEN, fontweight="bold", ha="center")
    ax.text(5.3, 1.75, "filtre de masse\nfixé sur le PRÉCURSEUR\nm/z 195,1", fontsize=8,
            color=GREEN, ha="center", va="top")
    # ions dans Q1
    for x, col, keep in [(4.1, RED, True), (4.7, GREY, False), (5.4, RED, True),
                         (6.1, GREY, False)]:
        ax.plot(x, 3.6 if keep else 3.6 + 0.3, "o", color=col, ms=7 if keep else 5,
                alpha=1.0 if keep else 0.4)
    _arrow(ax, (7.1, 3.6), (7.7, 3.6))

    # q2 cellule de collision
    ax.add_patch(FancyBboxPatch((7.7, 2.75), 4.0, 1.7,
                                boxstyle="round,pad=0.02,rounding_size=0.1",
                                fc=LAMBER, ec=AMBER, lw=2.0))
    ax.text(9.7, 5.3, "q2", fontsize=13, color=AMBER, fontweight="bold", ha="center")
    ax.text(9.7, 4.75, "cellule de collision", fontsize=8.4, color="#8D6E00", ha="center")
    rng = np.random.default_rng(11)
    for _ in range(26):
        ax.plot(7.9 + rng.random() * 3.6, 2.9 + rng.random() * 1.4, ".",
                color="#8D6E00", ms=3.5, alpha=0.55)
    ax.text(9.7, 1.75, "CID — Ar ou N₂ 1–3 mTorr\nénergie de collision 5–50 eV\n"
                       "→ fragmentation", fontsize=8, color="#8D6E00", ha="center", va="top")
    _arrow(ax, (11.8, 3.6), (12.4, 3.6))

    # Q3
    for dy in (0.7, -0.7):
        ax.add_patch(Rectangle((12.4, 3.6 + dy - 0.22), 3.4, 0.44,
                               fc="#CFE0D8", ec=GREEN, lw=1.5))
    ax.text(14.1, 5.3, "Q3", fontsize=13, color=GREEN, fontweight="bold", ha="center")
    ax.text(14.1, 1.75, "filtre de masse\nfixé sur le FRAGMENT\nm/z 138,1", fontsize=8,
            color=GREEN, ha="center", va="top")
    for x, col, keep in [(12.9, TEAL, True), (13.5, GREY, False), (14.3, TEAL, True),
                         (15.1, GREY, False)]:
        ax.plot(x, 3.6 if keep else 3.6 - 0.3, "o", color=col, ms=7 if keep else 5,
                alpha=1.0 if keep else 0.4)
    _arrow(ax, (15.9, 3.6), (16.5, 3.6))
    _box(ax, 16.5, 2.6, 3.2, 2.0, "DÉTECTEUR\nmultiplicateur\nd'électrons", LGREEN, GREEN, 8.6)

    ax.text(0.3, 6.5, "Triple quadripôle (QqQ) — mode MRM : double filtrage en masse",
            fontsize=11.5, color=GREEN, fontweight="bold")

    # (b) modes d'acquisition
    ax2 = fig.add_subplot(gs[1, 0])
    ax2.axis("off")
    head = ["Mode", "Q1", "q2", "Q3", "Usage"]
    rows = [["Full scan", "balayage", "off", "off", "criblage inconnu"],
            ["SIM", "fixe", "off", "off", "quantification simple"],
            ["Product ion", "fixe", "CID", "balayage", "choix des transitions"],
            ["MRM / SRM", "fixe", "CID", "fixe", "QUANTIFICATION de référence"],
            ["Precursor ion", "balayage", "CID", "fixe", "familles à fragment commun"],
            ["Neutral loss", "balayage", "CID", "décalé", "glucuronides, sulfates"]]
    _table(ax2, head, rows, [0.18, 0.15, 0.09, 0.14, 0.44],
           "", 7.8)
    ax2.set_title("(b) Modes d'acquisition du QqQ", color=GREEN, fontsize=10.5, pad=16)

    # (c) transitions quanti/quali
    ax3 = fig.add_subplot(gs[1, 1])
    m = np.linspace(80, 210, 900)
    spec = (1.00 * _gauss(m, 138.1, 0.9) + 0.285 * _gauss(m, 110.1, 0.9)
            + 0.12 * _gauss(m, 96.0, 0.9) + 0.30 * _gauss(m, 195.1, 0.9))
    ax3.plot(m, spec, color=GREEN, lw=1.6)
    ax3.fill_between(m, 0, spec, color=LGREEN, alpha=0.7)
    ax3.annotate("138,1\nQUANTIFIANTE", xy=(138.1, 1.0), xytext=(120, 1.14),
                 fontsize=8.2, color=RED, fontweight="bold", ha="center",
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.2))
    ax3.annotate("110,1\nqualifiante", xy=(110.1, 0.285), xytext=(93, 0.72),
                 fontsize=8.2, color=BLUE, fontweight="bold", ha="center",
                 arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.2))
    ax3.annotate("195,1\nprécurseur\nrésiduel", xy=(195.1, 0.30), xytext=(190, 0.85),
                 fontsize=7.6, color=GREY, ha="center",
                 arrowprops=dict(arrowstyle="->", color=GREY, lw=1.0))
    ax3.set_xlabel("m/z")
    ax3.set_ylabel("Intensité relative")
    ax3.set_ylim(0, 1.32)
    ax3.set_title("(c) Caféine ESI+ : spectre de fragmentation", color=GREEN, fontsize=10.5)
    ax3.text(0.98, 0.55, "Rapport quali/quanti = 0,285\nTolérance réglementaire ± 20–30 %\n"
                         "(décision 2002/657/CE)",
             transform=ax3.transAxes, ha="right", va="top", fontsize=7.8, color=RED,
             bbox=dict(boxstyle="round,pad=0.35", fc=LRED, ec=RED, lw=1.0))

    fig.suptitle("Figure 10 — Triple quadripôle et mode MRM : le double filtrage en masse",
                 fontsize=12.5, fontweight="bold", color=GREEN, y=0.995)
    return _save(fig, outdir, "fig10_triple_quad",
                 "Triple quadripôle Q1-q2-Q3, modes d'acquisition et transitions MRM quantifiante "
                 "et qualifiante.")


# =============================================================================
# FIG 11 — Arbre decisionnel analyte -> technique -> detecteur
# =============================================================================
def fig11_arbre_decisionnel(outdir):
    fig, ax = plt.subplots(figsize=(13.6, 8.2))
    ax.axis("off")
    ax.set_xlim(0, 26)
    ax.set_ylim(0, 16)

    # grille des 5 colonnes : x de depart et largeur communes a tous les niveaux
    COLX = [0.3, 5.44, 10.58, 15.72, 20.86]
    CW = 4.84
    CTR = [x + CW / 2 for x in COLX]

    # --- niveau 0 : analyte
    _box(ax, 9.0, 14.1, 8.0, 1.5, "ANALYTE À SÉPARER\nnature · masse · polarité · charge",
         GREEN, GREEN, 10.5, "white")
    ax.text(13.0, 13.72, "5 questions à poser dans l'ordre", ha="center", va="top",
            fontsize=8.8, color=GREY, style="italic")

    # --- niveau 1 : questions (les fleches partent sous le libelle, pas dessus)
    quest = ["Volatil et\nthermostable ?\n(T$_{éb}$ < 400 °C)",
             "Macromolécule ?\n(> 10 kDa)",
             "Chargé /\nionisable ?",
             "Très polaire ?\n(logP < −1)",
             "Chiral ?"]
    for xc, x0, lab in zip(CTR, COLX, quest):
        _box(ax, x0, 10.9, CW, 1.9, lab, LAMBER, AMBER, 8.8)
        _arrow(ax, (13.0, 13.35), (xc, 12.85), color=GREY, lw=1.1)

    # --- niveau 2 : techniques
    tech = ["CPG capillaire\nDB-5 / DB-WAX\n(dérivatiser si\n–OH, –COOH, –NH₂)",
            "SEC (masse, agrégats)\nAffinité (purification)\nIEC (isoformes)",
            "Échange d'ions\nSCX / SAX\nou RP + paire d'ions",
            "HILIC\nsilice, amide,\nzwitterionique",
            "HPLC ou SFC chirale\npolysaccharide,\ncyclodextrine"]
    for xc, x0, lab in zip(CTR, COLX, tech):
        _box(ax, x0, 7.5, CW, 2.5, lab, LGREEN, GREEN, 8.4)
        _arrow(ax, (xc, 10.9), (xc, 10.0))
    ax.text(0.3, 10.45, "Technique adaptée ↓", fontsize=8.6, color=GREEN,
            fontweight="bold", va="bottom")

    # --- niveau 3 : detecteurs (colonnes alignees : aucune fleche croisee)
    det = ["FID (universel C)\nECD (halogénés)\nMS-EI + bibliothèque NIST",
           "UV 280 nm\nDiffusion de lumière\n(SEC-MALS)",
           "UV-DAD (pureté de pic)\nFluorescence\nMS/MS",
           "ELSD / CAD\nRID (isocratique)\nMS/MS",
           "UV-DAD\nDichroïsme circulaire\nMS/MS"]
    for xc, x0, lab in zip(CTR, COLX, det):
        _box(ax, x0, 4.1, CW, 2.1, lab, LBLUE, BLUE, 8.2)
        _arrow(ax, (xc, 7.5), (xc, 6.2), color=BLUE, lw=1.3, ls="--")
    ax.text(0.3, 6.62, "Détecteur adapté ↓", fontsize=8.6, color=BLUE,
            fontweight="bold", va="bottom")

    # --- cas par defaut : bandeau pleine largeur, sans fleche convergente
    _box(ax, 0.3, 2.15, 25.4, 1.55,
         "SI AUCUNE DE CES CINQ SITUATIONS (cas le plus fréquent) :  "
         "HPLC / UHPLC EN PHASE INVERSE SUR C18  ·  eau + ACN ou MeOH  ·  détecteur UV-DAD\n"
         "→ environ 70 % des méthodes publiées",
         LBLUE, BLUE, 9.5)

    # --- pied : suite du raisonnement analytique
    _box(ax, 0.3, 0.15, 25.4, 1.45,
         "Puis : préparation d'échantillon (dilution · précipitation · LLE · SPE · QuEChERS)\n"
         "→ mode d'étalonnage (externe · interne · ajouts dosés) → validation ICH Q2(R1)",
         LRED, RED, 9.2)

    fig.suptitle("Figure 11 — Arbre décisionnel : de l'analyte à la technique et au détecteur",
                 fontsize=13, fontweight="bold", color=GREEN, y=0.99)
    return _save(fig, outdir, "fig11_arbre_decisionnel",
                 "Arbre décisionnel complet reliant la nature de l'analyte à la technique "
                 "séparative et au détecteur adapté.")


# =============================================================================
# FIG 12 — Synthese comparative des methodes
# =============================================================================
def fig12_synthese_methodes(outdir):
    fig = plt.figure(figsize=(14.2, 6.8))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.52], wspace=0.22,
                          left=0.045, right=0.985, top=0.86, bottom=0.12)

    # (a) radar comparatif
    crit = ["Sensibilité", "Sélectivité", "Efficacité N", "Débit\nd'analyse",
            "Simplicité", "Coût\n(inversé)"]
    ang = np.linspace(0, 2 * np.pi, len(crit), endpoint=False).tolist()
    ang += ang[:1]
    ax = fig.add_subplot(gs[0, 0], polar=True)
    data = {"CCM / HPTLC": [2, 2, 1, 5, 5, 5],
            "HPLC-DAD": [3, 3, 4, 3, 4, 4],
            "CPG-FID": [4, 3, 5, 3, 3, 4],
            "LC-MS/MS": [5, 5, 4, 4, 2, 1],
            "SEC": [2, 2, 2, 2, 4, 3]}
    cols = {"CCM / HPTLC": AMBER, "HPLC-DAD": GREEN, "CPG-FID": BLUE,
            "LC-MS/MS": RED, "SEC": PURPLE}
    for k, v in data.items():
        vv = v + v[:1]
        ax.plot(ang, vv, lw=2.0, color=cols[k], label=k)
        ax.fill(ang, vv, color=cols[k], alpha=0.10)
    ax.set_xticks(ang[:-1])
    ax.set_xticklabels(crit, fontsize=8.4)
    ax.set_yticks([1, 2, 3, 4, 5])
    ax.set_yticklabels(["1", "2", "3", "4", "5"], fontsize=7)
    ax.set_ylim(0, 5.4)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.20), fontsize=8, ncol=3)
    ax.set_title("(a) Profil comparatif (score 1–5)", color=GREEN, fontsize=10.5, pad=22)

    # (b) tableau de synthese
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.axis("off")
    head = ["Technique", "Analytes", "N", "LD typique", "Durée", "Limite majeure"]
    rows = [["CCM", "petites molécules", "0,5–2 k", "0,1–1 µg", "20–30 min",
             "Rf peu reproductible"],
            ["HPTLC", "petites molécules", "3–5 k", "1–100 ng", "10 min",
             "investissement densitomètre"],
            ["HPLC-UV/DAD", "à chromophore", "10–20 k", "0,1–1 ng", "10–30 min",
             "exige un chromophore"],
            ["UHPLC-DAD", "à chromophore", "9–14 k", "0,1–1 ng", "2–5 min",
             "contre-pression, dispersion"],
            ["HPLC-FLD", "fluorophores", "10–20 k", "1–100 pg", "10–30 min",
             "dérivatisation souvent requise"],
            ["SEC", "protéines, polymères", "5–15 k", "1–10 µg", "20–40 min",
             "masse relative, faible résolution"],
            ["Affinité", "protéines étiquetées", "—", "—", "1–3 h",
             "ligand spécifique, coût"],
            ["CPG-FID", "volatils", "80–150 k", "1–10 pg C·s⁻¹", "15–45 min",
             "volatilité requise"],
            ["CPG-MS", "volatils", "80–150 k", "0,1–10 pg", "20–45 min",
             "dérivatisation, coût"],
            ["LC-MS/MS MRM", "quasi tous", "10–20 k", "0,1–10 pg·mL⁻¹", "3–15 min",
             "coût, effets de matrice"]]
    _table(ax2, head, rows, [0.155, 0.185, 0.095, 0.155, 0.125, 0.285],
           "", 7.6)
    ax2.set_title("(b) Synthèse critique des techniques du module", color=GREEN,
                  fontsize=10.5, pad=14)

    fig.suptitle("Figure 12 — Synthèse comparative des techniques chromatographiques",
                 fontsize=12.5, fontweight="bold", color=GREEN)
    return _save(fig, outdir, "fig12_synthese_methodes",
                 "Synthèse comparative des techniques chromatographiques : profil radar et tableau "
                 "critique.")


# =============================================================================
BUILDERS = [fig01_principe_chromatographie, fig02_van_deemter, fig03_ccm_plaque,
            fig04_hplc_architecture, fig05_dad_3d, fig06_sec_calibration,
            fig07_affinite_his_tag, fig08_gc_injecteur, fig09_esi_source,
            fig10_triple_quad, fig11_arbre_decisionnel, fig12_synthese_methodes]


def build_all(outdir: str) -> dict[str, str]:
    os.makedirs(outdir, exist_ok=True)
    print(f"[Module 5] Génération de {len(BUILDERS)} planches dans {outdir}")
    for f in BUILDERS:
        f(outdir)
    print(f"[Module 5] Terminé : {len(FIGS)} figures.")
    return FIGS


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Figures du Module 5 — Techniques de chromatographie")
    here = os.path.dirname(os.path.abspath(__file__))
    p.add_argument("--outdir", default=os.path.join(here, "..", "figures"))
    a = p.parse_args()
    build_all(os.path.abspath(a.outdir))
