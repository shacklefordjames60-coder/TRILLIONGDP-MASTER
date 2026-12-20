# Local index of the pairing image after false-lift constraints

The [pinned source predicate](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/TestedForms.lean) requires orthogonality to false lifts at every eligible split place. The [comparison lemma](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/LiftVolumeHeight.lean#L667-L716) needs a denominator clearer on precisely those integral inputs. The following identity avoids first finding a basis of a constrained image, provided a finite integral presentation of those inputs is available.

Let O be a DVR, B:O^n→O^r an integral full-row-rank matrix imposing exact zero constraints, and H:O^n→O^d the integral pairing matrix. Let T be the vertical stack (B; H) with full row rank r+d. Write m(A) for the smallest valuation of a maximal minor of a full-row-rank A. Then
```
length(O^d / H(ker B)) = m(T) - m(B).
```
Indeed projection onto the first r coordinates induces the short exact sequence
```
0 → O^d / H(ker B) → O^(r+d) / im(T) → O^r / im(B) → 0.
```
The first map takes y to (0,y). An element of the middle group projecting to zero has representative (Bz,y); subtract (Bz,Hz). The kernel of the first map is exactly H(ker B). Length additivity and the Smith form description of maximal minors give the claim. No enumeration of ker B is necessary. Combined with the prior fixed-lattice normalization, with Gram matrix G this gives the unrestricted optimal clearing determinant valuation v(det G)−m(T)+m(B). Do not use that formula when the two ranks are deficient or when H is not integral in the specified coordinates without first handling the scaling.

A finite-dimensional vector-space row span has a finite generating subset, but this observation does not identify the needed split places, show that a proposed finite set covers the source family, or furnish an integral lattice presentation at a native embedding. If available, generators for the actual false-lift row span and fixed integral evaluations would be enough to apply this exact index identity.

Exact check: two rows, three columns, entries 0..3; p=2,3,5. Direct evaluation on the primitive kernel basis agreed in all 11,592 full-rank cases; 696 rank-deficient instances were excluded. No native entries, new numerical bound, or Lean replay.
