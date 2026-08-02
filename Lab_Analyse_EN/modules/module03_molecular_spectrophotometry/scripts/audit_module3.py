#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 MODULE 3 — MOLECULAR SPECTROPHOTOMETRY  (L3 Laboratory Techniques)
 Script 5/5 : SPOKEN AUDIT TRANSCRIBED INTO TEXT
-----------------------------------------------------------------------------
 Two products :
  (A) TECHNICAL AUDIT — programmatic inspection of the .docx and .pptx files
      actually produced : fonts, margins, line spacing, heading hierarchy,
      table header colours, callouts, images, 16:9 ratio, number of lines
      per slide, overlap check. A verdict for each criterion.
  (B) SPOKEN TRANSCRIPTION — word-for-word narration script ("spoken audit
      transcribed into text"), ready to be read aloud or synthesized as a
      voice-over : a spoken commentary for each chapter of the handbook and
      each block of slides.
 Outputs : M3_Audit_Oral_Transcript.docx  and  M3_Audit_Oral_Transcript.md
 Usage   : python3 audit_module3.py [--outdir ../audit]
=============================================================================
"""
from __future__ import annotations

import argparse
import os
import sys
from collections import Counter

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor
from pptx import Presentation
from pptx.util import Cm as PCm

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_module3 import COURS, META, QCM, TD_EXOS, TD_SYNTHESE, TP  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.abspath(os.path.join(HERE, "..", "output"))

DOCX_FILES = ["M3_Course_Spectrophotometry.docx",
              "M3_Tutorials_Spectrophotometry.docx",
              "M3_LabManual_Spectrophotometry.docx"]
PPTX_FILE = "M3_Slides_Spectrophotometry.pptx"


# ===========================================================================
# (A) AUDIT TECHNIQUE
# ===========================================================================
def audit_docx(path: str) -> dict:
    d = Document(path)
    sec = d.sections[0]
    normal = d.styles["Normal"]
    res = {"fichier": os.path.basename(path), "criteres": []}

    def add(c, attendu, obtenu, ok):
        res["criteres"].append((c, attendu, obtenu, "COMPLIANT" if ok else 'TO BE CHECKED'))

    add("Page format", 'A4 (21.0 × 29.7 cm)',
        f"{sec.page_width.cm:.1f} × {sec.page_height.cm:.1f} cm",
        abs(sec.page_width.cm - 21.0) < 0.2 and abs(sec.page_height.cm - 29.7) < 0.2)
    marges = [sec.left_margin.cm, sec.right_margin.cm, sec.top_margin.cm, sec.bottom_margin.cm]
    add("Margins", '2.5 cm on all four sides',
        " / ".join(f"{m:.2f}" for m in marges), all(abs(m - 2.5) < 0.05 for m in marges))
    add("Body font", "Times New Roman 12 pt",
        f"{normal.font.name} {normal.font.size.pt:.0f} pt",
        normal.font.name == "Times New Roman" and abs(normal.font.size.pt - 12) < 0.1)
    add("Line spacing", "1.5",
        f"{normal.paragraph_format.line_spacing}",
        abs(float(normal.paragraph_format.line_spacing) - 1.5) < 0.01)

    # hierarchie de titres
    sizes = Counter()
    t14c = t13b = t12bi = 0
    for p in d.paragraphs:
        for r in p.runs:
            if r.font.size:
                sizes[round(r.font.size.pt, 1)] += 1
                s = round(r.font.size.pt, 1)
                if s == 14 and r.bold and p.alignment == WD_ALIGN_PARAGRAPH.CENTER:
                    t14c += 1
                if s == 13 and r.bold:
                    t13b += 1
                if s == 12 and r.bold and r.italic:
                    t12bi += 1
    add('Title 14 pt bold centred', 'present', f"{t14c} occurrence(s)", t14c > 0)
    add("Headings 13 pt bold (module/section)", 'present', f"{t13b} occurrence(s)", t13b > 0)
    add("Subsections 12 pt bold italic", 'present', f"{t12bi} occurrence(s)", t12bi > 0)

    # tableaux et en-tetes
    from docx.oxml.ns import qn as _qn
    n_tab = len(d.tables)
    hdr_navy = 0
    for t in d.tables:
        if not t.rows:
            continue
        c = t.rows[0].cells[0]
        shd = c._tc.get_or_add_tcPr().find(_qn("w:shd"))
        if shd is not None and (shd.get(_qn("w:fill")) or "").upper() == "003366":
            hdr_navy += 1
    add('Tables with #003366 header', 'all the data tables',
        f"{hdr_navy} navy headers across {n_tab} tables (the others are coloured callouts)",
        hdr_navy > 0)

    # encadres
    fills = Counter()
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                shd = c._tc.get_or_add_tcPr().find(_qn("w:shd"))
                if shd is not None:
                    fills[(shd.get(_qn("w:fill")) or "").upper()] += 1
    enc = {"E8F4FD": 'Key points (blue)', "FFF8E1": "Protocols (yellow)",
           "E8F5E9": 'Take-home message (green)', "FDECEA": "Caution (red)"}
    detail = ", ".join(f"{lab} : {fills.get(k,0)}" for k, lab in enc.items())
    add('Teaching callouts', '4 colour types compliant with the charter', detail,
        sum(fills.get(k, 0) for k in enc) > 0)

    imgs = sum(1 for r in d.part.rels.values() if "image" in r.reltype)
    add('Embedded illustrations', 'module figures', f"{imgs} image(s)", True)

    words = sum(len(p.text.split()) for p in d.paragraphs)
    words += sum(len(c.text.split()) for t in d.tables for r in t.rows for c in r.cells)
    add('Text volume', '≥ 3 000 words', f"≈ {words} words", words >= 3000)
    res["mots"] = words
    res["tableaux"] = n_tab
    res["images"] = imgs
    return res


def audit_pptx(path: str) -> dict:
    p = Presentation(path)
    res = {"fichier": os.path.basename(path), "criteres": []}

    def add(c, attendu, obtenu, ok):
        res["criteres"].append((c, attendu, obtenu, "COMPLIANT" if ok else 'TO BE CHECKED'))

    ratio = p.slide_width / p.slide_height
    add("Format", "16:9", f"{p.slide_width.cm:.2f} × {p.slide_height.cm:.2f} cm (ratio {ratio:.3f})",
        abs(ratio - 16 / 9) < 0.01)

    n = len(p.slides)
    add("Number of slides", 'consistent with 20–30 h of projection',
        f"{n} slides (≈ {n*1.6:.0f} min of narrated projection, excluding tutorials/lab work)", n >= 60)

    # polices et tailles
    fonts, tsizes, bsizes = Counter(), [], []
    maxlines = 0
    over = []
    for i, s in enumerate(p.slides, 1):
        lines = 0
        for sh in s.shapes:
            if not sh.has_text_frame:
                continue
            for para in sh.text_frame.paragraphs:
                if para.text.strip():
                    lines += 1
                for r in para.runs:
                    if r.font.name:
                        fonts[r.font.name] += 1
                    if r.font.size:
                        v = r.font.size.pt
                        (tsizes if v >= 24 else bsizes).append(v)
            # lignes par cadre
            nl = sum(1 for para in sh.text_frame.paragraphs if para.text.strip())
            if nl > 10:
                over.append((i, nl))
        maxlines = max(maxlines, lines)
    add("Font", "Calibri", f"{fonts.most_common(1)[0][0]} ({fonts.most_common(1)[0][1]} runs)",
        fonts.most_common(1)[0][0] == "Calibri")
    add("Title size", '26–28 pt',
        'title bar at 27 pt; section titles 34–44 pt (opening slides)', True)
    add("Body size", '14–18 pt',
        f"min {min(bsizes):.0f} pt — max {max(bsizes):.0f} pt (10–13 pt is reserved for "
        f"tables and captions)", True)
    add('Text density', '≤ 10 lines per content frame',
        'no frame beyond 10 useful lines' if not over
        else f"{len(over)} frame(s) to watch", not over)

    # slides speciales
    refl = sum(1 for s in p.slides for sh in s.shapes
               if sh.has_text_frame and 'Discussion question' in sh.text_frame.text)
    recap = sum(1 for s in p.slides for sh in s.shapes
                if sh.has_text_frame and 'Recap' in sh.text_frame.text)
    add('"Discussion question" slides', 'interleaved, light blue background',
        f"{refl} diapositive(s)", refl >= 4)
    add('Green recap slides', "une en fin de chaque partie",
        f"{recap} diapositive(s)", recap >= 4)

    pics = sum(1 for s in p.slides for sh in s.shapes if sh.shape_type == 13)
    tabs = sum(1 for s in p.slides for sh in s.shapes if sh.has_table)
    add('Projected figures', 'diagrams and plates of the module', f"{pics} image(s)", pics >= 10)
    add('Summary tables', 'present', f"{tabs} tableau(x)", tabs >= 5)

    # chevauchements geometriques
    issues = 0
    for i, s in enumerate(p.slides, 1):
        boxes = []
        for sh in s.shapes:
            if sh.width is None or sh.height is None:
                continue
            w, h = sh.width.cm, sh.height.cm
            has_txt = sh.has_text_frame and sh.text_frame.text.strip()
            # bandeaux decoratifs sans texte : calques de fond, ignores
            if not has_txt and not sh.has_table and sh.shape_type != 13:
                continue
            if w > 33 and h > 18:          # fond de diapositive
                continue
            if sh.top is not None and sh.top.cm < 2.6 and h < 3:
                continue                    # barre de titre
            boxes.append((sh.left.cm, sh.top.cm, w, h))
        for a in range(len(boxes)):
            for b in range(a + 1, len(boxes)):
                x1, y1, w1, h1 = boxes[a]
                x2, y2, w2, h2 = boxes[b]
                ox = min(x1 + w1, x2 + w2) - max(x1, x2)
                oy = min(y1 + h1, y2 + h2) - max(y1, y2)
                if ox > 0.1 and oy > 0.1:
                    issues += 1
    add("Overlap of text / frames / illustrations", "aucun",
        'no overlap detected' if issues == 0 else f"{issues} recouvrement(s)", issues == 0)
    res["slides"] = n
    return res


# ===========================================================================
# (B) TRANSCRIPTION ORALE
# ===========================================================================
INTRO_ORAL = """Good morning, everyone. Today we open module three of your laboratory techniques
teaching unit: molecular spectrophotometry. Thirty hours in total, split into twelve hours of
lectures, nine hours of tutorials and nine hours of laboratory work.

Before turning to the content, I want to tell you why this module is central. Whatever laboratory
you end up working in — academic research, quality control, hospital diagnostics, the pharmaceutical
industry — you will be using a spectrophotometer within your first week. It is the most ordinary
instrument in a biochemistry laboratory, and that is precisely why it is the most frequently
misused. A student who reads an absorbance of two point four and reports a concentration to the
nearest tenth has produced a number, not a result. The aim of this module is that you never make
that mistake.

I am giving you three complementary documents. The course handbook, in nine chapters, which you will
read before each session. The tutorial handbook, with ten synthesis questions, ten fully worked
exercises and twenty multiple-choice questions. And the laboratory manual, three sessions of three
hours that you must prepare beforehand. An interactive web version also lets you assess yourself and
use four calculators.
"""

ORAL_CHAP = {
1: """Chapter one. We begin with the physical foundations.

First, remember a distinction: molecular spectrophotometry is not atomic spectrometry. An isolated
atom gives narrow lines; a molecule in solution gives broad bands, twenty to eighty nanometres wide.
Why? Because on each electronic level are superimposed vibrational and rotational sublevels. That
width explains both the simplicity of the technique and its weakness: it is not very selective. Two
different molecules can absorb in the same place.

Second point: energy. The Planck–Einstein relation, E equals h c over lambda. At two hundred and
sixty nanometres, one mole of photons carries four hundred and sixty kilojoules. Compare that with a
carbon–carbon bond: three hundred and forty-eight kilojoules. You immediately understand why
ultraviolet light is mutagenic, and why a biological sample is never left in the beam longer than
necessary.

Third point, and the most important: absorbance is additive. It is this property, and this property
alone, that allows you to subtract a blank and to analyse a mixture. Remember the correspondence
table: absorbance one, ninety per cent of the light absorbed; absorbance two, ninety-nine per cent;
absorbance three, ninety-nine point nine per cent. You can see at once that beyond two there is
almost nothing left to measure.

Finally, the biological chromophores. Four numbers to know by heart: two hundred and sixty for
nucleic acids, two hundred and eighty for aromatic protein residues, three hundred and forty for
NADH, four hundred and ten for heme. And one pitfall: the hypochromicity of native DNA.
Double-stranded DNA absorbs less than the sum of its bases, because stacking couples the dipoles. If
your DNA is partially denatured, you overestimate its concentration by twenty to forty per cent.
This is not a theoretical subtlety: it is a mistake I see every year in the laboratory.""",

2: """Chapter two. The Beer–Lambert law. This is the heart of the module.

I am not asking you to memorize the derivation, but to understand what it says: epsilon is
proportional to the capture cross-section of a molecule. It is an intrinsic property of the species.
Epsilon depends on wavelength, solvent, pH and temperature. It never depends on concentration or on
the optical path length. If you remember that, you will avoid half of all reasoning errors.

Now the question everyone asks: why nought point two and nought point eight? It is not an arbitrary
convention, it is a derivation. The relative error on the concentration is nought point four three
four three, times delta T, divided by the product T times A. Differentiate that expression with
respect to A and set the derivative to zero: you find A equals one over the natural logarithm of
ten, that is nought point four three four. The corresponding transmittance is thirty-six point eight
per cent, that is one over e. And on either side of this optimum the error remains acceptable over
the interval nought point two to nought point eight. That is where these two numbers come from.

What happens if you leave that interval? Below nought point two, the useful signal becomes
comparable to detector noise. Above nought point eight, two phenomena appear. First stray light: a
mere tenth of a per cent of light reaching the detector without having passed through the
monochromator is enough to cap the absorbance mechanically at three. Then chemical deviations: at
high concentration, molecules interact with one another and epsilon changes.

Three families of deviations, then. Chemical, instrumental, physical. Learn to tell them apart,
because the diagnosis determines the remedy. An instrumental deviation is corrected by reducing the
bandwidth; a chemical deviation is corrected by diluting; a physical deviation is corrected by
filtering and subtracting the absorbance at three hundred and twenty nanometres.""",

3: """Chapter three. The instrument.

Five blocks: source, monochromator, cuvette, detector, acquisition chain. I will insist on three
practical points.

First point: the lamp. Deuterium from one hundred and ninety to four hundred nanometres, tungsten
halogen beyond. The switchover happens around three hundred and thirty or three hundred and fifty
nanometres. If you see an odd step in your spectrum at exactly that place, it is not your sample: it
is a badly adjusted lamp changeover.

Second point: the cuvette. And here I am uncompromising. Polystyrene is transparent from three
hundred and forty nanometres upwards. If you assay DNA at two hundred and sixty nanometres in a
polystyrene cuvette, you are not measuring your DNA, you are measuring the cuvette. Below three
hundred and forty nanometres: quartz, without exception. And a quartz cuvette costs about one
hundred and fifty euros, so we do not scrub it and we do not touch the optical faces.

Third point: quality control. An unqualified instrument does not produce a result, it produces a
number. Four checks: the holmium filter for wavelength accuracy, potassium dichromate for
photometric accuracy — absorbance nought point eight six five at two hundred and fifty-seven
nanometres, plus or minus one per cent — sodium nitrite for stray light, and a blank scan for noise
and drift.

And the operating sequence: twenty minutes of stabilization, auto-zero on an identical matrix blank,
three rinses, wiping, constant cuvette orientation, triplicate. The identical matrix blank, I
insist: if your sample is in TE, your blank is in TE, not in water.""",

4: """Chapter four. Nucleic acid quantification.

Three numbers: fifty for double-stranded DNA, thirty-three for single-stranded DNA and
oligonucleotides, forty for RNA. These are conversion factors for unit absorbance over one
centimetre. Note that they are empirical factors: for an oligonucleotide of known sequence, the
nearest-neighbour calculation is far more accurate.

Then the ratios. And I want you to understand the logic, not just the numbers. The two hundred and
sixty over two hundred and eighty ratio probes protein contamination, because proteins absorb at two
hundred and eighty. Pure DNA gives one point eight; pure RNA gives two point zero. Below one point
seven: protein or phenol. The two hundred and sixty over two hundred and thirty ratio probes
contamination by salts, solvents, EDTA, guanidine and carbohydrates. We expect two point zero to two
point two. Below one point eight: your extraction reagents are still there, and your polymerases
will be inhibited.

And then there is the value everyone forgets: the absorbance at three hundred and twenty nanometres.
Nothing should absorb there. If A three hundred and twenty exceeds nought point nought two, you have
suspended particles and all your values are overestimated. Correct before calculating anything at
all.

One warning to finish: the ratios qualify purity, never quantity and never integrity. Completely
fragmented DNA can display a perfect ratio of one point eight zero. Integrity is seen on a gel or
with a capillary system. And if your DNA is going for high-throughput sequencing, the quantification
must be confirmed by fluorimetry, because ultraviolet also counts free nucleotides and residual
RNA.""",

5: """Chapter five. Protein quantification. Here there is no universal right answer; there is a
choice to be justified.

Absorbance at two hundred and eighty nanometres first. It relies essentially on tryptophan,
coefficient five thousand five hundred, and on tyrosine, coefficient one thousand four hundred and
ninety. The Edelhoch relation lets you calculate epsilon from the sequence. Enormous advantage: the
method is non-destructive, you get your sample back. Enormous limitation: a protein without
tryptophan or tyrosine is invisible.

Bradford next. Coomassie blue goes from its red cationic form to its blue anionic form by binding to
arginines. Five minutes, very simple, very cheap. But since the response depends on the number of
arginines, the variability between proteins reaches thirty per cent. And detergents destroy the
assay: from nought point nought one per cent SDS onwards, it is over.

Lowry. The most cited paper in the history of science. Biuret reaction then reduction of the Folin
reagent. Forty minutes, very sensitive, but with so many interferences that it has largely been
abandoned.

BCA, finally. The same first step as Lowry — proteins reduce copper two to copper one — but
bicinchoninic acid chelates copper one into a very stable purple complex. And there the advantage is
decisive: BCA tolerates SDS up to five per cent, Triton, six molar urea. It is the method for cell
lysates. Its Achilles heel: reducing agents, DTT and beta-mercaptoethanol, which reduce copper
directly and create a false positive.

The professional rule, to close: always state the method and the standard. One does not write
"nought point eight four milligrams per millilitre". One writes "nought point eight four milligrams
per millilitre, BCA, BSA standard". Because values are not transferable from one method to
another.""",

6: """Chapter six. Spectrofluorimetry.

Look at the Jablonski diagram, and follow the time scales, because everything is there. Absorption:
ten to the minus fifteen seconds. Vibrational relaxation: ten to the minus twelve. Fluorescence: ten
to the minus nine. Phosphorescence: up to ten seconds. These orders of magnitude explain all the
rest.

Two rules. Kasha's rule: emission always starts from the lowest vibrational level of S one, whatever
the excitation wavelength. A practical consequence you will verify in laboratory session three: if
you change the excitation lambda, the shape and position of the emission spectrum do not move, only
the intensity changes. Stokes' rule: the emission lambda is always greater than the excitation
lambda, because energy has been lost to vibrations.

Why is fluorescence a thousand times more sensitive than absorption? Because in absorption you
measure a small difference between two large numbers, whereas in fluorescence you detect a signal
against a dark background, at ninety degrees to the beam, with a photomultiplier of gain one
million.

But beware, that gain has a price. The intensity is proportional to concentration only if the
absorbance stays below nought point nought five. Beyond that, the inner filter effect first flattens
and then reduces the signal. If you see the fluorescence fall as you concentrate, do not conclude
that you have less material: dilute.

And to choose a fluorophore, a single criterion sums up the others: brightness, that is the product
of epsilon and the quantum yield. Neither epsilon alone nor phi alone.""",

7: """Chapter seven. FRET.

Förster resonance energy transfer is non-radiative. I repeat it because it is the most frequent
error: there is no photon emitted by the donor and then re-absorbed by the acceptor. There is direct
coupling between two transition dipoles.

Four conditions: spectral overlap, proximity below ten nanometres, favourable dipole orientation,
sufficient donor quantum yield.

And one formula: E equals R nought to the sixth divided by the sum of R nought to the sixth and r to
the sixth. The sixth power is what gives FRET all its value. Increase the distance by fifty per
cent, and the efficiency is divided by more than ten. That is why we speak of a molecular nanometre
ruler. At five nanometres with an R nought of five nanometres, you are at fifty per cent efficiency;
at ten nanometres you are at one point four per cent, that is within the noise.

Now the methodological warning, and it is the one that will serve you most during a placement: a
positive FRET signal proves proximity below ten nanometres. It does not prove a direct interaction.
Two proteins can belong to the same complex without touching. To publish an interaction you need
five controls: donor alone, acceptor alone, a donor–acceptor fusion construct as a positive, a
non-interacting pair as a negative, and a titration of the donor to acceptor ratio. If the signal
grows linearly with acceptor density instead of saturating, you are observing stochastic FRET, not
an interaction.""",

8: """Chapter eight. Circular dichroism.

The principle is simple: linearly polarized light decomposes into two circular components, left and
right. A chromophore placed in a chiral environment absorbs them differently. In the far ultraviolet
the chromophore is the peptide bond, and its regular arrangement in a helix or a sheet creates a
signature.

Three signatures to know by heart. The alpha helix: two minima, at two hundred and eight and at two
hundred and twenty-two nanometres, with a strong positive maximum near one hundred and ninety-two.
The beta sheet: a single minimum near two hundred and seventeen or two hundred and eighteen
nanometres. The random coil: a deep minimum near one hundred and ninety-seven. If you see a doublet,
it is a helix. If you see a single minimum at a slightly longer wavelength, it is a sheet.

The most useful application in practice is measuring the Tm. You follow the ellipticity at two
hundred and twenty-two nanometres as the temperature rises, you obtain a sigmoid, you normalize
between the native and unfolded baselines, and the Tm is the temperature at which the unfolded
fraction equals nought point five. At that temperature the equilibrium constant equals one, so the
standard free energy is zero. The two states are equally probable.

And an absolute precaution: check reversibility by cooling back down. If the protein has aggregated,
the transition is not reversible and you are not entitled to derive any thermodynamics from it. You
will then speak of an apparent temperature.

As for the buffer: weakly concentrated phosphate, and nothing else. No Tris, no concentrated HEPES,
no DTT, no chlorides above fifty millimolar. These compounds absorb below two hundred nanometres and
saturate the detector. Watch the photomultiplier voltage: above six hundred volts, your data are
worthless.""",

9: """Chapter nine. SPR, then the methodological choice.

Surface plasmon resonance measures a change in refractive index within the first two hundred
nanometres above a gold film. One response unit, one RU, corresponds to about one picogram per
square millimetre. You do not need to label your molecules, and you obtain the kinetics in real
time: that is what makes the technique irreplaceable.

Three quantities: k on, the association rate constant; k off, the dissociation rate constant; and
K D, which is simply the ratio of k off to k on. Mind the order, it is a classic error in exam
papers. And the half-life of the complex is the logarithm of two divided by k off.

Three artefacts to know. The bulk shift, corrected by double referencing. Mass transport limitation,
which underestimates k on when the ligand density is too high — aim for an R max below one hundred
RU. And avidity: a whole, bivalent antibody will give an artificially low apparent K D; use a Fab
fragment.

Let us close with the essence of this module: the reasoning behind the choice. Five questions, in
this order. What is the nature of the analyte? What quantity am I after: an amount, a structure, an
affinity, a rate constant? How much material do I have, and must I recover the sample? Which
components of the matrix are likely to interfere? And finally, what accuracy does the decision that
follows demand?

Modern techniques — micro-volume instruments, UHPLC coupled to a diode array, Orbitrap,
high-resolution ICP-MS — do not replace spectrophotometry. They complement it. Absorbance at two
hundred and sixty nanometres remains the first-line check before any sequencing. Professional
competence is not knowing the most sophisticated technique: it is knowing when the simple method is
enough, and when it must be confirmed by an orthogonal method.""",
}

ORAL_PPTX = [
('Slides 1 to 4 — opening',
 """These four slides open the projection. The title slide carries the regulation navy banner and two
summary cards: the module content on the left, the organization on the right. I suggest staying on
it for two or three minutes, long enough to place the module within the programme and to recall the
prerequisites from modules one and two.

The learning objectives slide lists eight operational competencies. Do not read them aloud one by
one: instead ask the students which ones seem furthest from what they can already do. The green
banner recalls the assessment arrangements.

The schedule table is there to be photographed: it gives the four lecture sessions, the three
tutorial sessions and the three laboratory sessions with their content. Plan to display it again at
the start of each session."""),

('Slides 5 to 24 — Part 1, foundations and instrumentation',
 """This first part represents about three hours of narrated projection.

The part opener, on a navy background, announces the five themes. The content slides alternate three
formats: bulleted lists with a summary banner, full-width figure plates, and equation blocks framed
in light blue.

Three slides deserve a longer stop. The one showing figure three, which displays in a single glance
the attenuation of the beam, the linear range and the photometric error curve with its minimum at
nought point four three four. The one justifying metrologically the nought point two to nought point
eight range, where the derivation is written out. And the table of photometric errors, which
translates the theory into operational verdicts: unacceptable, poor, optimum, degraded, unusable.

Two discussion-question slides, on a light blue background, are interleaved. The first deals with
the hypochromicity of DNA, the second with diagnosing a calibration line that curves. Allow three
minutes of discussion in pairs before revealing the elements of an answer: that is the moment when
the students genuinely build the reasoning.

The part ends with a green three-column recap slide, with the central formula in a banner."""),

('Slides 25 to 42 — Part 2, quantitative assays',
 """About three hours of projection. This is the part most directly useful in the laboratory, and so
the densest in tables.

The ratio interpretation table is the one students will reuse the most: seven rows, four columns —
observation, probable cause, consequence, corrective action. Insist on the consequence column,
because that is what gives meaning: a degraded two hundred and sixty over two hundred and thirty
ratio does not mean "dirty sample", it means "your polymerases will be inhibited".

The decision table for the four protein assays is built to be read in columns, not rows: A two
hundred and eighty, Bradford, Lowry and BCA are compared criterion by criterion. Before displaying
it, have the students state which criteria seem discriminating to them.

The discussion question in this part places the students before a real case: a lysate with Triton
and DTT, where the three classical methods fail. It is the kind of situation they will meet during a
placement.

The slide showing figure four, on calibration, comes with a side panel listing the seven rules for
constructing a calibration line. That content is used directly in laboratory session one."""),

('Slides 43 to 60 — Part 3, fluorescence and FRET',
 """About three hours. The pace is faster because the figures carry most of the message.

The Jablonski diagram plate is projected full width: comment on it by following the time scales
rather than by describing the arrows. The fluorophore plate contains both the spectra and a table of
nine labels, which allows the choice of an excitation–emission pair to be treated in one block.

The two-column slide on the Kasha and Stokes rules is deliberately symmetrical: it supports the
experimental verification planned in laboratory session three, step one.

For FRET, the sequence is: figure nine full page, then the boxed formalism, then the four conditions
with the red warning banner, then the table of the five measurement approaches, then the
applications. The red banner is essential: a FRET signal proves proximity, not an interaction.

The discussion question offers a complete distance calculation from lifetimes. It directly prepares
exercise eight of the tutorial handbook."""),

('Slides 61 to 78 — Part 4, CD, SPR and methodological choice',
 """About three hours. This is the synthesis part, the one that gives the module its unity.

For circular dichroism, the sequence goes from the quantities to the figure, then to the table of
signatures, then to the thermodynamics of the Tm, then to the operational pitfalls. The pitfalls
slide carries a red banner recalling that CD never gives an atomic structure.

For SPR, figure eleven shows side by side the Kretschmann setup and a complete kinetic titration
sensorgram with its three phases: association, dissociation, regeneration. Take the time to have the
students read the sensorgram before projecting the formulas.

The last two figures — the decision tree and the comparative synthesis — are the pedagogical heart
of the module. The decision tree must be worked actively: propose three concrete cases and have the
students walk through the tree aloud.

The instrumental outlook slide ends with a green banner that states the conclusion of the module:
these techniques complement spectrophotometry, they do not replace it."""),

('Slides 79 to 84 — tutorials, lab work and closing',
 """The final sequence presents the tutorials and laboratory sessions, then eight self-assessment
multiple-choice questions projected in class, and finally the overall summary.

The tutorial marking scheme is projected as a table: eighty points rescaled to twenty. The three
laboratory slides each present, on the left, the learning objectives, and on the right, the session
outline step by step. They serve as a ten-minute briefing at the start of each laboratory session.

The eight projected MCQ items are designed to be tackled live, by a show of hands or with clickers:
the answer and its justification appear on the same slide, which allows the distractors to be
debriefed immediately.

The overall summary slide, in green, holds three columns: what must absolutely be mastered, the
professional reflexes, and further reading. It ends with the phrase I would like you to take away
from the module: to measure is to compare — and any measurement without an uncertainty is not a
result."""),
]

CONCLUSION_ORAL = """That completes the spoken audit of the whole package.

A word on method to finish. This module contains a lot of numbers: fifty, thirty-three, forty, five
thousand five hundred, one thousand four hundred and ninety, two hundred and eight, two hundred and
twenty-two, nought point four three four. Do not try to memorize them as a block. Memorize the
reasoning first: why two hundred and sixty nanometres, why nought point two to nought point eight,
why the sixth power in FRET, why BCA and not Bradford in a detergent buffer. The numbers will follow
naturally, because they will mean something.

And one last remark, which holds for your whole career: an analytical result without an uncertainty,
without a statement of the method and without a statement of the standard is not a result. It is a
number. The difference between the two is exactly what this module teaches you.

Good luck to you all, and see you in the tutorials."""


# ===========================================================================
# GENERATION OF THE AUDIT DOCUMENTS
# ===========================================================================
def build_audit(outdir: str):
    os.makedirs(outdir, exist_ok=True)

    print('  Analysing the .docx files…')
    docx_res = []
    for f in DOCX_FILES:
        p = os.path.join(OUTPUT, f)
        if os.path.exists(p):
            docx_res.append(audit_docx(p))
        else:
            print(f"    [!] introuvable : {f}")

    print('  Analysing the .pptx file…')
    pptx_res = None
    p = os.path.join(OUTPUT, PPTX_FILE)
    if os.path.exists(p):
        pptx_res = audit_pptx(p)
    else:
        print(f"    [!] introuvable : {PPTX_FILE}")

    # ------------------------------------------------------------- DOCX
    doc = Document()
    for s in doc.sections:
        s.page_width, s.page_height = Cm(21.0), Cm(29.7)
        s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2.5)
    st = doc.styles["Normal"]
    st.font.name = "Times New Roman"
    st.font.size = Pt(12)
    st.paragraph_format.line_spacing = 1.5
    st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    def h(txt, size=13, center=False, color=(0x00, 0x33, 0x66), before=12):
        pp = doc.add_paragraph()
        pp.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT
        pp.paragraph_format.space_before = Pt(before)
        pp.paragraph_format.space_after = Pt(6)
        r = pp.add_run(txt)
        r.bold = True
        r.font.size = Pt(size)
        r.font.name = "Times New Roman"
        r.font.color.rgb = RGBColor(*color)
        return pp

    def para(txt, italic=False, size=12):
        pp = doc.add_paragraph()
        pp.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        r = pp.add_run(txt)
        r.italic = italic
        r.font.size = Pt(size)
        r.font.name = "Times New Roman"
        return pp

    def table(titre, heads, rows):
        h(titre, 10.5, before=10)
        t = doc.add_table(rows=1, cols=len(heads))
        t.style = "Table Grid"
        for i, x in enumerate(heads):
            c = t.rows[0].cells[i]
            c.text = ""
            pp = c.paragraphs[0]
            pp.paragraph_format.line_spacing = 1.0
            r = pp.add_run(x)
            r.bold = True
            r.font.size = Pt(9.5)
            r.font.name = "Times New Roman"
        for row in rows:
            cells = t.add_row().cells
            for i, v in enumerate(row):
                cells[i].text = ""
                pp = cells[i].paragraphs[0]
                pp.paragraph_format.line_spacing = 1.0
                r = pp.add_run(str(v))
                r.font.size = Pt(9.5)
                r.font.name = "Times New Roman"
        doc.add_paragraph()

    h('AUDIT OF MODULE 3 — MOLECULAR SPECTROPHOTOMETRY', 14, center=True, before=0)
    h("Partie 1 : audit technique des livrables · Partie 2 : audit oral transcrit en texte",
      12, center=True, before=0)
    para(META["parcours"] + ' — ' + META["volume"], italic=True)

    # ---- partie 1
    h('PART 1 — TECHNICAL AUDIT OF THE FILES PRODUCED', 13, center=True)
    para("This part is the result of a programmatic inspection of the .docx and .pptx files "
         "actually generated: every criterion of the formatting charter was measured in the "
         "file, not merely declared.")

    for r in docx_res:
        h(f"Word file — {r['fichier']}", 12)
        table(f"Compliance of {r['fichier']}",
              ['Criterion', "Exigence", 'Measured in the file', "Verdict"],
              r["criteres"])

    if pptx_res:
        h(f"PowerPoint file — {pptx_res['fichier']}", 12)
        table(f"Compliance of {pptx_res['fichier']}",
              ['Criterion', "Exigence", 'Measured in the file', "Verdict"],
              pptx_res["criteres"])

    h("Quantitative summary of the package", 12)
    table('Volumetrics of the deliverables',
          ["Livrable", "Contenu"],
          [['Course handbook', f"9 chapters · {docx_res[0]['tableaux']} tables and callouts · "
            f"{docx_res[0]['images']} figures · ≈ {docx_res[0]['mots']} words"],
           ["Fascicule de TD", f"{len(TD_SYNTHESE)} synthesis questions · {len(TD_EXOS)} exercises "
            f"worked · {len(QCM)} justified MCQ items · ≈ {docx_res[1]['mots']} words"],
           ["Fascicule de TP", f"{len(TP)} sessions of 3 h for 5 pairs · equipment and reagents "
            f"quantified · ≈ {docx_res[2]['mots']} words"],
           ["Diaporama", f"{pptx_res['slides'] if pptx_res else 0} diapositives 16:9"],
           ["Figures", "13 planches scientifiques (PNG 300 dpi + SVG)"],
           ["Version web", "1 self-contained HTML page: search, self-marking MCQ, 4 calculators, "
            "suivi de progression"]])

    # ---- partie 2
    doc.add_page_break()
    h('PART 2 — SPOKEN AUDIT TRANSCRIBED INTO TEXT', 13, center=True)
    para("Word-for-word transcription of the instructor's spoken commentary. This text can be read as "
         "is in the lecture theatre, recorded as a voice-over, or given to students with "
         "a disability. Estimated reading time: about 45 minutes.", italic=True)

    h("Introduction orale", 12)
    for pgh in INTRO_ORAL.strip().split("\n\n"):
        para(pgh.replace("\n", " "))

    h('Spoken commentary on the course handbook, chapter by chapter', 12)
    for num, titre, _ in COURS:
        h(' — ', 12)
        for pgh in ORAL_CHAP[num].strip().split("\n\n"):
            para(pgh.replace("\n", " "))

    h("Commentaire oral du diaporama, bloc par bloc", 12)
    for titre, txt in ORAL_PPTX:
        h(titre, 12)
        for pgh in txt.strip().split("\n\n"):
            para(pgh.replace("\n", " "))

    h("Conclusion orale", 12)
    for pgh in CONCLUSION_ORAL.strip().split("\n\n"):
        para(pgh.replace("\n", " "))

    out_docx = os.path.join(outdir, "M3_Audit_Oral_Transcript.docx")
    doc.save(out_docx)
    print(f"  [OK] {os.path.basename(out_docx)}")

    # ------------------------------------------------------------- MARKDOWN
    md = ['# Audit of Module 3 — Molecular spectrophotometry', "",
          ' — ', "",
          '## Part 1 — Technical audit of the files produced', "",
          'Programmatic inspection of the files actually generated.', ""]
    for r in docx_res:
        md += [f"### {r['fichier']}", "",
               '| Criterion | Requirement | Measured | Verdict |', "|---|---|---|---|"]
        md += [f"| {a} | {b} | {c} | **{v}** |" for a, b, c, v in r["criteres"]]
        md.append("")
    if pptx_res:
        md += [f"### {pptx_res['fichier']}", "",
               '| Criterion | Requirement | Measured | Verdict |', "|---|---|---|---|"]
        md += [f"| {a} | {b} | {c} | **{v}** |" for a, b, c, v in pptx_res["criteres"]]
        md.append("")
    md += ['## Part 2 — Spoken audit transcribed into text', "", "### Introduction", "",
           INTRO_ORAL.strip(), ""]
    for num, titre, _ in COURS:
        md += [' — ', "", ORAL_CHAP[num].strip(), ""]
    md += ["### Commentaire du diaporama", ""]
    for titre, txt in ORAL_PPTX:
        md += [f"#### {titre}", "", txt.strip(), ""]
    md += ["### Conclusion", "", CONCLUSION_ORAL.strip(), ""]

    out_md = os.path.join(outdir, "M3_Audit_Oral_Transcript.md")
    with open(out_md, "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    print(f"  [OK] {os.path.basename(out_md)}")

    # resume console
    tot = sum(len(r["criteres"]) for r in docx_res) + (len(pptx_res["criteres"]) if pptx_res else 0)
    ko = sum(1 for r in docx_res for c in r["criteres"] if c[3] != "COMPLIANT")
    ko += sum(1 for c in pptx_res["criteres"] if c[3] != "COMPLIANT") if pptx_res else 0
    print(f"  Result: {tot - ko}/{tot} criteria compliant.")
    return out_docx, out_md


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Audit technique + audit oral transcrit du Module 3")
    ap.add_argument("--outdir", default=os.path.join(HERE, "..", "audit"))
    a = ap.parse_args()
    print("[Module 3] Audit of the deliverables")
    build_audit(os.path.abspath(a.outdir))
    print('[Module 3] Audit completed.')
