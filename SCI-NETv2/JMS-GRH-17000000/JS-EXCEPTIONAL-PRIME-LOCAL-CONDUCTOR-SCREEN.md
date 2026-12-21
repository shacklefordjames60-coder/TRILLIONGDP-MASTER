# JShackleford–Miles checkpoint: screen the conductor's 2-part first

The native [admissible-data description](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L29-L33) uses q0 divisible by 18480 and hence by 16. The pinned [exceptional predicate description](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L22-L29) requires odd order of −p modulo q0 and p not congruent to ±1 modulo m=2^r. Assume p a unit modulo q0, write q0=2^j q_odd, with q_odd odd and j≥4.

The units modulo 2^j form a finite 2-group. An element with odd order has identity projection there. Conversely, by CRT if its 2-primary projection is identity then its order modulo q0 equals its order modulo q_odd. Thus the two native conditions above are equivalent to

    p ≡ −1 mod 2^j,
    p ≠ −1 mod 2^r,
    ord_(q_odd)(−p) is odd,

with no positive branch to exclude once r>j; for r≤j the conditions are impossible. In particular **exceptionality requires m≥32**, and no residue class is even locally eligible whenever r≤v2(q0). For r>j there are exactly 2^(r−j)−1 eligible classes modulo m before checking the odd component or inertness. This is a local candidate filter, not a stronger global bound: the native ranks can be much larger than 32.

For the [earlier published example](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/b44516b1f5cc71a2147344808c3877708b982cc9/SCI-NETv2/JMS-GRH-17000000/JS-GENUINE-HECKE-WITNESS-SCREEN.md), p=21121 is 1 modulo 16, so it fails immediately even before measuring the odd-component order. A passing residue is not an exceptional prime certificate. Still require a concrete admissible record, primality/inertness, p<x1, the order threshold and the marked-place/edge witnesses. No native pairing or independent proof was obtained, benchmark 1,048.27 vs 2.

Model replay: 27308 exact CRT and direct-order comparisons, 1868 passed the modeled combined conditions, and 27 pairs (j,r) had no locally eligible residues. No fresh Lean build.

```js
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a;};
function ord(g,q){if(q===1)return 1;let x=1,n=0;do{x=(x*g)%q;n++;if(n>q)throw Error('not a unit');}while(x!==1);return n;}
let tested=0,eligible=0,empty=0;
for(let j=2;j<=7;j++)for(let r=1;r<=9;r++){
 const q2=2**j,m=2**r,L=Math.max(q2,m);
 let local=0;
 for(let p=1;p<L;p+=2){
   const pm=p%m,good=(q2-(p%q2))%q2===1&&pm!==1&&pm!==m-1;
   if(good)local++;
 }
 if(local!==(r>j?2**(r-j)-1:0))throw Error('class count');
 if(local===0)empty++;
 for(const odd of [1,3,5,7,9,11]){
 const q0=q2*odd;
 for(let p=3;p<2*Math.min(L,256);p+=2)if(gcd(p,q0)===1){
  const g=(q0-p%q0)%q0;
  const native=ord(g,q0)%2===1&&p%m!==1&&p%m!==m-1;
  const shortcut=(p+1)%q2===0&&(p+1)%m!==0&&ord(odd===1?0:(odd-p%odd)%odd,odd)%2===1;
  if(native!==shortcut)throw Error('screen mismatch');
  tested++;if(native)eligible++;
 }
 }}
return {tested,eligible,empty};
```
