'use strict';
// JShackleford project attribution. Fixed integer domain, no proof certification.
function run(){
 const N=100000,BLOCK=2500,R=[],arr=()=>Array(N+1).fill(0);
 const ck=(x,m)=>{if(!x)throw Error(m)};
 const r0=arr(),r1=arr(),r2=arr(),a=arr(),eta=arr(),spf=arr(),euler=arr(),b=arr();
 const lim=Math.ceil(Math.sqrt(2*N));
 for(let x=-lim;x<=lim;x++)for(let y=-lim;y<=lim;y++){
 const q0=x*x+x*y+6*y*y,q1=2*x*x+x*y+3*y*y,q2=2*x*x-x*y+3*y*y;
 if(q0>0&&q0<=N)r0[q0]++;if(q1>0&&q1<=N)r1[q1]++;if(q2>0&&q2<=N)r2[q2]++;
 }
 for(let n=1;n<=N;n++)a[n]=(r0[n]-r1[n])/2;
 const pent=[[0,1]];
 for(let k=1;k*(3*k-1)/2<N;k++)pent.push([k*(3*k-1)/2,k%2?-1:1],[k*(3*k+1)/2,k%2?-1:1]);
 for(const [i,s] of pent)for(const [j,t] of pent)if(1+i+23*j<=N)eta[1+i+23*j]+=s*t;
 const primes=[];
 for(let p=2;p<=N;p++)if(!spf[p]){primes.push(p);for(let j=p;j<=N;j+=p)if(!spf[j])spf[j]=p}
 const tr=arr(),det=arr(),roots=arr(),res=new Set(Array.from({length:22},(_,i)=>(i+1)**2%23));
 // Number of distinct roots = degree gcd(f, X^p-X). Products fit safe integer for N=100000.
 function rootCount(p){
 const mod=x=>((x%p)+p)%p;
 const trim=x=>{while(x.length&&x[x.length-1]===0)x.pop();return x};
 const mul=(u,v)=>{const z=[0,0,0,0,0];for(let i=0;i<3;i++)for(let j=0;j<3;j++)z[i+j]=mod(z[i+j]+u[i]*v[j]);for(let k=4;k>=3;k--){z[k-2]=mod(z[k-2]+z[k]);z[k-3]=mod(z[k-3]+z[k])}return z.slice(0,3)};
 const inv=x=>{let y=1,k=p-2;while(k){if(k%2)y=mod(y*x);x=mod(x*x);k=Math.floor(k/2)}return y};
 let x=[0,1,0],v=[1,0,0],k=p;while(k){if(k%2)v=mul(v,x);x=mul(x,x);k=Math.floor(k/2)}
 v[1]=mod(v[1]-1);
 let f=[p-1,p-1,0,1],g=trim(v);
 while(g.length){let r=f.slice(),iv=inv(g[g.length-1]);while(r.length>=g.length){let d=r.length-g.length,c=mod(r[r.length-1]*iv);for(let j=0;j<g.length;j++)r[d+j]=mod(r[d+j]-c*g[j]);trim(r)}f=g;g=r}
 return f.length-1;
 }
 for(const p of primes){roots[p]=rootCount(p);tr[p]=roots[p]-1;det[p]=p===23?0:res.has(p%23)?1:-1;
 let prev=2,cur=tr[p],q=p;while(q<=N){b[q]=cur;[prev,cur]=[cur,tr[p]*cur-det[p]*prev];q*=p}}
 euler[1]=1;
 for(let n=2;n<=N;n++){let p=spf[n],m=n/p;euler[n]=tr[p]*euler[m]-(m%p===0?det[p]*euler[m/p]:0)}
 const add=(id,topic,checks,detail)=>R.push({id,topic,checks,status:"PASS_AT_STATED_SCOPE",detail});
 const ranges=Array.from({length:40},(_,j)=>[j*BLOCK+1,(j+1)*BLOCK]);
 const bp=ranges.map(([lo,hi])=>primes.filter(p=>lo<=p&&p<=hi));
 const sum=x=>x.reduce((s,v)=>s+v,0);
 for(let j=0;j<40;j++){let [lo,hi]=ranges[j];for(let n=lo;n<=hi;n++)ck(r1[n]===r2[n]&&Number.isInteger(a[n])&&a[n]===eta[n],"theta eta "+n);add(101+j,"Theta/eta exact comparison",BLOCK,{lo,hi})}
 for(let j=0;j<40;j++){const ps=bp[j];for(const p of ps){ck(tr[p]===a[p]&&Math.abs(tr[p])<=2,"prime trace "+p);ck(p===23?roots[p]===2:det[p]===(roots[p]===1?-1:1),"det "+p)}add(141+j,"Cubic polynomial gcd and Frobenius trace/determinant",2*ps.length,{primes:ps.length})}
 for(let j=0;j<40;j++){let [lo,hi]=ranges[j];for(let n=lo;n<=hi;n++)ck(a[n]===euler[n],"Euler "+n);add(181+j,"Independent Euler reconstruction",BLOCK,{lo,hi})}
 for(let j=0;j<40;j++){let [lo,hi]=ranges[j],c=0;for(const p of primes){let q=p,k=1;while(q<=hi){if(q>=lo){let exp=p===23?1:roots[p]===3?2:roots[p]===1?(k%2?0:2):(k%3===0?2:-1);ck(b[q]===exp,"power trace "+q);c++}q*=p;k++}}add(221+j,"Prime-power logarithmic coefficients by cycle type",c,{lo,hi})}
 let maxNorm={num:0,den:1},maxPrefix=0;
 for(let j=0;j<40;j++){let ps=bp[j],w=ps.map((p,i)=>(i%3===0?-1:1)*(1+p%19)),v=ps.map(p=>a[p]),s=sum(w.map((x,i)=>x*v[i])),L=sum(w.map(Math.abs)),T=sum(w.map((x,i)=>Math.abs(x*v[i])));
 ck(Math.abs(s)<=T&&T<=2*L,"weighted triangle");if(Math.abs(s)*maxNorm.den>maxNorm.num*L)maxNorm={num:Math.abs(s),den:L};
 add(261+j,"Exact signed weighted norm and triangle bounds",1,{num:Math.abs(s),den:L,triangle:T})}
 for(let j=0;j<40;j++){let ps=bp[j],v=ps.map(p=>a[p]),prefix=0,abs=0,abel=0;for(const x of v){prefix+=x;abs=Math.max(abs,Math.abs(prefix));abel+=prefix}let s=sum(v.map((x,i)=>x*(v.length-i)));ck(s===abel&&Math.abs(s)<=v.length*abs,"Abel");maxPrefix=Math.max(maxPrefix,abs);
 add(301+j,"Abel summation and finite prefix envelope",1,{weightedSum:s,prefixMax:abs,weightMax:v.length})}
 for(let j=0;j<40;j++){let ps=bp[j],v=ps.map(p=>a[p]),w=ps.map((p,i)=>i===ps.length-1?0:(i%2===0?1:-1)*(1+p%13));w[w.length-1]=-sum(w);let s=sum(w.map((x,i)=>x*v[i])),L=sum(w.map(Math.abs));ck(sum(w)===0&&2*Math.abs(s)<=3*L,"centered bound");add(341+j,"Zero-sum weights: sharp centered L1 bound 3/2",1,{num:Math.abs(s),den:L})}
 for(let j=0;j<40;j++){let ps=bp[j],v=ps.map(p=>a[p]),m=BigInt(v.length),w=ps.map(p=>p%17-8),sa=BigInt(sum(v)),sw=BigInt(sum(w)),aa=BigInt(sum(v.map(x=>x*x))),ww=BigInt(sum(w.map(x=>x*x))),aw=BigInt(sum(w.map((x,i)=>x*v[i]))),cov=m*aw-sa*sw,va=m*aa-sa*sa,vw=m*ww-sw*sw;ck(va>=0n&&vw>=0n&&cov*cov<=va*vw,"covariance");add(381+j,"Exact centered Cauchy-Schwarz covariance",1,{cov:cov.toString(),varA:va.toString(),varW:vw.toString()})}
 for(let j=0;j<40;j++){let [lo,hi]=ranges[j],c=0;for(let n=Math.max(2,lo);n<=hi;n++){let m=n;while(m>1){let p=spf[m],k=0,q=p,s=0;while(m%p===0){m/=p;k++;s+=b[q]*a[n/q];q*=p}ck(k*a[n]===s,"log derivative "+n+" "+p);c++}}add(421+j,"Prime-specific formal logarithmic derivative identities",c,{lo,hi})}
 for(let j=0;j<40;j++){let ps=bp[j],v=ps.map(p=>a[p]),plus=ps.filter(p=>a[p]===2),minus=ps.filter(p=>a[p]===-1),ram=ps.filter(p=>p===23).length;
 ck(sum(v)===2*plus.length-minus.length+ram,"count discrepancy");ck(plus.length>0&&minus.length>0,"extrema present");
 ck(a[plus[0]]+a[plus[1]]===4&&a[plus[0]]-a[minus[0]]===3,"sharp witnesses");
 add(461+j,"Exact prime-count discrepancy and sharpness witnesses",3,{principal:plus.length,nonprincipal:minus.length,ramified:ram,traceSum:sum(v),principalWitness:plus.slice(0,2),nonprincipalWitness:minus[0]})}
 const summary=M=>{let v=a.slice(1,M+1),ps=primes.filter(p=>p<=M);return {N:M,primes:ps.length,positive:v.filter(x=>x>0).length,negative:v.filter(x=>x<0).length,zero:v.filter(x=>x===0).length,secondMoment:sum(v.map(x=>x*x)),maxAbs:Math.max(...v.map(Math.abs)),primeSum:sum(ps.map(p=>a[p])),primeTypes:{principal:ps.filter(p=>roots[p]===3).length,nonprincipal:ps.filter(p=>roots[p]===0).length,inert:ps.filter(p=>roots[p]===1).length,ramified:ps.filter(p=>p===23).length}}};
 ck(R.length===400,"checkpoint count");
 return {baseline:summary(20000),extended:summary(N),maxNorm,maxPrefix,checks:sum(R.map(x=>x.checks)),records:R};
}
console.log(JSON.stringify(run(),null,2));
