"""Exact bounded Jensen/Sturm fixtures; no theorem or release authority."""
from fractions import Fraction as Q
from math import comb, factorial
from spectral_m0168 import exact_q


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def derivative(p):
    return trim([i*p[i] for i in range(1, len(p))])


def remainder(a, b):
    a = trim(a)
    if not b:
        raise ZeroDivisionError('Zero divisor')
    while a and len(a) >= len(b):
        k = len(a)-len(b)
        q = a[-1]/b[-1]
        for j, v in enumerate(b):
            a[j+k] -= q*v
        a = trim(a)
    return a


def gcd_poly(a, b):
    while b:
        a, b = b, remainder(a, b)
    return [v/a[-1] for v in a] if a else []


def variations(seq, negative):
    signs = [(1 if p[-1] > 0 else -1)*(-1 if negative and (len(p)-1)%2 else 1)
             for p in seq]
    return sum(a != b for a, b in zip(signs, signs[1:]))


def distinct_real(p):
    if len(p) <= 1:
        return 0
    seq = [p, derivative(p)]
    while True:
        r = remainder(seq[-2], seq[-1])
        if not r:
            break
        seq.append([-v for v in r])
    return variations(seq, True)-variations(seq, False)


def root_certificate(coefficients):
    """Coefficients in ascending order; repeated roots counted via GCD layers."""
    if not 1 <= len(coefficients) <= 33:
        raise ValueError('Invalid or out-of-budget coefficient count')
    p = trim([exact_q(v) for v in coefficients])
    if not p:
        raise ValueError('Zero polynomial has no finite root count')
    degree = len(p)-1
    layers = []
    while len(p) > 1:
        layers.append(distinct_real(p))
        p = gcd_poly(p, derivative(p))
    real = sum(layers)
    return dict(degree=degree, real_roots=real, nonreal_roots=degree-real,
                distinct_real_roots=layers[0] if layers else 0,
                predicate='EXACT_FINITE_HYPERBOLIC' if real == degree else 'NONREAL_ROOTS',
                premises_verified=False, universal_grh_verified=False, project_certified=False)


def jensen_certificate(b, degree, shift=0):
    if type(degree) is not int or type(shift) is not int:
        raise TypeError('Exact integer indices required')
    if not 1 <= degree <= 32 or not 0 <= shift <= 128 or len(b) <= degree+shift:
        raise ValueError('Invalid or out-of-budget indices')
    c = [Q(comb(degree,j)*factorial(shift+j))*exact_q(b[shift+j]) for j in range(degree+1)]
    if c[-1] == 0:
        raise ValueError('Requested degree not attained')
    return dict(root_certificate(c), coefficients=c, shift=shift)
