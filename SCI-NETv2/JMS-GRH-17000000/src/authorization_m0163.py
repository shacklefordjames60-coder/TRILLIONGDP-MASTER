"""M0.163 design-level eligibility reference; not an authority boundary.
Caller-supplied checks are not authenticated evidence. NOT_CERTIFIED.
"""
from dataclasses import dataclass
from enum import Enum


class Verification(Enum):
    PASS = "PASS"
    FAIL = "FAIL"
    UNKNOWN = "UNKNOWN"
    REVOKED = "REVOKED"


@dataclass(frozen=True)
class EvidenceChecks:
    source_integrity: Verification
    reproducibility: Verification
    mathematical_validation: Verification
    formal_verification: Verification
    independent_signature: Verification
    trusted_timestamp: Verification
    revocation_clearance: Verification
    authority_approval: Verification

    def eligible(self) -> bool:
        return all(value is Verification.PASS for value in vars(self).values())


def certification_decision(evidence: EvidenceChecks, gate_open: bool = False) -> str:
    if gate_open is not True:
        return "GATE_CLOSED"
    if not evidence.eligible():
        return "NOT_CERTIFIED"
    return "ELIGIBLE_FOR_CERTIFICATION"
