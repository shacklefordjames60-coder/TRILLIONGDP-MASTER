"""Exact finite Hankel reference; no L-function or release certification."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q, spectral_tail_bound


def hankel_certificate(moments, dimension, shift=1):
    """Exact LDL pivots, leading minors and conservative eigenvalue bound."""
    if type(dimension) is not int or type(shift) is not int:
        raise TypeError('Exact integer indices required')
    if not 1 <= dimension <= 32 or shift < 0:
        raise ValueError('Invalid or out-of-budget indices')
    if len(moments) <= shift + 2*(dimension-1):
        raise ValueError('Insufficient moments')
    p = [exact_q(moments[shift+k]) for k in range(2*dimension-1)]
    a = [[p[i+j] for j in range(dimension)] for i in range(dimension)]
    trace = sum(a[i][i] for i in range(dimension))
    g = min(a[i][i]-sum(abs(a[i][j]) for j in range(dimension) if j != i)
            for i in range(dimension))
    out = dict(predicate='UNRESOLVED', pivots=[], leading_minors=[],
               eigenvalue_lower=None, premises_verified=False,
               universal_grh_verified=False, project_certified=False)
    det = Q(1)
    for k in range(dimension):
        pivot = a[k][k]
        out['pivots'].append(pivot)
        det *= pivot
        out['leading_minors'].append(det)
        if pivot <= 0:
            return out
        for i in range(k+1, dimension):
            for j in range(i, dimension):
                a[i][j] -= a[i][k]*a[j][k]/pivot
                a[j][i] = a[i][j]
    lower = det if dimension == 1 else det*(Q(dimension-1)/trace)**(dimension-1)
    out.update(predicate='EXACT_FINITE_POSITIVE_DEFINITE', determinant=det,
               eigenvalue_lower=max(lower, g))
    return out


def tail_adjusted_certificate(moments, dimension, shift, mass_upper, radius_upper):
    """Conditional on authentic tail bounds and a Hermitian full matrix."""
    result = hankel_certificate(moments, dimension, shift)
    error = spectral_tail_bound(dimension, mass_upper, radius_upper)
    lower = result['eigenvalue_lower']
    margin = None if lower is None else lower-error
    return dict(predicate='CONDITIONAL_FINITE_POSITIVITY' if margin is not None and margin > 0 else 'UNRESOLVED',
                retained=result, tail_upper=error, margin=margin,
                premises_verified=False, universal_grh_verified=False,
                project_certified=False)
