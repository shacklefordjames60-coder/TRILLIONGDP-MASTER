# JShackleford Phase VIII: first sourced exceptional-place test

## The missing lemma (still open in CMIE)

Fix sufficiently small alpha>0 and a prime d in the admissible population of [Holtz's criterion](https://arxiv.org/html/2612.03144v1#S5). At each scale x=j^4 choose one list of genuine independent columns, and choose the two tests, terminal pairings and common twist at each finite place using the prescribed lattices and normalization. These choices are made per scale and must not be retuned for the final endpoint T. Prove that the upper bound for the signed sum in Holtz's condition (A) holds for every T, with the constant allowed to depend on d and alpha. The stronger, sufficient per-scale target is R_n <= C_(d,alpha) n F, with all quantities as in §5. Separate stage- or slot-wise choices do not establish this. The finite ledger checks only a fixture, not existence of those data or the uniform estimate.

## First exact sourced exceptional-place checkpoint

Use the actual Hermitian lattice N0 from [Rubinstein equation (A.27)](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf#page=56), over O_K with K=Q(sqrt(-23)) and omega=(1+sqrt(-23))/2. This is the lattice used in the author's illustrative theta construction, not the terminal lattice of the formal proof. Let gamma=1+omega and G=[[3,gamma],[conj(gamma),3]]. The identities omega^2=omega-6 and N(gamma)=8 show det(G)=1.

Project orthogonally onto the line of e1=(1,0). The image of e2 is (gamma/3)e1. Because N(gamma)=8, gamma is a unit at both primes above 3, so v_3(gamma/3)=-1 at each, normalized with v(3)=1. No primes away from 3 are needed to clear this projector in the displayed basis. Take u=e1 and v=(-gamma,3). The exact Gram matrix on (u,v) is diag(3,3), even though the original lattice is unimodular: their span over O_K is a sublattice of index N(3)=9 and must not be treated as an ambient integral basis. This falsifies the shortcut “unimodular ambient metric implies every orthogonal projector is integral.” It does not falsify (A), which allows a controlled clearing cost. It is a line-projector verification, not a calculation of the actual twisted Hecke projection.

Executed independently using integer pairs for a+b*omega: (a,b)*(c,d)=(ac-6bd,ad+bc+bd); conjugate(a,b)=(a+b,-b). Output: {"gram":[[3,0],[0,0],[0,0],[3,0]],"crossNorm":[8,0],"detG":[1,0],"submoduleIndex":9,"projectionNumeratorCoefficients":[1,1],"projectionDenominator":3}.

## Next falsification gate and dependencies

Require a sourced tuple at an eligible exceptional prime: coefficient field/place and normalization, stage, exact common twist, both projected integral tests, ambient/saturated terminal bases, and exact or certified local valuations. Do not fill any absent quantity with zero. The appendix explicitly does not give the integral normalization for its invariant theta sums; no complete tuple was extracted from it. Use the source of [New.exists_isRegularFamily](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean) as a map, not as an independently derived CMIE result. Track its common twist, relative inverse L-value bound, and separate summed projection-denominator bound as distinct obligations. Even a failing finite sample falsifies at most the tested uniform shortcut or a specified budget on that sample; it does not automatically refute the existence of a different valid choice.

Status: EXACT_SOURCED_LATTICE_PROJECTOR_REPLAYED / ACTUAL_TWISTED_WITNESS_NOT_EXTRACTED / GLOBAL_BOUND_OPEN.
