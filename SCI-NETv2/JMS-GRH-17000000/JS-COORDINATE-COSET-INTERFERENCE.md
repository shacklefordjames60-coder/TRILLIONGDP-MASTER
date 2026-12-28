# JS — exact coordinate-coset interference and the noncoordinate obstruction

Dec 27 20:30 ET. Conditional source-level structural progress from 61266a537d1dad3d42abd9a2654767912cb77489 (16 linked identity-coset edges). No genuine complete weighted sum, independent RH proof or fresh Lean replay. Separate reconstructed benchmark 1048.26974 vs 2.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207: UpperBound/ElementaryDivisors/TwistingData.lean letterMatrix, letterRep and deepIndicator; ElementaryDivisorTheorem.lean edgeHeckeOperator; UpperBound/Divisibility/HeckeEdges.lean h_edge and parahoric. Use H singleton from the candidate full marked orbit.

## 1. Exact range overlap of coordinate cosets

The mod-p edge map at a fixed terminus has the form L(beta^-1)^T P0 L(g)^T, where P0 is the depth-zero coordinate projector and both L matrices are invertible at p. The output range therefore depends only on the terminal coset, not origin transport. For each coordinate r-subset S of {1,...,k}, take a permutation representative beta_S sending the first r coordinates to S. Its range has basis the degree-a monomials supported on S in every even letter and on its complement in every odd letter. This uses only permutation matrices in the source symmetric powers and the inverse-transpose on odd letters; no identification of modular dual symmetric powers with ordinary symmetric powers is assumed.

Let h=T/2 and C(d)=binom(a+d-1,d-1) for d>=1, C(0)=0 for a>0. Each coordinate edge range has rank R0=[C(r)C(k-r)]^h. Two coordinate subsets S,S' differing by d elements have intersection rank exactly
  [C(r-d) C(k-r-d)]^h.
For r,k-r>=2, adjacent distinct subsets overlap nontrivially; hence even the coordinate-edge images are not a direct sum. The overlap-to-single-range ratio for d=1 is
  [ (r-1)/(a+r-1) * (k-r-1)/(a+k-r-1) ]^h.
The result holds in the source coefficient basis even in characteristic p.

## 2. Exact support multiplicities and isolated coordinate part

Given a monomial tuple, let E and O be the unions of its even and odd letter supports, e=|E|, o=|O|. It lies in no coordinate edge range when E and O intersect. Otherwise its number of coordinate edge ranges is
  M(E,O)=binom(k-e-o,r-e), with the usual zero convention.
Let F_h(e)=sum_{j=0}^e (-1)^j binom(e,j) C(e-j)^h, by inclusion-exclusion for union support exactly e. Thus the exact dimension of the SUM of all coordinate ranges is
  sum_{e=1..r} sum_{o=1..k-r} binom(k,e)binom(k-e,o) F_h(e) F_h(o).
The analogous sum restricted to M=1 counts coordinate indices unique to exactly one edge; weights M yield the summed ranks binom(k,r) R0. These formulas cost O(k^3) scalar binomial/power terms naively (separate e,o precomputation), rather than enumerating the enormous monomial tensor.

Inside a specified S range, another coordinate coset can contain a monomial only if at least one coordinate of S is absent in the even union AND at least one complement coordinate absent in the odd union. A union bound for the fraction of such monomials is
  r(k-r) [ (r-1)/(a+r-1) * (k-r-1)/(a+k-r-1) ]^h.
When a>=max(r,k-r), an explicit coordinate index with every allowed variable appearing in each letter is easy: repeat the composition (a-d+1,1,...,1) on the allowed d coordinates. It lies in exactly one coordinate coset, so its row functional kills every other coordinate coset edge contribution, irrespective of origin classes. On the selected identity-coset path it has the nonzero scalar from the preceding checkpoint.

## 3. Why this does NOT isolate the full Hecke sum

The source parahoric modulo p has zero upper-right block in the block ordering r,k-r. The noncoordinate coset represented by beta=I+E_(i,j), i in the first block and j in the second, is distinct from the identity coset. Both beta^-1 on even letters and its inverse transpose on odd letters are triangular unipotents. Their symmetric powers have all diagonal coefficients equal to one (expand a monomial; a nontrivial replacement cannot return the same exponent). The tensor transpose thus has diagonal one as well. In particular the row functional just constructed does NOT kill L(beta^-1)^T P0: its diagonal coefficient at that same depth-zero monomial is 1. This is an exact obstruction to the coordinate-only noncancellation shortcut and does not assert actual cancellation. An origin-sensitive constraint, or a polynomial functional annihilating the noncoordinate cosets too, is still necessary. The earlier source primitive edge framework may address this, but without genuine source-class grouping the selected nonzero path alone remains insufficient.

## Verification

945 exact equalities checked across k=2..7, a=1..5, h=1..3 via direct composition support-mask convolution and independent inclusion-exclusion formulas, zero discrepancies. In illustrative k=5,r=2,a=3:
 h=1 sum of ranks 400, union rank 300, unique indices 220;
 h=2 sum 16000, union 15540, unique 15100;
 h=3 sum 640000, union 638100, unique 636220.
These are finite model checks, not actual admissible level data or actual Hecke determinant. Symbolic support and triangular arguments apply to the source's mod-p coefficient interface. Reuse: exact overlap accounting of coordinate tensor subspaces and a reversible projection test, with no expanded matrix; no genuine runtime measured.

Next: use the explicit transvection obstruction to search for an origin-sensitive or all-coset test, not additional coordinate-only sampling. For genuine pairing, source grouping of the noncoordinate origin edges and the actual level are still missing.
