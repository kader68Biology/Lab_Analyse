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
def fig01_centrifugation_principe(outdir):
    fig = plt.figure(figsize=(13.0, 5.8))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.15, 1], wspace=0.30)

    ax = fig.add_subplot(gs[0, 0])
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    ax.text(5, 9.55, "(a) Rotor, trajectoire et force centrifuge", ha="center",
            fontsize=10.5, fontweight="bold", color=NAVY)
    # rotor circle
    ax.add_patch(Circle((5, 5), 3.6, fc="#F3F7FA", ec=NAVY, lw=2))
    ax.add_patch(Circle((5, 5), 0.25, fc=NAVY, ec=NAVY))
    ax.text(5, 5, "axe", ha="center", va="center", fontsize=7, color="white")
    # tube
    ax.add_patch(Rectangle((6.7, 1.2), 1.0, 5.6, fc="#E1F0FB", ec=BLUE, lw=1.6))
    ax.text(7.2, 7.1, "tube", ha="center", fontsize=7.5, color=BLUE)
    # particle path (inclined to wall)
    ax.plot([7.2, 7.2], [6.8, 2.0], color=RED, lw=1.4, ls=":")
    ax.plot([7.2, 8.7], [6.8, 6.8], color=RED, lw=1.4, ls=":")
    _arrow(ax, (7.2, 6.8), (8.5, 6.8), color=RED, lw=2.4)
    ax.plot(7.2, 6.8, "o", color=RED, ms=7)
    ax.text(8.7, 6.55, "particule", fontsize=7, color=RED, ha="left")
    ax.text(7.6, 1.7, "culot (pellet)", fontsize=7, color=NAVY, ha="center")
    # force arrow from axis to tube
    _arrow(ax, (5.0, 5.0), (7.2, 5.0), color=ORANGE, lw=2.2)
    ax.text(6.1, 5.35, "F = m·ω²·r", fontsize=8, color=ORANGE)
    ax.text(5, 1.35, "Toutes les particules migrent vers la périphérie (r maximal)",
            ha="center", fontsize=7.6, style="italic", color=GREY)

    ax2 = fig.add_subplot(gs[0, 1])
    r = np.linspace(0.02, 0.12, 200)
    omega = 2 * np.pi * 12000 / 60
    F = omega**2 * r
    ax2.plot(r * 1000, F, color=NAVY, lw=2.4)
    ax2.fill_between(r * 1000, F, color=LBLUE, alpha=0.5)
    ax2.set_xlabel("rayon r (mm)")
    ax2.set_ylabel("force F = m·ω²·r (m = 1 kg)")
    ax2.set_title("(b) F croît avec r et avec ω²", color=NAVY, fontsize=10.5)
    ax2.grid(alpha=0.22, ls=":")
    ax2.text(0.04, 0.6 * F.max(), "ω = 12 000 rpm", fontsize=8, color=BLUE)
    ax2.annotate("doubler ω → F × 4", xy=(0.06, F[int(0.5*len(F))]),
                 xytext=(0.06, F[int(0.2*len(F))]), fontsize=8, color=RED,
                 arrowprops=dict(arrowstyle="->", color=RED))

    fig.suptitle("Figure 1 — Principe de la centrifugation : champ gravitaire artificiel",
                 fontsize=12.5, fontweight="bold", color=NAVY)
    _save(fig, outdir, "fig01_centrifugation_principe",
          "Force centrifuge F = m·ω²·r, trajectoire de la particule et formation du culot.")


# =============================================================================
# FIG 2 — Lois physiques rpm -> RCF
# =============================================================================
def fig02_lois_physiques(outdir):
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12.6, 4.8))
    rpm = np.linspace(0, 20000, 400)
    for r, c, lab in [(60, BLUE, "r = 60 mm"), (100, NAVY, "r = 100 mm"),
                      (150, PURPLE, "r = 150 mm")]:
        RCF = 1.118e-5 * r * rpm**2
        ax.plot(rpm, RCF, lw=2.2, color=c, label=lab)
    ax.axhline(10000, color=GREY, ls="--", lw=1.2)
    ax.text(200, 10500, "10 000 g", fontsize=8, color=GREY)
    ax.set_xlabel("vitesse de rotation (rpm)")
    ax.set_ylabel("RCF (× g)")
    ax.set_title("(a) RCF = 1,118×10⁻⁵ · r · (rpm)²", color=NAVY, fontsize=10.5)
    ax.legend(fontsize=8.2, loc="upper left")
    ax.grid(alpha=0.22, ls=":")

    # comparaison rpm vs RCF pour un rotor r=100
    rpm2 = np.array([3000, 6000, 9000, 12000, 15000])
    RCF2 = 1.118e-5 * 100 * rpm2**2
    ax2.plot(rpm2, rpm2 / 1000, "s-", color=AMBER, lw=2, label="vitesse (kp RPM)")
    ax2.plot(rpm2, RCF2 / 1000, "o-", color=NAVY, lw=2, label="RCF (kp g)")
    ax2.set_xlabel("vitesse de rotation (rpm)")
    ax2.set_ylabel("valeur / 1000")
    ax2.set_title("(b) Même rpm, RCF très différent selon le rotor", color=NAVY, fontsize=10.5)
    ax2.legend(fontsize=8.2)
    ax2.grid(alpha=0.22, ls=":")
    ax2.text(0.97, 0.06, "Consigner le RCF et le rayon, jamais la seule vitesse !",
             transform=ax2.transAxes, ha="right", fontsize=8, color=RED,
             bbox=dict(fc=LRED, ec=RED))

    fig.suptitle("Figure 2 — Lois de la sédimentation : conversion rpm ↔ RCF",
                 fontsize=12.5, fontweight="bold", color=NAVY)
    fig.tight_layout()
    _save(fig, outdir, "fig02_lois_physiques",
          "Proportionnalité au carré de la vitesse et dépendance au rayon de rotation.")


# =============================================================================
# FIG 3 — Classification
# =============================================================================
def fig03_classification(outdir):
    fig = plt.figure(figsize=(12.6, 5.6))
    gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.15], wspace=0.28)
    ax = fig.add_subplot(gs[0, 0])
    classes = [("Basse vitesse", 5e3, GREY), ("Haute vitesse", 4e4, BLUE),
               ("Ultra préparative", 6e5, GREEN), ("Ultra analytique", 3e5, PURPLE)]
    for i, (lab, v, c) in enumerate(classes):
        ax.barh(i, v, color=c, height=0.55, alpha=0.85)
        ax.text(v * 1.15, i, f"{v/1000:.0f}–{v/1000:.0f}k g", va="center", fontsize=8)
    ax.set_yticks(range(len(classes)))
    ax.set_yticklabels([c[0] for c in classes], fontsize=9)
    ax.set_xscale("log")
    ax.set_xlim(1e3, 2e6)
    ax.set_xlabel("RCF maximal (× g, échelle log)")
    ax.set_title("(a) Domaines de RCF par classe", color=NAVY, fontsize=10.5)
    ax.grid(axis="x", alpha=0.25, ls=":")

    ax2 = fig.add_subplot(gs[0, 1])
    head = [""]
    rows = [
        ["Basse vitesse", "≤ 6k g", "non", "oui", "cellules, noyaux"],
        ["Haute vitesse", "10–50k g", "non", "oui", "mitochondries, bactéries"],
        ["Ultra prép.", "0,1–1M g", "oui", "oui", "microsomes, protéines"],
        ["Ultra anal.", "≤ 300k g", "oui", "oui", "caractérisation (s, M)"],
    ]
    _mktable(ax2, ["Classe", "RCF max", "Vide", "Froid", "Cible"], rows,
              [0.24, 0.18, 0.12, 0.12, 0.34], 8.4, "(b) Caractéristiques des classes")
    fig.suptitle("Figure 3 — Classification des centrifugeuses par RCF et usage",
                 fontsize=12.5, fontweight="bold", color=NAVY)
    _save(fig, outdir, "fig03_classification",
          "Quatre classes du RCF de quelques 1 000 g à plus d'un million de g.")


# =============================================================================
# FIG 4 — Rotors
# =============================================================================
def fig04_rotors(outdir):
    fig = plt.figure(figsize=(13.2, 4.2))
    gs = fig.add_gridspec(1, 3, wspace=0.18)
    labels = ["(a) Angle fixe", "(b) Balancé (swing-bucket)", "(c) Vertical"]
    for i, (title, t) in enumerate(zip(labels, ["angle", "balancé", "vertical"])):
        ax = fig.add_subplot(gs[0, i])
        ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
        ax.set_title(title, color=NAVY, fontsize=10.5)
        # rotor body
        ax.add_patch(Rectangle((3.0, 0.6), 4.0, 9.0, fc="#F3F7FA", ec=NAVY, lw=2))
        if t == "angle":
            ax.add_patch(Rectangle((3.6, 1.4), 2.8, 7.0, fc=LBLUE, ec=BLUE, lw=1.4))
            ax.plot([3.6, 6.4], [1.4, 2.6], color=BLUE, lw=2)
            ax.plot([3.6, 6.4], [8.4, 7.2], color=BLUE, lw=2)
            ax.text(5.0, 4.0, "tube incliné\n(18–40°)", ha="center", fontsize=7.5, color=BLUE)
            ax.plot([5.0, 6.2], [4.0, 1.9], "r--", lw=1.3)
            ax.text(6.4, 1.7, "culot", fontsize=7, color=RED)
        elif t == "balancé":
            ax.add_patch(Rectangle((3.3, 1.0), 0.8, 7.6, fc=LBLUE, ec=BLUE, lw=1.4))
            ax.plot([3.7, 3.7], [1.0, 8.6], color=BLUE, lw=2)
            ax.text(3.7, 4.8, "tube vertical\n→ bascule", ha="center", fontsize=7.5, color=BLUE)
            ax.arrow(3.7, 4.8, 0, 3.4, color=RED, width=0.04, head_width=0.25)
            ax.text(3.7, 9.0, "culot bas", fontsize=7, color=RED, ha="center")
        else:
            ax.add_patch(Rectangle((3.6, 3.0), 2.8, 1.2, fc=LBLUE, ec=BLUE, lw=1.4))
            ax.text(5.0, 3.6, "tube parallèle", ha="center", fontsize=7.5, color=BLUE)
            ax.arrow(5.0, 3.0, 0, -1.6, color=RED, width=0.04, head_width=0.25)
            ax.text(5.0, 1.0, "pellet latéral", fontsize=7, color=RED, ha="center")
    fig.suptitle("Figure 4 — Les trois familles de rotors",
                 fontsize=12.5, fontweight="bold", color=NAVY)
    _save(fig, outdir, "fig04_rotors",
          "Angle fixe, balancé (swing-bucket) et vertical : orientations des tubes.")


# =============================================================================
# FIG 5 — Comparaison rotors (radar + table)
# =============================================================================
def fig05_comparaison_rotors(outdir):
    fig = plt.figure(figsize=(13.0, 5.6))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.0, 1.0, 1.4], wspace=0.3)
    ax = fig.add_subplot(gs[0, 0], polar=True)
    crit = ["Vitesse\nsédim.", "Compacité\npellet", "Qualité\nsépar.", "Viabilité\ncellules",
            "Gradients\nisopycniques", "Usage\nroutinier"]
    N = len(crit)
    ang = np.linspace(0, 2*np.pi, N, endpoint=False).tolist(); ang += ang[:1]
    data = {"Angle fixe": [5, 5, 3, 2, 5, 5], "Balancé": [2, 3, 5, 5, 4, 4],
            "Vertical": [5, 2, 4, 2, 5, 2]}
    cols = {"Angle fixe": ORANGE, "Balancé": GREEN, "Vertical": NAVY}
    for k, v in data.items():
        vv = v + v[:1]
        ax.plot(ang, vv, lw=2.2, color=cols[k], label=k)
        ax.fill(ang, vv, color=cols[k], alpha=0.13)
    ax.set_xticks(ang[:-1]); ax.set_xticklabels(crit, fontsize=7.5)
    ax.set_yticks([1, 2, 3, 4, 5]); ax.set_yticklabels(["1", "2", "3", "4", "5"], fontsize=7)
    ax.set_ylim(0, 5.4)
    ax.legend(loc="upper right", bbox_to_anchor=(1.25, 1.15), fontsize=8.5)
    ax.set_title("(a) Profils comparés", color=NAVY, fontsize=10.5, pad=14)

    ax2 = fig.add_subplot(gs[0, 1])
    head = ["Critère", "Angle", "Bal.", "Vert."]
    rows = [["Trajectoire", "courte", "longue", "très courte"],
            ["Vitesse", "rapide", "lente", "ultra"],
            ["Pellet", "pointe", "fond", "paroi"],
            ["Cellules", "moyen", "excellent", "médiocre"],
            ["Usage", "culots", "gradients", "denses"]]
    _mktable(ax2, head, rows, [0.34, 0.22, 0.22, 0.22], 8.0, "(b) Tableau décisionnel")

    ax3 = fig.add_subplot(gs[0, 2])
    ax3.axis("off")
    ax3.text(0.5, 0.95, "Règle d'or du choix", ha="center", fontsize=10.5,
             fontweight="bold", color=NAVY, transform=ax3.transAxes)
    tips = ["Angle fixe = VITESSE et COMPACITÉ\nséparation rapide, pellet en pointe",
            "Balancé = QUALITÉ et VIABILITÉ\ntrajectoire longue, pellet régulier",
            "Vertical = RAPIDITÉ sur gradients denses\npellet sur la paroi latérale"]
    y = 0.78
    for t in tips:
        ax3.text(0.05, y, "▸ " + t, fontsize=8.6, va="top", transform=ax3.transAxes,
                 linespacing=1.4, color=GREY)
        y -= 0.27
    ax3.text(0.05, 0.05, "Arbitrage : trajectoire courte → rapide mais peu résolue.\n"
             "Trajectoire longue → propre mais plus lente.", fontsize=8, style="italic",
             va="bottom", transform=ax3.transAxes, color=NAVY)
    fig.suptitle("Figure 5 — Comparaison critique des rotors",
                 fontsize=12.5, fontweight="bold", color=NAVY)
    _save(fig, outdir, "fig05_comparaison_rotors",
          "Profils radar, tableau décisionnel et règle de choix des rotors.")


# =============================================================================
# FIG 6 — Gradients de densité
# =============================================================================
def fig06_gradients_densite(outdir):
    fig = plt.figure(figsize=(13.0, 5.6))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.3, 1], wspace=0.26)
    ax = fig.add_subplot(gs[0, 0])
    med = [("Saccharose", 1.04, 1.30, AMBER), ("CsCl", 1.50, 1.90, RED),
           ("Ficoll", 1.02, 1.20, GREEN), ("Percoll", 1.04, 1.30, BLUE),
           ("Iodixanol", 1.04, 1.32, PURPLE)]
    for i, (lab, lo, hi, c) in enumerate(med):
        ax.hlines(i, lo, hi, color=c, lw=6)
        ax.text(lo - 0.02, i, f"{lo:.2f}", va="center", ha="right", fontsize=7.5)
        ax.text(hi + 0.02, i, f"{hi:.2f}", va="center", ha="left", fontsize=7.5)
        ax.text((lo+hi)/2, i + 0.28, lab, ha="center", fontsize=8, color=c, fontweight="bold")
    ax.set_yticks([]); ax.set_ylim(-0.6, 4.8)
    ax.set_xlim(0.95, 2.0)
    ax.set_xlabel("densité (g/mL)")
    ax.set_title("(a) Densités accessibles par milieu", color=NAVY, fontsize=10.5)
    ax.grid(axis="x", alpha=0.25, ls=":")

    ax2 = fig.add_subplot(gs[0, 1])
    head = ["Milieu", "ρ max", "Mode", "Usage"]
    rows = [["Saccharose", "1,30", "vitesse", "organites"],
            ["CsCl", "1,90", "isopycnique", "ADN, virus"],
            ["Ficoll", "1,20", "isopycnique", "cellules"],
            ["Percoll", "1,30", "isopycnique", "cellules, org."],
            ["Iodixanol", "1,32", "isopycnique", "membranes, prot."]]
    _mktable(ax2, head, rows, [0.24, 0.16, 0.22, 0.38], 8.4, "(b) Choix du milieu")
    fig.suptitle("Figure 6 — Milieux à gradient de densité",
                 fontsize=12.5, fontweight="bold", color=NAVY)
    _save(fig, outdir, "fig06_gradients_densite",
          "Densités accessibles et usages de saccharose, CsCl, Ficoll, Percoll, iodixanol.")


# =============================================================================
# FIG 7 — Isopycnique vs vitesse
# =============================================================================
def fig07_isopycnique_vitesse(outdir):
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12.8, 5.2))
    t = np.linspace(0, 10, 200)
    # vitesse de sedimentation : position croit puis culot (palier)
    pos = 1.0 * (1 - np.exp(-0.5*t))
    ax.plot(t, pos, color=BLUE, lw=2.4)
    ax.axhline(1.0, color=GREY, ls="--", lw=1.2)
    ax.axvline(4.0, color=RED, ls=":", lw=1.6)
    ax.text(4.1, 0.15, "arrêt avant le fond", fontsize=7.5, color=RED)
    ax.text(5.5, 0.7, "culot au fond\n(si on continue)", fontsize=7.5, color=NAVY)
    ax.set_xlabel("temps de centrifugation")
    ax.set_ylabel("position dans le tube (0 = sommet, 1 = fond)")
    ax.set_title("(a) Vitesse de sédimentation\n(s dépend de taille, densité, viscosité)",
                 color=NAVY, fontsize=10)
    ax.grid(alpha=0.22, ls=":")

    # isopycnique : converge vers densite locale
    pos2 = 0.2 + 0.6 * (1 - np.exp(-0.45*t))
    ax2.plot(t, pos2, color=GREEN, lw=2.4)
    ax2.axhline(0.8, color=GREY, ls="--", lw=1.2)
    ax2.text(0.2, 0.83, "position d'équilibre (ρ particule = ρ milieu)", fontsize=7.3, color=GREY)
    ax2.axvline(6.0, color=AMBER, ls=":", lw=1.6)
    ax2.text(6.1, 0.15, "équilibre atteint", fontsize=7.5, color=AMBER)
    ax2.text(8.0, 0.6, "plus aucun déplacement\nau-delà de l'équilibre", fontsize=7.5, color=GREEN)
    ax2.set_xlabel("temps de centrifugation")
    ax2.set_ylabel("position dans le tube")
    ax2.set_title("(b) Isopycnique (équilibre de densité)", color=NAVY, fontsize=10)
    ax2.grid(alpha=0.22, ls=":")
    fig.suptitle("Figure 7 — Séparation par vitesse de sédimentation vs isopycnique",
                 fontsize=12.5, fontweight="bold", color=NAVY)
    _save(fig, outdir, "fig07_isopycnique_vitesse",
          "En vitesse la position dépend du temps ; en isopycnique elle dépend de la densité.")


# =============================================================================
# FIG 8 — Protocole hepatocytes
# =============================================================================
def fig08_protocole_hepatocytes(outdir):
    fig = plt.figure(figsize=(13.2, 6.4))
    gs = fig.add_gridspec(2, 1, height_ratios=[1.2, 1], hspace=0.35)
    ax = fig.add_subplot(gs[0])
    ax.set_xlim(0, 100); ax.set_ylim(0, 12); ax.axis("off")
    ax.set_title("(a) Fractionnement différentiel d'homogénat hépatique", color=NAVY, fontsize=11)
    steps = [("Homogénat\nH", 0, 10, 5, LBLUE),
             ("600–1000 g\n10 min", 14, 30, 5, AMBER),
             ("10 000 g\n10–20 min", 36, 56, 7, BLUE),
             ("100 000 g\n60–90 min", 62, 82, 9, GREEN)]
    prev = 5
    for lab, x0, x1, y, c in steps:
        _box(ax, x0, y - 2.2, x1 - x0, 4.0, lab, c, NAVY, 8.5)
        if x0 > 0:
            _arrow(ax, (x0 - 1, y), (x0, y), color=NAVY, lw=1.8)
            ax.text((x0 + prev_x0)/2, y + 2.6, "↑ surnageant", fontsize=7.2, ha="center", color=GREY)
        prev_x0 = x0
    # pellets
    for lab, g, c, xx in [("Noyaux", "600–1000 g", AMBER, 22),
                          ("Mitochondries", "10 000 g", BLUE, 46),
                          ("Microsomes", "100 000 g", GREEN, 72)]:
        ax.add_patch(Rectangle((xx - 3, 0.6), 6, 1.8, fc=c, ec=NAVY, lw=1.2, alpha=0.75))
        ax.text(xx, 1.5, lab, ha="center", fontsize=7.5, color="white", fontweight="bold")
        ax.text(xx, -0.2, g, ha="center", fontsize=7, color=GREY)

    ax2 = fig.add_subplot(gs[1])
    head = ["Palier (RCF)", "Organites", "Marqueur enzymatique"]
    rows = [["600–1000 g", "noyaux, débris", "ADN, histone H1"],
            ["10 000 g", "mitochondries, lysos., peroxys.", "cytochrome c oxydase, catalase"],
            ["100 000 g", "microsomes, ribosomes", "glucose-6-phosphatase, P450"],
            ["surnageant final", "cytosol", "lactate déshydrogénase"]]
    _mktable(ax2, head, rows, [0.22, 0.36, 0.42], 9.0,
             "(b) Fractions et marqueurs de pureté")
    fig.suptitle("Figure 8 — Protocole type : fractionnement subcellulaire d'hépatocytes",
                 fontsize=12.5, fontweight="bold", color=NAVY)
    _save(fig, outdir, "fig08_protocole_hepatocytes",
          "Paliers 600g → 10 000g → 100 000g et marqueurs associés.")


# =============================================================================
# FIG 9 — Facteur k
# =============================================================================
def fig09_facteur_k(outdir):
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12.6, 4.8))
    kvals = np.linspace(10, 250, 300)
    s = 1.0  # Svedberg
    t = kvals / s
    ax.plot(kvals, t, color=NAVY, lw=2.4)
    ax.fill_between(kvals, t, color=LBLUE, alpha=0.5)
    ax.set_xlabel("facteur k du rotor")
    ax.set_ylabel("temps de sédimentation t (s, pour s = 1 S)")
    ax.set_title("(a) t = k / s  — plus k est petit, plus c'est rapide", color=NAVY, fontsize=10)
    ax.grid(alpha=0.22, ls=":")
    ax.annotate("rotor performant\n(k petit → t court)", xy=(30, 30), xytext=(40, 80),
                fontsize=8, color=GREEN, arrowprops=dict(arrowstyle="->", color=GREEN))
    ax.annotate("rotor lent\n(k grand → t long)", xy=(220, 220), xytext=(140, 200),
                fontsize=8, color=RED, arrowprops=dict(arrowstyle="->", color=RED))

    ax2.axis("off")
    ax2.set_title("(b) Transfert entre rotors : t₁·k₁ = t₂·k₂", color=NAVY, fontsize=10)
    txt = ("Exemple : rotor A (k=150) 60 min\n"
           "→ rotor B (k=50) : t = 60 × 150/50 = 180 min\n\n"
           "Le facteur k (inscrit sur la fiche du rotor)\n"
           "permet de conserver la même sédimentation\n"
           "en ajustant le TEMPS, sans recalculer rpm.\n\n"
           "Plus k est petit → rotor plus efficace.")
    ax2.text(0.05, 0.85, txt, fontsize=9, va="top", linespacing=1.5, color=GREY,
             transform=ax2.transAxes)
    fig.suptitle("Figure 9 — Facteur k du rotor et temps de sédimentation",
                 fontsize=12.5, fontweight="bold", color=NAVY)
    _save(fig, outdir, "fig09_facteur_k",
          "Le produit t·k est constant entre rotors ; k petit = rotor performant.")


# =============================================================================
# FIG 10 — Ultracentrifugation analytique
# =============================================================================
def fig10_ultracentrifugeuse_analytique(outdir):
    fig = plt.figure(figsize=(13.0, 5.2))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.1, 1], wspace=0.3)
    ax = fig.add_subplot(gs[0, 0]); ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    ax.set_title("(a) Cellule d'analyse et optiques", color=NAVY, fontsize=10.5)
    ax.add_patch(Rectangle((1.0, 1.0), 8.0, 8.0, fc="#F3F7FA", ec=NAVY, lw=2))
    ax.add_patch(Rectangle((3.5, 3.0), 3.0, 4.0, fc=LBLUE, ec=BLUE, lw=1.6))
    ax.text(5.0, 7.3, "cellule\n(échantillon)", ha="center", fontsize=8, color=BLUE)
    ax.plot([3.6, 6.4], [3.1, 3.1], "r", lw=2)
    ax.text(5.0, 2.7, "front de sédimentation", ha="center", fontsize=7, color=RED)
    # optical beam
    _arrow(ax, (0.2, 5.0), (3.5, 5.0), color=AMBER, lw=2)
    _arrow(ax, (6.5, 5.0), (9.8, 5.0), color=AMBER, lw=2)
    ax.text(5.0, 5.4, "faisceau optique\n(absorbance / interféro)", ha="center", fontsize=7.5, color=ORANGE)
    ax.text(0.4, 9.4, "source UV", fontsize=7, color=GREY)
    ax.text(8.6, 9.4, "détecteur", fontsize=7, color=GREY)
    ax.text(5.0, 0.6, "Mesure EN CONTINU, sans ouvrir la cellule", ha="center",
            fontsize=7.6, style="italic", color=NAVY)

    ax2 = fig.add_subplot(gs[0, 1])
    head = ["Optique", "Grandeur mesurée", "Information"]
    rows = [["Absorbance UV-vis", "A(λ) vs r,t", "s, masse molaire"],
            ["Interférométrie", "indice de réfraction", "concentration, M"],
            ["Schlieren", "gradient d'indice", "front de sédim."]]
    _mktable(ax2, head, rows, [0.30, 0.34, 0.36], 8.6, "(b) Systèmes optiques")
    ax2.text(0.0, -0.02, "CARACTÉRISATION (s, M, pureté) — non préparation", fontsize=8,
             style="italic", color=RED, transform=ax2.transAxes)
    fig.suptitle("Figure 10 — Ultracentrifugation analytique",
                 fontsize=12.5, fontweight="bold", color=NAVY)
    _save(fig, outdir, "fig10_ultracentrifugeuse_analytique",
          "Cellule analysée en continu par optiques intégrées (absorbance, interférométrie).")


# =============================================================================
# FIG 11 — Sécurité : équilibrage
# =============================================================================
def fig11_securite_equilibrage(outdir):
    fig = plt.figure(figsize=(13.0, 5.4))
    gs = fig.add_gridspec(1, 2, width_ratios=[1, 1], wspace=0.3)
    ax = fig.add_subplot(gs[0, 0]); ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    ax.set_title("(a) Équilibrage de deux tubes opposés", color=NAVY, fontsize=10.5)
    # rotor with two opposite tubes
    ax.add_patch(Circle((5, 5), 3.8, fc="#F3F7FA", ec=NAVY, lw=2))
    ax.add_patch(Rectangle((4.3, 1.0), 1.4, 4.2, fc=LBLUE, ec=BLUE, lw=1.6))
    ax.text(5.0, 5.7, "tube 1\n12,35 g", ha="center", fontsize=8, color=BLUE)
    ax.add_patch(Rectangle((4.3, 5.8), 1.4, 4.2, fc=LBLUE, ec=BLUE, lw=1.6))
    ax.text(5.0, 8.1 if False else 8.3, "tube 3\n12,30 g", ha="center", fontsize=8, color=BLUE)
    ax.text(9.4, 5, "axe", fontsize=7, color=GREY)
    ax.add_patch(Circle((5, 5), 0.18, fc=NAVY))
    ax.annotate("Δm = 0,05 g ≤ 0,1 g", xy=(5, 3.0), xytext=(1.2, 2.2), fontsize=8.2, color=GREEN,
                arrowprops=dict(arrowstyle="->", color=GREEN))
    ax.text(5, 9.4, "✓ ÉQUILIBRÉ", ha="center", fontsize=10, color=GREEN, fontweight="bold")

    ax2 = fig.add_subplot(gs[0, 1])
    head = ["Règle", "Valeur"]
    rows = [["Équilibrage opposé", "± 0,1 g (mieux ± 0,01 g ultra)"],
            ["Milieu d'ajustement", "même densité que l'échantillon"],
            ["Position", "diamétralement opposée"],
            ["Vitesse max", "respecter rpm_max du rotor"],
            ["Vide (ultra)", "établi AVANT la pleine vitesse"],
            ["Ouverture", "uniquement à l'arrêt complet"]]
    _mktable(ax2, head, rows, [0.45, 0.55], 8.8, "(b) Consignes de sécurité absolues")
    fig.suptitle("Figure 11 — Sécurité : équilibrage des charges",
                 fontsize=12.5, fontweight="bold", color=NAVY)
    _save(fig, outdir, "fig11_securite_equilibrage",
          "Équilibrage à ±0,1 g par paires opposées avec un milieu de même densité.")


# =============================================================================
# FIG 12 — Arbre décisionnel
# =============================================================================
def fig12_arbre_decisionnel(outdir):
    fig = plt.figure(figsize=(13.2, 6.4))
    ax = fig.add_subplot(111); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    ax.set_title("Figure 12 — Arbre de décision : choisir rotor et mode de séparation",
                 fontsize=12.5, fontweight="bold", color=NAVY)

    def node(x, y, w, h, t, c, tc="white", fs=8.2):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.01,rounding_size=0.4",
                                    fc=c, ec="black", lw=1.0))
        ax.text(x + w/2, y + h/2, t, ha="center", va="center", fontsize=fs, color=tc,
                linespacing=1.2)

    node(2, 44, 18, 12, "Quelle cible ?", NAVY)
    node(2, 20, 18, 12, "Taille de\nl'échantillon ?", NAVY)
    # branches cibles
    node(28, 60, 20, 12, "Cellules /\nnoyaux", BLUE)
    node(28, 44, 20, 12, "Organites\n(mito, micros.)", GREEN)
    node(28, 28, 20, 12, "Macromolécules\n(ADN, prot.)", PURPLE)
    # choix rotor
    node(54, 60, 20, 12, "Basse vitesse\n(angle fixe)", ORANGE)
    node(54, 44, 20, 12, "Haute vitesse\n(balancé/angle)", BLUE)
    node(54, 28, 20, 12, "Ultracentrifugation\n(vertical/dense)", PURPLE)
    # mode
    node(78, 52, 20, 12, "Vitesse de\nsédimentation", AMBER)
    node(78, 36, 20, 12, "Isopycnique\n(gradient)", GREEN)
    # arrows
    for (x1, y1, x2, y2) in [(20, 50, 28, 66), (20, 50, 28, 50), (20, 50, 28, 34),
                             (48, 66, 54, 66), (48, 50, 54, 50), (48, 34, 54, 34),
                             (74, 66, 78, 58), (74, 50, 78, 58), (74, 42, 78, 42), (74, 34, 78, 42)]:
        _arrow(ax, (x1, y1), (x2, y2), color=GREY, lw=1.4)
    # secondary branch (taille)
    node(28, 14, 20, 10, "Faible volume →\nmicrocentrifugueuse", ORANGE)
    node(28, 2, 20, 10, "Gros volume →\ncentrifugeuse paillasse", BLUE)
    _arrow(ax, (20, 26), (28, 19), color=GREY, lw=1.4)
    _arrow(ax, (20, 26), (28, 7), color=GREY, lw=1.4)
    ax.text(50, 92, "Commencez par la TAILLE de la cible, puis le ROTR et enfin le MODE de gradient",
            ha="center", fontsize=9, color=NAVY, style="italic")
    _save(fig, outdir, "fig12_arbre_decisionnel",
          "Arbre de décision rotor/mode adapté à la taille et à la densité de la cible.")


# =============================================================================
BUILDERS = [fig01_centrifugation_principe, fig02_lois_physiques, fig03_classification,
            fig04_rotors, fig05_comparaison_rotors, fig06_gradients_densite,
            fig07_isopycnique_vitesse, fig08_protocole_hepatocytes, fig09_facteur_k,
            fig10_ultracentrifugeuse_analytique, fig11_securite_equilibrage,
            fig12_arbre_decisionnel]


def build_all(outdir: str) -> dict[str, str]:
    os.makedirs(outdir, exist_ok=True)
    print(f"[Module 2] Génération de {len(BUILDERS)} planches dans {outdir}")
    for f in BUILDERS:
        f(outdir)
    print(f"[Module 2] Terminé : {len(FIGS)} figures.")
    return FIGS


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Figures du Module 2 — Centrifugation")
    here = os.path.dirname(os.path.abspath(__file__))
    p.add_argument("--outdir", default=os.path.join(here, "..", "figures"))
    a = p.parse_args()
    build_all(os.path.abspath(a.outdir))
