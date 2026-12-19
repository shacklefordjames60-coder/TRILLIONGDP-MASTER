# JShackleford CMIE — use one vector to detect the full denominator when its power span is primitive

The [matrix-entry selection](RALLIS-SPLIT-MINIMAL-ROW-DENOMINATOR-SENSOR.md) certifies a few evaluations after the lattice block is known. When a probe vector has a primitive power span, one operator application suffices instead.

Let T preserve a DVR lattice L, and let its minimal polynomial on the chosen block have degree m. Let F belong to its fraction-field algebra, so write F=Σ_(i=0)^(m−1) c_i T^i. Pick v∈L. Let K_v be the matrix with columns v,Tv,…,T^(m−1)v. If K_v has full column rank with a unit m-row minor, then those columns span a saturated direct summand of L, and the minimum entry valuation of F equals the minimum coordinate valuation of Fv. Indeed the integral left inverse from that minor shows min_i v(c_i)=min_j v((Fv)_j). Since each T^i is integral, the former is a lower bound for the minimum matrix entry valuation of F. Conversely Fv has no smaller valuation than that minimum entry valuation. This argument applies to other proved integral algebra bases and their evaluations at v, not to arbitrary unrelated test vectors.

If K_v is injective over the fraction field but has largest Smith exponent b, and the observed Fv valuation is w, then only the interval [w−b,w] for the minimum matrix entry valuation is guaranteed. The Smith decomposition gives the lower bound on coefficients, and the same integrality argument gives the interval. Thus w<0 certifies failure, w≥b certifies integrality, and the intermediate case is inconclusive without more data. The loss b can really occur: T=diag(0,1), v=(1,π^b), F=T. For a failed rank check there is no such bound because an operator in the span can vanish on v.

## Standalone case and export impact

In the exact three-class example use the integral generator T_1/2=J_3, which generates the same fraction-field algebra as T_1, and pick v=e_1. The columns e_1 and J_3 e_1=(1,1,1)^T have a unit two-row minor at every prime. Hence one can test F everywhere simply from its first column, including prime 3 where the eigenvalues alone underestimated the denominator. Scaling the generator is safe in this example because J_3 is visibly integral on the actual class lattice; it is not a permitted default for a different block.

In a future marked computation, if an appropriate probe and primitive power span are certified, the [Gram-free equation](RALLIS-SPLIT-GRAM-FREE-INTEGRAL-TEST.md) only needs to be solved for one right-hand side, the one for Fv. It still needs the actual lattice, a verified algebra containing F, and enough precision on that solution. No such marked input has been obtained.

The verifier checks 1,920 polynomial operators on integral companion-based fixtures, including 480 primitive-probe cases, plus 36 examples attaining the possible loss of a nonprimitive probe. The exact result is algebraic, and the checks do not measure the actual project runtime or change its Riemann bound or independent-proof status.

```js
console.log((() => {
const v=(x,p)=>{if(!x)return Infinity;let r=0;while(x%p===0n){x/=p;r++;}return r};
const mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,i)=>s+x*B[i][j],0n)));
let checked=0,tight=0,loss=0;
for(const p of [2n,3n,5n])for(let n=2;n<=6;n++)for(let s=0;s<=3;s++)for(let f=0;f<32;f++){
 const I=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j)));
 const T=I.map((r,i)=>r.map((_,j)=>p**BigInt(s)*(j===n-1?BigInt((i*7+f)%11-5):BigInt(i===j+1))));
 const P=[I];for(let k=1;k<n;k++)P.push(mm(P[k-1],T));
 const c=I[0].map((_,i)=>BigInt((f*7+i*3)%17-8)*p**BigInt((f+i)%4));
 const F=I.map((r,i)=>r.map((_,j)=>P.reduce((z,A,k)=>z+c[k]*A[i][j],0n)));
 const full=Math.min(...F.flat().map(x=>v(x,p))),probe=Math.min(...F.map(r=>v(r[0],p)));
 const cv=Math.min(...c.map(x=>v(x,p))), b=s*(n-1);
 if(full>probe||full<probe-b||full<cv||(!s&&(full!==probe||probe!==cv)))throw Error('probe bound');
 if(full<probe)loss++;if(!s)tight++;checked++;
}
let sharp=0;
for(const p of [2n,3n,5n])for(let b=1;b<=12;b++){
 // T = diag(0,1), v = (1,p^b), F=T.
 const K=[[1n,0n],[p**BigInt(b),p**BigInt(b)]];
 const probe=v(K[1][1],p),full=v(1n,p),det=K[0][0]*K[1][1];
 if(probe-full!==b||v(det,p)!==b)throw Error('not sharp');
 sharp++;
}
return {checked,tight,loss,sharp};
})());
```
