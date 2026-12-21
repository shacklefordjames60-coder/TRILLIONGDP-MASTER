# Nearby Worlds · passive evidence research

JShackleford / Trillion GDP Consulting. These are local JavaScript checkpoints for organizing hypothetical observations, testing signal structure, and preventing an interesting pattern from being mistaken for a detection. The repository contains no private observations, personal data, credentials, or transmitted messages. It contains **no raw telescope replay, discovered signal, or decoded language**.

## Reproduce

With Node.js installed, run each `.cjs` directly (no package installs or network calls):

```sh
for f in *.cjs; do node "$f" || exit 1; done
```

- Passive input and evidence: `receive-only-neuralese.cjs`, `blc1-evidence-summary.cjs`, `evidence-gate-v0.3.cjs`, `cross-telescope-v0.4.cjs`.
- Signal tests: `injected-track-benchmark.cjs`, `three-scan-benchmark.cjs`.
- Structure, ordinal, encoding and uncertainty: `neuralese-structure-test.cjs`, `letter-i-calibration.cjs`, `declared-alphabet-sequence.cjs`, `uncertain-pulse-counts.cjs`, `linear-pulse-counts.cjs`, `uncertain-frame-boundaries.cjs`.

The boundary checkpoint retained separate hypotheses for each candidate cut and checked 21,324 candidates against complete enumeration on 3,279 short synthetic frames. It assumes a low separator sample that can be observed low or conditioned low, fixed outer framing, and independent unknown samples. It treats caller-provided boundary candidates as a hypothesis list, not as evidence those boundaries exist. Different hypotheses may give different pulse counts for exactly the same trace. No decoding, transmission, autonomous actions, or source attribution.

Published reference case: [Berkeley BLC1 research and public data](https://seti.berkeley.edu/blc1/overview.html). The policy replay uses the authors' published evidence summary only. A real validation requires recording access, time-aligned controls, calibration, and independent review.
