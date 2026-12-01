"""Bounded adaptive interval quadrature. External enclosure premise, no authority."""
from fractions import Fraction as Q
from heapq import heappush, heappop
from JMS_GRH_17000000_MASTER_M0158 import Interval as I
from spectral_m0168 import exact_q
from xi_enclosure_m0173 import tail_bounds, normalized_coefficients


def adaptive_moment(enclose, k, u, tolerance, max_cells=256):
    """Enclose integral of u**(2*k) times a nonnegative function on [0,u].

    enclose(a,b) must bound the WHOLE cell. Tolerance is absolute interval
    width, excluding external tails. No point samples or gate authorization.
    """
    if type(k) is not int or type(max_cells) is not int:
        raise TypeError('Exact integer indices required')
    u, tolerance = map(exact_q, (u, tolerance))
    if not 0 <= k <= 64 or not 0 < u <= 4 or tolerance <= 0 or not 1 <= max_cells <= 4096:
        raise ValueError('Invalid or out-of-budget parameters')
    p = 2*k+1
    heap = []
    calls = 0
    total = I.point(0)

    def cell(a,b,parent=None):
        nonlocal calls
        calls += 1
        v = enclose(a,b)
        if type(v) is not I or v.lo < 0:
            raise ValueError('Nonnegative exact interval required')
        if parent is not None:
            lo,hi = max(v.lo,parent.lo),min(v.hi,parent.hi)
            if lo > hi:
                raise ValueError('Inconsistent child enclosure')
            v = I(lo,hi)
        area = v.scale((b**p-a**p)/p)
        return (-(area.hi-area.lo),a,b,v,area)

    def result(status):
        return dict(predicate=status, integral=total if heap else None,
                    cells=len(heap), calls=calls, premises_verified=False,
                    project_certified=False, universal_grh_verified=False)

    try:
        first = cell(Q(0),u)
    except Exception:
        return result('UNRESOLVED_PROVIDER')
    heappush(heap,first)
    total = first[-1]
    while total.hi-total.lo > tolerance and len(heap) < max_cells:
        parent = heap[0]
        _,a,b,v,area = parent
        mid = (a+b)/2
        try:
            left,right = cell(a,mid,v),cell(mid,b,v)
        except Exception:
            return result('UNRESOLVED_PROVIDER')
        heappop(heap)
        heappush(heap,left)
        heappush(heap,right)
        total = I(total.lo-area.lo+left[-1].lo+right[-1].lo,
                  total.hi-area.hi+left[-1].hi+right[-1].hi)
    return result('CONDITIONAL_TOLERANCE_MET' if total.hi-total.lo <= tolerance
                  else 'UNRESOLVED_CELL_BUDGET')


def add_xi_tails(k,n,u,truncated):
    """Conditional arithmetic only; inputs must bound the specified kernel."""
    if type(truncated) is not I or truncated.lo < 0:
        raise ValueError('Nonnegative exact integral enclosure required')
    series,spatial = tail_bounds(k,n,u)
    return I(truncated.lo,truncated.hi+series+spatial)
