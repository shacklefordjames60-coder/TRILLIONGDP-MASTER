# JShackleford CMIE — paired model benchmark for the class-transport filter

The [transport filter](RALLIS-SPLIT-TRANSPORT-LINEAR-FILTER.md) can reduce the number of nonlinear candidate checks. This compares two algorithms on the **same** rational rank-two model fixtures with the same exact output. It does not time the genuine principal-level pairing.

Let C be the integer rotation matrix constructed from a primitive Pythagorean triple with hypotenuse N, so C^T C=I N². Set x=C/N and y=S for an integral signed orthogonal matrix S. Seek rational orthogonal γ=A/N whose k=y⁻¹γ⁻¹x is principal-congruent to the identity at an odd prime p not dividing N. Enumerate integer columns a_i of squared norm N². For such γ, k⁻¹=C^T A S/N²; the local congruence is equivalent to C^T A S≡N²I mod p. Since C^TC=N²I and N is invertible modulo p, this is exactly A≡C S^T mod p.

The baseline already uses the same exact norm-column generator, rather than enumerating a dense numerator box. It considers all ordered pairs of norm columns, tests the original congruence and orthogonality, and retains the witnesses. The filtered version applies the equivalent separate column residues before pairing, then checks orthogonality. The script compares full sorted witness sets, not only counts, and checks that the planted witness lies in each set.

| Measure | Baseline | Filter first |
|---|---:|---:|
| Fixtures | 108 | 108 |
| Column pairs considered after norm-column generation | 51,648 | 1,656 |
| Witnesses across all fixtures | 352 | 352 |

This is about 31.2× fewer column pairs, **not** a measured runtime factor, and not a factor for the actual problem. Filtering individual columns has an additional cost. Cases where p divides N, unequal local bases, nontrivial finite level cosets, or higher rank need their own measurements. The actual class representatives and weights remain unavailable. The previous full-grid benchmark bound is unchanged, with no independent proof.

```js
console.log((() => {
const gcd=(a,b)=>b?gcd(b,a%b):a;
const tr=([a,b,c,d])=>[a,c,b,d], mul=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
const key=a=>a.join(',');
let fixtures=0, baselinePairs=0, filteredPairs=0, denseBox=0n, residueBox=0n, winners=0;
for(let u=2;u<=9;u++)for(let v=1;v<u;v++){
 if(gcd(u,v)!==1||(u-v)%2===0)continue;
 const a=u*u-v*v,b=2*u*v,N=u*u+v*v,C=[a,-b,b,a];
 const cols=[];
 for(let x=-N;x<=N;x++){const y=Math.sqrt(N*N-x*x);if(Number.isInteger(y)){cols.push([x,y]);if(y)cols.push([x,-y]);}}
 for(const p of [3,7,11])for(const S of [[1,0,0,1],[0,1,-1,0]]){
  if(N%p===0)continue;
  fixtures++;
  const A0=mul(C,tr(S));
  const direct=A=>mul(mul(tr(C),A),S).every((z,i)=>(z-(i===0||i===3?N*N:0))%p===0);
  const first=cols.filter(([x,y])=>(x-A0[0])%p===0&&(y-A0[2])%p===0);
  const second=cols.filter(([x,y])=>(x-A0[1])%p===0&&(y-A0[3])%p===0);
  const set=(l,r,filter)=>{
   const out=[];
   for(const [x,y] of l)for(const [s,t] of r){const A=[x,s,y,t];if(filter(A)&&x*s+y*t===0)out.push(key(A))}
   return out.sort().join(';');
  };
  const expected=set(cols,cols,direct), got=set(first,second,()=>true);
  if(expected!==got||!got.split(';').includes(key(A0)))throw Error('filter mismatch');
  winners+=got.split(';').length;
  baselinePairs+=cols.length**2;filteredPairs+=first.length*second.length;
  denseBox+=BigInt(2*N+1)**4n;
  residueBox+=A0.map(c=>BigInt(Math.floor((N-c)/p)-Math.ceil((-N-c)/p)+1)).reduce((x,y)=>x*y,1n);
 }
}
return {fixtures,baselinePairs,filteredPairs,denseBox:String(denseBox),residueBox:String(residueBox),winners};
})());
```
