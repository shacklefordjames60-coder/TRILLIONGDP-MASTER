"""Exact conditional bound replay for M0.279–281. No authorization."""
from fractions import Fraction as Q
from pathlib import Path
import json, hashlib
from analytic import bounds, phase, q, S, P
C=Q(99,100); R=541; K=64
ROOT=Path(__file__).resolve().parent

def envelope(k,r):
    if type(k)!=int or type(r)!=int or min(k,r)<0: raise ValueError('indices')
    # maximum of v^k (1-Cv)^r on [0,q]; 0**0 is 1.
    v=min(q,Q(k)/(C*(k+r))) if k+r else q
    return v**k*(1-C*v)**r

def ratio(k,r,L,U):
    return S*envelope(k,r)/sum(l**(k+1)*(1-u)**r for l,u in zip(L,U))

def prove(L,U,R=R,K=K):
    if type(R)!=int or type(K)!=int or R<0 or K<1 or Q(16*R,5544)>P: raise ValueError('phase scope')
    if len(L)!=9 or len(U)!=9 or not all(q<l<=u<1 for l,u in zip(L,U)): raise ValueError('known roots')
    if 2*(1-Q(1,648)-C)<(1-C*C)*q: raise ValueError('envelope invalid')
    base=ratio(K,R,L,U)
    if base>=1: raise ValueError('base failed')
    rows=[]; worst=(Q(0),None,None)
    for k in range(K):
        r0=next((r for r in range(R+1) if phase(k,r)),R+1)
        if not all(phase(k,r) for r in range(r0,R+1)): raise ValueError('phase interval')
        value=ratio(k,r0-1,L,U) if r0 else Q(0)
        if value>=1: raise ValueError(f'bound failed: {k},{r0-1}')
        if value>worst[0]: worst=(value,k,r0-1)
        rows.append({'k':k,'tail_through':r0-1,'phase_from':r0,'ratio_upper_1e12':str(Q((value*10**12).__ceil__(),10**12))})
    return {'conditional_all_k':True,'r_max':R,'tail_monotonic_from_k':K,'boundary_rows':rows,'base_ratio_upper_1e12':str(Q((base*10**12).__ceil__(),10**12)),'worst_boundary':{'k':worst[1],'r':worst[2],'ratio_upper_1e12':str(Q((worst[0]*10**12).__ceil__(),10**12))},'universal':'OPEN','certified_artifacts':0}

def run():
    # Recompute the inherited moment and bracket bounds, not merely trust result JSON.
    manifest={line.split()[1].removeprefix('./'):line.split()[0] for line in (ROOT/'parent-SHA256SUMS.txt').read_text().splitlines()}
    for name in ('analytic.py','verify.py','spectral-input.json','parent-reconciliation.json'):
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=manifest[name]:raise ValueError('parent digest mismatch')
    data=json.loads((ROOT/'spectral-input.json').read_text()); roots=json.loads((ROOT/'parent-reconciliation.json').read_text())['refined_brackets']
    L,U,tail,_=bounds(data,roots)
    result=prove(L,U)
    result['tail_upper']=str(S); result['inherited_tail_bound_approx']=float(tail)
    result['old_failure_case']={'k':41,'r':274,'new_ratio_upper_1e12':str(Q((ratio(41,274,L,U)*10**12).__ceil__(),10**12))}
    return result
if __name__=='__main__':print(json.dumps(run(),indent=2))
