# JShackleford–Miles checkpoint: joint remainder-flow screen for Weyl entries

**Status:** exact lemma and model replay; no verified native pairing or improved Hecke benchmark. This is a fallback reduction when the native data are unavailable, not an independent proof.

[Prior factorial screen](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/f56cda8622813bbc4ce58c997a27b383889c8832/research/jms-grh-checkpoints/3501-6000/FILLING-WEYL-FOCK-FACTORIAL-VALUATION.md) checked the rows and columns separately. Here the fixed row totals m_i, column totals n_j and common support superset S are the same. Their interpretation still uses the pinned [Fock and minor definitions](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/GLn/SchurModule/Basic.lean#L85-L119), and the Weyl middle-matrix conversion still uses the upstream Gram identity.

## Exact sufficient screen

For q = p^e, set K_ij = min(m_i,n_j,q-1) on S and zero otherwise. Let R_i be the largest integer at most min(m_i,sum_j K_ij) congruent to m_i modulo q; define C_j by columns. Negative R_i or C_j is an impossibility certificate. Otherwise run max flow on source → rows → columns → sink with capacities R_i, K_ij, C_j. Every matching monomial's matrix of remainders routes a feasible flow, so its total remainder is at most the maximum F_q. Its total remainder is also congruent to the common degree D modulo q. If F_q < D mod q, no common monomial exists; otherwise the quotient sum is at least ceil((D-F_q)/q). Add these bounds over powers q at most D to bound the factorial valuation. The resulting divisibility applies to the integer pairing by termwise divisibility. A bound reaching the precision cap permits a modular zero, not a claim of exact zero.

This dominates the prior per-scale bound: the trivial source and sink cuts have capacities sum_i R_i and sum_j C_j, and their best bound is precisely the prior max of the separate row and column quotients. Interior cuts can do strictly better. You can use any explicitly exhibited cut capacity instead of running max flow, because it is an upper bound on F_q. In production, try the cheaper prior screen first and use joint cuts only near the precision threshold; no speedup from full max flows is asserted.

## Replay

125,000 exact factorial-term comparisons across p=2,3,5,7 on small 2×3 exponent arrays with full and exact occupied support masks. No bound exceeded the directly computed valuation. The joint screen was stronger in 2,184 comparisons. For A=[[2,4,0],[4,0,0]], p=2, with the stated occupied-support mask, the prior bound is 5, the flow bound 7, and the exact factorial valuation 7. These are small term fixtures, not native entry counts or a timing benchmark. The actual principal-level pairing inputs are still unverified.

Runnable JavaScript replay body (wrap in a function):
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
function vfact(n,p){let v=0;while(n>=p){n=Math.floor(n/p);v+=n;}return v;}
let count=0, strict=0, most=0, example=null;
for(let n=0;n<15625;n++){
 let x=n;const a=Array.from({length:6},()=>{let y=x%5;x=Math.floor(x/5);return y;});
 const r=[a[0]+a[1]+a[2],a[3]+a[4]+a[5]],c=[a[0]+a[3],a[1]+a[4],a[2]+a[5]];
 for(const S of [[[true,true,true],[true,true,true]],[a.slice(0,3).map(Boolean),a.slice(3).map(Boolean)]]){
 for(const p of [2,3,5,7]){
  const v=a.reduce((b,w)=>b+vfact(w,p),0),old=prev(r,c,S,p),next=flowBound(r,c,S,p);
  if(!(old<=next&&next<=v))throw Error("comparison");
  if(next>old){strict++;if(next-old>most){most=next-old;example={a,p,S,old,next,v};}}
  count++;
 }}
}
return {count,strict,most,example};

```
