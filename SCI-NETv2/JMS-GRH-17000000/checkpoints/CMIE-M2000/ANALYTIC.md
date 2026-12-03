# JMS-GRH-17000000 / CMIE-01 — M0.1752–M0.2000
Originator: James Marcelle Shackelford / TrillionGDP. Conditional producer-side research; not certified.

## Premises and scope
The inherited inverse-zero representation consists of x_j=16/t_j^2, a conjugation-symmetric multiset of nonzero nodes, with finite absolute mass S, accumulating only at 0. Real nodes are in (0,1), and Re x_j>0 for all nodes. The height-104 completeness and 112 known positive ordinates are inherited, not freshly replayed. Write D(k,r)=sum_j x_j^(k+1)(1-x_j)^r. M0.1751's 15 manifest entries and 14 tests were replayed successfully.

## Rational-ray reduction
For positive integers p,q, let y_j=x_j^q(1-x_j)^p. The rational-ray sequence is D(nq,np)=sum_j x_j y_j^n. The maximum of v^q(1-v)^p on [0,1] is B(p,q)=q^q p^p/(p+q)^(p+q), by logarithmic differentiation. If all nodes are real, D(nq,np)>0 and |D(nq,np)|<=S B(p,q)^n.

Conversely suppose a nonreal node x exists. Put v=|x| (in (0,1) under the inherited scope) and s=(1-v)/v. Since |1-x|>1-v, the score |x| |1-x|^s strictly exceeds the maximum of u(1-u)^s over real u in [0,1]. This strict gap persists on an open positive slope interval I by continuity of the maximum formula. On any compact subinterval of I, the scores of nodes sufficiently close to zero tend uniformly to zero (|1-x|<=1+|x|). Thus only finitely many nodes can attain the maximum there, and the maximum exceeds the real envelope.

For different conjugacy classes, the functions log|x|+s log|1-x| are distinct affine functions: equality of both moduli determines the real part and the absolute imaginary part of x. Remove their finitely many intersection slopes. On a nonempty open subinterval there is a unique maximizing conjugate pair (multiplicities equal). Choose positive integers q and p with p/q in this interval such that q arg(x)+p arg(1-x) is not a multiple of 2 pi. This is possible by taking q large so that at least two consecutive p are available; their angles differ by arg(1-x), which is nonzero modulo 2 pi. The ray has a uniform strict spectral gap against all other nodes, by discreteness and absolute summability. If M=|y| and phi=arg(y),

D(nq,np)/M^n = 2m |x| cos(arg(x)+n phi)+O(eta^n), 0<=eta<1.

The cosine has Cesaro mean zero, since exp(i phi) != 1. Its Cesaro mean square is 1/2 unless exp(2i phi)=1, in which case it is cos(arg(x))^2>0 by Re x>0. Therefore there is an epsilon>0 for which cos(arg(x)+n phi)<-epsilon infinitely often (otherwise the zero mean and positive mean square contradict each other; use |cos|<=1). The exponential error tends to zero, so D(nq,np)<0 infinitely often. This proves equivalence of real spectral support and eventual positivity on every positive rational ray (it suffices to use reduced p,q, since a nonreduced ray is a subsequence of its reduced ray). It also proves equivalence to the exponential-envelope condition limsup |D(nq,np)|^(1/n)<=B(p,q) for every p,q. Indeed the same nonresonant ray has limsup=M>B(p,q). These reductions do not prove eventual positivity or the envelope for the actual Hecke-23 sequence.

## Exact negative control
Use t=105+i/2 and its conjugate, known real t=5, and any further real nodes of total mass <=1/25. This is synthetic. Exact rational score comparisons exceed the real envelope for slopes 686,687,688,689,690. For p=686, q=1, n=108347, normalize by B^n and compute x*(y/B)^n with outward-rounded 192-bit dyadic interval multiplication. The pair upper bound plus the conservative positive contributions 1/100 (known node) and 1/25 (real tail) is below -0.18. The known node bound follows from its ray weight <B/2 and n>=7. The actual normalized upper bound is in ray-results.json. No synthetic zero is an actual Hecke zero. All 8 tests passed.

## Unresolved
No fresh contour, root refinement, or actual-ray asymptotic estimate. No Lean compilation or independent gate approval. The requested positions are workstream dispositions, not individually proved theorems.
