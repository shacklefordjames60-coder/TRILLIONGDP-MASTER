# M0.202 — Local logarithmic derivative obstruction
Creator / Originator: James Marcelle Shackelford | TrillionGDP (attribution only).
NOT_CERTIFIED. Authorization disabled. No actual xi workload.

For h=sigma-1/2>0, v=t-gamma, and hypothetical reflected zeros
1/2 +/- delta + i gamma with delta>=0, the real contribution is
2h(h^2+v^2-delta^2)/(((h-delta)^2+v^2)((h+delta)^2+v^2)).
It is negative exactly inside h^2+v^2<delta^2, off poles.
For h != delta its integral over all real v is
pi*(sign(h-delta)+sign(h+delta)), nonnegative even in the presence
of negative pointwise contributions. This is a single-pair integral;
no interchange with the infinite zero sum is asserted.

If rho is a right-half-strip zero of multiplicity m, xi'/xi=m/(s-rho)+g(s)
with g holomorphic in a sufficiently small disk. Suppose |Re g|<=B there,
radius r>0. Let delta=Re rho-1/2 and eps=min(delta/2,r/2,m/(2(B+1))).
At s=rho-eps the real logarithmic derivative is <=-m/eps+B<0.
This proves local obstruction for any hypothetical off-line zero.
The implemented witness requires externally supplied premises; it does
not find actual zeros or validate g bounds.

The Euler-product logarithmic derivative converges absolutely for sigma>1,
not throughout the critical strip. A minimum-principle argument for the
real part inside the strip must account for unknown poles; assuming their
absence is circular. The unresolved theorem is unconditional pointwise
nonnegativity in the right half-strip, not its finite or averaged variants.
See Sondow and Dumitrescu https://arxiv.org/abs/1005.1104 .

Regression: 191 tests, 189 passes, 2 historical expected failures, no
unexpected failures. No Lean build, independent review, gate approval,
universal RH or GRH proof, or certified artifacts.
