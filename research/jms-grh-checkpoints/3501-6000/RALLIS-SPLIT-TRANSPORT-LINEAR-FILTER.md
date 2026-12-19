# JShackleford CMIE — filter global transporter candidates before enumeration

The [global transporter bounds](RALLIS-SPLIT-GLOBAL-TRANSPORT-BOUND.md) give finite coordinate boxes for definite Hermitian spaces. The local integrality and supported principal-level conditions can be applied as linear or affine lattice constraints **before** searching those boxes for unitary matrices.

## One rational unknown, two linear expressions

In a rational basis let X=γ, and let x,y be the translated point and proposed class representative. For a Hermitian matrix H, the condition X*HX=H implies X⁻¹=H⁻¹X*H. Form the two finite-place expressions

    L_v(X) = x_v⁻¹ X y_v,
    R_v(X) = y_v⁻¹ H_v⁻¹ X* H_v x_v.

For an actual unitary X these are k_v⁻¹ and k_v, respectively. Both are linear on restriction of scalars over the fixed field (in particular over Q); the star is not E-linear. At split places it couples the two components and must not be replaced by a transpose on just one component.

Impose L_v,R_v integral in the level's actual basis. At a place with principal congruence requirement modulo p_v^a, impose R_v≡I there as well. If finite-level data specifies a union of cosets, use separately justified affine residue classes, not a single fictitious principal level. For a candidate X satisfying the global unitary equations, integrality of both expressions certifies membership in GL_r(O_v); the extra congruences test the stated level. In advance of that nonlinear unitary check the constraints are necessary, not sufficient.

Starting with the fractional-ideal coordinate lattice and adequate certified residues of the fixed coefficients x_v,y_v,H_v,H_v⁻¹, clear denominators to turn these into linear congruences in lattice coordinates. Kernel or affine-coset computation by Smith or Hermite normal form restricts the archimedean enumeration to compliant cosets. This can also certify a **negative** candidate match if an exact required congruence is inconsistent. A missing input, unreadable residue, or insufficient input precision never establishes inconsistency. The source group's final membership conditions still need checking if stricter than the integral/principal conditions here.

## Current marked-data check

The saved archive through stage 74 concerns a different computation on a weight-276 Hecke order at 2. Its localized result places the next multiplier defect on the rank-15 component (dimension 9) and does not supply the marked principal-level class, level, or transporter. That arithmetic should not be transferred to the target block without a map. No actual marked transition or new proof bound is established here.

In 528 exact rational rank-two fixture comparisons, the filtered local congruence agreed with the inverse-level test on already unitary candidates. There were 28 accepted cases and the planted witness was recovered in all 22 tested level/representative choices. This checks the filter, not the missing global data.

```js
console.log((() => {
let comparisons=0, accepted=0, recovered=0;
const I=[[1,0],[0,1]], mul=(a,b)=>a.map((r,i)=>r.map((_,j)=>r[0]*b[0][j]+r[1]*b[1][j]));
const tr=a=>a[0].map((_,i)=>a.map(r=>r[i]));
const C=[[3,-4],[4,3]];
for(let m=2;m<=12;m++)for(const S of [I,[[0,-1],[1,0]]]){
 // take x=(C/5)S, y=S, test transport for scaled candidates gamma=G/5.
 const X=mul(C,S), Xtr=tr(X);
 for(let a=-5;a<=5;a++)for(let b=-5;b<=5;b++)for(let c=-5;c<=5;c++)for(let d=-5;d<=5;d++){
  const G=[[a,b],[c,d]], L=mul(mul(Xtr,G),S),R=mul(mul(tr(S),tr(G)),X);
  const check=M=>M.every((r,i)=>r.every((z,j)=>(z-25*I[i][j])%(25*m)===0));
  const linear=check(L)&&check(R);
  const unitary=a*a+c*c===25&&b*b+d*d===25&&a*b+c*d===0;
  if(unitary){
   // Over Q, the exact inverse of k^-1 exists, and is its transpose.
   if(linear!==check(tr(L)))throw Error('congruence mismatch');
   comparisons++;
   if(linear)accepted++;
   if(G.flat().join()===C.flat().join()&&linear)recovered++;
  }
 }
}
return {comparisons,accepted,recovered};
})());
```
