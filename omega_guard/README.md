# OMEGA-GUARD JMIE-01 v0.1.0

Project attribution: JShackleford. Standalone Python reference implementation,
not a deployed application or a proof of the Riemann Hypothesis.

## Run regression tests

From the repository root, using Python 3.10+:

    python -m unittest discover -s tests -p test_jmie01.py -v

No third-party dependencies. 21 test cases cover exact intervals, spectral
diagnostics, matrix checks, evidence tampering and fail-closed authorization.

## Integration contract

- Risk: weighted_risk accepts rational strings or integers, normalized [0,1].
  Weights must be nonnegative and sum exactly to one.
- Residuals: residual_upper returns None for unknown tail bounds. Its additive
  model is valid only when the caller substantiates the supplied bound.
- Matrix: robust_pd is a sufficient diagonal-dominance condition, not an
  evidence-authenticity or independence certificate.
- Spectral: spectral_power is an approximate diagnostic for equally spaced
  samples, not a calibrated classifier.
- Evidence: verify_chain requires an independently trusted head. Hashes do
  not authenticate a source. Canonical encoding is a versioned Python subset.
- Governance: disposition defaults to simulation. Only authenticated upstream
  attestations may satisfy G0-G7 and source/human authorization conditions.
  ELIGIBLE_NOT_EXECUTED is not an execution command.

## Gate mapping

G0 provenance; G1 freshness/completeness; G2 numerical correctness;
G3 independent reconciliation; G4 policy/safety; G5 formal/regression checks;
G6 adversarial review; G7 audit/authorization.

## Remaining work

Connect to the actual OMEGA-GUARD backend after source review. Add authenticated
attestations, signed externally anchored checkpoints, resource limits,
telemetry calibration and independent evaluation before production use.
This module exposes no HTTP endpoints, execution adapters or credentials.
