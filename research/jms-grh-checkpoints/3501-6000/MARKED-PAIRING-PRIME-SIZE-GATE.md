# Prime-size gate for the marked pairing

In the pinned Lean source, [each of p0, p1 and N is 1 modulo q2²](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Reduction/Data/AdmissibleData.lean#L150-L169), with [q2=(q0*d)^(s+6)](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Reduction/Data/FieldsAndPlaces.lean). A prime p with this congruence is at least (q0*d)^(2*(s+6))+1, because p=1 is not prime.

For the illustrative parameter pair q0=18480, d=9239, the prime floor has 462 decimal digits already at m=2 (s=22), and 1,910 decimal digits at m=32 (s=110), using 2^s=m^22. These are congruence-only floors, not feasible samples or claims that either value of m gives admissible full data. The separate 535919 exceptional-Hecke seed cannot substitute for a marked level prime at either scale.

Reproducible exact JavaScript:
```js
for (const s of [22n, 110n]) {
  const modulus = (18480n * 9239n) ** (2n * (s + 6n));
  console.log((modulus + 1n).toString().length, 535919n % modulus === 1n);
}
// 462 false
// 1910 false
```

This rules out a small-prime search as a way to instantiate this case. It does not rule out certified symbolic input, identify admissible primes, or change the bound.