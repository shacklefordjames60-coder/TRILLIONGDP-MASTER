# JS-SOURCE-LOGARITHMIC-MODULUS-SCALE (2026-12-26 19:00 ET)

Status: source-derived candidate replacement lemma and exact arithmetic, not a fresh Lean replay or independent proof. Pinned upstream lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207.

Previous good-prime subfamily checkpoint (5612d9baf79c2829f74c21781217a7b820577cca) weakens the prime-family quantifier but still needs a genuinely certified family. Here the aim is to reduce the growth of an admissible-data construction parameter as d varies.

## Read source and replace a padded exponent
Existence.lean: q₂_sq_le near lines 416–428 uses log(Q)<=Q (Q=q₀d). IsLargeScale near lines 620–641 asks 99 Q y <= n log W, and exists_eventually_isLargeScale selects an integer n >594 Q/eta for W=x^(eta/6), y=log x. FieldsAndPlaces.lean:175 defines q₂=Q^(s+6). In IsLargeScale the source already has y>=100; s<=32y.

Exact symbolic calculation:
log(q₂²)=2(s+6)log Q <= (64 y+12)log Q <=65 y log Q.
Therefore replacing the large-scale field 99 Q y <= n log W by 65 y log Q <= n log W suffices to establish the same q₂²<=W^n. All other size conditions can be left unchanged. Choose n>390 log Q/eta instead of n>594 Q/eta. For each fixed Q and eta, every fixed power of log x remains o(x^(eta/6)), so the asymptotic existence argument has the same structure. The prime-window theorem is still needed, and its constants are not computed.

This changes the construction's sufficient witness size from linear in Q to logarithmic in Q. It is not a change to an already instantiated Data or a claim that a smaller n satisfies the old structure. A Lean patch would replace the named field and proof of q₂_sq_le and audit all references. The cited source is not modified.

## Concrete existing candidate
q₀=18480, d=9239, Q=170736720. Exact upper log Q<19 follows because the truncated exponential series through degree 27 exceeds Q:
27! * (sum_{k=0}^{27}19^k/k! - Q) = 23572114415309633033789652739046374 > 0.
Using eta=1/200, the prior integer witness floor(594 Q/eta)+1 is 20283522336001; the new sufficient integer 390*19*200+1 is 1482001; about 13,686,578 times smaller in n (not runtime).
Other eta checks: 1/200: 20283522336001 -> 1482001; 1/400: 40567044672001 -> 2964001; 1/1000: 101417611680001 -> 7410001.
Regression: 1203 exact integer boundary comparisons for 100<=y<=500, s in {0,16y,32y}, plus three rational exponent choices and one exact Taylor positivity certificate. The algebraic inequality itself holds for all real y>=100 and integer s<=32y.

## Limits for the family goal
An n independent of d cannot cover an unbounded d-family merely by increasing x: since 2^s=m^22 and m>=sqrt(x), s log 2>=11 y. Thus q₂²<=W^n implies n>=132 log(Q)/(eta log 2). Logarithmic growth in Q is therefore the correct order for this same bound. This explains why a single fixed n is not a sufficient uniform family certificate. It does not preclude choosing n separately for every d, since the analytic subfamily criterion permits a d-dependent onset in x.

The actual field/tower size, enormous primes and their primality/norm certificates, constantBound, sparse place construction, weighted Hecke integrality and upper-bound chain remain. No concrete asymptotic family has been constructed. Independent benchmark unchanged: 1048.26974 versus 2. No measured speedup and no proof claim. Next: isolate which prime-window, Behrend and class-number prerequisites truly depend on Q, and whether the separate geometric sparsity exponent can be held independent of d while the modulus exponent grows logarithmically.
