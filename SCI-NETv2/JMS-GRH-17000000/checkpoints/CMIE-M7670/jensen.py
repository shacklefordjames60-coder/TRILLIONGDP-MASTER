"""Finite Jensen certificates, exact rational endpoints; numerical proposals never trusted."""
from fractions import Fraction as Q
from math import factorial
from arithmetic import trapezoid, exact_endpoint
import sympy as sp
import json
from certificate import coeffs, verify

def bounds(x): return tuple(Q(exact_endpoint(y)) for y in x._mpi_)
def gamma_intervals(count=32,grid=96):
    _,e,_=trapezoid(count=count,step_denominator=grid,cutoff=6,terms=192)
    return [bounds((-1)**k*factorial(k)*x) for k,x in enumerate(e)]
def witness(c):
    # Root intervals of a rational midpoint polynomial are proposals only.
    x=sp.Symbol('x'); d=len(c)-1
    # Normalize by maximum magnitude; round coefficients to 100-bit dyadics.
    scale=max(abs(a)+abs(b) for a,b in c); S=1<<160
    p=sp.Poly.from_list([int((a+b)*S/(2*scale)) for a,b in reversed(c)],x)
    if p.degree()!=d: return None
    roots=p.intervals(eps=sp.Rational(1,10**12))
    if len(roots)!=d or any(m!=1 for _,m in roots): return None
    pairs=[(Q(a),Q(b)) for (a,b),_ in roots]
    points=[pairs[0][0]-max(1,abs(pairs[0][0]))]+[(a[1]+b[0])/2 for a,b in zip(pairs,pairs[1:])]+[Q(0)]
    return points if verify(c,points) else None

def run(maxdegree=32,count=32):
    g=gamma_intervals(count); rows=[]
    for d in range(1,maxdegree+1):
        for n in range(count-d+1):
            c=coeffs(g,d,n); w=witness(c)
            rows.append({'degree':d,'shift':n,'status':'PASS' if w is not None else 'INCONCLUSIVE','points':list(map(str,w)) if w is not None else []})
    return {'degree_max':maxdegree,'index_max':count,'gamma':[[str(a),str(b)] for a,b in g],'polynomials':rows,'pass':sum(r['status']=='PASS' for r in rows),'inconclusive':sum(r['status']!='PASS' for r in rows),'independent_certification':False}

if __name__=='__main__': print(json.dumps(run(),indent=2))
