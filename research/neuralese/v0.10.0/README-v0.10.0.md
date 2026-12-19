# JS-NIP-001 v0.10.0 — JS-131–140
Research attribution: JShackleford. Offline research only.
131–133: approved probe vocabulary, typed partition and minimax query selection.
134–135: bounded adaptive discovery and abstention; 136–137: separate probe evaluator and certificate replay.
138–140: context-bound HMAC certificate, single-use local challenge and verified decoding.
303 inherited and 19 new tests passed. All 12 allowed mappings recovered with 3 probes each. All 240 direct probe crosschecks and 8748 held-out structural and semantic comparisons passed. The fixed probe library is limited to five ambiguous operation symbols; adaptive selection minimizes worst-case residual ambiguity per step, not globally optimal query count.
Certificate evidence is conditional on the supplied observations and trusted key/pin. The HMAC authenticates the certificate, not subsequent expression messages. Challenge state is volatile and single-threaded. No real neural model training, external communication, production integration, or database-lane changes. No inherited files modified.
Run: python -m unittest discover -v
