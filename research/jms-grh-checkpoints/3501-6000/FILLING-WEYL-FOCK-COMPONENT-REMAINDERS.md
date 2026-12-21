# JShackleford–Miles checkpoint: keep residue totals separate across support components

This extends the [joint remainder-flow screen](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/8dfd04a6451a77e56f6e7338c58cc6ce6c79f0e8/research/jms-grh-checkpoints/3501-6000/FILLING-WEYL-FOCK-REMAINDER-FLOW.md). It is conditional on certified margins and a safe common-support superset from the same pinned Weyl polynomial definitions. No native support densities or speed measurements are assumed.

Drop positions incident to a zero margin. In the resulting bipartite support graph, consider each connected component, including isolated vertices. If its row and column totals differ, no possible common monomial can exist: all exponent mass of the component must stay inside it. Otherwise let D_j be its common degree. At q=p^e the remainder mass in that component is at most the component's flow F_j and is congruent to D_j mod q. Thus the quotient mass is at least ceil((D_j-F_j)/q). If F_j < D_j mod q, no match exists. Sum the quotient bounds per component and per scale; the result is a lower bound on the factorial valuation. It does not add row and column bounds for the same mass.

The max flow of the original disconnected network is the sum of the component maxima, so the old bound rounds once globally. The new bound rounds each component separately; sum of ceilings is at least the ceiling of the sum, with equality when no rounding precision is saved. This also allows independent smaller networks rather than one larger network; actual runtime has not been measured. A useful execution order is: graph and degree balance, cheap per-component margin test, then joint flow only where the cap is still undecided. If the common support graph is connected, the decomposition gives no additional precision.

Extended deterministic replay: 14,000 exact comparisons on block-support fixtures, 102 strict improvements over the previous global flow, and no factorial-bound violations. The cheaper component margin test alone matched component flow in 11,360 cases. The first strict comparison (p=3) moved 29 to 30 against exact factorial valuation 34; the cheap test gave 28. Ordinary 2×3 and smaller disconnected fixtures (78,884 checks) showed no gain over global flow, so the improvement is structure-dependent. A deliberately unbalanced diagonal fixture correctly rejects any common monomial. The native pairing remains unverified. Benchmark unchanged; no independent RH proof.

JavaScript replay body, to run inside a function:
```js
function prev(rows,cols,S,p){
let B=0;const D=rows.reduce((a,b)=>a+b,0);for(let q=p;q<=D;q*=p){
const K=rows.map((m,i)=>cols.map((n,j)=>S[i][j]?Math.min(m,n,q-1):0));
const r=rows.reduce((a,m,i)=>a+Math.max(0,Math.ceil((m-K[i].reduce((x,y)=>x+y,0))/q)),0);
const c=cols.reduce((a,n,j)=>a+Math.max(0,Math.ceil((n-K.reduce((x,row)=>x+row[j],0))/q)),0);
B+=Math.max(r,c);}return B;
}
function flowBound(rows,cols,S,p){
 const D=rows.reduce((a,b)=>a+b,0);let B=0;
 for(let q=p;q<=D;q*=p){
   const K=rows.map((m,i)=>cols.map((n,j)=>S[i][j]?Math.min(m,n,q-1):0));
   const round=(m,k)=>m-q*Math.max(0,Math.ceil((m-k)/q));
   const R=rows.map((m,i)=>round(m,K[i].reduce((a,b)=>a+b,0)));
   const C=cols.map((n,j)=>round(n,K.reduce((a,k)=>a+k[j],0)));
   if([...R,...C].some(x=>x<0))return Infinity; // no feasible common monomial
   const s=0,t=1+rows.length+cols.length;
   const G=Array.from({length:t+1},()=>Array(t+1).fill(0));
   R.forEach((r,i)=>{G[s][1+i]=r;K[i].forEach((k,j)=>G[1+i][1+R.length+j]=k);});
   C.forEach((c,j)=>G[1+R.length+j][t]=c);
   let f=0;
   while(true){
     const par=Array(t+1).fill(-1),queue=[s];par[s]=s;
     for(let a=0;a<queue.length&&par[t]<0;a++){
       const u=queue[a];for(let v=0;v<=t;v++)if(par[v]<0&&G[u][v]>0){par[v]=u;queue.push(v);}
     }
     if(par[t]<0)break;
     let g=Infinity;for(let v=t;v!==s;v=par[v])g=Math.min(g,G[par[v]][v]);
     for(let v=t;v!==s;v=par[v]){G[par[v]][v]-=g;G[v][par[v]]+=g;} f+=g;
   }
   if(f<D%q)return Infinity;
   B+=Math.ceil((D-f)/q);
 }
 return B;
}

function componentBound(rows,cols,S,p,solver=flowBound){
 const m=rows.length,n=cols.length;
 const G=Array.from({length:m+n},()=>[]);
 for(let i=0;i<m;i++)for(let j=0;j<n;j++)if(S[i][j]&&rows[i]>0&&cols[j]>0){G[i].push(m+j);G[m+j].push(i);}
 const seen=new Set();let B=0;
 for(let k=0;k<m+n;k++){
   if(seen.has(k))continue;const Q=[k];seen.add(k);
   for(let i=0;i<Q.length;i++)for(const j of G[Q[i]])if(!seen.has(j)){Q.push(j);seen.add(j);}
   const I=Q.filter(i=>i<m),J=Q.filter(j=>j>=m).map(j=>j-m);
   const r=I.map(i=>rows[i]),c=J.map(j=>cols[j]);
   const d=r.reduce((a,b)=>a+b,0);
   if(d!==c.reduce((a,b)=>a+b,0))return Infinity;
   if(d>0)B+=solver(r,c,I.map(i=>J.map(j=>S[i][j])),p);
 }
 return B;
}
function vfact(n,p){let v=0;while(n>=p){n=Math.floor(n/p);v+=n;}return v;}
let x=574771;
function rng(n){x=(Math.imul(x,1664525)+1013904223)>>>0;return (x>>>8)%n;}
let strict=0, cheapEqual=0, sample=null, total=0, rest=0;
function gen(){
 const A=Array.from({length:3},()=>Array.from({length:4},()=>rng(3)?rng(16):0));
 const S=A.map(row=>row.map(a=>a>0||rng(2)===1));
 return {A,S,r:A.map(r=>r.reduce((s,k)=>s+k,0)),c:A[0].map((_,j)=>A.reduce((s,r)=>s+r[j],0))};
}
for(let k=0;k<3500;k++){
 const a=gen(),b=gen(),z=[false,false,false,false];
 const S=[...a.S.map(r=>[...r,...z]),...b.S.map(r=>[...z,...r])],r=[...a.r,...b.r],c=[...a.c,...b.c];
 for(const p of [2,3,5,7]){
 const old=flowBound(r,c,S,p),now=componentBound(r,c,S,p),cheap=componentBound(r,c,S,p,prev);
 const v=[...a.A,...b.A].flat().reduce((s,d)=>s+vfact(d,p),0);
 if(!(now>=old&&now<=v&&cheap<=now))throw Error("comparison");
 if(now>old){strict++;sample??={a,b,p,old,now,cheap,v};}
 if(now===cheap)cheapEqual++;
 total++;
 }
}
return {total,strict,cheapEqual,sample};
```
