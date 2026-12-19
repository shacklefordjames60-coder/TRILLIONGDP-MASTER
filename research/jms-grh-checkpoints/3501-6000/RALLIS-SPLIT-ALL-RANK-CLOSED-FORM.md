# JShackleford CMIE — split Rallis factor by lattice-intersection convolution

The [rank-two formula](RALLIS-RANK-TWO-CLOSED-FORM.md) extends to every split spherical GL rank. One polynomial and its reciprocal replace the cone denominators. This is a specialization of standard spherical convolution, not a claim of historical novelty or an evaluation of the principal-level pairing.

Let q be the residue cardinality, r the rank, and α_i the reciprocal roots in the [calibrated Hecke polynomial](RALLIS-SATAKE-HECKE-CALIBRATION.md), with nonzero product. For the two-weight series F(U,V) from the [bounded-numerator checkpoint](RALLIS-INTEGRAL-BOUNDED-NUMERATOR.md), the identity is

    F(U,V) = product_{j=0}^{r−1}(1−q^j UV)
             / [product_i(1−α_i U) product_i(1−q^(r−1) α_i^−1 V)].

In particular, if P(T)=product_i(1−α_i T), then the second denominator is the reciprocal polynomial evaluated at q^(r−1)V:
`T^r P(1/T) / ((−1)^r product_i α_i)`, at T=q^(r−1)V. Both denominator polynomials have degree r; each uses the same Hecke coefficients, without labeling roots.

## Local convolution proof

Let G=GL_r over the split local field, L=O^r, K=GL_r(O), and vol(K)=1. If g has Cartan powers λ, put λ_+=Σmax(λ_i,0) and λ_−=Σmax(−λ_i,0). Use the integral-matrix function f_A(h)=A^v(det h) if hL⊆L and zero otherwise, and f_B^∨(h)=f_B(h^−1). The support condition for the integrand of f_A*f_B^∨ at g is exactly hL⊆L∩gL. On the diagonal representative of g write h=diag(π^max(λ_i,0)) y; then y is integral and invertible over the field, and left invariance removes the diagonal matrix from the measure. With d=v(det y), the two valuations are λ_++d and λ_−+d, respectively. Hence

    (f_A*f_B^∨)(g) = A^λ_+ B^λ_− Z(AB),
    Z(T) = sum_{L'⊆L, full rank} T^length(L/L')
         = product_{j=0}^{r−1}(1−q^j T)^−1.

The equality to the lattice series uses the right K cosets of volume one. To see the product, for a lattice in O^r project to its last coordinate, with image π^nO. Its intersection with the first r−1 coordinates is a lattice L_0 of colength d_0. For fixed n and L_0 the lifts of π^n modulo L_0 have q^d_0 possibilities, each yielding colength n+d_0. Thus Z_r(T)=Z_{r−1}(qT)/(1−T) with Z_0=1. Everything is coefficientwise: in any bidegree only finitely many Cartan vectors and lattices contribute, so no p-adic convergence assumption is needed.

## Compute the spherical transform

Use the usual normalized Satake transform as in the [finite Satake checkpoint](RALLIS-SPLIT-FINITE-SATAKE.md): for the diagonal d_ν it uses δ(d_ν)^(1/2) times the integral of f(d_ν n) over upper unipotent n, with N(O) of volume one. For f_A this is supported at ν_i≥0. The off-diagonal integrality conditions in row i give volume q^((r−i)ν_i); multiplying by δ^(1/2) leaves q^((r−1)Σν_i/2). Thus its transform is product_i(1−q^((r−1)/2) x_i A)^−1, and inversion gives the same transform with x_i^−1 and B. Multiply transforms using the spherical Hecke algebra homomorphism, then divide by Z(AB), which has constant term one. With A=U, B=V, and α_i=q^((r−1)/2)x_i, the Cartan transform is exactly the two-weight series: q^(Σρ_i λ_i) P_λ(x;q^−1)=q^(Σ(1−i)λ_i) P_λ(α;q^−1). This gives the displayed identity including repeated roots.

For the pinned vacuum evaluation U=τ and V=q^−M/τ, the numerator is product_j(1−q^(j−M)); it is independent of the eigensystem. This is restricted to the split unramified spherical factor. Actual evaluation still requires the marked place's polynomial and phase, and a zero of the specialized denominator is not by itself evidence of a valuation loss. No genuine determinant ratio, new bound or independent RH/GRH proof is supplied here.

## Independent computational cross-check

Over the field of 1009 elements, enumerate signed Cartan vectors directly using the Hall–Littlewood permutation sum; multiply the two proposed denominator polynomials and check all coefficients in the 0–6 by 0–6 box. All 7,840 coefficients pass across 160 fixtures in ranks 1–5 with distinct reciprocal roots. Repeated roots are covered formally; the independent rank-two checkpoint also explicitly tested repeated roots.

```js
console.log((() => {
const p=1009, mod=x=>((x%p)+p)%p;
function pow(x,n){if(n<0)return pow(pow(x,p-2),-n);let a=1; for(;n;n>>=1,x=mod(x*x))if(n&1)a=mod(a*x);return a}
function perms(xs){return xs.length?xs.flatMap((x,i)=>perms(xs.filter((_,j)=>j!==i)).map(y=>[x,...y])):[[]]}
function poly(xs){let z=[1];for(const x of xs){const k=[...z,0];for(let i=0;i<z.length;i++)k[i+1]=mod(k[i+1]-x*z[i]);z=k}return z}
let counts={},wrong=[];
for(const r of [1,2,3,4,5]){
 counts[r]=0; const N=6;
 for(let f=0;f<32;f++){
 const a=Array.from({length:r},(_,i)=>2+((f*19+i*37+i*i*3)%991)),q=2+17*f,t=pow(q,-1),u=pow(q,r-1);
 const W=perms(a).map(b=>[b,b.reduce((w,x,i)=>b.slice(i+1).reduce((v,y)=>mod(v*(x-t*y)*pow(x-y,-1)),w),1)]);
 const C=Array.from({length:N+1},()=>Array(N+1).fill(0));
 function go(l,n,i,j){
  if(l.length<r){for(let k=-N;k<=n;k++){const I=i+Math.max(0,k),J=j+Math.max(0,-k);if(I<=N&&J<=N)go([...l,k],k,I,J)}return;}
  let d=1,h=1,s=1; for(let k=0;k<r;k++){h=mod(h*pow(q,-k*l[k]));s=k&&l[k]===l[k-1]?s+1:1;d=mod(d*Array.from({length:s},(_,v)=>pow(t,v)).reduce((x,y)=>x+y,0))}
  let z=0;for(const [b,w] of W){let v=w;for(let k=0;k<r;k++)v=mod(v*pow(b[k],l[k]));z=mod(z+v)}
  C[i][j]=mod(C[i][j]+z*h*pow(d,-1));
 }
 go([],N,0,0);
 const D=poly(a), E=poly(a.map(x=>mod(u*pow(x,-1)))), T=poly(Array.from({length:r},(_,i)=>pow(q,i)));
 for(let i=0;i<=N;i++)for(let j=0;j<=N;j++){
 let z=0;for(let k=0;k<=Math.min(i,r);k++)for(let h=0;h<=Math.min(j,r);h++)z=mod(z+D[k]*E[h]*C[i-k][j-h]);
 if(z!==(i===j?(T[i]??0):0)){wrong.push({r,f,i,j,z});if(wrong.length>12) return {counts,wrong};}
 counts[r]++;
 }
 }
}
return {counts,wrong};

})());
```
