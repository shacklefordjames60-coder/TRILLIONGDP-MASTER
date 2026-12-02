"""Exact local sawtooth energy on bounded rational intervals; no proof authority."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def local_energy(coefficients, left, right):
    """Integrate a real centered sawtooth combination, with exact jump handling."""
    c = tuple(map(exact_q, coefficients))
    l, r = map(exact_q, (left, right))
    if not 1 <= len(c) <= 64 or not 0 <= l < r or r-l > 512:
        raise ValueError('Invalid interval or reference budget')
    slope = sum((v/q for q,v in enumerate(c,1)),Q(0))
    value = sum((v*(l/q-l//q-Q(1,2)) for q,v in enumerate(c,1)),Q(0))
    pos = l
    total = Q(0)
    cells = 0
    while pos < r:
        end = min(r,Q(pos//1+1))
        w = end-pos
        finish = value+slope*w
        total += w*(value*value+value*finish+finish*finish)/3
        pos = end
        cells += 1
        if pos.denominator == 1 and pos < r:
            value = finish-sum(v for q,v in enumerate(c,1) if pos.numerator%q == 0)
    return dict(energy=total,slope=slope,cells=cells,
                universal_grh_verified=False,project_certified=False,
                authorization='DISABLED')


def coherent_band_lower(q):
    """Synthetic c_b=1 for 7q/8<b<=q; local energy on [q,2q]."""
    if type(q) is not int:
        raise TypeError('Exact integer scale required')
    if not 16 <= q <= 2**32 or q%16:
        raise ValueError('Require a multiple of 16 in reference budget')
    return Q(q**3,16384)
