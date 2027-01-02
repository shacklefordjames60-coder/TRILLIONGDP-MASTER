'use strict';
// JShackleford project attribution; exact synthetic regression.
function run(){
const ok=(x,m)=>{if(!x)throw Error(m)},abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
const mat=(n,m,f)=>Array.from({length:n},(_,i)=>Array.from({length:m},(_,j)=>f(i,j)));
const I=n=>mat(n,n,(i,j)=>i===j?1n:0n),T=a=>mat(a[0].length,a.length,(i,j)=>a[j][i]);
const mul=(a,b)=>mat(a.length,b[0].length,(i,j)=>a[i].reduce((s,x,k)=>s+x*b[k][j],0n));
const sc=(a,k)=>a.map(r=>r.map(x=>x*k)),sub=(a,b)=>mat(a.length,a[0].length,(i,j)=>a[i][j]-b[i][j]);
const eq=(a,b)=>a.length===b.length&&a[0].length===b[0].length&&a.every((r,i)=>r.every((x,j)=>x===b[i][j]));
const zero=a=>a.every(r=>r.every(x=>x===0n));
const minor=(a,i,j)=>a.filter((_,k)=>k!==i).map(r=>r.filter((_,k)=>k!==j));
const det=a=>a.length===0?1n:a.length===1?a[0][0]:a[0].reduce((s,v,j)=>s+(j%2?-1n:1n)*v*det(minor(a,0,j)),0n);
const adj=a=>mat(a.length,a.length,(i,j)=>( (i+j)%2?-1n:1n)*det(minor(a,j,i)));
const content=(d,a)=>a.flat().reduce((g,x)=>gcd(g,x),abs(d));
const val=(x,p)=>{if(x===0n)return Infinity;let n=0;while(x%p===0n){x/=p;n++}return n};
let rng=20270101;const rnd=n=>{rng^=rng<<13;rng^=rng>>>17;rng^=rng<<5;return (rng>>>0)%n};
const rec=[],stats={fixtures:0,unimodular:0,nonunimodular:0,strictGramReduction:0,strictNonunimodularReduction:0,strictUnimodularReduction:0,strictDetReduction:0,nonintegral:0,localChecks:0,maxDenominator:"1",maxDetToDenRatio:"1",maxGramToDenRatio:"1",maxLocalSavings:{2:0,3:0,5:0,7:0,11:0,13:0}},witness={};let maxD=1n,maxRatio=1n,maxG=1n;
for(let b=0;b<400;b++){
 const counts=[0,0,0,0,0],summary={fixtures:4,unimodular:0,strictGramReduction:0,strictDetReduction:0};
 for(let j=0;j<4;j++){
  const d=3+(b+j)%4,k=1+(Math.floor(b/4)+j)%(d-1),Q=I(d),Qi=I(d);
  // Elementary integral row operations with simultaneous inverse column operations.
  for(let s=0;s<d+3;s++){const a=rnd(d),z=(a+1+rnd(d-1))%d,t=BigInt(rnd(7)-3);for(let l=0;l<d;l++)Q[a][l]+=t*Q[z][l];for(let l=0;l<d;l++)Qi[l][z]-=t*Qi[l][a]}
  const K=Q.map(r=>r.slice(0,k)),L=Qi.slice(0,k),J=Qi.slice(k),g=Array.from({length:d},()=>j%2===0?1n:BigInt(1+rnd(9))),G=mat(d,d,(i,l)=>i===l?g[i]:0n),delta=g.reduce((s,v)=>s*v,1n);
  ok(eq(mul(Q,Qi),I(d))&&eq(mul(Qi,Q),I(d)),"inverse");counts[0]++;
  ok(eq(mul(L,K),I(k))&&zero(mul(J,K))&&det(Q)===1n,"primitive kernel");counts[0]++;
  const C=mul(mul(T(K),G),K),c=det(C),Ac=adj(C);
  ok(c>0n&&eq(mul(C,Ac),sc(I(k),c)),"Gram inverse");counts[1]++;
  const N=mul(mul(mul(K,Ac),T(K)),G);
  ok(eq(mul(N,N),sc(N,c))&&eq(mul(N,K),sc(K,c)),"idempotence");counts[1]++;
  ok(eq(mul(T(N),G),mul(G,N))&&zero(mul(J,N)),"self adjoint image");counts[1]++;
  // Independent annihilator-side projector, using adjugate of ambient metric.
  const AG=mat(d,d,(i,l)=>i===l?delta/g[i]:0n),M=mul(mul(J,AG),T(J)),m=det(M),Am=adj(M);
  ok(m>0n&&eq(mul(G,AG),sc(I(d),delta)),"ambient inverse");counts[2]++;
  const NN=sub(sc(I(d),m),mul(mul(mul(AG,T(J)),Am),J));
  ok(eq(sc(N,m),sc(NN,c)),"dual projector");counts[2]++;
  const D=c/content(c,N),Dgram=c/content(c,Ac),Dn=m/content(m,NN);
  ok(D===Dn&&c%D===0n&&Dgram%D===0n,"exact denominator divides");counts[3]++;
  // Independent block reduction in a primitive basis.
  const F=mul(mul(T(K),G),Q.map(r=>r.slice(k))),NF=mul(Ac,F),Db=c/content(c,NF);
  ok(Db===D&&eq(mul(mul(Qi,N),Q),mat(d,d,(a,z)=>a<k?(z<k?(a===z?c:0n):NF[a][z-k]):0n)),"block projector");counts[3]++;
  ok((D*delta)%Dgram===0n&& (delta!==1n||D===Dgram),"Gram sandwich");counts[3]++;
  // Demonstrate Dgram is the exponent of Z^k / C Z^k by adjugate divisibility.
  ok(Ac.flat().every(x=>(Dgram*x)%c===0n)&&gcd(Dgram,content(Dgram,sc(Ac,Dgram).map(row=>row.map(x=>x/c))))===1n,"primitive inverse");counts[3]++;
  for(const p of [2n,3n,5n,7n,11n,13n]){
    const cp=val(c,p),min=Math.min(...N.flat().map(x=>val(x,p))),e=Math.max(0,cp-min);
    ok(e===val(D,p)&&val(Dgram,p)>=e&&e>=Math.max(0,val(Dgram,p)-val(delta,p)),"local sandwich");counts[4]++;
    // modular numerator test at exact threshold and, when possible, one exponent below.
    const passes=t=>N.flat().every(x=>x% (p**BigInt(Math.max(0,cp-t)))===0n);
    ok(passes(e)&&(e===0||!passes(e-1)),"local minimality");counts[4]++;stats.localChecks+=2;
    stats.maxLocalSavings[String(p)]=Math.max(stats.maxLocalSavings[String(p)],cp-e);
  }
  stats.fixtures++;if(delta===1n){stats.unimodular++;summary.unimodular++}else stats.nonunimodular++;
  if(D<Dgram){stats.strictGramReduction++;summary.strictGramReduction++;if(delta===1n)stats.strictUnimodularReduction++;else stats.strictNonunimodularReduction++}
  if(D<c){stats.strictDetReduction++;summary.strictDetReduction++}
  if(D>1n)stats.nonintegral++;
  if(D>maxD)maxD=D;
  if(c/D>maxRatio){maxRatio=c/D;witness.maxDet={batch:b,fixture:j,d,k,detC:String(c),D:String(D),Dgram:String(Dgram),delta:String(delta)}}
  if(Dgram/D>maxG){maxG=Dgram/D;witness.maxGram={batch:b,fixture:j,d,k,detC:String(c),D:String(D),Dgram:String(Dgram),delta:String(delta)}}
 }
 for(let z=0;z<5;z++)rec.push([1001+5*b+z,z,counts[z],summary.unimodular,summary.strictGramReduction,summary.strictDetReduction]);
}
stats.maxDenominator=String(maxD);stats.maxDetToDenRatio=String(maxRatio);stats.maxGramToDenRatio=String(maxG);
ok(rec.length===2000&&rec[1999][0]===3000,"ledger");
return {scope:"Synthetic exact integer lattice fixtures, no genuine Hecke operator or benchmark evaluated.",stats,witness,checks:rec.reduce((s,r)=>s+r[2],0),columns:["checkpoint","family","recordedChecks","batchUnimodularFixtures","batchStrictGramReduction","batchStrictDetReduction"],families:["Primitive kernel and inverse","Gram projector","Independent annihilator projector","Exact denominator and block/sandwich","Local valuation and minimality"],records:rec};
}
console.log(JSON.stringify(run(),null,2));
