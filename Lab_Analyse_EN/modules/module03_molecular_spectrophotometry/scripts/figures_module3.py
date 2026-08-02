#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'\n=============================================================================\n MODULE 3 — MOLECULAR SPECTROPHOTOMETRY  (L3 Laboratory Techniques)\n Script 1/4 : SCIENTIFIC FIGURE GENERATOR\n-----------------------------------------------------------------------------\n Produces 13 plates (PNG 300 dpi + SVG) used by the DOCX and PPTX scripts\n and by the interactive HTML version.\n Dependencies : matplotlib >= 3.5, numpy >= 1.21\n Usage        : python3 figures_module3.py [--outdir ../figures]\n=============================================================================\n'
from __future__ import annotations

import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle, Circle, Ellipse
from matplotlib.lines import Line2D

# ----------------------------------------------------------------------------
# SHARED GRAPHIC CHARTER (identical to the DOCX/PPTX charter)
# ----------------------------------------------------------------------------
NAVY   = "#003366"
BLUE   = "#1f77b4"
LBLUE  = "#E8F4FD"
GREEN  = "#2e7d32"
LGREEN = "#E8F5E9"
AMBER  = "#f9a825"
LAMBER = "#FFF8E1"
RED    = "#c62828"
LRED   = "#FDECEA"
GREY   = "#555555"
PURPLE = "#6a1b9a"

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

FIGS: dict[str, str] = {}   # file_name -> caption (reused by the other scripts)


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


def _box(ax, x, y, w, h, label, fc, ec=NAVY, fs=9, tc="black", rad=0.02):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle=f"round,pad=0.01,rounding_size={rad}",
                                fc=fc, ec=ec, lw=1.6, zorder=2))
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
            fontsize=fs, color=tc, zorder=3, linespacing=1.35)


def _arrow(ax, p1, p2, color=NAVY, lw=1.8, style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle=style, mutation_scale=14,
                                 color=color, lw=lw, linestyle=ls, zorder=4))


# =============================================================================
# FIG 1 — Electromagnetic spectrum and molecular transitions
# =============================================================================
def fig01_spectre_em(outdir):
    fig, (ax, ax2) = plt.subplots(2, 1, figsize=(11, 5.4),
                                  gridspec_kw={"height_ratios": [1.15, 1]})
    bands = [
        ('X-rays\n< 10 nm',        0.00, 0.10, "#9c27b0", 'Core-electron\ntransitions'),
        ('Far UV\n10–190 nm',   0.10, 0.22, "#673ab7", "$\\sigma \\to \\sigma^*$"),
        ('Near UV\n190–400 nm',    0.22, 0.46, "#3f51b5", "$n\\to\\pi^*,\\ \\pi\\to\\pi^*$"),
        ("Visible\n400–800 nm",      0.46, 0.70, "#4caf50", '$\\pi\\to\\pi^*$ conjugated,\nd–d'),
        ("IR\n0,8–50 µm",            0.70, 0.88, "#ff9800", 'Bond\nvibrations'),
        ('Microwaves\n> 1 mm',      0.88, 1.00, "#e53935", 'Molecular\nrotations'),
    ]
    for name, x0, x1, c, trans in bands:
        ax.add_patch(Rectangle((x0, 0.45), x1 - x0, 0.42, fc=c, ec="white", lw=2, alpha=0.88))
        ax.text((x0 + x1) / 2, 0.66, name, ha="center", va="center",
                color="white", fontsize=9, fontweight="bold")
        ax.text((x0 + x1) / 2, 0.26, trans, ha="center", va="center", fontsize=8.2, color=GREY)
    ax.add_patch(Rectangle((0.22, 0.40), 0.48, 0.52, fc="none", ec=RED, lw=2.4, ls="--"))
    ax.text(0.46, 0.98, 'RANGE OF UV–VISIBLE MOLECULAR SPECTROPHOTOMETRY (190–800 nm)',
            ha="center", va="center", fontsize=10, fontweight="bold", color=RED)
    ax.annotate('$E = h\\nu = hc/\\lambda$   →   energy ↑ as λ ↓',
                xy=(0.5, 0.06), ha="center", fontsize=10.5, color=NAVY, fontweight="bold")
    ax.set_xlim(-0.01, 1.01); ax.set_ylim(0, 1.05); ax.axis("off")

    # panel 2: energy levels
    ax2.axis("off")
    ax2.set_xlim(0, 10); ax2.set_ylim(0, 4.2)
    lv = {"S0": 0.5, "S1": 2.6, "S2": 3.6}
    for k, y in lv.items():
        ax2.plot([1.2, 4.2], [y, y], color=NAVY, lw=2.4)
        ax2.text(1.0, y, k, ha="right", va="center", fontsize=10, fontweight="bold", color=NAVY)
        for i in range(1, 4):     # vibrational sublevels
            ax2.plot([1.2, 4.2], [y + 0.18 * i, y + 0.18 * i], color=GREY, lw=0.7, alpha=0.6)
    _arrow(ax2, (1.9, 0.5), (1.9, 2.6), color="#3f51b5", lw=2.4)
    ax2.text(1.75, 1.6, "Absorption\n$\\pi\\to\\pi^*$", ha="right", fontsize=8.6, color="#3f51b5")
    _arrow(ax2, (3.1, 0.5), (3.1, 3.6), color="#673ab7", lw=2.4)
    ax2.text(3.25, 2.1, 'Far-UV\nabsorption', ha="left", fontsize=8.6, color="#673ab7")
    ax2.text(5.2, 3.4, "Common biological chromophores", fontsize=10, fontweight="bold", color=NAVY)
    rows = [("Trp / Tyr / Phe", "$\\pi\\to\\pi^*$ aromatic ring", "280 nm"),
            ('Nucleic bases', "$\\pi\\to\\pi^*$ purine/pyrimidine", "260 nm"),
            ('Peptide bond', "$n\\to\\pi^*$ C=O", "190–220 nm"),
            ('Heme (Fe-porphyrin)', 'Soret band', "410 nm"),
            ("NAD(P)H", '$\\pi\\to\\pi^*$ reduced nicotinamide', "340 nm")]
    for i, (a, b, c) in enumerate(rows):
        y = 2.85 - i * 0.55
        ax2.text(5.2, y, "•", fontsize=12, color=BLUE)
        ax2.text(5.45, y, a, fontsize=9, fontweight="bold", va="center")
        ax2.text(7.4, y, b, fontsize=8.4, va="center", color=GREY)
        ax2.text(9.9, y, c, fontsize=9, va="center", ha="right", color=RED, fontweight="bold")
    fig.suptitle('Figure 1 — Electromagnetic spectrum, electronic transitions and biological chromophores',
                 fontsize=12, fontweight="bold", color=NAVY, y=1.0)
    return _save(fig, outdir, "fig01_spectre_em",
                 'Electromagnetic spectrum, electronic transitions and biological chromophores.')


# =============================================================================
# FIG 2 — Spectrophotometer architecture (single- and double-beam)
# =============================================================================
def fig02_architecture(outdir):
    fig, (ax, ax2) = plt.subplots(2, 1, figsize=(11.5, 6.6))
    for a in (ax, ax2):
        a.set_xlim(0, 12); a.set_ylim(0, 3.2); a.axis("off")

    # --- monofaisceau
    ax.text(0.05, 3.05, "(a) Montage MONOFAISCEAU (single-beam)", fontsize=10.5,
            fontweight="bold", color=NAVY)
    comp = [(0.15, 'SOURCE\nD$_2$ 190–350 nm\nW halogen\n330–1100 nm', 2.15, LBLUE),
            (2.65, 'MONOCHROMATOR\nslit + grating\n1200 lines/mm', 2.1, LBLUE),
            (5.10, "CUVETTE\n$\\ell$ = 1,00 cm\nquartz / PS", 1.6, LAMBER),
            (7.05, 'DETECTOR\nSi photodiode\nor PMT', 1.75, LBLUE),
            (9.15, "AMPLI + CAN\n16 bits", 1.4, LBLUE),
            (10.90, "AFFICHAGE\n$A$, $T$", 1.05, LGREEN)]
    for x, lab, w, c in comp:
        _box(ax, x, 1.05, w, 1.15, lab, c, fs=8.1)
    for i in range(len(comp) - 1):
        x0 = comp[i][0] + comp[i][2]; x1 = comp[i + 1][0]
        _arrow(ax, (x0, 1.62), (x1, 1.62), color=AMBER if i in (1, 2) else NAVY, lw=2.2)
    ax.text(4.75, 0.62, "$I_0$", fontsize=12, color=AMBER, fontweight="bold")
    ax.text(6.85, 0.62, "$I$", fontsize=12, color=AMBER, fontweight="bold")
    ax.text(6.0, 0.25, "$T = I/I_0$   ;   $A = -\\log_{10} T$",
            ha="center", fontsize=10.5, color=NAVY, fontweight="bold")
    ax.text(0.15, 0.62, 'Lamp switchover\naround 330–350 nm', fontsize=7.6, color=GREY)

    # --- double faisceau
    ax2.text(0.05, 3.05, '(b) DOUBLE-BEAM layout — correction of source drift',
             fontsize=10.5, fontweight="bold", color=NAVY)
    _box(ax2, 0.3, 1.25, 1.8, 0.95, "SOURCE", LBLUE, fs=8.5)
    _box(ax2, 2.4, 1.25, 2.0, 0.95, "MONOCHROMATEUR", LBLUE, fs=8.2)
    _box(ax2, 4.8, 1.25, 1.3, 0.95, "CHOPPER\n(miroir\ntournant)", "#FFE0B2", fs=7.6)
    _box(ax2, 6.6, 2.15, 1.8, 0.75, 'SAMPLE cuvette', LAMBER, fs=8)
    _box(ax2, 6.6, 0.55, 1.8, 0.75, 'REFERENCE cuvette', "#EDE7F6", fs=8)
    _box(ax2, 8.9, 1.25, 1.5, 0.95, 'DETECTOR(S)', LBLUE, fs=8.5)
    _box(ax2, 10.7, 1.25, 1.1, 0.95, "$A$ = f(λ)", LGREEN, fs=9)
    _arrow(ax2, (2.1, 1.72), (2.4, 1.72)); _arrow(ax2, (4.4, 1.72), (4.8, 1.72))
    _arrow(ax2, (6.1, 1.9), (6.6, 2.5), color=AMBER, lw=2.2)
    _arrow(ax2, (6.1, 1.55), (6.6, 0.95), color=PURPLE, lw=2.2)
    _arrow(ax2, (8.4, 2.5), (8.9, 1.9), color=AMBER, lw=2.2)
    _arrow(ax2, (8.4, 0.95), (8.9, 1.55), color=PURPLE, lw=2.2)
    _arrow(ax2, (10.4, 1.72), (10.7, 1.72))
    ax2.text(6.0, 0.15, 'The $I_{sample}/I_{ref}$ ratio is measured in real time → immunity to lamp ageing and mains fluctuations; essential for spectral scans and long kinetic runs.',
             fontsize=8.4, color=GREY, ha="center")
    fig.suptitle('Figure 2 — Instrument architecture of a UV–visible spectrophotometer',
                 fontsize=12, fontweight="bold", color=NAVY, y=0.99)
    return _save(fig, outdir, "fig02_architecture",
                 'Instrument architecture: single-beam and double-beam layouts.')


# =============================================================================
# FIG 3 — Beer-Lambert law: linearity, deviations, range of validity
# =============================================================================
def fig03_beer_lambert(outdir):
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.2))

    # (a) principe d'attenuation
    ax = axes[0]; ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    ax.add_patch(Rectangle((3.2, 2.2), 3.4, 5.6, fc="#CDE7F7", ec=NAVY, lw=2))
    rng = np.random.default_rng(7)
    ax.scatter(rng.uniform(3.4, 6.4, 60), rng.uniform(2.4, 7.6, 60), s=26,
               color=NAVY, alpha=0.55, zorder=3)
    for y in (3.2, 5.0, 6.8):
        _arrow(ax, (0.6, y), (3.2, y), color=AMBER, lw=3.0)
        _arrow(ax, (6.6, y), (9.2, y), color=AMBER, lw=1.2)
    ax.text(1.6, 8.4, "$I_0$", fontsize=15, color=AMBER, fontweight="bold")
    ax.text(7.8, 8.4, "$I < I_0$", fontsize=13, color=AMBER, fontweight="bold")
    ax.annotate("", xy=(3.2, 1.5), xytext=(6.6, 1.5),
                arrowprops=dict(arrowstyle="<->", color=RED, lw=1.8))
    ax.text(4.9, 0.95, "$\\ell$ (cm)", ha="center", fontsize=11, color=RED, fontweight="bold")
    ax.text(4.9, 8.9, "concentration $c$", ha="center", fontsize=10, color=NAVY)
    ax.set_title('(a) Attenuation of the beam', color=NAVY)
    ax.text(5, 0.1, "$A=\\log_{10}(I_0/I)=\\varepsilon\\,\\ell\\,c$", ha="center",
            fontsize=12, color=NAVY, fontweight="bold")

    # (b) line and deviations
    ax = axes[1]
    c = np.linspace(0, 2.4, 300)
    eps_l = 0.5
    A_id = eps_l * c
    A_re = 1.6 * (1 - np.exp(-eps_l * c / 1.6)) + 0.02 * c   # deviation negative
    ax.plot(c, A_id, "--", color=GREY, lw=1.8, label='Ideal $A=\\varepsilon\\ell c$')
    ax.plot(c, A_re, "-", color=NAVY, lw=2.6, label='Real (negative deviation)')
    ax.axhspan(0.2, 0.8, color=LGREEN, alpha=0.85, zorder=0)
    ax.axhline(0.2, color=GREEN, lw=1.2, ls=":"); ax.axhline(0.8, color=GREEN, lw=1.2, ls=":")
    ax.text(2.35, 0.5, 'OPTIMAL RANGE\n$0.2 < A < 0.8$', ha="right", va="center",
            fontsize=9, color=GREEN, fontweight="bold")
    ax.axhspan(0.0, 0.2, color=LRED, alpha=0.5, zorder=0)
    ax.text(0.05, 0.09, 'detector noise dominant', fontsize=7.8, color=RED)
    ax.axhspan(0.8, 1.7, color="#FFF3E0", alpha=0.7, zorder=0)
    ax.text(0.05, 1.45, 'stray light,\nsaturation, aggregation', fontsize=7.8, color="#E65100")
    ax.set_xlabel('Concentration $c$ (arbitrary unit)'); ax.set_ylabel("Absorbance $A$")
    ax.set_xlim(0, 2.4); ax.set_ylim(0, 1.7)
    ax.legend(loc="lower right", fontsize=8.5)
    ax.set_title('(b) Linear range', color=NAVY)

    # (c) erreur photometrique relative
    ax = axes[2]
    A = np.linspace(0.02, 2.2, 500)
    T = 10 ** (-A)
    dT = 0.005                      # incertitude absolue sur T (0,5 %)
    err = 100 * (0.4343 * dT) / (T * A)
    ax.plot(A, err, color=NAVY, lw=2.6)
    ax.axvspan(0.2, 0.8, color=LGREEN, alpha=0.85, zorder=0)
    Amin = A[np.argmin(err)]
    ax.plot([Amin], [err.min()], "o", color=RED, ms=8, zorder=5)
    ax.annotate('theoretical minimum\n$A$ = ',
                xy=(Amin, err.min()), xytext=(0.95, 3.2), fontsize=8.6, color=RED,
                arrowprops=dict(arrowstyle="->", color=RED))
    ax.set_xlabel("Absorbance $A$"); ax.set_ylabel('Relative error $\\Delta c/c$ (%)')
    ax.set_ylim(0, 8); ax.set_xlim(0, 2.2)
    ax.set_title('(c) Photometric error ($\\Delta T$ = 0.5%)', color=NAVY)
    fig.suptitle('Figure 3 — Beer–Lambert law: principle, linearity and photometric optimum',
                 fontsize=12, fontweight="bold", color=NAVY)
    fig.tight_layout()
    return _save(fig, outdir, "fig03_beer_lambert",
                 'Beer–Lambert law: attenuation, linear range and photometric error.')


# =============================================================================
# FIG 4 — BSA (Bradford) calibration line with regression and CI
# =============================================================================
def fig04_etalonnage(outdir):
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.4))
    x = np.array([0, 2.5, 5.0, 7.5, 10.0, 15.0, 20.0])          # µg BSA / mL
    y = np.array([0.000, 0.121, 0.243, 0.359, 0.472, 0.688, 0.885])
    rng = np.random.default_rng(3)
    y_exp = y + rng.normal(0, 0.008, y.size); y_exp[0] = 0.0
    m, b = np.polyfit(x, y_exp, 1)
    yy = m * x + b
    ss_res = float(np.sum((y_exp - yy) ** 2)); ss_tot = float(np.sum((y_exp - y_exp.mean()) ** 2))
    r2 = 1 - ss_res / ss_tot
    xf = np.linspace(0, 21, 100)
    ax.plot(xf, m * xf + b, "-", color=NAVY, lw=2.2,
            label=f"$A_{{595}} = {m:.4f}\\,C + {b:.4f}$\n$R^2 = {r2:.4f}$")
    ax.errorbar(x, y_exp, yerr=0.012, fmt="o", color=RED, ms=7, capsize=3, label='BSA standards (n = 3)')
    A_inc = 0.412
    C_inc = (A_inc - b) / m
    ax.plot([0, C_inc], [A_inc, A_inc], ":", color=GREEN, lw=1.8)
    ax.plot([C_inc, C_inc], [0, A_inc], ":", color=GREEN, lw=1.8)
    ax.plot([C_inc], [A_inc], "s", color=GREEN, ms=9)
    ax.annotate(f"inconnu : $A$ = {A_inc:.3f}\n→ C = {C_inc:.2f} µg/mL",
                xy=(C_inc, A_inc), xytext=(1.0, 0.72), fontsize=9, color=GREEN,
                fontweight="bold", arrowprops=dict(arrowstyle="->", color=GREEN))
    ax.set_xlabel("[BSA] (µg·mL$^{-1}$)"); ax.set_ylabel("$A_{595}$ (Bradford)")
    ax.set_title('(a) Calibration line and inverse reading', color=NAVY)
    ax.legend(fontsize=8.4, loc="lower right"); ax.grid(alpha=0.25, ls=":")

    # residus
    res = y_exp - (m * x + b)
    ax2.axhline(0, color=NAVY, lw=1.4)
    ax2.bar(x, res, width=0.9, color=BLUE, edgecolor=NAVY)
    ax2.axhspan(-0.015, 0.015, color=LGREEN, alpha=0.7, zorder=0)
    ax2.set_xlabel("[BSA] (µg·mL$^{-1}$)"); ax2.set_ylabel('Residual $A_{obs}-A_{calc}$')
    ax2.set_title('(b) Residual analysis (random scatter = valid model)', color=NAVY, fontsize=10)
    ax2.grid(alpha=0.25, ls=":")
    sy = float(np.sqrt(ss_res / (x.size - 2)))
    ax2.text(0.98, 0.04, f"$s_{{y/x}}$ = {sy:.4f}\nLD = 3,3·$s_{{y/x}}$/pente = {3.3*sy/m:.2f} µg/mL\n"
                          f"LQ = 10·$s_{{y/x}}$/pente = {10*sy/m:.2f} µg/mL",
             transform=ax2.transAxes, ha="right", va="bottom", fontsize=8.4,
             bbox=dict(fc=LAMBER, ec=AMBER))
    fig.suptitle('Figure 4 — External calibration: linear regression, residuals, limits of detection and quantification',
                 fontsize=11.5, fontweight="bold", color=NAVY)
    fig.tight_layout()
    return _save(fig, outdir, "fig04_etalonnage",
                 'BSA/Bradford calibration line, residuals, LOD and LOQ.')


# =============================================================================
# FIG 5 — Nucleic acid spectrum and purity ratios
# =============================================================================
def fig05_adn(outdir):
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12, 4.5),
                                  gridspec_kw={"width_ratios": [1.35, 1]})
    lam = np.linspace(220, 330, 400)

    def gauss(x, mu, s, a): return a * np.exp(-0.5 * ((x - mu) / s) ** 2)

    pur = gauss(lam, 260, 21, 0.98) + gauss(lam, 232, 14, 0.28) + 0.004
    prot = gauss(lam, 260, 21, 0.60) + gauss(lam, 280, 12, 0.42) + gauss(lam, 232, 14, 0.22) + 0.01
    phen = gauss(lam, 260, 21, 0.72) + gauss(lam, 270, 11, 0.55) + gauss(lam, 230, 12, 0.85) + 0.01

    ax.plot(lam, pur, color=GREEN, lw=2.6, label='Pure DNA — A260/A280 = 1.85; A260/A230 = 2.15')
    ax.plot(lam, prot, color=RED, lw=2.2, ls="--", label='Protein contamination — A260/A280 = 1.55')
    ax.plot(lam, phen, color=PURPLE, lw=2.2, ls=":", label='Phenol/guanidine/EDTA — A260/A230 = 0.9')
    for x0, c, t in [(260, NAVY, "260 nm\nbases"), (280, RED, "280 nm\nTrp/Tyr"), (230, PURPLE, '230 nm\nphenol')]:
        ax.axvline(x0, color=c, lw=1.0, ls="-.", alpha=0.6)
        ax.text(x0, 1.16, t, ha="center", fontsize=8, color=c, fontweight="bold")
    ax.set_xlabel('Wavelength λ (nm)'); ax.set_ylabel('Absorbance (normalized)')
    ax.set_xlim(220, 330); ax.set_ylim(0, 1.3)
    ax.legend(fontsize=8, loc="upper right"); ax.grid(alpha=0.22, ls=":")
    ax.set_title('(a) 220–330 nm spectra: diagnosing contaminants', color=NAVY, fontsize=10.5)

    ax2.axis("off"); ax2.set_xlim(0, 10); ax2.set_ylim(0, 10)
    ax2.text(5, 9.6, 'Conversion factors (A$_{260}$ = 1; $\\ell$ = 1 cm)',
             ha="center", fontsize=10, fontweight="bold", color=NAVY)
    conv = [('Double-stranded DNA', "50 µg·mL$^{-1}$"),
            ('Single-stranded DNA', "33 µg·mL$^{-1}$"),
            ('RNA', "40 µg·mL$^{-1}$"),
            ('Oligonucleotide', "≈ 33 µg·mL$^{-1}$")]
    for i, (a, b) in enumerate(conv):
        y = 8.7 - i * 0.62
        ax2.text(0.4, y, "▸ " + a, fontsize=9)
        ax2.text(9.6, y, b, fontsize=9, ha="right", fontweight="bold", color=BLUE)
    ax2.add_patch(FancyBboxPatch((0.2, 0.4), 9.6, 5.4, boxstyle="round,pad=0.15",
                                 fc=LBLUE, ec=NAVY, lw=1.6))
    ax2.text(5, 5.4, 'RATIO INTERPRETATION CHART', ha="center",
             fontsize=9.6, fontweight="bold", color=NAVY)
    grid = [("A260/A280 ≈ 1,8", 'Pure DNA', GREEN),
            ("A260/A280 ≈ 2,0", 'Pure RNA', GREEN),
            ("A260/A280 < 1,7", 'proteins, residual phenol', RED),
            ("A260/A280 > 2,1", 'degradation, free nucleotides', RED),
            ("A260/A230 = 2,0–2,2", 'no salts/solvents', GREEN),
            ("A260/A230 < 1,8", 'guanidine, EDTA, carbohydrates, phenol', RED),
            ("A320 > 0,02", 'turbidity → subtract the baseline', RED)]
    for i, (a, b, c) in enumerate(grid):
        y = 4.85 - i * 0.62
        ax2.text(0.5, y, a, fontsize=8.6, fontweight="bold", color=c)
        ax2.text(4.3, y, "→ " + b, fontsize=8.4, color="#333333")
    fig.suptitle('Figure 5 — Nucleic acid quantification: spectra and purity ratios',
                 fontsize=12, fontweight="bold", color=NAVY)
    fig.tight_layout()
    return _save(fig, outdir, "fig05_adn",
                 'UV spectra of nucleic acids and interpretation chart for the A260/A280 and A260/A230 ratios.')


# =============================================================================
# FIG 6 — Comparison of protein assay methods
# =============================================================================
def fig06_proteines(outdir):
    fig = plt.figure(figsize=(12.5, 6.2))
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.05], hspace=0.42, wspace=0.26)

    # (a) gammes dynamiques
    ax = fig.add_subplot(gs[0, :])
    meths = ["A$_{280}$ direct", "Bradford (micro)", "Bradford (std)", "Lowry", "BCA", "BCA micro"]
    lo = [50, 1, 20, 10, 20, 0.5]
    hi = [3000, 25, 1500, 1000, 2000, 20]
    cols = [GREY, BLUE, NAVY, PURPLE, GREEN, "#00897b"]
    for i, (m, a, b, c) in enumerate(zip(meths, lo, hi, cols)):
        ax.plot([a, b], [i, i], lw=9, color=c, solid_capstyle="round", alpha=0.85)
        ax.text(b * 1.25, i, f"{a}–{b} µg/mL", va="center", fontsize=8.4, color=c, fontweight="bold")
    ax.set_yticks(range(len(meths))); ax.set_yticklabels(meths, fontsize=9)
    ax.set_xscale("log"); ax.set_xlim(0.3, 30000)
    ax.set_xlabel('Dynamic range (µg·mL$^{-1}$, logarithmic scale)')
    ax.set_title('(a) Comparison of working ranges', color=NAVY, fontsize=10.5)
    ax.grid(axis="x", alpha=0.3, ls=":")

    # (b) chimie
    ax2 = fig.add_subplot(gs[1, 0]); ax2.axis("off"); ax2.set_xlim(0, 10); ax2.set_ylim(0, 10)
    ax2.set_title("(b) Bases chimiques", color=NAVY, fontsize=10.5, loc="left")
    _box(ax2, 0.2, 7.4, 9.6, 2.2,
         'BRADFORD  (λ = 595 nm, 5 min, 20 °C)\nCoomassie Blue G-250: red cationic form (470 nm)\n→ blue anionic form (595 nm) upon binding Arg/Lys/aromatics\nInterferences: detergents (SDS > 0.01%), Triton X-100',
         LBLUE, fs=7.8)
    _box(ax2, 0.2, 4.2, 9.6, 2.8,
         'LOWRY  (λ = 750 nm, 40 min)\nStep 1: biuret — Cu$^{2+}$ + peptide bonds (alkaline medium) → Cu$^{+}$\nStep 2: reduction of the Folin–Ciocalteu reagent (phosphomolybdotungstate)\nby Tyr, Trp, Cys and the Cu$^{+}$–peptide complex → molybdenum blue\nInterferences: reducing agents, EDTA, Tris, detergents, sugars',
         LAMBER, fs=7.8)
    _box(ax2, 0.2, 0.9, 9.6, 2.9,
         'BCA  (λ = 562 nm, 30 min at 37 °C)\nStep 1: biuret — Cu$^{2+}$ → Cu$^{+}$ (proteins, alkaline medium)\nStep 2: 2 BCA + Cu$^{+}$ → purple chelate (high $\\varepsilon_{562}$, very stable)\nCompatible with 5% SDS, Triton, 6 M urea; sensitive to reducing agents (DTT, β-ME) and to glucose',
         LGREEN, fs=7.8)

    # (c) response curves
    ax3 = fig.add_subplot(gs[1, 1])
    C = np.linspace(0, 1200, 300)
    ax3.plot(C, 1.15 * (1 - np.exp(-C / 420)), color=NAVY, lw=2.4, label='Bradford (hyperbolic response)')
    ax3.plot(C, 0.00092 * C, color=GREEN, lw=2.4, label='BCA (near linear)')
    ax3.plot(C, 0.95 * (1 - np.exp(-C / 620)), color=PURPLE, lw=2.2, ls="--", label="Lowry")
    ax3.set_xlabel('[Protein] (µg·mL$^{-1}$)'); ax3.set_ylabel("Absorbance")
    ax3.legend(fontsize=8); ax3.grid(alpha=0.25, ls=":")
    ax3.set_title('(c) Linearity of the response', color=NAVY, fontsize=10.5)
    ax3.text(0.98, 0.06, 'Protein-to-protein variability:\nBradford ±30% · Lowry ±15% · BCA ±10%',
             transform=ax3.transAxes, ha="right", va="bottom", fontsize=7.8,
             bbox=dict(fc=LRED, ec=RED))
    fig.suptitle('Figure 6 — Protein quantification: A$_{280}$, Bradford, Lowry and BCA',
                 fontsize=12, fontweight="bold", color=NAVY, y=0.985)
    return _save(fig, outdir, "fig06_proteines",
                 'Comparison of protein assays: ranges, chemistries and linearity.')


# =============================================================================
# FIG 7 — Jablonski diagram and Stokes shift
# =============================================================================
def fig07_jablonski(outdir):
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12.4, 5.0))
    ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    lev = {"S$_0$": 1.0, "S$_1$": 6.0, "S$_2$": 8.2, "T$_1$": 4.4}
    xs = {"S$_0$": (1.0, 5.2), "S$_1$": (1.0, 5.2), "S$_2$": (1.0, 5.2), "T$_1$": (6.2, 8.8)}
    for k, y in lev.items():
        x0, x1 = xs[k]
        ax.plot([x0, x1], [y, y], color=NAVY if "T" not in k else RED, lw=2.6)
        ax.text(x0 - 0.15, y, k, ha="right", va="center", fontsize=10, fontweight="bold",
                color=NAVY if "T" not in k else RED)
        for i in range(1, 4):
            ax.plot([x0, x1], [y + 0.26 * i, y + 0.26 * i], color=GREY, lw=0.7, alpha=0.55)
    _arrow(ax, (1.7, 1.0), (1.7, 8.2), color="#3f51b5", lw=2.6)
    ax.text(1.55, 4.6, "Absorption\n$10^{-15}$ s", ha="right", fontsize=8, color="#3f51b5")
    _arrow(ax, (2.6, 1.0), (2.6, 6.0), color="#3f51b5", lw=2.6)
    ax.annotate("", xy=(2.0, 6.0), xytext=(1.85, 8.2),
                arrowprops=dict(arrowstyle="->", color=AMBER, lw=2, ls="--",
                                connectionstyle="arc3,rad=-0.25"))
    ax.text(2.25, 7.2, "Conversion interne +\nrelaxation vibrationnelle\n$10^{-12}$ s", fontsize=7.6, color=AMBER)
    _arrow(ax, (4.2, 6.0), (4.2, 1.0), color=GREEN, lw=2.8)
    ax.text(4.35, 3.4, "FLUORESCENCE\n$10^{-9}$–$10^{-8}$ s\nλ$_{em}$ > λ$_{ex}$", fontsize=8.4,
            color=GREEN, fontweight="bold")
    ax.annotate("", xy=(6.2, 4.4), xytext=(5.2, 5.9),
                arrowprops=dict(arrowstyle="->", color=RED, lw=1.8, ls=":"))
    ax.text(5.3, 5.2, "CIS", fontsize=8, color=RED)
    _arrow(ax, (7.5, 4.4), (7.5, 1.0), color=RED, lw=2.4, ls="--")
    ax.text(7.65, 2.6, "PHOSPHORESCENCE\n$10^{-3}$–10 s", fontsize=8.2, color=RED)
    ax.set_title('(a) Jablonski diagram', color=NAVY)
    ax.text(5, 0.1, "$\\Phi_F = k_r/(k_r + k_{nr})$   ;   $\\tau = 1/(k_r+k_{nr})$",
            ha="center", fontsize=10.5, color=NAVY, fontweight="bold")

    # (b) Stokes
    lam = np.linspace(400, 650, 500)
    exc = np.exp(-0.5 * ((lam - 488) / 17) ** 2)
    emi = np.exp(-0.5 * ((lam - 519) / 22) ** 2)
    ax2.fill_between(lam, exc, color="#3f51b5", alpha=0.35)
    ax2.fill_between(lam, emi, color=GREEN, alpha=0.35)
    ax2.plot(lam, exc, color="#3f51b5", lw=2.4, label="Excitation (λ$_{max}$ = 488 nm)")
    ax2.plot(lam, emi, color=GREEN, lw=2.4, label='Emission (λ$_{max}$ = 519 nm)')
    ax2.annotate("", xy=(488, 1.08), xytext=(519, 1.08),
                 arrowprops=dict(arrowstyle="<->", color=RED, lw=2))
    ax2.text(503, 1.13, 'Stokes shift\nΔλ = 31 nm', ha="center", fontsize=9,
             color=RED, fontweight="bold")
    ax2.fill_between(lam, np.minimum(exc, emi), color=AMBER, alpha=0.5)
    ax2.text(560, 0.28, 'overlap\n→ band-pass filter\nto be chosen carefully', fontsize=8, color="#E65100")
    ax2.set_xlabel("λ (nm)"); ax2.set_ylabel('Normalized intensity')
    ax2.set_ylim(0, 1.28); ax2.legend(fontsize=8.5, loc="upper right")
    ax2.set_title('(b) Stokes shift (FITC / GFP example)', color=NAVY)
    ax2.grid(alpha=0.22, ls=":")
    fig.suptitle('Figure 7 — Foundations of spectrofluorimetry', fontsize=12,
                 fontweight="bold", color=NAVY)
    fig.tight_layout()
    return _save(fig, outdir, "fig07_jablonski",
                 'Jablonski diagram and Stokes shift.')


# =============================================================================
# FIG 8 — Common fluorophores: spectra and table
# =============================================================================
def fig08_fluorophores(outdir):
    fig, (ax, ax2) = plt.subplots(2, 1, figsize=(12, 6.4),
                                  gridspec_kw={"height_ratios": [1.25, 1]})
    lam = np.linspace(330, 700, 700)
    fl = [('DAPI (DNA, A–T)',    358, 461, PURPLE),
          ("SYBR Green I (dsDNA)", 497, 520, GREEN),
          ('FITC (proteins)',   495, 519, "#f9a825"),
          ("EGFP",               488, 507, "#00897b"),
          ('Ethidium bromide', 518, 605, RED)]
    for name, ex, em, c in fl:
        ax.plot(lam, np.exp(-0.5 * ((lam - ex) / 20) ** 2), color=c, lw=1.6, ls="--", alpha=0.75)
        ax.plot(lam, np.exp(-0.5 * ((lam - em) / 26) ** 2), color=c, lw=2.5, label=f"{name} : {ex}→{em} nm")
    ax.set_xlabel("λ (nm)"); ax.set_ylabel('Normalized intensity')
    ax.legend(fontsize=8, ncol=2, loc="upper right"); ax.grid(alpha=0.2, ls=":")
    ax.set_ylim(0, 1.35)
    ax.set_title('Excitation (---) and emission (—) spectra of common labels',
                 color=NAVY, fontsize=10.5)

    ax2.axis("off")
    head = ["Fluorophore", "λ$_{ex}$/λ$_{em}$ (nm)", "Stokes", "Φ$_F$", "Cible / usage"]
    rows = [["DAPI", "358 / 461", "103 nm", "0,58*", 'A–T rich DNA minor groove; fixed nuclei'],
            ["Hoechst 33342", "350 / 461", "111 nm", "0,42*", 'DNA, cell-permeant — live cells'],
            ["SYBR Green I", "497 / 520", "23 nm", "0,80*", "dsDNA, qPCR, gels (>25× EtBr)"],
            ['Ethidium bromide', "518 / 605", "87 nm", "0,15*", 'DNA intercalator — mutagenic (to be avoided)'],
            ["FITC", "495 / 519", "24 nm", "0,92", 'NH$_2$ labelling of IgG; photolabile'],
            ["Alexa Fluor 488", "495 / 519", "24 nm", "0,92", 'photostable alternative to FITC'],
            ["EGFP", "488 / 507", "19 nm", "0,60", 'fusion protein, live imaging'],
            ["mCherry", "587 / 610", "23 nm", "0,22", "second canal, colocalisation"],
            ["Tryptophane", "295 / 340", "45 nm", "0,13", 'intrinsic fluorescence, unfolding']]
    tb = ax2.table(cellText=rows, colLabels=head, cellLoc="left", loc="center",
                   colWidths=[0.17, 0.14, 0.09, 0.07, 0.53])
    tb.auto_set_font_size(False); tb.set_fontsize(8.1); tb.scale(1, 1.42)
    for (r, c), cell in tb.get_celld().items():
        cell.set_edgecolor("#B0BEC5")
        if r == 0:
            cell.set_facecolor(NAVY); cell.set_text_props(color="white", fontweight="bold")
        elif r % 2 == 0:
            cell.set_facecolor("#F5F9FC")
    ax2.text(0.5, -0.04, '* Φ$_F$ measured when bound to DNA; the fluorescence of intercalators is strongly enhanced upon binding.',
             transform=ax2.transAxes, ha="center", fontsize=7.8, color=GREY, style="italic")
    fig.suptitle('Figure 8 — Common fluorescent labels in biochemistry and genetics',
                 fontsize=12, fontweight="bold", color=NAVY)
    fig.tight_layout()
    return _save(fig, outdir, "fig08_fluorophores",
                 'Spectra and characteristics of common fluorophores (DAPI, SYBR, FITC, GFP, etc.).')


# =============================================================================
# FIG 9 — FRET
# =============================================================================
def fig09_fret(outdir):
    fig = plt.figure(figsize=(12.6, 5.6))
    gs = fig.add_gridspec(2, 2, width_ratios=[1.1, 1], height_ratios=[1, 1], hspace=0.45, wspace=0.25)

    # (a) schema
    ax = fig.add_subplot(gs[:, 0]); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    ax.set_title('(a) Principle of non-radiative energy transfer', color=NAVY, fontsize=10.5)
    # etat FRET
    ax.add_patch(Ellipse((2.6, 7.4), 2.4, 1.7, fc="#BBDEFB", ec=NAVY, lw=1.8))
    ax.text(2.6, 7.4, "DONNEUR\n(CFP)", ha="center", va="center", fontsize=8.6, fontweight="bold")
    ax.add_patch(Ellipse((6.4, 7.4), 2.4, 1.7, fc="#FFF59D", ec=AMBER, lw=1.8))
    ax.text(6.4, 7.4, "ACCEPTEUR\n(YFP)", ha="center", va="center", fontsize=8.6, fontweight="bold")
    _arrow(ax, (1.2, 9.2), (2.1, 8.2), color="#3f51b5", lw=2.2)
    ax.text(0.5, 9.4, "$h\\nu_{ex}$ 433 nm", fontsize=8, color="#3f51b5")
    ax.annotate("", xy=(5.2, 7.4), xytext=(3.8, 7.4),
                arrowprops=dict(arrowstyle="->", color=RED, lw=2.6,
                                connectionstyle="arc3,rad=0.4"))
    ax.text(4.5, 8.5, 'FRET\ndipole–dipole coupling', ha="center", fontsize=8.2,
            color=RED, fontweight="bold")
    _arrow(ax, (7.4, 6.6), (8.6, 5.7), color=AMBER, lw=2.2)
    ax.text(8.0, 5.2, "$h\\nu_{em}$ 527 nm", fontsize=8, color="#E65100")
    ax.annotate("", xy=(2.6, 6.2), xytext=(6.4, 6.2),
                arrowprops=dict(arrowstyle="<->", color=GREEN, lw=1.8))
    ax.text(4.5, 5.75, "r < 10 nm  (typiquement 2–8 nm)", ha="center", fontsize=8.6,
            color=GREEN, fontweight="bold")
    ax.plot([0.4, 9.6], [4.9, 4.9], color=GREY, lw=1, ls=":")
    # etat sans FRET
    ax.add_patch(Ellipse((2.2, 3.0), 2.2, 1.6, fc="#BBDEFB", ec=NAVY, lw=1.8))
    ax.text(2.2, 3.0, "DONNEUR", ha="center", va="center", fontsize=8.2, fontweight="bold")
    ax.add_patch(Ellipse((8.0, 3.0), 2.2, 1.6, fc="#FFF59D", ec=AMBER, lw=1.6, alpha=0.5))
    ax.text(8.0, 3.0, "ACCEPTEUR", ha="center", va="center", fontsize=8.2, color=GREY)
    _arrow(ax, (2.9, 3.9), (3.9, 4.6), color="#3f51b5", lw=2.0)
    ax.text(3.4, 4.65, 'donor emission 475 nm', fontsize=8, color="#3f51b5")
    ax.text(5.1, 1.9, 'r > 10 nm → no FRET', ha="center", fontsize=8.6, color=RED, fontweight="bold")
    ax.text(5.0, 0.75, "$E = \\dfrac{R_0^6}{R_0^6 + r^6} = 1 - \\dfrac{\\tau_{DA}}{\\tau_D}$",
            ha="center", fontsize=12.5, color=NAVY)
    ax.text(5.0, 0.1, "$R_0^6 \\propto \\kappa^2\\,n^{-4}\\,\\Phi_D\\,J(\\lambda)$",
            ha="center", fontsize=10, color=GREY)

    # (b) E vs r
    ax2 = fig.add_subplot(gs[0, 1])
    r = np.linspace(1, 12, 400)
    for R0, c in [(4.0, BLUE), (5.4, NAVY), (7.0, PURPLE)]:
        E = R0 ** 6 / (R0 ** 6 + r ** 6)
        ax2.plot(r, E, lw=2.3, color=c, label=f"$R_0$ = {R0} nm")
        ax2.plot([R0], [0.5], "o", color=c, ms=6)
    ax2.axhline(0.5, color=GREY, ls=":", lw=1)
    ax2.set_xlabel("Distance donneur-accepteur $r$ (nm)")
    ax2.set_ylabel('Efficiency $E$')
    ax2.legend(fontsize=8); ax2.grid(alpha=0.25, ls=":")
    ax2.set_title('(b) $r^{-6}$ dependence: the "nanometre ruler"', color=NAVY, fontsize=10)

    # (c) applications
    ax3 = fig.add_subplot(gs[1, 1]); ax3.axis("off")
    head = ["Couple FRET", "$R_0$ (nm)", "Application type"]
    rows = [["CFP → YFP", "4,9–5,2", 'Ca$^{2+}$ biosensors (cameleon), kinases'],
            ["EGFP → mCherry", "5,1", 'protein–protein interactions in cellulo'],
            ["FAM → TAMRA/BHQ", "5,0–6,0", 'TaqMan probes, molecular beacons (qPCR)'],
            ["Cy3 → Cy5", "5,4", "smFRET, dynamique conformationnelle"],
            ["Tb$^{3+}$ → d2 (TR-FRET)", "6,0–9,0", "HTS pharmacologique, HTRF®"]]
    tb = ax3.table(cellText=rows, colLabels=head, cellLoc="left", loc="center",
                   colWidths=[0.30, 0.16, 0.54])
    tb.auto_set_font_size(False); tb.set_fontsize(7.8); tb.scale(1, 1.45)
    for (rr, cc), cell in tb.get_celld().items():
        cell.set_edgecolor("#B0BEC5")
        if rr == 0:
            cell.set_facecolor(NAVY); cell.set_text_props(color="white", fontweight="bold")
        elif rr % 2 == 0:
            cell.set_facecolor("#F5F9FC")
    ax3.set_title('(c) Common pairs and applications', color=NAVY, fontsize=10)
    fig.suptitle('Figure 9 — FRET: Förster theory and applications to protein–protein interactions',
                 fontsize=12, fontweight="bold", color=NAVY)
    return _save(fig, outdir, "fig09_fret",
                 'FRET: principle, r⁻⁶ law and common donor/acceptor pairs.')


# =============================================================================
# FIG 10 — Circular dichroism
# =============================================================================
def fig10_cd(outdir):
    fig, axes = plt.subplots(1, 3, figsize=(13.2, 4.4))
    lam = np.linspace(190, 250, 500)

    def g(mu, s, a): return a * np.exp(-0.5 * ((lam - mu) / s) ** 2)

    helix = g(191, 5.5, 62000) + g(208, 5.5, -33000) + g(222, 7.0, -33000)
    sheet = g(195, 6.0, 32000) + g(217, 8.5, -18000)
    coil  = g(197, 5.0, -38000) + g(220, 9.0, 3000)

    ax = axes[0]
    ax.plot(lam, helix, color=RED, lw=2.6, label='α-helix (poly-L-Lys pH 11)')
    ax.plot(lam, sheet, color=BLUE, lw=2.6, label="Feuillet β")
    ax.plot(lam, coil, color=GREY, lw=2.2, ls="--", label="Pelote statistique")
    ax.axhline(0, color="black", lw=0.9)
    for x0, t, c in [(208, "208", RED), (222, "222", RED), (217, "217–218", BLUE), (197, "197", GREY)]:
        ax.axvline(x0, color=c, lw=0.8, ls=":", alpha=0.7)
    ax.annotate("208 nm", xy=(208, -30000), xytext=(203, -46000), fontsize=8.4, color=RED,
                arrowprops=dict(arrowstyle="->", color=RED))
    ax.annotate("222 nm", xy=(222, -31000), xytext=(228, -44000), fontsize=8.4, color=RED,
                arrowprops=dict(arrowstyle="->", color=RED))
    ax.annotate("218 nm", xy=(217, -17000), xytext=(228, -22000), fontsize=8.4, color=BLUE,
                arrowprops=dict(arrowstyle="->", color=BLUE))
    ax.set_xlabel("λ (nm)")
    ax.set_ylabel("$[\\theta]$ (deg·cm$^2$·dmol$^{-1}$)")
    ax.legend(fontsize=8, loc="lower right"); ax.grid(alpha=0.22, ls=":")
    ax.set_title('(a) Far-UV CD signatures', color=NAVY, fontsize=10.5)

    # (b) denaturation thermique
    ax2 = axes[1]
    T = np.linspace(20, 95, 300)
    for Tm, c, lab in [(52, BLUE, "Mutant (Tm = 52 °C)"), (68, RED, "Sauvage (Tm = 68 °C)")]:
        dH = 420.0
        f = 1 / (1 + np.exp(dH / 0.008314 * (1 / (T + 273.15) - 1 / (Tm + 273.15))))
        sig = -33000 + f * 30000
        ax2.plot(T, sig, lw=2.6, color=c, label=lab)
        ax2.plot([Tm], [-33000 + 0.5 * 30000], "o", ms=8, color=c)
        ax2.axvline(Tm, color=c, ls=":", lw=1)
    ax2.set_xlabel('Temperature (°C)'); ax2.set_ylabel("$[\\theta]_{222}$ (deg·cm$^2$·dmol$^{-1}$)")
    ax2.legend(fontsize=8.5, loc="lower right"); ax2.grid(alpha=0.22, ls=":")
    ax2.set_title('(b) Melting curve followed at 222 nm', color=NAVY, fontsize=10.5)
    ax2.text(0.03, 0.95, '$f_U = 0.5$ at $T = T_m$\n$\\Delta G^{\\circ} = -RT\\ln K$',
             transform=ax2.transAxes, va="top", fontsize=8.6,
             bbox=dict(fc=LGREEN, ec=GREEN))

    # (c) parametres experimentaux
    ax3 = axes[2]; ax3.axis("off")
    head = ['Parameter', 'Far UV\n(190–250 nm)', 'Near UV\n(250–320 nm)']
    rows = [["Information", "structure II$^{aire}$", "environnement\nTrp/Tyr/Phe, S-S"],
            ['[Protein]', "0,1–0,5 mg/mL", "0,5–2 mg/mL"],
            ["Trajet $\\ell$", "0,1–1 mm", "5–10 mm"],
            ["Tampon", '10 mM phosphate\n(no Cl$^-$, no Tris)', "phosphate/Tris"],
            ["Balayage", "1 nm, 20–50 nm/min", "1 nm, 50 nm/min"],
            ["Accumulations", "3–5 spectres", "3 spectres"],
            ["HT (PMT)", "< 600 V", "< 600 V"]]
    tb = ax3.table(cellText=rows, colLabels=head, cellLoc="left", loc="center",
                   colWidths=[0.30, 0.36, 0.34])
    tb.auto_set_font_size(False); tb.set_fontsize(7.6); tb.scale(1, 1.7)
    for (r, c), cell in tb.get_celld().items():
        cell.set_edgecolor("#B0BEC5")
        if r == 0:
            cell.set_facecolor(NAVY); cell.set_text_props(color="white", fontweight="bold")
        elif r % 2 == 0:
            cell.set_facecolor("#F5F9FC")
    ax3.set_title('(c) Operating conditions', color=NAVY, fontsize=10.5)
    fig.suptitle('Figure 10 — Circular dichroism: structural signatures and thermal stability',
                 fontsize=12, fontweight="bold", color=NAVY)
    fig.tight_layout()
    return _save(fig, outdir, "fig10_cd",
                 'Circular dichroism: α/β signatures, melting curve and operating conditions.')


# =============================================================================
# FIG 11 — SPR: principle and sensorgram
# =============================================================================
def fig11_spr(outdir):
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12.6, 4.8),
                                  gridspec_kw={"width_ratios": [1, 1.25]})
    # (a) montage Kretschmann
    ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    ax.add_patch(plt.Polygon([[1.2, 3.0], [8.8, 3.0], [5.0, 8.4]], fc="#E1F5FE", ec=NAVY, lw=2))
    ax.text(5.0, 5.0, 'PRISM\n(glass, high $n$)', ha="center", fontsize=8.6, color=NAVY)
    ax.add_patch(Rectangle((1.2, 2.72), 7.6, 0.3, fc="#FFD54F", ec="#F57F17", lw=1.2))
    ax.text(9.0, 2.85, '50 nm Au', fontsize=7.8, color="#F57F17", va="center")
    ax.add_patch(Rectangle((1.2, 1.9), 7.6, 0.8, fc="#F1F8E9", ec=GREEN, lw=1.4))
    ax.text(5.0, 2.3, 'Immobilized ligand (carboxymethylated dextran)', ha="center", fontsize=7.8, color=GREEN)
    ax.add_patch(Rectangle((1.2, 0.9), 7.6, 1.0, fc="#E3F2FD", ec=BLUE, lw=1.2))
    ax.text(5.0, 1.4, "Flux d'analyte  →  →  →", ha="center", fontsize=8.2, color=BLUE)
    _arrow(ax, (1.6, 7.6), (4.2, 3.1), color=RED, lw=2.2)
    _arrow(ax, (5.8, 3.1), (8.4, 7.6), color=RED, lw=2.2)
    ax.text(1.0, 8.0, 'p-polarized\nlight', fontsize=8, color=RED)
    ax.text(8.0, 8.0, 'CCD\ndetector', fontsize=8, color=RED)
    ax.plot([1.2, 8.8], [3.0, 3.0], color="#F57F17", lw=1)
    for xx in np.linspace(2.4, 7.6, 9):
        ax.plot([xx], [3.05], marker="o", ms=3, color="#F57F17")
    ax.text(5.0, 9.4, 'Evanescent wave ~200 nm  →  θ$_{SPR}$ sensitive to local $\\Delta n$',
            ha="center", fontsize=8.4, color=NAVY, fontweight="bold")
    ax.set_title('(a) Kretschmann configuration', color=NAVY, fontsize=10.5)
    ax.text(5.0, 0.2, '1 RU ≈ 1 pg·mm$^{-2}$ of bound material', ha="center",
            fontsize=9, color=GREY, style="italic")

    # (b) sensorgramme multi-cycle
    t = np.linspace(0, 600, 1200)
    ax2.axvspan(60, 240, color=LBLUE, alpha=0.6)
    ax2.axvspan(240, 480, color=LGREEN, alpha=0.5)
    ax2.axvspan(480, 540, color=LRED, alpha=0.5)
    kon, koff, Rmax = 2.5e5, 5.0e-3, 220.0
    for C, c in zip([1e-8, 3e-8, 1e-7, 3e-7], ["#90CAF9", "#42A5F5", "#1E88E5", NAVY]):
        R = np.zeros_like(t)
        ka = kon * C + koff
        Req = Rmax * kon * C / ka
        asso = t[(t >= 60) & (t <= 240)]
        R[(t >= 60) & (t <= 240)] = Req * (1 - np.exp(-ka * (asso - 60)))
        Rend = Req * (1 - np.exp(-ka * 180))
        diss = t[(t > 240) & (t <= 480)]
        R[(t > 240) & (t <= 480)] = Rend * np.exp(-koff * (diss - 240))
        Rd = Rend * np.exp(-koff * 240)
        R[t > 480] = Rd * np.exp(-0.25 * (t[t > 480] - 480))
        ax2.plot(t, R, lw=2.2, color=c, label=f"{C*1e9:.0f} nM")
    ax2.text(150, 235, "ASSOCIATION\n$R(t)=R_{eq}(1-e^{-(k_{on}C+k_{off})t})$",
             ha="center", fontsize=8.2, color=NAVY)
    ax2.text(360, 235, "DISSOCIATION\n$R(t)=R_0e^{-k_{off}t}$", ha="center", fontsize=8.2, color=GREEN)
    ax2.text(515, 150, 'REGENERATION\nglycine pH 2.0', ha="center", fontsize=7.8, color=RED)
    ax2.set_xlabel("Temps (s)"); ax2.set_ylabel('Response (RU)')
    ax2.set_ylim(-10, 275)
    ax2.legend(title="[Analyte]", fontsize=8, title_fontsize=8, loc="center left")
    ax2.grid(alpha=0.22, ls=":")
    ax2.set_title('(b) Sensorgram: kinetic titration', color=NAVY, fontsize=10.5)
    ax2.text(0.99, 0.03,
             f"$k_{{on}}$ = 2,5×10$^5$ M$^{{-1}}$s$^{{-1}}$\n$k_{{off}}$ = 5,0×10$^{{-3}}$ s$^{{-1}}$\n"
             f"$K_D=k_{{off}}/k_{{on}}$ = 20 nM\n$t_{{1/2}}$ = ln2/$k_{{off}}$ = 139 s",
             transform=ax2.transAxes, ha="right", va="bottom", fontsize=8.2,
             bbox=dict(fc=LAMBER, ec=AMBER))
    fig.suptitle('Figure 11 — Surface plasmon resonance (SPR): setup and kinetic analysis',
                 fontsize=12, fontweight="bold", color=NAVY)
    fig.tight_layout()
    return _save(fig, outdir, "fig11_spr",
                 'SPR: Kretschmann configuration and kon/koff/KD sensorgram.')


# =============================================================================
# FIG 12 — Decision tree: analyte -> technique
# =============================================================================
def fig12_arbre(outdir):
    fig, ax = plt.subplots(figsize=(13.6, 7.6))
    ax.axis("off"); ax.set_xlim(0, 16); ax.set_ylim(0, 10.5)
    _box(ax, 5.8, 9.35, 4.4, 0.8, 'WHAT IS THE NATURE OF THE ANALYTE?', "#FFFFFF", ec=NAVY, fs=10)

    branches = [
        (0.4, 'NUCLEIC ACID', LBLUE,
         [('Amount > 1 µg/mL\npurity to be checked', 'UV A$_{260}$\n+ 260/280 and 260/230 ratios'),
          ('Traces (< 10 ng/mL)\nor DNA in a mixture', 'Fluorimetry\nQubit™ / PicoGreen / SYBR'),
          ('Amplification kinetics', 'qPCR (SYBR or\nTaqMan FRET probes)')]),
        (4.3, 'PROTEIN — AMOUNT', LGREEN,
         [('Pure solution,\nsample recoverable', 'A$_{280}$ (ε calculated\nby Edelhoch/ProtParam)'),
          ('Detergents present\n(SDS, Triton, urea)', "BCA"),
          ('Fast, reducing agents\npresent (DTT, β-ME)', "Bradford")]),
        (8.2, 'PROTEIN — STRUCTURE', LAMBER,
         [("Secondary structure\ncontent, Tm, folding", 'Circular dichroism\n(far UV)'),
          ('Environment of\naromatics, S–S bridges', 'Near-UV CD +\nTrp fluorescence'),
          ('Conformational change\nin real time', 'Intramolecular FRET\nor Trp fluorescence')]),
        (12.1, 'MOLECULAR INTERACTION', "#F3E5F5",
         [('Affinity + kinetics\nkon, koff, KD, label-free', "SPR (Biacore™)\nor BLI"),
          ('Proximity < 10 nm\nin cellulo, in real time', "FRET / BRET\nHTRF® in HTS"),
          ('Full thermodynamics\n(ΔH, ΔS, n)', 'ITC (non-spectral\ncomplement)')]),
    ]
    for x0, title, col, leaves in branches:
        _box(ax, x0, 7.6, 3.5, 0.9, title, col, fs=9)
        _arrow(ax, (8.0, 9.35), (x0 + 1.75, 8.55), color=NAVY, lw=1.4)
        for i, (q, rep) in enumerate(leaves):
            y = 6.1 - i * 2.05
            _box(ax, x0, y + 0.75, 3.5, 0.95, q, "#FFFFFF", ec=GREY, fs=7.6)
            _box(ax, x0 + 0.25, y - 0.35, 3.0, 0.95, rep, col, fs=8, ec=NAVY)
            _arrow(ax, (x0 + 1.75, y + 0.75), (x0 + 1.75, y + 0.62), color=GREY, lw=1.2)
        _arrow(ax, (x0 + 1.75, 7.6), (x0 + 1.75, 6.9), color=NAVY, lw=1.4)

    _box(ax, 0.3, 0.10, 15.4, 1.05,
         'CROSS-CUTTING RULES:  blank matched to the matrix • 0.2 < A < 0.8 (dilute if needed) • quartz cuvette if λ < 340 nm\ncalibration range bracketing the unknown • independent triplicates • turbidity check at A$_{320}$',
         LGREEN, ec=GREEN, fs=8.6)
    ax.set_title('Figure 12 — Decision tree: from analytical problem to spectral technique',
                 fontsize=12.5, fontweight="bold", color=NAVY)
    return _save(fig, outdir, "fig12_arbre",
                 'Decision tree: analyte → appropriate spectral technique.')


# =============================================================================
# FIG 13 — Comparative synthesis of techniques (radar + table)
# =============================================================================
def fig13_synthese(outdir):
    fig = plt.figure(figsize=(13, 5.6))
    gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.5], wspace=0.22)

    ax = fig.add_subplot(gs[0, 0], polar=True)
    crit = ['Sensitivity', 'Speed', 'Low\ncost', "Info.\nstructurale", 'Simplicity', 'Throughput']
    N = len(crit)
    ang = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist(); ang += ang[:1]
    data = {"UV-Vis":       [2, 5, 5, 1, 5, 4],
            "Fluorescence": [5, 5, 4, 2, 4, 5],
            "CD":           [2, 3, 2, 5, 2, 1],
            "SPR":          [4, 2, 1, 4, 2, 2]}
    cols = {"UV-Vis": NAVY, "Fluorescence": GREEN, "CD": PURPLE, "SPR": RED}
    for k, v in data.items():
        vv = v + v[:1]
        ax.plot(ang, vv, lw=2.1, color=cols[k], label=k)
        ax.fill(ang, vv, color=cols[k], alpha=0.12)
    ax.set_xticks(ang[:-1]); ax.set_xticklabels(crit, fontsize=8.4)
    ax.set_yticks([1, 2, 3, 4, 5]); ax.set_yticklabels(["1", "2", "3", "4", "5"], fontsize=7)
    ax.set_ylim(0, 5.4)
    ax.legend(loc="upper right", bbox_to_anchor=(1.25, 1.14), fontsize=8)
    ax.set_title("(a) Profil comparatif (score 1–5)", color=NAVY, fontsize=10.5, pad=18)

    ax2 = fig.add_subplot(gs[0, 1]); ax2.axis("off")
    head = ["Technique", 'Quantity measured', "LOD typique", "Limite principale"]
    rows = [["UV-Vis (A$_{260}$/A$_{280}$)", "absorbance", '1–2 µg/mL DNA', 'poorly specific, interferences'],
            ["Bradford / BCA / Lowry", 'coloured absorbance', "1–20 µg/mL", 'protein-to-protein variability'],
            ['Fluorimetry', 'emission intensity', "0,1–1 ng/mL", "photoblanchiment, quenching"],
            ["FRET", 'transfer efficiency', "distances 2–10 nm", 'κ² orientation, demanding controls'],
            ["CD", "Δ(A$_L$–A$_R$)", "0,05–0,5 mg/mL", 'absorbing buffers, not atomic'],
            ["SPR", "Δθ (RU)", "pM–nM (KD)", 'immobilization, non-specific binding'],
            ["Nanodrop (1 µL)", "absorbance, $\\ell$ = 0,2/1 mm", '2 ng/µL DNA', 'surface tension, no tracked blank']]
    tb = ax2.table(cellText=rows, colLabels=head, cellLoc="left", loc="center",
                   colWidths=[0.26, 0.24, 0.20, 0.30])
    tb.auto_set_font_size(False); tb.set_fontsize(8.0); tb.scale(1, 1.85)
    for (r, c), cell in tb.get_celld().items():
        cell.set_edgecolor("#B0BEC5")
        if r == 0:
            cell.set_facecolor(NAVY); cell.set_text_props(color="white", fontweight="bold")
        elif r % 2 == 0:
            cell.set_facecolor("#F5F9FC")
    ax2.set_title('(b) Operational summary table', color=NAVY, fontsize=10.5)
    fig.suptitle('Figure 13 — Critical synthesis of molecular spectral methods',
                 fontsize=12, fontweight="bold", color=NAVY)
    return _save(fig, outdir, "fig13_synthese",
                 'Critical comparative synthesis of the spectral methods.')


# =============================================================================
BUILDERS = [fig01_spectre_em, fig02_architecture, fig03_beer_lambert, fig04_etalonnage,
            fig05_adn, fig06_proteines, fig07_jablonski, fig08_fluorophores, fig09_fret,
            fig10_cd, fig11_spr, fig12_arbre, fig13_synthese]


def build_all(outdir: str) -> dict[str, str]:
    os.makedirs(outdir, exist_ok=True)
    print('[Module 3] Generating ')
    for f in BUILDERS:
        f(outdir)
    print('[Module 3] Finished: ')
    return FIGS


if __name__ == "__main__":
    p = argparse.ArgumentParser(description='Module 3 figures — Molecular spectrophotometry')
    here = os.path.dirname(os.path.abspath(__file__))
    p.add_argument("--outdir", default=os.path.join(here, "..", "figures"))
    a = p.parse_args()
    build_all(os.path.abspath(a.outdir))
