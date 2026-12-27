# JShackleford / Miles — integrated edge-spectrum loss and precision screen
2026-12-27 10:00 ET. Exact symbolic lower diagnostic for the source's local edge factorization, not a global upper certificate, instantiated Hecke pairing or independent RH proof.

Predecessor 9fd88b9b65df8e1669ca82b3bd8093d9ad0c4c07. Pinned source lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, HeckeEdges.lean h_edge and isOntoUpToColength_scaledHeckeOperator_of_frobeniusCycle. The latter gives the upstream upper allowance (3c+theta*j)*dimension, with c=Nn(P^(-2r)+r^2/(kP)), under its full hypotheses.

## Integrate the cumulative spectrum before bounding
For N even, 1<=r<k, D=Nk/2, M=binom(n+k-1,k-1)^N, set
 K = [binom(n+r-1,r-1) binom(n+k-r-1,k-r-1)]^(N/2).
For a fixed assignment to the D deep coordinates the number of shallow completions is at most K: reducing shallow degree from n cannot increase the number of compositions. Dropping per-letter degree caps on deep coordinates gives
 L(t) <= K binom(t-1+D,D).
This is an exact integer bound, not an asymptotic. The hockey-stick identity improves the previous endpoint-only loss bound:
 sum_{t=1}^J L(t) <= K binom(J+D,D+1).
With Q the actual Gaussian parahoric coset count, subadditivity of image length over the edges gives
 C_J(A)/dim >= max(0,J-Q K binom(J+D,D+1)/M).
The correction is only (J+D)/(D+1) times the endpoint-count bound rather than J times it. For J much larger than D, the integrated correction is about 1/(D+1) as large at fixed J. This does not infer a determinant from isolated edges. It holds over a discrete coefficient realization using p-normalized length.

## Rank-three fixture
Use the *abstract* previous grid parameters P=5, N=400, k=3, r=1, n=5^100, q=5^400. D=600, K=(n+1)^200, M=((n+1)(n+2)/2)^400, Q=q^2+q+1. No class list or edge transport is assumed. For J=floor(16.38*n) exact integer evaluation gives C_J(A)/(n*dim) >= 16.347678 (rounded down to six decimals).
The previous simple guaranteed lower screen was essentially 2*n per coordinate; this is over eight times that lower floor. At J=floor(16.37*n) the bound is >=16.347607*n. A 0.01*n grid between 16.20 and 16.50 selected 16.38*n, without asserting global optimization. The source upper allowance is 128*n+theta*J in this fixture (3c=128*n). Thus this is not a contradiction of the upstream theorem or of a genuine weight-dependent global budget. It rules out a very-low-loss strategy in this fixture, not RH.

## Reproducibility and next action
240 exact depth profiles (2<=k<=5, 1<=r<=floor(k/2), 1<=n<=10, N=2,4,6,8); 6,840 cumulative comparisons and 6,840 integrated comparisons all passed. 31 exact big-integer grid comparisons. To reproduce grid, let B=Q*K, F=(D+1)!, J=floor(x*n/100), U=product_{i=0}^D (J+i). Compute floor(10^6*(J*M*F-B*U)/(n*M*F)), clipped at zero, for x=1620..1650. Only 601 multiplicative terms per grid point instead of materializing the depth polynomial, whose degree is Nn. No timing on genuine data.
The separate reconstructed benchmark stays 1048.26974 versus 2. Lower diagnostics cannot establish the necessary upper inequality; stop iterating this lower-only approach. Next prioritize an independent upper certificate or an explicit source-level witness construction with admissible parameters, class representatives, origin/terminus transports and residual coefficients. Any use of the source's full theorem remains upstream-dependent. No fresh Lean replay or independent RH proof.
