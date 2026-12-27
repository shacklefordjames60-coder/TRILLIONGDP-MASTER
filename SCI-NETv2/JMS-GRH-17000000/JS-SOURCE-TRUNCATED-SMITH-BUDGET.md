# JS — truncated Smith budget for the source edge pairing

Status: mathematical lemma and source-dependent proposed substitution, not a Lean replay, not a computed principal-level Hecke matrix, not an independent RH proof. Reconstructed benchmark remains 1048.26974 versus target 2.

Pinned upstream: lsernau/grh-lean at 72fead102f663d5c7a407964a13dc0cf9d977207.
* grh/src/New/UpperBound/Divisibility/HeckeEdges.lean (blob a51b9244899ca040b5b62a64dd2006f0fabeba44), isOntoUpToColength_scaledHeckeOperator_of_frobeniusCycle.
* grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean (blob c7a66dabe124dd7e8305815c509da7f642f4e8ec), exists_colengthDvd_range_pairingMap_mul_edgeRestriction.
* grh/src/New/Reduction/Lattices/Colength.lean, ColengthDvd, ColengthDvd.comp, ColengthDvd.of_det_dvd.

## Source dependency identified

HeckeEdges constructs abstract edge coordinates C using class representatives integral above p, rational parts gamma, origin basis changes g and parahoric cosets beta. It uses level freeness to prove origin/coset injectivity and hence surjectivity. Its weight decomposition splits the marked orbit into tensor symmetric powers and an integral invertible off-orbit factor. The actual operator intertwines with the edge operator; elementary_divisors is the upstream theorem. No concrete class representatives, weighted matrix, or pairings for the separate finite-rank candidate have been produced.

The source factors the weighted pairing matrix as dPrime^T B d, where B = pairingMap(u,b,QPrime) Q. It constructs a set of s additional vectors such that p^c2 O^d0 is contained in im B + span(s), with c2=2N*c0, c0=multinomialExponent(k); s <= theta*d0; d0=|V|*|Exponents|. End determinant product divides p^L, L=|V| floor(c_div*|Exponents|). The current source exponent is L+c2*d0+j*s, then enlarged to (3*c_div+theta*j)*d0.

## Lemma: truncate only the genuinely exceptional directions

Let O be a valuation domain, p nonzero nonunit, B a square d0 by d0 matrix admitting Smith diagonal t_i, and suppose p^c O^d0 <= im B + span of s vectors. Put b=min(s,d0). Then at most s diagonal entries have valuation strictly larger than v(p^c), including zero (valuation infinity).

Proof: transform the s generators by the invertible left Smith factor. If h>s bad coordinates existed, the projected h by s matrix of generators has a nonzero left annihilator over the fraction field. Divide that row by a coefficient of minimal valuation to obtain a row over O with at least one unit coefficient. The row annihilates the projected generators. All products with the bad diagonal entries belong to p^c times the maximal ideal, including zero. But p^c times the coordinate vector at a unit coefficient belongs to the assumed image plus span and has row evaluation p^c times a unit. Contradiction.

For each Smith coordinate choose t_i or p^j, whichever divides the other, choosing p^j when t_i=0. This produces a square matrix with image in im B+p^j O^d0. Its determinant divides p^[(d0-b) min(c,j)+bj]: every good entry divides p^min(c,j), every other entry divides p^j. Thus ColengthDvd holds by the source's determinant lemma. No discrete valuation assumption needed; this uses finite Smith normal form and divisibility totality, not a rounded real valuation.

Apply ColengthDvd.comp to the two integral end maps with their determinant witnesses; then compare with the trivial p^j lattice. The refined exponent is at most

  min(j*d0, L + (d0-b)*min(c2,j) + b*j).

For j>=c2 this is bounded by min(j, c_div+c2+theta*(j-c2))*d0, replacing 3*c_div+theta*j. It saves the padded 2*c_div-c2 and avoids charging c2 again to each exceptional direction. For j<c2 the generic cap j*d0 suffices. The same weighted-to-unweighted image map used upstream is needed. Formal proof integration remains open; this is a proposed strengthening, not a claim the source has been edited or the main bound replayed.

## Exact finite arithmetic

Exhaustively enumerate every tuple of length 1..5 over slopes 0..7, c=0..6, j=0..7. Define s=count(slopes>c). Verify sum_i min(slope_i,j) <= (d0-s)*min(c,j)+s*j <= c*d0+s*j and <= j*d0. 2097088 cases, 1705248 strict improvements, 0 failures; maximum difference 30. Illustrative d0=4096, c2=4, j=10, s=64: prior central budget 17024, revised 16768, saving 256. These synthetic slope checks do not evaluate the genuine Hecke data.

## Next

Use actual size data for c0, c_div and j from the pinned source; only claim a tighter aggregate if the new term can be carried through the same end-map and global normalization obligations. A directly reusable result is a finite-rank p-adic certificate that bounds truncated Smith colength without computing every elementary divisor, for cases with a verified near-inverse and a small exceptional generator set. The independent fixed-grid reconstruction is unchanged.
