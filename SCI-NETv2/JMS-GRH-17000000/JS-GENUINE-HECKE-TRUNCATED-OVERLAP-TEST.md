# JShackleford truncated overlap test

Status: exact finite-module identity and sufficient residue test; not measured on the actual pairing and not an independent RH proof.

The preceding [sharpness checkpoint](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/commit/4547c543fa3700703069406bcf7c781a2f1e305d) means a gain over independent endpoint and middle budgets needs structure. The [source factorization](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean#L547-L601) supplies ABC. The following gives a precise sufficient test for one junction.

Let M=(R/π^m)^d for m≥1 over a DVR, and let L(X)=length(M/im X). For endomorphisms U,V of M, set K=ker U and I=im V (both at precision m). Then
    L(UV)=L(U)+L(V)−length((K+I)/I).
Indeed im U / im UV is the image of the surjection M/I onto that quotient induced by U, with kernel (K+I)/I. Combine lengths with the cokernel of U. Thus for ABC one may subtract this correction at (A,B), as well as another at (AB,C) if known. Do not substitute (B,C) for the latter in the exact identity.

Write Kbar and Ibar for the images of K and I in M/πM. The correction is at least dim(Kbar+Ibar)−dim Ibar, since reduction induces a surjection of (K+I)/I onto the corresponding residue quotient. In particular one need not construct K: verified vectors annihilated by U modulo π^m suffice, if their reductions span an r-dimensional space modulo a certified containing space for Ibar. Then decrease the independent additive bound by r at the chosen junction. The first test can therefore use selected kernel witnesses and a residue image containment, without full Smith forms. Cap the resulting bound by dm only after subtraction.

Caution: Kbar need not be the kernel of the reduction of U. For U=π Identity and m≥2 the latter is the entire residue space, but Kbar is zero. A residue kernel without lifted witnesses is not enough.

Finite replay: use all ordered pairs of 2×2 matrices with entries 0,1,2, modulo 2^m for m=1,2,3,4. Enumerate the images and kernel on all vectors. The exact correction matched all 26,244 comparisons; the residue lower bound was positive in 8,033 and attained the full correction in 20,862. These counts are not estimates for the actual Hecke operator.

Next evidence: a certified kernel witness at the target cutoff for one source endpoint, plus a non-membership test against the residue image of the weighted middle map. No such witness has been established here; the full-grid benchmark is unchanged.
