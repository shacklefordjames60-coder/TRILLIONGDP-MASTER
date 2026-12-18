# JS-PHSE-001 — JShackleford Photonic Hidden-State Engine

Research attribution: James Marcelle Shackelford / Trillion GDP Consulting.
Status: SIMULATED_NOT_EXPERIMENTAL. Research module v0.2.0 (2026-12-18).

## Reproduce
With Node.js 20+ from this directory:

    node phse.mjs
    node coupled.mjs

Both modules export simulate and selfTest; the command prints JSON checks and exits with an error on failed assertions. No third-party dependencies.

- phse.mjs (v0.1.0): prescribed electronic/lattice modulation baseline.
- coupled.mjs (v0.2.0, JS-PHSE-016): coupled single-particle tight-binding chain and one classical staggered bond coordinate, driven by a prescribed Peierls phase. The lattice force is derived from the same energy functional as the electronic Hamiltonian. RK4 integrates the coupled state and optical work without renormalization.

## Evidence
v0.1.0: 11 checks passed in its original session (not rerun for this release).
v0.2.0: 17 checks passed in a JavaScript execution environment in the current session. GitHub Actions and Node CLI execution were not independently verified.
The committed source was retrieved and checked for exact content equality.

| Check | Maximum absolute residual |
|---|---:|
| Driven norm | 7.040201754904274e-11 |
| Undriven norm | 1.2873901944487898e-10 |
| Undriven energy (eV) | 2.6902924332716793e-11 |
| Driven energy minus work (eV) | 1.6849890788206423e-9 |
| Decoupled oscillator (dimensionless q) | 3.3189943848821457e-12 |
| Force vs finite-difference energy gradient (eV) | 6.170524161075441e-13 |
| Fine/medium final state difference (mixed numerical coordinates) | 9.452507255589276e-8 |

Refinement ratio (medium-fine)/(coarse-medium) = 0.06243636112230735, consistent with fourth-order convergence for the chosen case.

## Scope and next gate
All model parameters are illustrative. One classical coordinate is not a material-specific lattice. No many-body interactions, thermal bath, physical polarization, optical constants, experimental fit, switching performance, metastability or novelty claim is established. The next gate is an independently checked weak-field optical response model and calibration to published spectra and material parameters.

Inspiration: Banu et al., Physical Review Letters, DOI https://doi.org/10.1103/x43y-61c1 ; institutional summary https://www.isct.ac.jp/en/news/mgy32nipxgp2 . This repository does not claim authorship of that research.
