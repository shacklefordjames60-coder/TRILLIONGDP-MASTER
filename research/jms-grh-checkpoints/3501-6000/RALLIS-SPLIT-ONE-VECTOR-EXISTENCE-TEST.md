# JShackleford CMIE — decide if an exact one-vector test exists for a given generator

The [one-vector denominator shortcut](RALLIS-SPLIT-ONE-VECTOR-DENOMINATOR.md) requires an integral operator T and a vector v whose first m powers span a primitive sublattice, where m is the degree of the characteristic-zero minimum polynomial of T. One may decide if any v can work from the reduction of T, rather than screening vectors individually.

## Criterion

Let m_bar be the degree of the minimum polynomial of T reduced on L/πL. Then a primitive length-m power span exists **if and only if m_bar=m**.

First, the monic characteristic-zero minimum polynomial has integral coefficients. Its roots belong to the roots of the monic integral characteristic polynomial; its coefficients are integral over the DVR and lie in the fraction field, hence are integral in the DVR. Reduction therefore gives m_bar≤m. A primitive length-m probe gives m independent powers of a vector modulo π, forcing m_bar≥m.

Conversely, over the residue field there exists a vector whose annihilator is the minimum polynomial of the matrix: use the invariant-factor decomposition of the vector space as a module over the residue polynomial ring, and use a cyclic generator of the largest invariant-factor summand. Its first m_bar powers are independent. Lift that vector to L to get the required unit minor if m_bar=m. This direction holds over small residue fields too; it is not a probabilistic assumption. Equivalently check the rank of the entry-column stack of I,T,…,T^(m−1) modulo π; a full-rank result settles existence.

This is a criterion for the **given integral generator and power basis**. If m_bar<m, it does not imply that the lattice operator has a denominator or that all one-vector methods are impossible. For instance on the standalone three-class lattice at 2, T_1=2J_3 collapses modulo 2, but the integral generator J_3 has full degree after reduction and the known probe works. Changing generator requires preserving the fraction-field operator algebra and verifying integrality on the actual lattice. If only an upper bound on m is known, a rank deficiency relative to it is not a negative certificate.

The script checks 288 block-Jordan fixtures over three residue fields, counting exact characteristic-zero degrees and independently checking residue power ranks and probe ranks. Of these fixtures 146 admit the primitive probe and 142 do not. It tested 55,763 probe vectors total, stopping early after success within a fixture. Such enumeration is **not** required by the proof. There is no marked operator matrix to apply the criterion to yet; no new project bound or independent proof.

```js
console.log((() => {
const m=(x,p)=>((x%p)+p)%p;
function rk(A,p){
 A=A.map(r=>r.map(x=>m(x,p)));let h=0;
 for(let c=0;c<A[0].length&&h<A.length;c++){
  let k=h;while(k<A.length&&A[k][c]===0)k++;if(k===A.length)continue;
  [A[h],A[k]]=[A[k],A[h]];let u=1;while(m(A[h][c]*u,p)!==1)u++;
  for(let j=h+1;j<A.length;j++){const a=m(A[j][c]*u,p);for(let l=c;l<A[0].length;l++)A[j][l]=m(A[j][l]-a*A[h][l],p)}
  h++;
 }return h;
}
const mm=(A,B,p)=>A.map(r=>B[0].map((_,j)=>m(r.reduce((s,x,i)=>s+x*B[i][j],0),p)));
let cases=0,probes=0,collapse=0,success=0;
for(const p of [2,3,5])for(let d=2;d<=5;d++)for(let f=0;f<24;f++){
 const blocks=[];let pos=0;
 while(pos<d){const n=1+(f*7+pos*5)%Math.min(d-pos,3);blocks.push({start:pos,n,lambda:((f+3*pos)%13)-5,sc:(f+pos)%3===0?p:1});pos+=n;}
 const highs=new Map;for(const b of blocks)highs.set(b.lambda,Math.max(b.n,highs.get(b.lambda)||0));
 const M=Array.from(highs.values()).reduce((a,b)=>a+b,0);
 const I=Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>+(i===j))),T=I.map(r=>r.map(()=>0));
 for(const {start,n,lambda,sc} of blocks)for(let i=start;i<start+n;i++){T[i][i]=m(lambda,p);if(i+1<start+n)T[i][i+1]=sc%p;}
 const P=[I];for(let k=1;k<M;k++)P.push(mm(P[k-1],T,p));
 const span=rk(I.flat().map((_,i)=>P.map(a=>a.flat()[i])),p);
 let good=false,best=0;
 for(let k=0;k<p**d;k++){
  let t=k;const w=I.map(()=>{const x=t%p;t=Math.floor(t/p);return x});
  const K=I.map((_,i)=>P.map(A=>m(A[i].reduce((s,x,j)=>s+x*w[j],0),p)));
  const r=rk(K,p);probes++;best=Math.max(best,r);if(r===M){good=true;break;}
 }
 if(good!==(span===M)||(!good&&best!==span))throw Error('existence mismatch');
 cases++;if(good)success++;else collapse++;
}
return {cases,probes,collapse,success};
})());
```
