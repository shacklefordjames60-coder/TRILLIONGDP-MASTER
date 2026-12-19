# JShackleford CMIE: sharpen the small-block moment gate using support size

Refines the [unweighted return-moment gate](JS-GENUINE-HECKE-BLOCK-RETURN-MOMENT-GATE.md). For one terminus, let D be the sum of incoming multiplicities, R their sum of squares, and V≥2 a certified upper bound for the number of origin classes they occupy. Pad to V entries with zeros. For t≥ceil(D/V), if an entry is at least t and t≤D, then

    R >= t² + (V−1−r)u² + r(u+1)²,
    u=floor((D−t)/(V−1)), r=(D−t) mod (V−1).

Proof: for a fixed distinguished entry x, the squares of the rest are minimized by distributing D−x as evenly as possible. An exchange of one unit from an entry at least two larger reduces the sum of squares. As x rises by one, the balanced remainder loses 2 ceil((D−x)/(V−1))−1 in squared mass and the distinguished square gains 2x+1. The total minimum is nondecreasing for x≥ceil(D/V). Thus use the threshold t=B+1: an R below the displayed integer certifies all multiplicities ≤B. A threshold above D is already impossible; V=1 is trivial. If B<ceil(D/V), the desired cap is impossible regardless of R.

Against 4,096 six-entry model rows with counts 0..3, 11,749 applicable threshold checks passed; in 571 model comparisons this verified a cap not verified by the earlier R−D gate. These are checks of the inequality, not a measured count for the actual marked case. A certified V and R for that row remain missing; no new overall bound or independent proof.