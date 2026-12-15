# JMS-GRH-17000000 — Phase VII
Attribution: JShackleford. JS-APD-002 / JS-CHA-002 / JS-TLC-002 / JS-GAB-003 / JS-FVC-003.
Status: FINITE_RATIONAL_CERTIFICATES_VERIFIED / GLOBAL_ARITHMETIC_BOUND_OPEN.

Parent Phase VI: 5/5 SHA-256 checks and both verifier replays passed.

For Q0=18480, admissible prime d=9239 mod Q0 and chi_d(p)=(p/d), put a_p(x)=sum_{p^h<=x,p^h=1 mod Q0}(1-chi_d(p)^h)(x/p^h-1). Let W_d(x)=sum_p a_p(x)log(p)/x. With e_p=floor(m*a_p(x)), the rounding loss in W_d is between 0 and theta(x)/(mx), which is O(x^(-1/2)) when m=floor(sqrt(x)). This does not establish that real theta lifts possess the prescribed divisibility.

For a full-column-rank rational n by r matrix X and positive integer D with DX integral and divisible entrywise by c=product p^e_p, Cauchy–Binet gives D^(2r)det(X^T X)>=c^(2r). Hence W_d(x)<=[log det(X^T X)+2r log D]/(2rmx)+theta(x)/(mx). If the determinant expression can be bounded by 2rmx*(log(x)/phi(Q0)+c_d+O_epsilon(x^(-1/2+epsilon))) at the required parameters, the weighted prime bound follows. This is a sufficient conditional certificate, not an established arithmetic estimate.

For rational X of full column rank, let Delta be the positive rational generator of the Z-module of maximal minors. Then det(X^T X)/Delta(X)^2 is a positive integer invariant under invertible rational column transformations. Scalar divisibility alone cannot control normalized volume: X=cI has normalized volume 1 for every c. Rank can collapse under composition of noninjective maps. The real arithmetic proof needs local integral structures, divisibility, denominator control, adequate rank and relative volume bounds on the same selected subspace.

Character averaging: eta_p(t)=(-9239-18480t / p) has complete-period mean zero and mean square 1-1/p for p not dividing Q0; CRT gives zero cross terms for distinct p,q. For prime d=9239+18480t, quadratic reciprocity identifies eta_p(t) with (p/d) for odd p. Integer progression averages do not establish corresponding averages over prime d.

Executed checks: 187134 primes through 2560000 agreed between two sieves; 8 admissible primes; 41 rounding cases; 3782 prime-base rounding checks; 1944 synthetic rounding tests with 835 positive carries; 3992 quadratic reciprocity checks; 16 single and 112 pair CRT checks; exact weighted CRT period 4199, mean 0 and variance 12588038/8024289. 160 rational lattice cases with 1120 grouped checks; 100 scalar invariance checks; 100 valid determinant certificates and 3 invalid certificates rejected. New verifier replay matched byte-for-byte; 3/3 manifest checks and ZIP test passed.
Archive SHA256: 1b7f54c705ffb2b4af8c57579b88d00798004190ac9a16e826092d662599b007.

The classical mathematical identities retain their established attribution. Actual theta-lift arithmetic bounds, Phase VI principal quotient inequality, Lean certification and independent RH/GRH proof remain unresolved. This is the summary of a finite executable research package, not the full source.

References:
https://arxiv.org/abs/2612.03144
https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf
