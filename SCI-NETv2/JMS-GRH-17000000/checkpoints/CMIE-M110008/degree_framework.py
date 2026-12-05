"""Exact sparse polynomial sign bounds for fixed-degree Jensen polynomials."""
from fractions import Fraction as Q
from math import comb, factorial
from functools import lru_cache

def mul(a,b):
    out={}
    for k,x in a.items():
        for l,y in b.items():
            m=tuple(i+j for i,j in zip(k,l));out[m]=out.get(m,0)+x*y
    return {k:v for k,v in out.items() if v}

def hermite(d,x):
    return sum(Q((-1)**j*factorial(d),2**j*factorial(j)*factorial(d-2*j))*x**(d-2*j) for j in range(d//2+1))

@lru_cache(None)
def polynomial(d,x,tight=True):
    if d<2:raise ValueError('degree >= 2 required')
    # Variables (s,A1,...,A_(d-2)); p_i=1-s^2+sum C(i,r) A_r s^max(4,r+2).
    zero=(0,)*(d-1); power=lambda j:(j,)+(0,)*(d-2)
    z={zero:-1,power(1):x}; zp={zero:1}; out={}
    for k in range(d+1):
        term=zp
        for i in range(k-1):
            p={zero:1,power(2):-1}
            for r in range(1,i+1):
                key=list(power(max(4,r+2) if tight else r+2));key[r]=1;p[tuple(key)]=comb(i,r)
            for _ in range(k-i-1):term=mul(term,p)
        for m,v in term.items():out[m]=out.get(m,0)+comb(d,k)*v
        zp=mul(zp,z)
    return {k:v for k,v in out.items() if v}

def sign_bound(d,x,s0,bounds,tight=True):
    x,s0=Q(x),Q(s0);bounds=tuple(map(Q,bounds));P=polynomial(d,x,tight)
    if len(bounds)!=d-2 or not 0<s0 or any(b<0 for b in bounds):raise ValueError('parameter scope')
    key=(d,)+(0,)*(d-2); h=hermite(d,x)
    if any(k[0]<d for k in P) or P.get(key,0)!=h:raise ValueError('unexpected leading term')
    error=Q(0)
    for k,v in P.items():
        if k==key:continue
        term=abs(v)*s0**(k[0]-d)
        for a,b in zip(k[1:],bounds):term*=b**a
        error+=term
    return h,error

def certificate(d,points,s0,bounds,tight=True):
    points=list(map(Q,points));s0=Q(s0)
    if len(points)!=d+1 or any(x>=y for x,y in zip(points,points[1:])) or points[-1]*s0>=1:raise ValueError('witness scope')
    rows=[]
    for i,x in enumerate(points):
        h,e=sign_bound(d,x,s0,bounds,tight)
        rows.append({'x':str(x),'hermite':str(h),'error':str(e),'error_approx':float(e),'pass':((-1)**(d-i))*h>e})
    return rows
