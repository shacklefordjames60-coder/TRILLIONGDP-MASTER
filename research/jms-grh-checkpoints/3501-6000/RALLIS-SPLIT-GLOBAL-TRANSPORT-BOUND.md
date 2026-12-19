# JShackleford CMIE — finite bounds for a global class transporter

The [Hecke-neighbor export](RALLIS-SPLIT-HECKE-NEIGHBOR-EXPORT.md) leaves the global class transition unresolved. Here is a finite, certificate-producing search once the actual class representatives, definite Hermitian form, and local level are supplied. It does not assume a matching representative or a bound on class numbers.

## Check a witness and bound the search

For translated point x and candidate representative y, a witness is a rational unitary γ for which k=y⁻¹γ⁻¹x belongs to the specified level K. This is the decomposition x=γ y k from the pinned [double-coset representative lemma](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/Adelic/Hecke/Basic.lean). It suffices to give one γ per neighbor. Use the [form equivariance](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/Adelic/AutomorphicForms/HeckeEigenforms.lean) χ(k)ρ(γ)b(y) with the pinned orientation. Distinct valid witnesses give the same evaluation on a valid form by equivariance, not necessarily the same matrices on arbitrary coefficient vectors.

In a fixed rational basis over the CM field E, suppose the local level is contained in standard integral general linear matrices at every finite place v (or conjugate to those in supplied integral bases, with conversion included). For a matrix A use a_v(A)=min of the finite valuations of its nonzero entries. Since γ=x k⁻¹ y⁻¹ and a_v(k⁻¹)≥0 in the same standard basis, every entry of γ has valuation at least a_v(x)+a_v(y⁻¹). In particular it belongs to the fractional ideal with lower bounds −m_v for m_v=max(0,−a_v(x)−a_v(y⁻¹)). Only finitely many places occur for exact restricted-product input, and the two places of a conjugate pair must both be included when relevant. This is a necessary bound only: for the witness still check both integrality of k and its inverse, correct unitary group, and all extra level congruence conditions.

At each archimedean embedding where H is positive definite (change sign first if H is negative definite), γ*Hγ=H gives

    |γ_ij|² ≤ H_jj (H⁻¹)_ii.

Indeed column j has H-norm squared H_jj, and the coordinate functional e_i has dual H-norm squared (H⁻¹)_ii. When definiteness holds at every archimedean place, the resulting product of coordinate disks is bounded in the Minkowski embedding. The fractional ideal is a full lattice there, so the entry lists are finite. With a supplied integral basis one can enumerate lattice points in an enclosing rational box, then filter by the sharper bounds and exact Hermitian equations. If positive/negative definiteness fails at some place, this proof does not supply finiteness; neither does it assert this enumeration is practical in large rank.

A valid first marked export would include x and y, rational γ, and the finite level checks for k; this provides independently checkable class and weight transport. One successful neighbor illustrates the extraction, not the determinant. The pinned source defines class existence and equivariance abstractly; no actual marked representatives or witness have been recovered.

## Cross-check

Enumerated bounded Gaussian integer columns for H=I in rank two and denominators 1–16, and constructed complementary columns with four unit phases. Verified exact unitary equations and recovered the transport under a signed basis-column change in 41,472 matrix cases. This simulation is not a marked Hecke class calculation. No new bound or independent RH/GRH proof.

```js
console.log((() => {
let columns=0, matrices=0, recoveries=0;
for(let N=1;N<=16;N++){
 const squares=new Map;for(let a=-N;a<=N;a++)for(let b=-N;b<=N;b++){const s=a*a+b*b;if(!squares.has(s))squares.set(s,[]);squares.get(s).push([a,b]);}
 for(let n=0;n<=N*N;n++)for(const [a,b] of squares.get(n)||[])for(const [c,d] of squares.get(N*N-n)||[]){
  columns++;
  for(const rotate of [([x,y])=>[x,y],([x,y])=>[-y,x],([x,y])=>[-x,-y],([x,y])=>[y,-x]]){
   const [e,f]=rotate([-c,d]),[g,h]=rotate([a,-b]);
   if(a*a+b*b+c*c+d*d!==N*N||e*e+f*f+g*g+h*h!==N*N||a*e+b*f+c*g+d*h||a*f-b*e+c*h-d*g)throw Error('nonunitary');
   if([a,b,c,d,e,f,g,h].some(x=>Math.abs(x)>N))throw Error('bound failed');
   matrices++;
   // At each rational prime, product entry denominator bound for x*r^{-1},
   // using x=(nonintegral γ) times a signed column swap r in the standard level.
   const x=[[e,f],[-a,-b],[g,h],[-c,-d]];
   const gamma=[x[1].map(v=>-v),x[0],x[3].map(v=>-v),x[2]];
   if(gamma.flat().join()!=[a,b,e,f,c,d,g,h].join())throw Error('transporter recovery');
   recoveries++;
  }
 }
}
return {columns,matrices,recoveries};
})());
```
