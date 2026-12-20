# JShackleford interval-envelope fixed-proxy diagnostic

Status: certified orders of magnitude for this particular **upper envelope**, not lower bounds on the actual count or the Hecke operator. No change to the 1048.27 benchmark or independent proof.

I evaluated the [interval carry envelope](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/commit/9c3ad2d96ba6fb36ae0a37c1b39c8f7706b4dcae) at the established proxy rank k=3, P=5, N=400, n=5^100. For the most favorable test all defect thresholds were zero. The corresponding real source case allows nonnegative thresholds, so on the same boxes the unrounded envelope cannot be smaller with those relaxed thresholds. This is not a numerical evaluation on the actual pairing.

Partition each carry coordinate from −ceil(n/(P−1)) through +ceil(n/(P−1)) into H contiguous integer bins, with boundary offsets floor(i(2 ceil(n/(P−1))+1)/H), i=0…H. For each box pair use the two parity edge rules, four passes of adjacent-interval propagation (forward root order, updating lower and upper bounds), and the exact inclusion–exclusion coefficient of degree n. Let T be the even box matrix times the odd matrix. Compute sum_X |X| (T^200)[X,X]. In rank three r=1 the parahoric index J equals q²+q+1 and the Levi flag factor F equals q+1; multiply by JF and divide by binom(n+2,2)^400 to get the untrimmed normalized envelope used to compare to the trivial normalized cap near one.

| intervals per coordinate H | certified interval for normalized envelope |
| ---: | ---: |
| 2 | [10^616, 10^617) |
| 4 | [10^513, 10^514) |
| 6 | [10^486, 10^487) |
| 8 | [10^406, 10^407) |

Certification: edge weights computed as exact integers. After each nonnegative matrix multiplication and for each parity input, normalize mantissas to 22 decimal digits with a common power-of-ten factor per matrix; run once rounding each entry down, once rounding up. For each matrix, find the number of decimal digits of the largest entry and drop max(0,digits−22) places, retaining the dropped exponent; integer ceiling used on the upper run. Nonnegativity preserves both inequalities through binary exponentiation. Compare the final weighted traces using integer cross multiplication including JF, the tracked powers of ten, and the exact denominator. Both runs gave the same order intervals above.

Decision: discard these uniform independent-box envelopes for the full-scale route. Their majorant is too large to be useful even at zero threshold. This does not rule out less lossy joint-coordinate certificates or a genuine rank witness; it is a reason not to keep refining the same box method merely to accumulate checkpoints.
