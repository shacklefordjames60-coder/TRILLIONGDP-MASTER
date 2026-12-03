# JMS-GRH-17000000 / SCI-NETv2

Creator / Originator: James Marcelle Shackelford | TrillionGDP

Public research source recovery. NOT_CERTIFIED. All gates remain closed; zero independently certified artifacts out of the target 17,000,000. No GRH proof is asserted.

## Layout

- src/: recovered M0.158 master, M0.159 registry, M0.160 trust, M0.161 history, M0.163 eligibility reference.
- archive/: earlier reconstructed versions; not active runtime dependencies.
- spec/: recovered engineering handoffs.
- tests/: newly authored synthetic regression tests, not a recovery of the historical test suite.

## Local checks

Python 3.11+ on POSIX. From this directory:

    python -m compileall -q src tests
    python -m unittest discover -s tests -v
    python src/JMS_GRH_17000000_MASTER_M0158.py --audit

The eligibility reference accepts caller-supplied values and is not a security or release authority. Do not use it to certify artifacts. Trust/history modules require separately reviewed dependencies and authentic external anchors. See spec/ for the inherited dependency and evidence requirements.

## Open work

Recover M0.162, historical tests and manifests; verify dependency provenance; independently reproduce formal statements and builds; establish external evaluator and authorization. No production workload or gate opening is authorized.

## External Lean baseline

[MIT 794-module compact checkpoint](spec/MIT794_CHECKPOINT.md), with a pinned metadata validator and separate local export replay summary.
