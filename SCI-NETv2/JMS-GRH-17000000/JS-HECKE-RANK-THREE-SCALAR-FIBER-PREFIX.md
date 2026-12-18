# JShackleford CMIE: evaluate scalar history fibers by prefix sums

This is a computation shortcut for the local relaxed envelope in [the scalar-history reduction](JS-HECKE-RANK-THREE-SCALAR-HISTORY-FIBER.md), not an improvement in the numerical value of its bound.

Let [L,U] be the allowed integer a interval at fixed (x,u). After flooring the constant terms, the dimension caps are A+4Pa and B+5Pa with integers A,B. Set T=floor((A−B)/P). Then
```
sum_(a=L)^U max(0,min(A+4Pa,B+5Pa))
 = S(B,5P;L,min(U,T)) + S(A,4P;max(L,T+1),U).
S(c,s;l,r) = (r−l'+1)c + s(l'+r)(r−l'+1)/2,
  l' = max(l,ceil((1−c)/s)), evaluated as zero if r<l'.
```
The smaller affine function is B+5Pa precisely up through T; S starts at the first positive integer term. This also handles empty intervals and equal caps. Exact arithmetic agreed with direct summation in 10,800 small cases, including 938 with a crossing inside the interval.

A further analytical pass removes enumeration of x over an interval when u, y and the predecessor correction are fixed. Use x=x0+60Pj. From the preceding note, the candidates for the fiber endpoints are 0, ceil((x+Pu−n)/(3P)), K, floor(x/P), and floor(u/2). Each candidate is integer affine in j. The incoming bound max(0,ceil(n/P²+x−L0+u_prev/P)) changes expression at most once because x is an integer; inside either side, the floors of the cap constants A,B are also affine in j. The slopes of A and B in j are multiples of 60P, since their x coefficients are integers. Therefore T and ceil((1−A)/(4P)), ceil((1−B)/(5P)) are affine in j on each such part. Taking intersections of the finitely many ranges where those affine ordering and nonemptiness conditions are fixed makes each summand a quadratic polynomial in j. Sum each polynomial by the power sums for 1, j and j². This proves a finite-prefix reduction per residue class, not a claim of measured acceleration; overhead for 60P classes can be unattractive at large P.

This derivation holds for the stated relaxed local envelope. It does not evaluate the entire coupled cycle or verify a small-prime improvement. The last computed P=5,N=400 certificate is still 4310.571734… against target 2. The next mode of attack is to implement and compare the residue-class prefix sums on that instance before changing the grid. No independent RH proof or fresh Lean replay.
