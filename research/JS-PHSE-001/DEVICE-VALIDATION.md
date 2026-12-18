# JS-PHSE-022–030 / v0.4.0 validation record

Attribution: JShackleford / Trillion GDP Consulting.
Classification: SIMULATED_NOT_EXPERIMENTAL.
Source: devices.mjs, commit cb2f8679a1ba4923fb02a8ccef8f0350ae6e4625.
Run with Node.js 20+: node devices.mjs.
45 numerical checks executed in the JavaScript execution environment prior to upload; exact source readback verified. The earlier 49 checks are historical, not rerun. Node CLI and GitHub Actions were not independently executed.

## Scope and outcomes
- 022: alternative adiabatic onsite-coupled dimer U=K q^2/2-sqrt(J^2+g^2 q^2)-F q. Two equal minima exist if g^2>KJ. This is not the bond-coupled Hamiltonian from coupled.mjs. Default J=.12, g=.20, K=.15, q dimensionless. Minima ±1.190704739966117, barrier .04033333333333336 eV, spinodal generalized force .05303858791683963 eV per unit q. Symmetric wells are not evidence of a metastable polar phase or finite retention.
- 023/029: quasistatic tilted potential sweep, no optical drive dynamics. Below threshold: zero switches. Above threshold at 1.25 times spinodal force: two switches and return to starting state, work .24806521119546568 eV at 400 steps per half-cycle, .24754681573711035 eV at 1600. Positive dissipated work means state restoration, not thermodynamic reversibility. Sampled work ranking is grid-sensitive and does not establish a global optimum.
- 024/027: coherent normal incidence passive multilayer scattering, no material calibration. Hypothetical 200 nm layer at 550 nm, n=1.7, k=.005 (clear) or .35 (dark), air incident medium and n=1.5 substrate. T=.9095675217723036 and .18761421941642606 respectively. Difference=.7219533023558775. No visible-band or solar-weighted transmission, switching, durability or real glazing validation.
- 025: ideal threshold readout of two assumed transmission levels. No write mechanism, read noise, retention, endurance, or connection to 022's state variable.
- 026: affine least-squares primitive checked on synthetic y=.2+.7x and a held-out exact point. No experimental data ingested; not physical calibration.
- 028: direct-edge absorption surrogate alpha=C sqrt(max(E-Eg,0)) and independent fixed background refractive index. Not a causal broadband material model or digital twin of an actual semiconductor.
- 030: ideal two-path interference XOR, all four binary inputs checked at 90% assumed throughput. Not a complete photonic computer or optical cascade.

## Numerical evidence
45/45 new checks passed: stationarity/curvature, analytical spinodal, single/critical well controls, state switching, work grid sensitivity, Fresnel interface, zero-thickness equivalence, quarter-wave antireflection, lossless conservation, passive absorption, opaque-layer stability, binary readout, synthetic calibration, absorption edge, truth tables, power conservation and invalid inputs.
Lossless multilayer R+T-1=-3.33e-16; quarter-wave reflectance 9.79e-33; synthetic holdout residual zero.
No claims of physical novelty, experimental reproduction, commercial performance, or certified device readiness.

Next gate: evaluate the energy landscape of the existing bond-coupled model itself, fit actual experimental data and establish a physically justified relationship between lattice configuration and complex optical constants. Only then integrate the separate submodels.
