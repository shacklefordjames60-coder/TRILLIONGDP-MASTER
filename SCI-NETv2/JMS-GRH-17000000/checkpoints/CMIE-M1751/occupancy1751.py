"""Conditional effective local occupancy checks for a normalized count bound.
Assume c>0 and |N(Y)/c - Y log Y - bY| <= E log Y, for all Y>=Y0.
Caller supplies independently justified b_lower <= b and E_upper >= E.
No supplied constants are claimed to apply to Hecke-23.
"""
from fractions import Fraction as Q


def certify(L,U,b_lower,E_upper,Y0):
    if any(type(v) is not int for v in (L,U,Y0)) or Y0<2 or L<2 or U<=L:
        raise ValueError('interval domain')
    b,E=Q(b_lower),Q(E_upper)
    if E<0:
        raise ValueError('nonnegative error constant required')
    # log L >= (bit_length(L)-1) log 2 > (bit_length(L)-1)/2.
    checks=dict(count_domain=L>=Y0,relative_width=U<=2*L,
                main_term_derivative=Q(L.bit_length()-1)>=4*max(Q(0),-1-b),
                error_domination=Q(U-L)>6*E)
    return dict(L=L,U=U,b_lower=str(b),E_upper=str(E),Y0=Y0,
                checks=checks,classification='CONDITIONAL_ON_COUNT_CONSTANTS' if all(checks.values()) else 'INCONCLUSIVE')
