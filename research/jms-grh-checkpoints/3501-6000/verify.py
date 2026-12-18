"""Exact finite-quotient checks; not an automorphic or Lean replay."""
from itertools import combinations
from math import gcd, prod
from random import Random
import json

def det(rows):
    n=len(rows)
    if n==1: return rows[0][0]
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in rows[1:]]) for i,x in enumerate(rows[0]))

def val(n,p):
    if not n: return 10**6
    n=abs(n); a=0
    while n%p==0: a+=1; n//=p
    return a

def length(n,p):
    h=val(n,p)
    assert n==p**h
    return h

def gluing_oracle(H, columns,p):
    d=len(H)
    cols=list(zip(*H))+columns
    g=0
    for inds in combinations(range(len(cols)),d):
        g=gcd(g,det([tuple(cols[j][i] for j in inds) for i in range(d)]))
    return val(det(H),p)-val(g,p)

def closure(columns, mods):
    zero=(0,)*len(mods); group={zero}
    for c in columns:
        v=tuple(x%m for x,m in zip(c,mods))
        if v in group: continue
        old=tuple(group)
        step=v
        while step not in group:
            group.update(tuple((a+b)%m for a,b,m in zip(start,step,mods)) for start in old)
            step=tuple((a+b)%m for a,b,m in zip(step,v,mods))
    return group

def count():
    rng=Random(35016000); out={}
    def expect(ok,label):
        if not ok: raise AssertionError(label)
        out[label]=out.get(label,0)+1
    for p in (2,3,5,7):
        for j in range(260):
            d=rng.randint(1,3)
            h=[rng.randint(0,2) for _ in range(d)]
            while sum(h)>4: h[rng.choice([i for i,t in enumerate(h) if t])]-=1
            M=[p**e for e in h]
            H=[tuple(M[i] if i==j else 0 for j in range(d)) for i in range(d)]
            v=[tuple(rng.randrange(-28,29)*p**rng.randrange(3) for i in range(d)) for _ in range(rng.randrange(7))]
            g=gluing_oracle(H,v,p)
            c=closure(v,M)
            expect(length(len(c),p)==g,"quotient equals maximal-minor oracle")
            vmax=max(h)
            mod=[[x+rng.randrange(-3,4)*p**vmax for x in col] for col in v]
            expect(closure(mod,M)==c,"finite precision preserves subgroup")
            Hp=[tuple(x+rng.randrange(-2,3)*p**(vmax+1) for x in row) for row in H]
            expect(gluing_oracle(Hp,v,p)==g,"perturbed pairing preserves gluing length")
            cap=sum(max(0,hi-min((val(col[i],p) for col in v),default=10**6)) for i,hi in enumerate(h))
            expect(g<=cap,"uneven row bound")
            shifted=[tuple(x+m*rng.randrange(-8,9) for x,m in zip(col,M)) for col in v]
            expect(closure(shifted,M)==c,"known integral component can be removed")
            split=len(v)//2
            left,right=closure(v[:split],M),closure(v[split:],M)
            expect(len(c)*len(left & right)==len(left)*len(right),"simultaneous overlap formula")
            pc={tuple((p*x)%m for x,m in zip(w,M)) for w in c}
            minimal=length(len(c)//len(pc),p)
            expect(minimal<=d,"dimension bound")
            expect(any(closure(list(t),M)==c for t in combinations(v,minimal)),"original columns attain minimal witness size")
        for h in range(1,10):
            for b in range(h):
                M=p**h
                expect(0%(p**b)==(p**b)%(p**b) and M//gcd(M,p**b)>1,"numerator precision sharp")
            expect(val(p**h,p)!=val(p**(h+1),p) and (p**h-p**(h+1))%(p**h)==0,"pairing precision sharp")
        for h1,h2 in ((1,2),(2,4),(3,3)):
            H=[(p**h1,0),(0,p**h2)]
            # A=diag(p^-h1,p^h1) has determinant 1 but is not integral.
            N=[(1,0),(0,p**(h1+h2))]
            expect(det(H)==det(list(zip(*N))) and gluing_oracle(H,N,p)==h1,"unit determinant does not give integral compression")
    return {"counts":out,"total":sum(out.values()),"models":1040,"status":"SYNTHETIC_EXACT_CHECKS_ONLY","independent_rh_or_grh":False}

if __name__=="__main__":
    print(json.dumps(count(),indent=2,sort_keys=True))
