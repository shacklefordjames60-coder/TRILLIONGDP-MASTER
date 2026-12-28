# JShackleford CMIE — determinant-optimal clearing with the full pairing condition

Dec 28 noon ET. Continues 520311e2ffb68902035cdc5458fc07dbfc28418f and ceea3c55b385bddc778e0091d80b538ca68dc70c. Conditional finite DVR reduction, not actual principal-level evaluation or independent RH proof. Reconstructed benchmark 1048.26974 versus 2 unchanged.

## 1. Source requirement that must not be dropped

Pinned leanprover-community/riemann-hypothesis 7debf309b516d638efd26ab3da8f8975bae00ac5:
src/New/OneLift/TestedForms.lean, definition DenominatorLe: Lambda takes projected locally integral admissible inputs to locally integral forms AND has integral pairings with ALL all-place-integral first-variable forms (not just the smaller test-form space orthogonal to false lifts).
src/New/Congruences/FirstOrder/DenominatorBound.lean, exists_operator_det_clearingBound: the source multiplies a projection-clearing Lambda by chosenGroupOrder, explicitly to clear class-stabilizer denominators for Hermitian pairings, and checks the first variable at the conjugate place. This does not mean the factor is necessarily optimal. The class-form identity in TestedForms.lean gives a local Gram evaluation, but a complete finite lattice and stabilizer list have not been obtained.

## 2. Two-lattice optimal determinant certificate

Work conditionally over a finite discretely valued coefficient field K with valuation ring R, uniformizer pi, v(pi)=1, and compatible integral target basis L=R^d. A verified generating matrix C of projections of all admissible locally integral ambient inputs gives J=L+C R^n. As before J is a conservative enlargement; if the target L is contained in the actual input projection lattice then equality holds.

Let Q be the rectangular matrix whose rows are the functionals on the target arising by pairing against verified all-place-integral first-variable generators (conjugation taken in K BEFORE the fixed valued embedding). Assume these rows bound all such first-variable pairings over R, or form a certified upper family. This family includes all relevant integral forms, not just mainPair's false-lift-orthogonal forms. Then the permitted output lattice is
  M = L intersect {x in K^d : Qx in R^m}.
It has full rank since a large enough power of pi clears Q. The stronger source requirement is conservatively met by Lambda(J) subset M.

Set D_in = length_R(J/L), D_out = length_R(L/M). If J=U diag(pi^{-a_i}) L and M=V diag(pi^{b_i}) L with U,V unimodular, a_i,b_i>=0, then
  Lambda_opt = V diag(pi^{b_i}) diag(pi^{a_i}) U^{-1},
  v(det Lambda_opt) = sum a_i + sum b_i = D_in + D_out.
It maps J exactly to M. For every invertible Lambda with Lambda J subset M, index/volume monotonicity yields v(det Lambda)>=D_in+D_out. Thus this is exact for the verified finite source lattices, conservative for enlargements. The projection-only optimum D_in is not enough when M is smaller than L.

The output index comes from a valuation Smith decomposition of Q: if its nonzero slopes are s_i, then D_out=sum max(0,-s_i); zero rows or columns impose no condition. In actual fixed embeddings the row module needs correct conjugate-place integrality. For target rank d, source rank r and ramification e, a sufficient local determinant budget is beta >= (D_in+D_out) log(l)/(e*d*r). This does NOT prove the source's finite presentation or the all-embeddings/m-fold twist assertions.

## 3. Alternative to a uniform scalar stabilizer factor

The source uses N=chosenGroupOrder to clear the class denominators via classAut divisibility. If the finite class list and divisibility conditions are certified, replace the global multiplier by the prime-local maximal stabilizer valuation (or the lcm of stabilizer orders) for the same pairing-integrality argument; this is never larger than v_l(N). A sharper route is the dual-pairing matrix Q above, which may retain directions already integral even when other directions have denominators.

If only pi^b_max is known to clear the pairings uniformly, it gives a sufficient D_in+d*b_max; the exact output index is never larger and can save up to (d-1)*b_max when only one direction needs clearing. This is a possible saving relative to the uniform-scalar certificate, not a numerical improvement to the actual clearingBound or to the independent proof.

## 4. Exact finite arithmetic replay

For p=2,3,5,13, input exponents a,b and output c,d in 0..3, triangular shears u,v in -2..2, take U=[[1,u],[0,1]], V=[[1,0],[v,1]], J=U diag(p^-a,p^-b)R^2, Q=diag(p^-c,p^-d)V^-1. Compute Lambda=V diag(p^(a+c),p^(b+d))U^-1. Use scaled integer matrices to verify that Lambda maps the two input generators to integral vectors, Q Lambda on those generators is the identity, and det Lambda=p^(a+b+c+d).
25,600 exact fixtures, 230,400 component/determinant checks, zero mismatches; 19,200 fixtures strictly improve on the input-optimal operator followed by uniform output scalar p^max(c,d). Maximum saved exponent in these rank-two fixtures is 3. Illustrative rank-two construction, not a source class or actual Hecke matrix.

This eliminates the need to enumerate candidate clearing matrices when both input and dual lattices are known. Rectangular valuation elimination gives a polynomial arithmetic procedure (roughly cubic for square dense matrices; no measured genuine-data timing). It is reusable in arithmetic lattice and Hermitian dual certification.

Next smallest data: certify actual local projected-generator matrix C and all-place pairing functionals Q in compatible basis, or establish a smaller sufficient Q via point-form/Gram coordinates and stabilizer orders. Compare the determinant sum with the genuine source budget only then. The rank-one mainPair bound still needs separate verification; genuine Hecke pairing and independent proof remain unresolved.
