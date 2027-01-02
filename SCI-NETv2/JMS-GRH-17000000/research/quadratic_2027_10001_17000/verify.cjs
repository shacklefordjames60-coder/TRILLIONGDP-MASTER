'use strict';
// JShackleford project attribution; exact synthetic quadratic number-field verification.
function run(){
 const ok=(x,m)=>{if(!x)throw Error(m)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const eg=(a,b)=>{let x=1n,y=0n,z=0n,w=1n;while(b){let q=a/b;[a,b]=[b,a-q*b];[x,z]=[z,x-q*z];[y,w]=[w,y-q*w]}return a<0n?[-a,-x,-y]:[a,x,y]};
 const vp=(a,p)=>{if(a===0n)return Infinity;let k=0;while(a%p===0n){a/=p;k++}return k};
 const M=(n,m,f)=>Array.from({length:n},(_,i)=>Array.from({length:m},(_,j)=>f(i,j)));
 const mm=(a,b)=>M(a.length,b[0].length,(i,j)=>a[i].reduce((s,x,k)=>s+x*b[k][j],0n));
 const fields=[-23,-1,-3,2,5,13,-5,-7,17,29],small=[2n,3n,5n,7n,11n,13n];
 let seed=20270104;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const stats={fixtures:0,fieldCount:fields.length,localPrimeIdeals:0,split:0,inert:0,ramified:0,positiveLocalExponents:0,asymmetricSplit:0,ramifiedCeiling:0,nonintegralRationalDenominators:0,strictIdealNormSavings:0,maxRationalDenominator:"1",maxIdealNorm:"1",maxIndexSavings:"1",fieldStats:{}};
 let maxD=1n,maxI=1n,maxS=1n;const records=[],witness={};let checks=0;
 const factor=x=>{x=abs(x);ok(x>0n,"factor nonzero");const a=[];for(let p=2n;p*p<=x;p+=(p===2n?1n:2n))if(x%p===0n){let e=0;while(x%p===0n){x/=p;e++}a.push([p,e])}if(x>1n)a.push([x,1]);return a};
 function field(d){
  const t=((d%4+4)%4===1)?1n:0n,u=t?(1n-BigInt(d))/4n:-BigInt(d),disc=t*t-4n*u;
  const z=[0n,0n],one=[1n,0n],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[0],-a[1]],sc=(a,n)=>[a[0]*n,a[1]*n];
  const mul=(a,b)=>[a[0]*b[0]-u*a[1]*b[1],a[0]*b[1]+a[1]*b[0]+t*a[1]*b[1]],conj=a=>[a[0]+t*a[1],-a[1]],norm=a=>a[0]*a[0]+t*a[0]*a[1]+u*a[1]*a[1];
  const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],zero=a=>eq(a,z),prod=a=>a.reduce(mul,one);
  const mt=(a,b)=>M(a.length,b[0].length,(i,j)=>a[i].reduce((s,x,k)=>add(s,mul(x,b[k][j])),z));
  const meq=(a,b)=>a.every((r,i)=>r.every((x,j)=>eq(x,b[i][j])));
  const minor=(a,i,j)=>a.filter((_,k)=>k!==i).map(r=>r.filter((_,k)=>k!==j));
  const det=a=>a.length===0?one:a.length===1?a[0][0]:a[0].reduce((s,x,j)=>add(s,sc(mul(x,det(minor(a,0,j))),j%2?-1n:1n)),z);
  const adj=a=>M(a.length,a.length,(i,j)=>sc(det(minor(a,j,i)),(i+j)%2?-1n:1n));
  const polynomial=x=>x*x-t*x+u;
  function decomposition(p){
   const roots=[];for(let r=0n;r<p;r++)if(mod(polynomial(r),p)===0n)roots.push(r);
   if(roots.length===2)return roots.map(root=>({kind:"split",p,root,e:1,f:1}));
   if(roots.length===1){ok(disc%p===0n,"ramification");return [{kind:"ramified",p,root:roots[0],e:2,f:1}]}
   ok(roots.length===0&&disc%p!==0n,"inert");return [{kind:"inert",p,e:1,f:2}];
  }
  function lift(root,p,L){let q=p,r=root;const [g,a]=eg(2n*r-t,p);ok(g===1n,"Hensel simple root");const inv=mod(a,p);for(let i=1;i<L;i++){ok(polynomial(r)%q===0n,"lift");r+=q*mod(-polynomial(r)/q*inv,p);q*=p}ok(polynomial(r)%q===0n,"lift final");return r}
  function value(a,P){if(zero(a))return Infinity;const n=vp(norm(a),P.p);
   if(P.kind==="ramified")return n;
   if(P.kind==="inert")return Math.min(vp(a[0],P.p),vp(a[1],P.p));
   const r=lift(P.root,P.p,n+1);return Math.min(n+1,vp(a[0]+a[1]*r,P.p));
  }
  return {t,u,disc,z,one,add,neg,sc,mul,conj,norm,eq,zero,prod,mt,meq,det,adj,decomposition,value};
 }
 // Independent integral multiplier ideal via intersection of integer congruence kernels.
 function hnf(B){
  const [g,s,t]=eg(B[1][0],B[1][1]);ok(g>0n,"rank lattice");
  let h=abs((B[0][0]*B[1][1]-B[0][1]*B[1][0])/g);
  return [[h,mod(B[0][0]*s+B[0][1]*t,h)],[0n,g]];
 }
 function intersect(B,row,D){
  const a=row[0]*B[0][0]+row[1]*B[1][0],b=row[0]*B[0][1]+row[1]*B[1][1];
  const [g,s,t]=eg(a,b);if(g===0n)return B;
  const n=D/gcd(D,g);
  return hnf(mm(B,[[s*n,-b/g],[t*n,a/g]]));
 }
 const contains=(B,x)=>x[1]%B[1][1]===0n&&(x[0]-B[0][1]*(x[1]/B[1][1]))%B[0][0]===0n;
 function addRecord(f,k,kind,n,detail){records.push([10001+7*f+k,kind,n,detail]);checks+=n}
 for(let f=0;f<1000;f++){
  const d=fields[f%fields.length],K=field(d),{t,u,disc,z,one,sc,mul,conj,norm,eq,prod,mt,meq,det,adj,decomposition,value}=K;
  const n=2+Math.floor(f/10)%2,m=1+Math.floor(f/20)%3;
  if(!stats.fieldStats[d])stats.fieldStats[d]={fixtures:0,split:0,inert:0,ramified:0,asymmetric:0};
  const fs=stats.fieldStats[d];fs.fixtures++;stats.fixtures++;
  const Q=M(n,n,(i,j)=>i===j?one:z);
  for(let k=0;k<n+2;k++){let i=rnd(n),j=(i+1+rnd(n-1))%n,a=[BigInt(rnd(7)-3),BigInt(rnd(5)-2)];for(let l=0;l<n;l++)Q[i][l]=K.add(Q[i][l],mul(a,Q[j][l]))}
  const pieces=Array.from({length:n},()=>{let a;do{a=[BigInt(rnd(13)-6),BigInt(rnd(7)-3)]}while(K.zero(a));return [a,[small[rnd(6)]**BigInt(rnd(4)),0n]]});
  const diag=pieces.map(prod),C=mt(Q,M(n,n,(i,j)=>i===j?diag[i]:z)),F=M(n,m,()=>f%29===0?z:[BigInt(rnd(21)-10),BigInt(rnd(17)-8)]);
  const c=det(C),a=adj(C),N=mt(a,F),nc=norm(c),nca=abs(nc);
  ok(eq(det(Q),one)&&eq(c,prod(diag))&&nc!==0n,"det and rank");
  ok(eq(mul(c,conj(c)),[nc,0n]),"norm conjugation");
  ok(nc===diag.reduce((s,x)=>s*norm(x),1n),"multiplicative norm");
  addRecord(f,0,"field and determinant",3,[d,n,m]);
  ok(meq(mt(C,a),M(n,n,(i,j)=>i===j?c:z)),"adjugate");
  ok(meq(mt(C,N),F.map(r=>r.map(x=>mul(x,c)))),"exact numerator equation");
  const numer=N.map(r=>r.map(x=>sc(mul(x,conj(c)),nc<0n?-1n:1n)));
  let common=nca;for(const x of numer.flat())for(const v of x)common=gcd(common,v);
  const Dref=nca/common,Y=numer.map(r=>r.map(x=>x.map(v=>v/common)));
  ok(meq(mt(C,Y),F.map(r=>r.map(x=>sc(x,Dref)))),"rational oracle");
  addRecord(f,1,"independent rational oracle",3,[String(Dref)]);
  const support=new Map();
  for(const x of pieces.flat())for(const [p,v] of factor(norm(x)))support.set(p,(support.get(p)||0)+v);
  const ps=[...support.keys()].sort((a,b)=>a<b?-1:1);
  ok(ps.reduce((a,p)=>a*p**BigInt(support.get(p)),1n)===nca,"complete norm support");
  ok(ps.every(p=>vp(nc,p)===support.get(p)),"support valuations");
  addRecord(f,2,"complete support",2,[ps.map(String)]);
  let decompChecks=0,localChecks=0,D=1n,idealNorm=1n,locals=[];
  for(const p of ps){
   const PP=decomposition(p);
   ok(PP.reduce((s,P)=>s+P.e*P.f,0)===2,"decomposition degree");decompChecks++;
   let denominatorNormSum=0;const vals=PP.map(P=>value(c,P));
   ok(vals.reduce((s,v,i)=>s+v*PP[i].f,0)===support.get(p),"norm valuation sum");decompChecks++;
   const exponents=[];
   for(let j=0;j<PP.length;j++){
    const P=PP[j],vc=vals[j];stats[P.kind]++;fs[P.kind]++;stats.localPrimeIdeals++;
    let mn=Infinity;
    for(const x of N.flat()){
     const vx=value(x,P);mn=Math.min(mn,vx);
     if(!K.zero(x)){ok(vx>=0&&vx<=vp(norm(x),p),"local valuation range");localChecks++}
     const w=mul(x,c);
     ok(value(w,P)===vx+vc,"valuation multiplicative");localChecks++;
    }
    const e=Math.max(0,vc-mn);exponents.push(e);
    ok(N.flat().every(x=>value(x,P)+e>=vc),"local sufficiency");localChecks++;
    ok(e===0||N.flat().some(x=>value(x,P)+e-1<vc),"local necessity");localChecks++;
    if(e>0)stats.positiveLocalExponents++;
    if(P.kind==="ramified"&&e%2===1)stats.ramifiedCeiling++;
    idealNorm*=p**BigInt(P.f*e);denominatorNormSum+=P.f*e;
    locals.push([String(p),P.kind,P.root===undefined?null:String(P.root),vc,e]);
   }
   for(const x of N.flat())if(!K.zero(x)){ok(PP.reduce((s,P)=>s+P.f*value(x,P),0)===vp(norm(x),p),"numerator norm identity");localChecks++}
   if(PP.length===2&&exponents[0]!==exponents[1]){stats.asymmetricSplit++;fs.asymmetric++}
   const E=Math.max(...exponents.map((e,j)=>Math.ceil(e/PP[j].e)));D*=p**BigInt(E);
   ok(E===vp(Dref,p),"rational exponent oracle");localChecks++;
  }
  addRecord(f,3,"prime ideal decomposition",decompChecks,[locals.length]);
  addRecord(f,4,"local minimal valuations",localChecks,locals);
  ok(D===Dref,"rational denominator equality");
  ok(Y.flat().reduce((g,x)=>gcd(g,gcd(x[0],x[1])),D)===1n,"primitive rational denominator");
  ok(D*D%idealNorm===0n,"ideal norm divides rational ideal norm");
  addRecord(f,5,"global assembly",3,[String(D),String(idealNorm)]);
  let B=[[1n,0n],[0n,1n]];
  for(const [a,b] of Y.flat()){B=intersect(B,[a,-u*b],D);B=intersect(B,[b,a+t*b],D)}
  const index=B[0][0]*B[1][1];
  ok(index===idealNorm,"independent lattice index");
  let lc=1;for(let j=0;j<2;j++){const x=[B[0][j],B[1][j]];ok(Y.flat().every(y=>mul(x,y).every(v=>v%D===0n)),"ideal basis integral");lc++;ok(contains(B,mul(x,[0n,1n])),"omega closure");lc++}
  ok(contains(B,[D,0n])&&contains(B,[0n,D]),"rational ideal inclusion");lc++;
  const E=B[0][0]*B[1][1];ok(E>0n,"positive index");lc++;
  addRecord(f,6,"independent denominator ideal lattice",lc,[B.map(r=>r.map(String)),String(index)]);
  if(D>1n)stats.nonintegralRationalDenominators++;if(idealNorm<D*D)stats.strictIdealNormSavings++;
  if(D>maxD)maxD=D;if(idealNorm>maxI)maxI=idealNorm;
  if(D*D/idealNorm>maxS){maxS=D*D/idealNorm;witness.maxSavings={checkpoint:10007+7*f,field:d,D:String(D),idealNorm:String(idealNorm),ratio:String(maxS),basis:B.map(r=>r.map(String)),locals}}
 }
 // Separate arithmetic witness, not a generated Hecke operator: omega/2 in Q(sqrt(-23)).
 const W=field(-23),P=W.decomposition(2n),ex=P.map(p=>Math.max(0,W.value([2n,0n],p)-W.value([0n,1n],p)));
 ok(P.length===2&&ex[0]===0&&ex[1]===1,"norm-2 ideal witness");checks++;
 const basis=[[2n,1n],[0n,1n]];
 ok(W.mul([1n,1n],[0n,1n]).every(x=>x%2n===0n)&&W.norm([0n,1n])===6n,"witness basis");checks++;
 witness.nonprincipal={field:-23,element:"omega/2",omegaPolynomial:"T^2-T+6",ideal:"(2, omega-1)",basis:basis.map(r=>r.map(String)),idealNorm:"2",rationalDenominator:"2",localExponents:ex,proof:"Norm a^2+ab+6b^2=(a+b/2)^2+23b^2/4 never equals 2 for integers a,b; a principal ideal of norm 2 would require such an element."};
 stats.maxRationalDenominator=String(maxD);stats.maxIdealNorm=String(maxI);stats.maxIndexSavings=String(maxS);
 ok(records.length===7000&&records[6999][0]===17000,"ledger range");
 return {scope:"Synthetic quadratic maximal-order linear systems; actual quadratic arithmetic, not the master Hecke matrix.",stats,witness,checks,columns:["checkpoint","family","checks","detail"],records};
}
console.log(JSON.stringify(run(),null,2));
