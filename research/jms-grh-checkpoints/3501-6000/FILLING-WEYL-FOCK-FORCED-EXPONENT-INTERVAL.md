# JShackleford–Miles checkpoint: incorporate forced exponents in the Weyl remainder screen

Status: exact local screen and model replay only; not a computed principal-level pairing.

A height-one minor in row i is exactly x_(i,0), by [Basic.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/GLn/SchurModule/Basic.lean#L85-L119). All monomials therefore contain at least the corresponding multiplicity of that variable. For a common exponent use the larger lower bound L from the two polynomials and the smaller upper bound U from [minor occupancy](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/84dd4359bbe0a71cdc61c5057e0c34e83e82b6e5/research/jms-grh-checkpoints/3501-6000/FILLING-WEYL-FOCK-MINOR-OCCUPANCY.md). If L>U, there is no common monomial. Discarding impossible combinations of exponents is fine; the interval need not be exact support.

For q=p^e, if floor(L/q)=floor(U/q), the possible remainders are between ell=L mod q and u=U mod q. Otherwise use ell=0 and u=q−1, because a boundary crossing contains both extrema even if the interior union has a gap. Conduct the earlier row/column upper rounding with these new upper caps (still taking the minimum with the original upper caps). Subtract ell cellwise from each allowed upper cap, and subtract the row/column sums of ell from the corresponding node caps. If any node cap becomes negative, no matching exponent is possible. The maximum residual flow plus sum ell is an upper bound on the total remainder; the usual ceil((D−F)/q) yields the factorial bound. Because each allowed flow respects a subset of the prior flow constraints, this screen cannot weaken the occupancy test. It may be used only where the margins, intervals and cap are certified.

Replayed the same 4,500 exact minor-product/p comparisons as the occupancy checkpoint to isolate the effect of changing the test. Seven bounds strictly tightened; the number of fixtures screened at p^4 remained 42. Thus the fixture gain is small and did not produce an additional skip at that cutoff. Next prioritize recovering the native inputs or direct contraction data over further small refinements to this screen. No source-instance pairing, native speed gain, or improved Hecke benchmark.

Runnable JavaScript replay body (wrap in a function):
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
function bound(A,B,p,mode) {
 const N=4,W=3, [r,s]=margins(A,N,W),[r2,s2]=margins(B,N,W);
 if(r.join()!=r2.join()||s.join()!=s2.join())return Infinity;
 const L=r.map((_,i)=>s.map((_,j)=>j?0:Math.max(A.filter(T=>T.length===1&&T[0]===i).length,B.filter(T=>T.length===1&&T[0]===i).length)));
 const U=r.map((_,i)=>s.map((_,j)=>Math.min(cell(A,i,j),cell(B,i,j))));
 if(mode===2&&L.some((row,i)=>row.some((v,j)=>v>U[i][j])))return Infinity;
 const D=r.reduce((a,b)=>a+b,0);let out=0;
 for(let q=p;q<=D;q*=p){
 const K=r.map((m,i)=>s.map((n,j)=>{
   const u=U[i][j],l=L[i][j];if(u===0)return 0;
   const maxResidue=Math.floor(l/q)===Math.floor(u/q)?u%q:q-1;
   return Math.min(m,n,q-1,mode===2?maxResidue:u);
 }));
 const round=(m,k)=>m-q*Math.max(0,Math.ceil((m-k)/q));
 const R=r.map((m,i)=>round(m,K[i].reduce((a,b)=>a+b,0))),C=s.map((n,j)=>round(n,K.reduce((a,row)=>a+row[j],0)));
 if(R.concat(C).some(x=>x<0))return Infinity;
 const lo=L.map((row,i)=>row.map((l,j)=>mode===2&&Math.floor(l/q)===Math.floor(U[i][j]/q)?l%q:0));
 const rcap=R.map((v,i)=>v-lo[i].reduce((a,b)=>a+b,0));
 const ccap=C.map((v,j)=>v-lo.reduce((a,row)=>a+row[j],0));
 if(rcap.concat(ccap).some(v=>v<0))return Infinity;
 const F=flow(rcap,ccap,K.map((row,i)=>row.map((v,j)=>v-lo[i][j])))+
   lo.reduce((a,row)=>a+row.reduce((b,w)=>b+w,0),0);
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
 const v=vp(value,p),u=bound(M,N,p,1),w=bound(M,N,p,2);
 if(!(u<=w&&w<=v))throw Error("Fock error");
 if(w>u)strict++;if(u>=4)plain++;if(w>=4)tight4++;count++;
 }
}
return {count,strict,plain,tight4,off};
```
