# JShackleford CMIE — finite gluing test when eigenblocks cannot be split integrally

The [coprime-block shortcut](RALLIS-SPLIT-INTEGRAL-CLUSTER-DECOMPOSITION.md) gives a lossless split if the reduced factors are coprime. Even when they collide, it is enough to keep a bounded finite record of how the two projected lattices are joined, provided an upper bound for the projection denominators is certified.

## Bound and exact test

Let P_1,P_2 be complementary fraction-field projections, and F a block-preserving endomorphism. For the lattice L in question put L_out=P_1L ⊕ P_2L. Let e≥0 be such that π^e P_i preserves L for both i. Then π^e L_out⊆L⊆L_out. A valid e may come from a Bézout identity af+bg=π^e for the two coprime fraction-field factors, with integral polynomial coefficients, whenever f(T)g(T)=0 and T preserves L. The projector onto the f block is bg(T)/π^e. A determinant of the bounded Bézout coefficient matrix gives a possible exponent after extracting its unit; solving for the particular right side 1 can give a smaller exponent. The test does not assume an optimal e.

Compute the smallest nonnegative h_out such that π^h_out F preserves each projected lattice. Any scale preserving L also preserves L_out, since F commutes with the projections. Conversely π^(h_out+e) F maps L to π^e L_out, hence into L. Therefore the true least clearing scale h lies in [h_out,h_out+e].

For any candidate h in this interval, π^h F induces an operator on L_out/π^e L_out. It preserves L **if and only if** it preserves the submodule L/π^e L_out in that finite quotient. The forward direction is immediate, and for the reverse direction any element whose image lies in that submodule belongs to L since π^e L_out⊆L. A generating set suffices to check the submodule; monotonicity in h permits a threshold search. Keeping only the separated block valuations, without the quotient condition, can underestimate the denominator even if those valuations are exactly known.

## Cross-check

In the exact standalone three-class example at prime 3, the projection exponent is 1 and the two separately projected blocks need depth 3. The result above bounds the actual depth between 3 and 4, and the preceding explicit class matrix shows that 3 fails while 4 passes. The marked project's actual gluing submodule and projections remain unavailable.

The script checks a broader family of graph submodules y ≡ A x modulo π^e. For the pair (B,D) of block maps the finite condition is DA ≡ AB. In 1,800 fixtures this agreed with direct checks on a generating set of the original lattice (1,033 passes, 767 failures). This is a verification of the compact test, not a new Riemann proof or a tighter bound on the marked problem.

```js
console.log((() => {
const mm=(a,b)=>a.map(r=>b[0].map((_,j)=>r.reduce((s,x,i)=>s+x*b[i][j],0)));
let compared=0,passes=0,rejects=0;
for(const p of [2,3,5])for(let e=1;e<=5;e++)for(let d=1;d<=4;d++)for(let k=1;k<=d;k++)for(let f=0;f<12;f++){
 const Q=p**e,M=(r,c,fn)=>Array.from({length:r},(_,i)=>Array.from({length:c},(_,j)=>fn(i,j)));
 const A=M(k,d,(i,j)=>j<k?+(i===j):(i*17+j*5+f)%15-7);
 const D=M(k,k,(i,j)=>(i*11+j*13+f)%19-9);
 const B=M(d,d,(i,j)=>i<k?(j<k?D[i][j]:0):i===j?D[0][0]:0);
 if(f%3===0)for(let i=0;i<k;i++)for(let j=k;j<d;j++)B[i][j]=mm(D,A)[i][j]-A[i][j]*D[0][0];
 if(f%3===1)B[0][0]+=Q;
 if(f%3===2)B[0][0]+=1;
 const a=mm(D,A), b=mm(A,B);
 const pred=a.every((row,i)=>row.every((v,j)=>(v-b[i][j])%Q===0));
 let direct=true;
 for(let j=0;j<d+k;j++){
  const x=M(d,1,(i)=>+(i===j)), y=j<d?A.map(r=>[r[j]]):M(k,1,(i)=>i===j-d?Q:0);
  const z=mm(D,y), w=mm(A,mm(B,x));
  if(z.some((r,i)=>(r[0]-w[i][0])%Q!==0))direct=false;
 }
 if(pred!==direct)throw Error('finite gluing disagreement');
 if(pred)passes++;else rejects++;compared++;
}
return {compared,passes,rejects};
})());
```
