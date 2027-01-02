'use strict';
// JShackleford project attribution; exact synthetic regression.
function run(){
 const ok=(b,m)=>{if(!b)throw Error(m)},abs=x=>x<0n?-x:x;
 const M=(n,m,f)=>Array.from({length:n},(_,i)=>Array.from({length:m},(_,j)=>f(i,j)));
 const I=n=>M(n,n,(i,j)=>i===j?1n:0n),T=a=>M(a[0].length,a.length,(i,j)=>a[j][i]),mul=(a,b)=>M(a.length,b[0].length,(i,j)=>a[i].reduce((s,v,k)=>s+v*b[k][j],0n));
 const eq=(a,b)=>a.every((r,i)=>r.every((x,j)=>x===b[i][j]));
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const minor=(a,i,j)=>a.filter((_,k)=>k!==i).map(r=>r.filter((_,k)=>k!==j));
 const det=a=>a.length===0?1n:a.length===1?a[0][0]:a[0].reduce((s,x,j)=>s+(j%2?-1n:1n)*x*det(minor(a,0,j)),0n);
 const adj=a=>M(a.length,a.length,(i,j)=>( (i+j)%2?-1n:1n)*det(minor(a,j,i)));
 const val=(x,p)=>{if(x===0n)return Infinity;let k=0;while(x%p===0n){x/=p;k++}return k};
 const primes=[2n,3n,5n,7n,11n,13n];
 let seed=20270102;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n};
 // Modular elimination is self-contained: no determinant or rational inverse used.
 function diagonalize(C,F,p,L){
  const n=C.length,q=p**BigInt(L),mod=x=>((x%q)+q)%q,red=a=>a.map(r=>r.map(mod));
  const A=red(C),U=I(n),V=I(n),B=red(F);
  function inverse(x){let a=x,b=q,s=1n,t=0n;while(b){let z=a/b;[a,b]=[b,a-z*b];[s,t]=[t,s-z*t]}ok(a===1n,"nonunit");return mod(s)}
  const rowSwap=(a,i,j)=>{[a[i],a[j]]=[a[j],a[i]]};
  const colSwap=(a,i,j)=>{for(const r of a)[r[i],r[j]]=[r[j],r[i]]};
  const rowScale=(a,i,c)=>{a[i]=a[i].map(x=>mod(x*c))};
  const rowAdd=(a,i,j,c)=>{a[i]=a[i].map((x,k)=>mod(x+c*a[j][k]))};
  const colAdd=(a,i,j,c)=>{for(const r of a)r[i]=mod(r[i]+c*r[j])};
  const s=[];
  for(let k=0;k<n;k++){
   let best=L,ri=-1,cj=-1;
   for(let i=k;i<n;i++)for(let j=k;j<n;j++){let z=val(A[i][j],p);if(z<best){best=z;ri=i;cj=j}}
   if(ri<0)return {complete:false,known:s.length};
   [A,U,B].forEach(a=>rowSwap(a,k,ri));[A,V].forEach(a=>colSwap(a,k,cj));
   const pv=p**BigInt(best),iv=inverse(A[k][k]/pv);
   [A,U,B].forEach(a=>rowScale(a,k,iv));
   for(let i=k+1;i<n;i++){ok(A[i][k]%pv===0n,"row pivot divisibility");const z=-(A[i][k]/pv);[A,U,B].forEach(a=>rowAdd(a,i,k,z))}
   for(let j=k+1;j<n;j++){ok(A[k][j]%pv===0n,"column pivot divisibility");const z=-(A[k][j]/pv);[A,V].forEach(a=>colAdd(a,j,k,z))}
   s.push(best);
  }
  let e=0;
  for(let i=0;i<n;i++)for(const x of B[i])e=Math.max(e,s[i]-Math.min(L,val(x,p)));
  return {complete:true,s,e,A,U,V,B,L};
 }
 const records=[],stats={fixtures:0,localProblems:0,strictDetSavings:0,strictSmithSavings:0,nonintegral:0,zeroRhs:0,adaptiveRetries:0,precisionBelowDetValuation:0,maxPrecision:0,maxDetValuation:0,maxExponent:0,maxDetSaving:0,maxSmithSaving:0,primeStats:{}},witness={};
 for(const p of primes)stats.primeStats[String(p)]={cases:0,nonintegral:0,strictDetSavings:0,strictSmithSavings:0,maxPrecision:0,maxExponent:0};
 for(let f=0;f<500;f++){
  const d=2+f%4,k=1+Math.floor(f/4)%3,target=primes[f%6],Q=I(d);
  for(let j=0;j<d+4;j++){let a=rnd(d),b=(a+1+rnd(d-1))%d,c=BigInt(rnd(9)-4);for(let l=0;l<d;l++)Q[a][l]+=c*Q[b][l]}
  const powers=Array.from({length:d},(_,i)=>target**BigInt((f%10===0?16:0)+rnd(9))*(primes[(f+i+1)%6]**BigInt(rnd(4))));
  const C=mul(mul(T(Q),M(d,d,(i,j)=>i===j?powers[i]:0n)),Q);
  const rhs=M(d,k,(i,j)=>f%19===0?0n:BigInt(rnd(19)-9)*(target**BigInt(rnd(8)))*(f%5===0?powers[i]:1n));
  const F=mul(T(Q),rhs);
  const c=det(C),ac=adj(C),N=mul(ac,F),D=c/N.flat().reduce((g,x)=>gcd(g,x),c),S=c/ac.flat().reduce((g,x)=>gcd(g,x),c);
  ok(c>0n&&eq(mul(C,ac),M(d,d,(i,j)=>i===j?c:0n)),"exact oracle");
  ok(eq(mul(C,N),F.map(r=>r.map(x=>x*c))),"rational equation");
  stats.fixtures++;
  for(let j=0;j<6;j++){
   const p=primes[j],ps=stats.primeStats[String(p)],vd=val(c,p),vs=val(S,p),truth=val(D,p);
   let L=1,retries=0,a=diagonalize(C,F,p,L);
   while(!a.complete){L*=2;retries++;ok(L<=128,"precision cap");a=diagonalize(C,F,p,L)}
   const q=p**BigInt(L),mod=x=>((x%q)+q)%q,red=x=>x.map(r=>r.map(mod));
   ok(eq(red(mul(mul(a.U,C),a.V)),a.A),"transformation");
   ok(eq(red(mul(a.U,F)),a.B),"rhs transformation");
   ok(val(det(a.U),p)===0&&val(det(a.V),p)===0,"invertibility");
   ok(eq(a.A,M(d,d,(i,l)=>i===l?p**BigInt(a.s[i]):0n)),"diagonal");
   ok(a.s.every((v,i)=>i===0||v>=a.s[i-1]),"ordered valuations");
   ok(a.s.reduce((x,y)=>x+y,0)===vd&&a.s[d-1]===vs,"Smith and determinant oracle");
   ok(a.e===truth,"exact exponent oracle");
   const passes=e=>a.B.every((r,i)=>r.every(x=>(x*p**BigInt(e))%(p**BigInt(a.s[i]))===0n));
   ok(passes(a.e),"sufficient exponent");
   ok(a.e===0||!passes(a.e-1),"minimal exponent");
   ok(L>vs&&a.e<=vs&&vs<=vd,"precision and bounds");
   const record=[3001+6*f+j,String(p),d,k,L,retries,a.s,vd,vs,a.e,10];
   records.push(record);stats.localProblems++;ps.cases++;
   if(a.e>0){stats.nonintegral++;ps.nonintegral++}
   if(F.every(r=>r.every(x=>x===0n)))stats.zeroRhs++;
   if(vd>a.e){stats.strictDetSavings++;ps.strictDetSavings++}
   if(vs>a.e){stats.strictSmithSavings++;ps.strictSmithSavings++}
   if(L<vd)stats.precisionBelowDetValuation++;
   stats.adaptiveRetries+=retries;stats.maxPrecision=Math.max(stats.maxPrecision,L);ps.maxPrecision=Math.max(ps.maxPrecision,L);stats.maxDetValuation=Math.max(stats.maxDetValuation,vd);stats.maxExponent=Math.max(stats.maxExponent,a.e);ps.maxExponent=Math.max(ps.maxExponent,a.e);
   if(vd-a.e>stats.maxDetSaving){stats.maxDetSaving=vd-a.e;witness.maxDet={checkpoint:record[0],p:String(p),dimension:d,precision:L,detValuation:vd,smithExponent:vs,exactExponent:a.e}}
   if(vs-a.e>stats.maxSmithSaving){stats.maxSmithSaving=vs-a.e;witness.maxSmith={checkpoint:record[0],p:String(p),dimension:d,precision:L,detValuation:vd,smithExponent:vs,exactExponent:a.e}}
   if(a.e>0&&vd-a.e>(witness.nonintegral?.saving??-1)){witness.nonintegral={checkpoint:record[0],p:String(p),dimension:d,precision:L,detValuation:vd,smithExponent:vs,exactExponent:a.e,saving:vd-a.e,C:C.map(r=>r.map(String)),F:F.map(r=>r.map(String))}}
  }
 }
 ok(records.length===3000&&records[2999][0]===6000,"range");
 return {scope:"Synthetic exact integer systems; no genuine Hecke matrix evaluated. Six local checkpoints per fixture.",stats,witness,checks:records.length*10+stats.fixtures*2,columns:["checkpoint","prime","rank","rhsColumns","precision","retries","smithValuations","detValuation","smithExponent","exactExponent","checks"],records};
}
console.log(JSON.stringify(run(),null,2));
