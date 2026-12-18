# JS-PHSE-001 v0.3.0 — optical response evidence

Research attribution: JShackleford / Trillion GDP Consulting.
Classification: SIMULATED_NOT_EXPERIMENTAL.

## Reproduce
From this directory, with Node.js 20+:
    node optical.mjs

The module exports model, response, spectrum and selfTest. It uses a real symmetric Jacobi eigensolver and a frozen-coordinate single-particle chain in its nondegenerate ground state. The 21 self-test checks were executed in a JavaScript environment before publication; standalone Node CLI and GitHub Actions execution were not independently tested.

Default illustrative parameters: n=8, J=0.12 eV, g=0.04 eV per dimensionless q, q=0.02, eta=0.01 eV. The optical loss proxy maximum on the 601-point grid [0,0.6] eV is 10.937160714432672 sites^2 at 0.043 eV. Strongest dipole transition: 0.04159972912120702 eV, strength 2.6303012740098572 sites^2.

## Numerical checks
- 21/21 passed; original 11 + subsequent 17 checks are historical, not rerun here.
- Maximum eigensolver residual 2.6194324487249787e-15 eV.
- Maximum orthogonality residual 1.1102230246251565e-15.
- Energy-weighted sum rule residual 1.5265566588595902e-16 eV sites^2.
- Dipole completeness residual 2.6645352591003757e-15 sites^2.
- Origin-shift residual 4.884981308350689e-15 sites^2.
- Analytic dimer gap residual 0 eV.
- Positive-frequency loss: nonnegative at all sampled points.

## Scope
The source is a frozen-lattice linear-response model, not the nonequilibrium pump-probe spectrum of the preceding coupled module. Conductivity and absorption are proxies in lattice units, not physical optical constants. Charge, lattice spacing, volume, geometry and dielectric background are absent; broadening is phenomenological. No experimentally calibrated MOF response, metastable state, commercial window transmission or novelty claim is established.

Inspiration: https://doi.org/10.1103/x43y-61c1. The original research is attributed to its authors.

Next gate: determine whether the coupled model supports distinct stationary local minima, distinguish transient oscillations from metastability, and calibrate against experimental data before making device predictions.
