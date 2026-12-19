# JShackleford CMIE — a finite-precision test for full split-operator integrality

The [exact standalone counterexample](RALLIS-SPLIT-EXPLICIT-U2-DETERMINANT-NOT-INTEGRAL.md) shows that a nonnegative determinant valuation can hide an entry denominator. Here is the stronger test at any complete discretely valued coefficient field, in a basis of the lattice whose integrality is actually at issue.

Suppose the split formula on the block has been justified as F=C M⁻¹ with C nonzero and M invertible, for example M=E(τ)† E(τ) on a unitary split spherical block. Choose an integer s with M_0=π^s M integral and let H=v(C)+s. Then F is integral if and only if the largest Smith exponent e_max of M_0 is at most H, because over a DVR M_0 is equivalent by integral invertible row and column matrices to diag(π^e_i). Thus v(denominator of F), understood as the minimum integer h≥0 for which π^h F is integral, is max(0,e_max−H). For positive dimension and H<0, integrality fails immediately since the Smith exponents are nonnegative.

## Exact finite threshold, not full Smith recovery

For H≥0 it is enough to know M_0 modulo π^(H+1). The Smith exponents of this reduction are the clipped values min(e_i,H+1): reduce the integral unimodular equivalences, or pivot by successive minimum valuations in the truncated DVR. A clipped exponent H+1 is therefore an exact threshold **failure**, but is not an exact value of e_max. If none is clipped, the threshold passes. Equivalently the image of the reduced matrix must contain π^H times each standard coordinate vector in the truncated module. This latter formulation also allows a positive certificate by supplying preimages as columns of one matrix.

The basis and input precision matter. If adjoints are formed from a nonorthonormal basis, the true Gram matrix is needed to turn conjugate transpose into the correct adjoint. Substituting a different lattice can change the invariant factors. At primes exchanged by complex conjugation, certify precision at the paired prime too before transporting or multiplying residues. Missing precision is inconclusive, not a failing threshold.

## Reproduction

On the standalone three-class case at 2, s=0, H=6, and the exponent list for M is (2,2,10). A computation mod 2^7 gives clipped exponents (2,2,7), sufficient to certify failure. Full exponents supply the exact denominator depth four but are not required to decide the threshold. The determinant-only shortcut misses this failure.

The following implementation checks 1,440 cases at primes 2, 3 and 5, dimensions 1–5 and thresholds 0–5, against constructed Smith exponents after invertible row and column changes: 195 pass and 1,245 have a clipped exponent. No marked lattice-basis matrix has been recovered, so this is not a test result for the project's actual pairing. The Riemann benchmark bound and independent-proof status remain unchanged.

```js
console.log((() => {
const keys=[2,3,5];let checks=0,singularAtPrecision=0,passed=0;
function mm(A,B,p){return A.map(r=>B[0].map((_,j)=>r.reduce((s,x,i)=>(s+x*B[i][j])%p,0)));}
function val(x,p,N){let t=0;for(;t<N&&x%p===0;t++)x/=p;return t}
function inverse(x,m){let a=x,b=m,s=1,t=0;while(b){let q=Math.floor(a/b);[a,b]=[b,a-q*b];[s,t]=[t,s-q*t];}if(a!==1)throw Error('not a unit');return ((s%m)+m)%m}
const mod=(x,p)=>((x%p)+p)%p;
function smith(A,p,N){
 const m=p**N,n=A.length;A=A.map(r=>[...r]);const out=[];
 for(let i=0;i<n;i++){
  let best=N,row=i,col=i;
  for(let j=i;j<n;j++)for(let k=i;k<n;k++){const v=val(A[j][k],p,N);if(v<best){best=v;row=j;col=k;}}
  if(best===N){while(out.length<n)out.push(N);break;}
  [A[i],A[row]]=[A[row],A[i]];for(const r of A)[r[i],r[col]]=[r[col],r[i]];
  const b=p**best,jm=m/b,u=inverse(A[i][i]/b,jm);
  for(let j=i+1;j<n;j++){const q=mod((A[j][i]/b)*u,jm);for(let k=i;k<n;k++)A[j][k]=mod(A[j][k]-q*A[i][k],m);}
  out.push(best);
 }
 return out;
}
for(const p of keys)for(let n=1;n<=5;n++)for(let h=0;h<=5;h++)for(let f=0;f<16;f++){
 const N=h+1,m=p**N,d=Array.from({length:n},(_,i)=>(7*f+i*i*3+i*h)%9);
 const U=d.map((_,i)=>d.map((_,j)=>i<j?mod(3*f+7*i+13*j,m):+(i===j)));
 const V=d.map((_,i)=>d.map((_,j)=>i>j?mod(17*f+i+5*j,m):+(i===j)));
 const D=d.map((e,i)=>d.map((_,j)=>i===j?(e>=N?0:p**e):0));
 const r=smith(mm(mm(U,D,m),V,m),p,N);
 const ex=d.map(x=>Math.min(x,N)).sort((a,b)=>a-b);
 if(r.join()!=ex.join())throw Error('Smith mismatch');
 if((r[n-1]<=h)!==d.every(x=>x<=h))throw Error('threshold mismatch');
 checks++;if(r[n-1]===N)singularAtPrecision++;else passed++;
}
return {checks,singularAtPrecision,passed};
})());
```
