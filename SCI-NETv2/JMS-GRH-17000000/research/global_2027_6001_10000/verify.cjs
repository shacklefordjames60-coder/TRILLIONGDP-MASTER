'use strict';
// JShackleford project attribution; exact synthetic regression.
function run(){
 const ok=(x,m)=>{if(!x)throw Error(m)},abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const M=(n,m,f)=>Array.from({length:n},(_,i)=>Array.from({length:m},(_,j)=>f(i,j))),I=n=>M(n,n,(i,j)=>i===j?1n:0n),T=a=>M(a[0].length,a.length,(i,j)=>a[j][i]),mul=(a,b)=>M(a.length,b[0].length,(i,j)=>a[i].reduce((s,v,k)=>s+v*b[k][j],0n)),eq=(a,b)=>a.every((r,i)=>r.every((x,j)=>x===b[i][j]));
 const minor=(a,i,j)=>a.filter((_,k)=>k!==i).map(r=>r.filter((_,k)=>k!==j));
 const det=a=>a.length===0?1n:a.length===1?a[0][0]:a[0].reduce((s,x,j)=>s+(j%2?-1n:1n)*x*det(minor(a,0,j)),0n);
 const adj=a=>M(a.length,a.length,(i,j)=>((i+j)%2?-1n:1n)*det(minor(a,j,i)));
 const v=(a,p)=>{if(a===0n)return Infinity;let k=0;while(a%p===0n){a/=p;k++}return k};
 const mod=(a,q)=>((a%q)+q)%q;
 function inv(a,q){let b=q,s=1n,t=0n;a=mod(a,q);while(b){let z=a/b;[a,b]=[b,a-z*b];[s,t]=[t,s-z*t]}ok(a===1n,"unit");return mod(s,q)}
 const primes=[2n,3n,5n,7n,11n,13n];let seed=20270103;
 const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 function local(C,F,p,L){
  const n=C.length,q=p**BigInt(L),A=C.map(r=>r.map(x=>mod(x,q))),B=F.map(r=>r.map(x=>mod(x,q))),s=[];
  const swap=(a,i,j)=>{[a[i],a[j]]=[a[j],a[i]]};
  const add=(a,i,j,k)=>{a[i]=a[i].map((x,l)=>mod(x+k*a[j][l],q))};
  for(let k=0;k<n;k++){let best=L,ri=-1,cj=-1;for(let i=k;i<n;i++)for(let j=k;j<n;j++){let z=v(A[i][j],p);if(z<best){best=z;ri=i;cj=j}}
   if(ri<0)return null;swap(A,k,ri);swap(B,k,ri);for(const row of A)[row[k],row[cj]]=[row[cj],row[k]];
   let pv=p**BigInt(best),iv=inv(A[k][k]/pv,q);for(const a of [A,B])a[k]=a[k].map(x=>mod(x*iv,q));
   for(let i=k+1;i<n;i++){ok(A[i][k]%pv===0n,"row divisible");let z=-A[i][k]/pv;add(A,i,k,z);add(B,i,k,z)}
   for(let j=k+1;j<n;j++){ok(A[k][j]%pv===0n,"col divisible");let z=-A[k][j]/pv;for(let i=0;i<n;i++)A[i][j]=mod(A[i][j]+z*A[i][k],q)}
   s.push(best);
  }
  ok(eq(A,M(n,n,(i,j)=>i===j?p**BigInt(s[i]):0n)),"diagonal");
  let e=0;for(let i=0;i<n;i++)for(const x of B[i])e=Math.max(e,s[i]-Math.min(v(x,p),L));
  return {s,e,L,B};
 }
 function solveMod(C,F,p){const n=C.length,k=F[0].length,A=C.map((r,i)=>[...r,...F[i]].map(x=>mod(x,p)));
  for(let j=0;j<n;j++){let i=j;while(i<n&&A[i][j]===0n)i++;ok(i<n,"bad CRT prime");[A[j],A[i]]=[A[i],A[j]];let u=inv(A[j][j],p);A[j]=A[j].map(x=>mod(x*u,p));
   for(let l=0;l<n;l++)if(l!==j){let u=A[l][j];A[l]=A[l].map((x,t)=>mod(x-u*A[j][t],p))}}
  return A.map(r=>r.slice(n,n+k));
 }
 const prime=n=>{for(let d=2;d*d<=n;d++)if(n%d===0)return false;return n>=2};
 const records=[],stats={fixtures:0,localSystems:0,nonzeroLocal:0,strictDetReduction:0,strictSmithReduction:0,globalNonintegral:0,globalStrictReduction:0,crtPrimesTotal:0,maxCrtPrimes:0,maxCrtBits:0,maxPrecision:0,maxGlobalDenominator:"1",maxDetRatio:"1",earlyExactCertificates:0},witness={};let maxD=1n,maxRatio=1n,checks=0;
 for(let f=0;f<500;f++){
  const d=2+f%4,k=1+Math.floor(f/4)%3,Q=I(d);
  for(let t=0;t<d+3;t++){let a=rnd(d),b=(a+1+rnd(d-1))%d,z=BigInt(rnd(7)-3);for(let j=0;j<d;j++)Q[a][j]+=z*Q[b][j]}
  // Known complete prime support by unimodular congruence to diagonal.
  const diagonal=Array.from({length:d},(_,i)=>primes.reduce((x,p,j)=>x*p**BigInt((j===(i+f)%6?rnd(7):rnd(3))),1n));
  const C=mul(mul(T(Q),M(d,d,(i,j)=>i===j?diagonal[i]:0n)),Q),F=mul(T(Q),M(d,k,(i,j)=>f%23===0?0n:BigInt(rnd(21)-10)*(f%3===0?diagonal[i]:primes[(i+j+f)%6]**BigInt(rnd(5)))));
  const c=diagonal.reduce((a,b)=>a*b,1n);
  ok(det(Q)===1n&&det(C)===c,"complete support");checks++;
  const A=adj(C),N=mul(A,F),Dref=c/N.flat().reduce((g,x)=>gcd(g,x),c),Sref=c/A.flat().reduce((g,x)=>gcd(g,x),c);
  let D=1n,localDet=1n,localSmith=1n;const es=[];
  for(let j=0;j<6;j++){
   const p=primes[j];let L=1,z=local(C,F,p,L);while(!z){L*=2;ok(L<=64,"cap");z=local(C,F,p,L)}
   const s=z.s,e=z.e,h=s[d-1],t=s.reduce((a,b)=>a+b,0);
   ok(t===v(c,p),"det valuation");ok(h===v(Sref,p),"Smith valuation");ok(e===v(Dref,p),"denominator valuation");ok(L>h,"precision");
   const pass=x=>z.B.every((r,i)=>r.every(y=>y*p**BigInt(x)%(p**BigInt(s[i]))===0n));ok(pass(e)&&(e===0||!pass(e-1)),"minimality");
   D*=p**BigInt(e);localDet*=p**BigInt(t);localSmith*=p**BigInt(h);es.push(e);stats.localSystems++;if(e)stats.nonzeroLocal++;if(e<t)stats.strictDetReduction++;if(e<h)stats.strictSmithReduction++;stats.maxPrecision=Math.max(stats.maxPrecision,L);
   records.push([6001+8*f+j,"local",String(p),e,h,t,L,5]);checks+=5;
  }
  ok(localDet===c,"all determinant primes accounted");ok(localSmith===Sref,"global Smith");ok(D===Dref&&c%D===0n,"global denominator");ok(N.flat().every(x=>x*D%c===0n),"integrality");
  records.push([6007+8*f,"global",String(D),String(c),String(localSmith),es,4]);checks+=4;stats.fixtures++;if(D>1n)stats.globalNonintegral++;if(D<c)stats.globalStrictReduction++;
  if(D>maxD)maxD=D;if(c/D>maxRatio){maxRatio=c/D;witness.maxRatio={checkpoint:6007+8*f,det:String(c),D:String(D),ratio:String(c/D)}}
  // CRT reconstruct integer X=D C^-1 F using primes coprime to det(C).
  // Cramer/Hadamard row L1 bound for X entries, avoiding adjugate in reconstruction.
  const bound=D*C.reduce((prod,row,i)=>prod*(row.reduce((s,x)=>s+abs(x),0n)+F[i].reduce((m,x)=>abs(x)>m?abs(x):m,0n)),1n)/c;
  let X=M(d,k,()=>0n),m=1n,count=0,next=17,early=false;
  const DF=F.map(r=>r.map(x=>x*D));let signed=X;
  while(true){
   signed=X.map(r=>r.map(x=>2n*x>m?x-m:x));
   if(eq(mul(C,signed),DF)){early=m<=2n*bound;break}
   ok(m<=2n*bound,"bound failed");
   while(!prime(next)||c%BigInt(next)===0n)next++;let p=BigInt(next++),B=solveMod(C,DF,p),u=inv(m,p);
   X=M(d,k,(i,j)=>X[i][j]+m*mod((B[i][j]-X[i][j])*u,p));m*=p;count++;ok(count<200,"CRT cap");
  }
  ok(eq(mul(C,signed),DF),"exact residual");ok(eq(signed,N.map(r=>r.map(x=>x*D/c))),"independent oracle");
  ok(signed.flat().reduce((g,x)=>gcd(g,x),D)===1n,"primitive global denominator");ok(signed.flat().every(x=>abs(x)<=bound),"Cramer bound");
  records.push([6008+8*f,"crt",count,m.toString(2).length,early,String(bound),4]);checks+=4;stats.crtPrimesTotal+=count;stats.maxCrtPrimes=Math.max(stats.maxCrtPrimes,count);stats.maxCrtBits=Math.max(stats.maxCrtBits,m.toString(2).length);if(early)stats.earlyExactCertificates++;
  if(D>1n&&c/D>BigInt(witness.nonintegral?.ratio??"0"))witness.nonintegral={checkpoint:6007+8*f,det:String(c),D:String(D),ratio:String(c/D),es,C:C.map(r=>r.map(String)),F:F.map(r=>r.map(String)),X:signed.map(r=>r.map(String)),crtPrimes:count};
 }
 stats.maxGlobalDenominator=String(maxD);stats.maxDetRatio=String(maxRatio);ok(records.length===4000&&records[3999][0]===10000,"range");
 return {scope:"Synthetic rational lattice fixtures; complete prime support is constructed, not recovered for a genuine Hecke system.",stats,witness,checks,records,schemas:{local:["id","type","p","e","smithMax","detValuation","precision","checks"],global:["id","type","D","det","SmithExponent","localExponents","checks"],crt:["id","type","primeCount","modulusBits","earlyExact","bound","checks"]}};
}
console.log(JSON.stringify(run(),null,2));
