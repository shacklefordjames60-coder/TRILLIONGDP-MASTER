# JShackleford VXR-HIV Omega — v0.3 architecture draft

Research-only, public-benefit evidence assurance software. Independent project; no affiliation, endorsement, or participation by Duke University or UC Berkeley is claimed. Outreach is on hold. No clinical, laboratory, or genetic-design execution capabilities are authorized.

## Proposed collaboration (not agreed)
- UC Berkeley / Innovative Genomics Institute: independent assessment of genome-editing evidence, provenance, responsible innovation and safety requirements.
- Duke / Pratt School of Engineering and HIV research groups: computational assurance, measurement reproducibility, independent software review and secure sandbox design.
- Joint review: independently reproduce synthetic test results, document disagreements and publish limitations.

## Architecture
1. Strictly typed synthetic evidence intake with no patient data, biological sequences or experimental protocols.
2. Provenance and integrity checks; distinguish source claims from authenticated evidence.
3. Ten-domain fail-closed safety gate; unknown or contradictory evidence never authorizes action.
4. Independent review and measurement-quality audit; no biological efficacy prediction.
5. Tamper-evident reports and externally anchored checkpoints; hashes alone do not authenticate sources.
6. Offline research-only interface. No deployment, instruments, clinical or laboratory execution.

## Existing architecture review
The repository branch `omega-guard/jmie-01` contains `omega_guard/jmie01.py` and `omega_guard/jmie02.py`. Reusable design patterns include exact rational intervals, conflict-aware evidence reconciliation and externally anchored evidence digests. The existing JMIE eligibility function is not an execution grant and must not be used to authorize biological work. QRST source and previous VXR release were not recovered; this is a standalone reconstruction, not a verified merge. No university correspondence or sensitive materials are included.

## Acceptance criteria
All missing evidence is held, conflicts block, synthetic inputs remain labeled, and no state produces clinical or laboratory authorization. Independent reviewers must verify results before any external claim of validation.

Status: architecture draft; not clinically validated. Public visibility does not establish a software license; licensing remains an owner decision.
