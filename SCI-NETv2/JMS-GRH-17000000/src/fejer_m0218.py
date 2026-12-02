"""Exact finite sliding-window identities and conditional Fejer bounds."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def window_energy(steps, width):
    """Zero-padded windows, including partial windows at both boundaries."""
    a = tuple(map(exact_q, steps))
    if type(width) is not int:
        raise TypeError('Exact integer width required')
    if not 1 <= len(a) <= 512 or not 1 <= width <= 512:
        raise ValueError('Reference budget exceeded')
    n = len(a)
    p = [Q(0)]
    for x in a:
        p.append(p[-1]+x)
    windows = tuple(p[min(n,m+width)]-p[max(0,m)]
                    for m in range(1-width,n))
    direct = sum((x*x for x in windows),Q(0))
    diagonal = width*sum((x*x for x in a),Q(0))
    cross = 2*sum(((width-h)*sum(a[j]*a[j+h] for j in range(n-h))
                   for h in range(1,min(width,n))),Q(0))
    if direct != diagonal+cross:
        raise ArithmeticError('Window identity mismatch')
    return dict(energy=direct, diagonal=diagonal, off_diagonal=cross,
                windows=windows, universal_grh_verified=False,
                project_certified=False, authorization='DISABLED')


def local_energy_upper(width, window_upper):
    """Conditional central-arc upper bound using pi^2/4 < 5/2."""
    if type(width) is not int:
        raise TypeError('Exact integer width required')
    v = exact_q(window_upper)
    if width < 1 or v < 0:
        raise ValueError('Invalid bound parameters')
    return dict(upper=Q(5,2)*v/width**2, premises_verified=False,
                universal_grh_verified=False, project_certified=False,
                authorization='DISABLED')


def perturbation_energy_upper(width, changed, baseline_energy):
    """For sign changes of size <=2 on changed entries, via Young's inequality."""
    if type(width) is not int or type(changed) is not int:
        raise TypeError('Exact integer inputs required')
    b = exact_q(baseline_energy)
    if width < 1 or changed < 0 or b < 0:
        raise ValueError('Invalid bound parameters')
    return 2*b+8*width**2*changed
