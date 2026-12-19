# JShackleford CMIE — one operator determinant in place of a Hecke spectrum

The preceding [one-polynomial norm](RALLIS-SPLIT-ONE-POLYNOMIAL-NORM.md) computed the scalar on each split spherical eigenline. For a specified finite principal-level block, the eigenline inputs can instead be replaced by a single determinant in any convenient basis. This is a reduction of required inputs, not a numerical evaluation of the marked block.

## Operator formula

At a verified split off-level place w the pinned [Hecke eigensystem source](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Spanning/Multiplicities/HeckeEigensystems.lean#L316-L354) provides the operators T_i and the eigenline action of the calibrated operator polynomial. On a d-dimensional invariant block W write

    A_i = (−1)^i q^(i(i−1)/2) T_i|_W ,
    E(U) = I_d + Σ_{i=1}^r U^i A_i ,
    Δ(U) = det E(U).

If W is a direct sum of the unitary spherical eigenspaces used by the scalar formula, all with the same vacuum phase τ and ambient rank M, then Δ(τ) equals the product of P_s(τ) over eigensystems with their dimensions as exponents. This follows by evaluating E(τ) on the eigenspaces. One need not *compute* a splitting, roots, or multiplicities to calculate Δ. One still needs to justify the invariant block and scalar hypotheses. When the commuting Hecke action on W is closed under adjoints for the unitary inner product, simultaneous unitary diagonalizability is automatic.

Thus, over a conjugation-stable algebraic coefficient field and wherever the evaluated local operator exists and the denominator is nonzero,

    det(F_w|_W) = C^d / ( Δ(τ) conjugate(Δ(τ)) ),
    v_λ det(F_w|_W) = d v_λ(C) − v_λ Δ(τ) − v_{cλ} Δ(τ),

where C=∏_{j=0}^{r−1}(1−q^(j−M)), and the last two valuations are normalized at the conjugate finite primes. For a subset of eigensystems use the correct corresponding block, not an arbitrary invariant subspace of the same dimension. If phase differs across summands, split into phase-constant blocks. A single-place result is not the global Gram ratio.

## Optional companion export

If the data is available as a single endomorphism rather than r separate blocks, use the block matrix B with first row (−A_1,…,−A_r), I_d on the first subdiagonal and zero elsewhere. Then

    det(I_{rd} − U B) = Δ(U).

The lower-right block of I−UB is unit lower triangular; eliminating it leaves the Schur complement I+UA_1+⋯+U^r A_r. This determinant identity does not require commuting A_i, diagonalizability, or division by U. The spectral interpretation above still uses the stated spherical hypotheses. In dense arithmetic the d-dimensional E(τ) is preferable to the rd-dimensional pencil. Neither normalization nor missing eigenvalue data should be filled by sample values.

A useful exact handoff for the marked place is therefore the basis and action of E(τ) on W, or compatible residues at λ and cλ, rather than individual eigensystems. This does not supply the genuine matrix or phase, verify the pairing, lower the bound, or prove RH/GRH.

## Reproduction

The finite-field script compares direct determinants with the companion pencil in block dimensions and polynomial ranks 1–5. All 600 comparisons passed, including 150 singular outputs. Model blocks need not commute.

```js
console.log((() => {
const p=1009,m=x=>((x%p)+p)%p, matrix=(n,fn)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>m(fn(i,j))));
function pow(x,n){let y=1;while(n){if(n%2)y=m(y*x);x=m(x*x);n=Math.floor(n/2)}return y}
function det(A){A=A.map(r=>[...r]);let v=1;for(let i=0;i<A.length;i++){let k=i;while(k<A.length&&!A[k][i])k++;if(k===A.length)return 0;if(k!==i){[A[k],A[i]]=[A[i],A[k]];v=m(-v)}v=m(v*A[i][i]);const u=pow(A[i][i],p-2);for(let j=i+1;j<A.length;j++){const c=m(A[j][i]*u);for(let l=i;l<A.length;l++)A[j][l]=m(A[j][l]-c*A[i][l])}}return v}
let checks=0,singular=0;
for(let d=1;d<=5;d++)for(let r=1;r<=5;r++)for(let f=0;f<24;f++){
 const u=f%4===0?0:m(f*43+17);
 const A=Array.from({length:r},(_,k)=>matrix(d,(i,j)=>pow((i+1)*13+(j+2)*19+(k+1)*(f+1)*17,2+i+k)+i*j*(f+k)));
 if(f%4===1){const v=pow(u,p-2);for(let k=0;k<r;k++)for(let j=0;j<d;j++)A[k][0][j]=k===0&&j===0?m(-v):0;}
 const M=matrix(d,(i,j)=>+(i===j)+A.reduce((v,a,k)=>m(v+a[i][j]*pow(u,k+1)),0));
 const B=matrix(r*d,(i,j)=>{const h=Math.floor(i/d),k=Math.floor(j/d);return +(i===j)+(h===0?u*A[k][i%d][j%d]:h===k+1&&i%d===j%d?-u:0);});
 const v=det(M);if(v!==det(B))throw Error(JSON.stringify({d,r,f}));checks++;if(!v)singular++;
}
return {checks,singular};
})());
```
