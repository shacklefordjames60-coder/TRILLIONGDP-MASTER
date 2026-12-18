# JS-PHSE-141–150 / v1.6.0

Attribution: JShackleford / Trillion GDP Consulting.
Classification: SIMULATED_NOT_EXPERIMENTAL.
Numerical source: ccd57ceb7ee9fac7350f66594daa3155e65e4fdc.
Transactional source: b6abd1ddc775d8ef01a3942c9b17c44af0b92f14.
Master runner: 5dd5c059ec1d887c55fdffdd61c7de154c073235.
38 unique numerical checks passed in session JavaScript. 13 native SQLite tests defined. Master target 1149. Source readback exact.

## Results
141: nonlinear transient grid fit with known AR(1) covariance and assumed Gaussian instrument response. Synthetic noiseless fixture recovered rise 30 fs, decay 180 fs, amplitude .7; weighted residual 4.798246456477002e-28. No measured covariance or noisy nonlinear coverage.
142: known-normal-mean interval coverage in 4000 simulated experiments of size 16: 3795 covered, .94875, Monte Carlo SE .0034865254. Not nonlinear confidence coverage.
143: single-chain random-walk MH normal target, 30000 iterations, 27000 retained, mean -.00191165849, variance .9890244662, acceptance .5929333333. No multichain convergence or ESS certification.
144: finite grid for sin(x) on [-4,4], conditional Lipschitz constant 1, lower -1.00399609028, upper -.99999609028. Floating-point calculation, not rigorous interval certificate or general global optimizer.
145: four-site half-filled extended Hubbard chain, 36-dimensional fixed spin sector, J=.12, U=.8, nearest-neighbor V=.15 eV. Ground energy estimate .25879635065 eV, eigenpair residual 9.83144523657e-12 eV, 394 iterations. Prior V=0 benchmarks checked. Not a first-principles MOF Hamiltonian.
146: constrained maximum likelihood for independent ideal Pauli binomial counts, numerical multiplier bisection. Symmetric fixture projects to [.7071067812,.7071067812,~0]. No detector calibration or statistical uncertainty.
147: 36 ordered candidate oscillator shape pairs, nonnegative strength fitting, synthetic complex spectrum. Recovered resonances 1.4/2.1 eV, damping .1/.2 eV, strengths .8/1.7, SSE 1.29622788977e-29. Finite-grid same-model benchmark, not measured optical constants.
148: heuristic standardized residual excursion labels; not trained classification or measured false-alarm rates.
149: Node SQLite local ledger, WAL, FULL synchronous, BEGIN IMMEDIATE, unique authority/evidence ID. Signed freshness verified before insertion. Tests cover reopen, sequential second handle, key rotation, revocation, expiry, capacity and closed handle. No concurrent process stress, crash/power-loss, rollback attack, filesystem tampering or distributed database certification. Trust roots, clock and database path external; ephemeral test keys only.
150: master research runner and hard experimental HOLD. Separate primitives, not a calibrated physical device.

## Reproduce
Node.js 22.13+ required for new native SQLite module; Node 24 recommended. Run node research/JS-PHSE-001/master-regression.mjs at pinned runner commit. Earlier Node 20 reproduction guidance no longer applies to full v1.6.0 suite. No external packages or live services needed.
No main merge, deployment, release tag or patent filing. No raw experimental data acquired.

Next: covariance-aware noisy coverage; multichain convergence diagnostics; independent extended-Hubbard cross-solver; calibrated tomography; concurrent-process and crash recovery testing, externally anchored evidence audit, actual laboratory data acquisition.
