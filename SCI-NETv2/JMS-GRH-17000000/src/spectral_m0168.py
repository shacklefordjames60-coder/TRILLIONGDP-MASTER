"""M0.168 bounded mathematical reference; no theorem or release authority."""
from fractions import Fraction as Q


def exact_q(value):
    if type(value) not in (int, Q):
        raise TypeError('Exact integer or Fraction required')
    return Q(value)


def zero_count_complete_strict(upper_count, isolated_counts):
    """Arithmetic reconciliation only; region and multiplicity evidence external."""
    if type(upper_count) is not int:
        raise TypeError('Exact integer required')
    if upper_count < 0:
        raise ValueError('Negative zero count')
    counts = tuple(isolated_counts)
    for count in counts:
        if type(count) is not int:
            raise TypeError('Exact integer required')
        if count < 1:
            raise ValueError('Invalid multiplicity')
    return sum(counts) == upper_count


def spectral_tail_bound(dimension, mass_upper, radius_upper):
    """Conditional operator-norm bound for a shifted Hankel tail.

    Requires absolute convergence and independently established bounds
    sum |w*x**shift| <= mass_upper and |x| <= radius_upper for omitted nodes.
    No inference about the sign or reality of the spectral nodes.
    """
    if type(dimension) is not int:
        raise TypeError('Exact integer dimension required')
    mass, radius = map(exact_q, (mass_upper, radius_upper))
    if dimension < 1 or dimension > 256 or mass < 0 or radius < 0:
        raise ValueError('Invalid or out-of-budget bound parameters')
    return mass * sum((radius**(2*j) for j in range(dimension)), Q(0))


def conditional_margin(dimension, retained_lower, mass_upper, radius_upper):
    """Requires a Hermitian retained matrix and Hermitian full matrix.

    Returns a conditional finite-dimensional lower eigenvalue bound only.
    """
    margin = exact_q(retained_lower) - spectral_tail_bound(dimension, mass_upper, radius_upper)
    return {'predicate': 'CONDITIONAL_FINITE_POSITIVITY' if margin > 0 else 'UNRESOLVED',
            'margin': margin, 'premises_verified': False,
            'universal_grh_verified': False, 'project_certified': False}
