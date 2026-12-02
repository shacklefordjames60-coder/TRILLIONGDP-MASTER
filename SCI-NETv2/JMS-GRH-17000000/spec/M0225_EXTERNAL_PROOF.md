# M0.225 — External proof integration and provenance
Creator / Originator: James Marcelle Shackelford | TrillionGDP (project attribution only).
External proof: Levent Alpöge with Claude; shorter edition by Luke Sernau with collaborators and Claude.
NOT_CERTIFIED. Independent project gates remain closed.

Pinned upstream: https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207
Compact edition: Lean v4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
The five metadata files in upstream_m0225/grh-compact are unmodified selected upstream files, not a complete buildable proof.
Apache 2.0 license, NOTICE and ATTRIBUTION preserved from the same revision.
Git blob identifiers and SHA-256 digests check byte identity, not theorem truth.
All five files were retrieved by exact upstream commit, reconstructed locally with matching Git blob identifiers, and published with matching remote blob identifiers.
The dependency manifest pins nine packages; their full source trees have not been fetched or audited locally.

Five theorem names are pinned via comparator.json. Scope: classical RH and Dirichlet L-functions, including the primitive specialization; not arbitrary L-function families.
Permitted axioms: propext, Quot.sound, Classical.choice. The metadata allowlist does not independently establish actual transitive axiom use.
External verification reports: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
https://math.mit.edu/~drew/grh/ and https://math.mit.edu/~drew/shortgrh/ .
These report successful proof checks and statement matching. The compact export was reported byte-identical across two independent machines.
Expected SHA-256 of uncompressed compact solution export: ab7b4223b9bd748a1aa68bdb63afb6d6264121fc834aadba7ba3d3796c32115b (5172274528 bytes).
Expected SHA-256 of uncompressed challenge export: 20eb99a04b40f6afe1b44931e7ee82b15208542517dc588ace9634acffc41694 (354827875 bytes).
Neither export was downloaded or hashed locally.
Clay status Active on 2026-12-01: https://www.claymath.org/millennium/riemann-hypothesis/ .
Written exposition by Baiying Liu: https://arxiv.org/abs/2611.38136 ; not reviewed here.

Reproduction plan (not executed): fetch the full pinned upstream tree in an isolated environment, verify source manifest and dependency revisions, install pinned Lean, obtain dependencies, run lake build and lake env lean scripts/PrintAxioms.lean, then lake comparator --paranoid with the independently vetted challenge and the permitted axioms. Retain raw logs, exported proof digests, environment metadata and independent reviewer disposition. Do not count source files or lines as certified computational artifacts.
Lean and Lake absent in local environment; RAM approximately 5.8 GiB. Upstream documentation recommends 24 GB for source build; MIT compact lean4lean check used 7 GB. Use a separately provisioned evaluator host; no build or checker replay run here.

Observed local regression baseline 367 tests (365 passes, two expected failures); updated 375 (373 passes, two expected failures, zero unexpected).
Eight new provenance tests. No production workload, independent project approval, or certified artifacts.
