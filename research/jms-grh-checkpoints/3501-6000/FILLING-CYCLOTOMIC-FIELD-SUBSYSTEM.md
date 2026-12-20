# A compressed field-and-size subsystem for Filling

Status: explicit CM field and checkable numerical subconstraints from the pinned Filling structure, not a completed Filling instance, admissible prime selection, genuine pairing, or independent proof.

The [source fields and size conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Spanning/Unfolding/Setup.lean#L120-L150) allow testing the different and general size gates before trying to instantiate primes, local classes, or Bessel data. For that subset, take
    E=Q(ζ_(2^262)), ρ=10^8, k=1000(2ρ+2)^9, b=2^800000.
The degree is 2^261 and the number f of infinite places is 2^260. The standard cyclotomic integral basis is given by the powers of ζ, whose defining polynomial is X^(2^261)+1. Its derivative evaluated at ζ equals 2^261 times a root of unity, so the different ideal equals (2^261). A purely imaginary generator is δ=2^261 i, where i=ζ^(2^260). The absolute norm of the different gives root discriminant rd=2^261.

Direct integer arithmetic gives k bit length 259, in particular k<2^259≤f. Then 200 f k rd<2^788 and (200 f k rd)^1000<2^788000<b. Also ρ≥6·800000, so 2^(−ρ)≤b^(−6), and (ρ+1)[E:Q]<2^288≤2^(2ρ). The elementary bounds f≤b/1000, k≤b, rd≤b, ρ+1≤b and b≥1000 follow immediately. To reproduce the only nontrivial integer-size check, evaluate 1000·200000002^9 and count its binary digits. No astronomical explicit basis is stored.

This supplies a presentation and δ for the named subset, rather than relying on a small CM field that fails k≤f. It does not show this field fits later choices outside that subset. In particular no split level primes in the required interval, suitable norm prime, Bessel system, or class atlas have been certified here. A sufficient required splitting condition for this specific field would be prime congruence to 1 modulo 2^262; proving usable primes inside the precise source intervals and their remaining constraints is a separate task, not a suggested brute-force scan.
