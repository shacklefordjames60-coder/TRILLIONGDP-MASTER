#!/usr/bin/env python3
"""JMS-GRH-17000000 | SCI-NETv2 | M0.158 consolidated master; proposed DSM-HEC-001 release boundary; adaptive contour reference, G0-G7, R1-R4 remediation assessment and pinned Lean reproduction evidence.
Creator / Originator: James Marcelle Shackelford
Credentials: Inventor | Systems Architect | Applied Futurist
Organization: TrillionGDP
Attribution is project authorship, NOT independent reviewer or external theorem authorship.

RECONSTRUCTED DESIGN BASELINE, NOT CERTIFIED. Python 3.11+, standard library only.
This is source consolidation, not a certified computational artifact. Uploaded source comparison and read-only structural checks only. No external
repository inspection, mathematical workload, mathematical regression, Lean build,
or independent approval was performed to produce this file. Original M0 files were unavailable.
R4 inspection is opt-in, local, read-only, and never authenticates evidence or opens gates.
Default and only supplied release mode: M0_READ_ONLY. There is deliberately no
unlock flag, local approval/signing endpoint, network access, or automatic execution.
Reference mathematics is enclosed in a future adapter; public dispatch is locked.
C++/Rust/Lean are specified interfaces, not falsely represented as Python implementations.
All claimed inequalities require validated input bounds and independent review.
M0.155–156 add exact geometry software fixtures only; no L-function evaluations or
formal reproduction. Private contour routines are not exposed through CLI.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from abc import ABC, abstractmethod
from dataclasses import dataclass, fields, is_dataclass
from enum import Enum
from fractions import Fraction as Q
from math import factorial, gcd, isqrt, comb
from typing import Any, Iterable, Sequence

PROJECT = 'JMS-GRH-17000000'
VERSION = '0.158-registry-fixture.1'
TARGET = 17_000_000
DOMAIN = 'JMS-GRH/canonical/v1'
MODE = 'M0_READ_ONLY'
GATES = {
    'G0': 'Schema, normalization, provenance and independent authorization',
    'G1': 'Dirichlet reference computations',
    'G2': 'Rigorous zero isolation and completeness',
    'G3': 'Dedekind L-function verification',
    'G4': 'Hecke L-function verification',
    'G5': 'Lean kernel and theorem correspondence',
    'G6': 'Independent evaluator and adversarial validation',
    'G7': 'Large-scale registry integrity',
}
DISCREPANCIES = {
    'D-001': 'Normalization witness does not imply theorem proof',
    'D-002': 'Versioned deterministic serialization needs independent review',
    'D-003': 'Registry computes digest internally; implementation untested',
    'D-004': 'Mutation protection/durable registry not independently demonstrated',
    'D-005': 'Independent evaluator and trust roots not installed',
    'D-006': 'Lean dependency lock, theorem correspondence and build not reproduced',
    'D-007': 'Original repository inspection deferred',
    'Z-001': 'Finite zero-region completeness must be validated separately',
    'H-001': 'Universal Hecke GRH and heat limit not established',
    'H-002': 'Positive heat asymptotics remain an existence-level proof candidate',
    'H-003': 'Explicit one-wave bounds drafted; effective global cutoff, complete finite regions and uniform limit not proved',
    'H-004': 'M0.152 gamma ratio, strip growth and Gaussian error derivations await independent review and regression',
    'N-001': 'Inherited private reference routines need strict runtime input validation and regression',
}
TRACEABILITY = {
    f'M0-{i:03d}': item for i, item in enumerate((
        'Theorem identity', 'Exact family scope', 'Normalization', 'Provenance',
        'SHA-256 canonical digest', 'Lean version', 'Mathlib lock', 'Reproducibility',
        'Cache policy', 'Axiom audit', 'Statement correspondence', 'Evaluator isolation',
        'Evidence classification', 'Numerical error control', 'Mathematical assumptions',
        'Adversarial tests', 'Independent reproduction', 'Release authorization',
        'Registry integrity', 'Audit trail'), 1)
}
# Reconstructed mapping, not the original traceability document.
EXTERNAL_REFERENCES = {
    'lean_statement': 'https://leanprover-community.github.io/blog/posts/riemann-hypothesis/',
    'external_reproduction': 'https://math.mit.edu/~drew/grh/',
    'compact_reference': 'https://github.com/lsernau/grh-lean',
    'clay_status': 'https://www.claymath.org/millennium/riemann-hypothesis/',
    'hecke23': 'https://www.lmfdb.org/L/2/23/23.22/c0/0/0',
    'gamma_reference': 'https://dlmf.nist.gov/5.11',
    'newman': 'Alexander Dobner, A Proof of Newman\'s Conjecture for the Extended Selberg Class',
    'note': 'Inherited pointers are not independently reproduced in this build; DLMF gamma asymptotic context consulted for M0.152.',
}
FORMAL_REFERENCE = {
    'repository_commit': '72fead102f663d5c7a407964a13dc0cf9d977207',
    'lean': 'v4.35.0',
    'mathlib': '56a005855ea17e0b0958f73ec801ae140b0a1679',
    'expected_axioms': ('propext', 'Classical.choice', 'Quot.sound'),
    'theorem_candidates': ('riemannHypothesis', 'riemannZeta_eq_zero_re',
        'LFunction_ne_zero_of_half_lt_re', 'LFunction_eq_zero_re',
        'LFunction_eq_zero_re_of_isPrimitive'),
    'status': 'REPORTED_REFERENCE_NOT_REPRODUCED',
    'scope': 'Ordinary RH and Dirichlet GRH reference only; no general Hecke claim',
}

class EvidenceClass(str, Enum):
    OBSERVED = 'OBSERVED'
    DERIVED = 'DERIVED'
    SIMULATED = 'SIMULATED'
    HYPOTHETICAL = 'HYPOTHETICAL'

class Verdict(str, Enum):
    ACCEPTED = 'ACCEPTED'
    REJECTED = 'REJECTED'
    INDETERMINATE = 'INDETERMINATE'

class GateClosed(RuntimeError):
    pass

# ---------- M0: canonical data, family schemas, external trust boundary ----------
def _canonical(x: Any) -> Any:
    """Tagged, deterministic encoding. No floats or arbitrary object reprs."""
    if isinstance(x, Enum):
        return ['enum', type(x).__name__, _canonical(x.value)]
    if isinstance(x, Q):
        return ['rational', str(x.numerator), str(x.denominator)]
    if x is None or type(x) in (bool, str):
        return x
    if type(x) is int:
        return ['integer', str(x)]
    if isinstance(x, bytes):
        return ['bytes', x.hex()]
    if is_dataclass(x) and not isinstance(x, type):
        return ['record', type(x).__name__, [[f.name, _canonical(getattr(x, f.name))] for f in fields(x)]]
    if isinstance(x, (tuple, list)):
        return ['sequence', [_canonical(y) for y in x]]
    if isinstance(x, dict) and all(type(k) is str for k in x):
        return ['mapping', [[k, _canonical(x[k])] for k in sorted(x)]]
    raise TypeError(f'Unsupported canonical type: {type(x).__name__}')

def canonical_bytes(x: Any) -> bytes:
    return json.dumps([DOMAIN, _canonical(x)], ensure_ascii=True, separators=(',', ':'), allow_nan=False).encode('ascii')

def digest(x: Any) -> str:
    return hashlib.sha256(canonical_bytes(x)).hexdigest()

def _is_hash(x: str) -> bool:
    return type(x) is str and len(x) == 64 and all(c in '0123456789abcdef' for c in x)

@dataclass(frozen=True)
class NormalizationWitness:
    convention: str
    conductor: int
    gamma_real_shifts: tuple[int, ...]
    gamma_complex_count: int
    primitive: bool
    root_number_description: str
    source_digest: str
    def __post_init__(self):
        if self.conductor < 1 or self.gamma_complex_count < 0 or not self.convention or not self.root_number_description:
            raise ValueError('Invalid normalization metadata')
        if any(a not in (0, 1) for a in self.gamma_real_shifts) or not _is_hash(self.source_digest):
            raise ValueError('Only finite-order archimedean data supported; source digest required')

@dataclass(frozen=True)
class DirichletFamily:
    modulus: int
    order: int
    # -1 marks nonunits; all other entries are exponents of exp(2*pi*i/order).
    exponents: tuple[int, ...]
    normalization: NormalizationWitness

@dataclass(frozen=True)
class DedekindFamily:
    defining_polynomial: tuple[int, ...]  # ascending coefficient order
    discriminant: int
    r1: int
    r2: int
    normalization: NormalizationWitness

@dataclass(frozen=True)
class HeckeFamily:
    field: DedekindFamily
    finite_conductor_norm: int
    character_order: int
    character_description: str
    normalization: NormalizationWitness

@dataclass(frozen=True)
class Manifest:
    family_id: str
    theorem_id: str
    algorithm_id: str
    parameters: tuple[tuple[str, str], ...]
    input_hashes: tuple[str, ...]
    source_hash: str
    environment_hash: str
    def __post_init__(self):
        if not all((self.family_id, self.theorem_id, self.algorithm_id)):
            raise ValueError('Missing manifest identity')
        if any(not _is_hash(h) for h in (*self.input_hashes, self.source_hash, self.environment_hash)):
            raise ValueError('Invalid digest')
        if tuple(sorted(self.parameters)) != self.parameters or len({k for k, _ in self.parameters}) != len(self.parameters):
            raise ValueError('Parameters must have sorted unique keys')

@dataclass(frozen=True)
class Evidence:
    manifest_hash: str
    artifact_hash: str
    evidence_class: EvidenceClass
    producer_id: str
    epoch: int
    attempt: int
    claim: str
    def __post_init__(self):
        if not _is_hash(self.manifest_hash) or not _is_hash(self.artifact_hash):
            raise ValueError('Invalid evidence digest')
        if self.epoch < 0 or self.attempt < 1 or not self.producer_id or not self.claim:
            raise ValueError('Invalid evidence metadata')

@dataclass(frozen=True)
class Attestation:
    evidence_hash: str
    reviewer_id: str
    epoch: int
    verdict: Verdict
    signature: bytes
    scope: str

class IndependentEvaluator(ABC):
    """Deployment-supplied isolated trust boundary; never implemented by producer."""
    @abstractmethod
    def evaluate(self, evidence: Evidence) -> Attestation: ...

class ExternalTrustVerifier(ABC):
    @abstractmethod
    def verify_attestation(self, attestation: Attestation, expected_epoch: int) -> bool: ...

class FamilyRegistry:
    """In-memory draft only; stores immutable canonical bytes, not mutable objects."""
    def __init__(self):
        self._records: dict[str, bytes] = {}
    def register(self, family: DirichletFamily | DedekindFamily | HeckeFamily) -> str:
        raise GateClosed('Registry mutation disabled in M0 draft; independent G0 required')
    def snapshot(self) -> tuple[str, ...]:
        return tuple(sorted(self._records))

# ---------- G0-G7: versioned, read-only gate contracts ----------
GATE_CONTRACT_VERSION = '1.0-reconstructed'

@dataclass(frozen=True)
class GateRequirement:
    requirement_id: str
    evidence: str
    acceptance: str

@dataclass(frozen=True)
class GateContract:
    gate_id: str
    predecessors: tuple[str, ...]
    scope: str
    requirements: tuple[GateRequirement, ...]
    rejection_conditions: tuple[str, ...]
    discrepancy_ids: tuple[str, ...]
    permitted_after_external_release: str
    non_implication: str


def _requirements(gate: str, *rows: tuple[str, str]) -> tuple[GateRequirement, ...]:
    return tuple(GateRequirement(f'{gate}-R{i:02d}', evidence, acceptance)
                 for i, (evidence, acceptance) in enumerate(rows, 1))


# Proposed DAG: G0 -> G1 -> G2 -> G3 -> G4; G5 may proceed after G0;
# G6 integrates G1-G5; G7 qualifies the registry before production scale.
# G2 is baseline zero-isolation qualification, not completion of all G4 jobs.
# These are design contracts, not external decisions or permission tokens.
GATE_CONTRACTS = (
    GateContract('G0', (), 'Independent baseline and release authorization',
        _requirements('G0',
            ('Original baseline or explicitly adopted reconstructed specification and traceability matrix', 'Independent authority accepts exact version and documents missing original material.'),
            ('Family schemas, theorem identities, normalization and scope records', 'Review primitive/imprimitive conventions, poles, gamma factors and theorem correspondence; no metadata-to-proof inference.'),
            ('Canonical serialization, manifest and digest specification', 'Independent byte-level fixtures; reject ambiguous representations, malformed identifiers and digest substitution.'),
            ('Source/environment inventory and static security review', 'Pin exact source and dependency identities; document deferred repository inspection and approve or block the exception.'),
            ('Independent trust roots, reviewer roles, authorization policy and revocation/epoch model', 'Separate producer from approver; authenticate decisions against external trust roots; reject self-approval and stale epochs.'),
            ('Signed scoped release decision and discrepancy dispositions', 'External authority signs the exact baseline, approved scope, policy, epoch and expiry; unresolved blocking issues prevent release.')),
        ('Missing or unverifiable authority', 'Unresolved blocking discrepancy', 'Unpinned baseline', 'Authorization inferred from metadata or a local boolean'),
        ('D-001','D-002','D-005','D-007'),
        'Only the externally specified verification tasks in a separate authorized deployment.',
        'G0 approval is permission to perform scoped work, not certification of any theorem or artifact.'),
    GateContract('G1', ('G0',), 'Dirichlet reference arithmetic and numerical qualification',
        _requirements('G1',
            ('Exact character tables and primitive conductor witnesses', 'Verify multiplicativity, exact order, parity, minimal conductor and induced factors.'),
            ('Independent values and rigorous complex enclosures', 'Compare same normalization, region and precision; account for all rounding and truncation errors.'),
            ('Regression records for zeta, Dirichlet L, Euler-Maclaurin and prime-race reference cases', 'Pass pinned cases against independently sourced reference bounds; no float-only certification.'),
            ('Reproducible run manifest and independent review', 'Bind source, environment, inputs, backend and output; retain failures and inconclusive cases.')),
        ('Character/conductor mismatch', 'Unbounded numerical error', 'Unexplained reference disagreement', 'Missing independent reproduction'),
        ('D-001',), 'Qualified Dirichlet reference jobs within the approved scope.',
        'Finite reference agreement does not prove RH or Dirichlet GRH.'),
    GateContract('G2', ('G0','G1'), 'Baseline rigorous zero isolation and regional completeness',
        _requirements('G2',
            ('Pinned completed function, domain, contour and pole treatment', 'Use correct holomorphic function and exact regional boundary convention.'),
            ('Rigorous complex value and derivative enclosures', 'Prove Rouché margins or argument-principle increments; unresolved boundaries remain indeterminate.'),
            ('Disjoint zero enclosures and multiplicity records', 'Count zeros with multiplicity; exact critical-line membership requires applicable symmetry and uniqueness, or another rigorous proof.'),
            ('Independent total zero count for the identical region', 'Match a rigorous total count to isolated multiplicities; distinguish Turing hypotheses and count conventions.'),
            ('Adversarial zero-isolation and independent replay report', 'Reject overlapping disks, missing counts, near-boundary zeros and unjustified symmetry.')),
        ('Incomplete regional count', 'Contour may contain a zero or pole', 'Multiplicity mismatch', 'Approximate ordinate used as exact line membership'),
        ('Z-001',), 'Use the qualified zero-isolation method on explicitly approved families and regions.',
        'Completeness in one bounded region does not establish global GRH; new families require their own evidence.'),
    GateContract('G3', ('G0','G1','G2'), 'Dedekind zeta and number-field verification',
        _requirements('G3',
            ('Number-field identity, irreducibility, maximal order and discriminant evidence', 'Independently verify the field and signature; polynomial metadata alone is insufficient.'),
            ('Euler factors, ramification and completed normalization', 'Check conductor-discriminant, local factors, gamma factors and pole removal.'),
            ('Abelian factorization or separate nonabelian proof obligations', 'Use only justified primitive Dirichlet reductions; do not extend abelian factorization to arbitrary fields.'),
            ('Family-specific rigorous values, zero counts and independent reproduction', 'Verify exact region and scope, with multiplicities and complete error accounting.')),
        ('Field identity unverified', 'Ramified factor omitted', 'Unsupported nonabelian reduction', 'Finite evidence promoted to universal theorem'),
        ('D-001','Z-001'), 'Approved Dedekind verification jobs for identified fields and regions.',
        'An abelian consequence or finite number-field test does not prove arbitrary Dedekind GRH.'),
    GateContract('G4', ('G0','G1','G2','G3'), 'Finite-order Hecke arithmetic, spectral and heat-flow verification',
        _requirements('G4',
            ('Field, primitive Hecke character, conductor and local/archimedean data', 'Check character identity and functional equation; distinguish norm pullbacks from genuinely non-Dirichlet characters.'),
            ('Hecke-23 independent lattice, eta product and recurrence comparison', 'Match exact coefficients and normalization; validate the theta identity and numerical backend.'),
            ('Rigorous moment and spectral enclosures', 'Verify truncation, quadrature, rounding, Newton/Jensen/Hankel algebra and finite margins with independent inputs.'),
            ('Region-specific complete zero certificates', 'Validate reference-node membership, multiplicities, tail mass and retained errors before any finite Hankel certificate.'),
            ('Heat-flow estimates and explicit proof-obligation ledger', 'Verify any asserted asymptotic, uniform cutoff or deformation limit separately; unresolved universal claims stay unresolved.'),
            ('Independent family-specific replay and scope decision', 'Accept only precisely supported finite or formally proven statements; never silently upgrade conditional results.')),
        ('Unverified kernel identity or character', 'Uncertified interval or tail bound', 'Unjustified high-ordinate extrapolation', 'Universal GRH inferred from finite Hankel positivity'),
        ('H-001','H-002','Z-001'), 'Only independently accepted finite-order Hecke verification tasks.',
        'A qualified Hecke backend, finite certificates or a positive heat parameter do not prove general Hecke GRH.'),
    GateContract('G5', ('G0',), 'Pinned Lean theorem correspondence and kernel verification',
        _requirements('G5',
            ('Exact theorem statements and formal-to-informal correspondence map', 'Check all quantifiers, hypotheses, definitions and family scope; reference names alone are insufficient.'),
            ('Pinned Lean, Mathlib, proof source and dependency lock', 'Independently verify commit/digest identities and dependency closure.'),
            ('Clean kernel build and theorem replay transcripts', 'Reproduce the intended declarations in the pinned environment; failures or missing modules block acceptance.'),
            ('Transitive axiom, sorry and trusted-extension audit', 'Enforce independently approved axiom policy; reject unapproved assumptions and admitted proof gaps.'),
            ('Independent checker evidence and signed scope assessment', 'Bind the verified theorem and build to the exact manifest; external RH references do not certify local Hecke extensions.')),
        ('Build absent or failed', 'Theorem mismatch', 'Unapproved axiom or admitted gap', 'External proof citation substituted for local replay'),
        ('D-001','D-006'), 'Use only the exact independently checked formal statements in downstream evidence.',
        'Kernel verification covers the checked formal statements, not unformalized claims or the entire project.'),
    GateContract('G6', ('G0','G1','G2','G3','G4','G5'), 'Independent evaluator and adversarial assurance',
        _requirements('G6',
            ('Independent evaluator identity, trust roots and isolation assessment', 'Producer cannot approve its own result; verify reviewer role, separation and authorization externally.'),
            ('Signed manifest-bound evidence and decisions', 'Verify artifact bytes/digest, claim scope, source/environment, epoch, attempt, reviewer and policy before acceptance.'),
            ('Independent replay and adversarial test records', 'Reject tampering, forged signatures, replay, stale epochs, swapped claims, missing evidence and conflicting results.'),
            ('Classification and discrepancy audit', 'SIMULATED and HYPOTHETICAL results remain noncertifying; derived claims require verified premises; missing/conflicting data stays indeterminate.'),
            ('External release assessment for the qualified evidence pipeline', 'Record independent decision and explicitly unresolved theorem obligations; no local self-authorization.')),
        ('Self-approval', 'Signature or binding failure', 'Unresolved contradictory evidence', 'Simulation represented as observation'),
        ('D-005','D-006'), 'Submit scoped candidate evidence to the independently qualified certification pipeline.',
        'Evaluator qualification is not artifact acceptance; each artifact requires its own independent decision.'),
    GateContract('G7', ('G0','G6'), 'Durable registry qualification and production-scale integrity',
        _requirements('G7',
            ('Canonical identity, unique task IDs and transaction design', 'Compute digests internally, enforce unique task identity and separate repeated runs from distinct mathematical claims.'),
            ('Durable append-only ledger, signed checkpoints and independent integrity audit', 'Detect mutation, omission, replay and unauthorized state transitions; verify digest chain and recovery.'),
            ('Concurrency, epoch fencing and idempotency evidence', 'Reject stale workers, duplicate certification and superseded attempts; atomically bind artifact and acceptance records.'),
            ('Capacity, recovery and reconciliation test report', 'Demonstrate sustained workload and recoverability under an explicitly approved scale plan; synthetic load is not certified mathematics.'),
            ('Independent registry qualification decision and artifact-count reconciliation policy', 'Count only distinct in-scope independently accepted, nonrevoked artifacts; report the production target separately.')),
        ('Duplicate or revoked artifact counted', 'Mutable/unreconciled registry', 'Lost or stale acceptance', 'Target inferred from file count or attempted jobs'),
        ('D-002','D-003','D-004','D-005'), 'Production registry use only after separate external release; per-artifact acceptance still required.',
        'Registry qualification does not mean 17,000,000 artifacts exist, nor does that target establish universal GRH.'),
)

# External gate receipts are intentionally NOT accepted or parsed in M0.
GATE_EXTERNAL_DECISION_SCHEMA = {
    'required_bindings': ('project_id', 'release_version', 'gate_contract_version',
        'gate_id', 'gate_contract_sha256', 'baseline_manifest_sha256',
        'source_sha256', 'environment_sha256', 'scope', 'policy_sha256',
        'predecessor_decision_sha256s', 'requirement_evidence_sha256s',
        'discrepancy_dispositions', 'producer_id', 'reviewer_id', 'reviewer_role',
        'trust_root_id', 'epoch', 'decision_id', 'issued_at', 'expires_at',
        'verdict', 'signature_algorithm', 'signature'),
    'signature_policy': 'Proposed Ed25519 external trust verification; canonical signed payload and trust root policy must be independently specified and validated.',
    'decision_rule': 'All required evidence accepted, predecessors accepted for compatible scope and epoch, no unresolved blocking discrepancy, independent authorized reviewer, valid nonrevoked signature and expiry.',
    'm0_receipt_ingestion': 'DISABLED',
    'm0_gate_opening': 'DISABLED',
}


def gate_plan(gate_id: str | None = None) -> dict[str, Any]:
    """Return design contracts only. Never evaluates or accepts external evidence."""
    if gate_id is not None and gate_id not in GATES:
        raise ValueError('Unknown gate')
    records = {}
    for contract in GATE_CONTRACTS:
        if gate_id is not None and contract.gate_id != gate_id:
            continue
        records[contract.gate_id] = {
            'title': GATES[contract.gate_id],
            'contract_sha256': digest((PROJECT, GATE_CONTRACT_VERSION, contract)),
            'predecessors': contract.predecessors,
            'scope': contract.scope,
            'status': 'CLOSED_PENDING_INDEPENDENT_EVIDENCE',
            'requirements': tuple({'id': r.requirement_id, 'evidence': r.evidence,
                                   'acceptance': r.acceptance, 'status': 'NOT_VERIFIED_IN_THIS_RELEASE'}
                                  for r in contract.requirements),
            'rejection_conditions': contract.rejection_conditions,
            'tracked_discrepancies': {k: DISCREPANCIES[k] for k in contract.discrepancy_ids},
            'permitted_after_external_release': contract.permitted_after_external_release,
            'non_implication': contract.non_implication,
            'local_decision': None,
        }
    if 'G5' in records:
        records['G5']['subordinate_R4'] = r4_contract()
        records['G5']['subordinate_R4_sha256'] = digest(records['G5']['subordinate_R4'])
        records['G5']['proposed_scope_decision'] = scope_decision()
    return {'project': PROJECT, 'version': VERSION, 'contract_version': GATE_CONTRACT_VERSION,
            'mode': MODE, 'contract_status': 'PROPOSED_NOT_INDEPENDENTLY_APPROVED',
            'gates': records, 'external_decision_schema': GATE_EXTERNAL_DECISION_SCHEMA,
            'closed_gates': len(GATES), 'open_gates': 0,
            'certified_artifacts': 0, 'production_target': TARGET,
            'target_status': 'NOT_ACHIEVED', 'universal_hecke_grh': 'NOT_ESTABLISHED',
            'note': 'Gate qualification, scoped task authorization, artifact certification and production target attainment are separate decisions. This build cannot perform any of them.'}


GATE_REGRESSION_PLAN = (
    'G0: reject missing, forged, expired, revoked, wrong-scope or self-approved release.',
    'G1: reject incorrect parity, conductor, normalization or unbounded numerical error.',
    'G2: reject non-disjoint enclosures, boundary ambiguity, wrong multiplicity and missing total count.',
    'G3: reject unverified field and invalid ramified/nonabelian reduction.',
    'G4: reject unverified Hecke input bounds, finite-to-universal inference and unsupported heat asymptotics.',
    'G5: reject theorem mismatch, missing kernel build, unapproved axioms and admitted gaps.',
    'G6: reject swapped evidence, stale epoch, forged reviewer, self-approval and simulation-as-observation.',
    'G7: reject duplicate task certification, ledger mutation, stale worker and revoked artifact counts.',
    'All gates: predecessor/scope binding, no local receipt ingestion or opening, no workload dispatch in M0.',
)

class Master:
    """Fail-closed public façade. No user-supplied receipt can open this build."""
    @staticmethod
    def status() -> dict[str, Any]:
        return {'project': PROJECT, 'version': VERSION, 'mode': MODE,
                'creator': 'James Marcelle Shackelford', 'organization': 'TrillionGDP',
                'gates': {k: 'CLOSED_PENDING_INDEPENDENT_EVIDENCE' for k in GATES},
                'gate_contract_version': GATE_CONTRACT_VERSION,
                'gate_contract_status': 'PROPOSED_NOT_INDEPENDENTLY_APPROVED',
                'open_gates': 0, 'closed_gates': len(GATES),
                'external_receipt_ingestion': 'DISABLED',
                'certified_artifacts': 0, 'target': TARGET,
                'certification': 'NOT_CERTIFIED', 'local_lean': 'NOT_RUN',
                'universal_hecke_grh': 'NOT_ESTABLISHED',
                'external_reference_status': 'NOT_REPRODUCED_IN_THIS_BUILD',
                'r4_lean_reproduction': 'NOT_ACCEPTED',
                'remediation_gates': {f'R{i}': 'NOT_ACCEPTED' for i in range(1, 5)},
                'remediation_approved': 0,
                'release_disposition': 'NOT_READY_FOR_CERTIFIED_RELEASE',
                'proof_obligations': len(PROOF_OBLIGATIONS),
                'effective_heat_stage': 'ONE_WAVE_BOUND_DRAFT',
                'effective_global_cutoff': 'NOT_ESTABLISHED',
                'contour_reference': 'IMPLEMENTED_PRIVATE_CONDITIONAL_ONLY',
                'adaptive_contour': 'PRIVATE_REFERENCE_IMPLEMENTED',
                'regional_reconciliation': 'PRIVATE_CONDITIONAL_ONLY',
                'mathematical_regression': 'NOT_RUN',
                'scope_decision': DSM_ID, 'executive_signoff': 'PENDING',
                'accepted_theorems': [], 'hecke_release_scope': 'UNPROVED_RESEARCH_OBJECTIVE',
                'registry_reference': 'PRIVATE_SYNTHETIC_SQLITE_ONLY',
                'discrepancies': DISCREPANCIES.copy()}
    @staticmethod
    def execute(*args, **kwargs):
        raise GateClosed('M0 only: no computation before independently approved release')
    @staticmethod
    def certify(*args, **kwargs):
        raise GateClosed('No independent evaluator or trusted authorization installed')

# ---------- Exact interval acceptance primitives ----------
@dataclass(frozen=True)
class Interval:
    lo: Q
    hi: Q
    def __post_init__(self):
        if not isinstance(self.lo, Q) or not isinstance(self.hi, Q) or self.lo > self.hi:
            raise ValueError('Ordered exact Fraction endpoints required')
    @classmethod
    def point(cls, x: int | Q) -> Interval:
        if not isinstance(x, (int, Q)) or isinstance(x, bool):
            raise TypeError('Exact input required')
        return cls(Q(x), Q(x))
    def __add__(self, o: Interval) -> Interval:
        return Interval(self.lo+o.lo, self.hi+o.hi)
    def __neg__(self) -> Interval:
        return Interval(-self.hi, -self.lo)
    def __sub__(self, o: Interval) -> Interval:
        return self + (-o)
    def __mul__(self, o: Interval) -> Interval:
        p = (self.lo*o.lo, self.lo*o.hi, self.hi*o.lo, self.hi*o.hi)
        return Interval(min(p), max(p))
    def reciprocal(self) -> Interval:
        if self.lo <= 0 <= self.hi:
            raise ZeroDivisionError('Interval contains zero')
        return Interval(1/self.hi, 1/self.lo)
    def __truediv__(self, o: Interval) -> Interval:
        return self * o.reciprocal()
    def scale(self, x: int | Q) -> Interval:
        return self * Interval.point(x)
    def square(self) -> Interval:
        return Interval(Q(0) if self.lo <= 0 <= self.hi else min(self.lo**2,self.hi**2), max(self.lo**2,self.hi**2))

@dataclass(frozen=True)
class ConditionalResult:
    predicate: str
    margin: Q | Interval
    premises: tuple[str, ...]
    input_evidence_verified: bool = False
    project_certified: bool = False
    universal_grh_verified: bool = False

# Reference implementations below are intentionally private design routines.
# They must be reviewed and exposed by an independently authorized deployment.
# No routine is called on import or by the supplied CLI.
class _ReferenceMath:
    @staticmethod
    def validate_dirichlet(f: DirichletFamily) -> bool:
        q, h, e = f.modulus, f.order, f.exponents
        if q < 1 or h < 1 or len(e) != q or e[1 % q] != 0:
            return False
        if any((not 0 <= e[a] < h) if gcd(a,q)==1 else e[a]!=-1 for a in range(q)):
            return False
        if any((e[a]+e[b]-e[(a*b)%q]) % h for a in range(q) for b in range(q) if gcd(a,q)==gcd(b,q)==1):
            return False
        # Exact order; conductor minimality is a separate check.
        g=h
        for a in range(q):
            if e[a]>=0: g=gcd(g,e[a])
        parity_exp=e[(-1)%q]
        parity=0 if parity_exp==0 else 1 if 2*parity_exp==h else -1
        return g==1 and f.normalization.gamma_real_shifts==(parity,) and f.normalization.gamma_complex_count==0 and f.normalization.conductor<=q

    @staticmethod
    def dirichlet_conductor(f: DirichletFamily) -> int:
        if not _ReferenceMath.validate_dirichlet(f):
            raise ValueError('Invalid character')
        q=f.modulus
        for d in range(1,q+1):
            if q%d: continue
            seen: dict[int,int]={}
            ok=True
            for a in range(q):
                if gcd(a,q)!=1: continue
                r=a%d; v=f.exponents[a]
                if r in seen and seen[r]!=v: ok=False; break
                seen[r]=v
            if ok: return d
        raise ArithmeticError('Conductor not found')

    @staticmethod
    def validate_hecke_metadata(f: HeckeFamily) -> bool:
        k=f.field; n=k.r1+2*k.r2
        return (n>0 and k.r1>=0 and k.r2>=0 and len(k.defining_polynomial)==n+1
                and k.defining_polynomial[-1]==1 and k.discriminant!=0
                and f.finite_conductor_norm>=1 and f.character_order>=1
                and f.normalization.conductor==abs(k.discriminant)*f.finite_conductor_norm
                and len(f.normalization.gamma_real_shifts)==k.r1
                and f.normalization.gamma_complex_count==k.r2)
        # Does NOT establish irreducibility, maximal order, primitive conductor or class character.

    @staticmethod
    def log_interval(x: Q, terms: int) -> Interval:
        """atanh expansion; exact rational error, any x>0."""
        if type(x) is not int and not isinstance(x,Q): raise TypeError('Exact input required')
        if type(terms) is not int or x<=0 or terms<1: raise ValueError('Invalid log parameters')
        x=Q(x)
        z=(x-1)/(x+1)
        total=2*sum((z**(2*k+1)/Q(2*k+1) for k in range(terms)),Q(0))
        err=2*abs(z)**(2*terms+1)/(Q(2*terms+1)*(1-z*z))
        return Interval(total-err,total+err)

    @staticmethod
    def bernoulli(n: int) -> Q:
        if n<0: raise ValueError('Invalid Bernoulli order')
        b=[Q(1)]
        for m in range(1,n+1):
            b.append(-sum((comb(m+1,k)*b[k] for k in range(m)),Q(0))/Q(m+1))
        return b[n]

    @staticmethod
    def zeta_integer(s: int, N: int, M: int) -> Interval:
        """Euler–Maclaurin for integer s>=2; exact rational remainder bound."""
        if s<2 or N<1 or M<1: raise ValueError('Invalid zeta parameters')
        x=Q(N)
        total=sum((Q(1,n**s) for n in range(1,N)),Q(0))+x**(1-s)/Q(s-1)+x**(-s)/2
        rising=1
        for j in range(1,2*M+1):
            rising*=s+j-1
            if j%2:
                k=(j+1)//2
                total+=_ReferenceMath.bernoulli(2*k)*rising*x**(1-s-2*k)/factorial(2*k)
        err=abs(_ReferenceMath.bernoulli(2*M))*rising*x**(1-s-2*M)/(factorial(2*M)*(s+2*M-1))
        return Interval(total-err,total+err)

    @staticmethod
    def von_mangoldt_prime_power(n: int) -> int | None:
        if n<2: return None
        p=next((d for d in range(2,isqrt(n)+1) if n%d==0),n)
        k=n
        while k%p==0: k//=p
        return p if k==1 else None

    @staticmethod
    def psi_integer(x: int, terms: int=32) -> Interval:
        total=Interval.point(0)
        for n in range(2,x+1):
            p=_ReferenceMath.von_mangoldt_prime_power(n)
            if p is not None: total=total+_ReferenceMath.log_interval(Q(p),terms)
        return total

    @staticmethod
    def prime_race_weight(x: int, q: int, a: int, terms: int=32) -> Interval:
        """Sum Lambda(n)*(n/x)*(1-n/x) for n congruent a (mod q)."""
        if x<1 or q<1 or gcd(a,q)!=1: raise ValueError('Invalid race parameters')
        total=Interval.point(0)
        for n in range(2,x+1):
            if n%q!=a%q: continue
            p=_ReferenceMath.von_mangoldt_prime_power(n)
            if p is not None:
                u=Q(n,x); total=total+_ReferenceMath.log_interval(Q(p),terms).scale(u*(1-u))
        return total

    @staticmethod
    def rouche_simple(radius: Q, center_abs_upper: Q, derivative_abs_lower: Q, second_derivative_upper: Q) -> ConditionalResult:
        if radius<=0 or min(center_abs_upper,derivative_abs_lower,second_derivative_upper)<0: raise ValueError('Invalid bounds')
        margin=derivative_abs_lower*radius-center_abs_upper-second_derivative_upper*radius**2/2
        return ConditionalResult('ONE_SIMPLE_ZERO' if margin>0 else 'UNRESOLVED',margin,
            ('Holomorphic on closed disk neighborhood','Certified uniform derivative bound','Symmetric disk plus conjugation needed for realness'))

    @staticmethod
    def zero_count_complete(upper_count: int, isolated_counts: Sequence[int]) -> bool:
        if type(upper_count) is not int: raise TypeError('Exact integer count required')
        counts=tuple(isolated_counts)
        if any(type(k) is not int for k in counts): raise TypeError('Exact integer multiplicities required')
        if upper_count<0 or any(k<1 for k in counts): raise ValueError('Invalid counts')
        # Caller must verify same region, disjoint enclosures and certified multiplicities.
        return sum(counts)==upper_count

    @staticmethod
    def dirichlet_tail(s_abs_upper: Q, sigma: Q, N: int, partial_sum_bound: Q, N_pow_sigma_lower: Q) -> Q:
        if sigma<=0 or N<1 or N_pow_sigma_lower<=0 or min(s_abs_upper,partial_sum_bound)<0: raise ValueError('Invalid tail data')
        return s_abs_upper*partial_sum_bound/(sigma*N_pow_sigma_lower)

    @staticmethod
    def conductor_discriminant(conductors: Sequence[int]) -> int:
        p=1
        for f in conductors:
            if f<1: raise ValueError('Invalid conductor')
            p*=f
        return p

    @staticmethod
    def hecke_series_tail(N_pow_b_minus_sigma_upper: Q, b: Q, degree: int) -> Q:
        if b<=1 or degree<1 or N_pow_b_minus_sigma_upper<0: raise ValueError('Invalid tail data')
        return N_pow_b_minus_sigma_upper*(1+1/(b-1))**degree

    @staticmethod
    def representation_counts(a: int,b: int,d: int,N: int) -> list[int]:
        D=4*a*d-b*b
        if a<=0 or D<=0 or N<1: raise ValueError('Invalid positive form')
        counts=[0]*(N+1)
        ymax=isqrt((4*a*N)//D)
        for y in range(-ymax,ymax+1):
            R=isqrt(4*a*N-D*y*y)
            xmin=-((R+b*y)//(2*a)); xmax=(R-b*y)//(2*a)
            for x in range(xmin,xmax+1):
                n=a*x*x+b*x*y+d*y*y
                if 1<=n<=N: counts[n]+=1
        return counts

    @staticmethod
    def hecke23_lattice(N: int) -> list[int]:
        r0=_ReferenceMath.representation_counts(1,1,6,N)
        r1=_ReferenceMath.representation_counts(2,1,3,N)
        if any((r0[n]-r1[n])%2 for n in range(1,N+1)): raise ArithmeticError('Parity failure')
        return [(r0[n]-r1[n])//2 for n in range(1,N+1)]

    @staticmethod
    def hecke23_eta(N: int) -> list[int]:
        if N<1: raise ValueError('Invalid cutoff')
        sigma=[0]*N
        for d in range(1,N):
            for k in range(d,N,d): sigma[k]+=d
        b=[1]
        for n in range(1,N):
            total=sum((sigma[k]+(23*sigma[k//23] if k%23==0 else 0))*b[n-k] for k in range(1,n+1))
            if total%n: raise ArithmeticError('Divisibility failure')
            b.append(-total//n)
        return b

    @staticmethod
    def hecke23_product(N: int) -> list[int]:
        """Independent algorithmic expression: finite product of (1-q^k)."""
        if N<1: raise ValueError('Invalid cutoff')
        b=[1]+[0]*(N-1)
        for k in range(1,N):
            for step in (k,23*k):
                if step>=N: continue
                for j in range(N-1,step-1,-1): b[j]-=b[j-step]
        return b

    @staticmethod
    def theta_derivative_tail(N: int,k: int,c_lower: Q, exp_minus_c_upper: Q) -> Q:
        """Uniform closed-critical-strip truncation for k-th s derivative."""
        r=exp_minus_c_upper; c=c_lower
        if N<1 or k<0 or c<=0 or not 0<r<1: raise ValueError('Invalid bounds')
        return 4*factorial(k)*r**(N+1)/(c**(k+1)*(N+1)**k*(1-r))

    @staticmethod
    def moment_integral_tail(k: int,R: Q,c_lower: Q,exp_minus_cR_upper: Q) -> Q:
        if k<0 or R<1 or c_lower<=0 or not 0<exp_minus_cR_upper<=1: raise ValueError('Invalid bounds')
        p=2*k
        return 4*exp_minus_cR_upper*sum((Q(factorial(p),factorial(p-j))*(R-1)**(p-j)/c_lower**(j+1) for j in range(p+1)),Q(0))

    @staticmethod
    def jensen_quadratic(M0: Interval,M2: Interval,M4: Interval) -> ConditionalResult:
        if min(M0.lo,M2.lo,M4.lo)<=0: raise ValueError('Positive moments required')
        margin=M2.square().scale(3)-M0*M4
        return ConditionalResult('DISTINCT_REAL_ROOTS' if margin.lo>0 else 'NONREAL_ROOTS' if margin.hi<0 else 'UNRESOLVED',margin,('Rigorous moment enclosures','Exact function identity'))

    @staticmethod
    def normalized_moments(moments: Sequence[Interval]) -> list[Interval]:
        if not moments or any(m.lo<=0 for m in moments): raise ValueError('Positive moments required')
        return [Interval.point(1)]+[m/moments[0].scale(factorial(2*k)) for k,m in enumerate(moments[1:],1)]

    @staticmethod
    def newton(b: Sequence[Interval]) -> list[Interval]:
        if not b or b[0]!=Interval.point(1): raise ValueError('b0 must equal one')
        p=[Interval.point(0) for _ in b]
        for m in range(1,len(b)):
            p[m]=b[m].scale((-1)**(m-1)*m)
            for k in range(1,m): p[m]=p[m]+(b[k]*p[m-k]).scale((-1)**(k-1))
        return p

    @staticmethod
    def jensen(b: Sequence[Interval],d: int,n: int) -> list[Interval]:
        if min(d,n)<0 or len(b)<=d+n: raise ValueError('Insufficient coefficients')
        return [b[n+j].scale(comb(d,j)*factorial(n+j)) for j in range(d+1)]

    @staticmethod
    def hankel(p: Sequence[Interval],dimension: int,shift: int=1) -> list[list[Interval]]:
        if dimension<1 or shift<1 or len(p)<=2*dimension-2+shift: raise ValueError('Insufficient spectral moments')
        return [[p[i+j+shift] for j in range(dimension)] for i in range(dimension)]

    @staticmethod
    def toeplitz_minor(b: Sequence[Interval],rows: Sequence[int],cols: Sequence[int]) -> list[list[Interval]]:
        if len(rows)!=len(cols) or not rows or list(rows)!=sorted(set(rows)) or list(cols)!=sorted(set(cols)): raise ValueError('Ordered distinct indices required')
        def get(k):
            if k<0:return Interval.point(0)
            if k>=len(b): raise ValueError('Missing coefficient')
            return b[k]
        return [[get(j-i) for j in cols] for i in rows]

    @staticmethod
    def schur_minor(b: Sequence[Interval],lam: Sequence[int]) -> list[list[Interval]]:
        if not lam or any(x<0 for x in lam) or list(lam)!=sorted(lam,reverse=True): raise ValueError('Invalid partition')
        def get(k):
            if k<0:return Interval.point(0)
            if k>=len(b): raise ValueError('Missing coefficient')
            return b[k]
        return [[get(lam[i]-i+j) for j in range(len(lam))] for i in range(len(lam))]

    @staticmethod
    def determinant(A: Sequence[Sequence[Interval]]) -> Interval:
        """Small exact interval cofactor expansion; exponential cost, not bulk engine."""
        n=len(A)
        if any(len(r)!=n for r in A): raise ValueError('Not square')
        if n==0:return Interval.point(1)
        total=Interval.point(0)
        for j in range(n):
            sub=[list(r[:j])+list(r[j+1:]) for r in A[1:]]
            total=total+(A[0][j]*_ReferenceMath.determinant(sub)).scale((-1)**j)
        return total

    @staticmethod
    def positive_ldl(A: Sequence[Sequence[Interval]]) -> ConditionalResult:
        """Interval elimination. Positive lower bounds on pivots imply SPD."""
        n=len(A)
        if n<1 or any(len(r)!=n for r in A) or any(A[i][j]!=A[j][i] for i in range(n) for j in range(n)):
            raise ValueError('Symmetric square enclosures required')
        B=[list(r) for r in A]; pivots=[]
        for k in range(n):
            p=B[k][k]
            if p.lo<=0: return ConditionalResult('UNRESOLVED',p,('All input enclosures rigorous',))
            pivots.append(p.lo)
            for i in range(k+1,n):
                for j in range(i,n):
                    t=B[i][k].square() if i==j else B[i][k]*B[j][k]
                    B[i][j]=B[i][j]-t/p; B[j][i]=B[i][j]
        return ConditionalResult('FINITE_POSITIVE_DEFINITE',min(pivots),('All input enclosures rigorous','No universal inference'))

    @staticmethod
    def negative_witness(A: Sequence[Sequence[Interval]],v: Sequence[Q]) -> ConditionalResult:
        if len(A)!=len(v) or any(len(r)!=len(v) for r in A) or not any(v): raise ValueError('Invalid witness')
        total=Interval.point(0)
        for i in range(len(v)):
            for j in range(len(v)): total=total+A[i][j].scale(v[i]*v[j])
        return ConditionalResult('NEGATIVE_HANKEL_WITNESS' if total.hi<0 else 'UNRESOLVED',total,('Rigorous Newton moment enclosures','Exact theorem-family correspondence','Independent review'))

    @staticmethod
    def jacobi_beta(dn: Interval,dprev: Interval,dprev2: Interval) -> Interval:
        if min(dn.lo,dprev.lo,dprev2.lo)<=0: raise ValueError('Positive determinant bounds required')
        return dn*dprev2/dprev.square()

    @staticmethod
    def vandermonde_tail(dimension: int,C: Q,Ctail: Q,R: Q) -> Q:
        m=dimension
        if m<1 or min(C,Ctail,R)<0 or Ctail>C: raise ValueError('Invalid tail data')
        return Ctail*C**(m-1)*(2*R)**(m*(m-1))/factorial(m-1)

    @staticmethod
    def hankel_norm_tail(dimension: int,Ctail: Q,r: Q) -> Q:
        if dimension<1 or min(Ctail,r)<0: raise ValueError('Invalid tail data')
        return Ctail*sum((r**(2*k) for k in range(dimension)),Q(0))

    @staticmethod
    def lagrange_derivative_bounds(nodes: Sequence[Interval],T: Q) -> list[Q]:
        """Restricted geometry: |z-x_j|<=x_j. Nodes must be disjoint positive real intervals."""
        if T<2 or not nodes or min(x.lo for x in nodes)<=0: raise ValueError('Invalid nodes')
        if any(2*x.lo*(T*T-Q(1,4))<1 for x in nodes): raise ValueError('Geometry premise failed')
        out=[]
        for i,x in enumerate(nodes):
            other=[j for j in range(len(nodes)) if j!=i]
            den=Q(1)
            for j in other:
                y=nodes[j]; gap=max(x.lo-y.hi,y.lo-x.hi)
                if gap<=0: raise ValueError('Overlapping node intervals')
                den*=gap
            num=Q(0)
            for k in other:
                term=Q(1)
                for j in other:
                    if j!=k: term*=nodes[j].hi
                num+=term
            out.append(num/den)
        return out

    @staticmethod
    def spectral_tail_certificate(T: Q,Ctail: Q,D: Q,Eretained: Q=Q(0)) -> ConditionalResult:
        if T<2 or min(Ctail,D,Eretained)<0: raise ValueError('Invalid certificate data')
        kappa=(4*T*T-1)/(4*T*T+1)
        margin=1-Ctail*D/(kappa*T**6)-Eretained
        return ConditionalResult('FINITE_POSITIVE_DEFINITE' if margin>0 else 'UNRESOLVED',margin,
            ('Complete finite zero region, with multiplicities','Reference nodes real, or verified retained error','All omitted ordinates above T','Certified derivative and mass upper bounds'))

    @staticmethod
    def chebyshev_certificate(dimension: int,R: Q,T: Q,Ctail: Q,exp_upper: Q,eigen_lower: Q) -> ConditionalResult:
        if dimension<1 or R<=0 or T<2 or Ctail<0 or exp_upper<1: raise ValueError('Invalid inputs')
        A=2*Q((dimension-1)**2)/R
        # exp_upper must rigorously bound exp(2*A/T**3); R must contain the real projections.
        kappa=(4*T*T-1)/(4*T*T+1)
        margin=eigen_lower-Ctail*dimension*A*A*exp_upper/(kappa*T**6)
        return ConditionalResult('FINITE_POSITIVE_DEFINITE' if margin>0 else 'UNRESOLVED',margin,
            ('Verified real-node Gram eigenvalue lower bound','Complete cutoff','Certified exponential upper bound','Real projections contained in [0,R]'))

    @staticmethod
    def isolated_pair_witness_bound(a_abs_lower: Q, multiplicity: int,Ctail: Q,D_upper: Q,ratio_upper: Q,n: int) -> ConditionalResult:
        if a_abs_lower<=0 or multiplicity<1 or min(Ctail,D_upper,ratio_upper)<0 or ratio_upper>=1 or n<0: raise ValueError('Invalid pair isolation data')
        # Negative upper bound is sufficient; all interpolation and isolation assumptions are external.
        upper=-2*multiplicity*a_abs_lower+Ctail*D_upper**2*ratio_upper**(2*n)
        return ConditionalResult('NEGATIVE_HANKEL_WITNESS' if upper<0 else 'UNRESOLVED',upper,
            ('Actual nonreal conjugate pair isolated','All greater/equal radius nodes removed','Real polynomial with matched values','Certified spectral tail'))

    @staticmethod
    def heat_moment_rhs(b: Sequence[Interval]) -> list[Interval]:
        if len(b)<2 or b[0]!=Interval.point(1): raise ValueError('Invalid coefficients')
        return [b[k+1].scale((2*k+2)*(2*k+1))-(b[1]*b[k]).scale(2) for k in range(len(b)-1)]

    @staticmethod
    def heat_newton_rhs(p: Sequence[Interval],m: int) -> Interval:
        if m<1 or len(p)<=m+1: raise ValueError('Missing Newton sums')
        convolution=Interval.point(0)
        for j in range(1,m+1): convolution=convolution+p[j]*p[m+1-j]
        return convolution.scale(4*m)-p[m+1].scale(2*m*(2*m+1))

    @staticmethod
    def contracted_strip_squared(lam: Q) -> Q:
        if lam<0: raise ValueError('Positive deformation required')
        return max(Q(0),Q(1,4)-2*lam)

    @staticmethod
    def backward_gap_certificate(gap_lower: Q,lam: Q) -> ConditionalResult:
        if gap_lower<=0 or lam<0: raise ValueError('Invalid gap data')
        margin=gap_lower**2-8*lam
        return ConditionalResult('PAIRWISE_GAP_EXCLUSION' if margin>0 else 'UNRESOLVED',margin,
            ('Real simple adjacent trajectories on interval','Uniform continuation not established'))

    @staticmethod
    def heat_integral_tail(c_exp_U_lower: Q,exp_neg_half_upper: Q) -> Q:
        if c_exp_U_lower<=0 or not 0<exp_neg_half_upper<=1: raise ValueError('Invalid tail data')
        # Requires U>=2 and c*exp(U)>=2*(L*U^2+(Y+1/2)*U).
        return 8*exp_neg_half_upper/c_exp_U_lower

# ---------- Interfaces required for future rigorous execution ----------
class RigorousComplexBackend(ABC):
    """External ball-arithmetic provider; no float/mpmath fallback is supplied."""
    @abstractmethod
    def enclose_completed_l(self, family_id: str, rectangle: Any, precision_bits: int) -> Any: ...
    @abstractmethod
    def enclose_derivative(self, family_id: str, rectangle: Any, order: int, precision_bits: int) -> Any: ...
    @abstractmethod
    def enclose_heat_transform(self, family_id: str, lam: Q, rectangle: Any, precision_bits: int) -> Any: ...
    @abstractmethod
    def enclose_kernel_moments(self, family_id: str, highest_order: int, precision_bits: int) -> tuple[Interval,...]: ...
    @abstractmethod
    def certified_zero_count(self, family_id: str, contour: Any, precision_bits: int) -> Any: ...

class FormalKernelBackend(ABC):
    @abstractmethod
    def verify_pinned_statement(self, theorem_id: str, source_hash: str, lock_hash: str) -> Attestation: ...

BACKEND_CONTRACTS = {
    'Python': 'Orchestration and exact rational reference algorithms (unexecuted)',
    'C++': 'Future rigorous ball/interval numerical backend; no native implementation supplied',
    'Rust': 'Future durable transactional registry, Ed25519 verification, epoch fencing; not implemented',
    'Lean4/Mathlib': 'External proof statement correspondence and axiom audit; no local theorem/build supplied',
    'Independent evaluator': 'Separate authority domain, signed manifest/evidence binding, producer cannot approve own evidence',
}

# ---------- Mathematical record; formula specifications, NOT executable proofs ----------
MATHEMATICAL_SPEC = r'''
SCOPE AND LOGIC
 Ordinary RH: zeta(s)=0, 0<Re(s)<1 => Re(s)=1/2.
 Dirichlet GRH: same for primitive L(s,chi), with induced factors handled separately.
 Dedekind and finite-order Hecke GRH: same in standard normalization.
 Infinite-order Hecke and arbitrary automorphic functions need additional scope work.
 Finite verification never implies universal GRH without a separate theorem.

NORMALIZATION AND FAMILY REDUCTIONS (M0.128--136)
 Gamma_R(s)=pi^(-s/2) Gamma(s/2); Gamma_C(s)=2(2pi)^(-s) Gamma(s).
 Lambda_K(s,w)=Q_w^(s/2) prod_real Gamma_R(s+a_v) Gamma_C(s)^r2 L_K(s,w).
 Q_w=|D_K| N(f_w); primitive finite-order functional equation with unit root number.
 Trivial character: s(s-1) removes completed poles. Do not confuse with nontrivial.
 Abelian K/Q: zeta_K=prod_eta L(s,eta*), primitive factors, ramified primes included.
 Norm-pullback w=chi o Norm: L_K(s,w)=prod_eta L(s,(chi eta)*).
 Conductor-discriminant formula |D_K|=prod_eta f_eta for abelian K/Q.
 S3 extension E, quadratic k, cubic K: zeta_E zeta_Q^2=zeta_k zeta_K^2.
 General Brauer induction: integer exponents can be negative; meromorphic products
 do not prove Artin holomorphy. Dirichlet GRH does not automatically prove general Hecke GRH.
 |a_w(n)|<=d_degree(n). Tail n>N <= N^(b-sigma) zeta(b)^degree for 1<b<sigma.

CLASSICAL RH / DIRICHLET NUMERICAL REFERENCES (M0.112--126)
 Li: lambda_n=(1/(n-1)!) d^n/ds^n [s^(n-1) log xi(s)] at s=1.
 Equivalence to all Li inequalities, Jensen, and Nyman--Beurling requires theorems;
 finite Li, Jensen, approximation distances, or prime discrepancies prove no universal result.
 d_2^2=1-log 2 in the stated Nyman--Beurling convention; verify normalization.
 psi(10)=log(2520). L(1,chi_4)=pi/4.
 Euler--Maclaurin: sum n<N + N^(1-s)/(s-1)+N^(-s)/2
 + sum_{k=1}^M B_2k/(2k)! (s)_(2k-1) N^(1-s-2k).
 Remainder <= |B_2M| |(s)_2M| N^(1-sigma-2M)/[(2M)!(sigma+2M-1)].
 Rouché: |F'(z0)|r>|F(z0)|+sup_disk|F''|r^2/2 implies one simple zero.
 Symmetric disk about critical line, symmetry, uniqueness => on-line zero.
 Winding/Turing: exact regional count needs verified nonzero contour, argument
 increments, appropriate Turing constants/normalization and disjoint enclosures.
 Weighted prime race w(u)=u(1-u), Mellin transform 1/[(s+1)(s+2)].
 Explicit formula: W_chi=delta X/6-sum_rho m X^rho/[(rho+1)(rho+2)]-eta/2+R.
 Here eta=1 for even nonprincipal primitive character (trivial zero at zero).
 R from contour Re(s)=-1/2; rigorous constants must be independently validated.
 Unconditional zero-tail: |S_{>T}| <=13 X/(4T) B_F(T+1), T>=2, X>=1;
 B_F(sigma)=sum m(sigma-beta)/[(sigma-beta)^2+gamma^2] for completed reflection-
 symmetric entire function with appropriate pole removal and log-derivative identity.
 Complex characters require conjugate-character symmetry, not false real symmetry.

EXTERNAL PROOF RECONSTRUCTION (M0.100--106; not a reproduced proof)
 Arithmetic skeleton uses modulus 18480 and a smoothed prime-progression discrepancy.
 A_d(s)=1/phi(Q) sum_psi [L'/L(s,psi chi_d)-L'/L(s,psi)].
 At s=1 subtract the double/simple principal parts after division by s(s-1).
 Landau positivity argument depends on deep arithmetic bounds, coverage and
 determinant estimates (A/B/C); these imported premises are NOT proved by this file.
 No local Lean proof or independently certified external reproduction is included.

HECKE-23 (M0.136--138)
 K=Q(sqrt(-23)); class group C3, nontrivial finite-order class character.
 Forms Q0=x^2+xy+6y^2, Q1=2x^2+xy+3y^2, Q2=2x^2-xy+3y^2.
 c=2pi/sqrt(23); Theta_j(t)=sum_{x,y} exp(-c t Q_j(x,y)).
 F(t)=(Theta0-Theta1)/2 = r prod_{n>=1}(1-r^n)(1-r^(23n)), r=exp(-ct).
 a_n=(r_Q0(n)-r_Q1(n))/2. Eta recurrence and product are separate implementations.
 F(t)=t^(-1) F(1/t); F(t)>0. For t>=1, exp(-ct)/3 <= F(t)<=exp(-ct).
 Xi(s)=2 c^(-s) Gamma(s)L(s)=2 int_1^inf F(t)(t^(s-1)+t^(-s)) dt.
 H(z)=Xi(1/2+iz)=int_0^inf K(u)cos(zu)du, K(u)=4 exp(u/2)F(exp(u)).
 K even, positive, super-exponentially decaying, -(log K)''>=c.
 Earlier stronger curvature >=2 and height sqrt(7/2) derivations need independent review.
 Zero-free region height 3/2 has an earlier analytical argument; not locally certified.
 M_2k=int_0^inf u^(2k)K(u)du; b_k=M_2k/[(2k)!M_0].
 G(w)=H(i sqrt(w))/H(0), entire order <=1/2, no branch ambiguity (H even).
 GRH_23 iff all zeros of G are negative real. Strict positivity of ordinary
 moment matrices or log-concavity of kernel does not imply this.
 Jensen J_d,n=sum_{j=0}^d binom(d,j)(n+j)! b_(n+j) x^j.
 First Jensen margin = 3 M2^2-M0 M4; its positivity alone is finite evidence.

TOTAL POSITIVITY AND SPECTRAL HANKEL (M0.139--143)
 PF2 follows from normalized log-concave moments; PF_infinity is the proof target.
 Edrei: PF_infinity iff G=prod(1+alpha_j w), alpha_j>0, sum alpha_j finite.
 Schur S_lambda=det(b_(lambda_i-i+j)); LR rule reduces skew minors to Schur positivity.
 D_r(k)D_(r-2)(k)=D_(r-1)(k)^2-D_(r-1)(k-1)D_(r-1)(k+1).
 p_m=(-1)^(m-1) m [w^m] log G = sum alpha_j^m (complex alpha allowed).
 alpha=(gamma-i delta)^(-2) for one zero per +/- pair of H (multiplicities retained).
 A_N=(p_(i+j+1)), Delta_N=det A_N, Delta_-1=1.
 GRH_23 iff all A_N PSD; since infinitely many distinct zeros, equivalently all Delta_N>0.
 Proof uses Hamburger moment theorem, compact support from absolute spectral bound,
 analytic continuation of Cauchy transform and positive residues; independent review pending.
 C(z)=(1/z) G'(-1/z)/G(-1/z)=sum alpha/(z-alpha).
 Jacobi h_n=Delta_n/Delta_(n-1); beta_n=Delta_n Delta_(n-2)/Delta_(n-1)^2.
 Corrected first determinant: (15 M2^2 M4+3 M0 M2 M6-10 M0 M4^2)/(1440 M0^3).
 Vandermonde determinant uses squared differences, NOT absolute squares for complex nodes.

SPECTRAL PRECONDITIONING (M0.144--147)
 Re[a P(a)^2]=x(u-yv/x)^2-|a|^2 v^2/x for a=x+iy, P(a)=u+iv, x>0.
 If |gamma|>T>=2, |a|<=T^-2, |Im a|<=T^-3, Re a>=kappa_T |a|,
 kappa_T=(4T^2-1)/(4T^2+1). Negative tail <=C_T sup|P'|^2/(kappa_T T^6).
 Lagrange nodes: q_i=l_i/sqrt(x_i). If 2x_i(T^2-1/4)>=1,
 restricted geometry |z-x_i|<=x_i along vertical segment to tail parameter.
 Chebyshev basis T_k(2x/R-1); derivative bound A exp(A|y|)||P||inf, A=2d^2/R.
 No uniform degree-independent sampling lower bound exists for a summable discrete
 spectrum accumulating at zero; constructed polynomial witnesses show super-exponential
 deterioration. No finite positive matrix sequence alone proves universal real-rootedness.
 Nonreal-pair detector: isolate a, conj(a) from all nodes of radius >=|a| using
 Lagrange polynomials; P_n=z^n(eta/a^n L_a+conjugate term), a eta^2=-|a|.
 Q(P_n)<=-2 m_a |a|+C_tail D^2 (r/|a|)^(2n), r<|a|.
 This is a hypothetical counterexample detector, not a detected violation.

HEAT FLOW (M0.148--150)
 H_lam(z)=int_0^inf exp(lam u^2)K(u)cos(zu)du; d_lam H=-H_zz.
 De Bruijn contraction: |Im z|^2<=max(1/4-2 lam,0) for lam>=0 in this convention.
 Dobner generalized Newman nonnegativity (external theorem, applicability must be checked).
 Candidate interval 0<=Lambda_23<=1/8. GRH_23 iff Lambda_23=0 under these hypotheses.
 Simple zero motion z'=H''/H'; real simple symmetric product yields
 x_k'=1/x_k+4 x_k sum_{j!=k}1/(x_k^2-x_j^2).
 Adjacent gap g: (g^2)'=8-4 E g^2, E=sum_other 1/[(b-x_j)(a-x_j)]>=0.
 Backward bound g(lam)^2>=g(lam1)^2-8(lam1-lam), only during valid trajectories.
 M_2k'=M_(2k+2); b_k'=(2k+2)(2k+1)b_(k+1)-2b_1 b_k.
 p_m'=4m sum_{j=1}^m p_j p_(m+1-j)-2m(2m+1)p_(m+1).
 Delta_1'=28p1^2 p3+34p2 p3-20p1 p2^2-42p1 p4.
 Xi_lam(s)=1/sqrt(4pi lam) int_R exp(-v^2/(4lam)) Xi(s+v)dv, lam>0.
 q(t)=log(t/c)+i pi/2; B(t)=2 c^(-1/2-it) Gamma(1/2+it).
 A_lam(t)=B(t)exp(lam q(t)^2), phase theta=arg A.
 Gaussian saddle v*=delta+2lam log(t/c); fixed lam>0 shifts to absolute convergence.
 Candidate two-wave approximation H_lam(t+iy)~2|A|exp(-i pi y/2)
 cos(theta+i y log(t/c)); relative error O_lam(t^-eta) away from cancellation,
 absolute error scale |A| exp(|y|log(t/c)) t^-eta; eta=min(lam log2,1/2).
 Candidate Rouché disks of radius 1/[4 log(t_k/c)] where theta(t_k)=(k+1/2)pi.
 High-ordinate real-rootedness argument needs explicit tail/growth constants,
 uniform analytic control and independent review. No effective T_lam supplied.
 Proposed bound T_lam<=exp(C log(1/lam)/lam) remains UNPROVED.
 Even one verified positive deformation cannot settle lam->0+.
'''

# Exact rational reference intervals are inherited proposals, NOT validated enclosures.
HECKE23_PROPOSED_NODES = (
    ('1','0.03820','0.03830'), ('2','0.01950','0.01960'),
    ('3','0.01267','0.01270'), ('4','0.00945','0.00950'),
    ('5','0.00765','0.00770'), ('6','0.00597','0.00600'),
    ('7','0.00465','0.00470'), ('8','0.00367','0.00370'),
    ('9','0.00341','0.00350'), ('10','0.00305','0.00310'),
)
# Earlier numerical margins intentionally NOT hard-coded as accepted results.
# A later independent evaluator must recompute bounds from exact source intervals.
FINITE_CERTIFICATE_PLAN = {
    '2x2': {'required_height': 18, 'status': 'CONDITIONAL_NOT_ACCEPTED'},
    '3x3': {'required_height': 18, 'status': 'CONDITIONAL_NOT_ACCEPTED'},
    '4x4': {'required_height': 18, 'status': 'CONDITIONAL_NOT_ACCEPTED'},
    '5x5': {'required_height': 40, 'status': 'CONDITIONAL_NOT_ACCEPTED'},
    'all_dimensions': {'status': 'UNRESOLVED'},
}

REGRESSION_PLAN = (
    'Canonical encoding stable; reject floats, invalid hashes and duplicate keys',
    'Dirichlet character table exact order, parity and minimal conductor',
    'Hecke23 lattice, eta recurrence and product agree; first six [1,-1,-1,0,0,1]',
    'Euler-Maclaurin zeta(2), N=2, M=2 encloses [263/160,79/48] as reference result',
    'Exact log interval contains independent log2 enclosure; psi(10)=log2520',
    'Interval LDL handles inconclusive pivots; negative witnesses require rigorous inputs',
    'PF2 counterexample 1+w+w^2 must not be certified PF_infinity',
    'Off-critical conjugate pair: negative witness; finite positive matrix not universal',
    'Missing zero counts, overlapping disks, unresolved multiplicity => INDETERMINATE',
    'No self-approval, stale epoch, forged signature, swapped manifest or duplicate task',
    'Heat strip at lam=0,1/16,1/8: squared widths 1/4,1/8,0',
    'No execution, certification or automatic gate opening in this source release',
)
# This is a proposed test plan, NOT a report of passed tests.


# ---------- M0.151: consolidated evidence design and heat error budgets ----------
# These constants identify the supplied parent files, not an external approval.
PARENT_SOURCES = (
    ('JMS_GRH_17000000_MASTER_M0157_DSM.py', 140405, '33af42d6ddbcb08b043c57a2d445dd0872d6a85c73853e0f68b640f0d47bc945'),
    ('JMS_GRH_17000000_MASTER_M0156.py', 130669, '37374dcb14ba291592868ed3622be1f6c7d09b3ef69f82c93d503f4b28919a24'),
    ('JMS_GRH_17000000_MASTER_M0155.py', 119509, 'd697e46338c5f45248d3e9ad13b68f6f0c82bbd450865018d704963a8e6ecc97'),
    ('JMS_GRH_17000000_MASTER_M0154_R1_R4.py', 110480,
     '784e79056022b60cdc4df4242f18a6beccdf2dfc02edf6704c16f097e7d1c80d'),
    ('JMS_GRH_17000000_MASTER_M0153_R4.py', 102817,
     '16b6b73514ddede16afee6fedd1b32b5153382b47929d3555fd1a0be10895723'),
    ('JMS_GRH_17000000_MASTER_M0152.py', 89106,
     '969ae1b4e6e7b475268425fb9577be56002fc3eaebc8b196fe2fbe5316c074ce'),
    ('JMS_GRH_17000000_MASTER_M0151.py', 78399,
     'c8b79c47a84c71296853a05ef1d83b02d5cc00d14d9a86f6fad142322a2f2459'),
    ('JMS_GRH_17000000_MASTER.py', 44230,
     '37b73e601452506f89f00519dbfe3ee8da43b742978e0fe02be4b5aca7ed7b1f'),
    ('JMS_GRH_17000000_MASTER_G0_G7.py', 61534,
     '587950c166494c9488418671603ac110355146fec7a1b26710d93afd560a9b67'),
)

@dataclass(frozen=True)
class ProofObligation:
    obligation_id: str
    gate: str
    title: str
    requires: tuple[str, ...]
    deliverable: str
    status: str = 'OPEN_UNVERIFIED'


PROOF_OBLIGATIONS = (
    ProofObligation('P00', 'G0', 'Adopt reconstructed baseline', (),
                    'Independent signed baseline adoption and discrepancy dispositions'),
    ProofObligation('P01', 'G1', 'Dirichlet normalization and reference values', ('P00',),
                    'Primitive conductor, parity, rigorous reference enclosures and replay'),
    ProofObligation('P02', 'G2', 'Bounded-region zero isolation', ('P01',),
                    'Holomorphic identity, boundary nonvanishing and multiplicity certificates'),
    ProofObligation('P03', 'G2', 'Regional completeness', ('P02',),
                    'Independent upper/total count for identical region and disjoint isolators'),
    ProofObligation('P04', 'G3', 'Number-field and Euler-factor identity', ('P03',),
                    'Verified field data, local factors including ramification, scoped reductions'),
    ProofObligation('P05', 'G4', 'Hecke-23 arithmetic and theta representation', ('P04',),
                    'Independent coefficient and completed-function correspondence'),
    ProofObligation('P06', 'G4', 'Rigorous moment and spectral arithmetic', ('P05',),
                    'Error-bounded quadrature, Newton sums and finite Hankel certificates'),
    ProofObligation('P07', 'G4', 'Heat convolution and fixed-positive-parameter estimates', ('P05',),
                    'Explicit Stirling, L-growth, Gaussian tails and analytic error budgets'),
    ProofObligation('P08', 'G4', 'High-ordinate real-rootedness at fixed lambda', ('P07',),
                    'Effective cutoff, disjoint symmetric disks and complementary strip exclusion'),
    ProofObligation('P09', 'G4', 'Finite-height heat zero completeness', ('P03','P07'),
                    'Rigorous count, all isolated real zeros, and coverage through cutoff'),
    ProofObligation('P10', 'G4', 'Universal positive-deformation limit', ('P08','P09'),
                    'One proof covering a sequence lambda_n -> 0+, not a fixed finite list'),
    ProofObligation('P11', 'G5', 'External formal theorem correspondence', ('P00',),
                    'Pinned Lean/Mathlib kernel check, axiom audit and exact theorem scope'),
    ProofObligation('P12', 'G6', 'Independent evidence evaluation', ('P01','P03','P04','P05','P11'),
                    'Independent signed dispositions of in-scope evidence, including unresolved claims'),
    ProofObligation('P13', 'G7', 'Durable registry qualification', ('P12',),
                    'Atomic idempotency, epoch fencing, revocation and reconciliation under load'),
    ProofObligation('P14', 'G7', 'Production scale', ('P13',),
                    'Separate authorization and 17,000,000 distinct accepted nonrevoked artifacts'),
    ProofObligation('P15', 'G4', 'General finite-order Hecke GRH', ('P10',),
                    'Additional theorem for arbitrary eligible fields and characters; not implied by Hecke-23'),
)
# This is a research-obligation graph, not an alternative gate DAG. G4/G6 may
# qualify scoped infrastructure without settling P10 or P15. P15 requires more
# than P10; predecessor completion alone is never a proof or authorization.

BUILD_SEQUENCE = (
    ('M0.151', 'Consolidate uploaded sources, audit contracts and define heat error budget', 'SOURCE_DRAFT'),
    ('M0.152', 'Derive explicit one-wave error bounds; independent review and global cutoff pending', 'SOURCE_DRAFT'),
    ('M0.153', 'Qualify rigorous complex backend and contour certificates', 'PLANNED_AFTER_EXTERNAL_G0'),
    ('M0.153-R4', 'Integrate pinned Lean reproduction checklist and package consistency inspector; no reproduction', 'SOURCE_DRAFT'),
    ('M0.154', 'Integrate R1-R4 compliance assessment and scoped claim ledger; external reproduction still pending', 'SOURCE_DRAFT'),
    ('M0.155', 'Add private exact contour certificate layer; durable transactional registry remains planned', 'SOURCE_DRAFT'),
    ('M0.156', 'Adaptive contour reference and regional reconciliation; synthetic fixtures only', 'SOURCE_DRAFT'),
    ('M0.157', 'DSM-HEC-001 proposed scope boundary and release request binding', 'SOURCE_DRAFT'),
    ('M0.158', 'Private synthetic transactional registry and Merkle checks; production qualification pending', 'SOURCE_DRAFT'),
    ('M0.159', 'Independent trust, signed checkpoints, revocation and production qualification', 'PLANNED_AFTER_EXTERNAL_AUTHORIZATION'),
)


def _exact_q(value: int | Q) -> Q:
    if type(value) is int or isinstance(value, Q):
        return Q(value)
    raise TypeError('Only integer or Fraction bounds allowed; no floats or booleans')


@dataclass(frozen=True)
class HeatErrorBudget:
    """Absolute one-wave errors in a common certified normalization.

    Scale and all error terms must be supplied by an external rigorous backend.
    These are not measured errors. Each term is a nonnegative upper bound.
    """
    low_region: Q
    stirling: Q
    dirichlet: Q
    high_region: Q
    gaussian_extension: Q
    rounding: Q

    def __post_init__(self):
        for f in fields(self):
            value = _exact_q(getattr(self, f.name))
            if value < 0:
                raise ValueError('Negative error allowance')
            object.__setattr__(self, f.name, value)

    @property
    def total(self) -> Q:
        return sum((getattr(self, f.name) for f in fields(self)), Q(0))


class _HeatEffectiveDesign:
    """Private exact acceptance layer. No quadrature or zero search supplied."""

    @staticmethod
    def gaussian_tail_upper(lam: Q, distance: Q, exp_upper: Q) -> Q:
        # For normalized Gaussian (4 pi lam)^(-1/2) exp(-x²/(4 lam)),
        # tail from d>0 <= sqrt(lam/pi)/d * exp(-d²/(4 lam)).
        # Avoid irrational square roots: sqrt(lam/pi) <= 1 for 0<lam<=1/8.
        lam, distance, exp_upper = map(_exact_q, (lam, distance, exp_upper))
        if not 0 < lam <= Q(1,8) or distance <= 0 or not 0 < exp_upper <= 1:
            raise ValueError('Invalid Gaussian tail inputs')
        return min(Q(1), exp_upper/distance)

    @staticmethod
    def arithmetic_error_upper(power_two_upper: Q) -> Q:
        # For sigma>=2: sum_{n>=2} d(n)n^-sigma <= 2^(2-sigma) zeta(2)^2
        # and zeta(2)<=2 by integral comparison. Exponential bound external.
        p = _exact_q(power_two_upper)
        if not 0 < p <= 1:
            raise ValueError('Require certified upper bound on 2^(2-sigma)')
        return 4*p

    @staticmethod
    def two_wave_margin(left: HeatErrorBudget, right: HeatErrorBudget,
                        model_boundary_lower: Q, model_linearization_error: Q) -> ConditionalResult:
        lower, model_error = map(_exact_q, (model_boundary_lower, model_linearization_error))
        if min(lower, model_error) < 0:
            raise ValueError('Invalid boundary bound')
        margin = lower - model_error - left.total - right.total
        return ConditionalResult('ROUCHE_MARGIN_POSITIVE' if margin > 0 else 'UNRESOLVED',
            margin, ('Same absolute normalization throughout closed contour',
                     'Holomorphic comparison model has exactly one zero in disk',
                     'All error components and lower bounds rigorously verified',
                     'Disk conjugation-invariant; actual function real under conjugation',
                     'Independent review; complementary strip exclusion is separate'))

    @staticmethod
    def complementary_strip_margin(model_lower: Q, left: HeatErrorBudget,
                                   right: HeatErrorBudget) -> ConditionalResult:
        lower = _exact_q(model_lower)
        if lower < 0:
            raise ValueError('Invalid model modulus bound')
        margin = lower-left.total-right.total
        return ConditionalResult('REGION_ZERO_EXCLUSION_MARGIN' if margin > 0 else 'UNRESOLVED',
            margin, ('Uniform model lower bound over entire stated complementary region',
                     'Both wave error bounds uniform in same region and normalization',
                     'Disks cover all model zeros and boundary conventions are exact'))


@dataclass(frozen=True)
class DraftTaskIdentity:
    """Future registry identity, not a job ticket or accepted evidence."""
    gate_id: str
    family_id: str
    theorem_id: str
    algorithm_id: str
    parameter_hash: str
    normalization_hash: str
    def __post_init__(self):
        if self.gate_id not in GATES or any(type(x) is not str or not x.strip()
            for x in (self.family_id, self.theorem_id, self.algorithm_id)):
            raise ValueError('Invalid task scope')
        if not all(_is_hash(x) for x in (self.parameter_hash, self.normalization_hash)):
            raise ValueError('Invalid task binding')
    @property
    def task_hash(self) -> str:
        return digest(('JMS-GRH/task/v1', PROJECT, self))


@dataclass(frozen=True)
class DraftAttemptIdentity:
    """Run identity is deliberately distinct from mathematical task identity."""
    task_hash: str
    manifest_hash: str
    epoch: int
    attempt: int
    worker_id: str
    def __post_init__(self):
        if not all(_is_hash(x) for x in (self.task_hash, self.manifest_hash)):
            raise ValueError('Invalid attempt binding')
        if type(self.epoch) is not int or self.epoch < 0 or type(self.attempt) is not int or self.attempt < 1:
            raise ValueError('Invalid epoch/attempt')
        if type(self.worker_id) is not str or not self.worker_id.strip():
            raise ValueError('Missing worker identity')
    @property
    def attempt_hash(self) -> str:
        return digest(('JMS-GRH/attempt/v1', PROJECT, self))


REGISTRY_TRANSACTION_SPEC = {
    'mode': 'SYNTHETIC_STORAGE_REFERENCE_ONLY_NO_CERTIFICATION',
    'unique_active_task': 'Unique task identity within approved scope; attempts do not increase certified count',
    'candidate': 'Bind task, attempt, manifest, artifact bytes, scope and evidence classification',
    'acceptance': 'Future external verifier authenticates reviewer, signature, scope, policy, epoch and exact evidence',
    'atomic_commit': 'Compare current epoch and attempt fence; insert decision + ledger event + active task index in one transaction',
    'revocation': 'Append revocation event; update active index atomically; preserve historical evidence',
    'reconciliation': 'Count distinct currently accepted nonrevoked task identities; separately report duplicate mathematical claims',
    'checkpoint': 'External signed checkpoint and independently reconciled storage required; hash chain alone cannot detect truncation',
    'm0_mutation': 'DISABLED',
}


def obligation_plan() -> dict[str, Any]:
    return {'project': PROJECT, 'version': VERSION, 'mode': MODE,
            'obligations': [dict((f.name, getattr(o,f.name)) for f in fields(o)) for o in PROOF_OBLIGATIONS],
            'universal_hecke_grh': 'NOT_ESTABLISHED', 'authorized': False}


def design_audit() -> dict[str, Any]:
    """Read-only structural check; never tests mathematics or authenticates decisions."""
    issues = []
    seen = set()
    requirements = set()
    for c in GATE_CONTRACTS:
        if c.gate_id in seen or c.gate_id not in GATES:
            issues.append('Invalid/duplicate gate: '+c.gate_id)
        if not set(c.predecessors) <= seen:
            issues.append('Gate predecessor order: '+c.gate_id)
        seen.add(c.gate_id)
        for r in c.requirements:
            if r.requirement_id in requirements or not r.requirement_id.startswith(c.gate_id+'-R'):
                issues.append('Invalid/duplicate requirement: '+r.requirement_id)
            requirements.add(r.requirement_id)
        if not set(c.discrepancy_ids) <= set(DISCREPANCIES):
            issues.append('Unknown discrepancy: '+c.gate_id)
    if seen != set(GATES):
        issues.append('Incomplete gate inventory')
    known = set()
    for o in PROOF_OBLIGATIONS:
        if o.obligation_id in known or o.gate not in seen or not set(o.requires) <= known:
            issues.append('Invalid obligation: '+o.obligation_id)
        known.add(o.obligation_id)
    return {'structural_status': 'PASS' if not issues else 'FAIL', 'issues': issues,
            'gates': len(seen), 'requirements': len(requirements), 'obligations': len(known),
            'approved_gates': 0, 'math_regression': 'NOT_RUN', 'lean_build': 'NOT_RUN',
            'authorization': 'DISABLED', 'certified_artifacts': 0}


def source_provenance() -> dict[str, Any]:
    # Read only this executing source, never a user-selected path or remote URL.
    from pathlib import Path
    data = Path(__file__).read_bytes()
    return {'project': PROJECT, 'version': VERSION,
            'current_source_sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data),
            'parent_sources': [{'filename': n, 'bytes': b, 'sha256': h} for n,b,h in PARENT_SOURCES],
            'identity_is_not_authentication': True, 'independent_approval': False}


M0151_SPEC = r'''
M0.151 EFFECTIVE HEAT ERROR BUDGET (design; not a theorem closure)
 For 0<lambda<=1/8 and t>0, J(delta,t) has saddle center
 m=delta+2 lambda log(t/c), with Gaussian variance 2 lambda after factoring
 absolute real exponential growth. The imaginary phase must be retained.
 Use the split 0<=v<=V0, V0<=v<=V1, and V1<=v<infinity with V0>=3/2
 for the absolute Dirichlet bound (sigma=1/2+v>=2).
 Bound errors separately: low-region growth and Gaussian suppression;
 middle-region uniform Stirling error and Dirichlet tail; high-region
 gamma/L-function growth and Gaussian suppression; extension of leading
 Gaussian to full real line; and rounding/integration error.
 Normalized one-sided Gaussian tail for d>0 is <=sqrt(lambda/pi)/d
 *exp(-d^2/(4lambda)). For lambda<=1/8, sqrt(lambda/pi)<=1.
 |L(s)-1| <= 4*2^(2-sigma) for sigma>=2, using |a_n|<=d(n).
 Every bound must be converted to the SAME absolute normalization;
 relative errors near cancellation are invalid. The two waves' errors add.
 A symmetric disk with a holomorphic one-zero model and strictly positive
 Rouché margin has exactly one real simple zero, conditional on verified inputs.
 Complementary strip exclusion is a separate certificate. A finite cutoff
 also needs independent total zero counting, boundary checks and multiplicities.
 A sequence lambda_n -> 0+ with ALL zeros real at each lambda_n implies
 real-rootedness at zero by local uniform convergence and Hurwitz's theorem:
 super-exponential kernel decay dominates exp(lambda_n u^2+Y*u) uniformly
 on compact complex sets; H_0(0)>0 excludes the identically-zero limit.
 Verifying any fixed finite list of positive lambda values does NOT suffice.
 Neither an effective T_lambda nor its proposed uniform rate is established.
'''

EXTENSION_REGRESSION_PLAN = (
    'M151: exact error budget rejects float/negative inputs; zero margin unresolved.',
    'M151: independent Gaussian/Stirling/Dirichlet error constants use identical normalization.',
    'M151: separate one-zero disk from complementary strip and finite-height completeness.',
    'M151: fixed finite heat parameter list never yields a universal deformation-limit proof.',
    'G7: repeated attempt identity never creates another active task certificate.',
    'G7: signed checkpoint required to detect ledger truncation; raw hashes do not authenticate.',
    'M0 structural audit checks all gate, requirement and proof obligation identifiers without opening gates.',
)


# ---------- M0.152: explicit one-wave error envelopes (unexecuted draft) ----------
@dataclass(frozen=True)
class RelativeWaveBudget:
    """Bounds in units of S=|B(t)| exp(delta*ell+lambda*ell^2).

    Not relative to the possibly cancelling sum of waves. No externally
    authenticated evidence, numerical integration, or certification is implied.
    """
    low: Q
    gamma_middle: Q
    arithmetic_middle: Q
    high: Q
    extension: Q
    def __post_init__(self):
        for f in fields(self):
            value = _exact_q(getattr(self, f.name))
            if value < 0:
                raise ValueError('Negative relative error')
            object.__setattr__(self, f.name, value)
    @property
    def total(self) -> Q:
        return self.low + self.gamma_middle + self.arithmetic_middle + self.high + self.extension

    def absolute_budget(self, scale_upper: Q, rounding_upper: Q) -> HeatErrorBudget:
        """Requires a separately validated upper bound for S in shared units."""
        S, rounding = map(_exact_q, (scale_upper, rounding_upper))
        if S <= 0 or rounding < 0:
            raise ValueError('Invalid absolute scale or rounding allowance')
        return HeatErrorBudget(S*self.low, S*self.gamma_middle,
            S*self.arithmetic_middle, S*self.high, S*self.extension, rounding)


class _HeatExplicit152:
    """Private analytical acceptance layer; no CLI dispatch, no zero search.

    Assumes the inherited Hecke-23 normalization, functional equation,
    entire L(s), |a_n|<=d(n), and order/growth needed for strip PL.
    All bounds await independent review. Exact rational arithmetic is not
    evidence of the truth of supplied log enclosures or analytic premises.
    """
    @staticmethod
    def gamma_log_error(t: Q, v: Q) -> Q:
        t, v = map(_exact_q, (t, v))
        if t <= 0 or v < 0:
            raise ValueError('Require t>0 and v>=0')
        return (v*v/2+2*v)/t

    @staticmethod
    def negative_exp_upper(x: Q) -> Q:
        # e^(-x) <= 2^(-floor(x)); cap exponent for bounded allocation.
        # The cap weakens, never strengthens, the mathematical bound.
        x = _exact_q(x)
        if x < 0:
            raise ValueError('Expected nonnegative exponent magnitude')
        k = min(4096, x.numerator//x.denominator)
        return Q(1, 1 << k)

    @staticmethod
    def positive_exp_upper_small(x: Q) -> Q:
        # e^x <= 1/(1-x) for 0<=x<1; reject rather than extrapolate.
        x = _exact_q(x)
        if not 0 <= x < 1:
            raise ValueError('Small-exponent enclosure unavailable')
        return 1/(1-x)

    @staticmethod
    def power_two_negative_upper(x: Q) -> Q:
        x = _exact_q(x)
        if x < 0:
            raise ValueError('Expected nonnegative exponent magnitude')
        k = min(4096, x.numerator//x.denominator)
        return Q(1, 1 << k)

    @staticmethod
    def tail_upper(lam: Q, distance: Q, broadened: bool = False) -> Q:
        lam, distance = map(_exact_q, (lam, distance))
        if not 0 < lam <= Q(1,8) or distance <= 0 or type(broadened) is not bool:
            raise ValueError('Invalid Gaussian tail domain')
        # Variance 2*lam (ordinary) or 4*lam (broadened).
        # sqrt(lam/pi) and sqrt(2*lam/pi) are both <1 here.
        divisor = (8 if broadened else 4)*lam
        return min(Q(1), _HeatExplicit152.negative_exp_upper(distance**2/divisor)/distance)

    @staticmethod
    def uniform_wave_budget(lam: Q, t: Q, ell: Interval, V0: Q, V1: Q) -> RelativeWaveBudget:
        """Uniform in |delta|<=1/2, for a fixed positive ordinate t.

        ell must independently enclose log(t/c), c=2*pi/sqrt(23).
        Return is in the real Gaussian scale S for each delta, not the
        leading complex-wave modulus. Require saddle strictly inside split.
        Raises on inadequate parameters; never returns a guessed cutoff.
        """
        lam, t, V0, V1 = map(_exact_q, (lam,t,V0,V1))
        if not isinstance(ell, Interval):
            raise TypeError('Exact log interval required')
        if not 0 < lam <= Q(1,8) or t < 2 or t < 16*lam or not Q(3,2) <= V0 < V1:
            raise ValueError('Invalid deformation, height, or integration split')
        mlo = -Q(1,2)+2*lam*ell.lo
        mhi = Q(1,2)+2*lam*ell.hi
        if not V0 < mlo <= mhi < V1:
            raise ValueError('Gaussian saddle not enclosed strictly inside split')
        d0, d1 = mlo-V0, V1-mhi
        E0 = _HeatExplicit152.gamma_log_error(t,V0)
        E1 = _HeatExplicit152.gamma_log_error(t,V1)
        F0 = _HeatExplicit152.positive_exp_upper_small(E0)
        F1 = _HeatExplicit152.positive_exp_upper_small(E1)
        # PL bound on -1<=sigma<=2, and absolute Dirichlet bound for sigma>=2.
        Lmax = 4*(t+4)**3
        low = (Lmax*F0+1)*_HeatExplicit152.tail_upper(lam,d0)
        gamma_middle = F1-1
        arithmetic_middle = 4*F1*_HeatExplicit152.power_two_negative_upper(V0-Q(3,2))
        # For v>=V1: E(v)<=[2(v-m)^2+(m+1)^2]/t.
        # t>=16*lam lets the quadratic term broaden the Gaussian.
        factor = _HeatExplicit152.positive_exp_upper_small((mhi+1)**2/t)
        high = 10*factor*_HeatExplicit152.tail_upper(lam,d1,broadened=True)
        extension = _HeatExplicit152.tail_upper(lam,mlo)
        return RelativeWaveBudget(low,gamma_middle,arithmetic_middle,high,extension)


M0152_SPEC = r'''
M0.152 EXPLICIT ONE-WAVE ERROR ENVELOPES (analytical draft; not certified)
 Let 0<lambda<=1/8, t>=2, |delta|<=1/2, c=2pi/sqrt(23)>1.
 ell=log(t/c), q=ell+i*pi/2, B=2c^(-1/2-it)Gamma(1/2+it).
 R(v)=Gamma(1/2+v+it)/[Gamma(1/2+it)exp(v log(it))].
 Euler summation for psi gives psi(z)=log z-1/(2z)+remainder with
 |remainder|<=1/2 int_0^inf |z+x|^-2 dx <= pi/(4t) for Re z>0.
 Also |log(1/2+w+it)-log(it)|<=(1/2+w)/t by horizontal integration.
 Thus |psi(1/2+w+it)-log(it)|<=(w+2)/t. Integrating for 0<=w<=v
 gives |log R(v)|<=E(v)=(v^2/2+2v)/t. The logarithm is the integrated
 branch; no principal-log discontinuity. |R|<=exp(E), |R-1|<=exp(E)-1.
 Reference for standard gamma asymptotic context: https://dlmf.nist.gov/5.11 .

 L-growth: |L(2+it)|<=zeta(2)^2<=4. By the entire completed functional
 equation, at sigma=-1, |L(-1+it)|<=4 c^-3 |t|(1+t^2).
 For L(s)/(s+2)^3 on the strip -1<=Re s<=2 both boundary moduli <=4.
 Phragmen-Lindelof applies given finite order-one growth (from the entire
 theta representation and inverse Gamma; verify independently). Consequently
 |L(s)|<=4|s+2|^3<=4(t+4)^3 for 1/2<=Re s<=2, t>=0. For Re s>=2,
 absolute Dirichlet convergence gives |L|<=4. For v>=3/2,
 |L(1/2+v+it)-1|<=4*2^(3/2-v).

 Normalize the one-wave absolute error by S=|B| exp(delta*ell+lambda*ell^2),
 not by the sum of two waves. After completing the square, Gaussian density
 g(v-m)=(4pi lambda)^(-1/2)exp(-(v-m)^2/(4lambda)), m=delta+2lambda*ell.
 The exact difference from B exp(delta*q+lambda*q^2) is bounded by S times
 [int_0^inf g(v-m)|R(v)L(1/2+v+it)-1|dv + int_-inf^0 g(v-m)dv].
 The omitted phase has unit modulus in this absolute error calculation.
 Choose 3/2<=V0<mlo<=m<=mhi<V1 with mlo=-1/2+2lambda*ell_lower,
 mhi=1/2+2lambda*ell_upper. d0=mlo-V0, d1=V1-mhi.
 Let G_a(d)=min(1,exp(-d^2/(4a))/d) for a=lambda or 2lambda.
 One-sided normalized Gaussian tail <=G_a(d) since sqrt(a/pi)<=1.
 The five relative-to-S error allowances are:
 low: (4(t+4)^3 exp(E(V0))+1) G_lambda(d0);
 gamma_middle: exp(E(V1))-1;
 arithmetic_middle: 4 exp(E(V1)) 2^(3/2-V0);
 high: 10 exp((mhi+1)^2/t) G_(2lambda)(d1);
 extension: G_lambda(mlo).
 High proof: E(v)<=[2(v-m)^2+(m+1)^2]/t using v=m+(v-m),
 2|v-m|<=(v-m)^2+1. For t>=16lambda the Gaussian broadens to
 variance 4lambda, normalization increases by sqrt(2)<2; |RL-1|<=5exp(E).
 Exact rational implementation replaces exp(x) by 1/(1-x) for 0<=x<1,
 and exp(-x), 2^(-x) by 2^(-min(floor(x),4096)) for x>=0. The cap
 is safe but can prevent tight bounds at extreme heights. Inadequate
 saddle separation or small-exponent hypotheses raise ValueError.
 For fixed lambda>0 the *uncapped analytic* bounds tend to zero choosing
 V0=lambda*ell, V1=4lambda*ell at sufficiently large t: low/high/extension
 decay as exp(-Omega_lambda(log(t)^2)), gamma_middle=O_lambda(log(t)^2/t),
 arithmetic_middle=O_lambda(t^(-lambda log 2)). No uniform limit as lambda->0.
 To convert to |A exp(delta*q)| units multiply by exp(lambda*pi^2/4)<2.
 Both waves must use a common normalization before adding errors.
 These estimates address P07 only; no explicit global cutoff, uniform
 strip cover, Rouché disk phase bound, finite zero counts, or GRH established.
 Proof-obligation states remain OPEN_UNVERIFIED; no mathematical tests run.
'''

M0152_REGRESSION_PLAN = (
    'M152: gamma-log envelope compared with independent complex ball log Gamma ratio, including branch convention.',
    'M152: PL strip-growth premises independently reviewed; low-region bound cannot be applied to an unrelated L-function.',
    'M152: exact bounds reject invalid log intervals, bad splits, t<2, and small-exponent domain violations.',
    'M152: ordinary and broadened Gaussian bounds checked by rigorous integration.',
    'M152: dyadic exponent cap weakens bounds; no false underflow to zero.',
    'M152: relative-to-S bounds converted to common absolute scale, not relative to cancelling two-wave sum.',
    'M152: fixed-height success cannot be promoted to a global cutoff or lambda->0 theorem.',
)


def heat_explicit_design() -> dict[str, Any]:
    return {'project': PROJECT, 'version': VERSION, 'gate': 'G4', 'obligation': 'P07',
        'status': 'DERIVED_DRAFT_REVIEW_PENDING', 'domain': '0<lambda<=1/8; t>=2; |delta|<=1/2',
        'normalization': 'S=|B(t)| exp(delta*ell+lambda*ell^2)',
        'error_components': ['low','gamma_middle','arithmetic_middle','high','extension'],
        'rounding': 'Separate absolute allowance', 'global_cutoff': 'NOT_ESTABLISHED',
        'input_evidence_verified': False, 'math_regression': 'NOT_RUN',
        'project_certified': False, 'authorized': False, 'specification': M0152_SPEC}


# ---------- M0.153-R4: externally produced Lean reproduction evidence ----------
# R4 is a subordinate reproduction gate of G5, not a replacement for G4.
# User-supplied acceptance checklist is preserved; the machine receipt format
# below is a proposed extension. No Lean or repository commands run here.
R4_FILES = ('run-metadata.txt', 'repository-head.txt', 'repository-status.txt',
    'toolchain.txt', 'dependency-lock.txt', 'source-hashes.txt', 'build.log',
    'axioms.log', 'statement-scope.log', 'negative-checks.log', 'final-verdict.txt')
R4_REPO = 'https://github.com/lsernau/grh-lean'
R4_METADATA = ('utc_timestamp', 'operator_identity', 'host_identity', 'os',
    'architecture', 'cpu_count', 'memory', 'tool_versions')
R4_CHECKS = ('clean_environment', 'clean_before', 'clean_after', 'exact_source',
    'dependency_lock_verified', 'cache_acquisition', 'lake_build', 'kernel_checks',
    'axiom_audit', 'exact_statements', 'scope_comparison', 'forbidden_token_audit',
    'tamper_tests')
R4_SCOPE = 'Ordinary RH and Dirichlet GRH: exact reproduced formal declarations only'
R4_REGRESSION_PLAN = (
    'R4: absent/empty/missing evidence, malformed receipt, duplicate JSON keys, failed check, wrong pins, wrong scope -> reject.',
    'R4: changed log bytes or hash inventory mismatch -> reject; matching hashes alone do not authenticate the operator.',
    'R4: reject symlinks and nonregular files; do not execute evidence content.',
    'R4: record exact declarations and transitive axioms; lexical token scan alone is not a proof audit.',
    'R4: a structurally valid package never changes G0/G5/R4 acceptance or certified artifact count.',
)


def r4_contract() -> dict[str, Any]:
    return {
        'project': PROJECT, 'gate': 'R4', 'parent_gate': 'G5',
        'prerequisite': 'Independent G0 authorization for scoped local reproduction',
        'status': 'NOT_ACCEPTED', 'repository': R4_REPO,
        'commit': FORMAL_REFERENCE['repository_commit'], 'lean': FORMAL_REFERENCE['lean'],
        'mathlib': FORMAL_REFERENCE['mathlib'],
        'required_evidence': dict(zip(R4_FILES, (
            'UTC timestamp, operator identity, host identity, OS, architecture, CPU count, memory, tool versions',
            'git rev-parse HEAD and repository URL',
            'Clean/modified repository state before and after',
            'Exact Lean toolchain and Lake version',
            'SHA-256 of lake-manifest.json and extracted Mathlib revision',
            'Source hashes or deterministic source archive hash',
            'Complete cache acquisition and lake build output, including exit statuses',
            'Complete lake env lean scripts/PrintAxioms.lean output',
            'Exact theorem declarations and scope comparison',
            'Forbidden-token and tamper-test results',
            'Machine-generated verdict and hashes of all other required evidence files',
        ))),
        'required_checks': R4_CHECKS, 'theorem_candidates': FORMAL_REFERENCE['theorem_candidates'],
        'expected_axioms': FORMAL_REFERENCE['expected_axioms'], 'scope': R4_SCOPE,
        'acceptance': 'Independent operator reproduces exact pins in clean environment, kernel checks pass, exact statements and transitive axiom audit recorded, independent reviewer authenticates and accepts scope and evidence.',
        'maximum_classification_after_independent_acceptance': 'FORMALLY_VERIFIED',
        'non_implications': ['Universal Hecke-GRH', 'Mathematical community acceptance', 'Correctness of Python implementation', 'Automatic G5 approval or production release'],
        'receipt_schema': 'JMS-GRH/R4-receipt/v1 (proposed JSON in final-verdict.txt)',
        'local_execution': 'DISABLED', 'local_acceptance': 'DISABLED',
        'operator_notes': [
            'Execute only after external scoped authorization, in a clean isolated environment.',
            'Verify remote origin, detached pinned HEAD, exact toolchain, full dependency lock and clean source state; preserve actual command and exit code transcripts.',
            'Record cache provenance and integrity; use clean independent kernel replay rather than treating a downloaded cache as proof of local reproduction.',
            'Capture exact fully qualified theorem declarations, hypotheses and transitive axioms; confirm candidate names against the pinned source.',
            'Audit sorry/admit, sorryAx, unapproved axioms and trusted extensions; forbidden-token scans alone are not sufficient and comments are not proof admissions.',
            'Use disposable copies for tamper tests; reject changed source/lock/log/claim; never alter the pinned clean run.',
            'Machine verdict must be independently authenticated and bound to the complete evidence manifest; this draft cannot accept R4.',
        ],
    }


def r4_receipt_template() -> dict[str, Any]:
    """Non-passing template. Placeholders are never treated as observations."""
    return {'schema': 'JMS-GRH/R4-receipt/v1', 'project': PROJECT, 'gate': 'R4',
        'repository': R4_REPO, 'commit': FORMAL_REFERENCE['repository_commit'],
        'lean': FORMAL_REFERENCE['lean'], 'mathlib': FORMAL_REFERENCE['mathlib'],
        'metadata': {k: None for k in R4_METADATA},
        'manifest_sha256': None, 'source_inventory_sha256': None,
        'checks': {k: 'NOT_RUN' for k in R4_CHECKS},
        'theorems': {k: None for k in FORMAL_REFERENCE['theorem_candidates']},
        'axioms': None, 'scope': R4_SCOPE,
        'evidence_sha256': {k: None for k in R4_FILES[:-1]},
        'machine_verdict': 'NOT_RUN'}


def _r4_unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('Duplicate JSON key: '+key)
        result[key] = value
    return result


def r4_inspect_package(directory: str) -> dict[str, Any]:
    """Read-only package consistency check, NOT a Lean run or trust verifier.

    Input directory must be a quiescent, operator-controlled snapshot. Does not
    parse semantic claims from logs, authenticate receipts, or verify source
    against upstream bytes. A matching package may still contain fabricated logs.
    """
    from pathlib import Path
    import os
    import stat
    from datetime import datetime, timezone
    issues = []
    hashes = {}
    root = Path(directory)
    result = {'project': PROJECT, 'gate': 'R4', 'parent_gate': 'G5',
        'acceptance': 'NOT_ACCEPTED', 'formal_classification': 'NOT_ESTABLISHED_IN_THIS_BUILD',
        'lean_build': 'NOT_RUN_BY_INSPECTOR', 'operator_authenticated': False,
        'log_semantics_verified': False, 'independent_approval': False,
        'authorization': 'DISABLED', 'certified_artifacts': 0}
    receipt_bytes = None
    try:
        if root.is_symlink() or not root.is_dir():
            raise ValueError('Evidence directory must be a nonsymlink directory')
        # Pin directory descriptor and disallow final-component symlinks. Fail
        # closed on platforms without these primitives. Not a hostile-FS sandbox.
        if not hasattr(os, 'O_NOFOLLOW') or not hasattr(os, 'O_DIRECTORY'):
            raise ValueError('Safe file-open primitives unavailable')
        dfd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            for name in R4_FILES:
                try:
                    fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=dfd)
                    with os.fdopen(fd, 'rb') as stream:
                        before = os.fstat(stream.fileno())
                        if not stat.S_ISREG(before.st_mode) or before.st_size <= 0:
                            raise ValueError('Not a nonempty regular file')
                        limit = 2**20 if name == 'final-verdict.txt' else 2**30
                        if before.st_size > limit:
                            raise ValueError('File exceeds inspection size limit')
                        h = hashlib.sha256(); size = 0; chunks = []
                        while chunk := stream.read(2**20):
                            size += len(chunk)
                            if size > limit:
                                raise ValueError('File exceeds inspection size limit')
                            h.update(chunk)
                            if name == 'final-verdict.txt': chunks.append(chunk)
                        after = os.fstat(stream.fileno())
                        if size != before.st_size or (before.st_size, before.st_mtime_ns, before.st_ctime_ns) != (after.st_size, after.st_mtime_ns, after.st_ctime_ns):
                            raise ValueError('File changed during inspection')
                        hashes[name] = h.hexdigest()
                        if name == 'final-verdict.txt': receipt_bytes = b''.join(chunks)
                except (OSError, ValueError) as exc:
                    issues.append(f'{name}: {exc}')
        finally:
            os.close(dfd)
    except (OSError, ValueError) as exc:
        issues.append(str(exc))
    if receipt_bytes is not None:
        try:
            r = json.loads(receipt_bytes.decode('utf-8'), object_pairs_hook=_r4_unique_object,
                           parse_constant=lambda x: (_ for _ in ()).throw(ValueError('Invalid JSON constant')))
            template = r4_receipt_template()
            if not isinstance(r, dict) or set(r) != set(template):
                raise ValueError('Receipt schema keys mismatch')
            for key in ('schema','project','gate','repository','commit','lean','mathlib','scope'):
                if r[key] != template[key]: issues.append('Receipt mismatch: '+key)
            if r['machine_verdict'] != 'PASS': issues.append('Machine verdict is not PASS')
            md = r['metadata']
            if not isinstance(md, dict) or set(md) != set(R4_METADATA):
                issues.append('Metadata keys mismatch')
            else:
                for key in R4_METADATA:
                    val = md[key]
                    if key == 'cpu_count':
                        if type(val) is not int or val < 1: issues.append('Invalid cpu_count')
                    elif not isinstance(val, str) or not val.strip(): issues.append('Missing metadata: '+key)
                try:
                    dt = datetime.fromisoformat(md['utc_timestamp'].replace('Z','+00:00'))
                    if dt.utcoffset() != timezone.utc.utcoffset(None): raise ValueError('Not UTC')
                except (ValueError, AttributeError, TypeError): issues.append('Invalid UTC timestamp')
            checks = r['checks']
            if not isinstance(checks, dict) or set(checks) != set(R4_CHECKS) or any(v != 'PASS' for v in checks.values()):
                issues.append('Required check missing or not PASS')
            th = r['theorems']
            if not isinstance(th, dict) or set(th) != set(template['theorems']) or any(not isinstance(v, str) or not v.strip() for v in th.values()):
                issues.append('Missing exact theorem statement fields')
            ax = r['axioms']
            if not isinstance(ax, dict) or set(ax) != set(template['theorems']):
                issues.append('Per-theorem axiom audit missing')
            else:
                for theorem, names in ax.items():
                    if not isinstance(names, list) or any(not isinstance(a, str) for a in names) or len(set(names)) != len(names) or not set(names) <= set(FORMAL_REFERENCE['expected_axioms']):
                        issues.append('Invalid or unapproved axioms: '+theorem)
            if not _is_hash(r['manifest_sha256']): issues.append('Invalid dependency manifest digest')
            if not _is_hash(r['source_inventory_sha256']) or r['source_inventory_sha256'] != hashes.get('source-hashes.txt'):
                issues.append('Source inventory digest mismatch')
            expected = {k: hashes.get(k) for k in R4_FILES[:-1]}
            if not isinstance(r['evidence_sha256'], dict) or r['evidence_sha256'] != expected or any(v is None for v in expected.values()):
                issues.append('Evidence hash inventory mismatch')
        except (ValueError, UnicodeError, TypeError, RecursionError) as exc:
            issues.append('Malformed final-verdict.txt: '+str(exc))
    result.update({'package_consistency': 'FAIL' if issues else 'PASS_UNAUTHENTICATED',
        'issues': issues, 'observed_file_sha256': hashes,
        'external_review_required': True})
    if not issues:
        result['receipt_statement_sha256'] = {name: hashlib.sha256(text.encode('utf-8')).hexdigest() for name,text in r['theorems'].items()}
    return result


# ---------- M0.154: remediation assessment and scoped release ledger ----------
# Source: user-supplied Master Compliance Report, 2026-12-01, and R4 checklist.
# Do not infer the original R1-R3 contracts from the executive summary.
REMEDIATION_REPORT = {
    'title': 'Master Compliance Report — Remediation Gates R1–R4',
    'project': 'JMS-GRH-17000000 / SCI-NETv2 / M0.150',
    'assessed_artifact': 'pasted_content.txt',
    'assessment_period': '2026-12-01',
    'report_status': 'Formal remediation assessment',
    'overall_disposition': 'NOT READY FOR CERTIFIED RELEASE',
    'source_classification': 'USER_SUPPLIED_ASSESSMENT_NOT_INDEPENDENTLY_AUTHENTICATED',
    'current_classification': 'Incomplete reconstructed baseline; selected external Lean artifact independently identified but not fully reproduced in this assessment',
    'executive_determination': (
        'The R1–R4 remediation program has been specified and partially prepared, but the project has not yet met the conditions for a certified computational artifact. '
        'The supplied Python baseline is incomplete and fails syntax compilation because it ends inside hecke23_eta. '
        'It therefore cannot serve as the executable implementation of the proposed registry, numerical routines, or evidence pipeline.',
        'The cited Lean repository, commit, Lean version, and Mathlib revision were located and checked against public source metadata. '
        'The repository’s own documentation limits its formal scope to the Riemann Hypothesis and Generalized Riemann Hypothesis for Dirichlet L-functions. '
        'That is materially narrower than a universal Hecke-GRH claim. A full independent Lean build, theorem replay, and axiom audit remain outstanding for this project assessment.',
        'The project may proceed to a narrow R4 reproduction release only after the reproduction script is executed by an independent operator on a clean host, all logs are preserved, and the exact formal theorem statements are shown to match the claim ledger. '
        'Until then, R1–R4 are not collectively passed.'),
    'report_excerpt_only': True,
    'original_assessed_bytes_available_in_this_build': False,
    'original_failure_reproduced_in_this_build': False,
}

REMEDIATION_FINDINGS = (
    ('RC-001', 'pasted_content.txt', 'Reported truncation inside hecke23_eta and syntax failure', 'USER_REPORTED_NOT_REPRODUCED',
     'Recover exact original bytes, hash, and reproduce failure; retain original separately from repaired source.'),
    ('RC-002', 'Consolidated Python master', 'Reconstructed source is not the originally assessed artifact', 'OPEN',
     'Compare recovered baseline, record each change, run authorized tests, and independently qualify the implementation.'),
    ('RC-003', 'Pinned Lean reference', 'Public metadata identification reported; independent build and replay outstanding', 'OPEN',
     'Reproduce exact pins in a clean authorized environment and preserve R4 evidence.'),
    ('RC-004', 'Claim ledger', 'Ordinary RH and Dirichlet GRH are narrower than universal Hecke GRH', 'SCOPE_BOUNDARY_REQUIRED',
     'Bind exact fully qualified formal statements, hypotheses, axiom audit and independent scope comparison.'),
    ('RC-005', 'R1–R3', 'Original individual acceptance contracts absent from supplied excerpt', 'OPEN',
     'Recover authoritative gate definitions and evidence criteria; do not substitute G1–G3.'),
    ('RC-006', 'Release', 'No independently accepted R1–R4 remediation package', 'BLOCKED',
     'Obtain authenticated external decision for the exact release scope; no local promotion.'),
)


def remediation_plan() -> dict[str, Any]:
    """Report-derived ledger, never a remediation acceptance evaluator."""
    gates = {f'R{i}': {'status': 'NOT_ACCEPTED',
                       'contract': 'NOT_SUPPLIED_IN_ASSESSMENT_EXCERPT',
                       'evidence_verified': False} for i in range(1, 4)}
    gates['R3']['title'] = 'Mathematical specification and theorem correspondence'
    gates['R3']['scope_decision'] = DSM_ID
    gates['R4'] = {'status': 'NOT_ACCEPTED', 'contract': r4_contract(),
                   'evidence_verified': False, 'reproduction_executed_here': False}
    return {'project': PROJECT, 'version': VERSION,
            'mode': MODE, 'assessment': REMEDIATION_REPORT,
            'remediation_gates': gates,
            'findings': [dict(zip(('id','artifact','finding','status','required_action'), row))
                         for row in REMEDIATION_FINDINGS],
            'scope_decision': scope_decision(),
            'assessment_is_not_current_source_test': True,
            'approved_remediation_gates': 0, 'collective_pass': False,
            'overall_disposition': 'NOT_READY_FOR_CERTIFIED_RELEASE',
            'release_authorized': False, 'certified_artifacts': 0}


def remediation_claims() -> dict[str, Any]:
    """Separate the external formal statements from implementation and broader claims."""
    candidates = [dict(id='R4-T'+str(i), declaration=name,
                       exact_statement=None, transitive_axioms=None,
                       status='CANDIDATE_NAME_NOT_REPRODUCED',
                       max_classification_after_independent_acceptance='FORMALLY_VERIFIED')
                  for i, name in enumerate(FORMAL_REFERENCE['theorem_candidates'], 1)]
    return {'project': PROJECT, 'version': VERSION,
            'reference_scope': R4_SCOPE, 'formal_candidates': candidates,
            'scope_decision': scope_decision(), 'accepted_theorems': [],
            'separate_claims': {
                'python_implementation_correctness': 'NOT_ESTABLISHED',
                'universal_hecke_grh': 'NOT_ESTABLISHED',
                'mathematical_community_acceptance': 'NOT_ASSESSED_HERE',
                'registry_integrity': 'NOT_INDEPENDENTLY_VALIDATED'},
            'narrow_r4_reproduction_release': {
                'status': 'BLOCKED',
                'prerequisites': ['External scoped authorization under G0',
                    'Independent clean-host reproduction at exact pins',
                    'All R4 evidence preserved and authenticated',
                    'Exact formal statement and transitive axiom comparison',
                    'Independent scope-limited release decision'],
                'does_not_imply_collective_R1_R4_pass': True,
                'does_not_open_G5_or_any_other_gate_automatically': True},
            'full_certified_release': 'BLOCKED',
            'local_claim_promotion': 'DISABLED'}

REMEDIATION_REGRESSION_PLAN = (
    'Remediation: original pasted_content.txt finding never attributed to newer source without matching artifact hash.',
    'Remediation: missing individual R1-R3 contracts remain unaccepted; never infer from G1-G3.',
    'Remediation: structural source validity or R4 package consistency cannot change certification or authorization.',
    'Remediation: exact reproduced formal statements do not certify Python or general Hecke GRH.',
    'Remediation: distinguish narrow R4 reproduction release from full project release.',
)


# ---------- M0.155: exact contour certificate reference (private, M0 locked) ----------
@dataclass(frozen=True)
class ExactComplex:
    re: Q
    im: Q

    def __post_init__(self):
        object.__setattr__(self, 're', _exact_q(self.re))
        object.__setattr__(self, 'im', _exact_q(self.im))

    def norm_sq(self) -> Q:
        return self.re*self.re + self.im*self.im


@dataclass(frozen=True)
class ComplexBox:
    re: Interval
    im: Interval

    def __post_init__(self):
        if type(self.re) is not Interval or type(self.im) is not Interval:
            raise TypeError('Exact Interval components required')

    def contains(self, point: ExactComplex) -> bool:
        return self.re.lo <= point.re <= self.re.hi and self.im.lo <= point.im <= self.im.hi

    def abs_sq_lower(self) -> Q:
        return self.re.square().lo + self.im.square().lo

    def abs_sq_upper(self) -> Q:
        return self.re.square().hi + self.im.square().hi

    def __add__(self, other: ComplexBox) -> ComplexBox:
        return ComplexBox(self.re+other.re, self.im+other.im)

    def __mul__(self, other: ComplexBox) -> ComplexBox:
        return ComplexBox(self.re*other.re-self.im*other.im,
                          self.re*other.im+self.im*other.re)

    def conjugate(self) -> ComplexBox:
        return ComplexBox(self.re, -self.im)

    def reciprocal(self) -> ComplexBox:
        den = self.re.square()+self.im.square()
        if den.lo <= 0:
            raise ZeroDivisionError('Complex box may contain zero')
        return ComplexBox(self.re/den, (-self.im)/den)


@dataclass(frozen=True)
class ContourSegment:
    start: ExactComplex
    end: ExactComplex
    image: ComplexBox  # must enclose F on the ENTIRE straight segment
    evidence_sha256: str

    def __post_init__(self):
        if type(self.start) is not ExactComplex or type(self.end) is not ExactComplex:
            raise TypeError('Exact endpoints required')
        if type(self.image) is not ComplexBox or not _is_hash(self.evidence_sha256):
            raise ValueError('Exact image box and evidence digest required')
        if self.start == self.end:
            raise ValueError('Degenerate segment')


def _image_polygon_winding(points: tuple[ExactComplex, ...]) -> int:
    """Exact signed crossings of the positive real ray; half-open convention."""
    if len(points) < 3:
        raise ValueError('Closed polygon needs at least three vertices')
    count = 0
    for a, b in zip(points, points[1:]+points[:1]):
        cross = a.re*b.im-a.im*b.re
        dot = a.re*b.re+a.im*b.im
        if a.norm_sq() == 0 or b.norm_sq() == 0 or (cross == 0 and dot <= 0):
            raise ValueError('Image polygon intersects zero')
        if a.im <= 0 < b.im and cross > 0:
            count += 1
        elif b.im <= 0 < a.im and cross < 0:
            count -= 1
    return count


def _contour_rectangle_count(domain: ComplexBox,
                             segments: Sequence[ContourSegment],
                             function_sha256: str) -> dict[str, Any]:
    """Conditional argument-principle checker, not an L-function evaluator.

    Requires F holomorphic on a neighborhood of the closed rectangle and
    independent validation of EVERY segment image enclosure for that exact F.
    Hashes identify supplied evidence, not its truth. No gates are opened.
    """
    if type(domain) is not ComplexBox or not _is_hash(function_sha256):
        raise ValueError('Exact rectangle and function identity required')
    x0,x1,y0,y1 = domain.re.lo,domain.re.hi,domain.im.lo,domain.im.hi
    if x0 >= x1 or y0 >= y1:
        raise ValueError('Nondegenerate rectangle required')
    segs = tuple(segments)
    if len(segs) < 4 or any(type(s) is not ContourSegment for s in segs):
        raise ValueError('At least four typed contour segments required')
    corners = (ExactComplex(x0,y0),ExactComplex(x1,y0),
               ExactComplex(x1,y1),ExactComplex(x0,y1),ExactComplex(x0,y0))
    pos = 0
    for a,b in zip(corners,corners[1:]):
        current = a
        horizontal = a.im == b.im
        while current != b:
            if pos == len(segs):
                raise ValueError('Incomplete rectangle boundary')
            s = segs[pos]
            if s.start != current:
                raise ValueError('Discontinuous or out-of-order boundary')
            e = s.end
            if horizontal:
                ok = e.im == a.im and (current.re < e.re <= b.re if b.re>a.re else b.re <= e.re < current.re)
            else:
                ok = e.re == a.re and (current.im < e.im <= b.im if b.im>a.im else b.im <= e.im < current.im)
            if not ok:
                raise ValueError('Segment not on ordered counterclockwise side')
            current = e
            pos += 1
    if pos != len(segs):
        raise ValueError('Extra boundary segments')
    result = {'predicate': 'UNRESOLVED', 'conditional_zero_count': None,
              'input_evidence_verified': False, 'holomorphy_verified': False,
              'project_certified': False, 'universal_grh_verified': False,
              'authorization': 'DISABLED', 'gate': 'G2',
              'function_sha256': function_sha256,
              'certificate_digest': digest(('JMS-GRH/contour/v1',function_sha256,domain,segs))}
    if any(s.image.abs_sq_lower() <= 0 for s in segs):
        return dict(result, reason='IMAGE_BOX_MAY_CONTAIN_ZERO')
    anchors = []
    for prev, current in zip(segs[-1:]+segs[:-1],segs):
        a,b = prev.image,current.image
        xl,xh = max(a.re.lo,b.re.lo),min(a.re.hi,b.re.hi)
        yl,yh = max(a.im.lo,b.im.lo),min(a.im.hi,b.im.hi)
        if xl > xh or yl > yh:
            return dict(result, reason='ADJACENT_IMAGE_BOXES_DISJOINT')
        anchors.append(ExactComplex((xl+xh)/2,(yl+yh)/2))
    # Each polygon edge and its corresponding true image curve lie in the
    # same convex box avoiding 0, hence are homotopic with shared endpoints.
    winding = _image_polygon_winding(tuple(anchors))
    if winding < 0:
        return dict(result, reason='NEGATIVE_WINDING_INCONSISTENT_WITH_HOLOMORPHY')
    return dict(result, predicate='CONDITIONAL_ZERO_COUNT',
                conditional_zero_count=winding,
                min_boundary_abs_sq_lower=str(min(s.image.abs_sq_lower() for s in segs)),
                reason='REQUIRES_INDEPENDENT_HOLOMORPHY_AND_IMAGE_ENCLOSURE_EVIDENCE')


CONTOUR_REGRESSION_PLAN = (
    'Contour: exact rational boxes, no float or bool endpoints.',
    'Contour: ordered CCW rectangle; reject missing, repeated or reversed sides.',
    'Contour: unresolved when a segment box contains zero or adjacent boxes do not intersect.',
    'Contour: exact ray-crossing count with half-open vertex convention.',
    'Contour: synthetic identity and constant map fixtures; no actual L-function workloads.',
    'Contour: input hashes are not evidence authentication; no count grants certification.',
)


def contour_design() -> dict[str, Any]:
    return {'project': PROJECT, 'version': VERSION, 'gate': 'G2',
            'related_gate': 'G4', 'status': 'PRIVATE_REFERENCE_IMPLEMENTATION',
            'domain': 'Nondegenerate closed exact rational rectangle; CCW sides subdivided',
            'premises': ['Pinned holomorphic function on neighborhood of closed rectangle; poles handled independently',
                         'Rigorous enclosure of full function image on every segment, not just endpoints',
                         'Independent evidence binding to exact function and domain'],
            'algorithm': ['Validate complete ordered rectangular contour',
                          'Reject unresolved image boxes containing zero',
                          'Intersect adjacent boxes to select shared exact rational anchors',
                          'Convex homotopy from true contour image to anchor polygon',
                          'Compute exact oriented ray-crossing winding number',
                          'Conditional zero count with multiplicities by argument principle'],
            'missing': ['Validated rigorous complex L-function/heat backend', 'Qualified adaptive provider and independent evidence review',
                        'Production authentication of regional completeness inputs'],
            'workload_dispatch': 'DISABLED', 'independent_approval': False,
            'certified_artifacts': 0, 'universal_grh_verified': False}


# ---------- M0.156: bounded adaptive contour reference and reconciliation ----------
@dataclass(frozen=True)
class AdaptivePolicy:
    precisions: tuple[int, ...] = (64, 128, 256)
    max_depth: int = 12
    max_calls: int = 4096

    def __post_init__(self):
        if (type(self.precisions) is not tuple or not self.precisions
                or any(type(p) is not int or not 16 <= p <= 4096 for p in self.precisions)
                or tuple(sorted(set(self.precisions))) != self.precisions
                or type(self.max_depth) is not int or not 0 <= self.max_depth <= 32
                or type(self.max_calls) is not int or not 4 <= self.max_calls <= 100000):
            raise ValueError('Invalid bounded adaptive policy')


@dataclass(frozen=True)
class SegmentRequest:
    function_sha256: str
    backend_sha256: str
    start: ExactComplex
    end: ExactComplex
    precision_bits: int

    def __post_init__(self):
        if (not _is_hash(self.function_sha256) or not _is_hash(self.backend_sha256)
                or type(self.start) is not ExactComplex or type(self.end) is not ExactComplex
                or self.start == self.end or type(self.precision_bits) is not int
                or not 16 <= self.precision_bits <= 4096):
            raise ValueError('Invalid segment request')

    def identity(self) -> str:
        return digest(('JMS-GRH/segment-request/v1', self))


@dataclass(frozen=True)
class SegmentReply:
    request_sha256: str
    image: ComplexBox
    evidence_sha256: str

    def __post_init__(self):
        if (not _is_hash(self.request_sha256) or not _is_hash(self.evidence_sha256)
                or type(self.image) is not ComplexBox):
            raise ValueError('Invalid segment reply')


class ContourImageProvider(ABC):
    """Future trusted full-segment enclosure interface; no live provider supplied.

    Reply must cover the complete segment, not merely its endpoints.
    Request binding is structural, not backend authentication.
    """
    @abstractmethod
    def enclose_segment(self, request: SegmentRequest) -> SegmentReply: ...


def _adaptive_rectangle_count(domain: ComplexBox, function_sha256: str,
                              backend_sha256: str, provider: ContourImageProvider,
                              policy: AdaptivePolicy = AdaptivePolicy()) -> dict[str, Any]:
    """Private design reference. Only synthetic fixtures used for M0 software checks.

    No public dispatch. Calls bounded by policy, not a wall-clock timeout; a
    production provider requires external isolation and resource enforcement.
    """
    if (type(domain) is not ComplexBox or not _is_hash(function_sha256)
            or not _is_hash(backend_sha256) or type(policy) is not AdaptivePolicy
            or not isinstance(provider, ContourImageProvider)):
        raise ValueError('Invalid adaptive input')
    x0,x1,y0,y1 = domain.re.lo,domain.re.hi,domain.im.lo,domain.im.hi
    if x0 >= x1 or y0 >= y1:
        raise ValueError('Nondegenerate rectangle required')
    corners = (ExactComplex(x0,y0),ExactComplex(x1,y0),ExactComplex(x1,y1),
               ExactComplex(x0,y1),ExactComplex(x0,y0))
    stack = [(a,b,0) for a,b in reversed(tuple(zip(corners,corners[1:])))]
    accepted = []
    transcript = []
    calls = 0
    def finish(reason, result=None):
        return {'predicate': 'UNRESOLVED' if result is None else result['predicate'],
                'conditional_zero_count': None if result is None else result['conditional_zero_count'],
                'reason': reason, 'calls': calls, 'accepted_segments': len(accepted),
                'segments': tuple(accepted) if result and result['predicate']=='CONDITIONAL_ZERO_COUNT' else (),
                'transcript_sha256': digest(('JMS-GRH/adaptive/v1',function_sha256,backend_sha256,domain,policy,tuple(transcript))),
                'function_sha256': function_sha256, 'backend_sha256': backend_sha256,
                'contour_certificate': result, 'input_evidence_verified': False,
                'holomorphy_verified': False, 'project_certified': False,
                'universal_grh_verified': False, 'authorization': 'DISABLED'}
    while stack:
        a,b,depth = stack.pop()
        resolved = False
        for bits in policy.precisions:
            if calls >= policy.max_calls:
                return finish('CALL_BUDGET_EXHAUSTED')
            req = SegmentRequest(function_sha256, backend_sha256, a,b,bits)
            calls += 1
            try:
                reply = provider.enclose_segment(req)
                if type(reply) is not SegmentReply or reply.request_sha256 != req.identity():
                    transcript.append((req.identity(),'INVALID_REPLY_BINDING'))
                    return finish('INVALID_REPLY_BINDING')
            except Exception:
                transcript.append((req.identity(),'PROVIDER_FAILURE'))
                return finish('PROVIDER_FAILURE')
            transcript.append((req.identity(),reply))
            if reply.image.abs_sq_lower() > 0:
                accepted.append(ContourSegment(a,b,reply.image,
                    digest(('JMS-GRH/segment-binding/v1',req,reply))))
                resolved = True
                break
        if not resolved:
            if depth >= policy.max_depth:
                return finish('SUBDIVISION_DEPTH_EXHAUSTED')
            mid = ExactComplex((a.re+b.re)/2,(a.im+b.im)/2)
            stack.extend(((mid,b,depth+1),(a,mid,depth+1)))
    result = _contour_rectangle_count(domain,accepted,function_sha256)
    return finish(result['reason'],result)


@dataclass(frozen=True)
class RectangleWitness:
    domain: ComplexBox
    segments: tuple[ContourSegment, ...]
    function_sha256: str

    def __post_init__(self):
        if (type(self.domain) is not ComplexBox or type(self.segments) is not tuple
                or not _is_hash(self.function_sha256)):
            raise ValueError('Invalid rectangle witness')

    def count(self) -> dict[str, Any]:
        return _contour_rectangle_count(self.domain,self.segments,self.function_sha256)


def _reconcile_zero_regions(outer: RectangleWitness,
                            inner: tuple[RectangleWitness, ...],
                            symmetry_evidence_sha256: str | None = None) -> dict[str, Any]:
    """Recompute every conditional count; never accept a caller-supplied integer.

    Coordinates are centered z ordinates (real axis is the critical line).
    Reflection evidence must establish F(conj z)=conj F(z) or equivalent
    zero-multiset symmetry. Its digest alone does NOT establish this premise.
    """
    if (type(outer) is not RectangleWitness or type(inner) is not tuple
            or any(type(w) is not RectangleWitness for w in inner)
            or (symmetry_evidence_sha256 is not None and not _is_hash(symmetry_evidence_sha256))):
        raise ValueError('Invalid reconciliation input')
    result = {'predicate':'UNRESOLVED','outer_count':None,'isolated_count':None,
              'conditional_real_simple_count':None,'input_evidence_verified':False,
              'holomorphy_verified':False,'symmetry_verified':False,
              'project_certified':False,'universal_grh_verified':False,'authorization':'DISABLED',
              'certificate_digest':digest(('JMS-GRH/reconcile/v1',outer,inner,symmetry_evidence_sha256))}
    O = outer.domain
    for i,w in enumerate(inner):
        b = w.domain
        if w.function_sha256 != outer.function_sha256:
            return dict(result,reason='FUNCTION_MISMATCH')
        if not (O.re.lo < b.re.lo < b.re.hi < O.re.hi and O.im.lo < b.im.lo < b.im.hi < O.im.hi):
            return dict(result,reason='INNER_NOT_STRICTLY_CONTAINED')
        for prior in inner[:i]:
            a = prior.domain
            if not (a.re.hi < b.re.lo or b.re.hi < a.re.lo or a.im.hi < b.im.lo or b.im.hi < a.im.lo):
                return dict(result,reason='INNER_CLOSED_REGIONS_OVERLAP')
    oc = outer.count()
    if oc['predicate'] != 'CONDITIONAL_ZERO_COUNT':
        return dict(result,reason='OUTER_UNRESOLVED')
    total = oc['conditional_zero_count']
    count = real_simple = 0
    for w in inner:
        ic = w.count()
        if ic['predicate'] != 'CONDITIONAL_ZERO_COUNT':
            return dict(result,outer_count=total,reason='INNER_UNRESOLVED')
        n = ic['conditional_zero_count']
        if n <= 0:
            return dict(result,outer_count=total,reason='EMPTY_ISOLATION_REGION')
        count += n
        if n == 1 and w.domain.im.lo == -w.domain.im.hi and symmetry_evidence_sha256 is not None:
            real_simple += 1
    result.update(outer_count=total,isolated_count=count,conditional_real_simple_count=real_simple)
    if count > total:
        return dict(result,reason='MULTIPLICITY_CONTRADICTION')
    if count < total:
        return dict(result,reason='REGION_INCOMPLETE')
    return dict(result,predicate='CONDITIONAL_REGIONAL_COMPLETENESS',
                conditional_all_real_simple=(real_simple == total),
                reason='REQUIRES_INDEPENDENT_ENCLOSURE_HOLOMORPHY_AND_APPLICABLE_SYMMETRY_REVIEW')


ADAPTIVE_REGRESSION_PLAN = (
    'M156: exact request and reply binding; reject swapped requests and backend errors.',
    'M156: bounded precision escalation and dyadic subdivision; no partial count on exhaustion.',
    'M156: recompute each regional winding; reject overlap, outside boxes and function mismatch.',
    'M156: completeness requires matching counts including multiplicity; symmetry only for unique simple roots.',
    'M156: synthetic polynomial/constant fixtures only; no live Hecke or Lean workloads.',
)


def adaptive_design() -> dict[str, Any]:
    return {'project':PROJECT,'version':VERSION,'gates':['G2','G4','G6'],
            'mode':MODE,'status':'PRIVATE_REFERENCE_IMPLEMENTED',
            'policy':{'precisions':[64,128,256],'max_depth':12,'max_calls':4096},
            'algorithm':['Try precision levels for full segment image','Bisect unresolved segment exactly',
                         'Fail closed on exhausted budget or mismatched reply','Recompute outer and disjoint inner counts',
                         'Reconcile multiplicities; use symmetry only with a unique root'],
            'missing':['Qualified rigorous L-function provider','Authenticated evidence and independent reviewer',
                       'Production resource isolation and durable registry','R4 Lean reproduction'],
            'workload_dispatch':'DISABLED','project_certified':False,'universal_grh_verified':False}


# ---------- M0.157: DSM-HEC-001 proposed release scope boundary ----------
DSM_ID = 'DSM-HEC-001'
DSM_CANDIDATES = tuple((f'R4-T{i}', name) for i, name in enumerate(
    FORMAL_REFERENCE['theorem_candidates'], 1))
DSM_EXCLUSIONS = ('Universal Hecke-GRH', 'Selected conductor-23 Hecke GRH',
    'Dedekind GRH', 'Artin holomorphy or general Artin GRH',
    'Python implementation correctness', 'Mathematical community acceptance',
    'Production registry certification')


def scope_decision() -> dict[str, Any]:
    """Proposed decision; a local record is not executive sign-off."""
    return {
        'decision_id': DSM_ID, 'date': '2026-12-01',
        'source_project': 'JMS-GRH-17000000 / SCI-NETv2 / M0.150',
        'implementation_version': VERSION,
        'decision_status': 'PROPOSED_FOR_EXECUTIVE_SIGN_OFF',
        'decision_owner': 'Executive release authority',
        'related_gates': {'R3': 'Mathematical specification and theorem correspondence',
                          'R4': 'Lean formalization reproduction'},
        'project_status': 'NOT_COMPLIANT_FOR_CERTIFIED_RELEASE',
        'decision_requested': 'Exclude universal Hecke-GRH from the first certified release accepted theorem set; retain it as an explicitly UNPROVED research objective until separately formalized and independently verified.',
        'executive_determination': 'PENDING; no decision supplied or inferred',
        'candidate_declarations': dict(DSM_CANDIDATES),
        'candidate_status': 'NOT_REPRODUCED_NOT_ACCEPTED',
        'accepted_theorems': [],
        'excluded_from_first_release': DSM_EXCLUSIONS,
        'universal_hecke_grh': 'UNPROVED_RESEARCH_OBJECTIVE',
        'non_implication': 'Exclusion is an evidence boundary, not a claim that universal Hecke-GRH is false.',
        'maximum_theorem_classification_after_acceptance': 'FORMALLY_VERIFIED',
        'draft_implementation_requirements': [
            'Independent G0 authorization for reproduction and exact pinned R4 evidence.',
            'Recover complete authoritative R3 contract and authenticate its acceptance.',
            'Independent comparison of fully qualified Lean declarations, exact types, hypotheses, definitions and transitive axioms.',
            'Executive signature binds decision, release source, exact claim set, evidence manifest and release scope; verify using independent trust roots.',
            'Independent release review; satisfy all applicable remediation and governance contracts. No automatic G5 or G6 approval.',
            'Public release language limited to exact accepted formal statements; no implied implementation or universal Hecke proof.'
        ],
        'draft_signoff_fields': {'executive_identity': None, 'decision': None,
            'utc_timestamp': None, 'scope_digest': None, 'evidence_digest': None,
            'signature': None, 'trust_policy': None},
        'source_limitation': 'User memo ends at section 2 heading. Subsequent requirements are proposed implementation controls, not supplied executive determinations.',
        'release_authorized': False, 'local_approval': 'DISABLED',
    }


def release_scope_template() -> dict[str, Any]:
    """Intentionally non-passing candidate request, never a release receipt."""
    return {'schema': 'JMS-GRH/DSM-HEC-001-scope-request/v1',
        'project': PROJECT, 'decision_id': DSM_ID,
        'decision_sha256': digest(scope_decision()),
        'release_source_sha256': source_provenance()['current_source_sha256'],
        'reference': {k: FORMAL_REFERENCE[k] for k in ('repository_commit','lean','mathlib')},
        'r4_verdict_sha256': None, 'claims': [],
        'requested_classification': 'FORMALLY_VERIFIED',
        'purpose': 'REQUEST_INDEPENDENT_SCOPE_REVIEW'}


def _scope_check(request: Any, report: dict[str, Any]) -> dict[str, Any]:
    """Structural evidence binding only. No proof checking or authorization."""
    template = release_scope_template()
    issues = []
    if type(request) is not dict or set(request) != set(template):
        issues.append('Invalid scope request schema')
    else:
        for key in set(template) - {'claims','r4_verdict_sha256'}:
            if request[key] != template[key]: issues.append('Request mismatch: '+key)
        h = request['r4_verdict_sha256']
        if not _is_hash(h) or h != report.get('observed_file_sha256', {}).get('final-verdict.txt'):
            issues.append('R4 verdict digest mismatch')
        claims = request['claims']; seen = set(); candidates = dict(DSM_CANDIDATES)
        observed = report.get('receipt_statement_sha256', {})
        if type(claims) is not list or not 1 <= len(claims) <= len(candidates):
            issues.append('Nonempty bounded claim list required')
        else:
            for claim in claims:
                if type(claim) is not dict or set(claim) != {'id','declaration','statement_sha256'}:
                    issues.append('Invalid claim schema'); continue
                cid, name, h = claim['id'], claim['declaration'], claim['statement_sha256']
                if type(cid) is not str or cid not in candidates or name != candidates.get(cid):
                    issues.append('Declaration not in exact candidate allowlist'); continue
                if cid in seen: issues.append('Duplicate claim: '+cid)
                seen.add(cid)
                if not _is_hash(h) or h != observed.get(name):
                    issues.append('Statement digest mismatch: '+cid)
    if report.get('package_consistency') != 'PASS_UNAUTHENTICATED':
        issues.append('R4 package consistency not established')
    return {'decision_id': DSM_ID, 'scope_request_consistency': 'FAIL' if issues else 'PASS_UNAUTHENTICATED',
            'issues': sorted(issues), 'executive_signoff': 'PENDING',
            'r3_acceptance': 'NOT_ACCEPTED', 'r4_acceptance': 'NOT_ACCEPTED',
            'exact_statement_semantics_verified': False, 'accepted_theorems': [],
            'universal_hecke_grh': 'UNPROVED_RESEARCH_OBJECTIVE',
            'release_authorized': False, 'certified_artifacts': 0,
            'note': 'Matching digests bind receipt text, not its truth or formal meaning. Independent semantic and trust review required.'}


def release_scope_inspect(filename: str, evidence_directory: str) -> dict[str, Any]:
    """Read a bounded, non-executable JSON request and inspect R4 snapshot."""
    import os, stat
    try:
        if not hasattr(os, 'O_NOFOLLOW'):
            raise ValueError('Safe file open unavailable')
        fd = os.open(filename, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
        with os.fdopen(fd, 'rb') as stream:
            before = os.fstat(stream.fileno())
            if not stat.S_ISREG(before.st_mode) or not 0 < before.st_size <= 2**20:
                raise ValueError('Request must be a nonempty bounded regular file')
            raw = stream.read(2**20+1)
            after = os.fstat(stream.fileno())
            if len(raw) != before.st_size or (before.st_size,before.st_mtime_ns,before.st_ctime_ns) != (after.st_size,after.st_mtime_ns,after.st_ctime_ns):
                raise ValueError('Request changed during read')
        request = json.loads(raw.decode('utf-8'), object_pairs_hook=_r4_unique_object,
            parse_constant=lambda _: (_ for _ in ()).throw(ValueError('Invalid JSON constant')))
    except (OSError, ValueError, UnicodeError, RecursionError) as exc:
        result = _scope_check(None, {})
        result['issues'].append('Request read failed: '+str(exc))
        return result
    return _scope_check(request, r4_inspect_package(evidence_directory))


DSM_REGRESSION_PLAN = (
    'DSM: proposed executive decision cannot be locally approved.',
    'DSM: exact candidate allowlist rejects universal Hecke claims and unknown declaration aliases.',
    'DSM: reject changed source, decision, pins, R4 verdict or statement digest.',
    'DSM: reject duplicate claims, empty requests, extra fields and malformed JSON.',
    'DSM: consistent synthetic package never promotes theorem or gate status.',
)


# ---------- M0.158: synthetic transactional registry and Merkle reference ----------
# Not a trust boundary. No public write command, accepted index or signing keys.
REGISTRY158_PLAN = (
    'Synthetic only: atomic candidate/blob/event persistence; no certified count.',
    'Reject stale epoch, stale attempt, reused attempt with different bytes and identity mismatch.',
    'Recompute blob hashes, event chain and candidate/fence projections on audit.',
    'Check Merkle proof index/count/path and bind root to count.',
    'Externally authenticate checkpoint to detect truncation or complete rewrite.',
    'Future production: signed approvals and revocations, independent trust roots, concurrency/load/recovery qualification.',
)


def _merkle_node(left: str, right: str) -> str:
    return digest(('JMS-GRH/merkle-node/v1', left, right))


def _merkle_leaves(hashes: Sequence[str]) -> list[str]:
    if not all(_is_hash(h) for h in hashes):
        raise ValueError('Invalid Merkle input')
    return [digest(('JMS-GRH/merkle-leaf/v1', h)) for h in hashes]


def _merkle_root158(hashes: Sequence[str]) -> str:
    level = _merkle_leaves(hashes)
    while len(level) > 1:
        if len(level) % 2: level.append(level[-1])
        level = [_merkle_node(level[i], level[i+1]) for i in range(0,len(level),2)]
    return digest(('JMS-GRH/merkle-root/v1', len(hashes), level[0] if level else None))


def _merkle_proof158(hashes: Sequence[str], index: int) -> tuple[str,...]:
    if type(index) is not int or not 0 <= index < len(hashes):
        raise ValueError('Invalid leaf index')
    level = _merkle_leaves(hashes); path = []
    while len(level) > 1:
        if len(level) % 2: level.append(level[-1])
        path.append(level[index ^ 1])
        level = [_merkle_node(level[i], level[i+1]) for i in range(0,len(level),2)]
        index //= 2
    return tuple(path)


def _merkle_verify158(leaf: str, index: int, count: int, path: Sequence[str], root: str) -> bool:
    if (type(index) is not int or type(count) is not int or not 0 <= index < count
            or not _is_hash(leaf) or not _is_hash(root) or not all(_is_hash(h) for h in path)):
        return False
    node = _merkle_leaves((leaf,))[0]; width = count; offset = index; pos = 0
    while width > 1:
        if pos >= len(path): return False
        sibling = path[pos]; pos += 1
        if offset % 2 == 0 and offset+1 == width and sibling != node: return False
        node = _merkle_node(sibling,node) if offset % 2 else _merkle_node(node,sibling)
        offset //= 2; width = (width+1)//2
    return pos == len(path) and root == digest(('JMS-GRH/merkle-root/v1', count, node))


class _SyntheticRegistry158:
    """Private SQLite fixture. Only synthetic payloads; never accepts real evidence.

    Connection must be dedicated, with isolation_level=None and no concurrent
    use within a thread. Use a temporary disposable database for fixture tests.
    SQLite permissions and a hash chain are not independent trust verification.
    """
    def __init__(self, conn):
        if conn.isolation_level is not None or conn.in_transaction:
            raise ValueError('Dedicated autocommit connection required')
        self.db = conn
        conn.execute('PRAGMA foreign_keys=ON')
        conn.executescript('''
        CREATE TABLE IF NOT EXISTS fixture_meta(id INTEGER PRIMARY KEY CHECK(id=1), epoch INTEGER NOT NULL CHECK(epoch>=0));
        INSERT OR IGNORE INTO fixture_meta VALUES(1,0);
        CREATE TABLE IF NOT EXISTS fixture_blobs(hash TEXT PRIMARY KEY, body BLOB NOT NULL);
        CREATE TABLE IF NOT EXISTS fixture_candidates(
          attempt_hash TEXT PRIMARY KEY, task_hash TEXT NOT NULL, epoch INTEGER NOT NULL,
          attempt INTEGER NOT NULL, artifact_hash TEXT NOT NULL REFERENCES fixture_blobs(hash),
          UNIQUE(task_hash,epoch,attempt));
        CREATE TABLE IF NOT EXISTS fixture_events(
          seq INTEGER PRIMARY KEY, prev TEXT NOT NULL, hash TEXT UNIQUE NOT NULL, body TEXT NOT NULL);
        ''')

    def _epoch(self):
        return self.db.execute('SELECT epoch FROM fixture_meta WHERE id=1').fetchone()[0]

    def _event(self, body):
        last = self.db.execute('SELECT seq,hash FROM fixture_events ORDER BY seq DESC LIMIT 1').fetchone()
        seq, prev = (last[0]+1,last[1]) if last else (1,'0'*64)
        h = digest(('JMS-GRH/synthetic-event/v1', seq, prev, body))
        self.db.execute('INSERT INTO fixture_events VALUES(?,?,?,?)', (seq,prev,h,json.dumps(body,sort_keys=True,separators=(',',':'))))
        return h

    def advance_epoch(self):
        self.db.execute('BEGIN IMMEDIATE')
        try:
            epoch = self._epoch()+1
            self.db.execute('UPDATE fixture_meta SET epoch=? WHERE id=1',(epoch,))
            self._event({'kind':'EPOCH','epoch':epoch})
            self.db.commit(); return epoch
        except BaseException:
            self.db.rollback(); raise

    def add(self, task: DraftTaskIdentity, attempt: DraftAttemptIdentity, payload: bytes):
        if (type(task) is not DraftTaskIdentity or type(attempt) is not DraftAttemptIdentity
                or attempt.task_hash != task.task_hash or type(payload) is not bytes
                or not payload.startswith(b'SYNTHETIC_FIXTURE:') or len(payload)>2**20):
            raise ValueError('Synthetic fixture and exact identity required')
        h = hashlib.sha256(payload).hexdigest(); aid = attempt.attempt_hash
        self.db.execute('BEGIN IMMEDIATE')
        try:
            if attempt.epoch != self._epoch(): raise ValueError('Stale epoch')
            latest = self.db.execute('SELECT MAX(attempt) FROM fixture_candidates WHERE task_hash=? AND epoch=?',(task.task_hash,attempt.epoch)).fetchone()[0]
            if latest is not None and attempt.attempt < latest: raise ValueError('Stale attempt')
            old = self.db.execute('SELECT attempt_hash,artifact_hash FROM fixture_candidates WHERE task_hash=? AND epoch=? AND attempt=?',(task.task_hash,attempt.epoch,attempt.attempt)).fetchone()
            if old:
                if old != (aid,h): raise ValueError('Conflicting attempt')
                if self.db.execute('SELECT body FROM fixture_blobs WHERE hash=?',(h,)).fetchone() != (payload,):
                    raise ValueError('Blob mismatch')
                self.db.commit(); return 'IDEMPOTENT_SYNTHETIC'
            self.db.execute('INSERT OR IGNORE INTO fixture_blobs VALUES(?,?)',(h,payload))
            if self.db.execute('SELECT body FROM fixture_blobs WHERE hash=?',(h,)).fetchone() != (payload,):
                raise ValueError('Blob mismatch')
            self.db.execute('INSERT INTO fixture_candidates VALUES(?,?,?,?,?)',(aid,task.task_hash,attempt.epoch,attempt.attempt,h))
            self._event({'kind':'CANDIDATE','attempt_hash':aid,'task_hash':task.task_hash,'epoch':attempt.epoch,'attempt':attempt.attempt,'artifact_hash':h})
            self.db.commit(); return 'INSERTED_SYNTHETIC'
        except BaseException:
            self.db.rollback(); raise

    def audit(self, expected_checkpoint=None):
        """Check one consistent snapshot; expected checkpoint must be trusted externally."""
        self.db.execute('BEGIN')
        try:
            prev='0'*64; hashes=[]; epoch=0; candidates=[]; fences={}; issues=[]
            for seq,p,h,raw in self.db.execute('SELECT seq,prev,hash,body FROM fixture_events ORDER BY seq'):
                try:
                    body=json.loads(raw,object_pairs_hook=_r4_unique_object)
                    if seq != len(hashes)+1 or p != prev or h != digest(('JMS-GRH/synthetic-event/v1',seq,p,body)):
                        raise ValueError('Chain mismatch')
                    if body['kind']=='EPOCH' and set(body)=={'kind','epoch'} and type(body['epoch']) is int and body['epoch']==epoch+1:
                        epoch += 1
                    elif body['kind']=='CANDIDATE' and set(body)=={'kind','attempt_hash','task_hash','epoch','attempt','artifact_hash'}:
                        aid,tid,e,a,bh = (body[k] for k in ('attempt_hash','task_hash','epoch','attempt','artifact_hash'))
                        if not all(_is_hash(v) for v in (aid,tid,bh)) or type(e) is not int or e!=epoch or type(a) is not int or a<=fences.get((tid,e),0): raise ValueError('Fence mismatch')
                        fences[(tid,e)]=a; candidates.append((aid,tid,e,a,bh))
                    else: raise ValueError('Event schema mismatch')
                    hashes.append(h); prev=h
                except (ValueError,TypeError,KeyError,RecursionError):
                    issues.append('Invalid event at '+str(seq)); break
            rows=self.db.execute('SELECT attempt_hash,task_hash,epoch,attempt,artifact_hash FROM fixture_candidates').fetchall()
            if sorted(rows)!=sorted(candidates): issues.append('Candidate projection mismatch')
            if self._epoch()!=epoch: issues.append('Epoch projection mismatch')
            blobs=self.db.execute('SELECT hash,body FROM fixture_blobs').fetchall()
            if {h for h,_ in blobs}!={r[4] for r in candidates} or any(type(b) is not bytes or not b.startswith(b'SYNTHETIC_FIXTURE:') or hashlib.sha256(b).hexdigest()!=h for h,b in blobs):
                issues.append('Blob inventory or digest mismatch')
            cp={'count':len(hashes),'head':prev,'root':_merkle_root158(hashes),'epoch':epoch}
            if expected_checkpoint is not None and cp!=expected_checkpoint: issues.append('Checkpoint mismatch')
            return {'structural_status':'FAIL' if issues else 'PASS_UNAUTHENTICATED','issues':issues,'checkpoint':cp,'synthetic_candidates':len(rows),'certified_artifacts':0,'release_authorized':False}
        finally:
            self.db.rollback()


def registry_design158():
    return {'project':PROJECT,'version':VERSION,'mode':MODE,
            'implementation':'PRIVATE_SYNTHETIC_SQLITE_REFERENCE',
            'tests_plan':REGISTRY158_PLAN,'production_storage':'NOT_QUALIFIED',
            'external_checkpoint_authentication':'NOT_IMPLEMENTED',
            'signed_approval_and_revocation':'NOT_IMPLEMENTED',
            'public_mutation':'DISABLED','certified_artifacts':0,
            'release_authorized':False}


def main() -> int:
    parser=argparse.ArgumentParser(description='M0 master: read-only status and design documentation')
    parser.add_argument('--status', action='store_true', help='Print locked release status (default)')
    parser.add_argument('--spec', action='store_true', help='Print mathematical specification')
    parser.add_argument('--gates', action='store_true', help='Print all proposed G0-G7 gate contracts')
    parser.add_argument('--gate', choices=tuple(GATES), help='Print a single proposed gate contract')
    parser.add_argument('--gate-names', action='store_true', help='Print original short gate definitions')
    parser.add_argument('--references', action='store_true', help='Print inherited reference pointers')
    parser.add_argument('--tests-plan', action='store_true', help='Print planned tests, not results')
    parser.add_argument('--audit', action='store_true', help='Read-only structural audit, not mathematical validation')
    parser.add_argument('--provenance', action='store_true', help='Print local source and parent identities')
    parser.add_argument('--obligations', action='store_true', help='Print open proof obligations')
    parser.add_argument('--build-plan', action='store_true', help='Print proposed milestones and registry design')
    parser.add_argument('--heat-design', action='store_true', help='Print M0.152 analytical error specification only')
    parser.add_argument('--r4', action='store_true', help='Print R4 reproduction contract')
    parser.add_argument('--r4-template', action='store_true', help='Print non-passing JSON receipt template')
    parser.add_argument('--r4-inspect', metavar='DIRECTORY', help='Inspect external R4 evidence bytes without acceptance')
    parser.add_argument('--remediation', action='store_true', help='Print R1-R4 assessment and remediation findings')
    parser.add_argument('--claim-ledger', action='store_true', help='Print exact-scope claim and release ledger')
    parser.add_argument('--contour-design', action='store_true', help='Print exact contour certificate design only')
    parser.add_argument('--adaptive-design', action='store_true', help='Print adaptive contour and reconciliation design only')
    parser.add_argument('--scope-decision', action='store_true', help='Print proposed DSM-HEC-001 decision')
    parser.add_argument('--scope-template', action='store_true', help='Print non-passing scope request template')
    parser.add_argument('--scope-inspect', nargs=2, metavar=('REQUEST','EVIDENCE'), help='Inspect scope request and R4 evidence without approval')
    parser.add_argument('--registry-design', action='store_true', help='Print synthetic registry design; no writes')
    parser.add_argument('--run', action='store_true', help='Always refused in this M0 release')
    a=parser.parse_args()
    if a.run:
        parser.exit(2,'REFUSED: independent G0 approval is absent; no workloads enabled.\n')
    if a.r4_inspect is not None:
        result = r4_inspect_package(a.r4_inspect)
        print(json.dumps(result, indent=2))
        return 0 if result['package_consistency'] == 'PASS_UNAUTHENTICATED' else 1
    if a.scope_inspect is not None:
        result = release_scope_inspect(*a.scope_inspect)
        print(json.dumps(result, indent=2))
        return 0 if result['scope_request_consistency'] == 'PASS_UNAUTHENTICATED' else 1
    if a.registry_design: print(json.dumps(registry_design158(), indent=2))
    elif a.scope_decision: print(json.dumps(scope_decision(), indent=2))
    elif a.scope_template: print(json.dumps(release_scope_template(), indent=2))
    elif a.adaptive_design: print(json.dumps(adaptive_design(), indent=2))
    elif a.contour_design: print(json.dumps(contour_design(), indent=2))
    elif a.remediation: print(json.dumps(remediation_plan(), indent=2))
    elif a.claim_ledger: print(json.dumps(remediation_claims(), indent=2))
    elif a.r4: print(json.dumps(r4_contract(), indent=2))
    elif a.r4_template: print(json.dumps(r4_receipt_template(), indent=2))
    elif a.spec: print(MATHEMATICAL_SPEC+M0151_SPEC+M0152_SPEC)
    elif a.gates: print(json.dumps(gate_plan(),indent=2))
    elif a.gate: print(json.dumps(gate_plan(a.gate),indent=2))
    elif a.gate_names: print(json.dumps(GATES,indent=2))
    elif a.references: print(json.dumps({'references':EXTERNAL_REFERENCES,'formal':FORMAL_REFERENCE},indent=2))
    elif a.tests_plan: print('\n'.join(REGRESSION_PLAN + GATE_REGRESSION_PLAN + EXTENSION_REGRESSION_PLAN + M0152_REGRESSION_PLAN + R4_REGRESSION_PLAN + REMEDIATION_REGRESSION_PLAN + CONTOUR_REGRESSION_PLAN + ADAPTIVE_REGRESSION_PLAN + DSM_REGRESSION_PLAN + REGISTRY158_PLAN))
    elif a.audit:
        result=design_audit(); print(json.dumps(result,indent=2))
        return 0 if result['structural_status']=='PASS' else 1
    elif a.heat_design: print(json.dumps(heat_explicit_design(),indent=2))
    elif a.provenance: print(json.dumps(source_provenance(),indent=2))
    elif a.obligations: print(json.dumps(obligation_plan(),indent=2))
    elif a.build_plan: print(json.dumps({'milestones':BUILD_SEQUENCE,'registry':REGISTRY_TRANSACTION_SPEC},indent=2))
    else: print(json.dumps(Master.status(),indent=2))
    return 0

if __name__=='__main__':
    raise SystemExit(main())
