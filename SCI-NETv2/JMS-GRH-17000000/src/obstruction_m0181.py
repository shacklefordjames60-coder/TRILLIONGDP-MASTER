"""Exact finite-test limitation fixtures. Not actual Xi data or a RH counterexample."""
from fractions import Fraction as Q
from hankel_m0169 import hankel_certificate
from moments_m0171 import finite_stieltjes


def mul(z, w):
    a,b = z
    c,d = w
    return a*c-b*d, a*d+b*c


def hidden_pair(dimension):
    """Construct a nonreal pair hidden from both Hankel tests through dimension d."""
    if type(dimension) is not int:
        raise TypeError('Exact integer dimension required')
    if not 1 <= dimension <= 12:
        raise ValueError('Reference budget is 1..12')
    d = dimension
    nodes = [Q(j,d+1) for j in range(1,d+1)]
    base = [sum(x**(k+1) for x in nodes) for k in range(2*d+4)]
    lower = min(hankel_certificate(base,d,s)['eigenvalue_lower'] for s in (0,1))
    a = min(Q(1,4), lower/(8*d))
    z = (a,a)
    power = z
    moments = []
    for value in base:
        moments.append(value+2*power[0])
        power = mul(power,z)
    # P(x)=prod(x-node); solve P(z)*(c+e*z)=i, with real c,e.
    poly = [Q(1)]
    pz = (Q(1),Q(0))
    for x in nodes:
        nxt = [Q(0)]*(len(poly)+1)
        for j,v in enumerate(poly):
            nxt[j] -= x*v
            nxt[j+1] += v
        poly = nxt
        pz = mul(pz,(a-x,a))
    r,s = pz
    norm = r*r+s*s
    e = r/(norm*a)
    c = s/norm-e*a
    witness = [Q(0)]*(len(poly)+1)
    for j,v in enumerate(poly):
        witness[j] += c*v
        witness[j+1] += e*v
    form = sum(v*w*moments[i+j] for i,v in enumerate(witness) for j,w in enumerate(witness))
    return dict(dimension=d, nodes=nodes, pair_real=a, pair_imag=a,
                moments=moments, base_lower=lower, perturbation_upper=4*d*a,
                finite_check=finite_stieltjes(moments,d), witness=witness,
                witness_form=form, classification='SYNTHETIC_COUNTEREXAMPLE_TO_FINITE_INFERENCE',
                universal_grh_verified=False, project_certified=False)
