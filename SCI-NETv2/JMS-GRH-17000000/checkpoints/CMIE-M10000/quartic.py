"""Quartic interval certificates in normalized coordinates; float roots propose only."""
from fractions import Fraction as Q
import json,sys
from bridge import gaps

def mul(x,y):return x[0]*y[0],x[1]*y[1]
def scale(x,m):return x[0]*m,x[1]*m

def coefficients(g,n):
    p,q,r=[(1-b,1-a) for a,b in g[n:n+3]]
    assert all(0<a<=b<1 for a,b in (p,q,r))
    p2=mul(p,p); q2=mul(q,q)
    return [(Q(1),Q(1)),(Q(4),Q(4)),scale(p,6),scale(mul(p2,q),4),mul(mul(mul(p2,p),q2),r)]
def sign(c,x):
    a=b=Q(0)
    for l,h in reversed(c):
        a,b=(b*x+l,a*x+h) if x<0 else (a*x+l,b*x+h)
    return 1 if a>0 else -1 if b<0 else 0

def verify(c,points):
    return len(points)==5 and all(x<y for x,y in zip(points,points[1:])) and points[-1]==0 and c[-1][0]>0 and all(sign(c,x)==(-1)**i for i,x in enumerate(points))
def generate(data):
    import numpy as np
    g=gaps(data); rows=[]
    for n in range(len(g)-2):
        c=coefficients(g,n)
        roots=sorted(np.roots([float((a+b)/2) for a,b in reversed(c)]),key=lambda r:r.real)
        p=None
        if len(roots)==4 and all(abs(z.imag)<1e-8 and z.real<0 for z in roots):
            pts=[Q(float(roots[0].real-1))]+[Q(float((a.real+b.real)/2)) for a,b in zip(roots,roots[1:])]+[Q(0)]
            if verify(c,pts):p=[str(x) for x in pts]
        rows.append(p)
    return rows

def replay(data,rows):
    g=gaps(data)
    if len(rows)!=len(g)-2:raise ValueError('scope mismatch')
    failures=[]
    for n,points in enumerate(rows):
        if points is None or not verify(coefficients(g,n),list(map(Q,points))):failures.append(n)
    return {'cases':len(rows),'pass':len(rows)-len(failures),'failures':failures}
if __name__=='__main__':
    d=json.load(open(sys.argv[1]));rows=generate(d);print(json.dumps({'rows':rows,'replay':replay(d,rows)},separators=(',',':')))
