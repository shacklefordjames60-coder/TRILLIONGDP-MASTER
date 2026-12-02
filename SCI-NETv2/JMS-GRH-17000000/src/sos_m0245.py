"""Exact rational Gram certificates for interval polynomial positivity."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q
from truncated_m0243 import _moments, feasibility
from interval_m0244 import _interval, supported


def gram_squares(rows, size):
    """Return positive rational weights and rational square coefficients."""
    a = [list(map(exact_q, row)) for row in rows]
    if len(a) != size or any(len(row) != size for row in a):
        raise ValueError('Incorrect Gram dimensions')
    if any(a[i][j] != a[j][i] for i in range(size) for j in range(size)):
        raise ValueError('Gram matrix must be symmetric')
    squares = []
    for _ in range(size):
        if any(a[i][i] < 0 for i in range(size)):
            raise ValueError('Gram matrix is not PSD')
        i = next((i for i in range(size) if a[i][i] > 0), None)
        if i is None:
            if any(x for row in a for x in row):
                raise ValueError('Nonzero zero-diagonal remainder')
            break
        d = a[i][i]
        v = tuple(x/d for x in a[i])
        squares.append((d, v))
        a = [[a[j][k]-d*v[j]*v[k] for k in range(size)] for j in range(size)]
    if any(x for row in a for x in row):
        raise ArithmeticError('Gram decomposition incomplete')
    return tuple(squares)


def positivity(poly, a, b, grams):
    """Verify an interval SOS identity in original x coordinates."""
    p = _moments(poly); a,b = _interval(a,b)
    if a == b:
        if grams is not None or sum(c*a**i for i,c in enumerate(p)) < 0:
            raise ValueError('Invalid singleton certificate')
        return ()
    n = len(p)-1; r = n//2
    specs = (((-a,Q(1)),r+1),((b,Q(-1)),r+1)) if n%2 else (((Q(1),),r+1),((-a*b,a+b,Q(-1)),r))
    if grams is None or len(grams) != 2:
        raise ValueError('Require two Gram blocks')
    result = [Q(0)]*len(p); decomposition = []
    for (factor,size),rows in zip(specs,grams):
        squares = gram_squares(rows,size)
        decomposition.append((factor,squares))
        for d,v in squares:
            for i,x in enumerate(v):
                for j,y in enumerate(v):
                    for k,g in enumerate(factor):
                        result[i+j+k] += d*x*y*g
    if tuple(result) != p:
        raise ValueError('Polynomial identity mismatch')
    return tuple(decomposition)


def certify(values,a,b,inside,majorant,global_grams,interval_grams):
    """Exact primal/dual bracket; not an optimization solver."""
    m = _moments(values); y = _moments(inside); p = _moments(majorant)
    a,b = _interval(a,b)
    if len(y)!=len(m) or len(p)>len(m) or not feasibility(m)['feasible']:
        raise ValueError('Invalid moment or polynomial dimensions')
    if not supported(y,a,b) or not feasibility([x-z for x,z in zip(m,y)])['feasible']:
        raise ValueError('Infeasible primal decomposition')
    positivity(p,0,1,global_grams)
    positivity((p[0]-1,)+p[1:],a,b,interval_grams)
    lo = y[0]; hi = min(m[0],sum(x*z for x,z in zip(p,m)))
    if not 0<=lo<=hi:
        raise ArithmeticError('Primal dual ordering mismatch')
    return dict(lower=lo,upper=hi,gap=hi-lo,optimal=lo==hi,
                actual_xi_evaluated=False,universal_grh_verified=False,
                project_certified=False,authorization='DISABLED')
