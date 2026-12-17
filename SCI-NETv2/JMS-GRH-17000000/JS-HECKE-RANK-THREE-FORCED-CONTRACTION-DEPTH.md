# JShackleford CMIE: the quotient action forces contraction depth

The [exact defect filtration](JS-HECKE-RANK-THREE-DEFECT-ZERO-FILTRATION.md) and the [quotient support window](JS-HECKE-RANK-THREE-CONTRACTION-QUOTIENT.md) together give a shortcut. Many successive contraction quotients vanish entirely. No shear-matrix enumeration is needed.

Use q=P^N, V=q−1, w=P^(N−1), S=V/(P−1) and cutoff h, and let
```
K = floor(h + n(S−w)/V).
```
For a pair of internal degrees a,b let rho be the substitution into odd variables u,v, whose kernel consists of multiples of I. The support window for its image begins at exponent Pa−C in u, where C=floor((hV+a+n(S−w))/w). The condition Pa>C is exactly a>K: multiply the strict inequality by w and use Pw=q=V+1.

If a>K, the output of rho for every Levi translate is divisible by u. The quotient is equivariant up to a determinant character, and the two-row block reduces onto GL(2,F_q). Its action therefore forces the original output to be divisible by an equation for each of the q+1 residue-field lines in the u,v plane. These are distinct prime linear factors even when coefficients are polynomials in all the other letters. Their product has degree q+1 in u,v. Thus if Pa+b<q+1, the quotient output is zero. In the fixed example (P+1)n<q+1 checks this condition for every sector and every subsequent layer.

By the exact defect-zero filtration, divide by I and repeat until a is at most K. If the odd degree would drop below zero, the space was zero in the first place. Thus a compatible form in the sector is divisible by
```
I^max(0,a−K).
```
This holds for every pair; the pair contractions in disjoint variables are coprime, so the product of the prescribed powers divides the form. In particular, taking a_s,b_j to be the original internal degrees, an upper bound on the compatible dimension is
```
product_{j odd,s=j+1} [(min(a_s,K)+1) · (b_j−P max(0,a_s−K)+1)],
```
interpreted as zero if any residual odd degree is negative. The bound counts the residual ambient space and does not assume that every remaining form passes the defect test.

**Next mode of attack:** sum this forced-depth bound jointly with the earlier cutoff on odd outside degrees, then focus on the residual ambient directions if the resulting constant is still too large. No Lean replay, uniform Hecke estimate, or independent RH proof yet.
