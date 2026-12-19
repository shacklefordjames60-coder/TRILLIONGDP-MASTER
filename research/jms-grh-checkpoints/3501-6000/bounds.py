"""Numerical consequences of conditional DVR leakage and spectral certificates."""
def rank_shift_bound(exponents, rank, depth):
    """Sum of the largest rank nonnegative denominator exponents after a depth shift."""
    if rank < 0 or depth < 0 or any(e < 0 for e in exponents):
        raise ValueError('expected nonnegative rank, depth and exponents')
    return sum(max(0, e-depth) for e in sorted(exponents, reverse=True)[:rank])

def commutator_bound(rank, certificates):
    """Each pair (v_resultant, v_commutator) certifies the same projector."""
    pairs = tuple(certificates)
    if rank < 0 or not pairs or any(v < 0 or s < 0 for v, s in pairs):
        raise ValueError('expected nonnegative valuations and at least one certificate')
    return rank * max(0, min(v-s for v, s in pairs))
