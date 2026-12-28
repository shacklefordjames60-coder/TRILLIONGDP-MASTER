# JS — layer-resolved primitive pairing colength budget

Dec 28 00:30 ET. Redirects from 58e3ab7b8e80d6aa781fe92d4cce170984cd5caf (scope obstruction for a one-separator witness) to the aggregate proof interface. New general DVR inequality and exact source mapping; no genuine source residual/defect dimensions, formal replay, or independent RH proof. Separate reconstructed benchmark remains 1048.26974 vs 2.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean: exists_finset_card_le_smul_top_le_sup_span, card_add_card_le_mul_finrank, exists_isEdgeCondition, IsEdgeCondition.exists_finset_smul_top_le_range_sup_span, exists_colengthDvd_range_pairingMap_mul_edgeRestriction. This is not a claim that the pinned formal theorem was modified or replayed.

## 1. Keep the auxiliary elementary divisors instead of charging m per exception

Let R be DVR, uniformizer pi; target L=R^n. Let Q:R^n -> R^b be split injective with left inverse, A:R^b -> L, B:R^n -> R^b, and AB=pi^e I mod pi^u, where u>e (a unit scalar factor is immaterial). This is exactly the structure of the source primitive near-inverse lemma. Choose a complement to im Q. Smith-decompose the projection of B to that complement, so
  im Q + im B = im Q + sum_i R pi^s_i v_i,
with v_i a subset of an integral basis of the complement, s_i nonnegative or infinity for an absent/zero factor. Set G=im(AQ)+sum_(s_i<=e) R pi^s_i A v_i. Then
  pi^e L <= G + pi^(e+1)L
because AB is pi^e times identity modulo pi^(e+1), and discarded terms have s_i>e. Nakayama gives pi^e L<=G. Crucially the generators retain their original pi^s_i weights. The source instead unweights exceptional generators and charges the full truncation length for each.

For m>=0 define C_m(F)=length(L/(im F + pi^m L)) for a square matrix F. Adding one generator pi^s_i A v_i to the image modulo pi^m can reduce colength by at most max(0,m-s_i). This follows because its cyclic span is an image of R/(pi^max(0,m-s_i)). Since C_m(G)<=n min(m,e), telescoping gives the general inequality
  C_m(AQ) <= n min(m,e) + sum_(s_i<=e) max(0,m-s_i).
Also cap by n m. No nonsingularity assumption. Relative to the unweighted source bound e n + m #exceptions, this discounts each positive auxiliary slope and drops all slopes beyond e (rather than retaining slopes through u). The additional precision above e is needed only for Nakayama, not for counting exception generators. The improved bound is always no worse when both are computed from the same decomposition, but can equal the original if every contributing slope is zero.

## 2. Layer dimension certificate independent of full global pairing

Suppose Q and B have image in a repeated edge-condition lattice C_edge^X inside R^b, with each local edge space of dimension W. For j>=0 write
  C_edge(j)={h:pi^j h in C_edge}, S_j=image(C_edge(j) in F^W),
  d_j=dim_F S_j.
Each Q column and all v_i with s_i<=j reduce into S_j on every edge. Since Q is split and v_i are complement-basis vectors, their reductions are independent, so
  n + #{i:s_i<=j} <= |X| d_j.
The layer identity sum_(s_i<=e)(m-s_i)_+ = sum_(j=0..m-1) #{i:s_i<=min(j,e)} gives
  C_m(AQ) <= n min(m,e)+sum_(j=0..m-1) (|X| d_min(j,e)-n).
This bound is conditional on the exact smaller lifting dimensions d_j, not merely dimension of the source residue defect space. Since d_j nondecreasing, compute j=0..min(m-1,e), then repeat the last value as needed (no loop through huge m). The source single dimension bound |X| dim S <= (1+theta)n applies to every j below the condition precision, so the old theta*m penalty is still an upper bound; strictly smaller d_j would reduce it. We do not assert they are smaller without actual lifting information.

For the actual source C_edge is explicitly T.defectConditions at ideal (w^c) for c=5 N c0, c0=multinomialExponent(k). Collect the forbidden coefficients of the relevant Levi translates in a local R-linear constraint matrix F, so C_edge=ker(F mod w^c). For any finite spanning row collection with the same constraint lattice, if its Smith valuations are lambda_l (including infinity), then
  d_j = #{l:lambda_l >= c-j}
for 0<=j<c, in a DVR with w the uniformizer. Proof: Smith change of basis is integral; a coordinate is unconstrained modulo w exactly when its coefficient valuation already meets c-j. For other discrete extensions replace c,e,m by their valuations in pi units. The required data are local defect-lifting ranks, shared across global classes; global edge transitions need not be enumerated to obtain this part of the bound. Computing all source constraint rows is still an unresolved task; a certified spanning reduction or aggregate inequality is preferable to materializing the full matrix. Using merely F mod w recovers only the least restrictive residue information and cannot establish the smaller d_j.

## 3. Incorporate the two endpoint lattice losses

For square integral F,G, C_m(FG)<=C_m(F)+C_m(G), since on L/(pi^m) the kernel of FG maps into ker F and has kernel ker G. Thus the original factorization d'^T*(AQ)*d gives
  C_m(d'^T AQ d) <= C_m(d')+C_m(d)+C_m(AQ).
This retains the actual truncated endpoint lengths rather than always their full determinants. In source w-units e=4 N c0 (because near scalar p^(2Nc0)=w^(4Nc0)), u=c-1=5Nc0-1>e from Nc0>=2. A p^m truncation corresponds to w^(2m). Divide the w-length bound by 2 for the normalized p-length accounting; actual source valuation extensions need their corresponding factor. Endpoints and primitive averaging remain conditional on the same pinned pairing and admissible data. This identifies a precise sharper aggregate certificate without changing the formal source result or the previously reconstructed numerical benchmark.

## 4. Exact test and computational consequences

1,141,920 finite integer matrix/precision cases with p=2,3, Q=[I;0], A=[diag(p^x,p^y),I], B chosen so AB=p^e I exactly, e=0..4, x,y=0..5 and m=1..8. Direct two-by-two Smith arithmetic for the projected B and AQ verifies the weighted inequality. 3,425,760 layered dimension comparisons also pass, using a containing diagonal condition lattice built from the row valuations of projected B and cap e+2. Weighted bound strictly improves the unweighted budget in 899,529 cases, and after capping both by 2m, in 103,095 cases. Layered dimension upper bound is strictly smaller than the unweighted budget in 867,549 cases before the ambient cap. Example p=2,e=1, AQ=diag(2,4), projected B=diag(0,2), m=2: actual 3, weighted and layer upper 3, old unweighted 4. These are near-inverse model fixtures, not recovered source data or an RH certificate.

Reusable: valuation-aware low-rank correction, shared local lifting profiles, and truncated lattice product bounds. The scalar layer recombination needs O(min(m,e+1)) additions after local ranks are known, instead of full global matrix elimination; computing local Smith slopes itself is not free and has no measured actual runtime. Next investigate the source Levi translates/defect condition row module, aiming for an aggregate rank bound or an exact local lifting obstruction rather than another small isolated edge witness.
