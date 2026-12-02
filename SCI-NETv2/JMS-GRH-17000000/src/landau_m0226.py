"""Exact residue and parameter arithmetic for the external proof's analytic reduction."""
from fractions import Fraction as Q
from spectral_m0168 import exact_q


def pole_residue(sigma, ordinate, base_multiplicity, twist_multiplicity, phi):
    """Conditional residue of the centered prime-sum Mellin transform."""
    x, y = map(exact_q, (sigma, ordinate))
    if any(type(n) is not int for n in (base_multiplicity, twist_multiplicity, phi)):
        raise TypeError('Exact integer counts required')
    if not 0 < x < 1 or min(base_multiplicity, twist_multiplicity) < 0 or phi < 1:
        raise ValueError('Invalid strip or multiplicity inputs')
    a, b = x*(1-x)+y*y, y*(1-2*x)
    m = Q(base_multiplicity-twist_multiplicity, phi)
    norm = a*a+b*b
    return dict(real=m*a/norm, imag=-m*b/norm, pole=m != 0,
                premises_verified=False, local_kernel_verified=False,
                universal_grh_verified=False, project_certified=False,
                authorization='DISABLED')


def exponent_margin(epsilon, eta):
    """Check exponent budget for the cited bound with (log b)^6/m."""
    e, t = map(exact_q, (epsilon, eta))
    if e <= 0 or not 0 < t < Q(1,100):
        raise ValueError('Invalid positive parameter range')
    return dict(margin=e-6*t, strict_margin=e>6*t,
                premises_verified=False, universal_grh_verified=False,
                project_certified=False, authorization='DISABLED')


def prime_power_weight(character_at_prime, power):
    """Coefficient of log(p) in Lambda(p^power)*(1-chi(p^power))."""
    if type(character_at_prime) is not int or type(power) is not int:
        raise TypeError('Exact integer inputs required')
    if character_at_prime not in (-1,0,1) or not 1 <= power <= 4096:
        raise ValueError('Invalid quadratic character or exponent')
    return 1-character_at_prime**power
