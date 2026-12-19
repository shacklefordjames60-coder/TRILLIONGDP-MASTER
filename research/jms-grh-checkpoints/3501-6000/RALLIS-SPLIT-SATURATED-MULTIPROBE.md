# JShackleford CMIE — a certified fallback when no one-vector test exists

The [one-vector existence test](RALLIS-SPLIT-ONE-VECTOR-EXISTENCE-TEST.md) can fail because powers of the chosen generator lose rank modulo a prime. For a fixed lattice there is an unconditional finite fallback in any **known** operator span. It may use more than one probe and requires the actual embedded operator matrices to prepare the certificate.

## Saturate the integral operator basis

Let L have rank d over a DVR O and A be a fraction-field subspace of End(L_K) of dimension m containing the operators to be tested. Start from any fraction-field basis of A cleared to matrices in End(L). To obtain a basis of A∩End(L), reduce the basis matrices modulo π. If there is a nonzero dependence, lift it with one coefficient exactly 1. Replace the corresponding basis element by that linear combination divided by π. It is integral and the new basis lattice contains the old with index π. The process terminates because the initial basis lattice has finite index in the saturated one. At termination the reductions are independent: a coefficient vector with a negative valuation can be scaled to a primitive integral coefficient vector, and its sum of reduced matrices is nonzero. This proves that the final lattice is the entire intersection.

## Choose a separating set of probes

Start with all m reduced coefficient directions in the kernel. Apply the reduced basis matrices to each proposed vector; append the corresponding d rows. Each time a nonzero common kernel remains, some coordinate basis vector cuts it down, because a nonzero reduced matrix cannot vanish on every vector of that basis. Thus at most min(m,d) coordinate-vector probes suffice, with the final rank-m certificate checked in the residue field. The selected vectors lift to L. For any F in the fraction-field span, scale its coefficients in the saturated basis to a primitive vector; at least one probe detects a nonzero reduction. Consequently the minimum valuation across all probe outputs equals the minimum valuation of the full matrix in L. If the marked invariant span is not proved, or the ranks cannot be certified at the available precision, there is no exact result.

The expensive setup may be amortized over many operators in the same span and lattice. Do not claim a reduced real-data cost from this statement alone. At prime 2 in the standalone span of I and 2J_3, the first division yields the saturated basis I,J_3, and one probe e_1 then suffices. Larger examples can genuinely require multiple probes.

The script verifies 192 exact fixtures with primes 2,3,5, 302 successful basis enlargements, and 4,608 direct comparisons of selected probe valuations with full matrix valuations. Up to five probes were needed by the coordinate-selection strategy in these fixtures. No new marked pairing data or Riemann bound has been obtained.

```js
console.log((() => {
const mod=(x,p)=>Number((x%BigInt(p)+BigInt(p))%BigInt(p));
const val=(x,p)=>{if(!x)return Infinity;let a=0;while(x%BigInt(p)===0n){x/=BigInt(p);a++;}return a;};
function rr(A,m,p){A=A.map(r=>r.map(x=>mod(x,p)));const piv=[];let j=0;
 for(let i=0;i<m&&j<A.length;i++){let k=j;while(k<A.length&&!A[k][i])k++;if(k===A.length)continue;[A[j],A[k]]=[A[k],A[j]];let u=1;while(u*A[j][i]%p!==1)u++;for(let l=i;l<m;l++)A[j][l]=A[j][l]*u%p;
 for(let z=0;z<A.length;z++)if(z!==j){const c=A[z][i];for(let l=i;l<m;l++)A[z][l]=(A[z][l]-c*A[j][l]+p*p)%p;}piv.push(i);j++;
 }return {A,piv};}
const mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,i)=>s+x*B[i][j],0n)));
let cases=0,replacements=0,checks=0,worst=0;
for(const p of [2,3,5])for(let n=2;n<=5;n++)for(let f=0;f<16;f++){
 const I=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j)));
 const T=I.map((r,i)=>r.map((_,j)=>i===j?BigInt((p**(f%3))*(i+1)):j===i+1?BigInt(f%p):0n));
 const P=[I];for(let k=1;k<n;k++)P.push(mm(P[k-1],T));
 const V=I.flat().map((_,j)=>P.map(A=>A.flat()[j]));let e=0;
 for(;;){const {A,piv}=rr(V,n,p);if(piv.length===n)break;const j=I[0].findIndex((_,i)=>!piv.includes(i));const u=I[0].map((_,i)=>i===j?1:piv.includes(i)?(p-A[piv.indexOf(i)][j])%p:0);
 for(const r of V){const z=r.reduce((s,x,i)=>s+x*BigInt(u[i]),0n);if(mod(z,p))throw Error('not divisible');r[j]=z/BigInt(p);}
 if(++e>100)throw Error('no saturation');}
 replacements+=e;
 const pool=I[0].map((_,j)=>j),chosen=[];let rows=[],rank=0;
 while(rank<n){let best=rank,which=-1,keep;
 for(const j of pool)if(!chosen.includes(j)){const q=[...rows,...V.filter((_,i)=>i%n===j)],r=rr(q,n,p).piv.length;if(r>best){best=r;which=j;keep=q;}}
 if(which<0)throw Error('no probe');chosen.push(which);rows=keep;rank=best;}
 worst=Math.max(worst,chosen.length);
 for(let j=0;j<24;j++){
 const c=I[0].map((_,i)=>BigInt((f+3*i+5*j)%19-9));
 const h=A=>Math.min(...A.map(r=>val(r.reduce((s,x,i)=>s+x*c[i],0n),p)));
 if(h(V)!==h(rows))throw Error('probe mismatch');checks++;
 }cases++;
}
return {cases,replacements,checks,worst};
})());
```
