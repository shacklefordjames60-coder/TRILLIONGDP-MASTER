"""M0.176-180 bounded research helpers. No workload or certification authority."""
from fractions import Fraction as Q
from math import factorial
from JMS_GRH_17000000_MASTER_M0158 import Interval as I
from spectral_m0168 import exact_q
from xi_enclosure_m0173 import limits, normalized_coefficients
from xi_spectral_m0172 import coefficient_moments
from moments_m0171 import psd_hankel


def sharp_tails(k, n, u):
    """Conditional analytic tail bounds for the M0.173 kernel convention."""
    limits(k,n,u)
    if u > 4:
        raise ValueError('Cutoff outside reference budget')
    p = 2*k
    j = n+1
    series = Q(32*factorial(p)*16**(j-1), 2**(3*j*j)) / (1-Q(1,2**(6*j-1)))
    a = 4**u
    rate = 6*a-Q(9,2)
    spatial = Q(32*3**(5*u),2**(3*a)) / (1-Q(16,2**(9*a)))
    spatial *= sum(Q(factorial(p),factorial(p-l))*u**(p-l)/rate**(l+1) for l in range(p+1))
    return series, spatial


def interval_hankel(moments, dimension, shift=0, witness=None):
    if type(dimension) is not int or type(shift) is not int:
        raise TypeError('Exact integer indices required')
    if not 1 <= dimension <= 32 or shift not in (0,1) or len(moments) < shift+2*dimension-1:
        raise ValueError('Invalid indices or insufficient moments')
    p = [v if type(v) is I else I.point(exact_q(v)) for v in moments]
    a = [[p[i+j+shift] for j in range(dimension)] for i in range(dimension)]
    if witness is not None:
        v = [exact_q(x) for x in witness]
        if len(v) != dimension or not any(v):
            raise ValueError('Invalid witness')
        form = sum((a[i][j].scale(v[i]*v[j]) for i in range(dimension) for j in range(dimension)), I.point(0))
        if form.hi < 0:
            return 'CONDITIONAL_OBSTRUCTION'
    if all(v.lo == v.hi for v in p):
        return 'CONDITIONAL_PSD' if psd_hankel([v.lo for v in p],dimension,shift) else 'CONDITIONAL_OBSTRUCTION'
    for k in range(dimension):
        pivot = a[k][k]
        if pivot.hi < 0:
            return 'CONDITIONAL_OBSTRUCTION'
        if pivot.lo <= 0:
            return 'UNRESOLVED'
        for i in range(k+1,dimension):
            for j in range(i,dimension):
                term = a[i][k].square() if i == j else a[i][k]*a[j][k]
                a[i][j] -= term/pivot
                a[j][i] = a[i][j]
    return 'CONDITIONAL_PD'


def synthetic_pipeline(moment_integrals, dimension):
    """Caller-supplied synthetic integrals only; not an Xi evaluator."""
    b = normalized_coefficients(moment_integrals)['coefficients']
    p = coefficient_moments(b)
    h0 = interval_hankel(p,dimension,0)
    h1 = interval_hankel(p,dimension,1)
    return dict(ordinary=h0, shifted=h1, coefficients=b, power_sums=p,
                classification='SYNTHETIC_REFERENCE', premises_verified=False,
                actual_xi_evaluated=False, universal_grh_verified=False,
                project_certified=False, authorization='DISABLED')
