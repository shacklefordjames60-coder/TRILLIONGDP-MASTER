#!/usr/bin/env python3
"""JMS-GRH-17000000 | M0.153 replacement read-only controller.
Creator / Originator: James Marcelle Shackelford | TrillionGDP.
Reconstruction, not recovery of original source, not a proof or certification.
No network, production workloads, approval, trust-root enrollment or registry writes.
The M0.152 mathematical reference QA is a separate, noncertifying package.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from dataclasses import dataclass, fields
from enum import Enum
from fractions import Fraction
from math import gcd
from types import MappingProxyType
from typing import Any

PROJECT = 'JMS-GRH-17000000'
VERSION = '0.153-reconstructed.1'
TARGET = 17_000_000
MODE = 'M0_READ_ONLY'
DOMAIN = 'JMS-GRH/canonical/v2'
GATES = MappingProxyType(dict(zip((f'G{i}' for i in range(8)), (
    'Schema, normalization, provenance and independent authorization',
    'Dirichlet reference computations', 'Rigorous zero isolation and completeness',
    'Dedekind L-function verification', 'Hecke L-function verification',
    'Lean kernel and theorem correspondence', 'Independent evaluator and adversarial validation',
    'Large-scale registry integrity'))))
REFERENCES = MappingProxyType({
    'repository': 'https://github.com/lsernau/grh-lean',
    'commit': '72fead102f663d5c7a407964a13dc0cf9d977207',
    'lean': 'v4.35.0',
    'mathlib': '56a005855ea17e0b0958f73ec801ae140b0a1679',
    'compact_review': 'https://math.mit.edu/~drew/shortgrh/',
    'original_review': 'https://math.mit.edu/~drew/grh/',
    'lmfdb': 'https://www.lmfdb.org/L/2/23/23.22/c0/0/0',
    'clay': 'https://www.claymath.org/millennium/riemann-hypothesis/',
})
OBLIGATIONS = MappingProxyType({
    'D-001': 'Normalization metadata does not imply proof',
    'D-002': 'Canonical v2 protocol needs independent interoperability review',
    'D-003': 'No deployed registry or artifact-byte acceptance workflow',
    'D-004': 'Durable registry and concurrency controls not installed',
    'D-005': 'Production evaluator, trust roots and independent identity verification absent',
    'D-006': 'Local Lean build and statement audit not performed',
    'D-007': 'Original full master source and repository not recovered',
    'Z-001': 'Rigorous zero enclosures and regional completeness not established',
    'H-001': 'Universal Hecke GRH not established',
    'H-002': 'Universal energy inequality and heat asymptotics unproved',
    'P-001': 'Prime-pair correlation model accuracy unresolved',
})
class EvidenceClass(str, Enum):
    OBSERVED = 'OBSERVED'
    DERIVED = 'DERIVED'
    SIMULATED = 'SIMULATED'
    HYPOTHETICAL = 'HYPOTHETICAL'
class GateClosed(RuntimeError): pass

def exact_int(x, minimum=0):
    if type(x) is not int or x < minimum:
        raise ValueError('Invalid exact integer')
    return x

def text_value(x):
    if type(x) is not str or not x.strip(): raise ValueError('Nonempty string required')
    return x

def hash_value(x):
    if type(x) is not str or len(x) != 64 or any(c not in '0123456789abcdef' for c in x):
        raise ValueError('Invalid SHA-256 digest')
    return x

def tuple_of(x, t):
    if type(x) is not tuple or any(type(v) is not t for v in x):
        raise ValueError('Immutable typed tuple required')
    return x

@dataclass(frozen=True, slots=True)
class NormalizationWitness:
    convention: str
    conductor: int
    gamma_real_shifts: tuple[int, ...]
    gamma_complex_count: int
    primitive: bool
    root_number_description: str
    source_digest: str
    def __post_init__(self):
        text_value(self.convention); exact_int(self.conductor,1)
        tuple_of(self.gamma_real_shifts,int)
        if any(a not in (0,1) for a in self.gamma_real_shifts): raise ValueError('Only finite-order shifts')
        exact_int(self.gamma_complex_count)
        if type(self.primitive) is not bool: raise ValueError('Boolean primitive required')
        text_value(self.root_number_description); hash_value(self.source_digest)

@dataclass(frozen=True, slots=True)
class DirichletFamily:
    modulus: int
    order: int
    exponents: tuple[int,...]
    normalization: NormalizationWitness
    def __post_init__(self):
        exact_int(self.modulus,1); exact_int(self.order,1); tuple_of(self.exponents,int)
        if len(self.exponents)!=self.modulus or type(self.normalization) is not NormalizationWitness: raise ValueError('Invalid shape')
        # Schema only. No conductor or character certification is implied.
        if any(v < -1 or v >= self.order for v in self.exponents): raise ValueError('Invalid exponent')

@dataclass(frozen=True, slots=True)
class DedekindFamily:
    defining_polynomial: tuple[int,...]
    discriminant: int
    r1: int
    r2: int
    normalization: NormalizationWitness
    def __post_init__(self):
        tuple_of(self.defining_polynomial,int); exact_int(self.r1); exact_int(self.r2)
        if type(self.discriminant) is not int or self.discriminant==0: raise ValueError('Invalid discriminant')
        n=self.r1+2*self.r2
        if n<1 or len(self.defining_polynomial)!=n+1 or self.defining_polynomial[-1]!=1: raise ValueError('Invalid field shape')
        if type(self.normalization) is not NormalizationWitness: raise ValueError('Invalid normalization')

@dataclass(frozen=True, slots=True)
class HeckeFamily:
    field: DedekindFamily
    finite_conductor_norm: int
    character_order: int
    character_description: str
    normalization: NormalizationWitness
    def __post_init__(self):
        if type(self.field) is not DedekindFamily or type(self.normalization) is not NormalizationWitness: raise ValueError('Invalid family shape')
        exact_int(self.finite_conductor_norm,1); exact_int(self.character_order,1); text_value(self.character_description)
        n=self.normalization
        if n.conductor!=abs(self.field.discriminant)*self.finite_conductor_norm or len(n.gamma_real_shifts)!=self.field.r1 or n.gamma_complex_count!=self.field.r2: raise ValueError('Inconsistent metadata')

@dataclass(frozen=True, slots=True)
class Manifest:
    family_id: str
    theorem_id: str
    algorithm_id: str
    parameters: tuple[tuple[str,str],...]
    input_hashes: tuple[str,...]
    source_hash: str
    environment_hash: str
    def __post_init__(self):
        for v in (self.family_id,self.theorem_id,self.algorithm_id): text_value(v)
        tuple_of(self.parameters,tuple)
        for pair in self.parameters:
            if len(pair)!=2: raise ValueError('Invalid parameter pair')
            tuple_of(pair,str); text_value(pair[0])
        if self.parameters!=tuple(sorted(self.parameters)) or len({p[0] for p in self.parameters})!=len(self.parameters): raise ValueError('Parameters must be sorted and unique')
        tuple_of(self.input_hashes,str)
        for h in (*self.input_hashes,self.source_hash,self.environment_hash): hash_value(h)

@dataclass(frozen=True, slots=True)
class Evidence:
    manifest_hash: str
    artifact_hash: str
    evidence_class: EvidenceClass
    producer_id: str
    epoch: int
    attempt: int
    claim: str
    def __post_init__(self):
        hash_value(self.manifest_hash); hash_value(self.artifact_hash)
        if type(self.evidence_class) is not EvidenceClass: raise ValueError('Invalid evidence class')
        text_value(self.producer_id); exact_int(self.epoch); exact_int(self.attempt,1); text_value(self.claim)

_RECORDS=(NormalizationWitness,DirichletFamily,DedekindFamily,HeckeFamily,Manifest,Evidence)
def _canonical(x: Any):
    t=type(x)
    if x is None: return ['null']
    if t is bool: return ['bool',x]
    if t is str: return ['string',x]
    if t is int: return ['int',str(x)]
    if t is bytes: return ['bytes',x.hex()]
    if t is Fraction: return ['fraction',str(x.numerator),str(x.denominator)]
    if t is EvidenceClass: return ['evidence-class',x.value]
    if t is tuple: return ['tuple',[_canonical(v) for v in x]]
    if t is list: return ['list',[_canonical(v) for v in x]]
    if t is dict and all(type(k) is str for k in x): return ['dict',[[k,_canonical(x[k])] for k in sorted(x)]]
    if t in _RECORDS: return ['record',t.__name__,[[f.name,_canonical(getattr(x,f.name))] for f in fields(x)]]
    raise TypeError(f'Unsupported canonical type: {t.__name__}')

def canonical_bytes(x: Any)->bytes:
    return json.dumps([DOMAIN,_canonical(x)],ensure_ascii=True,separators=(',',':'),allow_nan=False).encode('ascii')

def digest(x: Any)->str: return hashlib.sha256(canonical_bytes(x)).hexdigest()

class FamilyRegistry:
    """No mutable registry state exists in this release."""
    def register(self,*args,**kwargs): raise GateClosed('Registry disabled; G0 closed')
    def snapshot(self): return ()

class Master:
    @staticmethod
    def status():
        return {'project':PROJECT,'version':VERSION,'mode':MODE,'creator':'James Marcelle Shackelford',
                'organization':'TrillionGDP','gates':{k:'CLOSED' for k in GATES},'certified_artifacts':0,'target':TARGET,
                'certification':'NOT_CERTIFIED','local_lean':'NOT_RUN','production_trust_roots':'NOT_INSTALLED',
                'external_scope':{'RH':'EXTERNAL_CHECKER_ACCEPTANCE_DOCUMENTED','Dirichlet_GRH':'EXTERNAL_CHECKER_ACCEPTANCE_DOCUMENTED',
                                  'general_Dedekind_GRH':'NOT_ESTABLISHED_HERE','general_Hecke_GRH':'NOT_ESTABLISHED_HERE'},
                'institutional_recognition':'CLAY_ACTIVE_AS_CHECKED_2026_12_01',
                'original_source_recovered':False,'obligations':dict(OBLIGATIONS)}
    @staticmethod
    def execute(*args,**kwargs): raise GateClosed('No authorized workload')
    @staticmethod
    def certify(*args,**kwargs): raise GateClosed('No independent production authority')

# Corrected completion of the interrupted reference function. Not a public CLI workload.
# Kept outside the controller's dispatch; Python itself is not a security sandbox.
def _hecke23_eta(N: int)->list[int]:
    exact_int(N,1)
    sigma=[0]*N
    for d in range(1,N):
        for k in range(d,N,d): sigma[k]+=d
    b=[1]
    for n in range(1,N):
        total=sum((sigma[k]+(23*sigma[k//23] if k%23==0 else 0))*b[n-k] for k in range(1,n+1))
        coefficient,remainder=divmod(-total,n)
        if remainder: raise ArithmeticError('Eta recurrence integrality failure')
        b.append(coefficient)
    return b

def main(argv=None):
    p=argparse.ArgumentParser(description='JMS-GRH M0 read-only controller; not a proof')
    p.add_argument('command',nargs='?',default='status',choices=('status','gates','references','obligations'))
    command=p.parse_args(argv).command
    result={'status':Master.status,'gates':lambda: {k:{'description':v,'state':'CLOSED'} for k,v in GATES.items()},
            'references':lambda:dict(REFERENCES),'obligations':lambda:dict(OBLIGATIONS)}[command]()
    print(json.dumps(result,indent=2,sort_keys=True)); return 0

if __name__=='__main__': raise SystemExit(main())
