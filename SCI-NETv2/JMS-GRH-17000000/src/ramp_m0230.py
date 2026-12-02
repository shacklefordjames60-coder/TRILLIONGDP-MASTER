"""Exact coupled ramp functional; not a theta divisibility certificate."""
from fractions import Fraction as Q
from math import gcd
from cm_m0228 import _prime


def _validate(a,p,q,tau,weights):
    if type(a) is not int or not 0 <= a <= 10**9 or not _prime(p):
        raise ValueError('Invalid order or odd prime')
    if type(q) is not int or not 2 <= q <= 512 or gcd(p,q)!=1:
        raise ValueError('Invalid coprime modulus')
    units={i for i in range(q) if gcd(i,q)==1}
    if type(tau) is not int or tau not in units or type(weights) is not dict:
        raise ValueError('Invalid residue or weight mapping')
    if set(weights)!=units or any(type(k) is not int or type(v) is not int or not 0<=v<=10**9 for k,v in weights.items()):
        raise ValueError('Require complete nonnegative integer weights')


def ramp(a,p,q,tau,weights,terms=0):
    """Exact sum and an independent prefix enclosure, including zero weights."""
    _validate(a,p,q,tau,weights)
    if type(terms) is not int or not 0 <= terms <= 128:
        raise ValueError('Invalid prefix budget')
    t=Q(a,p); r=(-p*tau)%q; ratio=Q(1,p*p)
    prefix=Q(0)
    for _ in range(terms):
        prefix+=max(0,t-weights[r]); t*=ratio; r=r*p*p%q
    upper=prefix+t/(1-ratio)
    exact=prefix
    while t>1:
        exact+=max(0,t-weights[r]); t*=ratio; r=r*p*p%q
    first=r; cycle=Q(0); factor=Q(1); period=0
    while True:
        if weights[r]==0:
            cycle+=t*factor
        factor*=ratio; period+=1; r=r*p*p%q
        if r==first: break
    exact+=cycle/(1-factor)
    if not prefix<=exact<=upper:
        raise ArithmeticError('Tail enclosure mismatch')
    return dict(exact=exact,lower=prefix,upper=upper,period=period,
                theta_bound_verified=False,universal_grh_verified=False,
                project_certified=False,authorization='DISABLED')


def balanced_weights(q,budget):
    """Balanced integer allocation on all units, for equal orders only."""
    if type(q) is not int or not 2<=q<=512 or type(budget) is not int or not 0<=budget<=10**9:
        raise ValueError('Invalid allocation budget')
    u=[i for i in range(q) if gcd(i,q)==1]
    k,r=divmod(budget,len(u))
    return {i:k+int(j<r) for j,i in enumerate(u)}
