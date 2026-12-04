"""Higher-degree root witnesses, using inherited M7672 interval moments."""
from fractions import Fraction as Q
from math import factorial
from certificate import coeffs, verify
import json, sys

def gamma(J):
    if any(not 0<a<=b for a,b in J): raise ValueError('bad moment interval')
    # Common positive normalization J_0 omitted: no effect on roots.
    return [(Q(16**n*factorial(n),factorial(2*n))*a,
             Q(16**n*factorial(n),factorial(2*n))*b) for n,(a,b) in enumerate(J)]

def witness(c):
    import numpy as np
    mid=[(a+b)/2 for a,b in c]; d=len(c)-1
    scale=d*mid[0]/mid[1]
    norm=[float(v*scale**k/mid[0]) for k,v in enumerate(mid)]
    roots=np.roots(norm[::-1]); roots=sorted(roots,key=lambda x:x.real)
    if len(roots)!=d or any(abs(x.imag)>1e-7 or x.real>=0 for x in roots): return None
    points=[Q(float((roots[0].real-1)*float(scale)))]+[Q(float((a.real+b.real)/2*float(scale))) for a,b in zip(roots,roots[1:])]+[Q(0)]
    return list(map(str,points)) if verify(c,points) else None

def run(data,D=8):
    out={}
    for name in ('moments','alternate_moments'):
        J=[tuple(map(Q,x)) for x in data[name]]; g=gamma(J); rows=[]
        for d in range(4,D+1):
            for n in range(len(g)-d):
                p=witness(coeffs(g,d,n)); rows.append({'d':d,'n':n,'points':p})
        out[name]=rows
    return out

if __name__=='__main__':
    print(json.dumps(run(json.load(open(sys.argv[1]))),indent=2))
