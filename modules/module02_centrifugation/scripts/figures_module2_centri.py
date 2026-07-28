#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODULE 2 — TECHNIQUES DE CENTRIFUGATION
Génération des 12 figures scientifiques
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle
import numpy as np
from pathlib import Path

BLEU = "#1a3d6d"
ROUGE = "#a02c2c"
OUT = Path(__file__).parent.parent / "figures"
OUT.mkdir(exist_ok=True, parents=True)

plt.rcParams.update({"font.family": "DejaVu Sans", "figure.dpi": 300, "savefig.dpi": 300})

def save(fig, name):
    fig.savefig(OUT / f"{name}.png", dpi=300)
    fig.savefig(OUT / f"{name}.svg")
    plt.close(fig)
    print(f"✓ {name}")

def fig01():
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_xlim(0, 10); ax.set_ylim(0, 7); ax.axis("off")
    ax.set_title("Sédimentation naturelle vs accélérée", fontsize=14, fontweight="bold", color=BLEU)
    ax.text(2.5, 6.5, "Sédimentation naturelle (1 g)", ha="center", fontsize=11, fontweight="bold")
    for i, (x, y) in enumerate([(1.5, 5), (2, 4), (2.5, 3), (3, 2)]):
        ax.add_patch(Circle((x, y), 0.25, color=BLEU, alpha=0.6))
    ax.annotate("", xy=(2.5, 1.5), xytext=(2.5, 5.5), arrowprops=dict(arrowstyle="->", color=ROUGE, lw=2))
    ax.text(7.5, 6.5, "Sédimentation accélérée (10 000 g)", ha="center", fontsize=11, fontweight="bold")
    for i, (x, y) in enumerate([(6.5, 5), (7, 4), (7.5, 3), (8, 2)]):
        ax.add_patch(Circle((x, y), 0.25, color=ROUGE, alpha=0.6))
    ax.annotate("", xy=(7.5, 1.5), xytext=(7.5, 5.5), arrowprops=dict(arrowstyle="->", color=BLEU, lw=3))
    save(fig, "fig01_principe_sedimentation")

def fig02():
    fig, ax = plt.subplots(figsize=(10, 7))
    rpm = np.linspace(1000, 20000, 200)
    for r in [4, 6, 8, 10]:
        ax.plot(rpm, 1.118e-5 * r * rpm**2, label=f"r = {r} cm", lw=2)
    ax.set_xlabel("Vitesse (rpm)"); ax.set_ylabel("RCF (× g)")
    ax.set_title("RCF = f(rpm) pour différents rayons", fontsize=13, color=BLEU)
    ax.legend(); ax.set_xlim(0, 21000); ax.set_ylim(0, 450000)
    save(fig, "fig02_rcf_rpm")

def fig03():
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.set_xlim(0, 12); ax.set_ylim(0, 9); ax.axis("off")
    ax.set_title("Types de centrifugeuses", fontsize=14, fontweight="bold", color=BLEU)
    types = [(1.5, 7, "Microcentrifugeuse\n14–16 krpm", BLEU), (4, 7, "Paillasse réfrigérée\n6–8 krpm", "#1565c0"),
             (6.5, 7, "Haute vitesse\n20–25 krpm", "#0d47a1"), (9, 7, "Ultracentrifugeuse\n80–100 krpm", ROUGE)]
    for x, y, txt, color in types:
        ax.add_patch(FancyBboxPatch((x-1.3, y-1.2), 2.6, 2.4, boxstyle="round,pad=0.05", facecolor=color, alpha=0.15))
        ax.text(x, y, txt, ha="center", va="center", fontsize=8, fontweight="bold")
    save(fig, "fig03_types_centrifugeuses")

def fig04():
    fig, axes = plt.subplots(1, 3, figsize=(14, 5))
    for ax, title, col in zip(axes, ["Rotor à angle fixe", "Rotor balancé", "Rotor vertical"], [BLEU, ROUGE, "#2e7d32"]):
        ax.set_xlim(-3, 3); ax.set_ylim(-3, 3); ax.set_aspect("equal"); ax.axis("off")
        ax.set_title(title, fontsize=11, color=col, fontweight="bold")
    save(fig, "fig04_rotors")

def fig05():
    fig, ax = plt.subplots(figsize=(10, 6))
    d = np.linspace(0.5, 5, 100)
    ax.plot(d, d**2 * 100, lw=2.5, color=BLEU)
    ax.set_xlabel("Diamètre (µm)"); ax.set_ylabel("Vitesse relative")
    ax.set_title("Loi de Stokes : v ∝ d²", fontsize=13, color=BLEU)
    save(fig, "fig05_stokes")

def fig06():
    fig, ax = plt.subplots(figsize=(11, 7))
    milieux = ["Saccharose", "CsCl", "Ficoll", "Percoll", "Iodixanol"]
    x = np.arange(len(milieux))
    ax.bar(x - 0.2, [1.00]*5, 0.4, label="Min", color="#90caf9")
    ax.bar(x + 0.2, [1.30, 1.90, 1.15, 1.13, 1.32], 0.4, label="Max", color=BLEU)
    ax.set_xticks(x); ax.set_xticklabels(milieux, rotation=15)
    ax.set_ylabel("Densité (g·cm⁻³)"); ax.set_title("Plage de densité des milieux de gradient", fontsize=13, color=BLEU)
    ax.legend(); ax.set_ylim(0.9, 2.0)
    save(fig, "fig06_gradients")

def fig07():
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.set_xlim(0, 10); ax.set_ylim(0, 7); ax.axis("off")
    ax.set_title("Zonale (rate-zonal) vs Isopycnique", fontsize=14, fontweight="bold", color=BLEU)
    ax.text(2.5, 6.3, "ZONALE (cinétique)", ha="center", fontsize=11, fontweight="bold", color=ROUGE)
    ax.text(2.5, 5.8, "Temps critique — on arrête avant l'équilibre", ha="center", fontsize=9)
    ax.text(7.5, 6.3, "ISOPYCNIQUE (thermodynamique)", ha="center", fontsize=11, fontweight="bold", color=BLEU)
    ax.text(7.5, 5.8, "À l'équilibre — le temps n'importe plus", ha="center", fontsize=9)
    save(fig, "fig07_zonale_vs_isopycnique")

def fig08():
    fig, ax = plt.subplots(figsize=(11, 7))
    ax.set_xlim(0, 10); ax.set_ylim(0, 8); ax.axis("off")
    ax.set_title("Fractionnement subcellulaire en cascade", fontsize=14, fontweight="bold", color=BLEU)
    steps = [(2, 6, "600 g / 10 min", "Noyaux + débris", BLEU), (5, 6, "10 000 g / 20 min", "Mitochondries", "#1565c0"),
             (8, 6, "100 000 g / 60 min", "Microsomes", ROUGE)]
    for x, y, txt1, txt2, col in steps:
        ax.add_patch(FancyBboxPatch((x-1.3, y-1.5), 2.6, 3, boxstyle="round,pad=0.1", facecolor=col, alpha=0.15, edgecolor=col, lw=2))
        ax.text(x, y+0.8, txt1, ha="center", fontsize=9, fontweight="bold"); ax.text(x, y-0.3, txt2, ha="center", fontsize=8)
    ax.text(5, 1.5, "600 g → 10 000 g → 100 000 g (protocole de référence)", ha="center", fontsize=10, style="italic", color=ROUGE)
    save(fig, "fig08_fractionnement")

def fig09():
    fig, ax = plt.subplots(figsize=(10, 6))
    compartiments = ["Cytosol (LDH)", "Mitochondries (SDH)", "Lysosomes", "Peroxysomes", "RE"]
    enrich = [0.8, 6.4, 4.2, 3.8, 5.1]
    colors = [BLEU, ROUGE, "#2e7d32", "#ff9800", "#9c27b0"]
    bars = ax.bar(compartiments, enrich, color=colors, edgecolor="black")
    ax.set_ylabel("Enrichissement (fold)"); ax.set_title("Enrichissement par compartiment", fontsize=13, color=BLEU)
    ax.axhline(1, color="gray", linestyle="--")
    for bar, e in zip(bars, enrich):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2, f"{e:.1f}×", ha="center", fontsize=9, fontweight="bold")
    save(fig, "fig09_marqueurs_enzymatiques")

def fig10():
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_xlim(0, 10); ax.set_ylim(0, 7); ax.axis("off")
    ax.set_title("Expérience de Meselson & Stahl (1958)", fontsize=14, fontweight="bold", color=BLEU)
    for x, label, color in [(2, "Génération 0 (¹⁵N)", "#1565c0"), (5, "Génération 1 (hybride)", "#ffeb3b"), (8, "Génération 2", "#4caf50")]:
        ax.add_patch(FancyBboxPatch((x-0.8, 1.5), 1.6, 4, boxstyle="round,pad=0.05", facecolor=color, alpha=0.3, edgecolor="black"))
        ax.text(x, 6.2, label, ha="center", fontsize=9, fontweight="bold")
    ax.text(5, 0.8, "Preuve de la réplication semi-conservative de l'ADN", ha="center", fontsize=10, style="italic", color=ROUGE)
    save(fig, "fig10_meselson_stahl")

def fig11():
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.set_xlim(0, 12); ax.set_ylim(0, 9); ax.axis("off")
    ax.set_title("Arbre décisionnel — Centrifugation", fontsize=14, fontweight="bold", color=BLEU)
    boxes = [(2, 7.5, "Nature de l'échantillon"), (6, 7.5, "Objectif"), (10, 7.5, "Technique"),
             (3, 4.5, "Rotor"), (9, 4.5, "Gradient"), (6, 1.5, "Conditions finales")]
    for x, y, txt in boxes:
        ax.add_patch(FancyBboxPatch((x-1.8, y-0.9), 3.6, 1.8, boxstyle="round,pad=0.1", facecolor=BLEU, alpha=0.15, edgecolor=BLEU, lw=2))
        ax.text(x, y, txt, ha="center", va="center", fontsize=8, fontweight="bold")
    save(fig, "fig11_arbre_decisionnel")

def fig12():
    fig, ax = plt.subplots(figsize=(11, 7))
    ax.set_xlim(0, 11); ax.set_ylim(0, 8); ax.axis("off")
    ax.set_title("Synthèse — Sécurité en centrifugation", fontsize=14, fontweight="bold", color=BLEU)
    points = [(2, 6.5, "Équilibrage ±0,1 g", BLEU), (5.5, 6.5, "Vitesse max + dérating", ROUGE),
              (9, 6.5, "Vide", "#2e7d32"), (2, 3.5, "Énergie cinétique", "#ff9800"),
              (5.5, 3.5, "Tubes ≥ 80 %", "#9c27b0"), (9, 3.5, "Registre rotor", "#607d8b")]
    for x, y, txt, col in points:
        ax.add_patch(FancyBboxPatch((x-1.5, y-1), 3, 2, boxstyle="round,pad=0.1", facecolor=col, alpha=0.2, edgecolor=col, lw=2))
        ax.text(x, y, txt, ha="center", va="center", fontsize=9, fontweight="bold")
    save(fig, "fig12_synthese_securite")

if __name__ == "__main__":
    print("Génération des 12 figures du Module 2 Centrifugation...")
    fig01(); fig02(); fig03(); fig04(); fig05(); fig06(); fig07(); fig08(); fig09(); fig10(); fig11(); fig12()
    print("\n✅ 12 figures générées")