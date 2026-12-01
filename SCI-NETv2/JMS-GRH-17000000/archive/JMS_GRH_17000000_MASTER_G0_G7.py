#!/usr/bin/env python3
"""JMS-GRH-17000000 | SCI-NETv2 | M0.150 consolidated master source; G0-G7 contract expansion.
Creator / Originator: James Marcelle Shackelford
Credentials: Inventor | Systems Architect | Applied Futurist
Organization: TrillionGDP
Attribution is project authorship, NOT independent reviewer or external theorem authorship.

RECONSTRUCTED DESIGN BASELINE, NOT CERTIFIED. Python 3.11+, standard library only.
This is source consolidation, not a certified computational artifact. No source
repository inspection, numerical workload, regression, Lean build, or independent
approval was performed to produce this file. Original M0 files were unavailable.
Default and only supplied release mode: M0_READ_ONLY. There is deliberately no
unlock flag, local approval/signing endpoint, network access, or automatic execution.
Reference mathematics is enclosed in a future adapter; public dispatch is locked.
C++/Rust/Lean are specified interfaces, not falsely represented as Python implementations.
All claimed inequalities require validated input bounds and independent review.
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
VERSION = '0.150-reconstructed.2'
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
    'newman': 'Alexander Dobner, A Proof of Newman\'s Conjecture for the Extended Selberg Class',
    'note': 'Reference pointers inherited from discussion; not fetched or independently checked in this build.',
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
        if x<=0 or terms<1: raise ValueError('Invalid log parameters')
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
        if upper_count<0 or any(k<1 for k in isolated_counts): raise ValueError('Invalid counts')
        # Caller must verify same region, disjoint enclosures and certified multiplicities.
        return sum(isolated_counts)==upper_count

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


def main() -> int:
    parser=argparse.ArgumentParser(description='M0 master: read-only status and design documentation')
    parser.add_argument('--status', action='store_true', help='Print locked release status (default)')
    parser.add_argument('--spec', action='store_true', help='Print mathematical specification')
    parser.add_argument('--gates', action='store_true', help='Print all proposed G0-G7 gate contracts')
    parser.add_argument('--gate', choices=tuple(GATES), help='Print a single proposed gate contract')
    parser.add_argument('--gate-names', action='store_true', help='Print original short gate definitions')
    parser.add_argument('--references', action='store_true', help='Print inherited reference pointers')
    parser.add_argument('--tests-plan', action='store_true', help='Print planned tests, not results')
    parser.add_argument('--run', action='store_true', help='Always refused in this M0 release')
    a=parser.parse_args()
    if a.run:
        parser.exit(2,'REFUSED: independent G0 approval is absent; no workloads enabled.\n')
    if a.spec: print(MATHEMATICAL_SPEC)
    elif a.gates: print(json.dumps(gate_plan(),indent=2))
    elif a.gate: print(json.dumps(gate_plan(a.gate),indent=2))
    elif a.gate_names: print(json.dumps(GATES,indent=2))
    elif a.references: print(json.dumps({'references':EXTERNAL_REFERENCES,'formal':FORMAL_REFERENCE},indent=2))
    elif a.tests_plan: print('\n'.join(REGRESSION_PLAN + GATE_REGRESSION_PLAN))
    else: print(json.dumps(Master.status(),indent=2))
    return 0

if __name__=='__main__':
    raise SystemExit(main())
