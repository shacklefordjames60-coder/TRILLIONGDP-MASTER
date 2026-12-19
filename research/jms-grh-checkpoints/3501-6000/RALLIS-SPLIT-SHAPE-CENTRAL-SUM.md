# JShackleford CMIE — sum all central shifts of a split Rallis Cartan shape

The [central-ray checkpoint](RALLIS-SPLIT-CENTRAL-RAY.md) summed the central double cosets (the shape with all Cartan exponents equal). This extends the closed expression to the entire family of central shifts of **any one** split Cartan shape. The residual sum runs over shapes, not shifts; it is still infinite in rank at least two.

## Identify the one-dimensional weight

At a conjugate split pair, write the GL_r Cartan exponents as (u_1+k,…,u_r+k), with sorted u_i, min u_i=0 and integer k. Put D=max u_i and S(k)=Σ_i max(0,−u_i−k). Let a(k) be the diagonal idele matrix supported at the chosen side, with powers of a uniformizer as these exponents. Its kept lattice at that side has index q^S(k); a coordinate x_i is integral both before and after applying the power precisely when its valuation is at least max(0,−u_i−k).

By [norm_glMultiplier_sq](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/Weil/Construction/FiniteMultiplier.lean#L947-L957) and the [split support identity](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/Weil/Construction/FiniteMultiplier.lean#L1017-L1027), the multiplier of the corresponding unitary element is q^S(k) times conjugate(χ_f(det a(k))). The determinant phase changes by conjugate(χ_f(π^r))^k, with π extended by 1 off the chosen side. The character b of the vacuum coefficient changes multiplicatively by the determinant of the central translate. Central translation bijects the right cosets of the two double cosets and multiplies their action on a fixed spherical eigenspace by its central eigenvalue λ^k. No extra index from the right-coset count is introduced.

Collecting these factors, the shifted double coset contributes the k=0 value times

    W(k) = γ^k q^(−M S(k)),
    γ = λ / ( b(det g_central) * conjugate(χ_f(π^r))^M ).

This is an equality of contributions, not division by the k=0 value; it also applies when that value vanishes. M is the ambient rank in [vacuumCoeff](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/SiegelWeil/UnramifiedSeries/VacuumCoefficients.lean#L75-L79). In the stated complex unitary normalization |γ|=q^(−Mr/2) from the modulus of χ_f and |λ|=1.

## Sum the two tails and a finite interval

For k≥0, S(k)=0. For k≤−D, S(k)=−Σ_i u_i−r k. Splitting so that no integer k is counted twice, the exact multiplier over all central shifts is

    1/(1−γ) + Σ_(k=−D)^(−1) W(k)
      + W(−D−1)/(1−(γ q^(Mr))^(−1)).

For D=0 this equals the earlier central formula. Furthermore S(k)−S(k+1)=# {i : u_i+k<0}. Thus on each interval of the middle sum between consecutive breakpoints −u_i, W(k+1)/W(k) is the fixed value γ q^(M # {i : u_i+k<0}). The middle sum may therefore be computed in at most r+1 geometric blocks, using the number of terms when a block ratio is exactly 1 rather than dividing by zero. The result is a rational expression in γ and q for each fixed shape. Complex absolute convergence of the pinned series justifies grouping; it does not justify p-adic termwise truncation.

Checked 43,008 exact arithmetic and breakpoint assertions on 2,560 rational fixtures. Next mode of attack: determine the actual unshifted Cartan shape scalars or resum them with the correct spherical transform and normalization. No genuine full local scalar, new bound, Lean replay or independent RH/GRH proof.
