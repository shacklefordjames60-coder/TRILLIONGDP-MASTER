# Trace-only cross-check for the full definite-space determinant

The [pinned general trace identity](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/Shimura/TraceFormula/DefiniteTrace.lean#L667-L724) applies to any Hecke element on the stated neat definite space. If the operator under test is the representation of an element a on that entire space, apply the identity to a^k: its trace uses returns to the same class and their representation characters, not a stored matrix of transitions between classes. Use the general identity, not the later regular-support variant: powers need not preserve regular support. A proper marked block needs its own traces or an independently justified projector commuting with a; full-space traces do not give a block determinant by themselves.

Let d be the dimension, t_i = tr(A^i), and e_j the elementary characteristic coefficients (det(I+xA) = sum_j e_j x^j). Set D_j = j! e_j, D_0 = 1. Newton's identities give

    D_j = sum_{i=1}^j (-1)^(i-1) ((j-1)!/(j-i)!) t_i D_{j-i}.

All recurrence coefficients are integers. Over a discrete valuation ring where the traces and determinant are integral, computing the recurrence modulo pi^(h+v_pi(d!)) then dividing by d! recovers det A modulo pi^h. This is a sufficient precision, not an optimality claim; handle scalar clearing first for nonintegral traces. Over Q, exact traces determine the exact determinant. The determinant alone does not certify preservation of the integral lattice. Signed frame representatives and the return sums for the actual case are still unavailable, so there is no new benchmark or bound for the marked pairing.

## Reproduction (Node.js)

The deterministic test compares against cofactor expansion for 360 integral matrices of dimensions 1–6, four primes, and three precisions: 4,320 comparisons.

```js
let s=19n;
const rnd=()=>{s=(1664525n*s+1013904223n)%4294967296n;return s%19n-9n};
const mul=(a,b)=>a.map(row=>b[0].map((_,j)=>row.reduce((r,v,k)=>r+v*b[k][j],0n)));
const det=a=>a.length===1?a[0][0]:a[0].reduce((s,v,j)=>s+(j%2?-v:v)*det(a.slice(1).map(r=>r.filter((_,k)=>k!==j))),0n);
const mod=(x,m)=>(x%m+m)%m;
let checked=0;
for(let n=1;n<=6;n++)for(let k=0;k<60;k++){
 const a=Array.from({length:n},()=>Array.from({length:n},rnd));
 let b=a,t=[0n],f=1n;
 for(let i=1;i<=n;i++){t[i]=b.reduce((s,r,j)=>s+r[j],0n);b=mul(b,a);f*=BigInt(i);}
 for(const p of [2n,3n,5n,7n])for(const h of [1n,2n,4n]){
 let fp=1n;while(f%(fp*p)===0n)fp*=p;
 const m=p**h,M=m*fp,D=[1n];
 let fac=1n;
 for(let j=1;j<=n;j++){
  let v=0n,g=1n;
  for(let i=1;i<=j;i++){v+=(i%2?1n:-1n)*g*D[j-i]*t[i];g*=BigInt(j-i||1);}
  D[j]=mod(v,M);fac*=BigInt(j);
 }
 if(mod(D[n]-fac*det(a),M)!==0n)throw Error([n,k,p,h]);
 checked++;
 }
}
console.log(checked);
```
