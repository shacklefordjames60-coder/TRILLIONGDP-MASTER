"""M0.1650 exact sufficient positivity checks; not a GRH prover."""
from fractions import Fraction as Q
from math import ceil


def icbrt(n):
    if type(n) is not int or n < 0:
        raise ValueError('nonnegative integer required')
    lo, hi = 0, 1 << ((n.bit_length() + 2) // 3)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid**3 <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo


def ceil_log2(n):
    if type(n) is not int or n < 1:
        raise ValueError('positive integer required')
    return (n - 1).bit_length()


def cutoff(r, T=104):
    if type(r) is not int or r < 1 or type(T) is not int or T < 8:
        raise ValueError('domain')
    return max(T, 4 * (icbrt(r) + 1))


def certificate(k, r, T=104, occupancy_threshold=None):
    if type(k) is not int or k < 0:
        raise ValueError('index')
    A = cutoff(r, T)
    d = (17*r)//(2*A*A)
    h = ceil_log2(3*A*A)
    checks = dict(phase=2*(k+1)<=A,
                  monotone_tail=2*k*A*A<=27*r,
                  domination=d>=h+4*k)
    if occupancy_threshold is not None and (type(occupancy_threshold) is not int or occupancy_threshold < T):
        raise ValueError('occupancy threshold')
    return dict(k=k,r=r,T=T,A=A,witness_interval=[2*A,4*A],
                decay_exponent=d,prefactor_exponent=h,checks=checks,
                arithmetic_sufficient=all(checks.values()),
                assumed_occupancy_threshold=occupancy_threshold,
                occupancy_if_assumption_valid=(occupancy_threshold is not None and 2*A>=occupancy_threshold),
                classification='CONDITIONAL_ON_DYADIC_OCCUPANCY' if all(checks.values()) else 'INCONCLUSIVE')


def max_k(r,T=104):
    A = cutoff(r,T)
    d = 17*r//(2*A*A)
    k = min(A//2-1,27*r//(2*A*A),(d-ceil_log2(3*A*A))//4)
    return k if k>=0 else None


def occupancy_bound(c, C, Y0):
    """If |N(Y)-cY log Y|<=C Y for Y>=Y0, dyadic occupancy follows.

    Constants must be supplied and independently established; this is not
    a qualification of the actual Hecke-23 zero counting error.
    """
    c,C = Q(c),Q(C)
    if c<=0 or C<0 or type(Y0) is not int or Y0<2:
        raise ValueError('zero counting constants')
    exponent=ceil(6*C/c)+1
    # Avoid allocating an unbounded integer supplied by an external caller.
    if exponent>100000:
        raise ValueError('exponent resource limit')
    return max(Y0,1<<exponent)


if __name__=='__main__':
    import json
    print(json.dumps([certificate(k,r) for r in (10**8,10**9,10**12,10**15,10**18,10**24) if (k:=max_k(r)) is not None],indent=2))
