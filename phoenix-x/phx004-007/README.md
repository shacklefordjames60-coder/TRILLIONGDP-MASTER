# Phoenix-X PHX-004–007
Independent research prototype, not an official SETI Institute project.

## Reproduce
Node.js 18+: `node --input-type=module -e "import {selftest} from './phoenix.mjs'; console.log(JSON.stringify(selftest(),null,2))"`

PHX-004: integer-bin quadratic trajectory integration (no interpolation).
PHX-005: narrowband/broadband morphology and aligned off-source comparison; neither establishes natural or technological origin. Real cadences require time/frequency alignment, propagation of frequency drift and sensitivity matching.
PHX-006: phase-moment heuristic on complex IQ, not power-only filterbanks. BPSK-like structure is neither uniquely BPSK nor evidence of ETI. Carrier offsets and noise are not handled by this prototype.
PHX-007: JSON waterfall import with declared SHA-256 provenance and signed axes; caller must verify original file hash. Convert a small bounded frequency/time window using blimpy, preserve metadata and source hash. Input keys: source, sourceSha256, dtSeconds, dfHz, f0Hz, power (time-major finite matrix). Grid search expects bins/sample and bins/sample^2; physical() converts units. Scores after row MAD normalization are not calibrated Gaussian significance, and there is no trials correction. Do not use for survey-scale searches or claims.

Raw data download attempted but DNS resolution failed. No raw telescope data analyzed. Published turboSETI DAT fixture is a parser benchmark only (Voyager 1, known human spacecraft). Synthetic tests use deterministic Gaussian samples; not independently validated. For real replay: acquire original HDF5/FIL, hash bytes, use blimpy to extract a bounded window, reproduce a known carrier, compare to turboSETI, then evaluate separate on/off scans and injection-recovery. No candidate can be declared confirmed by this code.

Sources:
- https://seti.berkeley.edu/opendata/
- https://blimpy.readthedocs.io/en/latest/overview.html
- https://github.com/UCBerkeleySETI/turbo_seti/blob/master/README.md (published DAT row)
- https://www.nature.com/articles/s41550-021-01508-8 (BLC1 verification)
