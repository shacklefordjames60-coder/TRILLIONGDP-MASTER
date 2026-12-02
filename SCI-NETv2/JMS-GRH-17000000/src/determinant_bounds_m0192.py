"""Exact determinant perturbation enclosures; no Xi or gate authority."""
from fractions import Fraction as Q
from math import factorial, prod
from JMS_GRH_17000000_MASTER_M0158 import Interval as I
from spectral_m0168 import exact_q
from determinants_m0184 import determinant


def determinant_enclosure(matrix):
    """Enclose every determinant of a real interval matrix, order 1..33.

    Column and row bounds follow from multilinearity and Hadamard with
    Euclidean norm <= 1-norm. The uniform entry bound uses Leibniz.
    No independence of repeated interval entries is required.
    """
    n = len(matrix)
    if not 1 <= n <= 33 or any(len(row) != n for row in matrix):
        raise ValueError('Square matrix of order 1..33 required')
    a = [[v if type(v) is I else I.point(exact_q(v)) for v in row] for row in matrix]
    c = [[(v.lo+v.hi)/2 for v in row] for row in a]
    r = [[(v.hi-v.lo)/2 for v in row] for row in a]

    def bound(center, radius):
        s = [sum(map(abs,row)) for row in center]
        t = [sum(row) for row in radius]
        return prod(x+y for x,y in zip(s,t))-prod(s)

    row = bound(c,r)
    column = bound(zip(*c),zip(*r))
    m = max(abs(v) for row in c for v in row)
    e = max(v for row in r for v in row)
    uniform = factorial(n)*((m+e)**n-m**n)
    error = min(row,column,uniform)
    center = determinant(c)
    enclosure = I(center-error,center+error)
    return dict(interval=enclosure, center=center, error=error,
                row_bound=row, column_bound=column, uniform_bound=uniform,
                predicate='CONDITIONAL_NONNEGATIVE' if enclosure.lo>=0 else
                'CONDITIONAL_NEGATIVE' if enclosure.hi<0 else 'UNRESOLVED',
                premises_verified=False, actual_xi_evaluated=False,
                universal_grh_verified=False, project_certified=False)
