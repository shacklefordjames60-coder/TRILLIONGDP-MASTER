"""M0.283–290: exact sufficient bound checks; no certification or GRH claim."""
from fractions import Fraction as Q
from math import factorial, comb
from advance import inputs
from strengthened import q,S
import json
C=Q(99837,100000)

def damping():
    margin=2*(1-Q(1,648)-C)-(1-C*C)*q
    if margin<=0: raise ValueError('invalid damping')
    return margin

def wedge(L,U,a,b,K):
    if any(type(v)!=int or v<=0 for v in (a,b,K)):raise ValueError('indices')
    l,u=L[-1],U[-1]
    if not q<l<=u<1 or C*q*(1+Q(a,b))>1:raise ValueError('scope')
    B=(q/l)**b*((1-C*q)/(1-u))**a
    # log(S/l)<3, log B <= -(1-B).
    if not S/l<sum(Q(3**j,factorial(j)) for j in range(9)):raise ValueError('constant')
    if not B<1 or K*(1-B)<=3*b:raise ValueError('bound insufficient')
    return {'slope':str(Q(a,b)), 'k_min':K,'base_upper':str(Q((B*10**9).__ceil__(),10**9)), 'log_ratio_power_upper':str(Q(((3*b-K*(1-B))*10**6).__ceil__(),10**6))}

def low_constants():
    # R=r^(1/3)>=128; n=k+1<=R/8, A=3R.
    checks={
      'far_phase': Q(1,24)+Q(17,27)<1,
      'phase_denominator':16*Q(9*128**2,9*128**2-16)<17,
      'near_damping':16*C/(9+Q(1,4*128**2))>Q(17,10),
      'near_envelope_monotone':Q(17,10)>Q(1,8),
      'far_lower':16/(16+Q(1,4*128**2))>Q(1,2),
      'far_inside':4*8>9,
      'log32_bound':sum(Q(7,2)**j/factorial(j) for j in range(12))>32,
      'log128_bound':sum(Q(32,5)**j/factorial(j) for j in range(12))>128,
      'log_derivative':Q(1,128)<Q(1,20),
      'logS_bound':S<2,
      'negative_exponent':Q(7,16)+1+Q(1,10)+Q(1,128)<Q(17,10),
    }
    if not all(checks.values()):raise ValueError(checks)
    return checks

def low_limit(m):
    if type(m)!=int or m<21:raise ValueError('scope')
    return 2**(m//3)//8-1

# Exact Gaussian-rational arithmetic for synthetic diagnostic only.
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scale(x,s):return (x[0]*s,x[1]*s)
def conj(x):return (x[0],-x[1])
def inv(x):return scale(conj(x),1/(x[0]**2+x[1]**2))
def power(x,n):
    out=(Q(1),Q(0))
    while n:
        if n&1:out=mul(out,x)
        x=mul(x,x);n//=2
    return out

def synthetic_roots():
    z=(Q(20),Q(1,2)); x=scale(inv(mul(z,z)),16)
    return [(Q(16,25),Q(0)),x,conj(x)]
def difference(roots,k,r):
    v=(Q(0),Q(0))
    for x in roots:v=add(v,mul(power(x,k+1),power((1-x[0],-x[1]),r)))
    if v[1]:raise ValueError('not real')
    return v[0]
def polynomial_checks():
    roots=synthetic_roots(); w=(Q(0),Q(1)); out=[]
    for n in range(13):
        lhs=(Q(0),Q(0));rhs=(Q(0),Q(0))
        for j in range(n+1):lhs=add(lhs,scale(power(w,j),comb(n,j)*difference(roots,j,n-j)))
        for x in roots:rhs=add(rhs,mul(x,power(add((1-x[0],-x[1]),mul(x,w)),n)))
        if lhs!=rhs:raise ValueError('identity')
        out.append(n)
    d=difference(roots,0,1000)
    if d>=0:raise ValueError('negative control')
    return {'identity_degrees':out,'synthetic_negative_k':0,'synthetic_negative_r':1000,'synthetic_negative_approx':float(d),'not_hecke':True}

def run():
    L,U,tail=inputs()
    return {'damping_margin':str(damping()),'new_wedges':[wedge(L,U,a,b,K) for a,b,K in [(17,1,600),(35,2,1200),(179,10,10000),(359,20,100000)]], 'low_index_constant_checks':low_constants(),'low_index_examples':[{'dyadic_exponent':m,'k_max':low_limit(m)} for m in (21,24,30,36,48,60,90,120)],'synthetic':polynomial_checks(),'inherited_all_k_r_max':560,'universal':'OPEN','approved_gates':0,'certified_artifacts':0}
if __name__=='__main__': print(json.dumps(run(),indent=2))
