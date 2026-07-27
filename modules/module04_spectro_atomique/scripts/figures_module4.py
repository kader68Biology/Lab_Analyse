#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 4 — SPECTROPHOTOMETRIE ATOMIQUE  (L3 Techniques de laboratoire, 16 h)
 Script 1/5 : GENERATEUR DE FIGURES SCIENTIFIQUES
-----------------------------------------------------------------------------
 Produit 12 planches (PNG 300 dpi + SVG) consommees par les scripts DOCX,
 PPTX, HTML et l'audit.
 Dependances : matplotlib >= 3.5, numpy >= 1.21
 Usage       : python3 figures_module4.py [--outdir ../figures]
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

# ----------------------------------------------------------------------------
# CHARTE GRAPHIQUE (identique au module 3)
# ----------------------------------------------------------------------------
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
# FIG 1 — Atomique vs moleculaire : niveaux et largeur de raie
# =============================================================================
def fig01_atomique_vs_moleculaire(outdir):
    fig = plt.figure(figsize=(12.6, 5.6))
    gs = fig.add_gridspec(1, 3, width_ratios=[1, 1, 1.15], wspace=0.28)

    # (a) niveaux atomiques
    ax = fig.add_subplot(gs[0, 0])
    ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    lv = [("$E_0$  3s $^2S_{1/2}$", 1.0, NAVY),
          ("$E_1$  3p $^2P_{1/2}$", 5.2, BLUE),
          ("$E_1'$ 3p $^2P_{3/2}$", 5.9, BLUE),
          ("$E_2$  4p", 8.4, PURPLE)]
    for lab, y, c in lv:
        ax.plot([2.0, 7.5], [y, y], color=c, lw=2.8)
        ax.text(7.8, y, lab, va="center", fontsize=8.4, color=c, fontweight="bold")
    _arrow(ax, (3.0, 1.0), (3.0, 5.9), color=RED, lw=2.6)
    ax.text(2.85, 3.4, "589,0 nm", ha="right", fontsize=8.4, color=RED, rotation=90)
    _arrow(ax, (4.3, 1.0), (4.3, 5.2), color=ORANGE, lw=2.6)
    ax.text(4.15, 3.1, "589,6 nm", ha="right", fontsize=8.4, color=ORANGE, rotation=90)
    _arrow(ax, (6.2, 1.0), (6.2, 8.4), color=PURPLE, lw=2.2, ls="--")
    ax.text(6.4, 4.6, "330,2 nm", fontsize=8, color=PURPLE, rotation=90)
    ax.set_title("(a) Niveaux atomiques (Na)\nÉtats discrets, pas de vibration",
                 color=NAVY, fontsize=10)
    ax.text(5, 0.1, "Doublet D du sodium", ha="center", fontsize=8.6, style="italic", color=GREY)

    # (b) niveaux moleculaires
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.axis("off"); ax2.set_xlim(0, 10); ax2.set_ylim(0, 10)
    for base, c, lab in [(1.0, NAVY, "$S_0$"), (6.0, BLUE, "$S_1$")]:
        for i in range(5):
            ax2.plot([2.0, 7.5], [base + i * 0.42, base + i * 0.42],
                     color=c, lw=2.4 if i == 0 else 0.8, alpha=1.0 if i == 0 else 0.55)
        ax2.text(7.8, base + 0.8, lab, fontsize=9, color=c, fontweight="bold")
    for k, dx in enumerate(np.linspace(2.8, 6.6, 5)):
        _arrow(ax2, (dx, 1.0), (dx, 6.0 + k * 0.42), color=RED, lw=1.5)
    ax2.text(4.7, 4.0, "multiples\ntransitions\npossibles", ha="center", fontsize=8.4, color=RED)
    ax2.set_title("(b) Niveaux moléculaires\nSous-niveaux vibrationnels",
                  color=NAVY, fontsize=10)
    ax2.text(5, 0.1, "→ bandes larges 20–80 nm", ha="center", fontsize=8.6,
             style="italic", color=GREY)

    # (c) comparaison de profils
    ax3 = fig.add_subplot(gs[0, 2])
    lam = np.linspace(588.4, 589.6, 4000)
    raie = np.exp(-0.5 * ((lam - 589.0) / 0.0012) ** 2)
    bande = np.exp(-0.5 * ((lam - 589.0) / 0.30) ** 2)
    ax3.fill_between(lam, bande, color=BLUE, alpha=0.28, label="Bande moléculaire\n(LMH ≈ 30–80 nm)")
    ax3.plot(lam, bande, color=BLUE, lw=2.0)
    ax3.plot(lam, raie, color=RED, lw=2.4, label="Raie atomique\n(LMH ≈ 0,002–0,005 nm)")
    ax3.set_xlim(588.4, 589.6)
    ax3.set_xlabel("λ (nm)")
    ax3.set_ylabel("Intensité normalisée")
    ax3.legend(fontsize=8, loc="upper right")
    ax3.grid(alpha=0.22, ls=":")
    ax3.set_title("(c) Largeur de raie comparée", color=NAVY, fontsize=10.5)
    ax3.annotate("largeur naturelle\n$\\sim 10^{-5}$ nm\n+ élargissements\nDoppler et Lorentz",
                 xy=(589.0, 0.55), xytext=(588.5, 0.72), fontsize=7.8, color=RED,
                 arrowprops=dict(arrowstyle="->", color=RED))
    ax3.text(0.5, -0.22, "La finesse des raies fonde la SÉLECTIVITÉ de la spectrométrie atomique",
             transform=ax3.transAxes, ha="center", fontsize=9, color=NAVY, fontweight="bold")

    fig.suptitle("Figure 1 — Spectres atomiques et moléculaires : origine de la sélectivité",
                 fontsize=12.5, fontweight="bold", color=NAVY)
    _save(fig, outdir, "fig01_atomique_vs_moleculaire",
          "Niveaux atomiques discrets contre niveaux moléculaires : origine des raies fines.")


# =============================================================================
# FIG 2 — Elargissement des raies et distribution de Boltzmann
# =============================================================================
def fig02_raies_boltzmann(outdir):
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.6))

    # (a) elargissements
    x = np.linspace(-0.012, 0.012, 2000)
    nat = 1 / (1 + (x / 0.0002) ** 2)
    dop = np.exp(-0.5 * (x / 0.0018) ** 2)
    lor = 1 / (1 + (x / 0.0010) ** 2)
    tot = np.convolve(dop, lor, mode="same")
    tot /= tot.max()
    ax.plot(x * 1000, nat, color=GREY, lw=1.6, ls=":", label="Naturelle (Heisenberg) ~$10^{-5}$ nm")
    ax.plot(x * 1000, dop, color=BLUE, lw=2.0, ls="--", label="Doppler (thermique) ~$2\\times10^{-3}$ nm")
    ax.plot(x * 1000, lor, color=AMBER, lw=2.0, ls="-.", label="Lorentz (collisions) ~$1\\times10^{-3}$ nm")
    ax.plot(x * 1000, tot, color=RED, lw=2.8, label="Profil de Voigt observé")
    ax.set_xlabel("Écart à $\\lambda_0$ (pm)")
    ax.set_ylabel("Intensité normalisée")
    ax.legend(fontsize=7.8, loc="upper right")
    ax.grid(alpha=0.22, ls=":")
    ax.set_title("(a) Mécanismes d'élargissement des raies", color=NAVY, fontsize=10.5)
    ax.text(0.02, 0.05, "$\\Delta\\lambda_D = 7,16\\times10^{-7}\\,\\lambda_0\\sqrt{T/M}$",
            transform=ax.transAxes, fontsize=9.4, color=BLUE,
            bbox=dict(fc=LBLUE, ec=BLUE))

    # (b) Boltzmann
    T = np.linspace(1500, 8000, 400)
    k = 8.617333e-5   # eV/K
    curves = [("Na  589,0 nm  (2,10 eV)", 2.10, 2.0, RED),
              ("Ca  422,7 nm  (2,93 eV)", 2.93, 3.0, AMBER),
              ("Zn  213,9 nm  (5,80 eV)", 5.80, 3.0, BLUE),
              ("As  193,7 nm  (6,40 eV)", 6.40, 6.0, PURPLE)]
    for lab, dE, g, c in curves:
        N = g * np.exp(-dE / (k * T))
        ax2.semilogy(T, N, lw=2.3, color=c, label=lab)
    ax2.axvline(2300 + 273, color=GREY, ls="--", lw=1.4)
    ax2.text(2600, 1e-3, "flamme\nair-C$_2$H$_2$\n2 300 °C", fontsize=7.6, color=GREY)
    ax2.axvline(2700 + 273, color=ORANGE, ls="--", lw=1.4)
    ax2.text(3050, 1e-6, "four\ngraphite\n2 700 °C", fontsize=7.6, color=ORANGE)
    ax2.axvline(7000, color=GREEN, ls="--", lw=1.6)
    ax2.text(7150, 1e-9, "plasma ICP\n6 000–10 000 K", fontsize=7.6, color=GREEN)
    ax2.set_xlabel("Température (K)")
    ax2.set_ylabel("$N_j/N_0 = (g_j/g_0)\\,e^{-\\Delta E/kT}$")
    ax2.set_ylim(1e-14, 1e0)
    ax2.legend(fontsize=7.6, loc="lower right")
    ax2.grid(alpha=0.22, ls=":", which="both")
    ax2.set_title("(b) Population des états excités (Boltzmann)", color=NAVY, fontsize=10.5)
    ax2.text(0.03, 0.94, "En flamme, < 0,01 % des atomes sont excités\n"
                          "→ l'ABSORPTION (AAS) est plus sensible que l'émission",
             transform=ax2.transAxes, va="top", fontsize=8, color=NAVY,
             bbox=dict(fc=LAMBER, ec=AMBER))

    fig.suptitle("Figure 2 — Largeur des raies et peuplement thermique des niveaux",
                 fontsize=12.5, fontweight="bold", color=NAVY)
    fig.tight_layout()
    _save(fig, outdir, "fig02_raies_boltzmann",
          "Élargissement des raies atomiques et loi de Boltzmann selon la source d'atomisation.")


# =============================================================================
# FIG 3 — Architecture SAA : lampe HCL, flamme, four
# =============================================================================
def fig03_architecture_aas(outdir):
    fig = plt.figure(figsize=(13.2, 8.0))
    gs = fig.add_gridspec(2, 2, height_ratios=[0.85, 1.5], hspace=0.30, wspace=0.18)

    # ---------------- (a) chaine complete ----------------
    ax = fig.add_subplot(gs[0, :])
    ax.axis("off"); ax.set_xlim(0, 14); ax.set_ylim(0, 3.6)
    comp = [(0.15, "LAMPE HCL\ncathode creuse\nde l'élément", 2.3, LBLUE),
            (2.75, "MODULATEUR\nchopper ou\nalimentation pulsée", 2.3, LBLUE),
            (5.35, "ATOMISEUR\nflamme ou\nfour graphite", 2.2, LAMBER),
            (7.85, "MONOCHROMATEUR\nSBW 0,2–2 nm", 2.4, LBLUE),
            (10.55, "PMT\n+ correcteur\nde fond", 1.7, LBLUE),
            (12.55, "A = f(C)", 1.3, LGREEN)]
    for x, lab, w, c in comp:
        _box(ax, x, 1.55, w, 1.3, lab, c, fs=8.0)
    for i in range(len(comp) - 1):
        _arrow(ax, (comp[i][0] + comp[i][2], 2.20), (comp[i + 1][0], 2.20),
               color=AMBER if i in (1, 2) else NAVY, lw=2.2)
    ax.text(6.45, 1.08, "$I_0$ → $I$", fontsize=10, color=AMBER, fontweight="bold", ha="center")
    ax.text(7.0, 0.35, "Le monochromateur est placé APRÈS l'atomiseur : il rejette l'émission "
                       "propre de la flamme", fontsize=8.4, color=GREY, ha="center")
    ax.set_title("(a) Chaîne de mesure en absorption atomique", color=NAVY,
                 fontsize=10.5, loc="left")

    # ---------------- (b) lampe HCL ----------------
    ax2 = fig.add_subplot(gs[1, 0])
    ax2.axis("off"); ax2.set_xlim(0, 10); ax2.set_ylim(0, 10)
    ax2.text(5.0, 9.55, "(b) Principe de la lampe à cathode creuse (HCL)", ha="center",
             fontsize=10.2, fontweight="bold", color=NAVY)
    ax2.add_patch(FancyBboxPatch((0.5, 3.9), 9.0, 5.0,
                                 boxstyle="round,pad=0.1,rounding_size=0.4",
                                 fc="#F3F7FA", ec=NAVY, lw=2))
    # cathode
    ax2.add_patch(Rectangle((1.3, 5.3), 1.9, 2.5, fc="#B0BEC5", ec=NAVY, lw=1.8))
    ax2.add_patch(Rectangle((1.65, 5.75), 1.2, 1.6, fc="#F3F7FA", ec=NAVY, lw=1.2))
    ax2.text(2.25, 4.75, "CATHODE CREUSE", ha="center", fontsize=7.4,
             color=NAVY, fontweight="bold")
    ax2.text(2.25, 4.35, "(élément à doser)", ha="center", fontsize=7.0, color=NAVY)
    # anode + ions
    ax2.plot([6.0, 6.0], [5.4, 7.6], color=RED, lw=3)
    ax2.text(6.0, 4.95, "ANODE", ha="center", fontsize=7.4, color=RED, fontweight="bold")
    for y in np.linspace(5.9, 7.3, 4):
        _arrow(ax2, (3.4, y), (5.75, y), color=BLUE, lw=1.2)
    ax2.text(4.6, 7.85, "Ne$^+$ ou Ar$^+$ (300 Pa)", fontsize=7.4, color=BLUE, ha="center")
    # faisceau emis
    _arrow(ax2, (6.6, 6.5), (9.1, 6.5), color=RED, lw=2.6)
    ax2.text(7.9, 7.55, "raie de résonance", fontsize=7.4, color=RED, ha="center")
    ax2.text(7.9, 7.15, "très fine", fontsize=7.2, color=RED, ha="center", style="italic")
    ax2.text(5.0, 3.35, "Pulvérisation cathodique → nuage d'atomes M$^0$ excités",
             fontsize=7.8, ha="center", color=GREY)
    ax2.text(5.0, 2.75, "Une lampe par élément · 5 à 20 mA · durée de vie ≈ 5 000 mA·h",
             ha="center", fontsize=7.8, color=GREY, style="italic")
    _box(ax2, 0.5, 0.75, 9.0, 1.55,
         "Source de raies : la largeur d'ÉMISSION doit être plus fine\n"
         "que celle de la raie d'ABSORPTION pour que Beer-Lambert reste valide",
         LAMBER, AMBER, fs=8.0)

    # ---------------- (c) flamme vs four ----------------
    ax3 = fig.add_subplot(gs[1, 1])
    ax3.axis("off"); ax3.set_xlim(0, 10); ax3.set_ylim(0, 10)
    ax3.text(5.0, 9.55, "(c) Deux modes d'atomisation", ha="center", fontsize=10.2,
             fontweight="bold", color=NAVY)
    # flamme
    ax3.add_patch(FancyBboxPatch((0.3, 5.15), 4.4, 3.75, boxstyle="round,pad=0.08",
                                 fc=LAMBER, ec=AMBER, lw=1.8))
    ax3.text(2.5, 8.5, "FLAMME (FAAS)", ha="center", fontsize=8.6,
             fontweight="bold", color=ORANGE)
    ax3.add_patch(plt.Polygon([[1.6, 5.9], [2.5, 8.05], [3.4, 5.9]],
                              fc="#FFB74D", ec=ORANGE, alpha=0.75))
    ax3.add_patch(plt.Polygon([[2.0, 5.9], [2.5, 7.25], [3.0, 5.9]],
                              fc="#4FC3F7", ec=BLUE, alpha=0.8))
    ax3.plot([1.0, 4.0], [6.75, 6.75], color=RED, lw=2.2)
    ax3.text(2.5, 5.45, "air-C$_2$H$_2$ · 2 300 °C · continu", ha="center",
             fontsize=7.2, color=GREY)
    # four
    ax3.add_patch(FancyBboxPatch((5.3, 5.15), 4.4, 3.75, boxstyle="round,pad=0.08",
                                 fc=LBLUE, ec=NAVY, lw=1.8))
    ax3.text(7.5, 8.5, "FOUR GRAPHITE (ETAAS)", ha="center", fontsize=8.6,
             fontweight="bold", color=NAVY)
    ax3.add_patch(Rectangle((6.0, 6.3), 3.0, 0.9, fc="#616161", ec="black", lw=1.8))
    ax3.add_patch(Rectangle((6.3, 6.45), 2.4, 0.6, fc="#FF8A65", ec="none"))
    ax3.plot([5.6, 9.4], [6.75, 6.75], color=RED, lw=2.2)
    ax3.add_patch(Circle((7.5, 7.62), 0.15, fc=BLUE, ec=NAVY))
    _arrow(ax3, (7.5, 7.95), (7.5, 7.25), color=BLUE, lw=1.6)
    ax3.text(8.35, 7.72, "5–50 µL", fontsize=7.0, color=BLUE, ha="center")
    ax3.text(7.5, 5.45, "2 700 °C · discontinu · Ar", ha="center", fontsize=7.2, color=GREY)
    # rendement
    ax3.text(5.0, 4.45, "Rendement d'atomisation", ha="center", fontsize=8.6,
             fontweight="bold", color=NAVY)
    ax3.barh([3.62], [8.4], height=0.48, color="#E0E0E0", left=0.8)
    ax3.barh([3.62], [0.84], height=0.48, color=ORANGE, left=0.8)
    ax3.text(9.35, 3.62, "FAAS\n0,1–1 %", va="center", ha="right", fontsize=7.2,
             color=ORANGE, fontweight="bold")
    ax3.barh([2.72], [8.4], height=0.48, color="#E0E0E0", left=0.8)
    ax3.barh([2.72], [7.98], height=0.48, color=NAVY, left=0.8)
    ax3.text(4.8, 2.72, "ETAAS  90–100 %", va="center", ha="center", fontsize=7.2,
             color="white", fontweight="bold")
    _box(ax3, 0.3, 0.75, 9.4, 1.5,
         "Le four confine tous les atomes dans le faisceau pendant 1 à 3 s\n"
         "→ gain de sensibilité de 100 à 1 000 fois par rapport à la flamme",
         LGREEN, GREEN, fs=8.0)

    fig.suptitle("Figure 3 — Instrumentation de l'absorption atomique : source et atomiseurs",
                 fontsize=12.5, fontweight="bold", color=NAVY, y=0.975)
    _save(fig, outdir, "fig03_architecture_aas",
          "Chaîne SAA, lampe à cathode creuse et comparaison flamme / four graphite.")


# =============================================================================
# FIG 4 — Programme thermique du four graphite
# =============================================================================
def fig04_four_graphite(outdir):
    fig, (ax, ax2) = plt.subplots(2, 1, figsize=(12.0, 6.4),
                                  gridspec_kw={"height_ratios": [1.35, 1], "hspace": 0.42})

    etapes = [("Séchage", 0, 40, 110, "#4FC3F7"),
              ("Séchage 2", 40, 70, 130, "#29B6F6"),
              ("Pyrolyse", 70, 130, 700, "#FFB74D"),
              ("Refroid.", 130, 145, 20, "#B0BEC5"),
              ("Atomisation", 145, 150, 2100, "#EF5350"),
              ("Nettoyage", 150, 158, 2600, "#8E24AA"),
              ("Refroid.", 158, 180, 20, "#B0BEC5")]
    t_all, T_all = [], []
    for _, t0, t1, T, _ in etapes:
        t_all += [t0, t1]
        T_all += [T, T]
    ax.plot(t_all, T_all, color=NAVY, lw=2.8, drawstyle="steps-post", zorder=5)
    for lab, t0, t1, T, c in etapes:
        ax.axvspan(t0, t1, color=c, alpha=0.28)
        ax.text((t0 + t1) / 2, 2820, lab, ha="center", fontsize=8, rotation=0,
                color="#333", fontweight="bold")
        if T > 100:
            ax.text((t0 + t1) / 2, T + 90, f"{T} °C", ha="center", fontsize=7.6, color=c)
    ax.set_xlabel("Temps (s)")
    ax.set_ylabel("Température (°C)")
    ax.set_ylim(0, 3050)
    ax.set_xlim(0, 180)
    ax.grid(alpha=0.22, ls=":")
    ax.set_title("(a) Programme thermique type — dosage du plomb (Pb 283,3 nm)",
                 color=NAVY, fontsize=11)

    # signal d'absorbance superpose
    axb = ax.twinx()
    t = np.linspace(0, 180, 2000)
    sig = 0.42 * np.exp(-0.5 * ((t - 147.4) / 0.75) ** 2)
    fond = 0.09 * np.exp(-0.5 * ((t - 146.2) / 0.55) ** 2)
    axb.plot(t, sig, color=GREEN, lw=2.2, label="Signal atomique (Pb)")
    axb.plot(t, fond, color=RED, lw=1.8, ls="--", label="Absorption non spécifique (fond)")
    axb.set_ylabel("Absorbance", color=GREEN)
    axb.set_ylim(0, 1.6)
    axb.tick_params(axis="y", labelcolor=GREEN)
    axb.legend(fontsize=8, loc="upper left")
    axb.annotate("pic mesuré en\nAIRE (plus robuste\nque la hauteur)",
                 xy=(147.4, 0.42), xytext=(120, 0.85), fontsize=8, color=GREEN,
                 arrowprops=dict(arrowstyle="->", color=GREEN))

    # tableau des etapes
    head = ["Étape", "T (°C)", "Rampe / palier", "Gaz", "Rôle analytique"]
    rows = [["Séchage 1", "110", "5 °C/s · 30 s", "Ar 250 mL/min", "évaporation douce du solvant, sans projection"],
            ["Séchage 2", "130", "5 °C/s · 25 s", "Ar 250 mL/min", "élimination de l'eau résiduelle"],
            ["Pyrolyse", "400–1 000", "50 °C/s · 40 s", "Ar 250 mL/min", "destruction de la matrice organique"],
            ["Refroidissement", "20", "— · 15 s", "Ar 250 mL/min", "stabilisation avant atomisation"],
            ["Atomisation", "1 800–2 700", "2 000 °C/s · 5 s", "Ar COUPÉ", "vapeur atomique — LECTURE du signal"],
            ["Nettoyage", "2 600", "1 000 °C/s · 4 s", "Ar 250 mL/min", "élimination des résidus, anti-mémoire"]]
    _mktable(ax2, head, rows, [0.16, 0.13, 0.17, 0.16, 0.38], 8.0,
             "(b) Détail des étapes et de leur fonction")

    fig.suptitle("Figure 4 — Four graphite : programme thermique et acquisition du signal",
                 fontsize=12.5, fontweight="bold", color=NAVY, y=0.98)
    _save(fig, outdir, "fig04_four_graphite",
          "Programme thermique du four graphite et enregistrement du pic d'absorbance.")


# =============================================================================
# FIG 5 — FAAS vs ETAAS : comparaison multicritere
# =============================================================================
def fig05_faas_vs_etaas(outdir):
    fig = plt.figure(figsize=(13.0, 5.8))
    gs = fig.add_gridspec(1, 3, width_ratios=[0.95, 1, 1.25], wspace=0.3)

    # (a) radar
    ax = fig.add_subplot(gs[0, 0], polar=True)
    crit = ["Sensibilité", "Rapidité", "Précision\n(RSD)", "Simplicité", "Coût\nfaible", "Robustesse\nmatrice"]
    N = len(crit)
    ang = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
    ang += ang[:1]
    data = {"FAAS": [2, 5, 5, 5, 5, 4], "ETAAS": [5, 2, 3, 2, 3, 3]}
    cols = {"FAAS": ORANGE, "ETAAS": NAVY}
    for k, v in data.items():
        vv = v + v[:1]
        ax.plot(ang, vv, lw=2.4, color=cols[k], label=k)
        ax.fill(ang, vv, color=cols[k], alpha=0.15)
    ax.set_xticks(ang[:-1])
    ax.set_xticklabels(crit, fontsize=8)
    ax.set_yticks([1, 2, 3, 4, 5])
    ax.set_yticklabels(["1", "2", "3", "4", "5"], fontsize=7)
    ax.set_ylim(0, 5.4)
    ax.legend(loc="upper right", bbox_to_anchor=(1.22, 1.15), fontsize=9)
    ax.set_title("(a) Profils comparés", color=NAVY, fontsize=10.5, pad=18)

    # (b) LOD par element
    ax2 = fig.add_subplot(gs[0, 1])
    els = ["Zn", "Cu", "Fe", "Mn", "Pb", "Cd", "Se"]
    faas = [1.5, 3.0, 5.0, 2.0, 15.0, 1.0, 100.0]
    etaas = [0.02, 0.05, 0.06, 0.02, 0.10, 0.005, 0.5]
    y = np.arange(len(els))
    ax2.barh(y - 0.19, faas, height=0.36, color=ORANGE, label="FAAS")
    ax2.barh(y + 0.19, etaas, height=0.36, color=NAVY, label="ETAAS")
    ax2.set_yticks(y)
    ax2.set_yticklabels(els, fontsize=9)
    ax2.set_xscale("log")
    ax2.set_xlabel("Limite de détection (µg·L$^{-1}$)")
    ax2.legend(fontsize=8.5)
    ax2.grid(axis="x", alpha=0.25, ls=":")
    ax2.set_title("(b) Limites de détection\n(gain moyen ×100 à ×1000)", color=NAVY, fontsize=10.5)
    ax2.invert_yaxis()

    # (c) tableau
    ax3 = fig.add_subplot(gs[0, 2])
    head = ["Critère", "FAAS (flamme)", "ETAAS (four)"]
    rows = [["Volume d'échantillon", "1–5 mL (aspiration continue)", "5–50 µL"],
            ["Température", "2 300 °C (air-C₂H₂)", "2 700 °C max"],
            ["Rendement d'atomisation", "0,1–1 %", "90–100 %"],
            ["Temps de résidence", "≈ 10⁻⁴ s", "1–3 s"],
            ["LOD typique", "1–100 µg/L", "0,005–1 µg/L"],
            ["Précision (RSD)", "0,3–1 %", "2–8 %"],
            ["Débit", "10–15 éch./h", "2–4 éch./h"],
            ["Automatisation", "passeur simple", "passeur + programme"],
            ["Coût par analyse", "faible", "élevé (tubes ≈ 30 €)"],
            ["Interférences", "chimiques, ionisation", "matrice, mémoire, fond"],
            ["Usage privilégié", "Ca, Mg, Na, K, Zn, Fe à teneur élevée",
             "Pb, Cd, As, Se, Cr à l'état de traces"]]
    _mktable(ax3, head, rows, [0.28, 0.37, 0.35], 7.8, "(c) Tableau décisionnel")

    fig.suptitle("Figure 5 — FAAS contre ETAAS : quand choisir la flamme, quand choisir le four",
                 fontsize=12.5, fontweight="bold", color=NAVY)
    _save(fig, outdir, "fig05_faas_vs_etaas",
          "Comparaison FAAS / ETAAS : profils, limites de détection et critères de choix.")


# =============================================================================
# FIG 6 — Interferences et correction de fond
# =============================================================================
def fig06_interferences(outdir):
    fig = plt.figure(figsize=(13.0, 6.4))
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.1], hspace=0.42, wspace=0.24)

    # (a) typologie
    ax = fig.add_subplot(gs[0, 0])
    ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    blocs = [("SPECTRALES\nrecouvrement de raies,\nabsorption moléculaire,\ndiffusion par particules",
              7.0, LRED, RED),
             ("CHIMIQUES\nformation de composés\nréfractaires (PO₄³⁻/Ca),\ndissociation incomplète",
              3.8, LAMBER, AMBER),
             ("PHYSIQUES et IONISATION\nviscosité, tension de surface,\nionisation des alcalins",
              0.6, LBLUE, NAVY)]
    for lab, y, fc, ec in blocs:
        _box(ax, 0.3, y, 9.4, 2.6, lab, fc, ec, fs=8.2)
    ax.set_title("(a) Trois familles d'interférences", color=NAVY, fontsize=10.5, loc="left")

    # (b) remedes
    ax2 = fig.add_subplot(gs[0, 1])
    head = ["Interférence", "Exemple typique", "Remède"]
    rows = [["Réfractaire", "PO₄³⁻ + Ca → pyrophosphate", "La³⁺ ou Sr²⁺ 1 % (libérateur)"],
            ["Ionisation", "Na, K ionisés en flamme chaude", "CsCl ou KCl 0,1 % (tampon)"],
            ["Fond moléculaire", "NaCl, sulfates en four", "correcteur Zeeman ou D₂"],
            ["Volatilité", "Pb, Cd perdus en pyrolyse", "modificateur Pd/Mg(NO₃)₂"],
            ["Matrice complexe", "sérum, sang total", "ajouts dosés (standard addition)"],
            ["Effet mémoire", "Hg, B adsorbés", "rinçage acide + nettoyage à 2 600 °C"]]
    _mktable(ax2, head, rows, [0.24, 0.38, 0.38], 7.8, "(b) Remèdes correspondants")

    # (c) correction Zeeman
    ax3 = fig.add_subplot(gs[1, 0])
    lam = np.linspace(-0.008, 0.008, 1500)
    pi = np.exp(-0.5 * (lam / 0.0016) ** 2)
    s1 = np.exp(-0.5 * ((lam - 0.0042) / 0.0016) ** 2)
    s2 = np.exp(-0.5 * ((lam + 0.0042) / 0.0016) ** 2)
    ax3.plot(lam * 1000, pi, color=RED, lw=2.4, label="composante π (champ OFF)\n→ atome + fond")
    ax3.plot(lam * 1000, s1 + s2, color=BLUE, lw=2.2, ls="--",
             label="composantes σ (champ ON)\n→ fond seul")
    ax3.axvline(0, color=GREY, ls=":", lw=1.2)
    ax3.fill_between(lam * 1000, 0, pi, where=(np.abs(lam) < 0.0018), color=RED, alpha=0.18)
    ax3.set_xlabel("Écart à $\\lambda_0$ (pm)")
    ax3.set_ylabel("Intensité")
    ax3.legend(fontsize=7.8, loc="upper right")
    ax3.grid(alpha=0.22, ls=":")
    ax3.set_title("(c) Correction Zeeman : dédoublement sous champ magnétique",
                  color=NAVY, fontsize=10.2)
    ax3.text(0.5, -0.30, "$A_{atomique} = A_{champ\\ OFF} - A_{champ\\ ON}$",
             transform=ax3.transAxes, ha="center", fontsize=10.5, color=NAVY, fontweight="bold")

    # (d) comparaison correcteurs
    ax4 = fig.add_subplot(gs[1, 1])
    head = ["Correcteur", "Principe", "Domaine", "Limite"]
    rows = [["Lampe D₂", "mesure alternée raie / continuum",
             "190–430 nm", "inefficace au-delà de 430 nm ; fond structuré mal corrigé"],
            ["Effet Zeeman", "dédoublement de la raie sous 0,8–1 T",
             "toute la gamme", "correction jusqu'à A = 2 ; sensibilité réduite de 10–20 %"],
            ["Smith-Hieftje", "impulsions de courant fort (auto-inversion)",
             "toute la gamme", "vieillissement accéléré de la lampe"],
            ["Fond dynamique", "modélisation du signal transitoire",
             "logiciel", "nécessite un signal bien résolu"]]
    _mktable(ax4, head, rows, [0.18, 0.30, 0.16, 0.36], 7.6, "(d) Correcteurs de fond comparés")

    fig.suptitle("Figure 6 — Interférences en absorption atomique et stratégies de correction",
                 fontsize=12.5, fontweight="bold", color=NAVY, y=0.985)
    _save(fig, outdir, "fig06_interferences",
          "Typologie des interférences en SAA et correcteurs de fond (D₂, Zeeman).")


# =============================================================================
# FIG 7 — Torche ICP et zones du plasma
# =============================================================================
def fig07_icp_torche(outdir):
    fig = plt.figure(figsize=(12.8, 6.2))
    gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.15], wspace=0.22)

    # (a) torche
    ax = fig.add_subplot(gs[0, 0])
    ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 12)
    # tubes concentriques
    for x0, w, c, lab in [(3.1, 3.8, "#CFD8DC", None), (3.5, 3.0, "#ECEFF1", None),
                          (4.35, 1.3, "#FFFFFF", None)]:
        ax.add_patch(Rectangle((x0, 1.2), w, 6.0, fc=c, ec=NAVY, lw=1.5, alpha=0.85))
    # bobine
    for y in np.linspace(6.0, 7.4, 4):
        ax.add_patch(Ellipse((5.0, y), 5.0, 0.42, fc="none", ec="#B87333", lw=3.4))
    ax.text(8.1, 6.7, "bobine RF\n27 ou 40 MHz\n0,7–1,6 kW", fontsize=7.8, color="#B87333")
    # plasma
    zones = [("Zone d'induction\n(IR) ~10 000 K", 9.9, 2.6, "#FFF176"),
             ("Zone de chauffage\ninitial (IHR) 8 000 K", 9.0, 2.2, "#FFB74D"),
             ("Zone analytique\nnormale (NAZ) 6 500 K", 8.1, 1.7, "#FF8A65")]
    for lab, y, w, c in zones:
        ax.add_patch(Ellipse((5.0, y), w, 1.25, fc=c, ec="none", alpha=0.85))
    ax.add_patch(Ellipse((5.0, 7.6), 3.0, 1.3, fc="#FFF9C4", ec="none", alpha=0.9))
    ax.text(5.0, 11.4, "PLASMA D'ARGON", ha="center", fontsize=9.4, fontweight="bold", color=ORANGE)
    for lab, y, w, c in zones:
        ax.text(7.0 if y > 9 else 7.3, y, lab, fontsize=7.2, va="center", color="#5D4037")
    # canal central
    ax.add_patch(Rectangle((4.72, 1.2), 0.56, 8.0, fc="#B3E5FC", ec="none", alpha=0.7))
    _arrow(ax, (5.0, 0.5), (5.0, 8.6), color=BLUE, lw=2.0)
    ax.text(5.0, 0.1, "aérosol + Ar nébuliseur\n0,8–1,0 L/min", ha="center", fontsize=7.4, color=BLUE)
    # gaz
    _arrow(ax, (2.4, 2.0), (3.3, 3.0), color=GREEN, lw=1.8)
    ax.text(0.4, 1.75, "Ar plasmagène\n12–18 L/min", fontsize=7.4, color=GREEN)
    _arrow(ax, (2.6, 3.6), (3.7, 4.2), color=PURPLE, lw=1.6)
    ax.text(0.5, 3.5, "Ar auxiliaire\n0,5–1,5 L/min", fontsize=7.4, color=PURPLE)
    ax.set_title("(a) Torche ICP et zones du plasma", color=NAVY, fontsize=10.5)

    # (b) sequence + tableau
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.axis("off"); ax2.set_xlim(0, 10); ax2.set_ylim(0, 12)
    seq = [("Solution", "nébulisation"), ("Aérosol", "désolvatation"),
           ("Particules sèches", "vaporisation"), ("Molécules gazeuses", "atomisation"),
           ("Atomes M⁰", "excitation"), ("M* et M⁺", "détection")]
    for i, (etat, proc) in enumerate(seq):
        y = 10.8 - i * 1.75
        _box(ax2, 0.4, y - 0.55, 4.0, 1.1, etat, LBLUE if i % 2 == 0 else LGREEN,
             NAVY if i % 2 == 0 else GREEN, fs=8.4)
        if i < len(seq) - 1:
            _arrow(ax2, (2.4, y - 0.6), (2.4, y - 1.15), color=NAVY, lw=1.8)
            ax2.text(2.62, y - 0.87, proc, fontsize=7.2, color=GREY, va="center")
    ax2.text(7.3, 11.3, "Atouts du plasma d'argon", ha="center", fontsize=9.2,
             fontweight="bold", color=NAVY)
    atouts = ["Température 6 000–10 000 K :\natomisation quasi totale",
              "Milieu inerte et pauvre en O₂ :\npas d'oxydes réfractaires",
              "Ionisation > 90 % pour la\nplupart des éléments (E_ion < 8 eV)",
              "Multi-élémentaire simultané :\n> 70 éléments en une lecture",
              "Large plage dynamique :\n5 à 6 décades (ICP-AES)",
              "Peu d'interférences chimiques\npar rapport à la flamme"]
    for i, a in enumerate(atouts):
        y = 10.2 - i * 1.62
        ax2.text(5.3, y, "▸", fontsize=11, color=GREEN, va="top")
        ax2.text(5.7, y, a, fontsize=7.6, va="top", linespacing=1.35)
    ax2.set_title("(b) Devenir de l'échantillon et atouts du plasma",
                  color=NAVY, fontsize=10.5)

    fig.suptitle("Figure 7 — Plasma à couplage inductif : torche, zones thermiques et processus",
                 fontsize=12.5, fontweight="bold", color=NAVY)
    _save(fig, outdir, "fig07_icp_torche",
          "Torche ICP, zones du plasma et transformation de l'échantillon.")


# =============================================================================
# FIG 8 — ICP-MS : schema et cellule de collision
# =============================================================================
def fig08_icp_ms(outdir):
    fig = plt.figure(figsize=(13.2, 6.4))
    gs = fig.add_gridspec(2, 1, height_ratios=[1.15, 1], hspace=0.42)

    # (a) chaine ICP-MS
    ax = fig.add_subplot(gs[0])
    ax.axis("off"); ax.set_xlim(0, 16); ax.set_ylim(0, 4.2)
    blocs = [(0.1, "NÉBULISEUR\n+ chambre\nde nébulisation", 2.0, LBLUE, NAVY),
             (2.35, "TORCHE ICP\nplasma Ar\n6 000–10 000 K", 2.1, LAMBER, AMBER),
             (4.7, "INTERFACE\ncônes sampler\n+ skimmer", 1.9, "#FFE0B2", ORANGE),
             (6.85, "OPTIQUE\nIONIQUE\nlentilles", 1.6, LBLUE, NAVY),
             (8.7, "CELLULE CRC\nHe / H₂ / NH₃", 2.0, LGREEN, GREEN),
             (10.95, "QUADRIPÔLE\nfiltre m/z", 1.9, LBLUE, NAVY),
             (13.1, "DÉTECTEUR\nmultiplicateur\nd'électrons", 2.0, LBLUE, NAVY)]
    for x, lab, w, fc, ec in blocs:
        _box(ax, x, 1.5, w, 1.5, lab, fc, ec, fs=7.8)
    for i in range(len(blocs) - 1):
        _arrow(ax, (blocs[i][0] + blocs[i][2], 2.25), (blocs[i + 1][0], 2.25), color=NAVY, lw=2.0)
    ax.text(0.1, 0.85, "P atmosphérique", fontsize=7.2, color=GREY)
    ax.text(4.7, 0.85, "10² Pa", fontsize=7.2, color=GREY)
    ax.text(8.7, 0.85, "10⁻² Pa", fontsize=7.2, color=GREY)
    ax.text(12.6, 0.85, "10⁻⁴ Pa (vide poussé)", fontsize=7.2, color=GREY)
    ax.plot([4.6, 4.6], [0.6, 3.4], color=RED, ls="--", lw=1.4)
    ax.text(4.65, 3.55, "passage pression atmosphérique → vide", fontsize=7.6, color=RED)
    ax.text(8.0, 0.15, "Détection ppt à ppq (ng·L⁻¹ à pg·L⁻¹) · analyse isotopique · 8 à 9 décades "
                       "de plage dynamique", ha="center", fontsize=8.6, color=NAVY, fontweight="bold")
    ax.set_title("(a) Chaîne instrumentale ICP-MS quadripolaire", color=NAVY,
                 fontsize=10.5, loc="left")

    # (b) cellule CRC
    ax2 = fig.add_subplot(gs[1])
    ax2.axis("off"); ax2.set_xlim(0, 16); ax2.set_ylim(0, 5.6)
    ax2.add_patch(FancyBboxPatch((3.6, 1.2), 6.4, 2.9, boxstyle="round,pad=0.1",
                                 fc=LGREEN, ec=GREEN, lw=2))
    ax2.text(6.8, 3.75, "CELLULE DE COLLISION / RÉACTION (CRC)", ha="center",
             fontsize=9, fontweight="bold", color=GREEN)
    # ions entrants
    ax2.add_patch(Circle((2.2, 3.1), 0.34, fc=RED, ec="darkred"))
    ax2.text(2.2, 3.1, "$^{40}$Ar$^{16}$O$^+$", ha="center", va="center", fontsize=6.4, color="white")
    ax2.add_patch(Circle((2.2, 1.9), 0.30, fc=BLUE, ec=NAVY))
    ax2.text(2.2, 1.9, "$^{56}$Fe$^+$", ha="center", va="center", fontsize=6.6, color="white")
    _arrow(ax2, (2.6, 3.1), (3.6, 3.1), color=RED, lw=1.8)
    _arrow(ax2, (2.6, 1.9), (3.6, 1.9), color=BLUE, lw=1.8)
    ax2.text(0.15, 3.55, "interférent\npolyatomique\n(gros diamètre)", fontsize=7.2, color=RED)
    ax2.text(0.15, 1.45, "analyte\n(petit diamètre)", fontsize=7.2, color=BLUE)
    # collisions
    rng = np.random.default_rng(4)
    ax2.scatter(rng.uniform(3.9, 9.7, 42), rng.uniform(1.5, 3.8, 42), s=16,
                color=GREEN, alpha=0.5)
    ax2.text(6.8, 0.85, "He 4–6 mL/min — discrimination par énergie cinétique (KED)",
             ha="center", fontsize=7.8, color=GREEN)
    # sorties
    _arrow(ax2, (10.0, 1.9), (11.4, 1.9), color=BLUE, lw=2.0)
    ax2.add_patch(Circle((11.9, 1.9), 0.30, fc=BLUE, ec=NAVY))
    ax2.text(11.9, 1.9, "$^{56}$Fe$^+$", ha="center", va="center", fontsize=6.6, color="white")
    ax2.text(12.5, 1.9, "→ transmis vers le quadripôle", fontsize=7.8, color=BLUE, va="center")
    _arrow(ax2, (10.0, 3.2), (11.2, 3.2), color=RED, lw=1.6, ls=":")
    ax2.plot([11.5, 12.1], [2.9, 3.5], color=RED, lw=2.4)
    ax2.plot([11.5, 12.1], [3.5, 2.9], color=RED, lw=2.4)
    ax2.text(12.5, 3.2, "ralenti puis rejeté par la barrière de potentiel", fontsize=7.8,
             color=RED, va="center")
    ax2.text(8.0, 4.62, "Principe : l'interférent polyatomique a une section efficace plus grande, "
                        "subit plus de collisions,\nperd plus d'énergie cinétique et ne franchit "
                        "pas la barrière de potentiel en sortie de cellule",
             ha="center", fontsize=8.2, color=NAVY, linespacing=1.5)
    ax2.set_title("(b) Cellule de collision : élimination des interférences polyatomiques",
                  color=NAVY, fontsize=10.5, loc="left", pad=14)

    fig.suptitle("Figure 8 — ICP-MS : architecture et cellule de collision/réaction",
                 fontsize=12.5, fontweight="bold", color=NAVY, y=0.98)
    _save(fig, outdir, "fig08_icp_ms",
          "Architecture ICP-MS et principe de la cellule de collision/réaction.")


# =============================================================================
# FIG 9 — Comparaison des 4 techniques
# =============================================================================
def fig09_comparaison(outdir):
    fig = plt.figure(figsize=(13.2, 6.2))
    gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.2], wspace=0.22)

    # (a) gammes de detection
    ax = fig.add_subplot(gs[0, 0])
    techs = [("FAAS", 1e0, 1e5, ORANGE), ("ICP-AES", 1e0, 1e6, GREEN),
             ("ETAAS", 5e-3, 1e2, NAVY), ("ICP-MS", 1e-5, 1e4, PURPLE),
             ("HR-ICP-MS", 1e-6, 1e4, "#AD1457")]
    for i, (t, lo, hi, c) in enumerate(techs):
        ax.plot([lo, hi], [i, i], lw=11, color=c, solid_capstyle="round", alpha=0.85)
        ax.text(lo * 0.35, i, t, ha="right", va="center", fontsize=9, fontweight="bold", color=c)
        dec = np.log10(hi / lo)
        ax.text(hi * 1.6, i, f"{dec:.0f} décades", va="center", fontsize=7.8, color=c)
    ax.set_yticks([])
    ax.set_xscale("log")
    ax.set_xlim(1e-8, 1e9)
    ax.set_xlabel("Concentration (µg·L$^{-1}$)")
    for v, lab, c in [(1e-3, "ppq\nng/L", GREY), (1e0, "ppb\nµg/L", GREY), (1e3, "ppm\nmg/L", GREY)]:
        ax.axvline(v, color=c, ls=":", lw=1.0)
        ax.text(v, 4.75, lab, ha="center", fontsize=7.4, color=c)
    ax.grid(axis="x", alpha=0.2, ls=":")
    ax.set_title("(a) Domaines de concentration accessibles", color=NAVY, fontsize=10.5)
    ax.set_ylim(-0.7, 5.2)

    # (b) tableau
    ax2 = fig.add_subplot(gs[0, 1])
    head = ["Critère", "FAAS", "ETAAS", "ICP-AES", "ICP-MS"]
    rows = [["Grandeur mesurée", "absorption", "absorption", "émission", "rapport m/z"],
            ["Source / T", "flamme 2 300 °C", "four 2 700 °C", "plasma 7 000 K", "plasma 7 000 K"],
            ["LOD typique", "1–100 µg/L", "0,005–1 µg/L", "0,1–10 µg/L", "0,001–0,1 µg/L"],
            ["Plage dynamique", "2–3 décades", "2 décades", "5–6 décades", "8–9 décades"],
            ["Multi-élémentaire", "non (séquentiel)", "non", "oui (simultané)", "oui (rapide)"],
            ["Éléments (nb)", "≈ 68", "≈ 50", "> 70", "> 75"],
            ["Isotopes", "non", "non", "non", "OUI"],
            ["Débit", "10–15 éch./h", "2–4 éch./h", "30–60 éch./h", "40–80 éch./h"],
            ["Précision (RSD)", "0,3–1 %", "2–8 %", "0,5–2 %", "1–3 %"],
            ["Consommation Ar", "—", "faible", "15–20 L/min", "15–20 L/min"],
            ["Coût instrument", "15–40 k€", "50–90 k€", "70–130 k€", "150–350 k€"],
            ["Interférences clés", "chimiques", "matrice, fond", "spectrales", "polyatomiques"]]
    _mktable(ax2, head, rows, [0.21, 0.20, 0.20, 0.20, 0.19], 7.6,
             "(b) Tableau de synthèse opérationnelle")

    fig.suptitle("Figure 9 — Les quatre techniques atomiques : domaines et performances comparées",
                 fontsize=12.5, fontweight="bold", color=NAVY)
    _save(fig, outdir, "fig09_comparaison",
          "Comparaison FAAS, ETAAS, ICP-AES et ICP-MS : gammes, LOD et performances.")


# =============================================================================
# FIG 10 — Applications biologiques : oligo-elements et toxiques
# =============================================================================
def fig10_applications(outdir):
    fig = plt.figure(figsize=(13.2, 6.6))
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.05], hspace=0.45, wspace=0.24)

    # (a) concentrations physiologiques
    ax = fig.add_subplot(gs[0, :])
    els = ["Fe", "Zn", "Cu", "Se", "Mn", "Pb", "Cd", "Hg"]
    lo = [7000, 700, 700, 60, 4, 0.5, 0.1, 0.5]
    hi = [17500, 1200, 1500, 150, 15, 50, 5, 10]
    seuil = [None, None, None, None, None, 100, 5, 15]
    cols = [GREEN] * 5 + [RED] * 3
    y = np.arange(len(els))
    for i, (a, b, c) in enumerate(zip(lo, hi, cols)):
        ax.plot([a, b], [i, i], lw=12, color=c, solid_capstyle="round", alpha=0.8)
        ax.text(a * 0.55, i, f"{a}–{b}", ha="right", va="center", fontsize=7.6, color=c)
        if seuil[i]:
            ax.plot([seuil[i]], [i], marker="v", ms=11, color="black", zorder=6)
            ax.text(seuil[i] * 1.35, i + 0.32, f"seuil {seuil[i]}", fontsize=7, color="black")
    ax.set_yticks(y)
    ax.set_yticklabels(els, fontsize=10, fontweight="bold")
    ax.set_xscale("log")
    ax.set_xlabel("Concentration sanguine (µg·L$^{-1}$, échelle logarithmique)")
    ax.grid(axis="x", alpha=0.25, ls=":")
    ax.invert_yaxis()
    ax.set_title("(a) Oligo-éléments essentiels (vert) et métaux toxiques (rouge) — sang total",
                 color=NAVY, fontsize=10.5)
    ax.text(0.985, 0.06, "▼ = valeur limite biologique\nou seuil d'intervention",
            transform=ax.transAxes, ha="right", fontsize=7.6,
            bbox=dict(fc=LAMBER, ec=AMBER))

    # (b) oligo-elements
    ax2 = fig.add_subplot(gs[1, 0])
    head = ["Élément", "Rôle biologique", "Matrice", "Technique"]
    rows = [["Fe", "hémoglobine, cytochromes, Fe-S", "sérum, ferritine", "FAAS, ICP-AES"],
            ["Zn", "> 300 métalloenzymes, doigts de zinc", "plasma, érythrocytes", "FAAS, ICP-MS"],
            ["Cu", "cytochrome c oxydase, SOD, céruloplasmine", "sérum, urine", "FAAS, ICP-MS"],
            ["Mn", "SOD mitochondriale, arginase", "sang total", "ETAAS, ICP-MS"],
            ["Se", "glutathion peroxydase, thiorédoxine réd.", "plasma, ongles", "ETAAS-HG, ICP-MS"],
            ["Cr(III)", "tolérance au glucose", "sérum", "ETAAS, ICP-MS"],
            ["Mo", "xanthine oxydase, sulfite oxydase", "sérum", "ICP-MS"],
            ["Co", "vitamine B₁₂", "sérum", "ICP-MS"]]
    _mktable(ax2, head, rows, [0.13, 0.42, 0.23, 0.22], 7.4, "(b) Oligo-éléments essentiels")

    # (c) toxiques
    ax3 = fig.add_subplot(gs[1, 1])
    head = ["Élément", "Toxicité principale", "Biomarqueur", "Technique de référence"]
    rows = [["Pb", "neurotoxique, inhibe l'ALA-déshydratase", "plombémie (sang total)",
             "ETAAS Zeeman, ICP-MS"],
            ["Cd", "néphrotoxique (tubule proximal), os", "cadmiurie, cadmiémie", "ETAAS, ICP-MS"],
            ["Hg", "neurotoxique ; MeHg franchit la BHE", "sang, cheveux, urine",
             "CV-AAS, ICP-MS, spéciation"],
            ["As", "cancérogène (peau, vessie) ; spéciation clé", "arsenic urinaire",
             "HG-AAS, HPLC-ICP-MS"],
            ["Cr(VI)", "cancérogène pulmonaire", "urine, air", "HPLC-ICP-MS"],
            ["Al", "encéphalopathie du dialysé", "sérum, dialysat", "ETAAS, ICP-MS"],
            ["Tl", "alopécie, neuropathie", "urine", "ICP-MS"]]
    _mktable(ax3, head, rows, [0.13, 0.36, 0.23, 0.28], 7.4, "(c) Éléments toxiques")

    fig.suptitle("Figure 10 — Applications biologiques : oligo-éléments et toxicologie",
                 fontsize=12.5, fontweight="bold", color=NAVY, y=0.985)
    _save(fig, outdir, "fig10_applications",
          "Oligo-éléments essentiels et métaux toxiques : concentrations, rôles et techniques.")


# =============================================================================
# FIG 11 — Preparation d'echantillon et standard interne
# =============================================================================
def fig11_preparation(outdir):
    fig = plt.figure(figsize=(13.2, 6.4))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.1, 1], hspace=0.45, wspace=0.24)

    # (a) chaine de mineralisation
    ax = fig.add_subplot(gs[0, :])
    ax.axis("off"); ax.set_xlim(0, 16); ax.set_ylim(0, 4.6)
    steps = [(0.1, "PRÉLÈVEMENT\ntube métal-free\nhéparine-Li", 2.1, LBLUE),
             (2.45, "PESÉE\n0,2–0,5 g\n(± 0,1 mg)", 1.8, LBLUE),
             (4.5, "AJOUT RÉACTIFS\nHNO₃ 65 % 5 mL\nH₂O₂ 30 % 2 mL", 2.4, LAMBER),
             (7.15, "MINÉRALISATION\nmicro-ondes\n180–200 °C, 20 min", 2.5, LAMBER),
             (9.9, "REFROIDISSEMENT\n+ dégazage NO$_x$", 2.1, LBLUE),
             (12.25, "DILUTION\nfiole 25 mL\nHNO₃ 2 % final", 1.9, LGREEN),
             (14.4, "AJOUT SI\nGe/Rh/Re\n10 µg/L", 1.5, LGREEN)]
    for x, lab, w, c in steps:
        _box(ax, x, 1.9, w, 1.5, lab, c, fs=7.6)
    for i in range(len(steps) - 1):
        _arrow(ax, (steps[i][0] + steps[i][2], 2.65), (steps[i + 1][0], 2.65), color=NAVY, lw=1.9)
    ax.text(8.0, 1.15, "Blanc de minéralisation traité EXACTEMENT comme les échantillons  ·  "
                       "Matériau de référence certifié (Seronorm™, NIST SRM 1640a) dans chaque série",
            ha="center", fontsize=8.4, color=RED, fontweight="bold")
    ax.text(8.0, 0.45, "HNO₃ oxyde la matière organique ; H₂O₂ complète l'oxydation et élimine le "
                       "carbone résiduel qui provoquerait des interférences carbonées en ICP-MS",
            ha="center", fontsize=8.0, color=GREY)
    ax.set_title("(a) Chaîne de minéralisation micro-ondes assistée", color=NAVY,
                 fontsize=10.5, loc="left")

    # (b) standards internes
    ax2 = fig.add_subplot(gs[1, 0])
    head = ["Standard interne", "m/z", "Corrige les analytes", "Critère de choix"],
    rows = [["$^{45}$Sc", "45", "Li, Be, B, Na, Mg, Al", "masse légère, E_ion proche"],
            ["$^{74}$Ge", "74", "V, Cr, Mn, Fe, Co, Ni, Cu, Zn", "masse moyenne, non biologique"],
            ["$^{89}$Y", "89", "As, Se, Rb, Sr", "masse moyenne"],
            ["$^{103}$Rh", "103", "Mo, Ag, Cd, Sn, Sb", "masse moyenne-haute, monoisotopique"],
            ["$^{115}$In", "115", "Cd, Sn, Sb, Te", "monoisotopique"],
            ["$^{185}$Re", "185", "Ba, La, Ce, W, Hg, Tl, Pb, U", "masse lourde"],
            ["$^{209}$Bi", "209", "Pb, Bi, Th, U", "masse lourde, monoisotopique"]]
    _mktable(ax2, head[0], rows, [0.20, 0.10, 0.42, 0.28], 7.4,
             "(b) Standards internes usuels en ICP-MS")

    # (c) effet du standard interne
    ax3 = fig.add_subplot(gs[1, 1])
    t = np.arange(1, 41)
    rng = np.random.default_rng(11)
    derive = 1.0 - 0.32 * (t / 40) + rng.normal(0, 0.022, 40)
    si = 1.0 - 0.31 * (t / 40) + rng.normal(0, 0.020, 40)
    corr = derive / si
    ax3.plot(t, derive * 100, "o-", color=RED, ms=3.4, lw=1.5, label="Signal brut analyte")
    ax3.plot(t, si * 100, "s--", color=BLUE, ms=3.0, lw=1.3, label="Signal standard interne")
    ax3.plot(t, corr * 100, "^-", color=GREEN, ms=3.4, lw=1.8,
             label="Rapport analyte / SI (corrigé)")
    ax3.axhspan(95, 105, color=LGREEN, alpha=0.6, zorder=0)
    ax3.set_xlabel("Numéro d'échantillon dans la séquence")
    ax3.set_ylabel("Réponse relative (%)")
    ax3.set_ylim(55, 118)
    ax3.legend(fontsize=7.6, loc="lower left")
    ax3.grid(alpha=0.22, ls=":")
    ax3.set_title("(c) Le standard interne corrige la dérive instrumentale",
                  color=NAVY, fontsize=10.2)
    ax3.text(0.97, 0.94, "dérive de −32 % sur 40 échantillons\n(encrassement des cônes)\n"
                          "→ ramenée à ± 3 % après correction",
             transform=ax3.transAxes, ha="right", va="top", fontsize=7.6,
             bbox=dict(fc=LAMBER, ec=AMBER))

    fig.suptitle("Figure 11 — Préparation des échantillons et correction par standard interne",
                 fontsize=12.5, fontweight="bold", color=NAVY, y=0.985)
    _save(fig, outdir, "fig11_preparation",
          "Minéralisation HNO₃/H₂O₂, standards internes et correction de dérive.")


# =============================================================================
# FIG 12 — Validation de methode : LOD, LOQ, linearite, justesse
# =============================================================================
def fig12_validation(outdir):
    fig = plt.figure(figsize=(13.2, 6.6))
    gs = fig.add_gridspec(2, 3, hspace=0.45, wspace=0.30)

    # (a) LOD / LOQ
    ax = fig.add_subplot(gs[0, 0])
    C = np.linspace(0, 12, 300)
    pente, blanc, sb = 1250.0, 180.0, 190.0
    ax.plot(C, blanc + pente * C, color=NAVY, lw=2.2)
    ax.axhline(blanc, color=GREY, ls=":", lw=1.4)
    ax.axhline(blanc + 3.3 * sb, color=AMBER, ls="--", lw=1.6)
    ax.axhline(blanc + 10 * sb, color=GREEN, ls="--", lw=1.6)
    lod = 3.3 * sb / pente
    loq = 10 * sb / pente
    ax.axvspan(0, lod, color=LRED, alpha=0.55)
    ax.axvspan(lod, loq, color=LAMBER, alpha=0.65)
    ax.axvspan(loq, 12, color=LGREEN, alpha=0.5)
    ax.annotate("non détecté", xy=(lod / 2, 3000), xytext=(0.6, 12800), fontsize=7.6, color=RED,
                ha="left", arrowprops=dict(arrowstyle="->", color=RED, lw=1.1))
    ax.annotate("détecté, non quantifié", xy=((lod + loq) / 2, 2000), xytext=(2.4, 10200),
                fontsize=7.6, color=ORANGE, ha="left",
                arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.1))
    ax.text(8.6, 13200, "quantifiable", ha="center", fontsize=8.2, color=GREEN, fontweight="bold")
    ax.plot([lod], [blanc + 3.3 * sb], "o", color=AMBER, ms=8)
    ax.plot([loq], [blanc + 10 * sb], "o", color=GREEN, ms=8)
    ax.set_xlabel("Concentration (µg·L$^{-1}$)")
    ax.set_ylabel("Signal (cps)")
    ax.set_xlim(0, 12); ax.set_ylim(0, 17500)
    ax.set_title("(a) LOD et LOQ", color=NAVY, fontsize=10.2)
    ax.text(0.96, 0.05, f"LOD = 3,3σ/a = {lod:.2f} µg/L\nLOQ = 10σ/a = {loq:.2f} µg/L",
            transform=ax.transAxes, ha="right", fontsize=8.0,
            bbox=dict(fc="white", ec=NAVY))

    # (b) linearite + residus
    ax2 = fig.add_subplot(gs[0, 1])
    x = np.array([0, 1, 2, 5, 10, 25, 50, 100])
    rng = np.random.default_rng(21)
    y = 1250 * x + 180 + rng.normal(0, 380, x.size)
    a, b = np.polyfit(x, y, 1)
    r2 = 1 - np.sum((y - (a * x + b)) ** 2) / np.sum((y - y.mean()) ** 2)
    xf = np.linspace(0, 105, 50)
    ax2.plot(xf, a * xf + b, color=NAVY, lw=2.0,
             label=f"y = {a:.0f}x + {b:.0f}\n$R^2$ = {r2:.5f}")
    ax2.plot(x, y, "o", color=RED, ms=6)
    ax2.set_xlabel("Concentration (µg·L$^{-1}$)")
    ax2.set_ylabel("Signal (cps)")
    ax2.legend(fontsize=7.6, loc="upper left")
    ax2.grid(alpha=0.22, ls=":")
    ax2.set_title("(b) Linéarité (8 niveaux)", color=NAVY, fontsize=10.2)
    ax2.text(0.96, 0.05, "Critère : $R^2 \\geq 0{,}9995$\nRésidus < ± 15 %\n(± 20 % à la LOQ)",
             transform=ax2.transAxes, ha="right", fontsize=7.6,
             bbox=dict(fc=LGREEN, ec=GREEN))

    # (c) justesse / fidelite
    ax3 = fig.add_subplot(gs[0, 2])
    rng2 = np.random.default_rng(5)
    cfg = [("Juste et\nfidèle", 0.0, 0.05, GREEN), ("Fidèle non\njuste", 0.34, 0.05, AMBER),
           ("Juste non\nfidèle", 0.0, 0.20, BLUE), ("Ni juste\nni fidèle", 0.34, 0.20, RED)]
    for i, (lab, biais, sd, c) in enumerate(cfg):
        cx, cy = (i % 2) * 2.9, -(i // 2) * 3.3
        for r, al in [(1.0, 0.10), (0.66, 0.16), (0.33, 0.26)]:
            ax3.add_patch(Circle((cx, cy), r, fc=GREY, ec=GREY, alpha=al, lw=0.6))
        pts = rng2.normal([cx + biais, cy + biais * 0.4], sd * 3, size=(9, 2))
        pts[:, 0] = np.clip(pts[:, 0], cx - 1.15, cx + 1.15)
        pts[:, 1] = np.clip(pts[:, 1], cy - 1.15, cy + 1.15)
        ax3.plot(pts[:, 0], pts[:, 1], "o", color=c, ms=4.0)
        ax3.text(cx, cy - 1.62, lab, ha="center", va="top", fontsize=7.6,
                 color=c, fontweight="bold")
    ax3.set_xlim(-1.6, 4.5); ax3.set_ylim(-5.6, 1.5)
    ax3.set_aspect("equal"); ax3.axis("off")
    ax3.set_title("(c) Justesse et fidélité", color=NAVY, fontsize=10.2)

    # (d) tableau des criteres
    ax4 = fig.add_subplot(gs[1, :])
    head = ["Critère de validation", "Définition opératoire", "Protocole", "Critère d'acceptation"]
    rows = [["Sélectivité", "mesurer l'analyte sans interférence",
             "blancs, matrice dopée, isotopes alternatifs", "écart entre isotopes < 10 %"],
            ["Linéarité", "proportionnalité signal/concentration",
             "6 à 8 niveaux × 3 répétitions, 2–3 décades", "R² ≥ 0,9995 ; résidus < ±15 %"],
            ["LOD", "plus petite teneur détectable",
             "10 blancs indép. : LOD = 3,3·s(blanc)/pente", "confirmée par un étalon à 2–3× LOD"],
            ["LOQ", "plus petite teneur quantifiable",
             "LOQ = 10·s(blanc)/pente", "RSD ≤ 20 % ; récupération 80–120 %"],
            ["Fidélité — répétabilité", "dispersion, même série, même opérateur",
             "6 répétitions à 3 niveaux, même jour", "RSD ≤ 5 % (ICP-MS) ; ≤ 10 % (ETAAS)"],
            ["Fidélité — intermédiaire", "dispersion inter-jours et inter-opérateurs",
             "3 jours × 2 opérateurs", "RSD ≤ 10–15 %"],
            ["Justesse (exactitude)", "écart à la valeur vraie",
             "matériau de référence certifié + ajouts dosés", "récupération 90–110 % ; z-score |z| < 2"],
            ["Robustesse", "insensibilité aux petites variations",
             "plan de Plackett-Burman (RF, débit, HNO₃)", "variation du résultat < 10 %"],
            ["Incertitude élargie", "intervalle de confiance du résultat",
             "approche GUM ou intra-laboratoire", "U (k = 2) documentée sur le rapport d'essai"]]
    _mktable(ax4, head, rows, [0.15, 0.27, 0.31, 0.27], 7.4,
             "(d) Plan de validation d'une méthode élémentaire (ISO/IEC 17025, ICH Q2(R2))")

    fig.suptitle("Figure 12 — Validation analytique : LOD, LOQ, linéarité, fidélité et justesse",
                 fontsize=12.5, fontweight="bold", color=NAVY, y=0.985)
    _save(fig, outdir, "fig12_validation",
          "Validation de méthode : LOD, LOQ, linéarité, justesse, fidélité et robustesse.")


# =============================================================================
BUILDERS = [fig01_atomique_vs_moleculaire, fig02_raies_boltzmann, fig03_architecture_aas,
            fig04_four_graphite, fig05_faas_vs_etaas, fig06_interferences, fig07_icp_torche,
            fig08_icp_ms, fig09_comparaison, fig10_applications, fig11_preparation,
            fig12_validation]


def build_all(outdir: str) -> dict[str, str]:
    os.makedirs(outdir, exist_ok=True)
    print(f"[Module 4] Génération de {len(BUILDERS)} planches dans {outdir}")
    for f in BUILDERS:
        f(outdir)
    print(f"[Module 4] Terminé : {len(FIGS)} figures.")
    return FIGS


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Figures du Module 4 — Spectrophotométrie atomique")
    here = os.path.dirname(os.path.abspath(__file__))
    p.add_argument("--outdir", default=os.path.join(here, "..", "figures"))
    a = p.parse_args()
    build_all(os.path.abspath(a.outdir))
