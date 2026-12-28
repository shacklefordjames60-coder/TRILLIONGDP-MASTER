# JS — higher-depth cyclic separator with exact truncated Smith witness and scope obstruction

Dec 27 21:30 ET. Extends f97244099443037c44079d6badfb275fd42b8273 (cyclic all-coset separator), using the same candidate marked orbit and source interface. Source-dependent mathematical result; no full genuine weighted determinant, fresh Lean replay, or independent RH proof. Reconstructed benchmark remains 1048.26974 vs 2.

## 1. Lift all-coset isolation to arbitrary finite depth within the degree budget

Work over the unramified valuation ring of the candidate completion, with uniformizer p (the source field is unramified at p, and its conjugate embeddings land in the same unramified completed extension). The lifted separator S is a polynomial over this ring (identity chart uses integer coefficients, other charts use an invertible integral lift of the required change of variables). The reductions from the previous checkpoint hold in the residue field. Write D_p for the diagonal depthPower substitution: on each variable marked deep it multiplies by p, otherwise leaves it unchanged. It acts multiplicatively on polynomials of arbitrary multidegree, not merely on a fixed weight space. For every coset b not selected,
  D_p L(beta_b^-1) S is coefficientwise divisible by p.
Indeed its depth-zero part vanishes mod p by the separator identity and every positive-depth term picks up p. For the selected coset b0 the same polynomial has a nonzero mod-p constant-in-deep-variables restriction, hence is primitive (some unit coefficient).

Set J>=1 and use S^J. On all unwanted cosets the lifted polynomial is now divisible by p^J. On the selected coset it remains primitive after D_p. Fix degree a in each letter by taking extra input R of multidegree b=a-J*d_sep in every even letter, and a in every odd letter, requiring b>=0. Rotate R by L(beta_b0) if the chosen terminal is not the identity chart. For the transpose edge sum the unwanted outputs of S^J R vanish modulo p^J, including after invertible origin transports. The selected output is
  L(g) [ (D_p L(beta_b0^-1) S)^J * D_p R ].
Multiplication by the primitive polynomial is a split injection of the finite free coefficient modules over the DVR: its reduction is injective over the residue field because the polynomial ring is a domain, hence has a maximal minor that is a unit. The same is true of the original S^J input multiplication. Thus on the selected subspace its Smith factors are exactly p^depth(R) before truncation. With the previous regular graph perfect matching, separate termini yield disjoint matched origin outputs modulo p^J; no unwanted coset contributions can interfere. This gives an actual conditional lower bound on the length of the image modulo p^J, without assuming positivity/noncancellation of the whole global weighted determinant.

Let U=number of source classes, W=full weight dimension. For one even and one odd residual letter define
  A_b(z)=sum_(d=0..b) binom(d+k-r-1,k-r-1) binom(b-d+r-1,r-1) z^d,
  B_a(z)=sum_(d=0..a) binom(d+r-1,r-1) binom(a-d+k-r-1,k-r-1) z^d.
With h=T/2, F(z)=[A_b(z) B_a(z)]^h. The count of residual monomials of depth d is [z^d]F. The matching witness implies
  length(im(H mod p^J)) >= U * sum_(d=0..J-1) (J-d) [z^d]F,
and equivalently truncated colength <= U*[W*J - sum_(d<J)(J-d)[z^d]F].
Here length is measured over the unramified DVR; extension of scalars preserves the displayed uniformizer valuations. One may compute the first J coefficients by truncating each multiplication and exponentiating in O(J² log h) scalar operations, avoiding an expanded tensor. This is a symbolic bound with a verified input-output structure; it is not a measured actual Smith computation.

## 2. Why simply raising the separator cannot close the global loss budget

This method pays J*d_sep even-degree budget, so J<=a/d_sep. Pick a single deep variable in each odd letter (r>=1). For uniform degree-a compositions in k variables, the fraction for which its exponent is <J is at most
  J * binom(a+k-2,k-2) / binom(a+k-1,k-1)
= J*(k-1)/(a+k-1) <= kJ/a.
Every residual monomial with total depth <J must pass this condition in EACH of the h odd letters. Thus the fraction of residual tensor monomials contributing any positive length is at most
  (kJ/a)^h <= (k/d_sep)^h <= (p²-1)^(-h),
since 1+r(k-r)>=k for 1<=r<k and d_sep=(1+r(k-r))(p^(2r)-1). The residual space is no larger than the full weight space. Consequently the LOWER BOUND offered by this direct power construction can certify only a tiny fraction of the full WJ image length. This is an obstruction to using the ONE uniform separator power as the sole global loss certificate, NOT an upper bound on actual Hecke rank or actual image length. At J=1 this remains consistent with the near-full single-depth-zero rank witness of the previous checkpoint: depth-zero space itself can be tiny.

For the real candidate p=535919 and huge h the factor (p²-1)^(-h) is extremely small. No realistic proof completion percentage follows. A useful next mode is to preserve separation relative to differing depth budgets instead of demanding all terms vanish to the same global cutoff J. In the pinned source this points to deepOrder and the primitive vanishing-ideal/edge-pairing mechanism, or constructing compatible low-multiplicity local factors covering disjoint faces at each depth. Do not spend further runs optimizing this uniform power alone.

Validation: 1,260 exact p-power evaluations across precisions 3^1..3^5 in an unramified degree-four model, with lifted chart inputs and p perturbations; all nonselected powers vanish modulo p^J and chosen unit remains a unit. 10,200 exact stars-and-bars inequalities and 900 exact depth-distribution coefficient totals, no discrepancies. Fixture checks validate arithmetic and the source-shaped polynomial interface, not actual global source-level matrices. Reuse: truncated image certificates using primitive multiplication, finite-field/Hensel separation and truncated generating series; no genuine-data runtime claim.
