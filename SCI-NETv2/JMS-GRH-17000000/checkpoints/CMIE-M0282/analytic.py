"""M0.278: exact checks of conditional analytic bounds; no theorem certification."""
from fractions import Fraction as Q
from math import comb
import json
from verify import I,powers
T=18; q=Q(4,81); S=Q(21,20); C=Q(159,10); P=Q(25,16); R=273

def bounds(data,roots):
    p=powers([I(*x) for x in data['moments']],data['rank'])
    h0=p[0]/2
    assert len(roots)==9
    L=[]; U=[]
    for row in roots:
        a,b=Q(row['a']),Q(row['b'])
        if not 4<a<b<18: raise ValueError('root bracket scope')
        L.append(Q((16/b**2*10**6).__floor__(),10**6))
        U.append(Q((16/a**2*10**6).__ceil__(),10**6))
    assert all(q<l<=u<1 for l,u in zip(L,U))
    tail=(h0.hi-sum(L))*Q(1297,1295)
    if not 0<tail<S: raise ValueError('tail bound not justified')
    return L,U,tail,h0

def phase(k,r):
    if min(k,r)<0 or type(k)!=int or type(r)!=int: raise ValueError('indices')
    n=k+1
    if Q(16*r,5544)>P: return False
    if 3*C*r<=n*T*T: return Q(n,T)-C*r/T**3<=P
    return 4*n**3<=27*C*r*P**2

def ratio(k,r,L,U):
    return S*q**k/sum(l**(k+1)*(1-u)**r for l,u in zip(L,U))

def band(L,U,rmax=R,K=42):
    if not all(q<l<=u<1 for l,u in zip(L,U)): raise ValueError('invalid bounds')
    if not ratio(K,rmax,L,U)<1: raise ValueError('tail base')
    rows=[]
    for k in range(K):
        # phase upper decreases with r for the positive side; negative-side bound
        # holds for all r <= rmax, so the phase-valid region is an upper interval.
        if Q(16*rmax,5544)>P:raise ValueError('phase monotonicity scope')
        r0=next((r for r in range(rmax+1) if phase(k,r)),rmax+1)
        v=ratio(k,r0-1,L,U) if r0 else Q(0)
        if v>=1:raise ValueError(f'unresolved k={k},r={r0-1}')
        assert all(phase(k,r) for r in range(r0,rmax+1))
        rows.append({'k':k,'phase_from':r0,'tail_through':r0-1,'max_tail_ratio':str(v),'ratio_approx':float(v)})
    return {'r_max':rmax,'all_k':True,'tail_monotonic_from_k':K,'tail_base_ratio':str(ratio(K,rmax,L,U)),'rows':rows}

def synthetic():
    A=2**280; B=Q(1); y=Q(99,100)
    # u=A +/- i, plus real u=2. t=4sqrt(u) satisfies |Im t|^2<4/A.
    im=y/((Q(2)-A)**2+y*y)+(y-B)/(y-B)**2+(y+B)/(y+B)**2
    assert im<0 and Q(4,A)<Q(1,4)
    # D positive on r<=273 for all k; also r<=k, by geometric domination.
    assert Q(2**(R+2),A)<1 and Q(4,A)<1
    return {'A':str(A),'B':'1','evaluation_y':str(y),'pick_imag':str(im),'pick_imag_approx':float(im),'finite_band_r_max':R,'all_k_in_band_positive':True,'wedge_r_le_k_positive':True,'synthetic_not_hecke':True}

def run():
    data=json.load(open('spectral-input.json')); roots=json.load(open('parent-reconciliation.json'))['refined_brackets']
    L,U,tail,h0=bounds(data,roots)
    # beta/alpha >= 16/(a^2+1/4)*(1-1/1944) >= C/a^2
    assert 16*(1-Q(1,1944))*Q(324,1)/(Q(324)+Q(1,4))>C
    result=band(L,U)
    # exact countercheck at next order: sufficient methods fail, not negative actual difference
    k=41;r=274
    result['next_order_diagnostic']={'k':k,'r':r,'phase_pass':phase(k,r),'tail_ratio_approx':float(ratio(k,r,L,U))}
    return {'h0_interval':h0.enc(),'tail_upper_computed':str(tail),'tail_upper_approx':float(tail),'previous_tail_upper':str(Q(10400,81)),'adopted_tail_upper':str(S),'known_x_lower':list(map(str,L)),'known_x_upper':list(map(str,U)),'band':result,'pick_left_bound':'1223/64','synthetic':synthetic(),'universal':'OPEN','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(),indent=2))
