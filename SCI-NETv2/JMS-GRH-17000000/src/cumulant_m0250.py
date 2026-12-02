"""Exact even cumulants and finite Xi-style positivity obstructions; synthetic only."""
from fractions import Fraction as Q
from math import comb, factorial
from spectral_m0168 import exact_q
from hausdorff_m0241 import moments, scan
from truncated_m0243 import feasibility


def analyze(values):
    """Input even raw moments mu_0,mu_2,...; no assumed representing kernel."""
    mu=tuple(map(exact_q,values))
    if not 2<=len(mu)<=33 or mu[0]!=1 or any(x<0 for x in mu):
        raise ValueError('Require normalized nonnegative even moments through order 2..64')
    if mu[1]<=0:
        raise ValueError('Require positive variance')
    kappa=[Q(0)]
    for n in range(1,len(mu)):
        kappa.append(mu[n]-sum((comb(2*n-1,2*j-1)*kappa[j]*mu[n-j]
                                 for j in range(1,n)),Q(0)))
    f=tuple((-1)**n*x/factorial(2*n) for n,x in enumerate(mu))
    p=tuple((-1)**(n+1)*n*kappa[n]/factorial(2*n) for n in range(1,len(mu)))
    if p!=moments(f):
        raise ArithmeticError('Independent logarithmic derivative replay failed')
    c=p[0]
    r=scan(f,c)
    normalized=tuple(x/c**i for i,x in enumerate(p))
    h=feasibility(normalized)
    return dict(cumulants=tuple(kappa[1:]),spectral_moments=p,scale=c,
                hausdorff_witness=r['witness'],truncated_feasible=h['feasible'],
                polynomial_witness=h['witness'],expectation=h['expectation'],
                actual_xi_evaluated=False,universal_grh_verified=False,
                project_certified=False,authorization='DISABLED')


def tent_power(power,order):
    """Even moments of normalized (1-|x|)^power on [-1,1]."""
    if type(power) is not int or not 1<=power<=64 or type(order) is not int or not 1<=order<=32:
        raise ValueError('Require integer power 1..64 and order 1..32')
    return tuple(Q(factorial(2*n)*factorial(power+1),factorial(2*n+power+1))
                 for n in range(order+1))
