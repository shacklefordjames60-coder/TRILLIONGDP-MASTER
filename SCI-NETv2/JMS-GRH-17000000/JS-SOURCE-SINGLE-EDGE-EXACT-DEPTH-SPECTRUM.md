# JS-SOURCE-SINGLE-EDGE-EXACT-DEPTH-SPECTRUM
2026-12-29 06:00 ET. Source-derived checkpoint, not an independently computed global Hecke pairing or RH proof.

## Pinned source
- https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean (depthPower, edgeHeckeOperator)
- https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/UpperBound/ElementaryDivisors/NearInverse.lean (EdgeCoordinates)
- https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/UpperBound/Divisibility/HeckeEdges.lean (exists_edgeCoordinates, scaledHeckeOperator_comp_sourceFormOfValues)
- https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/UpperBound/Divisibility/MarkOperator.lean (actual exceptional-prime orbit).

## Exact individual-edge module certificate
Choose a source edge e=(x,b), terminal class x, source class origin(e). In the normalized source basis J, its block is
K_e = (A_e diag(p^depth(beta)) B_b)^T tensor U_e,
where A_e and B_b are letterRep of integral invertible basis changes, U_e=transition(e) belongs to GL(H,O). Their induced letter representations are invertible over O, since the inverse group action is integral too. Rearranging factors shows K_e is equivalent by integral invertible left/right maps to diag(p^depth(beta)) tensor I_H. This is an exact statement about the individual edge, with no need to construct entries, no assumption that O is a discrete valuation ring, and no averaging. In particular the cokernel of its image enlarged by p^j O^I is a direct sum over beta, each repeated |H| times, of O/(p^min(depth(beta),j) O). In a discrete valuation model with p a uniformizer, the truncated colength is |H| sum_beta min(depth(beta),j); over the actual valuation domain keep the quotient decomposition rather than claiming finite integer cardinalities.

Write n for per-letter degree, k for rank, r for first block size, and N for the even number of letters. One even letter has k-r deep and r shallow variables, an odd letter reverses the counts:
E_d = C(d+k-r-1,k-r-1) C(n-d+r-1,r-1).
E(z)=sum_{d=0}^n E_d z^d; odd polynomial O(z)=z^n E(z^-1).
Then c_d=[z^d](E(z) O(z))^(N/2) counts exactly the number of monomials at depth d. Total sum c_d=C(n+k-1,k-1)^N. Reduction to the residue field gives the individual-edge rank
rank(K_e mod maximal ideal) = |H| c_0
= |H| [C(n+r-1,r-1) C(n+k-r-1,k-r-1)]^(N/2).
The profile is symmetric c_d=c_(Nn-d), with exact truncated loss |H| sum_{h=1}^j sum_{d>=h} c_d. This count can be obtained by polynomial convolution (truncated degrees below j if only low-depth coefficients are needed).

## Actual global entry requirement
Write J i=(beta_i,h_i). For a class y and a requested coefficient (x,i;y,j), sum only b with origin(x,b)=y:
sum_b U_(x,b)[h_i,h_j] sum_{gamma} A_(x,b)[beta_j,gamma] p^depth(gamma) B_b[gamma,beta_i].
Modulo p^t the depth>=t terms vanish exactly, with integral factors. This is a legitimate coefficient-extraction rule, but computing even one actual global entry requires a genuine class y, edge origin/equivalence labels, basis changes and transition matrices. The source is noncomputable/existential at this interface; no finite numerical fixture for these concrete data was found. An individual edge rank cannot be added to infer the global rank: the block sum can cancel, and its alignment depends on origins and basis changes.

Direct enumeration is not a practical workaround: class edges at each terminus are indexed by the parahoric quotient, whose size over residue field of cardinality q is the Gaussian binomial [k choose r]_q >= q^(r(k-r)) (the affine graph chart alone has that many points). In the actual marked-prime regime eN>=D.m>=10000, q=p^(eN), p>=13, k>=D.m*r^2, r>=1. Thus q^(r(k-r)) >= 13^99990000. This deliberately crude lower bound already rules out dumping all cosets. The next useful object would be a compact executable class/transition oracle or a provable aggregate identity, not another small synthetic matrix labelled genuine.

## Verification
68 small composition fixtures, 512312 enumerated multi-letter monomials, 508 exact depth coefficient comparisons, 576 truncated-loss layer comparisons: all matched the independent generating function. These checks validate the combinatorial identity in the tested cases; no Lean replay, actual global operator computation or independent RH proof was performed.

Reconstructed independent benchmark remains 1048.26974 vs target 2. Source global remainder unchanged. Next: look for an existing executable class/transition artifact in the authorized research branch or a smaller exact aggregate identity; if absent, report the blocker instead of claiming a numerical pairing.
