# JShackleford–Miles checkpoint: exact capacity quotient for Weyl Fock screening

Status: source-grounded structural observation, exact flow reduction, finite model checks. No native pairing or timing result and no improved Hecke benchmark.

## Correct the applicability of the disconnected-block screen

The [pinned Lean definitions](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/GLn/SchurModule/Basic.lean#L85-L119) use the first h columns for each height-h minor. Thus the union of allowed variable positions along one row of a tableau product is a prefix. The common-support mask produced by intersecting two such unions again has a prefix along each row. For a nonconstant local factor with matching margins, each active row in this mask touches the first column, whose margin is positive. Every other positive-margin column either touches an active row or would give an immediate impossibility. Consequently the unrefined support mask at one place is connected on its nonzero margins, barring an impossible isolated margin. The preceding [disconnected-block gain](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/bd5c5f4cc4f9ec0548f515c2e7c69fc1762d56db/research/jms-grh-checkpoints/3501-6000/FILLING-WEYL-FOCK-COMPONENT-REMAINDERS.md) remains valid on generic masks but does not itself yield a within-place saving here. A stronger mask would need separate evidence.

## Exact merge for the connected network

Use the [remainder network](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/8dfd04a6451a77e56f6e7338c58cc6ce6c79f0e8/research/jms-grh-checkpoints/3501-6000/FILLING-WEYL-FOCK-REMAINDER-FLOW.md) at q=p^e. Group rows only if their source capacities and entire outgoing capacity vectors agree. Group columns only if their sink capacities and entire incoming capacity vectors agree. In the native prefix mask, equal row prefix length and margin suffice for equal row capacity data. Construct a quotient with source capacity multiplied by row group size, sink capacity multiplied by column group size, and each block capacity multiplied by the product of group sizes; singletons need no special case.

Summing original edge flows yields a quotient flow. Conversely, distribute each quotient block flow uniformly among original edges in its block. Each original edge then respects its own cap and every row or column receives its group total divided by its size. This is a feasible fractional original flow of equal value. Integer-capacity max-flow integrality then gives an integral original flow of the optimum value. Therefore the quotient gives exactly the same valuation screen, including every rounding step; it does not produce a stronger bound. Only use a quotient result after the requisite graph capacities and equivalences are determined. Native groups may all be singletons.

## Reproducibility

2,730 deterministic capacity cases gave exact flow equality, 2,710 with fewer capacity cells. Across those mixed nested and block-constant fixtures the dense capacity arrays shrank from 119,917 to 22,118 cells before solving. Deliberately fully symmetric stress case: 2,400 original cells to 1, equal max flow 600. These are cell counts, not timing or evidence for the native input. The native pairing remains unverified.

Runnable JavaScript body (wrap in a function):
```js
function flow(c,d,K){
 const t=1+c.length+d.length,g=Array.from({length:t+1},()=>Array(t+1).fill(0));
 for(let i=0;i<c.length;i++){g[0][1+i]=c[i];for(let j=0;j<d.length;j++)g[1+i][1+c.length+j]=K[i][j];}
 for(let j=0;j<d.length;j++)g[1+c.length+j][t]=d[j];
 let F=0;
 for(;;){
  const Q=[0],par=Array(t+1).fill(-1);par[0]=0;
  for(let a=0;a<Q.length&&par[t]<0;a++){const u=Q[a];for(let v=0;v<=t;v++)if(par[v]<0&&g[u][v]>0){par[v]=u;Q.push(v);}}
  if(par[t]<0)return F;
  let f=Infinity;for(let v=t;v!==0;v=par[v])f=Math.min(f,g[par[v]][v]);
  for(let v=t;v!==0;v=par[v]){g[par[v]][v]-=f;g[v][par[v]]+=f;}F+=f;
 }
}
function group(N,key){
 const G=new Map();
 for(let i=0;i<N;i++){const k=key(i);if(!G.has(k))G.set(k,[]);G.get(k).push(i);}
 return [...G.values()];
}
function compressed(c,d,K){
 const I=group(c.length,i=>[c[i],...K[i]].join(",")),J=group(d.length,j=>[d[j],...K.map(r=>r[j])].join(","));
 const K1=I.map(A=>J.map(B=>A.length*B.length*K[A[0]][B[0]]));
 return {F:flow(I.map(A=>A.length*c[A[0]]),J.map(B=>B.length*d[B[0]]),K1),cells:I.length*J.length};
}
let x=71177;
function rng(n){x=(Math.imul(x,1664525)+1013904223)>>>0;return (x>>>9)%n;}
let count=0,raw=0,reduced=0,smaller=0;
function test(c,d,K){const a=flow(c,d,K),b=compressed(c,d,K);
 if(a!==b.F)throw Error("flow changed");const cells=c.length*d.length;
 count++;raw+=cells;reduced+=b.cells;if(b.cells<cells)smaller++;
}
for(let trial=0;trial<1600;trial++){
 // Nested prefix supports and repeated margin/height pairs at one place.
 const N=4+rng(8),m=4+rng(8),q=[2,3,4,8,9][rng(5)];
 const kind=Array.from({length:3},()=>[1+rng(m),1+rng(30)]);
 const r=Array.from({length:N},()=>kind[rng(3)]), C=[rng(20)+1,rng(20)+1,rng(20)+1];
 const s=Array.from({length:m},()=>C[rng(3)]);
 const K=r.map(([h,d])=>s.map((e,j)=>j<h?Math.min(d,e,q-1):0));
 const round=(d,e)=>d-q*Math.max(0,Math.ceil((d-e)/q));
 const c=r.map(([,d],i)=>round(d,K[i].reduce((a,b)=>a+b,0)));
 const d=s.map((e,j)=>round(e,K.reduce((a,row)=>a+row[j],0)));
 if(c.concat(d).some(v=>v<0))continue;
 test(c,d,K);
}
for(let trial=0;trial<2000;trial++){
 const c=Array.from({length:3},()=>rng(12)),d=Array.from({length:3},()=>rng(12));
 const w=Array.from({length:3},()=>Array.from({length:3},()=>rng(8)));
 const I=Array.from({length:2+rng(10)},()=>rng(3)),J=Array.from({length:2+rng(10)},()=>rng(3));
 test(I.map(i=>c[i]),J.map(j=>d[j]),I.map(i=>J.map(j=>w[i][j])));
}
const pre={count,raw,reduced,smaller};
const C=Array(60).fill(10),D=Array(40).fill(15),K=C.map(()=>D.map(()=>3));
test(C,D,K);
return {pre,large:{raw:2400,reduced:compressed(C,D,K).cells,F:compressed(C,D,K).F}};
```
