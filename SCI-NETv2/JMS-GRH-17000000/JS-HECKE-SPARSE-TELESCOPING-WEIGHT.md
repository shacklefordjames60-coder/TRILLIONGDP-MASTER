# JShackleford CMIE: sparse path proof of the Hecke copy-weight bound

Dec 16 Eastern. This gives a direct coefficient argument for the weighted Frobenius substitution, with the published operator definitions and embedding congruence as inputs. It does not prove the aggregate arithmetic estimate or RH.

Fix an anchor copy i, P≥2, q=P^N, N=2ℓ>0, root vector ρ=e_r−e_a (r=a+1), and ε=±1/2. Use the signed variable weights ω=ε times entryWeight in the [pinned definitions](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/FrobeniusFactors.lean#L96-L129). A term is measured by principal (w)-adic order of its coefficient plus its ω-weight, with w²=p. Lower level bounds pass to sums and add under products, by divisibility and the triangle inequality for sums in an ideal.

## Factor and path

For factor d at letter s, put j=s−d mod N. The conjugated entry is X_(j,b,c)^(P^d) modulo p: Frobenius is a ring endomorphism modulo p, and the embedding congruences transport the two inner conjugating matrices to the inverses of the outer ones. The entry is homogeneous of degree P^d in copy j. All of its monomial weights and the target pure-power weight lie in [−1,1], since |ω|≤1/P^ℓ and d≤ℓ. Each error coefficient is divisible by w²; thus every term has level at least the pure-power weight P^d ω(j,b,c), even before cancellation.

Put U_s(d,b)=ερ(b) P^(d+((s−d−i) mod N))/(qP^ℓ). A step weight equals U_s(d+1,b)−U_s(d,c) when j≠i. When j=i, the difference between the latter expression and the step weight is −ερ(c)P^d/(qP^ℓ). Thus only the one possible wrap step d=(s−i) mod N can lose weight. For any product length m≤ℓ+1, summing the path gives level at least U_s(m,b)−H_s, with
```
H_s = |ε|/(q P^ℓ) · [P^u + 1_{u≤ℓ} P^u],
u=(s−i) mod N.
```
The first summand bounds the source potential; the second bounds the unique wrap. It is safe to include the wrap even if the row is shallow and its product stops before that step. This also bounds the empty-product identity.

## Cofactor and whole operator

For an even letter the product gives the above level directly. For an odd letter take the cofactor in row b and column c (the transposed adjugate). In its determinant each row other than b occurs once. The terminal potentials sum to zero over all rows, so the determinant has level at least −U_s(m,b)−(k−1)H_s. The length m is fixed for this selected row of the substitution matrix, even in the cofactor. In both parities the signed terminal potential is ε(1−1/q) times the required output defect weight: writing e=deepIndicator and v=(s−i−ℓ) mod N, the terminal factor in q-scaled units is ±ρ(b)P^(e+((v−e) mod N)). If e=0 or v≠0 this is ±ρ(b)P^v; at v=0 and e=1 it gives the extra positive numerator q−1. The identity is also trivial off the two root rows.

In the n-th symmetric-power entry every product uses n factors, whose output row multiplicities are the exponents of β in that letter. Summing losses across letters for the Kronecker product, we obtain level ε E−L_* at output β, E=(1−1/q)Δ, with
```
L_* = n(k−1) Σ_s H_s
    = |ε| n(k−1) [1/(P^ℓ(P−1)) + (Σ_{d=0}^ℓ P^d)/(qP^ℓ)].
```
For any coefficient that survives modulo w^c, let D be its unsigned copy weight. Its integer principal order is ≤c−1, so the two signs imply |E−D|≤2(c−1+L_*) with |ε|=1/2. Converting E to Δ costs only |Δ|/q, at most 2n/q by the pinned defect magnitude bound, not a mandatory full unit. The path steps and terminal identity were checked in 222,528 exact integer comparisons at P=2,3,5,11 and even N=2,…,16. The symbolic argument, not that regression, gives the general local bound.

**Faster-path decision:** retain only the initial and one wrap charge per letter, rather than charging every factor equally. This recovers the relevant local signed-weight input directly and reduces its loss term. It still has to be carried through the all-letter contraction, the actual residual dimension estimate and the global arithmetic argument; no Lean run or independent proof is claimed.

Primary comparison: [published factor congruence](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/FrobeniusFactors.lean#L463-L510) and [published signed weight comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/FrobeniusFactors.lean#L660-L786).
