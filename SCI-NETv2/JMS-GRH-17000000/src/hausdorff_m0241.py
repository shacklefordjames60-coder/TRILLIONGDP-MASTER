"""Exact finite Hausdorff moment tests for normalized entire-function prefixes."""
from fractions import Fraction as Q
from math import comb
from spectral_m0168 import exact_q


def moments(coefficients):
    f=tuple(map(exact_q,coefficients))
    if not 2<=len(f)<=129 or f[0]!=1:
        raise ValueError('Require normalized prefix with 1 to 128 moments')
    p=[]
    for m in range(1,len(f)):
        p.append(-m*f[m]-sum((f[j]*p[m-j-1] for j in range(1,m)),Q(0)))
    return tuple(p)


def scan(coefficients,scale):
    """Finite necessary conditions for support in [0,scale]; never a proof."""
    c=exact_q(scale)
    if c<=0: raise ValueError('Positive support ceiling required')
    p=moments(coefficients)
    row=tuple(v/c**i for i,v in enumerate(p))
    checked=0
    witness=None
    for k in range(len(p)):
        for n,v in enumerate(row):
            checked+=1
            if v<0 and witness is None: witness=(n,k,v)
        row=tuple(a-b for a,b in zip(row,row[1:]))
    return dict(moments=p,checked=checked,witness=witness,
                status='NEGATIVE_HAUSDORFF_DIFFERENCE' if witness else 'FINITE_CONDITIONS_PASS',
                actual_xi_evaluated=False,universal_grh_verified=False,
                project_certified=False,authorization='DISABLED')
