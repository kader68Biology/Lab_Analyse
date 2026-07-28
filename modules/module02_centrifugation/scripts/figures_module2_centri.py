#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 2 — TECHNIQUES DE CENTRIFUGATION
 Script 1/5 : GÉNÉRATION DES 12 FIGURES SCIENTIFIQUES
 300 dpi PNG + SVG — charte #1a3d6d
=============================================================================
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch
import numpy as np
from pathlib import Path

# Charte graphique
BLEU = "#1a3d6d"
ROUGE = "#a02c2c"
VERT = "#2e7d32"
GRIS = "#f5f5f5"

OUT = Path(__file__).parent.parent / "figures"
OUT.mkdir(exist_ok=True, parents=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 12,
    "axes.labelsize": 10,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "axes.grid": True,
    "grid.alpha": 0.3,
})

def save(fig, name):
    fig.savefig(OUT / f"{name}.png", dpi=300)
    fig.savefig(OUT / f"{name}.svg")
    plt.close(fig)
    print(f"✓ {name}")

# ---------------------------------------------------------------- fig01
def fig01():
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.axis("off")
    ax.set_title("Sédimentation naturelle vs accélérée", fontsize=14, fontweight="bold", color=BLEU)

    # Naturelle
    ax.text(2.5, 6.5, "Sédimentation naturelle (1 g)", ha="center", fontsize=11, fontweight="bold")
    for i, (x, y) in enumerate([(1.5, 5), (2, 4), (2.5, 3), (3, 2)]):
        circle = Circle((x, y), 0.25, color=BLEU, alpha=0.6)
        ax.add_patch(circle)
    ax.annotate("", xy=(2.5, 1.5), xytext=(2.5, 5.5),
                arrowprops=dict(arrowstyle="->", color=ROUGE, lw=2))
    ax.text(2.5, 1.2, "v ≈ 1–10 µm·min⁻¹", ha="center", fontsize=9)

    # Accélérée
    ax.text(7.5, 6.5, "Sédimentation accélérée (10 000 g)", ha="center", fontsize=11, fontweight="bold")
    for i, (x, y) in enumerate([(6.5, 5), (7, 4), (7.5, 3), (8, 2)]):
        circle = Circle((x, y), 0.25, color=ROUGE, alpha=0.6)
        ax.add_patch(circle)
    ax.annotate("", xy=(7.5, 1.5), xytext=(7.5, 5.5),
                arrowprops=dict(arrowstyle="->", color=BLEU, lw=3))
    ax.text(7.5, 1.2, "v ≈ 1–10 mm·min⁻¹", ha="center", fontsize=9)

    ax.text(5, 0.5, "Facteur d'accélération : 10 000× → temps divisé par 10 000", ha="center",
            fontsize=10, style="italic", color=ROUGE)
    save(fig, "fig01_principe_sedimentation")

# ---------------------------------------------------------------- fig02
def fig02():
    fig, ax = plt.subplots(figsize=(10, 7))
    rpm = np.linspace(1000, 20000, 200)
    r_values = [4, 6, 8, 10]
    for r in r_values:
        rcf = 1.118e-5 * r * rpm**2
        ax.plot(rpm, rcf, label=f"r = {r} cm", lw=2)
    ax.set_xlabel("Vitesse (rpm)")
    ax.set_ylabel("RCF (× g)")
    ax.set_title("RCF = f(rpm) pour différents rayons (r_min / r_moy / r_max)", fontsize=13, color=BLEU)
    ax.legend(title="Rayon", loc="upper left")
    ax.set_xlim(0, 21000)
    ax.set_ylim(0, 450000)
    ax.axhline(100000, color=ROUGE, linestyle="--", alpha=0.7, label="Seuil ultracentrifugation")
    ax.text(15000, 105000, "Ultracentrifugation", color=ROUGE, fontsize=9)
    save(fig, "fig02_rcf_rpm")

# ---------------------------------------------------------------- fig03
def fig03():
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 9)
    ax.axis("off")
    ax.set_title("Types de centrifugeuses", fontsize=14, fontweight="bold", color=BLEU)

    types = [
        (1.5, 7, "Microcentrifugeuse\n14–16 krpm\n16–20 kg", BLEU),
        (4, 7, "Paillasse réfrigérée\n6–8 krpm\n5–8 kg", "#1565c0"),
        (6.5, 7, "Haute vitesse\n20–25 krpm\n50–60 kg", "#0d47a1"),
        (9, 7, "Ultracentrifugeuse\n80–100 krpm\n>500 kg", ROUGE),
        (1.5, 3.5, "Flux continu\n10–20 krpm", VERT),
        (4, 3.5, "Cytocentrifugeuse\n1–2 krpm", "#4caf50"),
        (6.5, 3.5, "Préparative\n80–100 krpm", "#b71c1c"),
        (9, 3.5, "Analytique (AUC)\n60–70 krpm", "#d32f2f"),
    ]
    for x, y, txt, color in types:
        box = FancyBboxPatch((x-1.3, y-1.2), 2.6, 2.4, boxstyle="round,pad=0.05",
                             facecolor=color, edgecolor="black", alpha=0.15)
        ax.add_patch(box)
        ax.text(x, y, txt, ha="center", va="center", fontsize=8, fontweight="bold")
    save(fig, "fig03_types_centrifugeuses")

# ---------------------------------------------------------------- fig04
def fig04():
    fig, axes = plt.subplots(1, 3, figsize=(14, 5))
    titles = ["Rotor à angle fixe (25°)", "Rotor balancé", "Rotor vertical"]
    colors = [BLEU, ROUGE, VERT]
    for ax, title, col in zip(axes, titles, colors):
        ax.set_xlim(-3, 3)
        ax.set_ylim(-3, 3)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(title, fontsize=11, color=col, fontweight="bold")
        # Schéma simplifié
        if "angle" in title:
            for angle in [-25, 25]:
                ax.plot([0, 2*np.cos(np.radians(angle))],
                        [0, 2*np.sin(np.radians(angle))], color=col, lw=3)
        elif "balancé" in title:
            ax.plot([-2, 2], [0, 0], color=col, lw=4)
            ax.plot([0, 0], [-2, 2], color=col, lw=4)
        else:
            ax.plot([0, 0], [-2, 2], color=col, lw=4)
    save(fig, "fig04_rotors")

# ---------------------------------------------------------------- fig05
def fig05():
    fig, ax = plt.subplots(figsize=(10, 6))
    d = np.linspace(0.5, 5, 100)
    v = d**2 * 100  # proportionnel
    ax.plot(d, v, lw=2.5, color=BLEU)
    ax.set_xlabel("Diamètre de la particule (µm)")
    ax.set_ylabel("Vitesse relative de sédimentation")
    ax.set_title("Loi de Stokes : v ∝ d²", fontsize=13, color=BLEU)
    ax.grid(True)
    save(fig, "fig05_stokes")

# ---------------------------------------------------------------- fig06
def fig06():
    fig, ax = plt.subplots(figsize=(11, 7))
    milieux = ["Saccharose", "CsCl", "Ficoll", "Percoll", "Iodixanol"]
    dens_min = [1.00, 1.00, 1.00, 1.00, 1.00]
    dens_max = [1.30, 1.90, 1.15, 1.13, 1.32]
    x = np.arange(len(milieux))
    width = 0.35
    ax.bar(x - width/2, dens_min, width, label="Densité min", color="#90caf9")
    ax.bar(x + width/2, dens_max, width, label="Densité max", color=BLEU)
    ax.set_xticks(x)
    ax.set_xticklabels(milieux, rotation=15)
    ax.set_ylabel("Densité (g·cm⁻³)")
    ax.set_title("Plage de densité des milieux de gradient", fontsize=13, color=BLEU)
    ax.legend()
    ax.set_ylim(0.9, 2.0)
    save(fig, "fig06_gradients")

# ---------------------------------------------------------------- fig07
def fig07():
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.axis("off")
    ax.set_title("Zonale (rate-zonal) vs Isopycnique", fontsize=14, fontweight="bold", color=BLEU)

    ax.text(2.5, 6.3, "ZONALE (cinétique)", ha="center", fontsize=11, fontweight="bold", color=ROUGE)
    ax.text(2.5, 5.8, "Temps critique — on arrête avant l'équilibre", ha="center", fontsize=9)
    for i, y in enumerate([4.5, 3.8, 3.1]):
        ax.add_patch(Circle((1.5+i*0.8, y), 0.25, color=ROUGE, alpha=0.7))
    ax.text(2.5, 2.3, "Séparation par coefficient s", ha="center", fontsize=9, style="italic")

    ax.text(7.5, 6.3, "ISOPYCNIQUE (thermodynamique)", ha="center", fontsize=11, fontweight="bold", color=BLEU)
    ax.text(7.5, 5.8, "À l'équilibre — le temps n'importe plus", ha="center", fontsize=9)
    ax.add_patch(Circle((6.5, 3.5), 0.25, color=BLEU, alpha=0.7))
    ax.add_patch(Circle((7.5, 4.2), 0.25, color="#ffeb3b", alpha=0.7))
    ax.add_patch(Circle((8.5, 3.0), 0.25, color="#4caf50", alpha=0.7))
    ax.text(7.5, 2.3, "Séparation par densité flottante ρ", ha="center", fontsize=9, style="italic")

    save(fig, "fig07_zonale_vs_isopycnique")

# ---------------------------------------------------------------- fig08
def fig08():
    fig, ax = plt.subplots(figsize=(11, 7))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8)
    ax.axis("off")
    ax.set_title("Fractionnement subcellulaire en cascade", fontsize=14, fontweight="bold", color=BLEU)

    steps = [
        (2, 6, "600 g / 10 min", "Noyaux + débris", BLEU),
        (5, 6, "10 000 g / 20 min", "Mitochondries\nLysosomes\nPeroxysomes", "#1565c0"),
        (8, 6, "100 000 g / 60 min", "Microsomes\nMembranes", ROUGE),
    ]
    for x, y, txt1, txt2, col in steps:
        ax.add_patch(FancyBboxPatch((x-1.3, y-1.5), 2.6, 3, boxstyle="round,pad=0.1",
                                    facecolor=col, alpha=0.15, edgecolor=col, lw=2))
        ax.text(x, y+0.8, txt1, ha="center", fontsize=9, fontweight="bold")
        ax.text(x, y-0.3, txt2, ha="center", fontsize=8)
    ax.annotate("", xy=(3.7, 6), xytext=(3.3, 6),
                arrowprops=dict(arrowstyle="->", color="black", lw=2))
    ax.annotate("", xy=(6.7, 6), xytext=(6.3, 6),
                arrowprops=dict(arrowstyle="->", color="black", lw=2))
    ax.text(5, 1.5, "600 g → 10 000 g → 100 000 g  (protocole de référence)", ha="center",
            fontsize=10, style="italic", color=ROUGE)
    save(fig, "fig08_fractionnement")

# ---------------------------------------------------------------- fig09
def fig09():
    fig, ax = plt.subplots(figsize=(10, 6))
    compartiments = ["Cytosol\n(LDH)", "Mitochondries\n(SDH)", "Lysosomes\n(Phosphatase acide)",
                     "Peroxysomes\n(Catalase)", "RE\n(G6Pase)"]
    enrich = [0.8, 6.4, 4.2, 3.8, 5.1]
    colors = [BLEU, ROUGE, VERT, "#ff9800", "#9c27b0"]
    bars = ax.bar(compartiments, enrich, color=colors, edgecolor="black")
    ax.set_ylabel("Enrichissement (fold)")
    ax.set_title("Enrichissement par compartiment (exemple TP2)", fontsize=13, color=BLEU)
    ax.axhline(1, color="gray", linestyle="--")
    for bar, e in zip(bars, enrich):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2, f"{e:.1f}×",
                ha="center", fontsize=9, fontweight="bold")
    save(fig, "fig09_marqueurs_enzymatiques")

# ---------------------------------------------------------------- fig10
def fig10():
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.axis("off")
    ax.set_title("Expérience de Meselson & Stahl (1958)", fontsize=14, fontweight="bold", color=BLEU)

    # Tubes
    for i, (x, label, color) in enumerate([
        (2, "Génération 0\n(¹⁵N uniquement)", "#1565c0"),
        (5, "Génération 1\n(¹⁴N-¹⁵N hybride)", "#ffeb3b"),
        (8, "Génération 2\n(¹⁴N-¹⁴N + hybride)", "#4caf50"),
    ]):
        ax.add_patch(FancyBboxPatch((x-0.8, 1.5), 1.6, 4, boxstyle="round,pad=0.05",
                                    facecolor=color, alpha=0.3, edgecolor="black"))
        ax.text(x, 6.2, label, ha="center", fontsize=9, fontweight="bold")
        if i == 2:
            ax.add_patch(Circle((8, 3.5), 0.3, color="#4caf50", alpha=0.8))
            ax.add_patch(Circle((8, 4.8), 0.3, color="#ffeb3b", alpha=0.8))
    ax.text(5, 0.8, "Preuve de la réplication semi-conservative de l'ADN", ha="center",
            fontsize=10, style="italic", color=ROUGE)
    save(fig, "fig10_meselson_stahl")

# ---------------------------------------------------------------- fig11
def fig11():
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 9)
    ax.axis("off")
    ax.set_title("Arbre décisionnel — Centrifugation", fontsize=14, fontweight="bold", color=BLEU)

    boxes = [
        (2, 7.5, "Nature de l'échantillon\n(cells, organites, virus, protéines)"),
        (6, 7.5, "Objectif\n(culottage, fractionnement, purification, analyse)"),
        (10, 7.5, "Technique\n(différentielle / zonale / isopycnique)"),
        (3, 4.5, "Rotor\n(angle / balancé / vertical)"),
        (9, 4.5, "Gradient\n(saccharose / CsCl / Ficoll / iodixanol)"),
        (6, 1.5, "Conditions finales\ng, durée, température, sécurité"),
    ]
    for x, y, txt in boxes:
        ax.add_patch(FancyBboxPatch((x-1.8, y-0.9), 3.6, 1.8, boxstyle="round,pad=0.1",
                                    facecolor=BLEU, alpha=0.15, edgecolor=BLEU, lw=2))
        ax.text(x, y, txt, ha="center", va="center", fontsize=8, fontweight="bold")
    # Flèches
    for (x1, y1), (x2, y2) in [((3.8, 7.5), (4.2, 7.5)), ((7.8, 7.5), (8.2, 7.5)),
                               ((10, 6.6), (3, 5.4)), ((5, 4.5), (7, 4.5)),
                               ((9, 3.6), (6, 2.4))]:
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="->", color=ROUGE, lw=1.5))
    save(fig, "fig11_arbre_decisionnel")

# ---------------------------------------------------------------- fig12
def fig12():
    fig, ax = plt.subplots(figsize=(11, 7))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 8)
    ax.axis("off")
    ax.set_title("Synthèse — Sécurité en centrifugation", fontsize=14, fontweight="bold", color=BLEU)

    points = [
        (2, 6.5, "Équilibrage\n±0,1 g", BLEU),
        (5.5, 6.5, "Vitesse max\n+ dérating", ROUGE),
        (9, 6.5, "Vide\n(ultracentrifugation)", VERT),
        (2, 3.5, "Énergie cinétique\n½ I ω²", "#ff9800"),
        (5.5, 3.5, "Tubes\nremplissage ≥ 80 %", "#9c27b0"),
        (9, 3.5, "Registre rotor\n+ entretien", "#607d8b"),
    ]
    for x, y, txt, col in points:
        ax.add_patch(FancyBboxPatch((x-1.5, y-1), 3, 2, boxstyle="round,pad=0.1",
                                    facecolor=col, alpha=0.2, edgecolor=col, lw=2))
        ax.text(x, y, txt, ha="center", va="center", fontsize=9, fontweight="bold")
    ax.text(5.5, 1, "→ Aucun accident n'est acceptable. L'équilibrage parfait est non négociable.",
            ha="center", fontsize=10, style="italic", color=ROUGE)
    save(fig, "fig12_synthese_securite")

# ---------------------------------------------------------------- main
if __name__ == "__main__":
    print("Génération des 12 figures du Module 2...")
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
    fig06()
    fig07()
    fig08()
    fig09()
    fig10()
    fig11()
    fig12()
    print("\n✅ 12 figures générées dans modules/module02_centrifugation/figures/")