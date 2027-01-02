'use strict';
// JShackleford project attribution. Synthetic exact BigInt regression; no independent proof claim.
function run(){
 const assert=(b,m)=>{if(!b)throw Error(m)},abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a};
 const mat=(n,m,f)=>Array.from({length:n},(_,i)=>Array.from({length:m},(_,j)=>f(i,j)));
 const eye=n=>mat(n,n,(i,j)=>i===j?1n:0n),transpose=a=>mat(a[0].length,a.length,(i,j)=>a[j][i]);
 const mul=(a,b)=>mat(a.length,b[0].length,(i,j)=>a[i].reduce((s,v,k)=>s+v*b[k][j],0n));
 const plus=(a,b)=>mat(a.length,a[0].length,(i,j)=>a[i][j]+b[i][j]),scale=(a,k)=>a.map(r=>r.map(v=>v*k)),sub=(a,b)=>plus(a,scale(b,-1n));
 const eq=(a,b)=>a.length===b.length&&a.every((r,i)=>r.every((x,j)=>x===b[i][j])),zero=a=>a.every(r=>r.every(x=>x===0n));
 const minor=(a,i,j)=>a.filter((_,k)=>k!==i).map(r=>r.filter((_,k)=>k!==j));
 const det=a=>a.length===0?1n:a.length===1?a[0][0]:a[0].reduce((s,v,j)=>s+(j%2?-1n:1n)*v*det(minor(a,0,j)),0n);
 const adj=a=>mat(a.length,a.length,(i,j)=>((i+j)%2?-1n:1n)*det(minor(a,j,i)));
 const trace=a=>a.reduce((s,r,i)=>s+r[i],0n);
 const char=a=>{const n=a.length,I=eye(n);let B=I,c=[1n];for(let k=1;k<=n;k++){const AB=mul(a,B),t=-trace(AB);assert(t%BigInt(k)===0n,"char integer");c.push(t/BigInt(k));B=plus(AB,scale(I,c[k]))}assert(zero(B),"Cayley Hamilton");return c};
 const poly=(a,c)=>{let z=scale(eye(a.length),c[0]);for(let k=1;k<c.length;k++)z=plus(mul(z,a),scale(eye(a.length),c[k]));return z};
 const v=(x,p)=>{assert(x!==0n,"valuation zero");let k=0;while(x%p===0n){x/=p;k++}return k};
 let state=20270101;
 const rnd=m=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return state%m};
 const R=[],stats={fixtures:0,noncommuting:0,nontrivialKernel:0,fullRank:0,rankZero:0,strictDenominatorImprovement:0,maxRawToExactRatio:"1",maxExactDenominator:"1",maxValuationSavings:{2:0,3:0,5:0,7:0,11:0}},witness={};
 let largestRatio=1n,largestD=1n;
 for(let batch=0;batch<100;batch++){
  const counts=[0,0,0,0,0],local={fixtures:0,strict:0,noncommuting:0,nontrivial:0};
  for(let fixture=0;fixture<20;fixture++){
   const d=3+(batch+fixture)%3,I=eye(d),e=(batch+fixture)% (d+1),E=mat(d,d,(i,j)=>i===j&&i<e?1n:0n),F=sub(I,E);
   const r=(fixture+Math.floor(batch/3))%(d+1);
   // Symmetric integer A as sum of rank-one matrices; normal, but generally not commuting with E.
   let A=scale(I,0n);
   for(let k=0;k<r;k++){
    const u=Array.from({length:d},()=>BigInt(rnd(11)-5));
    // Some fixtures force common null directions and rank-deficient projections.
    if(fixture%4===0)for(let j=0;j<Math.min(e,2);j++)u[j]=0n;
    A=plus(A,mat(d,d,(i,j)=>u[i]*u[j]));
   }
   const H=plus(F,mul(transpose(A),A)),W=[...F,...A],scaleFactor=BigInt(1+rnd(12)),B=scale(H,scaleFactor);
   assert(eq(H,mul(transpose(W),W)),"stacked gram");counts[0]++;
   assert(eq(H,transpose(H))&&eq(E,mul(E,E))&&eq(A,transpose(A)),"symmetry/projection");counts[0]++;
   const noncommuting=!eq(mul(E,A),mul(A,E));if(noncommuting){stats.noncommuting++;local.noncommuting++}
   // Independently select a maximal independent row family via its Gram determinant.
   let U=[];
   for(const row of W){const X=[...U,row];if(X.length<=d&&det(mul(X,transpose(X)))!==0n)U=X}
   const rank=U.length,nullity=d-rank;
   const c=char(B);let last=c.length-1;while(last>0&&c[last]===0n)last--;
   assert(last===rank,"rank and char nullity");counts[1]++;
   assert(c.slice(rank+1).every(x=>x===0n)&&c[rank]!==0n,"exact nullity");counts[1]++;
   const g=c.slice(0,rank+1),raw=g[rank],N=poly(B,g);
   assert(zero(mul(B,N))&&eq(mul(N,N),scale(N,raw)),"spectral projection");counts[2]++;
   assert(eq(N,transpose(N))&&trace(N)===BigInt(nullity)*raw&&zero(mul(W,N)),"projector trace, symmetry, kernel");counts[2]++;
   // Independent row-space projector, denominator det(UU^T).
   let Dg=1n,M=I;
   if(rank){const G=mul(U,transpose(U));Dg=det(G);M=sub(scale(I,Dg),mul(mul(transpose(U),adj(G)),U))}
   assert(Dg>0n&&eq(scale(N,Dg),scale(M,raw)),"Gram projector equality");counts[3]++;
   let q=abs(raw);for(const x of N.flat())q=gcd(q,x);
   const D=abs(raw)/q,sign=raw<0n?-1n:1n,J=N.map(row=>row.map(x=>sign*x/q));
   let h=D;for(const x of J.flat())h=gcd(h,x);
   assert(h===1n&&eq(scale(J,raw),scale(N,D)),"primitive denominator");counts[3]++;
   assert(Dg%D===0n&&abs(raw)%D===0n,"denominator divides both bounds");counts[3]++;
   const rawH=char(H)[rank],NH=poly(H,char(H).slice(0,rank+1));
   assert(raw===rawH*scaleFactor**BigInt(rank)&&eq(N,scale(NH,scaleFactor**BigInt(rank))),"scaling");counts[4]++;
   for(const p of [2n,3n,5n,7n,11n]){
    let minimum=v(raw,p);for(const x of N.flat())if(x!==0n)minimum=Math.min(minimum,v(x,p));
    const predicted=v(raw,p)-minimum;assert(v(D,p)===predicted,"local exact denominator");counts[4]++;
    stats.maxValuationSavings[String(p)]=Math.max(stats.maxValuationSavings[String(p)],minimum)
   }
   const ratio=abs(raw)/D;stats.fixtures++;local.fixtures++;
   if(rank===0)stats.rankZero++;if(rank===d)stats.fullRank++;
   if(rank>0&&rank<d){stats.nontrivialKernel++;local.nontrivial++}
   if(ratio>1n){stats.strictDenominatorImprovement++;local.strict++}
   if(ratio>largestRatio){largestRatio=ratio;witness.largestRatio={batch,fixture,dimension:d,rank,raw:abs(raw).toString(),D:D.toString(),ratio:ratio.toString()}}
   if(D>largestD)largestD=D;
   if(rank>0&&rank<d&&D>1n&&!witness.nonintegral){witness.nonintegral={dimension:d,rank,E:E.map(r=>r.map(String)),A:A.map(r=>r.map(String)),scale:String(scaleFactor),raw:String(abs(raw)),exactDenominator:String(D),primitiveNumerator:J.map(r=>r.map(String))}}
  }
  for(let k=0;k<5;k++)R.push({id:501+5*batch+k,topic:["Stacked Gram and symmetry","Exact rank and characteristic nullity","Spectral polynomial projector","Independent Gram projector and primitive denominator","Scaling and five local valuations"][k],checks:counts[k],status:"PASS_AT_STATED_SCOPE",detail:local});
 }
 stats.maxRawToExactRatio=largestRatio.toString();stats.maxExactDenominator=largestD.toString();
 assert(R.length===500,"ledger length");
 return {stats,witness,checks:R.reduce((s,r)=>s+r.checks,0),records:R,scope:"Synthetic integer Euclidean fixtures; no actual arithmetic Hecke matrix or master benchmark computed."}
}
console.log(JSON.stringify(run(),null,2));
