# JMS-GRH-17000000 / SCI-NETv2 / M0.159
Creator / Originator: James Marcelle Shackelford
Credentials: Inventor | Systems Architect | Applied Futurist
Organization: TrillionGDP

Preserve M0.158 master unchanged; registry_m0159.py is a separate POSIX standard-library synthetic JSON companion, not a replacement or production backend. The submitted JSON v1 snippet ended mid-audit function. This is a replacement design for that partial snippet, with an incompatible v2 schema. No automatic migration. Retain G0-G7, R1-R4 and DSM-HEC-001, including exact pinned Lean reproduction and theorem-scope restrictions. All gates closed, R4 not reproduced, Hecke-GRH unproved, zero certified artifacts, no release authority. Never use synthetic evidence as certified evidence.

Run software tests only:
```
python -m unittest -v test_registry_m0159
python test_m0158_registry.py
python JMS_GRH_17000000_MASTER_M0158.py --audit
sha256sum -c M0159_SHA256SUMS.txt
```
The companion has no public mutation CLI. In disposable tests use SyntheticRegistry.initialize() and append(key,value,producer,expected_snapshot_hash); SIMULATED evidence only. Read-only commands: `python registry_m0159.py audit PATH [--checkpoint CHECKPOINT]`; `python registry_m0159.py proof PATH --key KEY`; `python registry_m0159.py verify PROOF --checkpoint CHECKPOINT`. Extract proof object before verification. PASS_UNAUTHENTICATED never establishes independent approval. Checkpoints must be authenticated and retained externally; checking a locally forged checkpoint is not rollback protection.

v2 changes: exact JSON persistence, duplicate key rejection, deterministic genesis, locked non-destructive initialization, append-only entries, full snapshot-hash compare-and-swap, count-bound Merkle roots and index-aware proof paths, file size/depth/entry limits, final-component symlink rejection, atomic replace and fsync. Fixture limits: 4096 entries, 16 MiB input, depth 40. Trusted parent directory and cooperating POSIX writers required. No production authorization, signature verification, history retention or crash qualification. A failure after replacement but before directory fsync can be an ambiguous commit; reload before retrying. Producer labels are not identities. No independent mathematical evidence was processed.

Next M0.160: define externally pinned reviewer trust policy; implement independent Ed25519 signature verification and signed checkpoint schema, revocation and replay protection; test with synthetic keys only. Do not self-approve or sign on behalf of an independent operator. Add multiprocess crash tests and independent checkpoint reconciliation. Preserve source and exact evidence scope. Report observed tests and unresolved gaps; no fabricated proof or certification.
