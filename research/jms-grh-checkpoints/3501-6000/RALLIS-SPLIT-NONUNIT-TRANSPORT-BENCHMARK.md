# JShackleford CMIE — do not drop denominator precision in the class filter

The [first paired benchmark](RALLIS-SPLIT-TRANSPORT-FILTER-BENCHMARK.md) required p not dividing N. This extends the same exact rational rank-two model to p dividing N. It checks elementary congruence bookkeeping, not the marked automorphic pairing.

Use x=C/N as before (C^T C=N²I), y=S a signed orthogonal matrix, and γ=A/N with norm-N and mutually orthogonal columns. Then k⁻¹=C^T A S/N². With e=v_p(N)>0 and desired principal level h≥1, the correct congruence is

    C^T A S ≡ N²I mod p^(2e+h)
       iff C^T A ≡ N² S^T mod p^(2e+h).

It follows by multiplying the valuation condition for k⁻¹−I by N². The second form does not divide by a nonunit matrix; it permits separate column filtering even when C is singular modulo p. Once k⁻¹≡I mod p^h, it is integral and invertible over the valuation ring with k≡I mod p^h. Do not cancel N² in the residue ring. More generally, multiplying a residual by a nonzero scalar of valuation e raises its required valuation by e; report inconclusive if the cleared coefficients lack that precision.

## Paired exact model verification

Using the same norm-column generator in both versions, compare full output sets from all column pairs using the original congruence and from separately filtered columns using the equivalent congruence. Compare also with the erroneous modulus p^h.

- 288 fixtures with h=1–3 and p dividing N.
- Exact filters agree on all fixtures, with 330 accepted witnesses across the fixtures and the planted witness retained every time.
- The weakened modulus admits 4,602 extra witnesses across 220 fixtures.
- Column pairs considered: 200,448 before the separate filters and 454 after. These operation counts are not wall-clock timings or a claim about the genuine problem.

The source and available project data still do not supply the marked class representatives or pairing. No change to the Riemann benchmark bound or independent proof.

```js
console.log((() => {
const gcd=(a,b)=>b?gcd(b,a%b):a;
const tr=([a,b,c,d])=>[a,c,b,d], mul=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
const factors=N=>{const out=[];for(let p=2;p<=N;p++)if(N%p===0){let t=0;while(N%p===0){t++;N/=p}out.push([p,t]);}return out;};
const key=A=>A.join(',');
let fixtures=0,base=0,filtered=0,badFixtures=0,falseWitness=0,rejectedWeak=0;
for(let u=2;u<=13;u++)for(let v=1;v<u;v++){
 if(gcd(u,v)!==1||(u-v)%2===0)continue;
 const a=u*u-v*v,b=2*u*v,N=u*u+v*v,C=[a,-b,b,a];
 const cols=[];for(let x=-N;x<=N;x++){const y=Math.sqrt(N*N-x*x);if(Number.isInteger(y)){cols.push([x,y]);if(y)cols.push([x,-y]);}}
 for(const [p,e] of factors(N))for(const h of [1,2,3])for(const S of [[1,0,0,1],[0,1,-1,0]]){
  const M=p**(2*e+h), weak=p**h, N2=N*N, ST=tr(S), target=ST.map(z=>N2*z);
  const test=(A,m)=>mul(mul(tr(C),A),S).every((z,i)=>(z-([N2,0,0,N2][i]))%m===0);
  const colsAt=j=>cols.filter(([x,y])=>(a*x+b*y-target[j])%M===0&&(-b*x+a*y-target[2+j])%M===0);
  const first=colsAt(0),second=colsAt(1);
  const set=(l,r,filter)=>{
   const out=[];
   for(const [x,y] of l)for(const [s,t] of r){const A=[x,s,y,t];if(x*s+y*t===0&&filter(A))out.push(key(A))}
   return out.sort();
  };
  const expected=set(cols,cols,A=>test(A,M)), got=set(first,second,()=>true), wrong=set(cols,cols,A=>test(A,weak));
  if(expected.join(';')!==got.join(';')||!got.includes(key(mul(C,ST))))throw Error('filter mismatch');
  const w=wrong.filter(x=>!got.includes(x));
  if(w.length)badFixtures++;
  falseWitness+=w.length;
  rejectedWeak+=wrong.length;
  fixtures++;base+=cols.length**2;filtered+=first.length*second.length;
 }
}
return {fixtures,base,filtered,badFixtures,falseWitness,weakAccepted:rejectedWeak};
})());
```
