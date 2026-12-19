# DARK-MATTER Ω v0.1.0

Standalone research prototype | Trillion GDP | 2026-12-19

Run with Node.js: `node SCI-NETv2/DARK-MATTER-OMEGA/engine.mjs`.

## Producer-side benchmark

Engine commit: 11d316918c3ce014780afb50bc953b7be3d6422d
Engine blob: a5746967fcc449e4509cde87c381c7af5a9573a2

- 320/320 deterministic assertions passed in the authoring JavaScript runtime; exact source round-trip verified after publication. Node CLI wrapper not independently executed.
- Order 64, 257 bins, 100 finite-difference replays: 214,500 exact BigInt checks in 22 ms (single run, environment-specific, excludes histogram moment construction).
- Direct binomial summation would use 47,905 terms per replay; difference table visits 2,145 entries per replay. This is an operation-count comparison, not a measured runtime speedup.
- Xenon-like target mass 122 GeV/c², recoil 248 keV: minimum speed 1,039.7048568847972 km/s for 50 GeV/c² and 486.60605220480323 km/s for 200 GeV/c². Hypothetical input, not evidence of an observed event.
- Known background 100, injected expected signal 50: Asimov local expected Z = 4.65183108382595.
- Discovery gate: HOLD; simulated inputs only.

## Equations

- Missing transverse momentum: p_miss = -sum(p_visible); magnitude = hypot(px, py).
- Reduced mass: mu = m_chi*m_T/(m_chi+m_T).
- Elastic recoil: v_min/c = sqrt(m_T*E_R/(2*mu^2)); E_R in GeV for masses expressed in GeV in natural units.
- Counting sensitivity: Z_A = sqrt(2*((s+b)*ln(1+s/b)-s)), known background only.
- Histogram moments: m_k = sum_i n_i*(i/(B-1))^k, for B bins and integer nonnegative counts n_i.
- Necessary finite Hausdorff test: sum_j (-1)^j binom(r,j) m_(k+j) >= 0.
- Additional necessary Gram check: m_0*m_2 >= m_1^2.

CMIE method sources, read at commit 71da2274ae377cc3ceb7855baaceae11d94606a7: SCI-NETv2/JMS-GRH-17000000/src/moments_m0171.py, spectral_m0168.py and spec/M0242_BERNSTEIN.md. No Riemann hypothesis assumption or modification to that archive. Finite checks do not establish the infinite moment condition or identify dark matter.

Physics references: https://arxiv.org/abs/2509.12012 ; https://doi.org/10.1140/epjc/s10052-018-6523-4 ; https://arxiv.org/abs/1007.1727 .

## Integration and limits

Named exports provide a narrow API; standalone JavaScript, no third-party dependencies. No collider adapter, detector response, calibrated background model, cross section inference, public collision dataset, observed significance, independent replay, or CERN endorsement. No automatic discovery declaration. Keep collider and direct detection likelihoods distinct. Next: detector smearing, toy Monte Carlo signal/background injection, nuisance-parameter likelihood, independent cross-language replay, and documented collider adapter. Main branch unchanged.
