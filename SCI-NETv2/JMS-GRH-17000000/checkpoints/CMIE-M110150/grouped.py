"""One-sided exact polynomial box enclosure with grouped s coefficients."""
from fractions import Fraction as Q
from math import comb
from functools import lru_cache
from degree_framework import mul,hermite

@lru_cache(None)
def expansion(d):
    # Coefficients of (s^j A^alpha X^l); no repeated expansion per witness.
    zero=(0,)*(d-1); out={}
    for k in range(d+1):
        term={zero:1}
        for i in range(k-1):
            p={zero:1,(2,)+(0,)*(d-2):-1}
            for r in range(1,i+1):
                key=[max(4,r+2)]+[0]*(d-2);key[r]=1;p[tuple(key)]=comb(i,r)
            for _ in range(k-i-1):term=mul(term,p)
        for key,v in term.items():
            for l in range(k+1):
                j=key[0]+l; a=key[1:]; m=(j,a,l)
                out[m]=out.get(m,0)+comb(d,k)*comb(k,l)*(-1)**(k-l)*v
    out={k:v for k,v in out.items() if v}
    assert all(j>=d for j,a,l in out)
    return out

def coefficients(d,x):
    x=Q(x);pows=[x**k for k in range(d+1)];groups={}
    for (j,a,l),v in expansion(d).items():
        g=groups.setdefault(a,{});k=j-d;g[k]=g.get(k,0)+v*pows[l]
    return groups

def box(d,x,s0,caps):
    # Group terms by A-monomial, then bound each s-polynomial using its
    # Bernstein convex hull on [0,s0]. Even-power monomials are nonnegative.
    s0=Q(s0);caps=list(map(Q,caps));lo=hi=Q(0)
    if not 2<=d<=7 or len(caps)!=d-2 or not 0<s0 or any(c<0 for c in caps):raise ValueError("scope")
    groups=coefficients(d,x)
    assert groups[(0,)*(d-2)].get(0,0)==hermite(d,Q(x))
    for a,g in groups.items():
        if not any(g.values()):continue
        m=max(g);v=[g.get(k,0)*s0**k for k in range(m+1)]
        # cheap interval range on [0,1]; Bernstein is reserved for dominant groups
        if m<=12:
            b=[sum(v[k]*Q(comb(i,k),comb(m,k)) for k in range(i+1)) for i in range(m+1)]
            L,H=min(b),max(b)
        else:
            L=v[0]+sum(min(0,t) for t in v[1:]);H=v[0]+sum(max(0,t) for t in v[1:])
        M=Q(1)
        for p,c in zip(a,caps):M*=c**p
        if any(p%2 for p in a):z=max(abs(L),abs(H))*M;lo-=z;hi+=z
        elif any(a):lo+=min(0,L)*M;hi+=max(0,H)*M
        else:lo+=L;hi+=H
    return lo,hi

