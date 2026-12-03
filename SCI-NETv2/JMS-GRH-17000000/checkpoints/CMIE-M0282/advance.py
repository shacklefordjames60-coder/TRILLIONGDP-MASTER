"""M0.282: exact conditional positivity boundaries. No certification."""
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
import json
from analytic import bounds,q,S,P,C as PHASE_C
from strengthened import ratio,C,envelope
ROOT=Path(__file__).resolve().parent

def inputs():
    manifest={line.split()[1].removeprefix('./'):line.split()[0] for line in (ROOT/'parent-SHA256SUMS.txt').read_text().splitlines()}
    for name in ('analytic.py','verify.py','spectral-input.json','parent-reconciliation.json'):
        if sha256((ROOT/name).read_bytes()).hexdigest()!=manifest[name]:raise ValueError('parent digest mismatch')
    L,U,tail,_=bounds(json.loads((ROOT/'spectral-input.json').read_text()),json.loads((ROOT/'parent-reconciliation.json').read_text())['refined_brackets'])
    return L,U,tail

def indices(k,r):
    if type(k)!=int or type(r)!=int or min(k,r)<0:raise ValueError('indices')

def phase(k,r):
    indices(k,r);n=k+1
    # Negative phase bound: max(0, (16r/308-n)/18).
    if Q(16*r,308)-n>18*P:return False
    # Positive phase maximum inherited from M0.278.
    if 3*PHASE_C*r<=n*18**2:return Q(n,18)-PHASE_C*r/18**3<=P
    return 4*n**3<=27*PHASE_C*r*P**2

def upper_display(v):return str(Q((v*10**12).__ceil__(),10**12))

def band(L,U,R=560,K=64):
    indices(K,R)
    if K<1 or Q(16*R,308)-1>18*P:raise ValueError('uniform negative phase scope')
    if len(L)!=9 or len(U)!=9 or not all(q<l<=u<1 for l,u in zip(L,U)):raise ValueError('root scope')
    if 2*(1-Q(1,648)-C)<(1-C*C)*q:raise ValueError('damping premise')
    base=ratio(K,R,L,U)
    if base>=1:raise ValueError('base')
    rows=[];worst=Q(0)
    for k in range(K):
        r0=next((r for r in range(R+1) if phase(k,r)),R+1)
        if not all(phase(k,r) for r in range(r0,R+1)):raise ValueError('phase interval')
        val=ratio(k,r0-1,L,U) if r0 else Q(0)
        if val>=1:raise ValueError('boundary fails')
        worst=max(worst,val)
        rows.append({'k':k,'tail_through':r0-1,'phase_from':r0,'ratio_upper':upper_display(val)})
    return {'r_max':R,'all_k':True,'base_ratio_upper':upper_display(base),'worst_ratio_upper':upper_display(worst),'rows':rows}

def wedge(L,U,d,K,j):
    indices(d,K)
    if K<1 or not 0<=j<len(L) or not q<L[j]<=U[j]<1:raise ValueError('wedge scope')
    if C*q*(1+d)>1:raise ValueError('endpoint maximum not guaranteed')
    l,u=L[j],U[j]
    b=q/l*((1-C*q)/(1-u))**d
    if b>=1 or S/l*b**K>=1:raise ValueError('wedge fails')
    return {'slope':d,'k_min':K,'root_index':j+1,'geometric_base_upper':upper_display(b),'boundary_ratio_upper':upper_display(S/l*b**K)}

def low_index_limit(m):
    """Conditional on existence of a zero in [sqrt(r),2sqrt(r)]. For 2^m <=r<2^(m+1)."""
    if type(m)!=int or m<21:raise ValueError('dyadic scope')
    # n=k+1 <= r^(1/3)/(2 log r), using log r < m+1.
    return (2**(m//3))//(2*(m+1))-1

def run():
    L,U,tail=inputs()
    # For r>=2^21, near-tail exponent >= (97/100)r^(1/3).
    assert 16*C/(16+Q(1,4))>=Q(97,100)
    # log ratio <34 - 0.47*r^(1/3)<0; log(2S)<2.
    assert Q(47,100)*128>34
    ws=[wedge(L,U,d,K,j) for d,K,j in [(6,5,2),(8,9,4),(10,16,5),(12,32,6),(14,91,6),(15,166,7),(16,417,7)]]
    return {'band':band(L,U),'wedges':ws,'low_index_examples':[{'dyadic_exponent':m,'k_max':low_index_limit(m)} for m in (21,24,30,36,48,60)],'zero_existence_threshold':'Y0=128 conditional on Bellotti–Wong Theorem 1.4 and field correspondence; automatically satisfied for r>=2^21','universal':'OPEN','approved_gates':0,'certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(),indent=2))
