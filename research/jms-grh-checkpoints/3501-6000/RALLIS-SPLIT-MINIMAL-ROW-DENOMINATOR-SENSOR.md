# JShackleford CMIE — a reusable selection of entries detects every denominator in a block algebra

The [two-eigenspace correction](RALLIS-SPLIT-TWO-EIGENSPACE-DENOMINATOR.md) is an exact scalar shortcut in its scope. For larger spaces one can instead certify a small set of matrix entries once, then use just those entries for all operators in the same finite-dimensional span.

Let A_1,…,A_m be fraction-field-linearly independent matrices in the **fixed lattice basis**. Stack their entry lists as columns of V. Pick m rows J whose square minor B=V_J has the smallest valuation among nonzero m×m minors. Such a set exists since V has full column rank. Then for every coefficient vector c,

    min over all rows i of v((Vc)_i) = min over i in J of v((Vc)_i).

For a row r of V, express r=uB. Each u_j is the quotient of the determinant formed by replacing row j of B by r, by det B. Minimality implies those quotients are integral (and a repeated row gives zero). Therefore every row is an integral linear combination of the selected rows. This proves one inequality for valuations and the other holds because J is included in all rows.

## Certificate and scope

It is not necessary to enumerate all minors. A candidate B may be certified by an integral matrix R with V=RB, or by proving each replacement determinant is divisible at least to the valuation of det B. That certification cost is paid once. Afterwards only m scalar entries need be checked for each represented operator. Arbitrary independent rows are insufficient; with incomplete precision, do not certify row generation or an unobserved denominator.

For example, when the desired split operator lies in the span of powers I,T,…,T^(m−1), with m the proved degree of T's minimum polynomial on the actual block, this works for every polynomial in T reduced modulo that polynomial. A rational function in T whose denominator is invertible on that block also lies in this algebra, by Bézout. More generally one can use a proved basis of the appropriate commuting Hecke algebra. It is not sufficient to use a guessed generator or ignore operators that split eigensystems further. The coefficients, the lattice and the row choices must all be computed on the same block.

On the standalone three-class example F is in the span of I and T=2J_3. At prime 3 a diagonal and an off-diagonal entry of this span give a unit minor, so those two entries exactly detect the 3^4 denominator without forming all entries or diagonalizing. The attached script checks 4,248 evaluations after choosing rows on 177 prime/matrix combinations. In 58 of those combinations the first nonzero minor was not valuation-minimal. The script enumerates minors only for its small fixtures and does not establish a runtime factor for large blocks.

No marked basis, operator span, or row certificate exists yet in this run. The actual project pairing, benchmark bound, and proof status remain unchanged.

```js
console.log((() => {
const v=(x,p)=>{if(!x)return Infinity;let r=0;while(x%p===0n){x/=p;r++;}return r};
const det=A=>A.length?A[0].reduce((s,x,j)=>x?s+(j%2?-1n:1n)*x*det(A.slice(1).map(r=>r.filter((_,i)=>i!==j))):s,0n):1n;
function choose(n,k,s=0){if(!k)return [[]];const out=[];for(let i=s;i<=n-k;i++)for(const a of choose(n,k-1,i+1))out.push([i,...a]);return out;}
const mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,i)=>s+x*B[i][j],0n)));
let picks=0, checks=0, nonFirst=0;
for(const p of [2n,3n,5n])for(let n=2;n<=4;n++)for(let f=0;f<20;f++){
 const lam=Array.from({length:n},(_,i)=>BigInt(f+i+1)*p**BigInt((f+i)%3));
 if(new Set(lam.map(String)).size<n)continue;
 const I=lam.map((_,i)=>lam.map((_,j)=>BigInt(i===j)));
 const T=I.map((r,i)=>r.map((x,j)=>i===j?lam[i]:i<j?BigInt((i*3+j*7+f)%11-5):0n));
 const P=[I];for(let j=1;j<n;j++)P.push(mm(P[j-1],T));
 const V=I.flat().map((_,i)=>P.map(a=>a.flat()[i]));
 let B,J,best=Infinity,first;
 for(const ix of choose(n*n,n)){
  const A=ix.map(i=>V[i]),d=det(A);if(d&&first===undefined)first=v(d,p);
  if(d&&v(d,p)<best){B=A;J=ix;best=v(d,p);}
 }
 if(!B)throw Error('rank');
 for(const r of V)for(let j=0;j<n;j++){const A=B.map((q,i)=>i===j?r:q);if(v(det(A),p)<best)throw Error('nonintegral row');}
 if(best<first)nonFirst++;picks++;
 for(let k=0;k<24;k++){
  const c=I[0].map((_,i)=>BigInt((k*13+i*11+f)%19-9)*p**BigInt((k+i)%3));
  const val=rows=>Math.min(...rows.map(r=>v(r.reduce((s,x,i)=>s+x*c[i],0n),p)));
  if(val(V)!==val(B))throw Error('insufficient pivot');checks++;
 }
}
return {picks,checks,nonFirst};
})());
```
