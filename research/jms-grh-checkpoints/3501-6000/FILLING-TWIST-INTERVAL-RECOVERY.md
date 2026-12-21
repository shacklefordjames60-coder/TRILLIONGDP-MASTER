# JShackleford–Miles checkpoint: recover the twist-ratio valuation range from incomplete determinant bounds

**Scope:** exact integer interval arithmetic applied to the [paired determinant consistency screen](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/1261547069ff17ed1a210a1718e085a631c091e9/research/jms-grh-checkpoints/3501-6000/FILLING-TWIST-PAIRED-DETERMINANT-CONSISTENCY.md). This does not evaluate a principal-level pairing. Conjugate-place conventions, common transported bases, and nonzero determinants remain required.

At each conjugate place, enclose Q = v(det A_t)+v(det H_t)−v(det A_1)−v(det H_1) in [L_s,U_s]. For an upper or lower bound on Q, use opposite endpoints for the subtracted terms. Where only one-sided bounds are available their unbounded sides may be kept; never turn an unknown into zero. All finite valuations must use the same integer-normalized units. The previous checkpoint forces Q_+=Q_-=d w, with d>0 and w the common integer valuation of the transported twist ratio.

Then the exact candidate set **for the interval constraints alone** is the integers in

    ceil(max(L_+,L_-)/d) ≤ w ≤ floor(min(U_+,U_-)/d).

An empty range disproves compatibility of the supplied enclosures under those hypotheses. A singleton forces w if the underlying pairing is valid; it does not prove the pairing exists or certify the operator entries. Otherwise retain every candidate. Since consecutive multiples of d are d apart, an intersected interval of width <d leaves at most one candidate, though a wider interval may also suffice. Example: d=7, intervals [−17,−9] and [−15,−8] force Q=−14 and w=−2. Two intervals can overlap without containing any multiple: [4,6] and [5,8] at d=7 exclude the transport. Keeping the intersection can resolve the candidate even where neither input can do so alone, e.g. [7,14] intersect [14,21] at d=7.

**Engineering purpose:** request certified enclosures rather than exact valuations first; only refine unresolved measurements. This is a necessary consistency test, and dependencies between the original four determinant terms can narrow the interval further. If an input determinant might be zero, this finite-valuation argument cannot rule it in or out.

Replayed against enumeration over all 163,863 pairs of integer intervals with endpoints in [−8,8] and d=1,…,7. Full agreement: 83,078 empty, 46,280 singleton, and 34,505 with multiple candidates. These are synthetic interval checks only; there are no genuine pairing inputs, and the benchmark remains 1,048.27 vs. 2.
