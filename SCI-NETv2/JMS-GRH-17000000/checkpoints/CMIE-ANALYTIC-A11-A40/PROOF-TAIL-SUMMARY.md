# A11–A40 effective cubic tail — producer proof candidate

Scope: specified positive eta-product kernel, not the classical Riemann xi or all L-functions. Conditional on valid archived interval enclosures and review of the analytical derivation. No independent acceptance.

Let c=2π/√23, q=exp(-c exp u), f=2 exp(u/2) q ∏(1-q^j)(1-q^(23j)). Write L=log f. Each log-product summand has positive first derivative and negative second derivative; L'≥1/2-c exp u and L''≤-c exp u. Eta inversion gives L'(0)=0, so L'≤-c(exp u-1)≤0. Uniform local convergence justifies differentiation.

Let m(s)=∫u^(2s)f(u)du and G(s)=log[Γ(s+1)m(s)/Γ(2s+1)]. For Y=log u under the tilted probability density, gamma duplication and differentiation give G''=4 Var(Y)-ψ₁(s+1/2) and G'''=8 E[(Y-EY)^3]-ψ₂(s+1/2).

For real s≥150000 choose U by cU exp(U)=2s. Then 10<U≤s^(1/4), using c<4/3, exp(10)<22500 and exp(w)>w^6/720 for w=s^(1/4)>19. Set a=U-1/3, b=U-1/6, α=log a, β=log b. In log coordinates W(t)=-(2s+1)t-L(exp t). For t≥α, W''≥c a² exp(a)≥12s=κ (exp(-1/3)>7/10). For t≤α, W'≤-s/2; for t≤β, W'≤-s/4; for t≤log U, W'<0. The two gaps β-α and log U-β are ≥1/(6U). Writing p=e^-W and Z=∫p gives p(α)/Z≤6U exp[-s/(24U)]. On t<α, p(t)≤p(α)exp[-s(α-t)/2].

The conditional law H on t≥α has its mode τ between α and log(U+1) by L'≤-c(exp u-1). Integration by parts gives E_H[(Y-τ)W'(Y)]≤1, hence E_H[(Y-τ)^2]≤1/κ. Its mean μ_H satisfies 0≤μ_H-α≤4/29+1/√κ<1. For j=1..4, the omitted tail moment about μ_H is bounded by (24U/s)exp[-s/(24U)]≤s^-12, using (1+y)^4≤exp(4y), U≤s^(1/4), and s^(3/4)/24≥12 log s for s≥150000 (check at threshold and differentiate).

On finite intervals with W''≥κ, for centered g define h=e^W∫_α^t g e^-W, vanishing at endpoints. Then ∫g²p=∫(h'^2+W''h²)p and ∫g²p=-∫g'hp. Cauchy–Schwarz gives Var(g)≤E(g'^2)/κ. Pass to the half-line by integrable decay. Applied to Y and (Y-μ_H)^2 this yields conditional variance≤1/κ and fourth central moment≤5/κ². The conditional third absolute moment is≤√5/κ^(3/2).

For D=Y-μ_H and d=ED, the omitted moments give |d|≤s^-12, ED²≤1/(11s), E|D|³≤√5/(12s)^(3/2)+s^-12. The full third central moment is bounded in absolute value by E|D|³+3|d|ED²+2|d|³≤1/(16s^(3/2)). Use √5/12^(3/2)<7/128 and 2s^-12≤s^-3/2/128. The polygamma sum-integral bounds yield -2/s≤G''≤-5/(8s) and |G'''|≤3/(5s^(3/2)) for every real s≥150000.

For integer n≥150000 let ℓ_n=-Δ²G(n). The second difference is a double integral of G'' and its change is a triple integral of G'''. Thus ℓ_n and ℓ_(n+1) are between 5/[8(n+3)] and 2/n, and their difference is at most 3/(5n^(3/2)). For a=1-exp(-ℓ_n), b=1-exp(-ℓ_(n+1)), the elementary bounds and 1-Lipschitz property give a,b≥3/(5n), |a-b|≤3/(5n^(3/2)). Then (a-b)^2≤9/(25n³)<54/(125n³)≤ab(a+b). Since a,b∈(0,1), the exact identity 4ab-(a+b-ab)^2=ab(a+b-ab)+ab(a+b)-(a-b)^2 gives strict positivity. The normalized cubic discriminant is 27x²[4(1-x)(1-y)-(1-xy)^2] with x=1-a,y=1-b. Hence all three roots are distinct negative reals.

Fresh directed Decimal replay (70 digits) passed n=0..159997, with 9998 overlapping tail shifts; verified 20 source file hashes, 5 archive hashes, 160010 pair intersections, 9 joins. The minimum normalized discriminant lower bound is 5.3790784489040268e-16. No quadrature regeneration performed. 22 fixed rational constant checks and 8 regression tests passed. The earlier reciprocal-deficit increment conjecture remains open, but is not needed for this route.

The finite-plus-tail union covers every n≥0 if the numerical and analytical premises are valid. Full analysis and interval-generation proof have not been machine-checked or externally reviewed; the Lean declarations concern only algebra and logical coverage. This is not a proof of RH, GRH, unrestricted PF-infinity or all-degree hyperbolicity. No new distinct historical configurations or independent gates claimed.
