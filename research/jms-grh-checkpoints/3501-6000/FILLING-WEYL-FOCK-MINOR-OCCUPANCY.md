# JShackleford–Miles checkpoint: count eligible minors before expanding them

**Status:** source-grounded divisibility screen and exact small minor-product checks. No native pairing data, native timing, or change in the Hecke benchmark.

Each integer tableau basis polynomial is a product of minors, and a height-h minor uses the first h columns. See the pinned [Basic.lean definitions](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/GLn/SchurModule/Basic.lean#L85-L119). For a fixed row i and column j, one determinant term uses variable (i,j) at most once because a column is used once in each determinant term. It can appear only in factors containing row i with height greater than j in zero-based indexing. Let U_ij(T) count those factors, with multiplicities. Every monomial exponent is at most U_ij(T); cancellation cannot create extra monomials. For a common monomial of two basis products, take the minimum of their occupancy counts.

In the [remainder-flow screen](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/8dfd04a6451a77e56f6e7338c58cc6ce6c79f0e8/research/jms-grh-checkpoints/3501-6000/FILLING-WEYL-FOCK-REMAINDER-FLOW.md), replace the cell cap by the minimum of its old cap and this occupancy count. A true remainder continues to satisfy it, so the usual row/column congruence caps and maximum-flow certificate remain sound. It can only tighten the screening bound. Counts are available without polynomial expansion: count listed diagram columns by row and height, then take a suffix sum over height for each row. If grouping vertices to solve flow, group by refreshed capacities (equal row margin and prefix length alone no longer suffice).

Exact expansion replay: 1,500 small minor-product pairs, including 377 distinct pairs with the same margins, times p=2,3,5 yields 4,500 comparisons. Six bounds strictly improved, no bound exceeded the direct integer Fock valuation, and occupancy pruning certified one additional zero modulo p^4 (42 versus 41). This is a modest fixture gain and no native speed claim. Native pairing inputs remain unverified; no independent Riemann Hypothesis proof.

Runnable JS body (wrap in a function):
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

function margins(M,N,W){return [Array.from({length:N},(_,i)=>M.reduce((v,T)=>v+Number(T.includes(i)),0)),Array.from({length:W},(_,j)=>M.reduce((v,T)=>v+Number(j<T.length),0))];}
function cell(M,i,j){return M.reduce((v,T)=>v+Number(T.includes(i)&&j<T.length),0);}
function bound(A,B,p,tight) {
 const N=4,W=3, [r,s]=margins(A,N,W),[r2,s2]=margins(B,N,W);
 if(r.join()!=r2.join()||s.join()!=s2.join())return Infinity;
 const D=r.reduce((a,b)=>a+b,0);let out=0;
 for(let q=p;q<=D;q*=p){
 const K=r.map((m,i)=>s.map((n,j)=>{
   const u=Math.min(cell(A,i,j),cell(B,i,j));
   return u===0?0:Math.min(m,n,q-1,tight?u:Infinity);
 }));
 const round=(m,k)=>m-q*Math.max(0,Math.ceil((m-k)/q));
 const R=r.map((m,i)=>round(m,K[i].reduce((a,b)=>a+b,0))),C=s.map((n,j)=>round(n,K.reduce((a,row)=>a+row[j],0)));
 if(R.concat(C).some(x=>x<0))return Infinity;
 const F=flow(R,C,K);
 if(F<D%q)return Infinity;
 out+=Math.ceil((D-F)/q);
 }
 return out;
}
const perms={1:[[[0],1]],2:[[[0,1],1],[[1,0],-1]],3:[[[0,1,2],1],[[0,2,1],-1],[[1,0,2],-1],[[1,2,0],1],[[2,0,1],1],[[2,1,0],-1]]};
function poly(M){
 let P=new Map([["0".repeat(12),1n]]);
 for(const T of M){
 const Q=new Map();
 for(const [k,v] of P)for(const [perm,sign] of perms[T.length]){
 const a=k.split("").map(Number);for(let j=0;j<T.length;j++)a[3*T[j]+perm[j]]++;
 const key=a.join(""); Q.set(key,(Q.get(key)||0n)+BigInt(sign)*v);
 }
 P=Q;
 }
 return P;
}
function fact(x){let f=1n;for(let i=2;i<=x;i++)f*=BigInt(i);return f;}
function fp(P,Q){let a=0n;for(const [k,v] of P){const u=Q.get(k)||0n;if(v&&u)a+=v*u*k.split("").reduce((z,d)=>z*fact(Number(d)),1n);}return a;}
function vp(x,p){if(x===0n)return Infinity;const q=BigInt(p);let v=0;while(x%q===0n){x/=q;v++;}return v;}
let x=881793;
function rng(n){x=(Math.imul(x,1664525)+1013904223)>>>0;return (x>>>9)%n;}
let count=0, strict=0, plain=0,tight4=0,off=0;
for(let k=0;k<1500;k++){
 const M=Array.from({length:2+rng(6)},()=>{const h=1+rng(3),a=[];while(a.length<h){const i=rng(4);if(!a.includes(i))a.push(i);} return a.sort((a,b)=>a-b);});
 const N=M.map(T=>T.slice());
 const a=rng(N.length),b=rng(N.length),i=rng(N[a].length),j=rng(N[b].length);
 if(a!==b&&!N[a].includes(N[b][j])&&!N[b].includes(N[a][i])){[N[a][i],N[b][j]]=[N[b][j],N[a][i]];N[a].sort((x,y)=>x-y);N[b].sort((x,y)=>x-y);if(N.join()!==M.join())off++;}
 const value=fp(poly(M),poly(N));
 for(const p of [2,3,5]){
 const v=vp(value,p),u=bound(M,N,p,false),w=bound(M,N,p,true);
 if(!(u<=w&&w<=v))throw Error("Fock error");
 if(w>u)strict++;if(u>=4)plain++;if(w>=4)tight4++;count++;
 }
}
return {count,strict,plain,tight4,off};
```
