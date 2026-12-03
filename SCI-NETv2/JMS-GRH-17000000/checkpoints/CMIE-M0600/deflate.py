"""Polynomial filtering of synthetic moments; no actual zeros assumed."""
from fractions import Fraction as Q
from inertia import moments,pivots
import json

def multiply(p,q):
    a=[Q(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):a[i+j]+=x*y
    return a

def filter_moments(h,p,n):
    if not p or not any(p) or n<1:raise ValueError('scope')
    c=multiply(p,p)
    if len(h)<n+len(c)-1:raise ValueError('moments missing')
    return [sum(a*h[k+i] for i,a in enumerate(c)) for k in range(n)]

def run():
    rows=[]
    for j in (0,1,3,5,7,9):
        p=[Q(1)]
        for k in range(j):p=multiply(p,[-Q(3,5)*Q(1,2)**k,Q(1)])
        d=pivots(filter_moments(moments(35+2*j),p,35),18)
        ns=[i+1 for i,x in enumerate(d) if x<0]
        rows.append({'removed_real_nodes':j,'negative_pivot_ranks':ns,'first_negative_full_polynomial_dimension':ns[0]+j})
    return {'synthetic_only':True,'rows':rows,'universal':'OPEN','certified_artifacts':0}
if __name__=='__main__':print(json.dumps(run(),indent=2))
