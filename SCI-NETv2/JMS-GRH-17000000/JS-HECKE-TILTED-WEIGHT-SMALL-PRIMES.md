# JShackleford CMIE: small primes under the actual tilted Hecke weights

Dec 16 Eastern. Refines the [principal-adic proof](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/632a00ba6055940d82944fcd47097d5da303d11d/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-PRINCIPAL-ADIC-PROJECTIVE-ROOT.md). The sufficient P≥4 restriction came from allowing arbitrary height increments in [1/2,1]. The *specific* increments used in the Hecke depth-to-defect step remove that restriction for q≥6.

Let s=0 be the anchor, w_s=P^s, q=P^N. Across the low-to-high root pair, the defect-weight increment is 1+2/(q−1) at the anchor, and 2w_s/(q−1) elsewhere. Consequently the increments c for depth minus defect/3 are
```
c_0 = (2q−4)/(3(q−1)),
c_s = 1−2w_s/(3(q−1))   (s>0).
```
Here 2w_s≤q since P≥2. Hence c_s≥c_0 for s>0 because c_s−c_0=(q+1−2w_s)/(3(q−1))>0. If q≥6, c_0>1/2, so w_s c_0≥2c_0>1≥c_s. The normal-coordinate substitutions therefore strictly raise weight at the origin and infinity, even for P=2 or 3. Furthermore the mixed normal weights satisfy
```
C_s = (q+1)c_s/c_0−2w_s ≥ q+1−2w_s ≥ 1.
```
These are the two places where the previous proof used P≥4. Its finite-chart error argument otherwise only needs c_s≤1 and divisibility of the error by p=w², which still hold. Thus the principal-adic least-term argument yields nonpositive defect for the tilted height at any P≥2 with q≥6 under the same valuation-domain/congruence hypotheses.

The downstream tilt conclusion in this range follows directly: if all root translates have ordinary depth plus principal order at least v₀ but some coefficient fails that lower bound with tilted depth, select a least failing tilted term over all translates. There are finitely many exponents and for each exponent a least finite integer order occurs whenever the failure set is nonempty. The new result forces its defect to be ≤0, so ordinary depth plus order is no greater than tilted depth plus order, hence <v₀, a contradiction.

Exact integer regression: 251 non-anchor increments across P∈{2,3,4,5,7,11,16}, even N=2,…,12, q≥6, after clearing the positive denominators; all met the claimed inequalities. The algebra, not the regression, establishes the general range. We do not claim a substitute for arbitrary weights at small P or for q<6.

**Faster-path decision:** use the fixed tilt the Hecke construction actually needs rather than establishing the broader arbitrary-height theorem first. Next trace the tilt deduction into the paired near-inverse and isolate the remaining colength argument. No Lean run, certified aggregate bound, or independent RH proof.

Primary source: [defect coefficients](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/RootLemma.lean#L376-L391), [tilted-depth argument](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/RootLemma.lean#L977-L1014).
