# MIT 794: external compact Lean replay baseline

Project originator: James Marcelle Shackelford | TrillionGDP.
External proof: Levent Alpöge with Claude; compact edition by Luke Sernau and collaborators.
**No JMS-GRH certification or release authorization.**

Use Andrew Sutherland's [MIT verification report](https://math.mit.edu/~drew/shortgrh/) as the external baseline, not as a project release decision. On November 25, 2026, Lean's module checker accepted all 794 modules of the compact edition, at [upstream commit 72fead102f663d5c7a407964a13dc0cf9d977207](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact), Lean v4.35.0 and Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. The 803-module readable edition is not this baseline.

The pinned per-module list, results and timeline were verified by SHA-256 against MIT's published manifest. A local metadata validator required all 794 distinct module names and one successful Lean checker result for each. It did **not** replay the 794 local source modules. The same timeline separately lists an unsuccessful per-module lean4lean attempt: do not count that row as a pass or as a rejection of the proof. MIT documents later successful lean4lean runs on the compact **export**, a different check.

Our prior local comparison of the pinned published exports is summarized separately in `producer-export-replay.json`: 204,583 solution declarations accepted, with all five named theorems matching the challenge. This covers classical RH and the named zeta/Dirichlet statements, not arbitrary Hecke or Dedekind L-functions. The export check is not a source build and does not certify the project.

## Replay the checkpoint metadata

Place the three named files from the MIT report in an input directory. See the URLs under `source_url` and exact filenames under `input_sha256` in `evidence/mit794/checkpoint.json`. From the JMS-GRH project directory run:

```sh
python src/mit794_checkpoint.py /path/to/mit-inputs > /tmp/mit794-receipt.json
diff -u evidence/mit794/checkpoint.json /tmp/mit794-receipt.json
```

Do not replace expected hashes merely because a source changes. Treat a difference as a review event and create a new version with provenance. For an independently built con-ron comparator, the read-only export wrapper is `evidence/mit794/replay-export.sh`. The source and export evidence lines are intentionally separate.

## GitHub integration scope

The integration builds on the 606-test consolidated branch, which already contains the legacy integer-count validation patch. The canonical Unicode patch rejects unpaired surrogate code points (and in-memory surrogate sequences) in keys and values before hashing without changing valid Unicode scalar wire encodings or normalizing distinct scalar sequences. No master status, case count, gate definitions, or production controls were changed by this checkpoint.

The next project release gate is independent G0 baseline review. A local clean R4 source build remains a distinct step under the authorized review scope. Neither 794 module checks nor project software tests are a count of independently certified project artifacts.
