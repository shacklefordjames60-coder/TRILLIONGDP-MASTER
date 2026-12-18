# JShackleford CMIE: a two-sided trace shortcut for the no-reset grid

**Status:** exact matrix lemma and exact synthetic replay. The full-grid no-reset Hecke value has not been computed. The last evaluated full-grid upper certificate remains between 4310.571734 and 4310.571735, versus 2.

## Bound without taking the full matrix power

Let T be the nonnegative stationary no-reset transfer on states (a,i), let v be any strictly positive vector, and put S=diag(v)^(-1) T diag(v). Define l=min_i (Tv)_i/v_i and u=max_i (Tv)_i/v_i. For an integer r with 1≤r<m, set R=S^r and
```
L_r = sum_i min_j R[j,i],
U_r = sum_i max_j R[j,i].
```
Then
```
L_r l^(m-r) ≤ tr(T^m) ≤ U_r u^(m-r).
```
Indeed, nonnegativity inductively bounds every row sum of S^k between l^k and u^k. Expand the diagonal of S^(m-r)R, bounding R[j,i] over j separately for each i, and use invariance of trace under similarity. In particular U_r≤dim(T)u^r, so this never weakens the usual row-sum upper bound. Any principal submatrix may also be used for a **lower** diagnostic, because its trace counts only closed walks in that subset; never use it for the global upper bound. For r=1 the entire check needs only one sparse matrix-vector product and entry extrema; r=2 may help if justified by the computational budget. Positive test vectors (e.g. v=(I+T)^k 1 as an integer prototype, with common rescaling if desired) have no accuracy requirement: quality affects tightness, not validity. Compute all ratios by integer cross-multiplication and use the original certificate's common scale and prefactor to compare with 2. If the computed transfer certificate is provably above 2, that does not lower-bound the true compatible space.

Here m=200. As a separate sufficient comparison, a uniform factor 0.9623 on all 200 edge bounds relative to the corresponding four-edge comparator would suffice: 4310.571735*(9623/10000)^200<2, exactly. The same sufficient test using 0.9624 fails. This is not a measured reduction; individual edge ratios may equal 1, so prefer the aggregate trace filter.

**Mode of attack:** reconstruct the 96-bin, eight-group M_a using the exact affine sums and compare the normalized old four-edge value first to catch normalization or grid errors. Run the cheap r=1 filter on the no-reset T, try r=2 or tighter weights only if the interval straddles 2, and keep the six-point aggregates out until independently enclosed on the identical grid. No Lean replay or independent RH proof.

## Exact replay

```js
let checked=0,upperStrict=0,lowerUseful=0;
for(let s=1;s<=128;s++){
  let seed=s; const rnd=m=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)%m;
  let n=2+rnd(4), T=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(rnd(11)+(i===j?1:0))));
  let v=Array.from({length:n},()=>BigInt(1+rnd(7)));
  let mul=(A,B)=>A.map(row=>B[0].map((_,j)=>row.reduce((s,a,k)=>s+a*B[k][j],0n)));
  let a=T.map(row=>row.reduce((x,w,j)=>x+w*v[j],0n));
  let up=a.reduce((r,x,i)=>x*r[1]>r[0]*v[i]?[x,v[i]]:r,[0n,1n]);
  let lo=a.reduce((r,x,i)=>x*r[1]<r[0]*v[i]?[x,v[i]]:r,[a[0],v[0]]);
  let R=mul(T,T), B=R;for(let i=0;i<4;i++)B=mul(B,T);
  let tr=B.reduce((s,row,i)=>s+row[i],0n);
  let max=0n,min=0n,common=v.reduce((a,b)=>a*b,1n);
  for(let j=0;j<n;j++){
    let vals=R.map((row,i)=>row[j]*v[j]*(common/v[i]));
    max+=vals.reduce((a,b)=>a>b?a:b);
    min+=vals.reduce((a,b)=>a<b?a:b);
  }
  if(tr*common*up[1]**4n>max*up[0]**4n||tr*common*lo[1]**4n<min*lo[0]**4n)throw Error(s);
  if(max*up[1]**2n<BigInt(n)*common*up[0]**2n)upperStrict++;
  if(min>0n)lowerUseful++;
  checked++;
}
if(checked!==128||upperStrict!==128||lowerUseful!==128)throw Error('count');
if(!(4310571735n*9623n**200n<2000000n*10000n**200n))throw Error('sufficient ratio');
if(4310571735n*9624n**200n<2000000n*10000n**200n)throw Error('adjacent ratio');
console.log({checked,upperStrict,lowerUseful});
```
