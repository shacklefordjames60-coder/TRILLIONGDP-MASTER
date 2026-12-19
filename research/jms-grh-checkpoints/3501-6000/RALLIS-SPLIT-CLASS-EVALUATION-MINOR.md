# JShackleford CMIE — class evaluation minors for the split determinant

The [aggregate determinant](RALLIS-SPLIT-AGGREGATE-DETERMINANT.md) can be exported without a Petersson Gram matrix or individual eigensystems, given the correct stable block and its basis. The pinned [evaluation injection](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/Adelic/AutomorphicForms/HeckeEigenforms.lean#L95-L109) sends a form to its values at double-coset representatives. For trivial stabilizers, the pinned [free-level equivalence](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/Adelic/AutomorphicForms/HeckeEigenforms.lean#L247-L261) goes further: the inverse is the sum of delta forms. That special case is not needed for the minor method; do not assume trivial stabilizers for an unverified marked level.

Let b_1,…,b_d be a basis of the relevant W, on which the Hecke polynomial operator E(τ) acts. Express form values in fixed coefficient coordinates at each class representative. Stack those scalar evaluation rows. Their evaluation matrix B has column rank d by injectivity. Choose any d rows J giving an invertible minor B_J. Let C_J be the evaluations on those same rows of E(τ)b_1,…,E(τ)b_d. Then

    C_J = B_J [E(τ)]_b,
    det E(τ) = det C_J / det B_J.

The rows may come from different representatives or different coordinates at the same representative. One need not export unused rows when W-invariance is already proved. Without that invariant-block guarantee the same calculation gives only a projected matrix, so a nonsingular minor alone is insufficient. Verify invariance using the full evaluation injection or another independent certificate when it is not known from the source.

Use the same selected rows for both matrices within each evaluation ratio. For nonzero determinants, at a finite prime the local valuation difference is v(det C_J)−v(det B_J); do not treat the reference minor as a unit without checking. In the unitary norm formula one needs the ratio at both conjugate primes, but the pivot rows may differ between primes. At each prime a known integral minor whose determinant is nonzero modulo its uniformizer makes that denominator a unit. A zero numerator residue is only a lower bound unless the precision resolves its first nonzero digit. An exact singular operator or unavailable input is not an RH result.

Checked 1,152 determinant identities (including 290 singular operator instances) from 576 synthetic cases with two pivot choices, dimensions 1–6. The upstream operator and evaluation identification is source-level, not a Lean replay. The actual marked class representatives, block basis, and evaluations have not been exported; no new bound or independent proof.

```js
console.log((() => {
const p=1019,m=x=>((x%p)+p)%p;
function inv(x){let a=1,n=p-2;for(;n;n>>=1,x=m(x*x))if(n&1)a=m(a*x);return a;}
function det(A){A=A.map(r=>[...r]);let d=1;for(let j=0;j<A.length;j++){let k=A.findIndex((r,i)=>i>=j&&r[j]);if(k<0)return 0;if(k!==j){[A[k],A[j]]=[A[j],A[k]];d=m(-d);}d=m(d*A[j][j]);const u=inv(A[j][j]);for(let i=j+1;i<A.length;i++){const v=m(A[i][j]*u);for(let l=j;l<A.length;l++)A[i][l]=m(A[i][l]-v*A[j][l]);}}return d;}
let checks=0, skipped=0, singular=0;
for(let n=1;n<=6;n++)for(let s=0;s<96;s++){
 const B=Array.from({length:2*n},(_,i)=>Array.from({length:n},(_,j)=>m(i<n+(s%2)?(i<n?+(i===j):1):2+13*s+(i+1)*(j+3)**2)));
 const E=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===0&&s%4===0?0:m((i+3)*(j+5)*(s+7)+(i*i+3)*(j*j+7)+(i===j?4:0))));
 const C=B.map(r=>E[0].map((_,j)=>m(r.reduce((sum,x,i)=>sum+x*E[i][j],0))));
 for(const rows of [Array.from({length:n},(_,i)=>i),Array.from({length:n},(_,i)=>i===n-1?n:i)]){
  const d=det(rows.map(i=>B[i]));if(!d){skipped++;continue;}
  if(det(rows.map(i=>C[i]))!==m(d*det(E)))throw Error('pivot mismatch');
  checks++;if(!det(E))singular++;
 }
}
return {checks,skipped,singular};
})());
```
