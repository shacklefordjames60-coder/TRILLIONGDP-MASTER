# JS-NIP-001 v0.7.0 — JS-081–100
Research attribution: JShackleford. Offline, local research only.
081–085: opcode observations, empirical transitions, paired-anchor bijection, mapped encoding, inverse decoding.
086–090: exact polynomial multiplication, normalization, integer-polynomial identity, direct evaluation, differential checks.
091–095: codebook digest, pinned decode, transcode, synthetic interoperability, exact observed accuracy.
096–100: versioned envelope, receiving contract, graph verification, fail-closed gate, report.
Results: 256 regression tests (230 inherited, 26 new); 8405/8405 synthetic alphabet round trips; polynomial identity and direct checks at 401 distinct points for each of two expressions.
The mapping is learned from explicit paired opcode anchors, not emergent model representations. The polynomial identity concerns mathematical integers; bounded runtime overflow behavior is not certified. The envelope is not sender-authenticated. Real cross-model interoperability, production readiness and independent formal certification are not established. External execution is disabled. No database-lane files changed.
Run: python -m unittest discover -v
