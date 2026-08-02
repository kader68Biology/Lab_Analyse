#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 3 — MOLECULAR SPECTROPHOTOMETRY  (L3 Laboratory Techniques)
 Script 0/4 : CONTENT REFERENCE (single source of truth)
-----------------------------------------------------------------------------
 This module produces no file: it exposes the data structures (course,
 tutorials, lab work, MCQ, bibliography) consumed by:
      docx_module3.py   — Course + Tutorial + Lab handbooks
      pptx_module3.py   — projection slide deck
      html_module3.py   — interactive web version
      audit_module3.py  — audit transcribed into text
=============================================================================
"""
from __future__ import annotations

# =============================================================================
# METADATA
# =============================================================================
META = {
    "etablissement": "University — Faculty of Natural and Life Sciences",
    "parcours": "BSc Year 3 — Laboratory Techniques in Biochemistry–Genetics",
    "module": "MODULE 3 — MOLECULAR SPECTROPHOTOMETRY",
    "volume": "Teaching hours: 30 h (12 h lectures · 9 h tutorials · 9 h lab work) — 3 ECTS credits",
    "semestre": "Semester 5 — Core Teaching Unit UEF 3.1",
    "prerequis": ("Module 1 (Safety, metrology, solutions and dilutions); Module 2 (Centrifugation, "
                  "cell fractionation); background in solution chemistry and in the structure of "
                  "proteins and nucleic acids."),
    "objectifs": [
        "State the physical foundations of molecular UV–visible absorption and relate an electronic "
        "transition to an identified biological chromophore.",
        "Apply the Beer–Lambert law rigorously, justify the 0.2 < A < 0.8 range of validity and "
        "identify the causes of deviation (chemical, instrumental, physical).",
        "Describe the architecture of single- and double-beam spectrophotometers and diagnose a fault "
        "or a drift from a quality-control record.",
        "Quantify nucleic acids by A₂₆₀ and interpret the A₂₆₀/A₂₈₀ and A₂₆₀/A₂₃₀ ratios in terms of "
        "contaminants and of downstream consequences (PCR, sequencing).",
        "Select and carry out a protein assay (A₂₈₀, Bradford, Lowry, BCA) suited to the matrix, and "
        "discuss its biases.",
        "Explain molecular fluorescence (Jablonski diagram, Stokes shift, quantum yield) and select a "
        "fluorophore.",
        "Exploit FRET to measure a molecular proximity below 10 nm and document a protein–protein "
        "interaction.",
        "Interpret a circular dichroism spectrum (α-helix, β-sheet, random coil) and determine a Tm.",
        "Extract kon, koff and KD from an SPR sensorgram and critically assess the quality of the fit.",
        "Build a documented analytical argument: from analyte to technique, from raw measurement to a "
        "result reported with its uncertainty.",
    ],
    "competences": [
        "C1 — Operate a spectral measurement chain and verify its metrological conformity.",
        "C2 — Process quantitative data (regression, residuals, LOD/LOQ, standard uncertainty).",
        "C3 — Document a protocol according to good laboratory practice (GLP) and traceability rules.",
        "C4 — Argue a methodological choice and critically discuss its limitations.",
    ],
    "evaluation": ("Tutorial continuous assessment 20% · Lab reports 30% · Written final exam, 2 h, 50% "
                   "(1 calculation exercise, 1 synthesis question, 20 MCQ items)."),
}

# =============================================================================
# TEACHING SCHEDULE
# =============================================================================
PROGRESSION = [
    ("Session 1 (lecture, 3 h)", "Foundations: light, electronic transitions, Beer–Lambert law, instrumentation",
     "Ch. 1 and 2"),
    ("Session 2 (lecture, 3 h)", "UV assays: nucleic acids and proteins, calibration, validation", "Ch. 3 and 4"),
    ("Session 3 (lecture, 3 h)", "Spectrofluorimetry and FRET", "Ch. 5 and 6"),
    ("Session 4 (lecture, 3 h)", "Circular dichroism, SPR, methodological choice and outlook", "Ch. 7 to 9"),
    ("Tutorials 1–3 (9 h)", "Synthesis questions, calculation exercises, annotated MCQ", "Full tutorial set"),
    ("Lab 1 (3 h)", "Beer–Lambert law, instrument validation and Bradford protein assay", "Lab 1"),
    ("Lab 2 (3 h)", "Quantification and quality control of a genomic DNA extract", "Lab 2"),
    ("Lab 3 (3 h)", "Spectrofluorimetry: SYBR Green I titration and introduction to FRET", "Lab 3"),
]

# =============================================================================
# COURSE — 9 chapters
# Structure: (number, title, [blocks])
#   block = ("h3"|"p"|"eq"|"puces"|"num"|"cle"|"attention"|"retenir"|"protocole"
#           |"fig"|"tab", content)
#   tab   = (title, [headers], [[cells]])
# =============================================================================
COURS = [

# ------------------------------------------------------------------ CHAPTER 1
(1, "Definition, physical principles and fundamental quantities", [
 ("h3", "1.1 Definition and position of the method"),
 ("p", "Molecular spectrophotometry encompasses all analytical methods based on measuring the interaction "
       "between ultraviolet–visible electromagnetic radiation (190–800 nm) and the molecules of a sample. "
       "Unlike atomic spectrometry (AAS, ICP-OES, ICP-MS), which probes isolated atoms and yields narrow "
       "lines, molecular spectrophotometry operates on polyatomic assemblies in solution: electronic "
       "transitions are coupled to a continuum of vibrational and rotational sublevels, which produces "
       "broad bands with a full width at half maximum of 20 to 80 nm. This feature underpins both the "
       "simplicity of the technique and its low intrinsic selectivity."),
 ("p", "In biochemistry and genetics, spectrophotometry is the first-line tool: it is non-destructive at "
       "low volume, fast (a few seconds per measurement), inexpensive and compatible with microplate "
       "automation. It operates at three levels: quantification (assay of DNA, RNA, proteins, "
       "metabolites), kinetic monitoring (enzyme activities, bacterial growth by OD₆₀₀, thermal "
       "denaturation) and structural characterization (circular dichroism, intrinsic fluorescence)."),
 ("h3", "1.2 Nature of the radiation and photon energy"),
 ("p", "A photon carries a quantized energy related to wavelength by the Planck–Einstein relation. This "
       "energy must match exactly the gap between two electronic levels of the molecule for absorption to "
       "occur: this is the resonance condition."),
 ("eq", "E = h·ν = h·c/λ     with  h = 6.626 070 15 × 10⁻³⁴ J·s  and  c = 2.997 924 58 × 10⁸ m·s⁻¹"),
 ("p", "For one mole of photons (an einstein), multiply by the Avogadro constant N_A = 6.022 140 76 × 10²³ "
       "mol⁻¹. At 260 nm, the molar energy is:"),
 ("eq", "E = N_A·h·c/λ = (6.022×10²³ × 6.626×10⁻³⁴ × 2.998×10⁸) / (260×10⁻⁹) ≈ 4.60 × 10⁵ J·mol⁻¹ = 460 kJ·mol⁻¹"),
 ("p", "This value is of the same order as the energy of a C–C covalent bond (348 kJ·mol⁻¹), which explains "
       "the mutagenic power of UV-C and makes it necessary to limit the exposure time of biological "
       "samples in the beam."),
 ("cle", "Since the revision of the International System of Units on 20 May 2019, h, c and N_A are defined "
         "constants with exact values: no uncertainty is attached to them. The only uncertainties in a "
         "spectrophotometric calculation therefore come from the measurement (A, ℓ) and from the molar "
         "absorption coefficient ε."),
 ("h3", "1.3 Transmittance, absorbance and derived quantities"),
 ("p", "When a beam of intensity I₀ passes through a solution, a fraction is absorbed, a fraction is "
       "scattered and a fraction is transmitted with intensity I. We define:"),
 ("eq", "T = I/I₀   (transmittance, dimensionless, 0 ≤ T ≤ 1)\n"
        "%T = 100 × T   (percent transmittance)\n"
        "A = −log₁₀ T = log₁₀ (I₀/I)   (absorbance, also called optical density, OD)"),
 ("p", "Absorbance is additive for independent species: this is the fundamental property that makes "
       "multicomponent analysis and blank subtraction possible."),
 ("eq", "A_total(λ) = Σᵢ εᵢ(λ)·ℓ·cᵢ"),
 ("tab", ("Table 1.1 — Transmittance / absorbance correspondence and analytical reading",
   ["%T", "A", "Light absorbed", "Analytical interpretation"],
   [["100%", "0.000", "0%", "Perfect blank / solvent only"],
    ["79.4%", "0.100", "20.6%", "Weak signal: high relative error"],
    ["63.1%", "0.200", "36.9%", "Lower bound of the recommended range"],
    ["36.8%", "0.434", "63.2%", "Theoretical photometric optimum"],
    ["15.8%", "0.800", "84.2%", "Upper bound of the recommended range"],
    ["10.0%", "1.000", "90.0%", "Dilution advised"],
    ["1.0%", "2.000", "99.0%", "Stray light dominant: measurement unreliable"],
    ["0.1%", "3.000", "99.9%", "Beyond the capability of most instruments"]])),
 ("h3", "1.4 Chromophores, auxochromes and medium effects"),
 ("p", "A chromophore is an unsaturated functional group responsible for absorption: C=C, C=O, N=N, NO₂, "
       "aromatic rings. An auxochrome (–OH, –NH₂, –SH, halogens) does not absorb appreciably in the near "
       "UV but, through a mesomeric donor effect, shifts and enhances the band of the chromophore to which "
       "it is conjugated."),
 ("puces", [
   "Bathochromic shift: displacement towards longer wavelengths (a \"red shift\"), typically induced by "
   "extended conjugation or by a polar solvent acting on a π→π* transition.",
   "Hypsochromic shift: displacement towards shorter wavelengths, observed for n→π* transitions in protic "
   "solvents (stabilization of the lone pair by hydrogen bonding).",
   "Hyperchromic effect: increase in ε; the major biological example is the hyperchromicity of DNA, whose "
   "A₂₆₀ rises by 30 to 40% upon melting of the two strands.",
   "Hypochromic effect: decrease in ε; in native DNA, base stacking couples the transition dipoles and "
   "lowers the absorbance of the assembly relative to the sum of the free bases.",
 ]),
 ("attention", "The hypochromicity of native DNA is a source of systematic error: an A₂₆₀ assay carried out "
               "on a partially denatured sample overestimates the concentration by 20 to 40%. For a "
               "rigorous comparative assay, all samples must be in the same conformational state and at "
               "the same temperature."),
 ("fig", "fig01_spectre_em"),
 ("h3", "1.5 Standardized vocabulary and SI units"),
 ("tab", ("Table 1.2 — Quantities, symbols and units used in this module",
   ["Quantity", "Symbol", "SI unit (common usage)", "Remark"],
   [["Wavelength", "λ", "m (nm)", "1 nm = 10⁻⁹ m"],
    ["Wavenumber", "ν̄ = 1/λ", "m⁻¹ (cm⁻¹)", "proportional to energy"],
    ["Transmittance", "T", "dimensionless", "0 ≤ T ≤ 1"],
    ["Absorbance", "A", "dimensionless", "also written OD"],
    ["Optical path length", "ℓ", "m (cm)", "standard cuvette: 1.000 cm"],
    ["Molar concentration", "c", "mol·m⁻³ (mol·L⁻¹)", "1 mol·L⁻¹ = 10³ mol·m⁻³"],
    ["Molar absorption coefficient", "ε", "m²·mol⁻¹ (L·mol⁻¹·cm⁻¹)", "1 L·mol⁻¹·cm⁻¹ = 0.1 m²·mol⁻¹"],
    ["Specific absorbance", "A¹%₁cm or E¹%", "(g/100 mL)⁻¹·cm⁻¹", "customary for proteins"],
    ["Quantum yield", "Φ_F", "dimensionless", "0 ≤ Φ_F ≤ 1"],
    ["Fluorescence lifetime", "τ", "s (ns)", "1 ns = 10⁻⁹ s"],
    ["SPR response", "R", "RU (resonance unit)", "1 RU ≈ 1 pg·mm⁻²"]])),
 ("retenir", "Molecular spectrophotometry measures an attenuation of light converted into absorbance, an "
             "additive quantity proportional to concentration. Three quantities suffice for quantitative "
             "work: A (measured), ℓ (known) and ε (tabulated or determined by calibration)."),
]),

# ------------------------------------------------------------------ CHAPTER 2
(2, "The Beer–Lambert law: statement, derivation, validity and deviations", [
 ("h3", "2.1 Statement and differential derivation"),
 ("p", "Consider an infinitesimally thin slab dx of a homogeneous solution containing N absorbing particles "
       "per unit volume, each presenting a capture cross-section σ. The intensity loss dI across this slab "
       "is proportional to the incident intensity, to the number of particles encountered and therefore to "
       "the thickness:"),
 ("eq", "dI = −σ·N·I·dx     ⟹     ∫(dI/I) = −σ·N ∫dx     ⟹     ln(I/I₀) = −σ·N·ℓ"),
 ("p", "Converting to base-10 logarithms and expressing N from the molar concentration (N = N_A·c) gives the "
       "operational form:"),
 ("eq", "A = log₁₀(I₀/I) = (σ·N_A/2.303)·ℓ·c = ε·ℓ·c"),
 ("p", "The molar absorption coefficient ε (L·mol⁻¹·cm⁻¹) is therefore directly proportional to the "
       "molecular cross-section: it is an intrinsic property of the species, dependent on λ, solvent, pH "
       "and temperature, but independent of concentration."),
 ("cle", "Beer–Lambert law: A = ε · ℓ · c. Three validity conditions are inseparable: (i) monochromatic "
         "radiation; (ii) a homogeneous, non-scattering medium free of solute–solute interaction; "
         "(iii) absorbance measured within the linear range of the detector."),
 ("h3", "2.2 The 0.2 < A < 0.8 range of validity: metrological justification"),
 ("p", "The lower and upper bounds are not an arbitrary convention but the result of an uncertainty "
       "propagation analysis. Differentiating A = −log₁₀T with respect to T:"),
 ("eq", "dA = −(1/2.303)·dT/T     and     Δc/c = ΔA/A = 0.4343·ΔT/(T·A)"),
 ("p", "Setting T = 10⁻ᴬ and differentiating the relative error with respect to A shows that the minimum is "
       "reached at A = 1/ln(10) = 0.4343, i.e. T = 36.8%. Around this optimum, the relative error remains "
       "below about 1.5 times its minimum value as long as A lies in the interval [0.2, 0.8]: this is the "
       "operational definition of the working range."),
 ("tab", ("Table 2.1 — Relative error on concentration for ΔT = 0.5% (benchtop instrument)",
   ["A", "T (%)", "Δc/c (%)", "Verdict"],
   [["0.050", "89.1", "4.88", "unacceptable: concentrate the sample"],
    ["0.100", "79.4", "2.74", "poor"],
    ["0.200", "63.1", "1.72", "acceptable — lower bound"],
    ["0.434", "36.8", "1.15", "photometric optimum"],
    ["0.600", "25.1", "1.20", "excellent"],
    ["0.800", "15.8", "1.37", "acceptable — upper bound"],
    ["1.000", "10.0", "1.63", "degraded"],
    ["1.500", "3.16", "3.05", "poor: dilute"],
    ["2.000", "1.00", "6.51", "unusable"]])),
 ("attention", "Beyond A = 1.5, stray light (higher diffraction orders, internal reflections, light "
               "scattered by the optics) becomes comparable to the transmitted flux. Stray light of only "
               "0.1% mechanically caps the measurable absorbance at A = 3.0 and introduces a negative "
               "deviation from A ≈ 1.5 onwards."),
 ("h3", "2.3 Typology of deviations"),
 ("p", "Three families of causes must be distinguished, and diagnosed on a calibration line that curves."),
 ("num", [
   "Chemical (true) deviations: at high concentration, solutes interact (dimerization, aggregation, ionic "
   "strength effects that change ε). Acid–base or complexation equilibria shift the absorbing species: the "
   "dichromate/chromate pair is the canonical example. Remedy: buffer, dilute, work at constant ionic "
   "strength.",
   "Instrumental deviations: polychromatic light is the main cause. If the spectral bandwidth (SBW) is not "
   "negligible compared with the natural width of the absorption band, the law applies to an average of ε "
   "and the response curves downwards. Practical rule: SBW ≤ 1/10 of the peak full width at half maximum. "
   "Stray light and detector non-linearity add to this.",
   "Physical deviations: scattering by suspended particles (Rayleigh law in λ⁻⁴), turbidity, air bubbles, "
   "sample fluorescence re-emitted towards the detector. Remedy: centrifugation or 0.22 µm filtration, "
   "degassing, baseline correction by measuring at 320 or 340 nm.",
 ]),
 ("eq", "Turbidity correction:  A_corrected(λ) = A_measured(λ) − A(320 nm)   (a valid approximation if "
        "scattering varies little over the interval considered)"),
 ("fig", "fig03_beer_lambert"),
 ("h3", "2.4 Multicomponent measurements"),
 ("p", "The additivity of absorbances makes it possible to resolve a mixture of n absorbing species by "
       "measuring at n wavelengths, provided the spectra are sufficiently distinct (the determinant of the "
       "ε matrix must not be close to zero). For two species X and Y:"),
 ("eq", "A(λ₁) = ε_X(λ₁)·ℓ·c_X + ε_Y(λ₁)·ℓ·c_Y\n"
        "A(λ₂) = ε_X(λ₂)·ℓ·c_X + ε_Y(λ₂)·ℓ·c_Y"),
 ("p", "This 2×2 linear system is solved by Cramer's rule. A classic application is the Warburg–Christian "
       "correction, which estimates protein concentration in the presence of nucleic acids."),
 ("eq", "[Protein] (mg/mL) = 1.55 × A₂₈₀ − 0.76 × A₂₆₀"),
 ("retenir", "A = ε·ℓ·c is valid only within a restricted range. The professional reflex is to bring every "
             "measurement into the interval 0.2–0.8 by dilution or by changing the optical path length, "
             "then to verify linearity with a calibration line of at least five points bracketing the "
             "unknown."),
]),

# ------------------------------------------------------------------ CHAPTER 3
(3, "Instrumental architecture of the spectrophotometer", [
 ("h3", "3.1 The measurement chain"),
 ("p", "Every UV–visible spectrophotometer articulates five functional blocks: a polychromatic source, a "
       "dispersive system selecting a narrow band, a sample compartment, a photoelectric detector and an "
       "acquisition chain. Understanding each block is what makes it possible to diagnose analytical "
       "anomalies."),
 ("fig", "fig02_architecture"),
 ("h3", "3.2 Light sources"),
 ("tab", ("Table 3.1 — Common sources and their fields of use",
   ["Source", "Spectral range", "Lifetime", "Characteristics"],
   [["Deuterium lamp D₂", "190–400 nm", "≈ 1 000 h", "continuum from molecular emission; fused-silica "
     "window; switchover around 330–350 nm"],
    ["Tungsten–halogen lamp", "330–1 100 nm", "≈ 2 000 h", "black body at ≈ 3 000 K; halogen cycle "
     "regenerating the filament"],
    ["Pulsed xenon arc lamp", "190–1 100 nm", "> 10⁹ flashes", "very high intensity; single source; used "
     "in spectrofluorimetry"],
    ["Light-emitting diode (LED)", "narrow line", "> 50 000 h", "dedicated photometers, microplate "
     "readers, field instruments"],
    ["Laser (He-Ne, diode)", "monochromatic", "variable", "SPR, dynamic light scattering, flow "
     "cytometry"]])),
 ("h3", "3.3 Monochromator and spectral resolution"),
 ("p", "The monochromator, usually of the Czerny–Turner type, combines an entrance slit, a collimating "
       "mirror, a holographic ruled grating (1 200 to 2 400 lines per millimetre), a focusing mirror and an "
       "exit slit. The fundamental grating equation relates the diffraction angle to the wavelength:"),
 ("eq", "m·λ = d·(sin i + sin θ)     where m is the diffraction order and d the grating pitch"),
 ("p", "The spectral bandwidth (SBW) is proportional to the slit width and to the reciprocal linear "
       "dispersion of the instrument. A benchtop instrument offers a fixed SBW of 2 nm; a research "
       "instrument offers 0.1 to 5 nm, adjustable. Reducing the SBW improves resolution but reduces the "
       "flux: the signal-to-noise ratio degrades."),
 ("attention", "A cut-off (high-pass) filter is essential above 350 nm to eliminate the second diffraction "
               "order: without it, 300 nm light (order 2) contaminates a measurement made at 600 nm and "
               "creates structured stray light."),
 ("h3", "3.4 Sample compartment: choosing the cuvette"),
 ("tab", ("Table 3.2 — Cuvettes: materials, transparency ranges and uses",
   ["Material", "Transparency", "Typical volume", "Cost / use"],
   [["Suprasil quartz (silica)", "190–2 500 nm", "50 µL – 3.5 mL", "high; mandatory in the UV; reusable"],
    ["Optical glass", "340–2 500 nm", "1–3.5 mL", "moderate; visible only"],
    ["Polystyrene (PS)", "340–800 nm", "1.5–3 mL", "low; disposable; visible (Bradford, BCA)"],
    ["PMMA (acrylic)", "285–800 nm", "1.5–3 mL", "low; disposable; usable down to about 300 nm"],
    ["Masked quartz microcuvette", "190–2 500 nm", "5–70 µL", "very high; precious samples"],
    ["96-well microplate (PS)", "340–800 nm", "100–300 µL", "high throughput; ℓ varies with volume"],
    ["UV-Star® microplate", "220–800 nm", "100–300 µL", "UV assays in plate format"]])),
 ("p", "In a microplate, the optical path length is not fixed by the cuvette geometry but by the height of "
       "liquid: ℓ (cm) = V (µL) / S (mm²) × 0.1 for a flat-bottomed well. For a standard well of area "
       "0.32 cm² filled with 200 µL, ℓ ≈ 0.62 cm. Modern readers automatically correct this value to 1 cm "
       "(the \"pathlength correction\" function) by exploiting the water bands at 977 and 900 nm."),
 ("h3", "3.5 Detectors"),
 ("puces", [
   "Silicon photodiode: linear, robust, inexpensive, 190–1 100 nm range; moderate sensitivity.",
   "Photomultiplier tube (PMT): gain of 10⁶, essential in fluorimetry and for low fluxes; susceptible to "
   "fatigue and dark noise.",
   "Photodiode array (PDA): 512 to 1 024 elements, simultaneous acquisition of the whole spectrum in under "
   "a second; reversed optics (sample before the polychromator).",
   "Cooled CCD/CMOS sensor: very low noise, spectral imaging, SPR imaging readout.",
 ]),
 ("h3", "3.6 Quality control and metrological maintenance"),
 ("tab", ("Table 3.3 — Periodic verification plan for a spectrophotometer",
   ["Parameter checked", "Standard / method", "Acceptance criterion", "Frequency"],
   [["Wavelength accuracy", "Holmium filter (241.5 / 287.2 / 361.3 / 536.4 nm) or D₂ lines "
     "(486.0 / 656.1 nm)", "± 1 nm (± 0.5 nm in research)", "quarterly"],
    ["Photometric accuracy", "K₂Cr₂O₇ 60 mg/L in 0.005 M H₂SO₄ (A₂₅₇ = 0.865)", "± 1%", "quarterly"],
    ["Stray light", "NaNO₂ 50 g/L at 340 nm; KCl 12 g/L at 200 nm", "A > 2.0", "twice a year"],
    ["Baseline noise and drift", "Blank scan 200–800 nm", "noise < 0.001 A; drift < 0.001 A/h", "monthly"],
    ["Spectral resolution", "Toluene in hexane, A₂₆₉/A₂₆₆ ratio", "> 1.5 (SBW 2 nm)", "annually"],
    ["Cuvette cleanliness and matching", "Ultrapure water, cross measurement", "Δ A < 0.005", "every run"]])),
 ("protocole", "Standard start-up sequence: (1) switch on and allow 15 to 20 min to stabilize (30 min for "
               "the D₂ lamp); (2) select λ and the bandwidth; (3) auto-zero on a blank containing exactly "
               "the same matrix as the sample; (4) rinse the cuvette three times with the solution to be "
               "measured; (5) wipe the optical faces with lint-free paper and check for bubbles; "
               "(6) always orient the cuvette the same way (engraved mark); (7) measure in triplicate and "
               "discard the first reading."),
 ("retenir", "A spectrophotometric result is only meaningful if the instrument is qualified: accurate "
             "wavelength, accurate photometry, controlled stray light, clean and matched cuvettes. Any "
             "analytical anomaly must first be sought in the instrumental chain before being attributed to "
             "the sample."),
]),

# ------------------------------------------------------------------ CHAPTER 4
(4, "Nucleic acid quantification: A₂₆₀ and purity ratios", [
 ("h3", "4.1 Origin of the absorption maximum at 260 nm"),
 ("p", "Purine (adenine, guanine) and pyrimidine (cytosine, thymine, uracil) bases are aromatic "
       "heterocycles whose π→π* transitions peak between 253 and 271 nm. The weighted sum of these "
       "contributions places the maximum of DNA and RNA at 260 nm. Neither the phosphodiester backbone nor "
       "deoxyribose absorbs above 230 nm."),
 ("tab", ("Table 4.1 — Molar absorption coefficients of nucleotides (pH 7.0, 25 °C)",
   ["Nucleotide", "λ_max (nm)", "ε_max (L·mol⁻¹·cm⁻¹)", "ε₂₆₀ (L·mol⁻¹·cm⁻¹)"],
   [["dAMP (adenine)", "259", "15 400", "15 400"],
    ["dGMP (guanine)", "253", "13 700", "11 500"],
    ["dCMP (cytosine)", "271", "9 100", "7 400"],
    ["dTMP (thymine)", "267", "9 600", "8 700"],
    ["UMP (uracil)", "262", "10 100", "9 900"]])),
 ("h3", "4.2 Conversion factors and assay formula"),
 ("p", "For a complex mixture such as genomic DNA, ε is not used; instead an empirical conversion factor "
       "established for unit absorbance over a 1 cm path is applied."),
 ("eq", "C (µg/mL) = A₂₆₀ × F × d\n"
        "  F = 50 for double-stranded DNA\n"
        "  F = 33 for single-stranded DNA and oligonucleotides\n"
        "  F = 40 for RNA\n"
        "  d = dilution factor"),
 ("p", "For an oligonucleotide of known sequence, the exact calculation of ε by the nearest-neighbour "
       "method is preferred; it accounts for the hypochromicity due to base stacking and provides far "
       "better accuracy than the factor 33."),
 ("h3", "4.3 Purity ratios: diagnosing contaminants"),
 ("fig", "fig05_adn"),
 ("tab", ("Table 4.2 — Interpretation of spectral ratios and downstream consequences",
   ["Observation", "Probable cause", "Experimental consequence", "Corrective action"],
   [["A₂₆₀/A₂₈₀ = 1.8 ± 0.05", "pure DNA", "none", "proceed"],
    ["A₂₆₀/A₂₈₀ = 2.0 ± 0.05", "pure RNA", "none", "proceed"],
    ["A₂₆₀/A₂₈₀ < 1.7", "residual proteins, phenol", "inhibition of PCR and of restriction enzymes",
     "phenol–chloroform extraction, proteinase K, spin column"],
    ["A₂₆₀/A₂₈₀ > 2.1", "RNA in the DNA, degradation into free nucleotides", "overestimation of the "
     "concentration", "RNase A treatment then purification"],
    ["A₂₆₀/A₂₃₀ = 2.0–2.2", "no salts or solvents", "none", "proceed"],
    ["A₂₆₀/A₂₃₀ < 1.8", "guanidine, EDTA, carbohydrates, phenol, TRIzol®", "inhibition of ligases and "
     "polymerases, sequencing bias", "ethanol precipitation, 70% ethanol wash"],
    ["A₃₂₀ > 0.02", "turbidity, particles, dirty cuvette", "global overestimation of all values",
     "centrifugation 10 min at 12 000 g, filtration, baseline subtraction"]])),
 ("attention", "Ratios are indicators of purity, never of quantity or integrity. Completely fragmented DNA "
               "can display a perfect A₂₆₀/A₂₈₀ ratio of 1.80. Integrity is checked by electrophoresis or "
               "by a capillary system (RIN for RNA, DIN for DNA)."),
 ("h3", "4.4 Influence of pH and ionic strength"),
 ("p", "The A₂₆₀/A₂₈₀ ratio depends strongly on the pH of the diluent: in slightly acidic ultrapure water "
       "(pH 5.5) it can fall by 0.2 to 0.3 unit without any contamination being involved. The measurement "
       "must therefore be made in a weakly saline buffer, typically 1× TE (10 mM Tris-HCl, 1 mM EDTA, "
       "pH 8.0), the same buffer serving as the blank."),
 ("h3", "4.5 Limitations of the method and fluorimetric alternatives"),
 ("tab", ("Table 4.3 — Comparison of nucleic acid quantification methods",
   ["Criterion", "UV A₂₆₀ (cuvette/Nanodrop)", "Fluorimetry (Qubit™, PicoGreen)", "qPCR"],
   [["Range", "2–15 000 ng/µL", "0.01–120 ng/µL", "10⁻⁵–10² ng/µL"],
    ["Sample volume", "1–2 µL (Nanodrop) or 50 µL", "1–20 µL", "1–5 µL"],
    ["Specificity", "low: free nucleotides included", "high: dsDNA, ssDNA or RNA depending on the kit",
     "very high: target sequence"],
    ["Sensitive to contaminants", "yes (proteins, phenol, salts)", "little", "yes (inhibitors)"],
    ["Purity information", "yes (ratios)", "no", "no"],
    ["Time for 10 samples", "≈ 5 min", "≈ 20 min", "≈ 90 min"],
    ["Cost per sample", "negligible", "1–2 €", "2–5 €"]])),
 ("protocole", "Micro-volume procedure (Nanodrop type): (1) clean both pedestals with ultrapure water then "
               "lint-free paper; (2) blank with 1.5 µL of the elution buffer; (3) load 1.5 µL of "
               "homogenized sample and lower the arm; (4) record the 220–350 nm spectrum; (5) check the "
               "peak shape, the A₃₂₀ value and both ratios; (6) wipe between samples; (7) run a duplicate "
               "on a fresh loading. A difference greater than 5% between the two loadings indicates a "
               "surface-tension or homogeneity problem."),
 ("retenir", "A₂₆₀ quantifies, the A₂₆₀/A₂₈₀ and A₂₆₀/A₂₃₀ ratios qualify, A₃₂₀ controls. Quantification "
             "intended for NGS sequencing or library preparation must be confirmed by fluorimetry, a "
             "method specific to double-stranded DNA."),
]),

# ------------------------------------------------------------------ CHAPTER 5
(5, "Protein quantification: A₂₈₀, Bradford, Lowry and BCA", [
 ("h3", "5.1 Intrinsic absorption at 280 nm"),
 ("p", "Protein absorption at 280 nm arises essentially from the aromatic side chains of tryptophan "
       "(ε₂₈₀ = 5 500 L·mol⁻¹·cm⁻¹) and tyrosine (ε₂₈₀ = 1 490 L·mol⁻¹·cm⁻¹), with a minor contribution "
       "from cystine disulfide bridges (ε₂₈₀ = 125 L·mol⁻¹·cm⁻¹). Phenylalanine barely absorbs at this "
       "wavelength. The coefficient of a protein denatured in 6 M guanidinium chloride is calculated from "
       "the Edelhoch relation, as refined by Pace:"),
 ("eq", "ε₂₈₀ = n_Trp × 5 500 + n_Tyr × 1 490 + n_Cystine × 125     (L·mol⁻¹·cm⁻¹)"),
 ("p", "Example: bovine serum albumin (BSA, 66 430 g·mol⁻¹) contains 2 Trp, 20 Tyr and 17 disulfide "
       "bridges, hence ε₂₈₀ = 2×5 500 + 20×1 490 + 17×125 = 43 824 L·mol⁻¹·cm⁻¹, i.e. a specific "
       "absorbance A¹%₁cm = 43 824 × 10 / 66 430 = 6.6."),
 ("attention", "A protein devoid of tryptophan and tyrosine (some structural proteins, collagens, "
               "glycine-rich proteins) is invisible at 280 nm. The A₂₈₀ assay is therefore not universal "
               "and presupposes knowledge of the sequence."),
 ("h3", "5.2 The Bradford method (1976)"),
 ("p", "Coomassie Brilliant Blue G-250, in acidic medium (phosphoric acid + methanol), exists as a red "
       "cationic form absorbing at 470 nm. Its non-covalent binding to basic residues (mainly arginine, "
       "secondarily lysine and histidine) and to aromatic residues stabilizes the blue anionic form, whose "
       "maximum shifts to 595 nm. The response is therefore governed by arginine content, hence a strong "
       "protein-to-protein variability."),
 ("tab", ("Table 5.1 — Operating parameters of the Bradford assay",
   ["Parameter", "Standard format", "Micro format", "Microplate format"],
   [["Sample volume", "100 µL", "800 µL", "10 µL"],
    ["Reagent volume", "5.0 mL", "200 µL", "200 µL"],
    ["Range", "20–1 500 µg/mL", "1–25 µg/mL", "125–1 500 µg/mL"],
    ["Incubation time", "5–60 min, 20 °C", "5–60 min", "5–10 min"],
    ["Wavelength", "595 nm", "595 nm", "595 nm"],
    ["Reference standard", "BSA or IgG", "BSA", "BSA"]])),
 ("puces", [
   "Advantages: speed (5 min), simplicity, low cost, compatibility with reducing agents (DTT, "
   "β-mercaptoethanol) and with EDTA.",
   "Drawbacks: strong dependence on amino acid composition (up to ±30% difference between BSA and IgG), "
   "incompatibility with detergents (SDS from 0.01%), non-linear response requiring a quadratic fit or a "
   "restricted range, persistent staining of glass cuvettes (use disposable cuvettes).",
 ]),
 ("h3", "5.3 The Lowry method (1951)"),
 ("p", "Historically the most cited scientific paper of all time, the Lowry method combines two reactions. "
       "The biuret reaction first reduces Cu²⁺ to Cu⁺ upon contact with peptide bonds in alkaline medium; "
       "the Folin–Ciocalteu reagent (phosphomolybdotungstic acid) is then reduced by tyrosine, tryptophan "
       "and cysteine residues as well as by the copper–peptide complex, producing an intense molybdenum "
       "blue read at 750 nm (or 660 nm for high concentrations)."),
 ("puces", [
   "Advantages: 10 to 20 times more sensitive than the biuret assay, range 10–1 000 µg/mL, response only "
   "weakly dependent on composition (±15%).",
   "Drawbacks: long two-step, time-critical protocol (40 min), very numerous interferences (Tris, EDTA, "
   "reducing sugars, thiols, ammonium, detergents), colour unstable beyond 60 min, response not strictly "
   "linear.",
 ]),
 ("h3", "5.4 The BCA method (Smith, 1985)"),
 ("p", "Bicinchoninic acid replaces the Folin reagent. The Cu⁺ generated by the biuret reaction is chelated "
       "by two BCA molecules to form a very stable purple complex whose absorbance at 562 nm is "
       "proportional to the amount of protein. The reaction is run for 30 min at 37 °C (standard protocol) "
       "or 2 h at 37 °C (high-sensitivity micro protocol)."),
 ("puces", [
   "Advantages: remarkable compatibility with detergents (SDS up to 5%, Triton X-100, NP-40), 6 M urea and "
   "4 M guanidinium chloride; near-linear response; low protein-to-protein variability (±10%); high "
   "stability of the coloured complex.",
   "Drawbacks: sensitivity to reducing agents (DTT > 1 mM, β-mercaptoethanol), to reducing sugars and to "
   "copper chelators (EDTA > 10 mM); temperature dependence requiring strictly identical treatment of "
   "standards and samples.",
 ]),
 ("fig", "fig06_proteines"),
 ("tab", ("Table 5.2 — Decision table comparing the four methods",
   ["Criterion", "A₂₈₀", "Bradford", "Lowry", "BCA"],
   [["Reading λ", "280 nm", "595 nm", "750 nm", "562 nm"],
    ["Range (µg/mL)", "50–3 000", "20–1 500 (micro 1–25)", "10–1 000", "20–2 000 (micro 0.5–20)"],
    ["Total time", "1 min", "10 min", "45 min", "35 min (37 °C)"],
    ["Sample recoverable", "yes", "no", "no", "no"],
    ["Protein-to-protein variability", "very high", "high (±30%)", "moderate (±15%)", "low (±10%)"],
    ["Detergents (SDS, Triton)", "problematic", "interfere strongly", "interfere", "compatible"],
    ["Reducing agents (DTT, β-ME)", "no effect", "compatible", "interfere", "interfere"],
    ["Nucleic acids", "interfere strongly", "little", "little", "little"],
    ["Relative cost", "none", "low", "low", "moderate"],
    ["Recommended use", "pure protein, chromatography", "rapid screening, fractions", "historical use, "
     "literature", "cell lysates, complex buffers"]])),
 ("protocole", "Building a BSA standard series (0; 2.5; 5; 10; 15; 20 µg/mL in micro format): prepare a "
               "1.00 mg/mL stock solution weighed to the tenth of a milligram, check its concentration by "
               "A₂₈₀ (A¹%₁cm = 6.6), perform serial dilutions in the sample buffer (not in water), treat "
               "standards and unknowns strictly in parallel, run three independent replicates per point, "
               "plot the line, and reject any point whose studentized residual exceeds 2.5."),
 ("fig", "fig04_etalonnage"),
 ("retenir", "There is no universal protein assay. The choice rests on three criteria: the composition of "
             "the matrix (detergents or reducing agents), the amount available and the accuracy required. "
             "The absolute rule is always to state the method and standard used (\"0.84 mg/mL, BCA, BSA "
             "standard\"), because values are not transferable from one method to another."),
]),

# ------------------------------------------------------------------ CHAPTER 6
(6, "Spectrofluorimetry: principles, instrumentation and labels", [
 ("h3", "6.1 The Jablonski diagram"),
 ("p", "After absorbing a photon (10⁻¹⁵ s), the molecule reaches an excited vibrational level of S₁ or S₂. "
       "It loses its excess vibrational energy through non-radiative relaxation (10⁻¹² s) and internal "
       "conversion down to the lowest vibrational level of S₁. From this level, radiative decay to S₀ "
       "constitutes fluorescence (10⁻⁹ to 10⁻⁸ s). Intersystem crossing to the triplet state T₁ can lead "
       "to phosphorescence, which is much slower (10⁻³ to 10 s)."),
 ("p", "Two rules govern fluorescence. Kasha's rule states that emission always originates from the lowest "
       "vibrational level of S₁, whatever the excitation wavelength: the emission spectrum is therefore "
       "independent of λ_ex. Stokes' rule imposes λ_em > λ_ex, the energy lost by vibrational relaxation "
       "accounting for the shift."),
 ("eq", "Stokes shift:  Δν̄ = 1/λ_ex − 1/λ_em     (often expressed in nm: Δλ = λ_em − λ_ex)"),
 ("fig", "fig07_jablonski"),
 ("h3", "6.2 Quantum yield and fluorescence intensity"),
 ("eq", "Φ_F = k_r / (k_r + k_nr) = number of photons emitted / number of photons absorbed\n"
        "τ = 1 / (k_r + k_nr)     (excited-state lifetime)\n"
        "F = k · Φ_F · I₀ · (1 − 10^(−ε ℓ c)) ≈ 2.303 · k · Φ_F · I₀ · ε · ℓ · c    if A < 0.05"),
 ("p", "This approximation is crucial: fluorescence intensity is proportional to concentration only for "
       "very dilute samples (A < 0.05). Beyond that, the primary inner filter effect (absorption of the "
       "excitation beam by the front layers) and then the secondary effect (re-absorption of the emission) "
       "cause the signal to curve and then decrease."),
 ("attention", "Observing a drop in fluorescence as concentration increases does not mean the sample is "
               "less concentrated: it is the signature of an inner filter effect. The correct course of "
               "action is to dilute and verify proportionality."),
 ("h3", "6.3 Architecture of the spectrofluorimeter"),
 ("p", "The major difference from an absorption spectrophotometer is detection in orthogonal geometry (90°) "
       "relative to the excitation beam: emission is thus measured against a dark background, giving a "
       "sensitivity 100 to 1 000 times higher. The instrument comprises two independent monochromators — "
       "one for excitation, one for emission — a high-intensity xenon source and a photomultiplier tube."),
 ("puces", [
   "Excitation spectrum: λ_em fixed, λ_ex scanned; superimposable on the absorption spectrum.",
   "Emission spectrum: λ_ex fixed, λ_em scanned; a near mirror image of the absorption spectrum.",
   "A quartz cuvette with four polished faces is mandatory (a two-face absorption cuvette will not do).",
   "Adjustable excitation and emission slits (2 to 10 nm): a sensitivity / resolution trade-off.",
 ]),
 ("h3", "6.4 Fluorescence quenching"),
 ("tab", ("Table 6.1 — Quenching mechanisms and their analytical use",
   ["Mechanism", "Description", "Law", "Analytical use"],
   [["Dynamic (collisional) quenching", "collision of the excited state with a quencher (O₂, I⁻, "
     "acrylamide)", "F₀/F = 1 + K_SV[Q]; τ₀/τ = F₀/F", "solvent accessibility of a Trp"],
    ["Static quenching", "formation of a non-fluorescent ground-state complex", "F₀/F = 1 + K_a[Q]; τ "
     "unchanged", "association constant"],
    ["Photobleaching", "irreversible photochemical destruction of the fluorophore", "exponential decay of "
     "the signal", "to be minimized: shutter, low power"],
    ["FRET", "non-radiative transfer to an acceptor", "E = R₀⁶/(R₀⁶+r⁶)", "distance measurement (ch. 7)"],
    ["Inner filter effect", "optical attenuation by the sample", "correction: F_corr = F × "
     "10^((A_ex+A_em)/2)", "dilute or correct"]])),
 ("h3", "6.5 Common fluorescent labels"),
 ("fig", "fig08_fluorophores"),
 ("p", "The choice of a fluorophore follows five ranked criteria: (i) compatibility of λ_ex with the "
       "available sources (488 nm laser, LED, lamp); (ii) high quantum yield and absorption coefficient, "
       "whose product ε·Φ_F defines brightness; (iii) photostability; (iv) a Stokes shift large enough to "
       "separate excitation and emission optically; (v) biological compatibility (membrane permeability, "
       "cytotoxicity, pH sensitivity)."),
 ("puces", [
   "DAPI and Hoechst: bind the minor groove of A–T rich regions; a 20-fold enhancement upon binding to "
   "DNA; DAPI is not cell-permeant, whereas Hoechst 33342 is.",
   "SYBR Green I: intercalator of double-stranded DNA, about 25 times brighter than ethidium bromide; the "
   "standard for qPCR and gel staining.",
   "Ethidium bromide: the historical intercalator, strongly mutagenic; its use is now discouraged and "
   "often banned by health and safety committees.",
   "FITC: an isothiocyanate ester reacting with primary amines (lysines, N-terminus); photolabile and "
   "pH-sensitive, advantageously replaced by Alexa Fluor 488.",
   "GFP and its variants: an autocatalytic chromophore formed by cyclization of the Ser65-Tyr66-Gly67 "
   "tripeptide; enables genetically encoded labelling and live-cell imaging (Nobel Prize in Chemistry, "
   "2008).",
 ]),
 ("retenir", "Fluorimetry gains three orders of magnitude in sensitivity over absorption thanks to "
             "detection against a dark background. The price to pay is greater sensitivity to the "
             "environment: pH, temperature, dissolved oxygen, inner filter effect and photobleaching must "
             "all be controlled, and a calibration series must accompany every run."),
]),

# ------------------------------------------------------------------ CHAPTER 7
(7, "FRET: Förster resonance energy transfer and molecular interactions", [
 ("h3", "7.1 Physical nature of the phenomenon"),
 ("p", "Förster resonance energy transfer (FRET) is a non-radiative transfer: no photon is emitted and then "
       "re-absorbed. It results from dipole–dipole coupling between the emission transition dipole of the "
       "excited donor and the absorption transition dipole of the acceptor. This coupling requires four "
       "simultaneous conditions."),
 ("num", [
   "Spectral overlap: the emission spectrum of the donor must overlap the absorption spectrum of the "
   "acceptor; this overlap is quantified by the integral J(λ).",
   "Proximity: the donor–acceptor distance r must be below about 10 nm, typically between 2 and 8 nm.",
   "Orientation: the transition dipoles must not be perpendicular; the orientation factor κ² ranges from "
   "0 to 4 and equals 2/3 under the assumption of fast isotropic reorientation.",
   "A sufficient donor quantum yield and a compatible excited-state lifetime.",
 ]),
 ("h3", "7.2 Quantitative formalism"),
 ("eq", "E = R₀⁶ / (R₀⁶ + r⁶)     (transfer efficiency)\n"
        "R₀⁶ = 8.79 × 10⁻⁵ × κ² · n⁻⁴ · Φ_D · J(λ)     (R₀ in Å; J in M⁻¹·cm⁻¹·nm⁴)\n"
        "E = 1 − F_DA/F_D = 1 − τ_DA/τ_D"),
 ("p", "R₀, the Förster radius, is the distance at which the efficiency is exactly 50%. It lies between 2 "
       "and 9 nm for common pairs. The r⁻⁶ dependence gives FRET extreme sensitivity: a 50% increase in "
       "distance divides the efficiency by more than ten. This is what earns FRET the nickname of the "
       "\"molecular nanometre ruler\"."),
 ("fig", "fig09_fret"),
 ("h3", "7.3 Measurement methods"),
 ("tab", ("Table 7.1 — Experimental approaches to quantifying FRET",
   ["Method", "Principle", "Advantage", "Limitation"],
   [["Sensitized emission ratio", "I_acceptor/I_donor ratio", "simple, real time, live cells",
     "requires three bleed-through corrections"],
    ["Acceptor photobleaching", "measurement of the recovery of donor emission", "robust, quantitative, "
     "few controls needed", "destructive, single end point"],
    ["FLIM-FRET (lifetime)", "measurement of τ_D with and without acceptor", "independent of "
     "concentrations and of bleed-through", "expensive instrumentation, complex analysis"],
    ["smFRET (single molecule)", "TIRF on immobilized molecules", "reveals subpopulations and dynamics",
     "demanding preparation, low throughput"],
    ["TR-FRET / HTRF®", "long-lifetime lanthanide donor (Tb³⁺, Eu³⁺), time-gated readout",
     "eliminates autofluorescence, suited to high-throughput screening", "expensive reagents, proprietary "
     "format"]])),
 ("h3", "7.4 Applications in biochemistry and genetics"),
 ("puces", [
   "Protein–protein interactions in cellulo: CFP/YFP or EGFP/mCherry fusions, validating the interaction "
   "by FRET colocalization rather than by mere image overlay.",
   "Conformational biosensors: calcium cameleons (calmodulin–M13 between CFP and YFP), kinase activity "
   "reporters, mechanical tension sensors.",
   "qPCR with hydrolysis probes (TaqMan): probe labelled with FAM (donor) and BHQ-1 (acceptor quencher); "
   "the 5'→3' exonuclease activity of Taq polymerase separates the two labels and releases fluorescence.",
   "Molecular beacons: a hairpin structure holding fluorophore and quencher less than 2 nm apart; "
   "hybridization to the target opens the structure.",
   "Homogeneous TR-FRET immunoassays: wash-free measurement, 384- or 1 536-well format, pharmacological "
   "screening.",
 ]),
 ("attention", "A positive FRET signal proves proximity below 10 nm, not necessarily a direct interaction: "
               "two proteins may belong to the same complex without touching. The essential controls are: "
               "(i) donor alone, (ii) acceptor alone, (iii) a donor–acceptor fusion construct (positive "
               "control for maximal FRET), (iv) a co-expressed non-interacting pair (negative control), "
               "(v) a titration to rule out stochastic proximity FRET caused by overexpression."),
 ("retenir", "FRET converts a nanometre distance into a measurable optical signal. Its r⁻⁶ law makes it a "
             "molecular ruler of unmatched sensitivity in the 2–10 nm window, but its interpretation "
             "demands a rigorous set of controls and command of the orientation factor κ²."),
]),

# ------------------------------------------------------------------ CHAPTER 8
(8, "Circular dichroism: secondary structure and stability", [
 ("h3", "8.1 Physical principle"),
 ("p", "Linearly polarized light can be decomposed into two circularly polarized components, one "
       "right-handed (R) and one left-handed (L). A medium containing chromophores in a chiral environment "
       "absorbs these two components differently: this is circular dichroism."),
 ("eq", "ΔA = A_L − A_R = (ε_L − ε_R)·ℓ·c = Δε·ℓ·c\n"
        "θ (millidegrees) = 32 982 × ΔA\n"
        "[θ] = θ × 100 / (C × ℓ)      (molar ellipticity, deg·cm²·dmol⁻¹; C in mol/L, ℓ in cm)\n"
        "[θ]_MRW = θ × MRW / (10 × ℓ × c)   (per residue, with MRW = M/(n_residues−1) ≈ 110 g·mol⁻¹)"),
 ("p", "In proteins, the chromophore probed in the far UV is the peptide bond (n→π* transitions near 220 nm "
       "and π→π* near 190 nm). Its regular arrangement in a helix or a sheet creates excitonic coupling "
       "that gives each secondary structure a characteristic spectral signature."),
 ("h3", "8.2 Spectral signatures"),
 ("tab", ("Table 8.1 — Far-UV circular dichroism signatures",
   ["Structure", "Minima (nm)", "Maximum (nm)", "Characteristic [θ] (deg·cm²·dmol⁻¹)"],
   [["α-helix", "208 and 222 (doublet)", "191–193", "≈ −33 000 at both minima; +62 000 at 192 nm"],
    ["Antiparallel β-sheet", "216–218", "195–198", "≈ −18 000 at 218 nm; +32 000 at 195 nm"],
    ["β-turn", "220–230 (weak)", "200–205", "variable, low amplitude"],
    ["Random coil", "195–200", "220 (very weak positive)", "≈ −38 000 at 197 nm"],
    ["Polyproline II", "206", "226 (weak)", "≈ −20 000 at 206 nm"]])),
 ("cle", "The [θ]₂₂₂/[θ]₂₀₈ ratio is a quick indicator: close to 1.0 it suggests a bundle of helices in a "
         "coiled coil, clearly below 0.9 it points to isolated helices. Helicity is estimated as: "
         "% helix ≈ (observed [θ]₂₂₂ / −33 000) × 100 (allowing for the chain-length correction)."),
 ("fig", "fig10_cd"),
 ("h3", "8.3 Stability studies: determining the Tm"),
 ("p", "Following the ellipticity at 222 nm as a function of temperature yields a sigmoidal denaturation "
       "curve. The unfolded fraction f_U is expressed from the baselines of the native and unfolded "
       "states:"),
 ("eq", "f_U = ([θ]_obs − [θ]_N) / ([θ]_U − [θ]_N)     ;     K = f_U/(1 − f_U)     ;     ΔG° = −RT·ln K\n"
        "At the melting point: f_U = 0.5, K = 1, ΔG° = 0, T = T_m\n"
        "van 't Hoff relation:  ΔH_vH = −R · d(ln K)/d(1/T)"),
 ("p", "Determining the Tm is a central tool in protein engineering: it makes it possible to compare the "
       "stability of a variant with that of the wild-type protein, to assess the stabilizing effect of a "
       "ligand (thermal shift) or to optimize a biopharmaceutical formulation."),
 ("h3", "8.4 Experimental conditions and pitfalls"),
 ("attention", "Buffers absorbing in the far UV make the measurement impossible. To be avoided: Tris, HEPES "
               "at high concentration, DTT, imidazole, chloride ions above 50 mM and any absorbing "
               "detergent. The reference buffer is 5 to 20 mM sodium phosphate, supplemented if necessary "
               "with sodium fluoride rather than chloride. The photomultiplier voltage (HT) must remain "
               "below 600 V across the whole range: above that, the data are unusable."),
 ("protocole", "Typical acquisition sequence: purge the chamber with nitrogen (3 to 5 L/min for 20 min "
               "before switching on the lamp); thermostat at 20 °C; record the spectrum of the buffer "
               "alone in the same cuvette; acquire 190–260 nm, 1 nm step, 20–50 nm/min scan rate, 1 s "
               "response time, 3 to 5 accumulations; subtract the buffer spectrum; convert to mean residue "
               "molar ellipticity; deconvolute with CDSSTR, SELCON3 or CONTIN/LL through the DichroWeb "
               "server."),
 ("retenir", "Circular dichroism is the method of choice for a rapid, non-destructive check of the folding "
             "and thermal stability of a protein, in solution and at low concentration. It provides an "
             "overall secondary-structure composition, never an atomic-resolution structure: it complements, "
             "rather than replaces, crystallography and cryo-electron microscopy."),
]),

# ------------------------------------------------------------------ CHAPTER 9
(9, "SPR, methodological choice and instrumental outlook", [
 ("h3", "9.1 Surface plasmon resonance: principle"),
 ("p", "In the Kretschmann configuration, p-polarized light undergoes total internal reflection at the "
       "interface between a high-index prism and a 50 nm gold film. At a precise angle, the wave vector of "
       "the evanescent wave matches that of the surface plasmons of the metal: light energy is transferred "
       "to the free electrons and the reflected intensity collapses. This resonance angle θ_SPR depends on "
       "the refractive index of the medium within the first 200 nanometres above the gold, hence on the "
       "mass of material bound to the surface."),
 ("eq", "1 RU ≈ 10⁻⁶ refractive index unit ≈ 1 pg·mm⁻² of bound material\n"
        "Theoretical R_max = (M_analyte / M_ligand) × R_ligand × stoichiometry"),
 ("fig", "fig11_spr"),
 ("h3", "9.2 The 1:1 Langmuir kinetic model"),
 ("eq", "A + L ⇌ AL     with  d[AL]/dt = k_on·[A]·[L] − k_off·[AL]\n"
        "Association phase:  R(t) = R_eq · (1 − e^(−(k_on·C + k_off)·t))\n"
        "Dissociation phase: R(t) = R₀ · e^(−k_off·(t − t₀))\n"
        "K_D = k_off / k_on   (mol·L⁻¹)     ;     t₁/₂ = ln 2 / k_off"),
 ("p", "Global fitting adjusts all the curves obtained at different concentrations simultaneously, which "
       "strongly constrains the parameters. The quality of the fit is judged on χ² (ideally below 10% of "
       "R_max) and on the absence of systematic structure in the residuals."),
 ("tab", ("Table 9.1 — Orders of magnitude for kinetics in molecular biology",
   ["System", "k_on (M⁻¹·s⁻¹)", "k_off (s⁻¹)", "K_D", "Comment"],
   [["Antibody–antigen (high affinity)", "10⁵–10⁶", "10⁻⁴–10⁻⁵", "0.1–10 nM", "very stable complex"],
    ["Antibody–antigen (IgM, low affinity)", "10⁴–10⁵", "10⁻²", "0.1–1 µM", "multivalent avidity"],
    ["Transcription factor–specific DNA", "10⁶–10⁸", "10⁻³–10⁻¹", "1 pM–10 nM", "1D sliding along DNA"],
    ["Biotin–streptavidin", "10⁷", "10⁻⁶", "≈ 10⁻¹⁴ M", "quasi-covalent, not regenerable"],
    ["Enzyme–competitive inhibitor", "10⁵–10⁷", "10⁻³–1", "nM–µM", "K_i comparable to K_D"],
    ["Transient protein–protein (signalling)", "10⁵", "10⁻¹–1", "µM", "dynamic complex"]])),
 ("attention", "Three classic SPR artefacts: (i) the bulk shift caused by a refractive index difference "
               "between sample and running buffer — corrected by double referencing (reference channel "
               "and buffer-only injection); (ii) mass transport limitation, which underestimates k_on when "
               "the ligand density is too high — work at R_max below 100 RU and raise the flow rate to "
               "30–50 µL/min; (iii) avidity from a multivalent analyte, which produces an artificially low "
               "apparent K_D."),
 ("h3", "9.3 Decision tree: from analyte to technique"),
 ("fig", "fig12_arbre"),
 ("p", "The professional approach unfolds through five successive questions: what is the nature of the "
       "analyte? which quantity is sought (amount, structure, affinity, kinetics)? how much material is "
       "available and must the sample be recovered? which components of the matrix are likely to "
       "interfere? what accuracy and repeatability are required by the decision that will follow?"),
 ("fig", "fig13_synthese"),
 ("h3", "9.4 Instrumental outlook"),
 ("puces", [
   "Micro-volume, cuvette-free spectrophotometry: measurement on 0.5 to 2 µL held by surface tension "
   "(Nanodrop, DeNovix); optical path lengths of 0.03 to 1 mm selected automatically to cover five decades "
   "of concentration without dilution.",
   "Multimode readers: absorbance, fluorescence, luminescence, fluorescence polarization, TR-FRET and "
   "AlphaScreen® on a single instrument, in 96- to 1 536-well format, with automatic pathlength "
   "correction.",
   "Diode-array detectors coupled to UHPLC: acquisition of complete spectra at 100 Hz on peaks 2 s wide, "
   "peak purity assessed by spectral comparison — sub-2 µm columns, pressures of 1 000 to 1 500 bar.",
   "Coupling to high-resolution mass spectrometry: Orbitrap (R > 240 000, accuracy < 2 ppm) for "
   "proteomics, HR-ICP-MS for trace metals; the UV detector remains the reference quantifier upstream.",
   "Bio-layer interferometry (BLI, Octet®): an alternative to SPR without microfluidics, in plate format, "
   "less sensitive to turbid samples.",
   "Nano-DSF and microscale thermophoresis (MST): characterization of stability and affinities on a few "
   "microlitres, complementing CD and SPR.",
 ]),
 ("retenir", "No technique is universal. The laboratory professional chooses by cross-referencing the "
             "nature of the analyte, the quantity sought, the matrix and the level of accuracy required, "
             "and then documents that choice. The convergence of orthogonal methods — for example UV for "
             "purity, fluorimetry for quantity and qPCR for functionality — remains the best guarantee of "
             "reliability."),
]),
]

# =============================================================================
# TUTORIALS — PART A: 10 SYNTHESIS QUESTIONS
# =============================================================================
TD_SYNTHESE = [
 ("Justify, through an uncertainty propagation argument, the 0.2 < A < 0.8 range of validity. State what "
  "happens outside each of the two bounds.",
  "The relative error on concentration is written Δc/c = 0.4343·ΔT/(T·A) with T = 10⁻ᴬ. This function "
  "passes through a minimum obtained by setting its derivative with respect to A to zero, which gives "
  "A = 1/ln 10 = 0.4343 (T = 36.8%). For ΔT = 0.5%, the minimum error is about 1.15%. It remains below "
  "roughly 1.5 times this value over the interval [0.2, 0.8], which defines the working range. "
  "Below A = 0.2, the useful signal becomes comparable to detector noise and baseline drift: the relative "
  "error explodes (4.9% at A = 0.05). Above A = 0.8, two phenomena add up: stray light, which caps the "
  "measurable absorbance (0.1% stray light limits A to 3.0 and curves the response from A ≈ 1.5), and "
  "chemical deviations through solute–solute interactions. Course of action: dilute if A > 0.8, "
  "concentrate or lengthen the optical path if A < 0.2."),

 ("Describe the architecture of a double-beam spectrophotometer and explain why it is superior to the "
  "single-beam design. In which case does the single beam remain sufficient?",
  "The double-beam design inserts, after the monochromator, a splitting device — a rotating-mirror chopper "
  "or a semi-reflecting plate — which alternately sends the same beam towards the sample cuvette and "
  "towards the reference cuvette. The detector, or a pair of detectors, measures the I_sample/I_ref ratio "
  "in real time at a frequency of a few tens of hertz. Any variation in source intensity (lamp ageing, "
  "power supply fluctuation, thermal drift) affects both channels identically and cancels in the ratio. "
  "This architecture is essential for spectral scans (where the source intensity varies strongly with λ) "
  "and for long kinetic runs. The single beam, which is brighter (no loss at the chopper), cheaper and "
  "more sensitive, remains perfectly suited to short, single-wavelength measurements, provided the blank "
  "is repeated frequently: routine assays, OD₆₀₀, microplate readings."),

 ("A student obtains the following values on a genomic DNA sample: A₂₆₀ = 0.412; A₂₈₀ = 0.271; "
  "A₂₃₀ = 0.340; A₃₂₀ = 0.035. Analyse this sample fully and propose a course of action.",
  "Essential first step: correct all values for the A₃₂₀ baseline, which reveals abnormal turbidity "
  "(criterion: A₃₂₀ < 0.02). This gives A₂₆₀ = 0.377; A₂₈₀ = 0.236; A₂₃₀ = 0.305. "
  "Corrected ratios: A₂₆₀/A₂₈₀ = 1.60 (expected 1.8) and A₂₆₀/A₂₃₀ = 1.24 (expected 2.0–2.2). "
  "Diagnosis: a double contamination — residual protein or phenol (lowered 260/280 ratio) and chaotropic "
  "salts, EDTA or carbohydrates (strongly lowered 260/230 ratio) — against a background of suspended "
  "particles. Apparent concentration: 0.377 × 50 = 18.9 µg/mL, a value of little reliability since the "
  "contaminants also absorb at 260 nm. Course of action: centrifuge for 10 min at 12 000 g and recover "
  "the supernatant; repurify by ethanol precipitation (2.5 volumes of absolute ethanol, 0.1 volume of 3 M "
  "sodium acetate pH 5.2) followed by two washes in 70% ethanol; resuspend in TE; record the full "
  "220–350 nm spectrum again; confirm the amount by fluorimetry and the integrity by electrophoresis."),

 ("Compare Bradford, Lowry and BCA as a professional required to assay a cell lysate containing 1% Triton "
  "X-100 and 5 mM DTT. Justify the final choice.",
  "The matrix contains both a non-ionic detergent and a reducing agent, which is the most unfavourable "
  "case. Bradford is incompatible with Triton X-100, which binds Coomassie and produces substantial "
  "spurious colour; it is, however, tolerant to DTT. BCA tolerates Triton up to 5% but DTT directly "
  "reduces Cu²⁺ and generates a major false positive from 1 mM onwards. Lowry suffers from both "
  "interferences. Three strategies are then available: (i) use a \"reducing agent compatible\" BCA kit, "
  "which contains a thiol-masking agent and tolerates up to 50 mM DTT; (ii) remove the interferents by "
  "acid precipitation (10% trichloroacetic acid or deoxycholate/TCA), resuspend the pellet in 0.1 M NaOH "
  "and then run a conventional BCA assay; (iii) dilute the sample 20-fold to bring DTT below the "
  "threshold, provided the protein remains measurable. In every case the standard series must be prepared "
  "in the exact sample buffer (matrix matching) and a protein-free matrix blank must be measured. The "
  "recommended choice is TCA precipitation followed by BCA: it is the most robust and most universal "
  "solution."),

 ("Explain why fluorimetry is 100 to 1 000 times more sensitive than absorptiometry, and state the "
  "conditions that must be met to benefit from this advantage.",
  "In absorption, one measures a small difference between two large numbers (I₀ and I): at A = 0.001, a "
  "variation of 0.23% of the incident intensity must be detected, which source noise makes difficult. In "
  "fluorescence, detection takes place at 90° to the excitation beam and at a different wavelength: the "
  "signal appears against a theoretically dark background, and photomultiplier amplification (gain 10⁶) "
  "allows a few photons to be counted. The conditions to be met are: a very dilute sample (A < 0.05) to "
  "remain in the linear range and avoid the inner filter effect; a fluorophore of high brightness ε·Φ_F; "
  "a sufficient Stokes shift and good filters to reject Rayleigh and Raman scattering; the absence of "
  "quenchers (dissolved oxygen, iodide ions, heavy metals); a quartz cuvette with four polished faces; "
  "thermostatting, since Φ_F typically falls by 1 to 2% per degree; and finally, limited exposure time to "
  "avoid photobleaching."),

 ("State the four conditions necessary for FRET and detail the experimental controls that are essential "
  "before publishing a protein–protein interaction demonstrated by FRET.",
  "Conditions: (1) overlap of the donor emission spectrum and the acceptor absorption spectrum, quantified "
  "by the integral J(λ); (2) a distance r below about 10 nm, the efficiency varying as R₀⁶/(R₀⁶+r⁶); "
  "(3) a favourable orientation of the transition dipoles, described by κ² between 0 and 4 (value 2/3 in "
  "the isotropic regime); (4) a sufficient donor quantum yield and the absence of fast competing decay. "
  "Essential controls: donor alone and acceptor alone, to measure and correct spectral bleed-through; a "
  "donor–linker–acceptor fusion construct as a positive control defining the maximal accessible FRET; a "
  "co-expressed non-interacting pair as a negative control; titration of the donor/acceptor ratio, since "
  "genuine FRET should saturate whereas stochastic proximity FRET increases linearly with acceptor "
  "density; validation by a second modality (acceptor photobleaching or FLIM, which is insensitive to "
  "concentrations); and finally confirmation by an orthogonal non-optical method such as "
  "co-immunoprecipitation, SPR or the two-hybrid assay."),

 ("From a circular dichroism spectrum showing two marked minima at 208 and 222 nm and a maximum at "
  "192 nm, characterize the protein. How is its Tm determined experimentally and what does it mean "
  "thermodynamically?",
  "This triad is the canonical signature of the α-helix: the doublet of minima at 208 nm (perpendicular "
  "π→π* component) and 222 nm (n→π* transition), accompanied by a strong positive maximum near 192 nm. A "
  "mean residue molar ellipticity close to −33 000 deg·cm²·dmol⁻¹ at 222 nm indicates an essentially "
  "helical protein; the percentage helicity is estimated from the ratio of the observed value to −33 000. "
  "A [θ]₂₂₂/[θ]₂₀₈ ratio close to 1 further suggests a coiled-coil assembly. "
  "Determination of the Tm: [θ]₂₂₂ is followed as a function of temperature (typically 20 to 95 °C, "
  "1 °C/min, sealed 1 mm cuvette), the signal is normalized between the native and unfolded baselines to "
  "obtain the unfolded fraction f_U, and a two-state sigmoid is fitted. The Tm is the temperature at which "
  "f_U = 0.5. Thermodynamically, at that temperature the equilibrium constant K = f_U/(1−f_U) equals 1, so "
  "ΔG° = −RT ln K = 0: the native and unfolded states are equally probable. Van 't Hoff analysis of the "
  "slope at the inflection point gives access to ΔH_vH. Reversibility must always be checked by a cooling "
  "cycle: an irreversible transition (aggregation) invalidates the thermodynamic treatment, and the Tm can "
  "then only be described as an apparent temperature."),

 ("An SPR sensorgram shows very fast association followed by near-zero dissociation and impossible "
  "regeneration. Analyse the possible causes and propose solutions.",
  "Near-zero dissociation corresponds to a k_off below 10⁻⁵ s⁻¹, hence an extremely stable complex "
  "(t₁/₂ greater than 19 h). Three hypotheses must be discussed. First: the affinity is genuinely very "
  "high, as for a biotin–streptavidin pair; the dissociation kinetics are then not measurable within the "
  "observation window and only an equilibrium K_D from steady-state titration can be estimated. Second: an "
  "avidity artefact — a multivalent analyte (bivalent IgG, aggregate) binds several ligands, and "
  "simultaneous release of all sites is highly improbable; solution: reverse the orientation of the pair "
  "by immobilizing the analyte, use a monovalent Fab fragment, or reduce the ligand density so that R_max "
  "is below 50 RU. Third: non-specific binding to the dextran matrix or to the gold surface; solution: add "
  "0.05% P20 surfactant, increase the ionic strength, block with ethanolamine and above all subtract the "
  "reference channel signal. For regeneration, increasingly harsh conditions are tested stepwise "
  "(glycine-HCl pH 2.5 then 2.0 then 1.5; 10–50 mM NaOH; 1–2 M NaCl; 50% ethylene glycol), checking after "
  "each cycle that more than 90% of the ligand binding capacity is retained. If no condition is "
  "acceptable, one switches to single-cycle kinetics, which injects increasing concentrations without "
  "intermediate regeneration."),

 ("Build the decision tree for choosing a spectral technique to: (a) assay 200 µL of a chromatography "
  "eluate that must be preserved; (b) check the folding of a recombinant protein; (c) measure the affinity "
  "of a monoclonal antibody for its antigen.",
  "(a) Eluate to be preserved: the dominant constraint is non-destructiveness. A₂₈₀ is measured in a "
  "quartz microcuvette, the sample being recovered in full; the coefficient ε₂₈₀ is calculated from the "
  "sequence (Edelhoch relation, ProtParam tool); A₂₆₀/A₂₈₀ is checked to detect nucleic acid contamination "
  "and, where appropriate, the Warburg–Christian correction is applied. If the protein lacks tryptophan "
  "and tyrosine, one falls back on a colorimetric assay, sacrificing a minimal aliquot. (b) Folding: "
  "far-UV circular dichroism (190–260 nm), at 0.1–0.3 mg/mL in 10 mM phosphate buffer, 1 mm cuvette; the "
  "spectrum obtained is compared with that of the reference protein and the secondary-structure content is "
  "deconvoluted; a melting curve followed at 222 nm provides the thermal stability, and intrinsic "
  "tryptophan fluorescence completes the information on the tertiary environment. (c) Antibody–antigen "
  "affinity: label-free SPR, with the antigen immobilized by amine coupling on a low-density CM5 chip and "
  "the Fab injected as a concentration series around the expected K_D; k_on, k_off and K_D are obtained by "
  "global fitting to the 1:1 model. The alternative in the absence of SPR is BLI; for a simple equilibrium "
  "constant, a competitive ELISA or fluorescence polarization is sufficient, but neither gives access to "
  "the kinetics."),

 ("Critically discuss the contribution and the limitations of modern instrumental developments "
  "(micro-volume spectrophotometers, UHPLC-DAD, Orbitrap, HR-ICP-MS) relative to the classical spectral "
  "methods of this module.",
  "Micro-volume spectrophotometers have eliminated dilutions and make it possible to assay 1 µL with five "
  "decades of dynamic range thanks to variable optical paths from 0.03 to 1 mm; in return, repeatability "
  "depends strongly on the surface tension of the loading, on cleaning between samples and on "
  "evaporation, and the absence of a tracked blank imposes strict discipline. UHPLC-DAD adds the "
  "separative dimension that spectrophotometry sorely lacks: sub-2 µm columns and pressures of 1 000 to "
  "1 500 bar produce peaks 1 to 3 s wide, over which a diode array acquires complete spectra at 100 Hz, "
  "allowing the chromatographic purity of a peak to be assessed; cost, sensitivity to particles and the "
  "need for a UV-transparent mobile phase are its limitations. The Orbitrap delivers a resolution above "
  "240 000 and a mass accuracy better than 2 ppm, turning protein identification into a near-absolute "
  "measurement, but its cost, maintenance and the complexity of the bioinformatic processing confine it to "
  "core facilities. HR-ICP-MS reaches sub-ppt levels for trace metals and resolves polyatomic "
  "interferences, which no molecular method can do. It must be stressed, however, that these techniques do "
  "not replace spectrophotometry: they complement it. The A₂₆₀ assay remains the first-line check before "
  "any sequencing, and UV quantification remains the reference detector upstream of hyphenated methods. "
  "Professional competence lies in knowing when a simple method suffices and when it must be confirmed by "
  "an orthogonal method."),
]

# =============================================================================
# TUTORIALS — PART B: 10 CALCULATION EXERCISES (question, data, worked solution)
# =============================================================================
TD_EXOS = [
 ("Exercise 1 — Direct application of the Beer–Lambert law",
  "A NADH solution is measured at 340 nm in a 1.00 cm cuvette: A = 0.624. The molar absorption "
  "coefficient of NADH at 340 nm is ε = 6 220 L·mol⁻¹·cm⁻¹.\n"
  "a) Calculate the molar concentration.\n"
  "b) Express the result in mg/L (M = 663.4 g·mol⁻¹).\n"
  "c) Is the measurement made within the range of validity? Justify.",
  "a) c = A/(ε·ℓ) = 0.624 / (6 220 × 1.00) = 1.003 × 10⁻⁴ mol·L⁻¹ ≈ 100.3 µmol·L⁻¹.\n"
  "b) C = c × M = 1.003 × 10⁻⁴ × 663.4 = 6.66 × 10⁻² g·L⁻¹ = 66.6 mg·L⁻¹.\n"
  "c) A = 0.624 lies in the interval [0.2, 0.8]: the measurement is in the optimal range. With a "
  "transmittance uncertainty ΔT = 0.5%, the relative error is Δc/c = 0.4343 × 0.005/(10^(−0.624) × "
  "0.624) = 1.21%, i.e. c = (100.3 ± 1.2) µmol·L⁻¹. The measurement can therefore be used without "
  "dilution."),

 ("Exercise 2 — Dilution required to enter the range of validity",
  "A stock solution of a dye gives A = 2.45 at 550 nm in a 1.00 cm cuvette.\n"
  "a) Why is this value unusable?\n"
  "b) What dilution factor should be applied to obtain A ≈ 0.5?\n"
  "c) Describe the preparation in a 25.0 mL volumetric flask.\n"
  "d) After dilution, A = 0.478 is read. Calculate A for the stock solution and the discrepancy with the "
  "predicted value.",
  "a) At A = 2.45, the transmittance is T = 10⁻²·⁴⁵ = 0.35%. The transmitted flux is of the same order as "
  "typical stray light (0.05–0.1%), which causes a negative deviation; moreover the relative photometric "
  "error exceeds 8%.\n"
  "b) Dilution factor d = A_measured/A_target = 2.45/0.5 = 4.9 → d = 5 is chosen (one-in-five dilution).\n"
  "c) Draw 5.00 mL of stock solution with a class A volumetric pipette, transfer to a 25.0 mL volumetric "
  "flask, make up to the mark with the solvent, stopper and homogenize by twenty inversions. The volume "
  "taken should be checked by weighing if the required accuracy is better than 1%.\n"
  "d) A_stock = A_diluted × d = 0.478 × 5 = 2.390. The discrepancy with the direct reading (2.45) is "
  "(2.45−2.39)/2.39 = 2.5%, consistent with a negative deviation on the direct measurement: the value "
  "2.390 obtained after dilution is the reliable one."),

 ("Exercise 3 — Quantification of a genomic DNA and material balance",
  "A genomic DNA extract is diluted 1/50 in TE and then measured: A₂₆₀ = 0.285; A₂₈₀ = 0.152; "
  "A₂₃₀ = 0.141; A₃₂₀ = 0.004. Final volume of the extract: 120 µL.\n"
  "a) Correct for the baseline and calculate both ratios.\n"
  "b) Calculate the concentration in ng/µL and the total amount of DNA.\n"
  "c) A PCR requires 50 ng of DNA in 25 µL. What volume should be taken?\n"
  "d) Sequencing requires 1 µg in a maximum of 20 µL. Is the constraint satisfied?",
  "a) A₃₂₀ = 0.004 < 0.02: turbidity is negligible, the correction is marginal but is applied for rigour. "
  "A₂₆₀ = 0.281; A₂₈₀ = 0.148; A₂₃₀ = 0.137.\n"
  "   A₂₆₀/A₂₈₀ = 0.281/0.148 = 1.90 (slightly above 1.8: possible trace of RNA, acceptable).\n"
  "   A₂₆₀/A₂₃₀ = 0.281/0.137 = 2.05 (within the 2.0–2.2 range: no salts or solvents).\n"
  "b) C = A₂₆₀ × 50 × d = 0.281 × 50 × 50 = 702.5 µg/mL = 702.5 ng/µL.\n"
  "   Total amount = 702.5 × 120 = 84 300 ng = 84.3 µg.\n"
  "c) V = 50 ng / 702.5 ng·µL⁻¹ = 0.071 µL. This volume cannot be pipetted: an intermediate dilution must "
  "be prepared, for example 1/100 (7.03 ng/µL) and then 7.1 µL taken, or 1/10 (70.25 ng/µL) and then "
  "0.71 µL taken — the first option is preferable for trueness.\n"
  "d) For 1 µg, 1 000/702.5 = 1.42 µL is needed, well below 20 µL: the constraint is amply satisfied. The "
  "volume will be made up to 20 µL with elution buffer."),

 ("Exercise 4 — Calibration line, regression and detection limits",
  "BSA standard series in Bradford (micro format, ℓ = 1 cm):\n"
  "C (µg/mL):  0; 2.5; 5.0; 7.5; 10.0; 15.0; 20.0\n"
  "A₅₉₅     :  0.000; 0.118; 0.240; 0.355; 0.470; 0.690; 0.882\n"
  "a) Determine the slope, the intercept and the coefficient of determination.\n"
  "b) A sample diluted 1/20 gives A₅₉₅ = 0.412. Calculate the concentration of the original sample.\n"
  "c) Calculate the limit of detection and the limit of quantification.\n"
  "d) What should be done if the sample gave A₅₉₅ = 1.05?",
  "a) Means: C̄ = 8.571 µg/mL; Ā = 0.3936. We compute Σ(Cᵢ−C̄)(Aᵢ−Ā) = 14.404 and Σ(Cᵢ−C̄)² = 326.79.\n"
  "   slope a = 14.404/326.79 = 0.04408 mL·µg⁻¹; intercept b = 0.3936 − 0.04408 × 8.571 = 0.0158.\n"
  "   Equation: A₅₉₅ = 0.04408 × C + 0.0158, with R² = 0.9993.\n"
  "b) C_diluted = (0.412 − 0.0158)/0.04408 = 8.99 µg/mL. C_original = 8.99 × 20 = 179.8 µg/mL ≈ 0.18 mg/mL.\n"
  "c) The residual standard deviation computed over the 7 points is s_y/x ≈ 0.0089.\n"
  "   LOD = 3.3 × s_y/x / a = 3.3 × 0.0089/0.04408 = 0.67 µg/mL.\n"
  "   LOQ = 10 × s_y/x / a = 2.02 µg/mL.\n"
  "d) A = 1.05 lies beyond the highest standard (0.882): the value is out of range and the Bradford "
  "response is notoriously non-linear in that region. The sample must either be diluted further (for "
  "example 1/40) to bring A towards 0.5, or the calibration range must be extended — extrapolation is "
  "prohibited."),

 ("Exercise 5 — Molar absorption coefficient of a protein (Edelhoch method)",
  "A recombinant protein of 45 200 g·mol⁻¹ contains 4 tryptophans, 11 tyrosines and 3 disulfide "
  "bridges.\n"
  "a) Calculate ε₂₈₀ (Trp: 5 500; Tyr: 1 490; cystine: 125 L·mol⁻¹·cm⁻¹).\n"
  "b) Calculate the specific absorbance A¹%₁cm.\n"
  "c) A solution gives A₂₈₀ = 0.538 in a 1 cm cuvette. Calculate the concentration in mg/mL and in "
  "µmol/L.\n"
  "d) The same solution gives A₂₆₀ = 0.384. Apply the Warburg–Christian correction and conclude.",
  "a) ε₂₈₀ = 4 × 5 500 + 11 × 1 490 + 3 × 125 = 22 000 + 16 390 + 375 = 38 765 L·mol⁻¹·cm⁻¹.\n"
  "b) A¹%₁cm = ε × 10 / M = 38 765 × 10 / 45 200 = 8.58. A 1 mg/mL solution therefore gives A₂₈₀ = 0.858.\n"
  "c) C = A/A¹%₁cm(per mg/mL) = 0.538/0.858 = 0.627 mg/mL.\n"
  "   c = A/(ε·ℓ) = 0.538/38 765 = 1.388 × 10⁻⁵ mol·L⁻¹ = 13.9 µmol·L⁻¹.\n"
  "d) A₂₆₀/A₂₈₀ = 0.384/0.538 = 0.714. For a pure protein this ratio should be close to 0.55; its high "
  "value signals contamination by nucleic acids.\n"
  "   Warburg–Christian: [Protein] = 1.55 × A₂₈₀ − 0.76 × A₂₆₀ = 1.55 × 0.538 − 0.76 × 0.384 = "
  "0.834 − 0.292 = 0.542 mg/mL.\n"
  "   The discrepancy with the naive estimate (0.627 mg/mL) is 14%: the contamination was overestimating "
  "the concentration. Conclusion: repurify (benzonase treatment or ion-exchange chromatography) and "
  "confirm by BCA."),

 ("Exercise 6 — Enzyme kinetics monitored by spectrophotometry",
  "The activity of a lactate dehydrogenase is followed through the disappearance of NADH at 340 nm "
  "(ε = 6 220 L·mol⁻¹·cm⁻¹, ℓ = 1 cm). Reaction volume: 1.00 mL, including 20 µL of enzyme extract at "
  "0.85 mg/mL of protein. The initial slope is ΔA/Δt = −0.152 min⁻¹.\n"
  "a) Calculate the initial rate in µmol·L⁻¹·min⁻¹.\n"
  "b) Calculate the activity in international units (1 IU = 1 µmol of substrate converted per minute).\n"
  "c) Calculate the specific activity in IU/mg.\n"
  "d) Express the activity in katal.",
  "a) v = |ΔA/Δt| / (ε·ℓ) = 0.152 / 6 220 = 2.444 × 10⁻⁵ mol·L⁻¹·min⁻¹ = 24.44 µmol·L⁻¹·min⁻¹.\n"
  "b) In 1.00 mL = 1.00 × 10⁻³ L: n = 24.44 × 10⁻³ = 2.444 × 10⁻² µmol per minute.\n"
  "   Activity of the test portion = 0.02444 IU.\n"
  "c) Mass of protein in the cuvette = 20 µL × 0.85 mg/mL = 0.017 mg.\n"
  "   Specific activity = 0.02444/0.017 = 1.44 IU/mg.\n"
  "d) 1 kat = 1 mol·s⁻¹, so 1 IU = 1 µmol/min = 1.667 × 10⁻⁸ kat.\n"
  "   Activity = 0.02444 × 1.667 × 10⁻⁸ = 4.07 × 10⁻¹⁰ kat = 0.407 nkat.\n"
  "   Note: the slope must be measured over the strictly linear portion of the trace, before more than "
  "10% of the substrate has been consumed."),

 ("Exercise 7 — Analysis of a two-component mixture",
  "A mixture of two chromophores X and Y is measured in a 1.00 cm cuvette:\n"
  "A(340 nm) = 0.585; A(410 nm) = 0.342.\n"
  "Coefficients (L·mol⁻¹·cm⁻¹): ε_X(340) = 6 200; ε_X(410) = 1 100; ε_Y(340) = 2 400; ε_Y(410) = 8 900.\n"
  "a) Write the system of equations.\n"
  "b) Solve it by Cramer's rule.\n"
  "c) Discuss the conditioning of the system.",
  "a) 0.585 = 6 200·c_X + 2 400·c_Y   (at 340 nm)\n"
  "   0.342 = 1 100·c_X + 8 900·c_Y   (at 410 nm)\n"
  "b) Determinant D = 6 200 × 8 900 − 2 400 × 1 100 = 55 180 000 − 2 640 000 = 5.254 × 10⁷.\n"
  "   D_X = 0.585 × 8 900 − 2 400 × 0.342 = 5 206.5 − 820.8 = 4 385.7 → c_X = 4 385.7/5.254×10⁷ = "
  "8.347 × 10⁻⁵ mol·L⁻¹ = 83.5 µmol·L⁻¹.\n"
  "   D_Y = 6 200 × 0.342 − 0.585 × 1 100 = 2 120.4 − 643.5 = 1 476.9 → c_Y = 1 476.9/5.254×10⁷ = "
  "2.811 × 10⁻⁵ mol·L⁻¹ = 28.1 µmol·L⁻¹.\n"
  "   Check: A(340) = 6 200 × 8.347×10⁻⁵ + 2 400 × 2.811×10⁻⁵ = 0.5175 + 0.0675 = 0.585 ✓\n"
  "c) The determinant is large compared with the product of the cross terms, which reflects well separated "
  "spectra: the system is well conditioned and the amplification of measurement errors remains moderate. "
  "If the two spectra were similar (D close to 0), a 1% error on A would translate into an error of "
  "several tens of percent on the concentrations. Practical rule: choose the wavelengths at the respective "
  "maxima of the two species."),

 ("Exercise 8 — FRET efficiency and donor–acceptor distance",
  "A CFP/YFP pair (R₀ = 4.9 nm) is used to probe a conformational change. The lifetime of the donor alone "
  "is τ_D = 2.60 ns; in the presence of the acceptor, τ_DA = 1.45 ns.\n"
  "a) Calculate the transfer efficiency.\n"
  "b) Deduce the donor–acceptor distance.\n"
  "c) After addition of a ligand, τ_DA rises to 2.10 ns. Calculate the new distance and conclude.\n"
  "d) What would the efficiency be if the distance reached 10 nm?",
  "a) E = 1 − τ_DA/τ_D = 1 − 1.45/2.60 = 1 − 0.5577 = 0.442, i.e. 44.2%.\n"
  "b) From E = R₀⁶/(R₀⁶+r⁶) we get r = R₀ × ((1−E)/E)^(1/6) = 4.9 × (0.558/0.442)^(1/6) = "
  "4.9 × (1.262)^(0.1667) = 4.9 × 1.0397 = 5.09 nm.\n"
  "c) E' = 1 − 2.10/2.60 = 0.192. r' = 4.9 × (0.808/0.192)^(1/6) = 4.9 × (4.208)^(0.1667) = "
  "4.9 × 1.2686 = 6.22 nm.\n"
  "   Ligand binding moves the two fluorophores apart from 5.09 to 6.22 nm, an increase of 1.13 nm: the "
  "sensor adopts a more open conformation. The fact that the measurement relies on lifetimes (FLIM) rather "
  "than intensities makes it independent of local concentrations and of spectral bleed-through.\n"
  "d) At r = 10 nm: E = 4.9⁶/(4.9⁶ + 10⁶) = 13 841/(13 841 + 1 000 000) = 0.0137, i.e. 1.4%. In practice "
  "this value lies within the measurement noise, which justifies the commonly accepted 10 nm limit."),

 ("Exercise 9 — Interpretation of an SPR sensorgram",
  "An antibody–antigen interaction is analysed by SPR. The fits give k_on = 3.4 × 10⁵ M⁻¹·s⁻¹ and "
  "k_off = 2.7 × 10⁻⁴ s⁻¹.\n"
  "a) Calculate the K_D and express it in nM.\n"
  "b) Calculate the half-life of the complex.\n"
  "c) For an injection at 50 nM, calculate the observed rate constant k_obs and the time needed to reach "
  "95% of steady state.\n"
  "d) The immobilized ligand (150 kDa) gives R_ligand = 1 200 RU. Calculate the theoretical R_max for a "
  "25 kDa analyte at 1:1 stoichiometry and comment.",
  "a) K_D = k_off/k_on = 2.7 × 10⁻⁴ / 3.4 × 10⁵ = 7.94 × 10⁻¹⁰ mol·L⁻¹ = 0.79 nM. This is a high-affinity "
  "interaction, typical of a mature monoclonal antibody.\n"
  "b) t₁/₂ = ln 2 / k_off = 0.693/2.7 × 10⁻⁴ = 2 567 s ≈ 42.8 min.\n"
  "c) k_obs = k_on·C + k_off = 3.4 × 10⁵ × 5.0 × 10⁻⁸ + 2.7 × 10⁻⁴ = 1.70 × 10⁻² + 2.7 × 10⁻⁴ = "
  "1.727 × 10⁻² s⁻¹.\n"
  "   To reach 95%: t = 3/k_obs = 3/1.727 × 10⁻² = 174 s ≈ 2.9 min. The injection must therefore last at "
  "least 3 min to approach equilibrium.\n"
  "d) R_max = (M_analyte/M_ligand) × R_ligand × n = (25/150) × 1 200 × 1 = 200 RU. This value is above the "
  "recommended threshold of 100 RU: the ligand density is too high and exposes the experiment to mass "
  "transport limitation, which would underestimate k_on. The immobilization density should be reduced by a "
  "factor of two or three and the flow rate raised to 30–50 µL/min."),

 ("Exercise 10 — Circular dichroism: molar ellipticity and melting curve",
  "A protein of 18 500 g·mol⁻¹ comprising 168 residues is studied at 0.150 mg/mL in a 1.0 mm cuvette. The "
  "signal measured at 222 nm is θ = −18.4 mdeg.\n"
  "a) Calculate the mean residue weight (MRW).\n"
  "b) Calculate the mean residue molar ellipticity.\n"
  "c) Estimate the percentage helicity.\n"
  "d) During melting, [θ]₂₂₂ goes from −21 500 (native) to −3 000 (unfolded). At 62 °C, −12 250 is "
  "measured. Calculate f_U, K and ΔG° at this temperature.",
  "a) MRW = M/(n − 1) = 18 500/167 = 110.8 g·mol⁻¹ per residue — consistent with the usual average of "
  "110.\n"
  "b) [θ]_MRW = (θ × MRW)/(10 × ℓ × c) with θ in mdeg, ℓ in cm and c in g/mL:\n"
  "   [θ] = (−18.4 × 110.8)/(10 × 0.10 × 1.50 × 10⁻⁴) = −2 038.7/1.50 × 10⁻⁴ = "
  "−1.359 × 10⁷ mdeg·cm²·dmol⁻¹ ... mind the units: expressing θ in degrees (−0.0184 deg) gives "
  "[θ] = (−0.0184 × 110.8)/(10 × 0.10 × 1.50 × 10⁻⁴) = −2.0387/1.50 × 10⁻⁴ = "
  "−13 591 deg·cm²·dmol⁻¹.\n"
  "c) % helix ≈ ([θ]₂₂₂/−33 000) × 100 = (−13 591/−33 000) × 100 = 41.2%. Applying the chain-length "
  "correction [θ]_max = −39 500 × (1 − 2.57/n) = −39 500 × (1 − 0.0153) = −38 895 gives 35.0%: a helicity "
  "between 35 and 41% should be reported.\n"
  "d) f_U = ([θ]_obs − [θ]_N)/([θ]_U − [θ]_N) = (−12 250 + 21 500)/(−3 000 + 21 500) = 9 250/18 500 = "
  "0.500.\n"
  "   f_U = 0.5 exactly: 62 °C is therefore the Tm of the protein. K = f_U/(1−f_U) = 1 and "
  "ΔG° = −RT ln K = −8.314 × 335.15 × ln 1 = 0 J·mol⁻¹.\n"
  "   This result illustrates the thermodynamic definition of the Tm: the temperature at which the native "
  "and unfolded states are equally probable."),
]

# =============================================================================
# TUTORIALS — PART C: 20 MCQ ITEMS (5 options, exactly 1 correct)
# index of the correct answer = 0-based
# =============================================================================
QCM = [
 ("In the Beer–Lambert law A = ε·ℓ·c, the coefficient ε depends on:",
  ["wavelength, solvent, pH and temperature",
   "the concentration of the analyte only",
   "the optical path length of the cuvette only",
   "the intensity of the light source",
   "the total volume of the solution"], 0,
  "ε is an intrinsic property of the absorbing species at a given wavelength; it varies with solvent, pH "
  "(protonated/deprotonated form) and temperature, but never with c, ℓ or I₀."),

 ("The theoretical photometric optimum corresponds to an absorbance of:",
  ["0.434 (T = 36.8%)", "0.100 (T = 79.4%)", "1.000 (T = 10%)", "0.200 (T = 63.1%)",
   "2.000 (T = 1%)"], 0,
  "Minimizing Δc/c = 0.4343·ΔT/(T·A) gives A = 1/ln 10 = 0.4343, i.e. T = 1/e = 36.8%."),

 ("A polystyrene cuvette cannot be used for a DNA assay at 260 nm because:",
  ["polystyrene absorbs strongly below 340 nm",
   "polystyrene reacts chemically with DNA",
   "its optical path length is not 1 cm",
   "it scatters visible light",
   "it is incompatible with Tris buffers"], 0,
  "The transparency of polystyrene begins around 340 nm; at 260 nm its own absorbance exceeds 2. Quartz "
  "(190–2 500 nm) is mandatory in the UV."),

 ("An A₂₆₀/A₂₃₀ ratio of 0.95 on a DNA extract most probably indicates:",
  ["contamination by chaotropic salts, EDTA or phenol",
   "DNA of very high purity",
   "protein contamination only",
   "complete degradation of the DNA",
   "a wavelength error of the instrument"], 0,
  "The expected A₂₆₀/A₂₃₀ ratio is 2.0 to 2.2. A value below 1.8 reflects the presence of compounds "
  "absorbing at 230 nm: guanidine, EDTA, carbohydrates, phenol, TRIzol®."),

 ("The conversion factor used for RNA at 260 nm is:",
  ["40 µg·mL⁻¹ for A₂₆₀ = 1", "50 µg·mL⁻¹", "33 µg·mL⁻¹", "20 µg·mL⁻¹", "100 µg·mL⁻¹"], 0,
  "The factors to remember: double-stranded DNA 50, single-stranded DNA and oligonucleotides 33, RNA "
  "40 µg·mL⁻¹ for unit absorbance over 1 cm."),

 ("The Bradford method is incompatible with:",
  ["detergents such as SDS and Triton X-100",
   "dithiothreitol (DTT)", "EDTA", "β-mercaptoethanol", "sodium chloride"], 0,
  "Detergents bind Coomassie G-250 and cause spurious colour from 0.01% SDS onwards. Bradford, by "
  "contrast, tolerates reducing agents and EDTA perfectly well."),

 ("To assay a protein in a buffer containing 2% SDS, the method of choice is:",
  ["BCA", "Bradford", "absorbance at 280 nm", "Lowry", "OD₆₀₀ measurement"], 0,
  "BCA tolerates SDS up to 5%, Triton X-100 and 6 M urea. Reducing agents, however, must be watched, since "
  "they directly reduce Cu²⁺."),

 ("The ε₂₈₀ coefficients of tryptophan and tyrosine are respectively:",
  ["5 500 and 1 490 L·mol⁻¹·cm⁻¹", "1 490 and 5 500 L·mol⁻¹·cm⁻¹", "6 220 and 125 L·mol⁻¹·cm⁻¹",
   "15 400 and 9 600 L·mol⁻¹·cm⁻¹", "33 000 and 18 000 L·mol⁻¹·cm⁻¹"], 0,
  "Values from the Edelhoch–Pace relation: Trp 5 500, Tyr 1 490 and cystine 125 L·mol⁻¹·cm⁻¹ at 280 nm in "
  "6 M guanidinium chloride."),

 ("Kasha's rule states that:",
  ["fluorescence emission always originates from the lowest vibrational level of S₁",
   "fluorescence always occurs at a shorter wavelength than the excitation",
   "the quantum yield is always equal to 1",
   "the fluorescence lifetime is independent of temperature",
   "fluorescence intensity is proportional to absorbance whatever its value"], 0,
  "Major practical consequence: the emission spectrum does not depend on the excitation wavelength chosen; "
  "only its intensity does."),

 ("The Stokes shift corresponds to:",
  ["the gap between the excitation and emission maxima, due to vibrational relaxation",
   "the loss of signal through photobleaching",
   "fluorescence quenching by dissolved oxygen",
   "Raman scattering by the solvent",
   "the difference between absorbance and transmittance"], 0,
  "Energy dissipated vibrationally before emission means that λ_em > λ_ex. A large shift makes optical "
  "separation by filters easier."),

 ("The excitation/emission pair of DAPI is approximately:",
  ["358 / 461 nm", "495 / 519 nm", "488 / 507 nm", "518 / 605 nm", "587 / 610 nm"], 0,
  "358/461 nm for DAPI (blue); 495/519 for FITC; 488/507 for EGFP; 518/605 for ethidium bromide; 587/610 "
  "for mCherry."),

 ("The inner filter effect in fluorimetry manifests itself as:",
  ["a curvature and then a decrease of the signal as concentration increases",
   "a blue shift of the emission maximum",
   "an unlimited linear increase of the signal",
   "the disappearance of the Stokes shift",
   "an increase of the quantum yield"], 0,
  "Absorption of the excitation beam by the front layers (primary filter) and then re-absorption of the "
  "emission (secondary filter) reduce the signal. Rule: work at A < 0.05."),

 ("The efficiency of FRET depends on distance according to a law in:",
  ["r⁻⁶", "r⁻¹", "r⁻²", "r⁻³", "e⁻ʳ"], 0,
  "E = R₀⁶/(R₀⁶ + r⁶). This sixth-power dependence gives FRET its extreme sensitivity in the 2–10 nm "
  "window."),

 ("The Förster radius R₀ is defined as the distance at which:",
  ["the transfer efficiency is 50%", "the transfer efficiency is 100%",
   "transfer becomes zero", "the donor stops absorbing",
   "the donor and acceptor spectra cross"], 0,
  "By definition E(R₀) = 0.5. R₀ is typically 2 to 9 nm and depends on κ², n, Φ_D and the overlap integral "
  "J(λ)."),

 ("A circular dichroism spectrum with two minima at 208 and 222 nm is characteristic of:",
  ["an α-helical structure", "an antiparallel β-sheet", "a random coil",
   "a polyproline II helix", "a B-form nucleic acid"], 0,
  "The 208/222 nm doublet with a positive maximum at 192 nm is the canonical signature of the α-helix; a "
  "β-sheet gives a single minimum near 217–218 nm."),

 ("In far-UV circular dichroism, the recommended buffer is:",
  ["10 mM sodium phosphate", "50 mM Tris-HCl", "100 mM HEPES",
   "phosphate-buffered saline (PBS) with 150 mM NaCl", "100 mM carbonate buffer"], 0,
  "Tris, HEPES and above all chloride ions absorb strongly below 200 nm and saturate the detector "
  "(HT > 600 V). Weakly concentrated phosphate is transparent."),

 ("At the melting point Tm of a protein:",
  ["f_U = 0.5, K = 1 and ΔG° = 0", "f_U = 1 and ΔG° is maximal", "f_U = 0 and K = 0",
   "ΔH = 0 and ΔS = 0", "the ellipticity at 222 nm is zero"], 0,
  "The Tm is by definition the temperature at which the native and unfolded states are equally probable, "
  "hence K = 1 and ΔG° = −RT ln 1 = 0."),

 ("In SPR, a response of 1 RU corresponds approximately to:",
  ["1 pg·mm⁻² of material bound to the surface", "1 ng·mm⁻²", "1 µg·mm⁻²",
   "1 molecule per µm²", "a 1% change in the resonance angle"], 0,
  "1 RU ≈ 10⁻⁶ refractive index unit ≈ 1 pg·mm⁻². This equivalence makes it possible to estimate the "
  "stoichiometry of a complex."),

 ("The equilibrium dissociation constant in SPR is calculated as:",
  ["K_D = k_off/k_on", "K_D = k_on/k_off", "K_D = k_on × k_off", "K_D = ln 2/k_off",
   "K_D = R_max/R_eq"], 0,
  "K_D = k_off/k_on, expressed in mol·L⁻¹. Note that K_A = 1/K_D. The half-life of the complex, for its "
  "part, is ln 2/k_off."),

 ("To quantify 5 ng/µL of double-stranded DNA in a lysate containing free nucleotides, the most "
  "appropriate method is:",
  ["fluorimetry with a dsDNA-specific intercalator (PicoGreen, Qubit™)",
   "measurement of A₂₆₀ with a cuvette spectrophotometer",
   "measurement of A₂₈₀", "the BCA assay", "circular dichroism"], 0,
  "Absorbance at 260 nm counts DNA, RNA and free nucleotides indiscriminately, and its limit of detection "
  "(2 ng/µL) is too close to the target value. Fluorescent intercalators are specific for the duplex and "
  "reach down to 0.01 ng/µL."),
]

BAREME_QCM = ("MCQ marking scheme: 20 single-answer questions. Correct answer: +1 point. Wrong answer: "
              "−0.25 point (guessing penalty). No answer: 0 point. Floor mark set at 0. The MCQ mark is "
              "rescaled to 20. Recommended duration: 30 minutes, i.e. 90 seconds per question. Documents "
              "and programmable calculators are not allowed; a simple calculator is tolerated.")

BAREME_TD = [
 ("Part A — Synthesis questions", "10 questions × 2 points", "20 points",
  "Scientific accuracy 50% · structure and rigour of the argument 30% · use of standardized vocabulary "
  "and SI units 20%."),
 ("Part B — Calculation exercises", "10 exercises × 4 points", "40 points",
  "Symbolic formula stated 1 pt · numerical application with units 1.5 pt · significant figures and "
  "rounding 0.5 pt · critical interpretation of the result 1 pt. Any numerical value without a unit is "
  "penalized by 0.5 pt."),
 ("Part C — MCQ", "20 questions × 1 point (−0.25 if wrong)", "20 points",
  "Automated marking; collective discussion of the distractors during the session."),
 ("Total", "—", "80 points rescaled to 20", "The tutorial mark counts for 20% of the module mark."),
]

# =============================================================================
# LAB SESSIONS — 3 sessions sized for 5 pairs (10 students)
# =============================================================================
TP = [
 {
  "num": 1,
  "titre": "Validation of the Beer–Lambert law and protein assay by the Bradford method",
  "duree": "3 hours",
  "objectifs": [
    "Verify experimentally the linearity of the Beer–Lambert law and delimit its range of validity.",
    "Qualify a spectrophotometer (wavelength accuracy, baseline, repeatability).",
    "Build a BSA calibration line and extract slope, R², LOD and LOQ.",
    "Assay an unknown protein and report the result with its expanded uncertainty.",
  ],
  "materiel_commun": [
    ("Double-beam UV–visible spectrophotometer (or 5 single-beam units)", "1 per pair + 1 spare"),
    ("Matched 1 cm quartz cuvettes", "2 per pair"),
    ("Disposable 1 cm polystyrene cuvettes", "20 per pair"),
    ("Calibrated P20, P200, P1000 micropipettes", "1 set per pair"),
    ("Sterile filter tips", "1 box of each per pair"),
    ("1.5 mL Eppendorf tubes and racks", "40 per pair"),
    ("Vortex mixer", "1 per 2 pairs"),
    ("Analytical balance, 0.1 mg", "1 shared"),
    ("Class A 25 and 50 mL volumetric flasks", "2 per pair"),
    ("Stopwatch", "1 per pair"),
    ("Lint-free optical paper", "1 shared box"),
  ],
  "reactifs": [
    ("Bradford reagent (ready-to-use Coomassie G-250)", "50 mL per pair", "250 mL + 50 mL reserve"),
    ("Analytical-grade BSA, 1.00 mg/mL stock solution in PBS", "5 mL per pair", "25 mL"),
    ("1× PBS buffer pH 7.4 (137 mM NaCl, 2.7 mM KCl, 10 mM Na₂HPO₄, 1.8 mM KH₂PO₄)", "100 mL per pair",
     "500 mL"),
    ("Potassium dichromate 60 mg/L in 0.005 M H₂SO₄ (photometric standard)", "10 mL per pair", "50 mL"),
    ("Unknown protein solution X (concentration between 0.2 and 1.2 mg/mL)", "2 mL per pair",
     "5 coded vials X1 to X5"),
    ("Type I ultrapure water (18.2 MΩ·cm)", "500 mL per pair", "3 L"),
  ],
  "securite": [
    "The Bradford reagent contains phosphoric acid and methanol: lab coat, safety glasses and nitrile "
    "gloves are mandatory; decanting from the stock bottle must be done in a fume hood.",
    "Potassium dichromate is a category 1B carcinogen and a sensitizer: the solution is prepared by the "
    "instructor, distributed in 10 mL aliquots and collected in full into the \"heavy metals\" waste "
    "container.",
    "Never pour Coomassie down the sink: use the \"coloured organic solvents\" waste container.",
    "Quartz cuvettes are fragile and expensive (about €150 each): never clean them with a brush and never "
    "touch the optical faces.",
  ],
  "protocole": [
    ("Step 1 — Instrument qualification (25 min)",
     ["Switch on the spectrophotometer and let it stabilize for 20 min with the lamps on.",
      "Record a blank baseline between 200 and 800 nm with both quartz cuvettes filled with ultrapure "
      "water; note the peak-to-peak noise and the drift.",
      "Measure the absorbance of the dichromate solution at 257 nm; compare with the certified value "
      "A = 0.865 ± 0.009; calculate the relative deviation and conclude on photometric accuracy.",
      "Measure the same cuvette ten times consecutively without moving it, then ten times removing and "
      "replacing it; calculate both standard deviations and interpret the contribution of positioning."]),
    ("Step 2 — Checking the linear range (35 min)",
     ["From the 1.00 mg/mL BSA stock solution, prepare by serial dilution in PBS a series of six solutions "
      "at 0.05; 0.10; 0.25; 0.50; 0.75 and 1.00 mg/mL (final volume 1.0 mL each).",
      "Measure A₂₈₀ of each solution in a quartz cuvette, blanking on PBS.",
      "Plot A₂₈₀ = f(C); identify the linear region and the concentration above which a deviation greater "
      "than 5% appears.",
      "Dilute the most concentrated solution twofold and check that the measured absorbance is indeed half "
      "the expected value; conclude on the deviation at high absorbance."]),
    ("Step 3 — Bradford calibration series (45 min)",
     ["Prepare seven calibration points in Eppendorf tubes in PBS: 0; 2.5; 5.0; 7.5; 10.0; 15.0 and "
      "20.0 µg/mL, 100 µL per tube.",
      "Add 1.0 mL of Bradford reagent to each tube, vortex for 3 s and start the stopwatch.",
      "After exactly 10 min at room temperature, read A₅₉₅ against the blank (the 0 µg/mL point) in "
      "polystyrene cuvettes.",
      "Run three independent replicates of the complete series — not three readings of the same tube.",
      "Plot the line and calculate the slope, the intercept, R², s_y/x, LOD and LOQ."]),
    ("Step 4 — Assay of the unknown X (30 min)",
     ["Prepare three dilutions of the unknown (1/10, 1/50 and 1/100) in PBS.",
      "Process each dilution in triplicate following the Bradford protocol above.",
      "Retain only the dilutions whose absorbance falls within the calibration range.",
      "Calculate the concentration, the mean, the standard deviation, the coefficient of variation and the "
      "expanded uncertainty at k = 2.",
      "Compare the result with that of a direct A₂₈₀ assay of the unknown and discuss the difference."]),
  ],
  "resultats": [
    "Instrument qualification table: noise, drift, photometric deviation, repeatability.",
    "Plot of A₂₈₀ = f(C) with the linear range identified.",
    "Bradford calibration line with error bars, equation, R², LOD and LOQ.",
    "Final result: C_X = (value ± expanded uncertainty) mg/mL, with method and standard stated.",
  ],
  "questions": [
    "Why must the calibration series be prepared in the same buffer as the sample?",
    "The 20 µg/mL point deviates systematically from the line. Two possible explanations? How would you "
    "decide between them experimentally?",
    "Compare the Bradford result and the A₂₈₀ result for the unknown. Which value do you retain, and on "
    "what grounds?",
    "What would be the consequence on the calibration line of a systematic +5% error of the P200 used for "
    "the standards?",
    "Justify the use of polystyrene cuvettes at 595 nm when quartz is mandatory at 280 nm.",
  ],
  "organisation": ("5 pairs work in parallel at 5 identical benches. Each pair receives a different coded "
                   "unknown (X1 to X5), which prevents copying of results and allows a final pooling: "
                   "comparing the five calibration lines illustrates inter-operator reproducibility. The "
                   "last 20 minutes are devoted to collective reporting at the board, each pair posting "
                   "its slope and its R²."),
 },

 {
  "num": 2,
  "titre": "Quantification and quality control of a genomic DNA extract",
  "duree": "3 hours",
  "objectifs": [
    "Record a complete 220–350 nm UV spectrum and interpret it qualitatively.",
    "Quantify DNA by A₂₆₀ and calculate the purity ratios.",
    "Diagnose a contamination and carry out a repurification.",
    "Compare UV and fluorimetric quantification on the same sample.",
  ],
  "materiel_commun": [
    ("Micro-volume spectrophotometer (Nanodrop/DeNovix) or UV spectrophotometer with a 50 µL microcuvette",
     "1 per 2 pairs"),
    ("Benchtop fluorimeter (Qubit™ or equivalent)", "1 shared"),
    ("Refrigerated microcentrifuge, 15 000 g", "1 per 2 pairs"),
    ("Heating block, 37 and 65 °C", "1 shared"),
    ("P2, P20, P200, P1000 micropipettes", "1 set per pair"),
    ("Horizontal electrophoresis tank + power supply", "1 shared"),
    ("Gel imaging system (blue transilluminator)", "1 shared"),
    ("Vortex mixer, racks, crushed ice", "per pair"),
  ],
  "reactifs": [
    ("Genomic DNA extract \"sample A\" (pure, ≈ 200 ng/µL)", "50 µL per pair", "5 aliquots"),
    ("Genomic DNA extract \"sample B\" (protein/phenol contaminated)", "50 µL per pair", "5 aliquots"),
    ("Genomic DNA extract \"sample C\" (salt/guanidine contaminated)", "50 µL per pair", "5 aliquots"),
    ("1× TE buffer (10 mM Tris-HCl, 1 mM EDTA, pH 8.0)", "10 mL per pair", "60 mL"),
    ("3 M sodium acetate pH 5.2", "1 mL per pair", "10 mL"),
    ("Absolute ethanol and 70% ethanol chilled to −20 °C", "10 mL of each per pair", "100 mL"),
    ("DNase-free RNase A, 10 mg/mL", "50 µL per pair", "0.5 mL"),
    ("dsDNA fluorimetric assay kit + standards", "10 assays per pair", "1 kit of 100 tests"),
    ("Agarose, 1× TAE buffer, low-toxicity intercalating stain (GelRed®), 1 kb size marker",
     "shared", "1 gel of 20 wells"),
  ],
  "securite": [
    "TE buffer contains EDTA: an irritant, gloves required.",
    "Ethanol is flammable: no naked flames, storage in an explosion-proof freezer.",
    "The intercalating stain, even a new-generation one, is handled with gloves and a lab coat; used gels "
    "go into the dedicated waste container.",
    "The blue-LED transilluminator replaces UV: no skin or eye hazard, but amber goggles are still "
    "required.",
    "DNA samples are kept on ice throughout the session.",
  ],
  "protocole": [
    ("Step 1 — Spectra and ratios of the three samples (40 min)",
     ["Clean the pedestals of the micro-spectrophotometer with ultrapure water and then dry them.",
      "Blank with 1.5 µL of TE buffer.",
      "Load 1.5 µL of each sample (A, B, C) and record the complete 220–350 nm spectrum.",
      "Record A₂₃₀, A₂₆₀, A₂₈₀, A₃₂₀ and both ratios for each; run a duplicate on a fresh loading and "
      "check that the difference remains below 5%.",
      "Overlay the three spectra normalized at A₂₆₀ and identify visually the nature of each contamination "
      "(shoulder at 280 nm or peak at 230 nm)."]),
    ("Step 2 — Quantification calculations (20 min)",
     ["Correct all values for A₃₂₀.",
      "Calculate the concentration in ng/µL using the factor 50 and the dilution factor.",
      "Calculate the total amount available in the 50 µL aliquot.",
      "For the most contaminated sample, estimate the overestimation caused by the contaminant by "
      "comparing with the fluorimetric value obtained in step 4."]),
    ("Step 3 — Repurification of the contaminated sample (50 min)",
     ["Treat 40 µL of sample B with 1 µL of RNase A, 30 min at 37 °C.",
      "Add 0.1 volume of 3 M sodium acetate pH 5.2 then 2.5 volumes of absolute ethanol at −20 °C; mix by "
      "inversion and incubate for 20 min at −20 °C.",
      "Centrifuge for 15 min at 15 000 g and 4 °C; carefully remove the supernatant.",
      "Wash the pellet twice with 500 µL of cold 70% ethanol, centrifuging 5 min at 15 000 g each time.",
      "Air-dry the pellet for 10 min (do not over-dry) and resuspend in 40 µL of TE.",
      "Record the complete spectrum again and recalculate the ratios; quantify the recovery yield."]),
    ("Step 4 — Comparative fluorimetric quantification (25 min)",
     ["Prepare the kit working solution (1 µL of reagent for 199 µL of buffer) in sufficient quantity for "
      "the standards and the samples.",
      "Calibrate the instrument with the two standards provided.",
      "Assay 2 µL of each sample (A, B before and after purification, C) in duplicate.",
      "Tabulate the UV and fluorimetric values and calculate the relative difference."]),
    ("Step 5 — Integrity check by electrophoresis (30 min)",
     ["Cast a 0.8% agarose gel in 1× TAE containing the intercalating stain.",
      "Load 200 ng of each sample with loading buffer, plus the size marker.",
      "Run for 40 min at 100 V.",
      "Photograph the gel and conclude: intact genomic DNA appears as a single high-molecular-weight band "
      "above 20 kb, whereas a smear indicates degradation."]),
  ],
  "resultats": [
    "Plate showing the three overlaid spectra normalized at A₂₆₀.",
    "Comparative table: A₂₃₀, A₂₆₀, A₂₈₀, A₃₂₀, ratios, UV concentration and fluorimetric concentration.",
    "Repurification balance sheet: ratios before/after, recovery yield as a percentage.",
    "Annotated photograph of the gel with a conclusion on integrity.",
  ],
  "questions": [
    "Why is the concentration measured by UV systematically higher than the fluorimetric concentration for "
    "sample B?",
    "Does an A₂₆₀/A₂₈₀ ratio of 1.80 guarantee that the DNA can be used in PCR? Argue your answer.",
    "Did the repurification improve both ratios? If only one improved, what is the probable cause?",
    "Calculate the recovery yield and propose two causes of loss during precipitation.",
    "What additional check would you carry out before sending this DNA for high-throughput sequencing?",
  ],
  "organisation": ("The 5 pairs share two micro-spectrophotometers according to a posted rota; while "
                   "waiting, they carry out the ethanol precipitation, which involves incubation times. "
                   "The fluorimeter and the electrophoresis tank are shared. Each pair receives the three "
                   "samples A, B and C prepared by the instructor from the same parent DNA deliberately "
                   "contaminated in a controlled way, which allows a rigorous comparison between pairs."),
 },

 {
  "num": 3,
  "titre": "Spectrofluorimetry: SYBR Green I titration, Stokes shift and introduction to FRET",
  "duree": "3 hours",
  "objectifs": [
    "Record and interpret excitation and emission spectra; measure a Stokes shift.",
    "Establish a fluorimetric calibration curve for DNA and compare its sensitivity with that of UV.",
    "Demonstrate the inner filter effect experimentally.",
    "Observe FRET-type fluorescence quenching and estimate a transfer efficiency.",
  ],
  "materiel_commun": [
    ("Spectrofluorimeter with double monochromator", "1 shared, used in rotation"),
    ("Fluorescence microplate reader (485/520 nm filters)", "1 per 2 pairs"),
    ("Black flat-bottomed 96-well microplates", "1 per pair"),
    ("Quartz cuvette with four polished faces, 1 cm", "2 shared"),
    ("P10, P100, P1000 micropipettes and an 8-channel multichannel pipette", "1 set per pair"),
    ("Amber 1.5 mL tubes (light protection)", "20 per pair"),
    ("Vortex mixer, racks, aluminium foil", "per pair"),
  ],
  "reactifs": [
    ("SYBR Green I 10 000× in DMSO", "10 µL per pair", "1 aliquot of 100 µL"),
    ("Calf thymus DNA or λ DNA, 100 µg/mL stock solution", "500 µL per pair", "3 mL"),
    ("1× TE buffer pH 8.0", "50 mL per pair", "300 mL"),
    ("Fluorescein 1 µM in borate buffer pH 9.0", "5 mL per pair", "30 mL"),
    ("Concentrated fluorescein solution, 100 µM (for the inner filter effect)", "2 mL per pair", "10 mL"),
    ("Potassium iodide 1 M (collisional quencher)", "2 mL per pair", "10 mL"),
    ("Potassium chloride 1 M (ionic strength control)", "2 mL per pair", "10 mL"),
    ("Teaching FRET pair: dual-labelled FAM/BHQ-1 oligonucleotide (100 nM) + unlabelled complementary "
     "oligonucleotide", "50 µL of each per pair", "0.5 mL"),
    ("DNase I 1 U/µL and its buffer", "10 µL per pair", "0.1 mL"),
  ],
  "securite": [
    "SYBR Green I is a DNA intercalator: potentially mutagenic, it is handled with gloves and in amber "
    "tubes; all waste goes into the \"intercalators\" container.",
    "DMSO promotes transdermal passage of solutes: double gloving when handling the 10 000× stock.",
    "Fluorescent solutions are stored away from light; photobleaching is a major source of error.",
    "Never look directly into the output of the excitation monochromator: it is a high-power xenon lamp "
    "emitting in the UV.",
  ],
  "protocole": [
    ("Step 1 — Excitation and emission spectra of fluorescein (30 min)",
     ["Fill the four-face cuvette with 2 mL of 1 µM fluorescein; blank with the borate buffer.",
      "Record the emission spectrum with λ_ex = 470 nm, scanning 480–620 nm, slits 5 nm.",
      "Record the excitation spectrum with λ_em fixed at the maximum found, scanning 400–510 nm.",
      "Record λ_ex,max and λ_em,max, and calculate the Stokes shift in nm and then in cm⁻¹.",
      "Repeat the emission acquisition with λ_ex = 450 and then 490 nm and verify Kasha's rule: the shape "
      "and position of the emission spectrum must not change."]),
    ("Step 2 — Demonstration of the inner filter effect (25 min)",
     ["Prepare in a black microplate a dilution series of fluorescein: 0.01; 0.1; 1; 5; 10; 25; 50 and "
      "100 µM, 200 µL per well, in triplicate.",
      "Read the fluorescence intensity (485/520 nm) and then, on a parallel transparent plate, the "
      "absorbance at 490 nm.",
      "Plot F = f(C) on a linear scale and identify the concentration at which the response departs from "
      "linearity, then the concentration at which it starts to decrease.",
      "Correlate this departure with the absorbance value: verify that linearity ceases beyond A ≈ 0.05."]),
    ("Step 3 — DNA calibration curve with SYBR Green I (45 min)",
     ["Prepare 10 mL of SYBR Green I working solution at 1/10 000 in TE (protected from light).",
      "Prepare a DNA series in a black plate: 0; 0.5; 1; 2.5; 5; 10; 25; 50 and 100 ng/mL, 100 µL per "
      "well, in triplicate.",
      "Add 100 µL of SYBR working solution to each well, shake for 30 s in the dark and incubate for "
      "5 min.",
      "Read at 485/520 nm; plot the calibration line and calculate LOD and LOQ.",
      "Assay two unknown samples provided and compare with the value obtained by A₂₆₀ on the same "
      "samples.",
      "Draw a quantitative conclusion on the sensitivity gain of fluorimetry over UV."]),
    ("Step 4 — Collisional quenching: Stern–Volmer plot (25 min)",
     ["Prepare eight wells containing 100 µL of 1 µM fluorescein.",
      "Add increasing volumes of 1 M KI (0 to 200 mM final), compensating the ionic strength with 1 M KCl "
      "so as to keep [K⁺] constant.",
      "Read the fluorescence intensity and plot F₀/F as a function of [I⁻].",
      "Determine the Stern–Volmer constant K_SV by linear regression and discuss whether the observed "
      "quenching is collisional or static."]),
    ("Step 5 — FRET demonstration with a FAM/BHQ-1 probe (30 min)",
     ["Distribute in a black plate, in triplicate: (i) FAM/BHQ probe alone; (ii) probe + complementary "
      "oligonucleotide; (iii) probe + DNase I; (iv) buffer alone.",
      "Incubate for 15 min at 37 °C in the dark.",
      "Read the fluorescence at 485/520 nm.",
      "Interpret: the intact probe shows weak fluorescence because the BHQ-1 quencher is less than 2 nm "
      "from FAM; hydrolysis by DNase separates the two labels and restores the signal.",
      "Estimate the transfer efficiency as E = 1 − F_probe/F_hydrolysed and comment on the value "
      "obtained."]),
  ],
  "resultats": [
    "Overlaid excitation and emission spectra with the Stokes shift annotated.",
    "Curve F = f(C) for fluorescein showing the linear range and the inner filter effect.",
    "SYBR/DNA calibration line with LOD, LOQ and a quantified comparison with the A₂₆₀ method.",
    "Stern–Volmer plot with K_SV and the coefficient of determination.",
    "Bar chart of the four FRET conditions with the estimated transfer efficiency.",
  ],
  "questions": [
    "Why are black rather than transparent microplates used in fluorimetry?",
    "Does the emission spectrum change when λ_ex is modified? Which rule does this illustrate?",
    "What gain in limit of detection do you obtain between the A₂₆₀ assay and the SYBR assay? Express it "
    "as a multiplicative factor.",
    "Is the Stern–Volmer plot linear? What phenomenon would an upward curvature indicate?",
    "In the FRET experiment, why is the \"probe + complementary oligonucleotide\" condition an essential "
    "control?",
    "Propose a modification of the protocol that would allow the FRET efficiency to be measured by "
    "acceptor photobleaching.",
  ],
  "organisation": ("Since the spectrofluorimeter is a single, expensive instrument, step 1 is carried out "
                   "in rotation in 12 min slots per pair (60 min in total), while the other pairs run "
                   "steps 2 to 4 in microplates on the shared readers. Step 5 is performed simultaneously "
                   "by all 5 pairs, each with its own plate. The final half hour is devoted to pooling the "
                   "results: the five SYBR lines are plotted on a single projected graph in order to "
                   "discuss inter-operator reproducibility and the sources of variability."),
 },
]

GRILLE_TP = [
 ("Preparation and knowledge of the protocol (oral entry test)", "3 points"),
 ("Compliance with health and safety rules, tidiness of the bench", "2 points"),
 ("Practical skill: pipetting, cuvette handling, dilutions", "3 points"),
 ("Laboratory notebook: traceability, real-time recording, batch and serial numbers", "2 points"),
 ("Quality of the raw data: repeatability, R², consistency of triplicates", "4 points"),
 ("Data processing: calculations, units, significant figures, uncertainties", "3 points"),
 ("Report: IMRaD structure, captioned figures, critical discussion", "3 points"),
 ("Total", "20 points"),
]

# =============================================================================
# BIBLIOGRAPHY — APA 7th edition
# =============================================================================
BIBLIO = [
 "Alberts, B., Heald, R., Johnson, A., Morgan, D., Raff, M., Roberts, K., & Walter, P. (2022). "
 "Molecular biology of the cell (7th ed.). W. W. Norton & Company.",

 "Bradford, M. M. (1976). A rapid and sensitive method for the quantitation of microgram quantities of "
 "protein utilizing the principle of protein-dye binding. Analytical Biochemistry, 72(1-2), 248-254. "
 "https://doi.org/10.1016/0003-2697(76)90527-3",

 "de Duve, C. (1971). Tissue fractionation: Past and present. The Journal of Cell Biology, 50(1), 20D-55D. "
 "https://doi.org/10.1083/jcb.50.1.20d",

 "Folch, J., Lees, M., & Sloane Stanley, G. H. (1957). A simple method for the isolation and purification "
 "of total lipides from animal tissues. Journal of Biological Chemistry, 226(1), 497-509.",

 "Förster, T. (1948). Zwischenmolekulare Energiewanderung und Fluoreszenz. Annalen der Physik, 437(1-2), "
 "55-75. https://doi.org/10.1002/andp.19484370105",

 "Greenfield, N. J. (2006). Using circular dichroism spectra to estimate protein secondary structure. "
 "Nature Protocols, 1(6), 2876-2890. https://doi.org/10.1038/nprot.2006.202",

 "Harris, D. C., & Lucy, C. A. (2020). Quantitative chemical analysis (10th ed.). W. H. Freeman.",

 "Laemmli, U. K. (1970). Cleavage of structural proteins during the assembly of the head of bacteriophage "
 "T4. Nature, 227(5259), 680-685. https://doi.org/10.1038/227680a0",

 "Lakowicz, J. R. (2006). Principles of fluorescence spectroscopy (3rd ed.). Springer. "
 "https://doi.org/10.1007/978-0-387-46312-4",

 "Lowry, O. H., Rosebrough, N. J., Farr, A. L., & Randall, R. J. (1951). Protein measurement with the "
 "Folin phenol reagent. Journal of Biological Chemistry, 193(1), 265-275.",

 "Pace, C. N., Vajdos, F., Fee, L., Grimsley, G., & Gray, T. (1995). How to measure and predict the molar "
 "absorption coefficient of a protein. Protein Science, 4(11), 2411-2423. "
 "https://doi.org/10.1002/pro.5560041120",

 "Skoog, D. A., Holler, F. J., & Crouch, S. R. (2018). Principles of instrumental analysis (7th ed.). "
 "Cengage Learning.",

 "Smith, P. K., Krohn, R. I., Hermanson, G. T., Mallia, A. K., Gartner, F. H., Provenzano, M. D., "
 "Fujimoto, E. K., Goeke, N. M., Olson, B. J., & Klenk, D. C. (1985). Measurement of protein using "
 "bicinchoninic acid. Analytical Biochemistry, 150(1), 76-85. "
 "https://doi.org/10.1016/0003-2697(85)90442-7",

 "Voet, D., Voet, J. G., & Pratt, C. W. (2016). Fundamentals of biochemistry: Life at the molecular level "
 "(5th ed.). John Wiley & Sons.",

 "Wilson, K., & Walker, J. (Eds.). (2018). Principles and techniques of biochemistry and molecular biology "
 "(8th ed.). Cambridge University Press.",
]

GLOSSAIRE = [
 ("Absorbance (A)", "Base-10 logarithm of the ratio of incident to transmitted intensity; a dimensionless "
  "and additive quantity."),
 ("Auxochrome", "A saturated group bearing lone pairs which, when conjugated to a chromophore, shifts and "
  "enhances its absorption band."),
 ("Spectral bandwidth (SBW)", "Full width at half maximum of the profile of wavelengths actually "
  "transmitted by the monochromator."),
 ("Chromophore", "An unsaturated group responsible for the absorption of UV–visible radiation."),
 ("Stokes shift", "The gap between the excitation maximum and the emission maximum of a fluorophore."),
 ("Inner filter effect", "Attenuation of the fluorescence signal by absorption of the excitation beam or "
  "re-absorption of the emission in concentrated samples."),
 ("Hyperchromicity", "Increase in the absorbance of a nucleic acid upon denaturation, of the order of 30 "
  "to 40% at 260 nm."),
 ("Stray light", "Radiation reaching the detector without having been selected by the monochromator; it "
  "limits the maximum measurable absorbance."),
 ("Förster radius (R₀)", "The donor–acceptor distance at which the FRET efficiency is 50%."),
 ("Quantum yield (Φ_F)", "Ratio of the number of photons emitted to the number of photons absorbed."),
 ("Resonance unit (RU)", "Unit of response in SPR; 1 RU corresponds to about 1 pg·mm⁻² of bound "
  "material."),
 ("Tm", "Melting temperature, at which the native and unfolded fractions are equal."),
 ("Transmittance (T)", "Fraction of the light intensity transmitted by the sample."),
]
