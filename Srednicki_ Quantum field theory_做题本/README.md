# Srednicki: Quantum Field Theory — Problem Workbook

The complete numbered **Problems** from the supplied English textbook, with the original English wording, subparts, hints, and equation numbers retained. No translation or solutions have been added. A search of the full source found no independently labelled worked Examples.

- Source: `(Srednicki) Quantum field theory.pdf`, 659 PDF pages.
- Coverage: all 97 source chapters; **255 problems** in 82 chapters. The 15 chapters without numbered Problems remain listed in the contents without extra blank worksheets.
- Figures: **12 cited source figures**, redrawn as **2 TikZ files containing 46 diagram panels**. Only figures directly cited in Problems 9.1 and 9.4 are included.
- Referenced equations: **237 direct citations**, covering **203 different directly cited original equations**, supplied alongside the 122 relevant problems. Additional original equations and definitions are included where needed for context. Equations already printed in a problem are not duplicated.
- Layout: each problem begins on a fresh page. Short reference blocks follow its statement; larger blocks use clearly labelled reference sheets immediately afterward. Different problems never share a page. All inline mathematics uses `\displaystyle`, with a 5 pt minimum interline clearance for tall expressions.

Final PDF: **263 pages** (cover + 6 contents pages + 255 question pages + 1 equation-reference continuation page). The supplied reference material contains **224 distinct numbered original formulas** in total, including 21 contextual equations.

## Files and building

`main.tex` and `preamble.tex` define the workbook; `chapters/` contains the 97 chapter files, `figures/chapter9/` the TikZ diagrams, and `references/chapterN/` the equation fragments for individual problems. Cleaned English source Markdown and the source-page/reference manifest are under `ocr/text_layer/`.

```powershell
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
python ../scripts/verify_book.py . --mode B
```

The source has an embedded text layer. No OCR model or inference backend was started; mathematical notation was reconstructed and checked against rendered source pages. The original textbook PDF is kept locally and excluded from the publication commit.

## Source conventions and apparent misprints

Problem title `N-M` corresponds to original Problem `N.M`. Parenthesized equation numbers remain the original textbook numbers. Only formulas directly cited by the problem are copied; references inside those copied formulas are not recursively expanded. Minimal original English definitions and prose expressly targeted by a problem are included when needed.

Original mathematical and cross-reference oddities have been retained rather than silently rewritten. These include the inequalities in Problem 8.5; the stray denominator `x` in Eq. (21.1); the coefficients/references in Problems 29.1–29.2; the skipped subpart d) in Problem 36.4; the mass comparison in Problem 49.1; Eq. (66.31); the wording of Problem 86.1(a); the helicity mismatch between Problem 81.2 and its cited Eq. (81.55); the repeated d) label in Problem 94.2; and the references in Problems 95.5(b) and 97.4(d). For Problem 97.4(d), the printed citation (88.30) is retained and the relevant pion–nucleon interaction (83.30) is also supplied with an explicit cross-reference note.

## Chapter counts

| Chapter | Original title | Problems | Direct equation citations |
| --- | --- | ---: | ---: |
| 1 | Attempts at relativistic quantum mechanics | 3 | 8 |
| 2 | Lorentz invariance | 9 | 15 |
| 3 | Canonical quantization of scalar fields | 5 | 5 |
| 4 | The spin-statistics theorem | 1 | 1 |
| 5 | The LSZ reduction formula | 1 | 0 |
| 6 | Path integrals in quantum mechanics | 1 | 1 |
| 7 | The path integral for the harmonic oscillator | 4 | 6 |
| 8 | The path integral for free-field theory | 8 | 15 |
| 9 | The path integral for interacting field theory | 5 | 0 |
| 10 | Scattering amplitudes and the Feynman rules | 5 | 2 |
| 11 | Cross sections and decay rates | 4 | 0 |
| 12 | Dimensional analysis with {$ℏ=c=1$}{hbar = c = 1} | 3 | 0 |
| 13 | The Lehmann–Källén form of the exact propagator | 1 | 1 |
| 14 | Loop corrections to the propagator | 7 | 1 |
| 15 | The one-loop correction in Lehmann–Källén form | 2 | 2 |
| 16 | Loop corrections to the vertex | 2 | 0 |
| 17 | Other 1PI vertices | 1 | 1 |
| 18 | Higher-order corrections and renormalizability | 1 | 0 |
| 19 | Perturbation theory to all orders | 0 | 0 |
| 20 | Two-particle elastic scattering at one loop | 2 | 1 |
| 21 | The quantum action | 3 | 3 |
| 22 | Continuous symmetries and conserved currents | 3 | 6 |
| 23 | Discrete symmetries: $P$, $T$, $C$, and, $Z$ | 0 | 0 |
| 24 | Nonabelian symmetries | 4 | 4 |
| 25 | Unstable particles and resonances | 0 | 0 |
| 26 | Infrared divergences | 0 | 0 |
| 27 | Other renormalization schemes | 1 | 0 |
| 28 | The renormalization group | 3 | 0 |
| 29 | Effective field theory | 2 | 1 |
| 30 | Spontaneous symmetry breaking | 0 | 0 |
| 31 | Broken symmetry and loop corrections | 0 | 0 |
| 32 | Spontaneous breaking of continuous symmetries | 3 | 2 |
| 33 | Representations of the Lorentz group | 2 | 6 |
| 34 | Left- and right-handed spinor fields | 4 | 5 |
| 35 | Manipulating spinor indices | 4 | 9 |
| 36 | Lagrangians for spinor fields | 5 | 4 |
| 37 | Canonical quantization of spinor fields I | 1 | 4 |
| 38 | Spinor technology | 4 | 3 |
| 39 | Canonical quantization of spinor fields II | 4 | 1 |
| 40 | Parity, time reversal, and charge conjugation | 1 | 0 |
| 41 | LSZ reduction for spin-one-half particles | 1 | 3 |
| 42 | The free fermion propagator | 1 | 1 |
| 43 | The path integral for fermion fields | 0 | 0 |
| 44 | Formal development of fermionic path integrals | 0 | 0 |
| 45 | The Feynman rules for Dirac fields | 2 | 1 |
| 46 | Spin sums | 0 | 0 |
| 47 | Gamma matrix technology | 3 | 3 |
| 48 | Spin-averaged cross sections | 5 | 4 |
| 49 | The Feynman rules for Majorana fields | 1 | 0 |
| 50 | Massless particles and spinor helicity | 5 | 9 |
| 51 | Loop corrections in Yukawa theory | 3 | 1 |
| 52 | Beta functions in Yukawa theory | 3 | 2 |
| 53 | Functional determinants | 0 | 0 |
| 54 | Maxwell's equations | 0 | 0 |
| 55 | Electrodynamics in Coulomb gauge | 2 | 18 |
| 56 | LSZ reduction for photons | 1 | 6 |
| 57 | The path integral for photons | 0 | 0 |
| 58 | Spinor electrodynamics | 2 | 0 |
| 59 | Scattering in spinor electrodynamics | 3 | 0 |
| 60 | Spinor helicity for spinor electrodynamics | 4 | 4 |
| 61 | Scalar electrodynamics | 2 | 0 |
| 62 | Loop corrections in spinor electrodynamics | 3 | 1 |
| 63 | The vertex function in spinor electrodynamics | 1 | 0 |
| 64 | The magnetic moment of the electron | 1 | 0 |
| 65 | Loop corrections in scalar electrodynamics | 2 | 4 |
| 66 | Beta functions in quantum electrodynamics | 4 | 1 |
| 67 | Ward identities in quantum electrodynamics I | 2 | 0 |
| 68 | Ward identities in quantum electrodynamics II | 3 | 1 |
| 69 | Nonabelian gauge theory | 2 | 1 |
| 70 | Group representations | 6 | 5 |
| 71 | The path integral for nonabelian gauge theory | 0 | 0 |
| 72 | The Feynman rules for nonabelian gauge theory | 1 | 0 |
| 73 | The beta function in nonabelian gauge theory | 3 | 0 |
| 74 | BRST symmetry | 1 | 0 |
| 75 | Chiral gauge theories and anomalies | 1 | 0 |
| 76 | Anomalies in global symmetries | 1 | 2 |
| 77 | Anomalies and the path integral for fermions | 2 | 3 |
| 78 | Background field gauge | 2 | 0 |
| 79 | Gervais–Neveu gauge | 0 | 0 |
| 80 | The Feynman rules for $N\times N$ matrix fields | 4 | 2 |
| 81 | Quantum chromodynamics | 6 | 7 |
| 82 | Wilson loops, lattice theory, and confinement | 1 | 1 |
| 83 | Chiral symmetry breaking | 8 | 8 |
| 84 | Spontaneous breaking of gauge symmetries | 1 | 0 |
| 85 | Spontaneously broken abelian gauge theory | 0 | 0 |
| 86 | Spontaneously broken nonabelian gauge theory | 1 | 0 |
| 87 | The standard model: gauge and Higgs sector | 5 | 2 |
| 88 | The standard model: lepton sector | 7 | 8 |
| 89 | The standard model: quark sector | 5 | 2 |
| 90 | Electroweak interactions of hadrons | 7 | 9 |
| 91 | Neutrino masses | 1 | 0 |
| 92 | Solitons and monopoles | 6 | 5 |
| 93 | Instantons and theta vacua | 6 | 6 |
| 94 | Quarks and theta vacua | 2 | 4 |
| 95 | Supersymmetry | 6 | 2 |
| 96 | The minimal supersymmetric standard model | 2 | 0 |
| 97 | Grand unification | 5 | 4 |

**Total: 255 problems; 237 direct equation citations; 203 different referenced equations.**
