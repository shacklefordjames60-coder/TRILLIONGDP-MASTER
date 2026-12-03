"""Conditional infinite-index positivity. Exact rational boundary comparisons.
No new zero verification; all analytic input premises inherited from M0.450.
"""
from fractions import Fraction as Q
from pathlib import Path
import json, math
T=32; q=Q(16,T*T); c=Q(4997,5000); P=Q(157,100); S=Q(7,10); R=3200; K=128
GRID=10**10
ROOT=Path(__file__).resolve().parent

def inputs():
    s=json.loads((ROOT/'fresh-spectral.json').read_text()); b=json.loads((ROOT/'refined-brackets.json').read_text())
    if b['height']!=T or len(b['rows'])!=22 or s['scale']!=32: raise ValueError('scope')
    L=[]; U=[]; last=Q(0)
    for i,row in enumerate(b['rows'],1):
        a,d=Q(row['lower']),Q(row['upper'])
        if row['index']!=i or not last<a<d<T: raise ValueError('bracket order')
        signs=[]
        for lo,hi in row['enclosures']:
            lo,hi=Q(lo),Q(hi)
            if lo>hi or lo<=0<=hi: raise ValueError('sign interval')
            signs.append(1 if lo>0 else -1)
        if signs!=row['signs'] or sorted(signs)!=[-1,1]: raise ValueError('sign mismatch')
        L.append(Q((16/d**2*GRID).__floor__(),GRID)); U.append(Q((16/a**2*GRID).__ceil__(),GRID)); last=d
    if not all(q<l<=u<1 for l,u in zip(L,U)): raise ValueError('node scope')
    h=Q(s['scaled_power_sums'][0][1])/2
    tail=(h-sum(L))*Q(4*T*T+1,4*T*T-1)
    if not 0<tail<S: raise ValueError('tail bound')
    return L,U,tail

def phase(k,r):
    n=k+1
    # upper bound for the negative phase component
    if Q(16*r,T*T-16)-n>T*P:return False
    # max_{a>=T} (n/a-15r/a^3), with interior critical point if present
    if 45*r<=n*T*T:return Q(n,T)-Q(15*r,T**3)<=P
    return 4*n**3<=405*r*P**2

def extremum(k,r):return min(q,Q(k)/(c*(k+r))) if k+r else q

def check(k,r,L,U):
    v=extremum(k,r)
    # Floating point only selects a promising known node. All decisions exact.
    j=max(range(len(L)),key=lambda j:(k+1)*math.log(float(L[j]))+r*math.log1p(-float(U[j])))
    # compare integers directly, avoiding expensive Fraction normalizations on giant powers
    a,b=v.numerator,v.denominator; e,f=(1-c*v).as_integer_ratio(); l,d=L[j].as_integer_ratio(); g,h=(1-U[j]).as_integer_ratio()
    num=S.numerator*a**k*e**r*d**(k+1)*h**r
    den=S.denominator*b**k*f**r*l**(k+1)*g**r
    # direct integer comparison for an outward decimal upper bound
    up=(num*10**12+den-1)//den
    if num>=den: raise ValueError(f'bound failed at {k},{r}')
    return {'k':k,'r':r,'known_node':j+1,'ratio_upper_1e12':str(Q(up,10**12))}

def run():
    L,U,tail=inputs()
    if not 2*(1-Q(1,2*T*T)-c)>=(1-c*c)*q:raise ValueError('damping')
    # beta>=15/a² alpha: atan y >= y/(1+y²), sin alpha >= alpha(1-alpha²/6)
    beta_const=16/(1+Q(1,4*T*T))*(1-Q(1,6*T*T))/(1+q*q)
    if beta_const<15:raise ValueError('phase lower bound')
    if Q(16*R,T*T-16)-1>T*P:raise ValueError('negative phase not uniformly controlled')
    rows=[]
    for k in range(K):
        # Under the uniform negative-phase check above, phase(k,r) is monotone in r.
        lo,hi=0,R+1
        while lo<hi:
            mid=(lo+hi)//2
            if phase(k,mid):hi=mid
            else:lo=mid+1
        if lo and phase(k,lo-1):raise ValueError('boundary')
        if lo<=R and not phase(k,lo):raise ValueError('boundary')
        rows.append({'k':k,'phase_from':lo,'tail':check(k,lo-1,L,U) if lo else None})
    base=check(K,R,L,U)
    worst=max([row['tail'] for row in rows if row['tail']]+[base],key=lambda v:Q(v['ratio_upper_1e12']))
    return {'height_inherited':T,'known_nodes':len(L),'r_max':R,'k_min':0,'all_k':True,'tail_upper':str(S),'tail_enclosure_upper_rounded':str(Q((tail*10**10).__ceil__(),10**10)),'damping':str(c),'phase_limit':str(P),'phase_rows':rows,'tail_monotonic_from_k':K,'base':base,'worst':worst,'conditional':True,'universal':'OPEN','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(),indent=2))
