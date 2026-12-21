# JShackleford–Miles checkpoint: paired determinant consistency screen

This is a necessary input check, not a new pairing evaluation or proof. It uses the [existing numerator transport checkpoint](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/2f646a43037f3281329fbc0f676716b6c8124e74/research/jms-grh-checkpoints/3501-6000/TWIST-NUMERATOR-TRANSPORT.md), not a fresh Lean replay.

Use that checkpoint's common transported bases and N_t = H_t A_t = rho_t N_1, for d > 0 and nonzero determinants. Fix two conjugate local evaluations v_+, v_- of the same normalization, with v_-(x)=v_+(conjugate(x)). In an integer-normalized common coefficient extension, write

    Q_s = v_s(det A_t) + v_s(det H_t)
        - v_s(det A_1) - v_s(det H_1),  s in {+,−}.

Then Q_s = d v_s(rho_t). Since rho_t is a ratio of c conjugate(c), it is fixed by conjugation, giving the necessary conditions Q_+ = Q_- and Q_+ divisible by d. Divisibility by d assumes values are reported in integer units of the common extension, not units with rational valuations. Zero determinants, missing precision, and incompatible basis or valuation conventions make this screen inapplicable. At a conjugation-fixed place the equality adds no information.

A failing check rejects the proposed data match before computing separate twist-factor values. A pass yields a candidate *sum* of two factor valuations, not the individual valuations or the matrix identity. It cannot reconstruct the missing determinants. Different source bases require verifying transport and conventions first. A shared error can pass; retain the exact numerator and lattice checks.

Model replay: d = 1..9, a,b = −4..4, w = −3..3. At the two components set H_1 valuations to (d+a,d+b), H_t to (3−d+b,2d+a), and N_1 to (ad+b,bd+a). Set A_1=N_1−H_1 and A_t=N_1+dw−H_t in valuation notation. The gate recovered w in all 5,103 cases. Adding d on just one side failed in every case despite each value still being divisible by d; adding one to both failed in the 4,536 cases with d>1. These are integer valuation fixtures, not measured native inputs.

No native determinant or class map was verified. Best benchmark remains 1,048.27 vs. 2; no independent proof.
