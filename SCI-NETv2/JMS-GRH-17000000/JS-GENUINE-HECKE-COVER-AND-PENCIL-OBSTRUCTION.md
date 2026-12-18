# JShackleford CMIE: Hecke annihilator covers and their pencil obstruction

This follows the [digit-budget checkpoint](JS-GENUINE-HECKE-DIGIT-BUDGET-ANNIHILATION.md). Two facts sharpen the next mode of attack: a sufficient covering bound when origin shallow planes descend to a small field, and a family over the full residue field for which no argument using the existing linear annihilator slots can work.

## A cover when the planes descend

Let V be k-dimensional over F_q and the retained plane L and each competitor S_i have dimension d, with S_i ≠ L. Sample a uniform linear functional f conditioned on f|L≠0. Write b=dim(L+S_i)−d≥1. The probability that f annihilates S_i is exactly

    (q^(k-d) − q^(k-d-b))/(q^k − q^(k-d))
      = q^(−d) (1−q^(−b))/(1−q^(−d)) ≥ q^(−d)(1−1/q).

Indeed the excluded functionals in Ann(S_i) are exactly Ann(S_i+L). With M competitors and K independent choices, the probability that at least one competitor is missed is at most M exp(−K q^(−d)(1−1/q)). If this is less than one, a cover exists. A purely integer sufficient condition, using M≤q^(kd) (count ordered spanning d-tuples) and h=ceil(log2 q), is

    K(q−1) ≥ q^(d+1)(kd h + 1).

Under this condition the miss probability is <1 since exp(−x)≤2^(−x) for x≥0. The argument is probabilistic existence, not a claim that we found or listed those functionals.

For the normalized Hecke block, use only the parity whose shallow dimension is d=min(r,k−r). If its planes in a common chart are defined over the same F_q, transport the covering functionals along the known injective residue embeddings, allocating no more than s_p(a) per letter; use identities elsewhere. This gives K=(N/2)s_p(a) slots available, with no need to know the exact fiber size. Importantly, the scalar norm to F_(p²) in the single-term checkpoint is **not** a descent of these planes. The available residue field before transport is F_(p^N); a smaller common field needs a separate argument.

## Obstruction to using only the full residue field

Choose a pencil of d-planes containing a fixed (d−1)-plane A and contained in a fixed (d+1)-plane B. The planes are the q+1 lines in B/A. Fix L as the retained plane and include the other q as competitors. A functional that kills one competitor and not L must vanish on A and induce a nonzero functional on B/A. Its kernel is exactly one line, so it cannot kill a second competitor. The annihilator planes at odd letters form the dual pencil: incidence reverses, and the same argument applies there. Scalar extension and the injective letter embeddings do not remove this obstruction. Thus the current product-of-linear-annihilators method needs at least q slots for this family across both parities, even with grouping. This does not prove the actual block contains the pencil, or rule out another polynomial projection or noncancellation argument.

## Exact checks and application to the seed

Checked 1,780 line and hyperplane counts for q=2,3,5 and ambient dimensions 2–4 against the formula. At the marked seed p=535919, the e=5 orbit length is N=25549994766635253053091439812009787392. As an illustrative exact-integer calculation, with one slot per letter, if the parity planes descended to F_(p²), the sufficient test holds for d=1 up to k=1140506865664109576620476, d=2 up to k=1985498665576, and d=3 up to k=4 (which cannot be the minimum parity dimension three). These comparisons assume descent, not verified data. Over F_(p^N), merely applying an all-planes bound fails. For example, to defeat the pencil by slot count alone would require s_p(a)≥p^N/N.

**Next mode of attack:** test whether actual basis-change residues in a common chart descend, or whether the genuine fiber avoids large pencils or can be bounded by global arithmetic. Distinguish these from a generic bound on the full finite Grassmannian. No claim of actual noncancellation, improved grid bound, Lean replay, or independent RH proof.
