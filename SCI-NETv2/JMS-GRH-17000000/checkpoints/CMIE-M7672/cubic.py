"""Finite cubic Jensen certificates from eta-product moment intervals."""
from fractions import Fraction as Q
from mpmath import iv
from arithmetic import eta_real, exact_endpoint
import json
import sys


def moments(N=258, grid=192, U=8, terms=96):
    iv.dps=90
    c=2*iv.pi/iv.sqrt(23); delta=iv.mpf(1)/2
    h=iv.mpf(1)/grid; b=c*iv.cos(delta); y=iv.exp(U)
    q0=iv.exp(-b)
    C=iv.exp(q0/(1-q0)+q0**23/(1-q0**23))
    sums=[iv.mpf(0) for _ in range(N+1)]
    for j in range(U*grid+1):
        u=j*h; q=iv.exp(-c*iv.exp(u))
        w=2*h*iv.exp(u/2)*eta_real(q,terms)
        if not j: w/=2
        v=iv.mpf(1); u2=u*u
        for k in range(N+1):
            sums[k]+=w*v; v*=u2
    for k in range(N+1):
        m=2*k; Z=iv.mpf(U)+delta
        rate=b*y-iv.mpf(m)/Z-delta
        realrate=c*y-iv.mpf(m)/U-delta
        assert rate.a>0 and realrate.a>0
        B=2*C*iv.exp(iv.mpf(U)/2)*Z**m*(U+iv.exp(-b*y)/rate)
        disc=2*B/(iv.exp(2*iv.pi*delta/h)-1)
        tail=2*iv.exp(iv.mpf(U)/2-c*y)*iv.mpf(U)**m/realrate
        sums[k]+=iv.mpf([-disc.b,(disc+tail).b])
    return [tuple(Q(exact_endpoint(z)) for z in v._mpi_) for v in sums]


def gaps(J):
    if any(a<=0 or b<a for a,b in J): raise ValueError('invalid moment interval')
    out=[]
    for n,((a,A),(b,B),(c,C)) in enumerate(zip(J,J[1:],J[2:])):
        f=Q(2*n+1,2*n+3)
        out.append((1-f*A*C/b**2,1-f*a*c/B**2))
    return out


def margin(x,y):
    a,A=x; b,B=y
    if not (0<a<=A<1 and 0<b<=B<1): return None
    # a+b-a*b increases in each variable on [0,1].
    return 4*a*b-(A+B-A*B)**2


def replay(J):
    g=gaps(J); result=[]
    for n,(x,y) in enumerate(zip(g,g[1:])):
        m=margin(x,y)
        result.append({'shift':n,'pass':m is not None and m>0,
                       'lower':str(m) if m is not None else None})
    return result


def run(N=258):
    J=moments(N); K=moments(N,224)
    rows=replay(J)
    return {'max_moment':N,'primary_grid':192,'alternate_grid':224,
            'moments':[[str(a),str(b)] for a,b in J],
            'alternate_moments':[[str(a),str(b)] for a,b in K],
            'overlap':sum(max(a,c)<=min(b,d) for (a,b),(c,d) in zip(J,K)),
            'rows':rows,'pass':sum(r['pass'] for r in rows),
            'alternate_pass':sum(r['pass'] for r in replay(K))}

if __name__=='__main__':
    print(json.dumps(run(int(sys.argv[1]) if len(sys.argv)>1 else 258),indent=2))
