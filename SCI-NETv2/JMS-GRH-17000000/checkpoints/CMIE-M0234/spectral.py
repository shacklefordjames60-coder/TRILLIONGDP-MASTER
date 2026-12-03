"""M0.233 finite Jensen tests. No universal proof claim."""
from backend import I, weight, tail, Q
from math import comb
import json

def moments(n=2048,K=8):
    if n<1 or n>8192 or K<0 or K>12: raise ValueError('invalid bounds')
    h=I(Q(4,n)); totals=[I(0) for _ in range(K+1)]
    for j in range(n):
        u=I((h*j).lo,(h*(j+1)).hi); w=weight(u)
        for k in range(K+1): totals[k]=totals[k]+h*w*u**k
    return [m+I(0,tail(k).hi) for k,m in enumerate(totals)]

def poly(degree,m):
    return [I(0) if k%2 else (-1)**(k//2)*comb(degree,k)*m[k] for k in range(degree+1)]

def evaluate(a,x):
    v=I(0)
    for c in reversed(a): v=v*I(x)+c
    return v

def check(degree,m):
    # Approximate polynomial roots only propose rational sample points.
    import numpy as np
    a=poly(degree,m); roots=np.polynomial.polynomial.polyroots([c.mid() for c in a]); pos=sorted(float(r.real) for r in roots if abs(r.imag)<1e-8 and r.real>0)
    points=[Q(0)]
    if len(pos)==degree//2:
        points.extend(Q(str((a+b)/2)).limit_denominator(1000000) for a,b in zip(pos,pos[1:]))
        points.append(Q(str(pos[-1]*1.5+1)).limit_denominator(1000000))
    signs=[]
    for x in points:
        v=evaluate(a,x); signs.append({'x':str(x),'interval':[v.lo,v.hi],'sign':1 if v.lo>0 else -1 if v.hi<0 else 0})
    passed=(len(signs)==degree//2+1 and all(s['sign'] for s in signs) and all(a['sign']==-b['sign'] for a,b in zip(signs,signs[1:])) and a[-1].lo*a[-1].hi>0)
    return {'degree':degree,'positive_root_brackets':[[a['x'],b['x']] for a,b in zip(signs,signs[1:])] if passed else [],'signs':signs,'conditional_all_roots_real_simple':passed}

if __name__=='__main__':
    m=moments(); print(json.dumps({'method':'interval rectangle integration + explicit tail bound','subintervals':2048,'moments':[[a.lo,a.hi] for a in m],'jensen':[check(n,m) for n in (2,4,6,8)],'universal':'OPEN','certified_artifacts':0},indent=2))
