"""Exact formal S-fraction prefix checks; no actual Xi or gate authority."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def inverse(s):
    if not s or not s[0]:
        raise ValueError('Nonzero constant required')
    r = [1/s[0]]
    for k in range(1,len(s)):
        r.append(-sum(s[j]*r[k-j] for j in range(1,k+1))/s[0])
    return r


def reconstruct(mass, alpha, terms):
    """Formal expansion of the terminated fraction; return unsigned moments."""
    if type(terms) is not int:
        raise TypeError('Exact integer term count required')
    if not 1 <= terms <= 65 or len(alpha) > 64:
        raise ValueError('Reference budget exceeded')
    mass = exact_q(mass)
    a = [exact_q(v) for v in alpha]
    f = [Q(1)] + [Q(0)]*(terms-1)
    for v in reversed(a):
        f = inverse([Q(1)]+[v*x for x in f[:-1]])
    return [mass*(-1)**k*x for k,x in enumerate(f)]


def extract(moments):
    """Exact finite prefix only. A zero pivot with nonzero tail is unresolved."""
    if not 1 <= len(moments) <= 65:
        raise ValueError('Reference budget exceeded')
    m = [exact_q(x) for x in moments]
    mass = m[0]
    a = []
    def result(status):
        return dict(predicate=status, mass=mass, coefficients=a,
                    actual_xi_evaluated=False, universal_grh_verified=False,
                    project_certified=False, authorization='DISABLED')
    if mass < 0 or (mass == 0 and any(m)):
        return result('MASS_OBSTRUCTION')
    if mass == 0:
        return result('ZERO_PREFIX')
    f = [(-1)**k*x/mass for k,x in enumerate(m)]
    status = 'POSITIVE_PREFIX'
    while len(f)>1:
        r = inverse(f)
        v = r[1]
        if v == 0:
            status = 'UNRESOLVED_ZERO_PIVOT' if any(r[2:]) else 'TERMINATION_COMPATIBLE_PREFIX'
            break
        a.append(v)
        if v < 0:
            return result('NEGATIVE_COEFFICIENT')
        f = [x/v for x in r[1:]]
    if status != 'UNRESOLVED_ZERO_PIVOT' and reconstruct(mass,a,len(m)) != m:
        raise ArithmeticError('Formal reconstruction mismatch')
    return result(status)
