# JS — disjoint Frobenius contractions as relative-depth shifts and unavoidable Smith profile

Dec 27 22:00 ET. Continues a52a89d2890c6d6d51c2f7ea083194a89ed34d0c (uniform separator power and failure to cover global depths). Source-dependent symbolic lower diagnostic and reusable relative-depth shift; no actual full weighted determinant, fresh Lean replay or independent RH proof. Separate reconstructed benchmark remains 1048.26974 vs 2.

Pinned source lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, UpperBound/ElementaryDivisors/TwistingData.lean letterMatrix, polyAction_X, deepIndicator and frobenius_pow_congr; ElementaryDivisorTheorem.lean depthPower and edgeHeckeOperator; Depth.lean deepForms. Use full marked orbit of N=T=2h alternating letters, unramified DVR and residue F_(p^T) with P=p for candidate p=535919.

## 1. A source-compatible universal shift

For adjacent letters s,s+1 put
  B_s = sum_(i=1..k) X_(i,s)^p X_(i,s+1).
The matrices of the two letters are inverse-transposes after residue Frobenius because parity alternates: G_(s+1)=(G_s^[p])^(-T). Hence the polynomial substitution action fixes B_s in characteristic p: the coefficient of X_(b,s)^p X_(c,s+1) after action is sum_i (G_s)_(b,i)^p (G_(s+1))_(c,i)=delta_bc. At the next step the parities reverse, so for every i exactly one variable of a summand is deep. After depthPower substitution, every term of B_s contains at least one p; some terms have exactly one (choose i shallow at s). Thus for ANY integral change of basis g,
  D_p L(g) B_s is coefficientwise divisible by p.
The characteristic-zero congruence error in the invariance identity is also divisible by p. At identity g, p^-1 D_p B_s is primitive; at an arbitrary selected coset rotate B_s by its integral inverse substitution before applying. This gives a shift by one in the uniform p-adic valuation for EVERY edge, a primitive normalized factor at the selected one. Products of B_s powers shift absolute depth without spending a global separator power.

In particular if J is a relative separation cutoff, multiply the earlier separator S^J and its residual polynomial by products of B_s powers with total exponent d. At unwanted edges, after the rotation to the selected chart, output is divisible by p^(d+J), while at the selected edge the normalized B_s factors and normalized S^J are primitive polynomials. This shifts the earlier matched witness to a HIGHER absolute depth d without requiring S^(d+J). Per-letter degree constraints still apply. This is not yet an upper colength bound on the whole matrix.

## 2. Independent shifts on disjoint letter pairs

Rather than one common power across the whole T-letter product, take the h disjoint pairs (2j,2j+1). In each pair the weight space of degree (a,a) has D0=C(a)^2, C(n)=binom(n+k-1,k-1) and C(n)=0 if n<0. The primitive submodule divisible by B_(2j)^l has dimension
  D_l=C(a-p*l) C(a-l).
Multiplication is a split injection over the DVR because its reduction is multiplication by a nonzero polynomial over a field, hence injective. The nested spaces admit free complements of ranks D_l-D_(l+1): equivalently multiplication by B remains primitive after factoring the preceding power. Tensor over the disjoint pairs. A component labelled (l_1,...,l_h) has rank product(D_(l_i)-D_(l_i+1)), and its image under EVERY transposed edge summand is divisible by p^(sum l_i), by the universal-shift argument. The full transposed Hecke sum preserves this divisibility; no assumption on cancellation, global class transport or pairing is needed.

The generating polynomial for the filtration multiplicities is
  [sum_l (D_l-D_(l+1)) z^l]^h.
For every threshold d, components with sum l_i>=d give a primitive direct summand of the actual source-shaped domain whose image is divisible by p^d. Over a DVR this forces at least that many elementary divisors with valuation >=d (reduce preimage of p^d modulo the maximal ideal in a Smith basis). Repeat at all U source classes. Thus for truncation >=h*floor(a/p), the normalized truncated colength has the conditional lower bound
  mean >= h * sum_(l>=1) D_l/D0.
This is a lower diagnostic for the TRUE operator interface, not a claim of upper loss or total rank. If the operator has zero Smith entries, the statement still holds for truncated colength. The tensor can be counted by the polynomial, with no expanded monomial basis.

## 3. Explicit scalar envelope

For l <= (a+1)/(p+1), the binomial ratio D_l/D0 >= [1-(p+1)l/(a+1)]^(k-1), by the product of factors over i=1..k-1 and (1-u)(1-v)>=1-u-v. Integrating the decreasing positive-part function gives
  sum_(l>=1) D_l/D0 >= max(0,(a+1)/((p+1)k)-1).
Also D_l/D0 <= exp(-l*(p+1)*(k-1)/(a+k-1)), so its sum is <=(a+k-1)/((p+1)(k-1)). These scalar bounds explain the gain from independently allocating shifts to the disjoint pairs: lower diagnostic scales like h*a/((p+1)k), rather than one global uniform power with a correspondingly much smaller dimension. This is not an estimate of the full actual loss; the source upper certificate must still be shown separately.

Validation: 15,832 exact adjacent-letter contraction coefficient checks on 1,979 invertible 2x2 matrices in F_(3^4), both parities; 4,480 exact binomial dimension/telescoping and lower-envelope checks over small ranks, degrees and primes, all consistent. In one model k=3,p=5,a=40 the mean per-pair multiplicity is 2.0243538 (not a genuine source value). Symbolic invariance and primitive submodule argument extend beyond fixtures. The relative shift and independent tensor filtration can be reused for invariant polynomial module and finite-precision Smith analysis without enumerating T-letter tuples. No measured actual runtime.

Next: compare this unavoidable depth profile against the source's defect and primitive determinant bound and seek compatible primitive separators after factoring the shared contractions. Need enough residual directions for an upper loss inequality; the lower bound and relative shift do not alone settle noncancellation of the entire weighted pairing. Do not claim a proof from the scalar envelope.
