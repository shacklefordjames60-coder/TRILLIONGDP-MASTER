"""Exact affine projection and overlap bounds; no proof or release authority."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def affine_fit(values, start=0):
    """L2 affine fit of real values on consecutive unit cells."""
    f = tuple(map(exact_q, values))
    x = exact_q(start)
    n = len(f)
    if not 1 <= n <= 512 or x < 0:
        raise ValueError('Invalid reference interval')
    center = x+Q(n,2)
    m0 = sum(f,Q(0))
    m1 = sum((v*(Q(2*i+1-n,2)) for i,v in enumerate(f)),Q(0))
    energy = sum((v*v for v in f),Q(0))
    slope = 12*m1/n**3
    intercept = m0/n-slope*center
    residual = energy-m0*m0/n-12*m1*m1/n**3
    if residual < 0:
        raise ArithmeticError('Negative projection residual')
    return dict(intercept=intercept,slope=slope,energy=energy,residual=residual,
                universal_grh_verified=False,project_certified=False,
                authorization='DISABLED')


def overlap_bounds(left, right, error1, error2):
    """Conditional squared coefficient differences for two fits to one function."""
    l,r,e1,e2 = map(exact_q,(left,right,error1,error2))
    if not 0 <= l < r or min(e1,e2)<0:
        raise ValueError('Invalid overlap premises')
    w = r-l
    center = (l+r)/2
    norm2 = 2*(e1+e2)
    return dict(slope_difference_squared=12*norm2/w**3,
                intercept_difference_squared=norm2*(1/w+12*center**2/w**3),
                premises_verified=False,universal_grh_verified=False,
                project_certified=False,authorization='DISABLED')
