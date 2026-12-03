"""Finite Bernstein measure construction from a rational midpoint sequence.
The midpoint measure is not a representing measure for the full Hecke sequence.
"""
from fractions import Fraction as Q
from math import comb,prod
from verify import I,powers
import json

def construct(data):
    p=powers([I(*x) for x in data['moments']],data['rank']);h=[x/2**(k+1) for k,x in enumerate(p)];n=len(h)-1
    mid=[(x.lo+x.hi)/2 for x in h]; weights=[]; enclosures=[]
    for j in range(n+1):
        r=n-j
        v=sum(((-1)**i*comb(r,i)*h[j+i] for i in range(r+1)),I(0))*comb(n,j)
        w=comb(n,j)*sum((-1)**i*comb(r,i)*mid[j+i] for i in range(r+1))
        if not v.lo>0 or not v.lo<=w<=v.hi:raise ValueError('positive weight not established')
        weights.append(w);enclosures.append(v.enc())
    matches=[]
    for l in range(n+1):
        # factorial moment, not ordinary moment at j/n
        den=prod(range(n-l+1,n+1)); got=sum(w*Q(prod(range(j-l+1,j+1)),den) for j,w in enumerate(weights))
        if got!=mid[l]:raise ValueError('factorial moment mismatch')
        matches.append(True)
    return {'degree':n,'positive_weight_intervals':len(weights),'exact_midpoint_factorial_moment_matches':sum(matches),'weights':[{'node':str(Q(j,n)),'midpoint_weight':str(w),'enclosure':v} for j,(w,v) in enumerate(zip(weights,enclosures))],'scope':'finite Bernstein measure; not a full representing measure','universal':'OPEN','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(construct(json.load(open('spectral-input.json'))),indent=2))
