"""Quadratic-energy Hankel/localizer replay and algebraic kernel coefficients."""
from fractions import Fraction as Q
from math import comb


def kernel(n,u,v):
    if type(n) is not int or n<0: raise ValueError('degree')
    u,v=Q(u),Q(v)
    return sum(comb(n,k)**2*u**k*v**(n-k) for k in range(n+1))


def kernel_series(n,u,v):
    """Coefficients of (1-2(u+v)z+(u-v)^2 z^2)^(-1/2)."""
    if type(n) is not int or n<0: raise ValueError('degree')
    u,v=Q(u),Q(v)
    out=[Q(1)]
    if n: out.append(u+v)
    for k in range(1,n):
        out.append(((2*k+1)*(u+v)*out[k]-k*(u-v)**2*out[k-1])/(k+1))
    return out


def sub(x,y): return x[0]-y[1],x[1]-y[0]


def mul(x,y,s):
    p=[a*b for a in x for b in y]
    return min(p)//s,-(-max(p)//s)


def div(x,y,s):
    if y[0]<=0: raise ValueError('nonpositive pivot')
    pairs=[(a*s,b) for a in x for b in y]
    return min(a//b for a,b in pairs),max(-(-a//b) for a,b in pairs)


def convert(x,old,s): return x[0]*s//old,-(-x[1]*s//old)


def matrix(energy,scale,n,kind,bits=2048):
    if type(n) is not int or n<1 or 2*n>len(energy) or kind not in ('H0','H1','H0-H1'):
        raise ValueError('matrix scope')
    s=1<<bits
    e=[convert(x,scale,s) for x in energy]
    return [[e[i+j] if kind=='H0' else e[i+j+1] if kind=='H1' else sub(e[i+j],e[i+j+1]) for j in range(n)] for i in range(n)],s


def pivots(a,s):
    """Directed interval Schur complements. Abort on first nonpositive lower pivot."""
    a=[row[:] for row in a]; out=[]
    for k in range(len(a)):
        p=a[k][k]
        if p[0]<=0: return out,p
        out.append(p)
        ratios=[div(a[i][k],p,s) for i in range(k+1,len(a))]
        for i in range(k+1,len(a)):
            for j in range(i,len(a)):
                a[i][j]=a[j][i]=sub(a[i][j],mul(ratios[i-k-1],a[j][k],s))
    return out,None


def qualify(energy,scale,n=79,bits=2048):
    rows=[]
    for kind in ('H0','H1','H0-H1'):
        a,s=matrix(energy,scale,n,kind,bits)
        p,bad=pivots(a,s)
        rows.append(dict(kind=kind,requested_rank=n,proved_leading_rank=len(p),next_pivot_status='NOT_TESTED' if bad is None else 'INCONCLUSIVE' if bad[1]>=0 else 'NEGATIVE',smallest_lower_pivot=float(Q(min(x[0] for x in p),s)) if p else None))
    return rows
