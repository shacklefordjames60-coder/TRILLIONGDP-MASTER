"""Exact finite exponential-sum block witnesses; no actual Xi evaluation."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q

ZERO = (Q(0), Q(0))
ONE = (Q(1), Q(0))


def pair(z):
    a, b = z
    return exact_q(a), exact_q(b)


def add(z, w):
    return z[0]+w[0], z[1]+w[1]


def mul(z, w):
    a,b = z
    c,d = w
    return a*c-b*d, a*d+b*c


def norm2(z):
    return z[0]**2+z[1]**2


def block_witness(nodes, weights, index, start):
    """Exact Cauchy-Schwarz lower bound for energy in a finite block."""
    if type(index) is not int or type(start) is not int:
        raise TypeError('Exact integer indices required')
    if not 1 <= len(nodes) == len(weights) <= 16 or not 0 <= index < len(nodes) or not 0 <= start <= 128:
        raise ValueError('Reference budget exceeded')
    q, b = [pair(z) for z in nodes], [pair(z) for z in weights]
    if len(set(q)) != len(q) or ZERO in q or ZERO in b:
        raise ValueError('Require distinct nonzero nodes and nonzero weights')
    p = [ONE]
    for j,z in enumerate(q):
        if j == index:
            continue
        nxt = [ZERO]*(len(p)+1)
        for k,v in enumerate(p):
            nxt[k] = add(nxt[k],mul(v,(-z[0],-z[1])))
            nxt[k+1] = add(nxt[k+1],v)
        p = nxt
    powers = [ONE]*len(q)
    for _ in range(start):
        powers = [mul(v,z) for v,z in zip(powers,q)]
    pv = ZERO
    for v in reversed(p):
        pv = add(mul(pv,q[index]),v)
    target = mul(mul(b[index],powers[index]),pv)
    samples = []
    for _ in p:
        value = ZERO
        for w,v in zip(b,powers):
            value = add(value,mul(w,v))
        samples.append(value)
        powers = [mul(v,z) for v,z in zip(powers,q)]
    lhs = ZERO
    for v,s in zip(p,samples):
        lhs = add(lhs,mul(v,s))
    energy = sum(map(norm2,samples),Q(0))
    lower = norm2(target)/sum(map(norm2,p),Q(0))
    if lhs != target or energy < lower:
        raise ArithmeticError('Exact block identity failed')
    return dict(samples=samples, annihilator=p, energy=energy, lower=lower,
                actual_xi_evaluated=False, universal_grh_verified=False,
                project_certified=False, authorization='DISABLED')
