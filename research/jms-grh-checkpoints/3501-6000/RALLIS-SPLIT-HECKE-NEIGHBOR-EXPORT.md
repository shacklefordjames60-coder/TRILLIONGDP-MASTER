# JShackleford CMIE — finite Hecke-neighbor export for a class-evaluation row

The [selected-minor method](RALLIS-SPLIT-CLASS-EVALUATION-MINOR.md) needs values of E(τ)b, not a full Gram matrix. At a split off-level place the pinned source specifies the finite neighbor sum to compute those values.

## Pinned operator and orientation

[HeckeGL.lean, lines 487–505](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/Weil/Unramified/HeckeGL.lean#L487-L505) expresses T_j on a spherical vector as the sum of π(γ_Uᵀ) over j-dimensional residue subspaces U, where γ_U is integral, has residue kernel U, and lies in the double coset of diag(π I_j,I). The inverse representatives in the preceding lemma are for the inverse double coset; they should not be used here. The [split embedding](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/Weil/Unramified/SplitHecke.lean) puts the local action into the finite adele with its required conjugate component. The pinned form action in [RealConvolution.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/Adelic/AutomorphicForms/RealConvolution.lean) translates on the right.

For one scalar row (g,ℓ) consisting of a class representative and coefficient functional, sum ℓ(b(g·(1,ofSplitPlace(γ_Uᵀ)))) for each j, then apply the calibrated weights (-τ)^j q^{j(j−1)/2}. Do not divide by the number of subspaces: the operator is the indicator of the double coset with K-volume one. If a translated point is reduced to another global class representative, apply the actual automorphy and level transport to the vector before applying ℓ. Neighbor counts alone are not enough except in cases where the transport really is trivial or the desired scalar already incorporates it.

## Representative constructor and export

Enumerate U by its unique reduced-row-echelon matrix over the residue field. Let B have as its first j columns lifts of these rows transposed and as its remaining columns the coordinate unit vectors for nonpivot columns. The reduction of B is invertible (in this construction its determinant is ±1), hence B is integral unimodular. Put γ_U=diag(π I_j,I) B⁻¹. Its reduction kernel is U and the double coset is correct. Its transpose may be substituted for the chosen transposed representative in the spherical action: equality of the inverse right cosets for a common residue kernel implies equality of the transposed right cosets. Thus spherical right invariance makes the representative choice immaterial.

A first genuine export can give one marked place, row, basis vector, and j=1, with each residue subspace mapped to a global class and its coefficient transport. That is a validation slice only. For a full minor, supply all selected rows and basis vectors with the weighted sum through j=r, the actual phase, and local precision. The q-binomial number of neighbors can be large; this construction is a finite route, not a running-time guarantee.

Verified the residue kernel construction on 4,570 RREF subspaces in 54 prime-field dimension/rank cases, with 1,386,742 vector-membership checks and matching Gaussian-binomial counts. No global class-transport data, genuine pairing, tighter bound, or independent proof was established. The model code uses small prime fields, not arbitrary finite extensions.

```js
console.log((() => {
let spaces=0,kernelChecks=0,countChecks=0;
function choose(n,j,a=[],k=0){if(a.length===j)return [a];const out=[];for(let i=k;i<n;i++)out.push(...choose(n,j,[...a,i],i+1));return out;}
for(const q of [2,3,5])for(let r=1;r<=(q===5?4:5);r++)for(let j=0;j<=r;j++){
 let local=0;const seen=new Set;
 for(const piv of choose(r,j)){
  const non=Array.from({length:r},(_,i)=>i).filter(i=>!piv.includes(i)), cells=[];
  const A=Array.from({length:j},(_,i)=>Array.from({length:r},(_,k)=>+(piv[i]===k)));
  for(let i=0;i<j;i++)for(const k of non)if(k>piv[i])cells.push([i,k]);
  for(let v=0;v<q**cells.length;v++){
   let t=v;for(const [i,k] of cells){A[i][k]=t%q;t=Math.floor(t/q)}
   let kernel=0;const xs=[];
   for(let n=0;n<q**r;n++){
    let h=n;const x=Array.from({length:r},()=>{const z=h%q;h=Math.floor(h/q);return z});
    if(non.every(k=>(x[k]-A.reduce((s,row,i)=>s+row[k]*x[piv[i]],0))%q===0)){kernel++;xs.push(n);}
    kernelChecks++;
   }
   const key=xs.join(",");
   if(kernel!==q**j||seen.has(key))throw Error('bad rank or duplicated kernel');
   seen.add(key);spaces++;local++;
  }
 }
 let top=1,bottom=1;for(let i=0;i<j;i++){top*=q**(r-i)-1;bottom*=q**(j-i)-1}
 if(local*bottom!==top)throw Error('wrong Gaussian binomial count');countChecks++;
}
return {spaces,kernelChecks,countChecks};
})());
```
