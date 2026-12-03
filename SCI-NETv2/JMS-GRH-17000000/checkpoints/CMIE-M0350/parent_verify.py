"""Exact rational checks for M0.291. Not an independent Hecke proof."""
from fractions import Fraction as Q
from math import comb
import json

def add(x,y): return x[0]+y[0],x[1]+y[1]
def mul(x,y): return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def scale(x,c): return x[0]*c,x[1]*c
def conj(x): return x[0],-x[1]
def norm2(x): return x[0]**2+x[1]**2
def inv(x): return scale(conj(x),1/norm2(x))
def power(x,n):
    y=(Q(1),Q(0))
    for _ in range(n): y=mul(y,x)
    return y

def point(n):
    if type(n)!=int or n<1: raise ValueError('positive integer required')
    return Q(n*n-1,n*n+1),Q(2*n,n*n+1)
def ampl(q,n):
    x=inv(q); w=point(n)
    return norm2(add((Q(1),Q(0)),mul(x,add(w,(-1,0)))))
def predicate(q,n): return n*q[1]>q[0]-1

def cutoff(T,n):
    # At a>=T, |b|<=1/2: a²-na-65/4 >=0, monotone in a.
    T=Q(T)
    if T<=0 or type(n)!=int or n<1: raise ValueError('scope')
    return 2*T>=n and T*T-n*T-Q(65,4)>=0

def safe_count(T):
    T=Q(T)
    if T<=0: raise ValueError('height')
    return max(0,(T-Q(65,4)/T).__floor__())
def global_bound():
    q=Q(4,81); alpha=Q(1,18)
    return 1+q*alpha**2/(2*(1-q))
def moment(roots,j):
    y=(Q(0),Q(0))
    for x in roots: y=add(y,power(x,j+1))
    return y

def coeff_direct(roots,w,N):
    out=(Q(0),Q(0))
    for x in roots: out=add(out,mul(x,power(add((Q(1),Q(0)),mul(x,add(w,(-1,0)))),N)))
    return out

def coeff_resolvent(roots,w,N):
    out=(Q(0),Q(0))
    for j in range(N+1):out=add(out,scale(mul(moment(roots,j),power(add(w,(-1,0)),j)),comb(N,j)))
    return out

def run():
    # Algebraic identities checked for exact synthetic nodes, not computed Hecke zeros.
    count=0
    for a in (19,20,30,100,1000):
        for b in (Q(-1,2),Q(-1,100),Q(0),Q(1,100),Q(1,2)):
            q=scale(mul((Q(a),b),(Q(a),b)),Q(1,16))
            for n in (1,17,18,20,100,1000,100000):
                assert (ampl(q,n)>1)==predicate(q,n)
                count+=1
    q=scale(mul((Q(20),Q(1,2)),(Q(20),Q(1,2))),Q(1,16))
    roots=[(Q(16,25),Q(0)),inv(q),inv(conj(q))]
    checks=0
    for n in (1,17,19,20,100):
        for N in range(13):
            assert coeff_direct(roots,point(n),N)==coeff_resolvent(roots,point(n),N)
            checks+=1
    assert safe_count(18)==17 and all(cutoff(18,n) for n in range(1,18)) and not cutoff(18,18)
    assert not predicate(q,19) and predicate(q,20)
    return {'synthetic_amplification_identity_checks':count,'synthetic_resolvent_coefficient_checks':checks,'conditional_height':18,'conditional_bounded_points':17,'height_18_margin_at_n17':str(Q(18**2-17*18)-Q(65,4)), 'synthetic_first_detecting_point':20,'synthetic_amplification_squared_n20':str(ampl(q,20)), 'global_exponential_growth_upper_bound':str(global_bound()),'example_height_requirements':[{'height':t,'points':safe_count(t)} for t in (18,20,32,64,128,1024)],'universal_hecke23':'OPEN','approved_gates':0,'certified_artifacts':0,'fresh_contour':False,'synthetic_not_hecke':True}
if __name__=='__main__': print(json.dumps(run(),indent=2))
