# JShackleford–Miles checkpoint: correlated determinant errors via a two-by-two check

This extends the [two-entry screen](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/ae53faa9f01010b5b99de0cb7b45918fd305501c/research/jms-grh-checkpoints/3501-6000/FILLING-TWO-ENTRY-DETERMINANT-PRECISION.md) to two *verified* rank-one error directions. It does not assert the missing pairing data have such an error representation.

Over a discrete valuation ring with fraction field, let A be a center matrix with nonzero determinant D, k=v(D), and J=adj(A). Given A+e x u v^T+f y w z^T with x,y independently integral and e,f integral scales, define R=v^T J u, S=z^T J w, C=v^T J w, and K=z^T J u. The matrix determinant lemma gives

    det(A+e x u v^T+f y w z^T) = D + e x R + f y S + e f x y (R S − C K)/D.

Test the three weighted coefficients in valuation order k+1. This exactly certifies preservation of the leading residue for the two-parameter family; necessity follows by the three Boolean evaluations (1,0), (0,1), (1,1). Division by D here is an exact identity over the field; numerical data need appropriate certified precision, or use two linear solves and compare the normalized coefficients from the 2-by-2 compression to the maximal ideal. Reusing an already verified factorization can avoid rebuilding determinants. If we only know separate entry error intervals, we cannot assume correlations. Any additional direction or unbounded counterterm still needs to be handled.

For a simple cancellation, A=I, u=(1,1)^T, v=(1,−1)^T has R=0, so the full rank-one update preserves det A although treating its individual diagonal entries as unrelated would lose that fact. Conversely two rank-one updates may each leave the determinant unchanged alone but have nonzero mixed term, as with the two opposite off-diagonal entries of I.

The identity matched 642,816 exact 2-by-2 fixtures, including 64,800 where one direction's linear term canceled despite nonzero individual entry contributions. This is a model-only precision result. The actual principal-level pairing, error directions, and Gram data remain unverified; benchmark 1,048.27 against 2, no independent proof.

Runnable JavaScript body:

```js
const det=([a,b,c,d])=>a*d-b*c;
const adj=([a,b,c,d])=>[d,-b,-c,a];
const dot=([v,w],[a,b,c,d],[x,y])=>v*(a*x+b*y)+w*(c*x+d*y);
const out=([a,b],[c,d])=>[a*c,a*d,b*c,b*d];
const plus=(A,B,n=1n)=>A.map((v,i)=>v+n*B[i]);
let checked=0,cancellations=0;
const V=[[1n,0n],[0n,1n],[1n,1n],[1n,-1n],[-1n,1n],[-1n,0n]];
for(let a=-2n;a<=2n;a++)for(let b=-2n;b<=2n;b++)for(let c=-2n;c<=2n;c++)for(let d=-2n;d<=2n;d++){
 const A=[a,b,c,d],D=det(A);if(!D)continue;
 for(const u of V)for(const v of V)for(const w of V)for(const z of V){
   const R=out(u,v),S=out(w,z),J=adj(A);
   const r=dot(v,J,u),s=dot(z,J,w),j=dot(v,J,w),k=dot(z,J,u);
   const num=r*s-j*k;
   if(num%D)throw Error('nonintegral');
   const mixed=num/D;
   if(det(plus(A,R))!==D+r||det(plus(A,S))!==D+s||
      det(plus(plus(A,R),S))!==D+r+s+mixed||
      det(plus(plus(A,R,-2n),S,3n))!==D-2n*r+3n*s-6n*mixed)throw Error('identity');
   if(!r&&R.some((x,i)=>x*J[(i%2)*2+(i>>1)]!==0n))cancellations++;
   checked++;
 }
}
return {checked,cancellations};
```
