"""Standard-library-only replay of finite interval Jensen certificates."""
from fractions import Fraction as Q
from math import comb
import json
import sys

def coeffs(g,d,n):
    if type(d) is not int or type(n) is not int or d<1 or n<0 or n+d>=len(g):
        raise ValueError('scope')
    return [(comb(d,k)*a,comb(d,k)*b) for k,(a,b) in enumerate(g[n:n+d+1])]

def at(c,x):
    x=Q(x); a=b=Q(0)
    for l,h in reversed(c):
        if l>h: raise ValueError('reversed interval')
        a,b=(a*x+l,b*x+h) if x>=0 else (b*x+l,a*x+h)
    return 1 if a>0 else -1 if b<0 else 0

def verify(c,points):
    d=len(c)-1
    if d<1 or any(a>b for a,b in c) or len(points)!=d+1 or not all(x<y for x,y in zip(points,points[1:])) or points[-1]>0 or c[-1][0]<=0:
        return False
    return all(at(c,x)==(-1)**(d-i) for i,x in enumerate(points))

def replay(data):
    g=[tuple(map(Q,v)) for v in data['gamma']]
    N=data['index_max']; D=data['degree_max']
    if type(N) is not int or type(D) is not int or not 1<=D<=N or len(g)!=N+1 or any(a<=0 or b<a for a,b in g):
        raise ValueError('invalid gamma or scope')
    expected={(d,n) for d in range(1,D+1) for n in range(N-d+1)}
    seen=set(); passed=0
    for row in data['polynomials']:
        d,n=row['degree'],row['shift']; key=(d,n)
        if key not in expected or key in seen: raise ValueError('duplicate or out-of-scope case')
        seen.add(key)
        if row['status']=='PASS':
            if not verify(coeffs(g,d,n),list(map(Q,row['points']))): raise ValueError('invalid certificate')
            passed+=1
        elif row['status']!='INCONCLUSIVE': raise ValueError('invalid status')
    if seen!=expected or passed!=data['pass'] or len(seen)-passed!=data['inconclusive']:
        raise ValueError('coverage mismatch')
    return {'cases':len(seen),'pass':passed,'inconclusive':len(seen)-passed,'scope':'conditional_on_input_intervals'}

if __name__=='__main__': print(json.dumps(replay(json.load(open(sys.argv[1]))),indent=2))
