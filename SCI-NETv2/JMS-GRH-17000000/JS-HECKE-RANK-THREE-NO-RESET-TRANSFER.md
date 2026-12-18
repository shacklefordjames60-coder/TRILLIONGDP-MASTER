# JShackleford CMIE: retain predecessor group across every phase

This integrates [the six-point penalty](JS-HECKE-RANK-THREE-SIX-POINT-TRANSFER-PENALTY.md) without the resets in the [four-edge certificate](JS-HECKE-RANK-THREE-FOUR-STEP-MEMORY.md). Fix one grid and common upward integer units. Let M_reset(i,j) be the no-history aggregate bound and M_a(i,j) its previous history-aware counterpart for group a. Let S_a(i,j) be a six-point-based **aggregate upper bound independently justified for that same edge, group, and scale**. Use V_a(i,j)=min(M_reset(i,j),M_a(i,j),S_a(i,j)) wherever all three bounds are verified; omit S_a otherwise. Take the minimum only after each bound has separately enclosed the same edge aggregate, not between incomparable partial sums.

Let g(i) be the fixed group of bin i. Form a nonnegative matrix on states (a,i) with the only possible nonzero entries
```
T[(a,i),(g(i),j)] = V_a(i,j).
```
Every rooted cyclic bin sequence i_0,...,i_(m−1) lifts uniquely: its state at position r is (g(i_(r−1)),i_r), with indices modulo m. This is a bijection of weighted paths in the trace expansion (zero-weight terms may be ignored). Hence trace(T^m) encloses the cyclic mass without forgetting history at a boundary. Scale back by the common rounding denominator once per edge. For varying phases use trace(T_0...T_(m−1)) with each matrix in the actual order, not a single matrix power. For stationary weights and m divisible by 4, the reset comparator is trace(B^(m/4)), with
```
B(i,l) = sum_(x,y,z) M_reset(i,x) M_g(i)(x,y) M_g(x)(y,z) M_g(y)(z,l).
```
Term by term, every no-reset product is at most the old product: on reset edges V≤M_reset and elsewhere V≤M_a. Thus, under the shared assumptions, the integrated certificate cannot worsen at the same grid and scale, even when no new S_a is available. Nonnegativity is essential. The no-history matrix is not identified with any numbered history group.

Exact replay matched direct cyclic enumeration in 120 synthetic cases and strictly lowered the reset certificate in 118. This does not compute the full 96-bin, 8-group small-prime instance. The last evaluated full bound remains 4310.57 versus 2. Next mode of attack: evaluate the existing history-aware M_a with no resets, then add independently enclosed six-point aggregates and compare at the same scale. No fresh Lean replay or independent RH proof.

```js
function replayPhase(){
const Z=n=>Array.from({length:n},()=>Array(n).fill(0n)), min=(a,b)=>a<b?a:b;
const mul=(A,B)=>{const C=Z(A.length);for(let i=0;i<A.length;i++)for(let k=0;k<A.length;k++)if(A[i][k])for(let j=0;j<A.length;j++)C[i][j]+=A[i][k]*B[k][j];return C;};
const tr=A=>A.reduce((s,r,i)=>s+r[i],0n);
const pow=(A,m)=>{let B=A;for(let j=1;j<m;j++)B=mul(B,A);return B;};
let cases=0,strict=0;
for(let seed=1;seed<=120;seed++){let p=seed;
const rnd=n=>{p=(Math.imul(1664525,p)+1013904223)>>>0;return (p>>>8)%n;};
const n=2+rnd(2),G=1+rnd(n),m=4+4*rnd(2),g=Array.from({length:n},()=>rnd(G));
const mk=()=>Array.from({length:n},()=>Array.from({length:n},()=>BigInt(rnd(12))));
const reset=mk(),old=Array.from({length:G},()=>mk()),six=Array.from({length:G},()=>mk());
for(let a=0;a<G;a++)for(let i=0;i<n;i++)for(let j=0;j<n;j++)old[a][i][j]=min(old[a][i][j],reset[i][j]);
const V=old.map((A,a)=>A.map((row,i)=>row.map((v,j)=>min(v,six[a][i][j]))));
const T=Z(G*n),B=Z(n);for(let a=0;a<G;a++)for(let i=0;i<n;i++)for(let j=0;j<n;j++)T[a*n+i][g[i]*n+j]=V[a][i][j];
for(let i=0;i<n;i++)for(let x=0;x<n;x++)for(let y=0;y<n;y++)for(let z=0;z<n;z++)for(let l=0;l<n;l++)B[i][l]+=reset[i][x]*old[g[i]][x][y]*old[g[x]][y][z]*old[g[y]][z][l];
const slots=Array(m);function direct(k){if(k===m){let pr=1n;for(let r=0;r<m;r++)pr*=V[g[slots[(r+m-1)%m]]][slots[r]][slots[(r+1)%m]];return pr;}let total=0n;for(let i=0;i<n;i++){slots[k]=i;total+=direct(k+1);}return total;}
const v=tr(pow(T,m)),u=tr(pow(B,m/4));
if(v!==direct(0)||v>u)throw Error(`failed ${seed}`);cases++;if(v<u)strict++;
}
return {cases,strict};
}
console.log(replayPhase());
```
