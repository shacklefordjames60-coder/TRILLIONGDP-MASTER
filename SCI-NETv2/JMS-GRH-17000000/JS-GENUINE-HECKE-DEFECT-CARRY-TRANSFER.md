# JShackleford exact cyclic carry transfer for the defect count

Status: symbolic reduction of the genuine source inequalities. Recurrence and closure verified on finite test vectors, not a run at the genuine sizes or an independent RH proof.

Use the [source defect-weight formula](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/UpperBound/ElementaryDivisors/DefectCount.lean#L518-L547) to count the [exact-degree candidate monomials](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/commit/f79578ff13901b759fdf2502ba217375f94a9abb). For each simple root b, write d_i=(-1)^i(α(b+1,i)−α(b,i)) with even letters numbered even, f_i = sum_j P^j d_(i+j)/(P^N−1) cyclically, and z_i=ceil(f_i). The source inequality has the form α(v,i)+f_i≤h with integer h, exactly equivalent to α(v,i)+z_i≤h. The rotating geometric sum gives P f_(i+1)=f_i+d_i, hence
    z_(i+1)=ceil((z_i+d_i)/P).
Indeed taking the ceiling before division by a positive integer does not change the final ceiling.

The recurrence alone can have a second cyclic solution. For exact counting, at each root exclude paths for which all remainders R_i=P z_(i+1)−z_i−d_i equal P−1. Proof: unrolling the difference from the real cycle gives z_i−f_i as a cyclic geometric combination of R_i/(P^N−1), so it lies in [0,1]. If one difference hits 1, all remainders are P−1 and every difference is 1. Otherwise every difference lies in [0,1), so the integer path is exactly ceil(f_i). Thus the allowed path is unique for each monomial, including the boundary when all f_i are integers.

Count by retaining one integer carry per simple root for each letter, and one flag per root recording whether a remainder less than P−1 has appeared. Choose only degree-n nonnegative α at each letter, enforce its current α(v,i)+z_i≤h and update the carries, then close against the starting state and require every flag. This replaces the global geometric weights and avoids a q-sized denominator in each state update. It does not remove the degree-n range: |f_i|≤n/(P−1). The joint state space still grows quickly with n and k; a state compression or a rigorous aggregate estimate is needed at genuine sizes.

Finite replay: all d vectors with entries −3…3 for N in {2,4}, P in {2,3,4,5}; 9,800 exact comparisons with the geometric formula. The extra all-maximal-remainder cycle occurred for 228 vectors; excluding it left exactly the correct solution in every test.
