# JS-PHSE-111–120 / v1.3.0 — advanced calibration research

Attribution: JShackleford / Trillion GDP Consulting.
Classification: SIMULATED_NOT_EXPERIMENTAL.
Prior baseline: 959 checks, successful CI run 50234691341.
Calibration source: a7f5ddea5490aa62db291d315c1b99378b236b8c.
Authentication source: d851ff17d7e9235c387e2314e9a1c192f4faf05a.
Master runner: 5dd047c7809cd0661b4dad52755b53892cfa5d51.

38 unique calibration checks passed in session JavaScript execution. Nine additional native Node Ed25519 fixture tests are defined; master target is 1006. CI execution status is tracked separately. Source readback verified.

## 111–118, 120
- Gaussian instrument response with normalized sampled kernel, zero padding, extended model evaluation at boundaries. Assumed sigma=4 fs, not measured instrument resolution.
- Seeded pseudorandom Gaussian noise, not experimental covariance or shot-noise characterization.
- 101 synthetic observations, 75 train, 26 interleaved held out. Rise/decay generating parameters 30/180 fs, amplitude .7, noise sigma .01. Recovered 30/180 fs, amplitude .6970437942394145; held-out RMSE .00913698860445686.
- Finite-grid profile threshold delta chi-squared=3.841458820694124 returns one grid point in the fixture; grid is coarse and this does not establish zero uncertainty or validated confidence coverage. No global identifiability certificate.
- BIC (assumed known independent Gaussian errors) 81.22920476554341 vs decay-only 4095.1077547124623. Synthetic generating model preferred; no physical mechanism inference.
- Windowed STFT recovers synthetic tone .125/fs, amplitude .8. Spectral-weight ratio threshold is a proxy, not a BOW phase detector.
- Resonant Rabi probability sin²(area cos(theta)/2) for assumed fixed linear dipole; not experimentally calibrated polar dynamics.
- Master gate remains HOLD, even with supplied evidence booleans.

## 119 evidence authentication
Native Node crypto verifies Ed25519 signature over fixed-order domain-separated metadata and SHA-256 digest of actual bytes against caller-provided authority-to-public-key map. Tests use ephemeral fixture keys; no private keys published. Rejects changed payload, metadata/class, untrusted authority, wrong public key, malformed or tampered signature, and private key in trust map.
Trust map must be provisioned independently; signatures do not establish actual laboratory identity, measurement validity, authorization, freshness, revocation or completeness. No authenticated experimental dataset exists in this release.

## Reproduce
Node.js 20+; run node research/JS-PHSE-001/master-regression.mjs at the pinned runner commit. No third-party dependencies. No merge to main, release tag, physical experiment, deployment or patent filing.

Next: refined profiles and uncertainty coverage, correlated noise, measured IRF and independent-run validation; authenticated data from actual laboratory; no experimental certification until review.
