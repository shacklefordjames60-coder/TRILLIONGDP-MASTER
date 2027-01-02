'use strict';
// JShackleford project attribution; classical identities are not novel claims.
// Node.js; exact safe integers for fixed N=20000. Run: node verify.cjs
function run(){
 const N=20000, records=[], A=()=>Array(N+1).fill(0);
 const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
 const r0=A(),r1=A(),r2=A(),eta=A(),a=A(),euler=A(),spf=A();
 const B=Math.ceil(Math.sqrt(2*N));
 for(let x=-B;x<=B;x++)for(let y=-B;y<=B;y++){
  const q=[x*x+x*y+6*y*y,2*x*x+x*y+3*y*y,2*x*x-x*y+3*y*y];
  [r0,r1,r2].forEach((r,i)=>{if(q[i]>0&&q[i]<=N)r[q[i]]++});
 }
 for(let n=1;n<=N;n++){assert(r1[n]===r2[n]&&(r0[n]-r1[n])%2===0,"theta "+n);a[n]=(r0[n]-r1[n])/2}
 const pent=[[0,1]];
 for(let k=1;k*(3*k-1)/2<N;k++){const s=k%2?-1:1;pent.push([k*(3*k-1)/2,s],[k*(3*k+1)/2,s])}
 for(const [i,s] of pent)for(const [j,t] of pent)if(1+i+23*j<=N)eta[1+i+23*j]+=s*t;
 const primes=[];
 for(let p=2;p<=N;p++)if(!spf[p]){primes.push(p);for(let k=p;k<=N;k+=p)if(!spf[k])spf[k]=p}
 const roots={},tr={},det={};
 const residues=new Set(Array.from({length:22},(_,i)=>((i+1)*(i+1))%23));
 for(const p of primes){
  let c=0;for(let x=0;x<p;x++)if((x*x*x-x-1)%p===0)c++;
  roots[p]=c;tr[p]=c-1;det[p]=p===23?0:residues.has(p%23)?1:-1;
 }
 euler[1]=1;
 for(let n=2;n<=N;n++){const p=spf[n];let m=n,k=0;while(m%p===0){m/=p;k++}
  let b=1,c=tr[p];for(let i=2;i<=k;i++){const d=tr[p]*c-det[p]*b;b=c;c=d}euler[n]=c*euler[m];
 }
 const rec=(id,topic,checks,detail)=>records.push({id,topic,checks,status:"PASS_AT_STATED_SCOPE",detail});
 const ranges=Array.from({length:10},(_,j)=>[2000*j+1,2000*(j+1)]);
 const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a};
 for(let j=0;j<10;j++){const [lo,hi]=ranges[j];for(let n=lo;n<=hi;n++)assert(a[n]===eta[n]&&a[n]===euler[n],"three way "+n);
  rec(21+j,"Three independent coefficient algorithms",hi-lo+1,{lo,hi});}
 for(let j=0;j<10;j++){const [lo,hi]=ranges[j];let c=0,types={inert:0,nonprincipal:0,principal:0,ramified:0};
  for(const p of primes.filter(p=>p>=lo&&p<=hi)){assert(a[p]===tr[p]&&Math.abs(tr[p])<=2,"trace "+p);assert(p===23?roots[p]===2:det[p]===(roots[p]===1?-1:1),"det "+p);types[p===23?"ramified":roots[p]===1?"inert":roots[p]===0?"nonprincipal":"principal"]++;c++}
  rec(31+j,"Frobenius trace and quadratic determinant",2*c,{lo,hi,types});}
 for(let j=0;j<10;j++){const [lo,hi]=ranges[j];let c=0;for(let n=Math.max(2,lo);n<=hi;n++){const p=spf[n],m=n/p;
  const rhs=tr[p]*a[m]-(m%p===0?det[p]*a[m/p]:0);assert(a[n]===rhs,"Hecke recurrence "+n);c++}
  rec(41+j,"Hecke recurrence at every integer",c,{lo,hi});}
 for(let j=0;j<10;j++){let c=0;for(let m=10*j+1;m<=10*(j+1);m++)for(let n=1;n<=Math.floor(N/m);n++)if(gcd(m,n)===1){assert(a[m*n]===a[m]*a[n],"multiplicativity");c++}
  rec(51+j,"Coprime multiplicativity",c,{mMin:10*j+1,mMax:10*(j+1),productMax:N});}
 const dot=(v,w)=>v.reduce((s,x,i)=>s+x*w[i],0);
 const u=[1,0,-1],v=[0,1,-1];
 const apply=(n,x)=>x.map((_,i)=>(r0[n]*x[i]+r1[n]*x[(i+2)%3]+r2[n]*x[(i+1)%3])/2);
 for(let j=0;j<10;j++){const [lo,hi]=ranges[j];let zero=0;for(let n=lo;n<=hi;n++){const U=apply(n,u),V=apply(n,v);
  assert(U.every((x,i)=>x===a[n]*u[i])&&V.every((x,i)=>x===a[n]*v[i]),"compression");
  assert(dot(U,U)*dot(V,V)-dot(U,V)**2===3*a[n]**4,"Gram determinant");if(a[n]===0)zero++}
  rec(61+j,"Integral pairing and exact compressed Gram determinant",2*(hi-lo+1),{lo,hi,zeroRank:zero,fullRank:hi-lo+1-zero});}
 for(let j=0;j<10;j++){const [lo,hi]=ranges[j];let s=0,L=0,U=[0,0,0],V=[0,0,0],count=0;
  for(const p of primes.filter(p=>p>=lo&&p<=hi)){const w=(p%2===0||p%3===1?1:-1)*(1+(p+j)%11);s+=w*a[p];L+=Math.abs(w);const x=apply(p,u),y=apply(p,v);for(let i=0;i<3;i++){U[i]+=w*x[i];V[i]+=w*y[i]}count++}
  assert(U.every((x,i)=>x===s*u[i])&&V.every((x,i)=>x===s*v[i]),"weighted matrix");
  assert(Math.abs(s)<=2*L,"normalized bound");
  rec(71+j,"Signed weighted representative and normalized norm",2,{lo,hi,primes:count,exactNumerator:Math.abs(s),exactDenominator:L});}
 for(let j=0;j<10;j++){let checks=0;const D=2*(j+1);
  for(let n=D/2;n<=D;n++)for(let h=0;h<=5;h++)for(let E=0;E<=5;E++)for(let delta=0;delta<=5;delta++){
   const sharp=(n-D)*h+(3*D+n)*E+2*delta,weak=(3*D+n)*E+2*delta;
   assert(sharp<=weak&&D*weak<=n*(7*D*E+4*delta),"conditional Gram inequality");checks+=2;
  }
  rec(81+j,"Conditional M0.227 near-full-rank loss bound",checks,{D,scope:"integer examples of algebraic implication only; arithmetic premises not established"});}
 const principal=primes.filter(p=>a[p]===2);
 for(let j=0;j<10;j++){const chosen=principal.slice(0,j+2),s=chosen.reduce((t,p)=>t+a[p],0);assert(s===2*chosen.length&&s>2,"counterexample");
  rec(91+j,"Unnormalized global-bound counterexample",1,{primes:chosen,unnormalizedNorm:s,normalizedNorm:2,scope:"cyclic class group model, not a refutation of an unspecified master inequality"});}
 const summary=(M)=>{const x=a.slice(1,M+1),ps=primes.filter(p=>p<=M);return {N:M,positive:x.filter(x=>x>0).length,negative:x.filter(x=>x<0).length,zero:x.filter(x=>x===0).length,secondMoment:x.reduce((s,x)=>s+x*x,0),maxAbs:Math.max(...x.map(Math.abs)),primes:ps.length,primeSum:ps.reduce((s,p)=>s+a[p],0),primeTypes:{inert:ps.filter(p=>roots[p]===1).length,nonprincipal:ps.filter(p=>roots[p]===0).length,principal:ps.filter(p=>roots[p]===3).length,ramified:ps.filter(p=>p===23).length}}};
 assert(records.length===80,"checkpoint count");
 return {baseline:summary(10000),extended:summary(N),a23:a[23],a59:a[59],checks:records.reduce((s,r)=>s+r.checks,0),records};
}
const result=run();
console.log(JSON.stringify(result,null,2));
