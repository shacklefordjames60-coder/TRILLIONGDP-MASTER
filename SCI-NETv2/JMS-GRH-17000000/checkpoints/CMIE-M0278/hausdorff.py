"""Finite complete-monotonicity checks for the rescaled inverse-zero sequence."""
from verify import I,powers
import json

def check(j):
    p=powers([I(*x) for x in j['moments']],j['rank']); v=[x*I(1)/2**(k+1) for k,x in enumerate(p)]; rows=[]
    for order in range(len(v)):
        rows.extend({'k':k,'difference_order':order,'interval':x.enc(),'strictly_positive':x.lo>0,'negative':x.hi<0} for k,x in enumerate(v))
        v=[a-b for a,b in zip(v,v[1:])]
    return {'scale':16,'checks':len(rows),'positive':sum(r['strictly_positive'] for r in rows),'negative':sum(r['negative'] for r in rows),'rows':rows,'universal':'OPEN'}
if __name__=='__main__': print(json.dumps(check(json.load(open('spectral-input.json'))),indent=2))
