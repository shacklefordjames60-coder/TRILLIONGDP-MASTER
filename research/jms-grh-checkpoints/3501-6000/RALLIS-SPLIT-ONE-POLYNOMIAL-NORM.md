# JShackleford CMIE — one split spherical Hecke evaluation, with paired valuations

For a unitary eigensystem in the scope of the [all-rank split calculation](RALLIS-SPLIT-ALL-RANK-CLOSED-FORM.md), the two Hecke polynomial evaluations are complex conjugates. This reduces the actual input request to one evaluation and its conjugate, not to one valuation doubled.

## The identity and hypotheses

Use the fixed orientation and normalized reciprocal-root polynomial P(X)=∏(1−α_i X) from the [Hecke calibration](RALLIS-SATAKE-HECKE-CALIBRATION.md). Write α_i=q^((r−1)/2)x_i. In the unitary spherical case the Satake multiset (x_i) is stable under x↦1/conjugate(x), or equivalently (α_i) is stable under α↦q^(r−1)/conjugate(α). The pinned source uses the spherical Hecke adjoint, with the complementary-index generator and the inverse central scalar, in [SphericalChainLemma.lean, lines 389–425](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/LocalGL/SphericalChainLemma.lean#L389-L425). Explicitly, normalized on the spherical eigenline with central eigenvalue ω, adjointness identifies the dual parameters with their complex conjugates (ω is unitary). The reciprocal convention here has the same q^(r−1) symmetry whether one starts with the monic root polynomial or its reversed-root description.

Consequently D_−(V)=∏(1−q^(r−1)α_i^−1 V)=overline(P)(V) as a polynomial, where the bar acts on coefficients. The pinned vacuum phase has |τ|=q^(−M/2) under the unitary character normalization, so q^−M/τ=conjugate(τ). It follows that the local scalar is

    F(τ,q^−M/τ) = C / [z conjugate(z)],
    C = ∏_{j=0}^{r−1}(1−q^(j−M)),  z = P(τ).

This statement is about the split unramified spherical factor with the specified normalization. If M>r−1 then C is nonzero. Where the local series identity is applicable and the scalar finite, its closed form has no removable pole from a zero denominator, since C≠0. No claim is made for inert places, ramified vectors, or a phase not satisfying the normalization.

## Use for the determinant comparison

Work in an algebraic coefficient field containing z and stable under complex conjugation c, and fix a finite prime λ with valuation normalized to its local uniformizer. For the same normalized valuation at cλ,

    v_λ(F) = v_λ(C) − v_λ(z) − v_{cλ}(z).

Indeed c induces an isomorphism of the two local rings and preserves normalized valuation. If cλ≠λ, request both residues of z; complex conjugacy alone does not allow doubling. If cλ=λ, doubling is justified. For several eigensystems computing a determinant, multiply each contribution by its actual multiplicity only after a common diagonalization has been justified. For a product ratio cancel matched factors only with the same eigensystem, phase, place and multiplicity.

An export therefore needs the identity of the marked split place, the normalized rank and phase, the polynomial coefficients (or z directly), and enough precision at both conjugate primes. The source search located abstract eigensystems and the duality identity, but not these numerical inputs for the marked case. No actual pairing, new bound, or independent RH/GRH proof.

## Cross-check

Over F_(1019²), use conjugation a+bi↦a−bi with i²=−1. The code builds tagged conjugate-inverse root multisets and compatible phases, then checks the reciprocal polynomial's coefficients and norm evaluations. 2,496 assertions across 384 fixtures, ranks 1–6. These are model checks, not a replay of the source proof or genuine Hecke data.

```js
console.log((() => {
const p=1019,m=x=>((x%p)+p)%p,Z=[0,0],I=[1,0];
const add=([a,b],[c,d])=>[m(a+c),m(b+d)],mul=([a,b],[c,d])=>[m(a*c-b*d),m(a*d+b*c)],bar=([a,b])=>[a,m(-b)],neg=([a,b])=>[m(-a),m(-b)];
function pow(x,n){let z=I;while(n){if(n%2)z=mul(z,x);x=mul(x,x);n=Math.floor(n/2)}return z}
const inv=x=>pow(x,p*p-2);
function poly(xs){let z=[I];for(const x of xs){const w=[...z,Z];for(let j=0;j<z.length;j++)w[j+1]=add(w[j+1],neg(mul(x,z[j])));z=w}return z}
function val(poly,x){return poly.reduceRight((y,c)=>add(mul(y,x),c), Z)}
function eq(a,b){if(a[0]!==b[0]||a[1]!==b[1])throw Error(JSON.stringify({a,b}));}
let checks=0;
for(let r=1;r<=6;r++)for(let i=0;i<64;i++){
 const s=[3,0],q=mul(s,s),Q=pow(q,r-1),M=r+2+i%4, roots=[];
 const phase=z=>mul(z,inv(bar(z)));
 for(let j=0;j<Math.floor(r/2);j++){
  const a=[m(4+7*i+3*j),m(1+11*i+j)];roots.push(a,mul(Q,inv(bar(a))));
 }
 if(r%2)roots.push(mul(pow(s,r-1),phase([1+i,3])));
 const u=mul(inv(pow(s,M)),phase([3+i,4])),v=mul(inv(pow(q,M)),inv(u));
 eq(v,bar(u));checks++;
 const c=poly(roots),d=poly(roots.map(x=>mul(Q,inv(x))));
 for(let j=0;j<=r;j++){eq(d[j],bar(c[j]));checks++}
 eq(mul(val(c,u),val(d,v)),mul(val(c,u),bar(val(c,u))));checks++;
}
return {checks,fixtures:384};
})());
```
