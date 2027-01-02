'use strict';
// JShackleford project attribution; exact synthetic cyclotomic verification.
function run(){
 const ok=(b,m)=>{if(!b)throw Error(m)},abs=x=>x<0n?-x:x,mod=(x,p)=>((x%p)+p)%p;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const eg=(a,b)=>{let x=1n,y=0n,z=0n,w=1n;while(b){let q=a/b;[a,b]=[b,a-q*b];[x,z]=[z,x-q*z];[y,w]=[w,y-q*w]}return a<0n?[-a,-x,-y]:[a,x,y]};
 const inv=(a,p)=>{const [g,x]=eg(mod(a,p),p);ok(g===1n,"unit inverse");return mod(x,p)};
 const vp=(a,p)=>{if(a===0n)return Infinity;let e=0;while(a%p===0n){a/=p;e++}return e};
 const M=(n,m,f)=>Array.from({length:n},(_,i)=>Array.from({length:m},(_,j)=>f(i,j))),I=n=>M(n,n,(i,j)=>i===j?1n:0n);
 const mm=(A,B)=>M(A.length,B[0].length,(i,j)=>A[i].reduce((s,x,k)=>s+x*B[k][j],0n));
 const det=A=>{A=A.map(r=>r.slice());let sign=1n,prev=1n,n=A.length;for(let k=0;k<n-1;k++){let i=k;while(i<n&&A[i][k]===0n)i++;if(i===n)return 0n;if(i!==k){[A[i],A[k]]=[A[k],A[i]];sign=-sign}let v=A[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){let x=A[i][j]*v-A[i][k]*A[k][j];ok(x%prev===0n,"Bareiss");A[i][j]=x/prev}for(let i=k+1;i<n;i++)A[i][k]=0n;prev=v}return sign*A[n-1][n-1]};
 const col=(B,j)=>B.map(r=>r[j]),setcol=(B,j,x)=>B.forEach((r,i)=>r[j]=x[i]);
 const combine=(B,i,j,a,b,c,d)=>{const x=col(B,i),y=col(B,j);setcol(B,i,x.map((v,k)=>a*v+b*y[k]));setcol(B,j,x.map((v,k)=>c*v+d*y[k]))};
 function hnf(B){const n=B.length;B=B.map(r=>r.slice());for(let k=n-1;k>=0;k--){for(let j=0;j<k;j++){let a=B[k][k],b=B[k][j];if(b===0n)continue;let [g,s,t]=eg(a,b);combine(B,k,j,s,t,-b/g,a/g)}if(B[k][k]<0n)setcol(B,k,col(B,k).map(x=>-x));let p=B[k][k];ok(p>0n,"full rank HNF");for(let j=k+1;j<n;j++){let q=(B[k][j]-mod(B[k][j],p))/p;setcol(B,j,col(B,j).map((x,i)=>x-q*B[i][k]))}}return B}
 function intersect(B,row,D){const n=B.length,a=Array.from({length:n},(_,j)=>row.reduce((s,x,i)=>s+x*B[i][j],0n));B=B.map(r=>r.slice());for(let j=1;j<n;j++){if(a[j]===0n)continue;let [g,s,t]=eg(a[0],a[j]);combine(B,0,j,s,t,-a[j]/g,a[0]/g);a[0]=g;a[j]=0n}const h=D/gcd(D,a[0]);setcol(B,0,col(B,0).map(x=>h*x));return hnf(B)}
 function contains(B,x){x=x.slice();for(let i=B.length-1;i>=0;i--){if(x[i]%B[i][i]!==0n)return false;let q=x[i]/B[i][i];for(let j=0;j<=i;j++)x[j]-=q*B[j][i]}return x.every(y=>y===0n)}
 const trim=a=>{a=a.slice();while(a.length&&a[a.length-1]===0n)a.pop();return a};
 const pmul=(a,b)=>{let z=Array(Math.max(0,a.length+b.length-1)).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]+=a[i]*b[j];return trim(z)};
 const psub=(a,b)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]??0n)-(b[i]??0n)));
 const red=(a,p)=>trim(a.map(x=>mod(x,p)));
 function div(a,b,p){a=red(a,p);b=red(b,p);ok(b.length>0,"poly divisor");let q=Array(Math.max(0,a.length-b.length+1)).fill(0n);while(a.length>=b.length){let k=a.length-b.length,c=mod(a[a.length-1]*inv(b[b.length-1],p),p);q[k]=c;for(let j=0;j<b.length;j++)a[k+j]=mod(a[k+j]-c*b[j],p);a=trim(a)}return [trim(q),a]}
 function factors(f,p){const out=[];let a=red(f,p);for(let k=1;k<=Math.floor((a.length-1)/2);k++){const lim=Number(p)**k;for(let code=0;code<lim&&a.length-1>=2*k;code++){let z=code,g=[];for(let i=0;i<k;i++){g.push(BigInt(z%Number(p)));z=Math.floor(z/Number(p))}g.push(1n);while(a.length>=g.length){let [q,r]=div(a,g,p);if(r.length)break;out.push(g);a=q}}}if(a.length>1)out.push(a);return out}
 function solve(A,b,p){const n=A.length,Z=A.map((r,i)=>[...r,b[i]].map(x=>mod(x,p)));for(let j=0;j<n;j++){let i=j;while(i<n&&Z[i][j]===0n)i++;ok(i<n,"linear invertibility");[Z[i],Z[j]]=[Z[j],Z[i]];let u=inv(Z[j][j],p);Z[j]=Z[j].map(x=>mod(x*u,p));for(let k=0;k<n;k++)if(k!==j){let c=Z[k][j];Z[k]=Z[k].map((x,l)=>mod(x-c*Z[j][l],p))}}return Z.map(r=>r[n])}
 function lift(f,g0,p,L){let g=g0.slice(),[h,rem]=div(f,g,p);ok(!rem.length,"factor");const d=g.length-1;if(h.length===1)return f.slice();
 const h0=h.slice(),A=M(d,d,(i,j)=>div([...Array(j).fill(0n),...h0],g0,p)[1][i]??0n);
 let q=p;
 for(let k=1;k<L;k++){let diff=psub(f,pmul(g,h));ok(diff.every(x=>x%q===0n),"lift precondition");let E=red(diff.map(x=>x/q),p),r=div(E,g0,p)[1];let dg=solve(A,Array.from({length:d},(_,i)=>r[i]??0n),p);
 let [dh,rr]=div(psub(E,pmul(dg,h0)),g0,p);ok(!rr.length&&dh.length<h.length,"Hensel correction");for(let i=0;i<d;i++)g[i]+=q*dg[i];for(let i=0;i<h.length-1;i++)h[i]+=q*(dh[i]??0n);q*=p}
 ok(psub(f,pmul(g,h)).every(x=>x%q===0n),"lift certificate");return g}
 const spec=[{n:5,p:5n,f:[1n,1n,1n,1n,1n]},{n:7,p:7n,f:[1n,1n,1n,1n,1n,1n,1n]},{n:8,p:2n,f:[1n,0n,0n,0n,1n]},{n:9,p:3n,f:[1n,0n,0n,1n,0n,0n,1n]}],primes=[2n,3n,5n,7n,11n];
 function field(S){const n=S.f.length-1,z=()=>Array(n).fill(0n),one=z();one[0]=1n;const a=z();a[1]=1n;
 const mul=(x,y)=>{let b=Array(2*n-1).fill(0n);for(let i=0;i<n;i++)for(let j=0;j<n;j++)b[i+j]+=x[i]*y[j];for(let k=2*n-2;k>=n;k--)for(let j=0;j<n;j++)b[k-n+j]-=b[k]*S.f[j];return b.slice(0,n)};
 const basis=j=>{let a=z();a[j]=1n;return a};
 const mat=x=>{let c=Array.from({length:n},(_,i)=>mul(x,basis(i)));return M(n,n,(i,j)=>c[j][i])};
 const eq=(a,b)=>a.every((x,i)=>x===b[i]),pow=(x,k)=>{let y=one;while(k){if(k%2)y=mul(y,x);x=mul(x,x);k=Math.floor(k/2)}return y};
 return {n,z,one,a,mul,basis,mat,eq,pow,norm:x=>det(mat(x))}}
 const fields=spec.map(s=>({...s,K:field(s),cache:new Map()}));
 function decomp(S,p,L){let key=`${p}:${L}`;if(S.cache.has(key))return S.cache.get(key);let a;if(p===S.p){a=[{e:S.K.n,f:1,kind:"ramified",g:null}]}else{let fs=factors(S.f,p),prod=fs.reduce((a,b)=>pmul(a,b),[1n]);ok(!red(psub(prod,S.f),p).length,"factorization");const order=(()=>{let j=1,x=Number(p)%S.n;while(x!==1){x=x*Number(p)%S.n;j++;ok(j<=S.K.n,"order")}return j})();ok(fs.every(g=>g.length-1===order),"cyclotomic residue degree");a=fs.map(g=>({e:1,f:g.length-1,kind:fs.length===1?"inert":"split",g:lift(S.f,g,p,L)}))}
 S.cache.set(key,a);return a}
 let seed=20270105;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const stats={fixtures:0,fields:4,primeIdealCases:0,split:0,inert:0,ramified:0,positiveExponents:0,asymmetricPrimePairs:0,ramifiedCeilingCases:0,nonintegral:0,strictIndexSavings:0,maxRationalDenominator:"1",maxIdealNorm:"1",maxIndexRatio:"1",fieldStats:{}};
 let maxD=1n,maxN=1n,maxR=1n,checks=0;const records=[],witness={};
 function rec(f,j,kind,c,data){records.push([17001+8*f+j,kind,c,data]);checks+=c}
 for(let f=0;f<1000;f++){
  const S=fields[f%4],K=S.K,n=K.n;let fs=stats.fieldStats[S.n];if(!fs)fs=stats.fieldStats[S.n]={fixtures:0,split:0,inert:0,ramified:0,strictSavings:0};fs.fixtures++;stats.fixtures++;
  let p=primes[rnd(primes.length)],q=primes[rnd(primes.length)];while(q===p)q=primes[rnd(primes.length)];
  const ex=1+rnd(4),ey=1+rnd(3),D0=p**BigInt(ex)*q**BigInt(ey),ps=[[p,ex],[q,ey]];
  const zeta=K.a;ok(K.eq(K.pow(zeta,S.n),K.one),"root of unity");ok(K.norm(K.one)===1n,"unit norm");ok(K.norm(K.one.map((x,i)=>i===0?D0:0n))===D0**BigInt(n),"rational norm");
  rec(f,0,"integral cyclotomic basis",3,[S.n,n]);
  const m=1+rnd(3),N=Array.from({length:m},()=>Array.from({length:n},()=>BigInt(rnd(19)-9)));
  if(f%23===0)for(const r of N)r.fill(0n);
  else if(f%3!==0){const P=decomp(S,p,ex)[0];let g=K.z();if(P.kind==="ramified"){g[0]=1n;g[1]=-1n}else if(P.g.length<=n){for(let i=0;i<P.g.length;i++)g[i]=P.g[i]}else g[0]=p;
   const power=1+rnd(ex);for(let i=0;i<m;i++)N[i]=K.mul(N[i],K.pow(g,power));
  }
  let h=D0;for(const a of N)for(const x of a)h=gcd(h,x);const D=D0/h,Y=N.map(a=>a.map(x=>x/h));
  ok(Y.flat().reduce((g,x)=>gcd(g,x),D)===1n,"rational primitive");ok(N.every((a,i)=>a.every((x,j)=>D*x===D0*Y[i][j])),"rational reduction");
  // Actual exact system C X=F with diagonal nonzero algebraic factors; one elementary row shear.
  const c=Array.from({length:m},(_,i)=>K.pow(K.a,1+rnd(S.n-1)).map(x=>x*D0)),F=c.map((a,i)=>K.mul(a,N[i]).map(x=>x/D0));
  const C=M(m,m,(i,j)=>i===j?c[i]:K.z());
  if(m>1){let u=K.a;for(let j=0;j<m;j++)C[0][j]=C[0][j].map((x,k)=>x+K.mul(u,C[1][j])[k]);F[0]=F[0].map((x,k)=>x+K.mul(u,F[1])[k])}
  ok(c.every(a=>K.norm(a)!==0n),"nonsingular");ok(C.every((r,i)=>K.eq(r.reduce((a,x,j)=>a.map((v,k)=>v+K.mul(x,Y[j])[k]),K.z()),F[i].map(x=>x*D))),"exact algebraic equation");
  rec(f,1,"exact system and rational oracle",4,[m,String(D)]);
  let local=[],norm=1n,Dlocal=1n,dc=0,lc=0,ac=0;
  for(const [p,L] of ps){
   const P=decomp(S,p,L),modulus=p**BigInt(L);
   ok(P.reduce((s,a)=>s+a.e*a.f,0)===n,"degree sum");dc++;
   ok(P.every(a=>a.kind==="ramified"?p===S.p:p!==S.p),"ramification");dc++;
   const exponents=[];
   for(const a of P){
    let vals=N.map(x=>{if(a.kind==="ramified"){const u=K.norm(x);return Math.min(a.e*L,vp(u,p))}const r=div(x,a.g,modulus)[1];return Math.min(L,...r.map(y=>vp(y,p)))});
    const e=Math.max(0,a.e*L-Math.min(...vals));exponents.push(e);
    ok(vals.every(v=>v+e>=a.e*L),"local sufficiency");lc++;
    ok(e===0||vals.some(v=>v+e-1<a.e*L),"local necessity");lc++;
    if(a.kind!=="ramified"){
     for(let i=0;i<N.length;i++){const v=vals[i];ok(v===L||v>=0&&v<L,"truncated value");lc++;if(v<L){ok(div(N[i],a.g,p**BigInt(v+1))[1].length>0,"nonzero next residue");lc++}}
    }
    stats.primeIdealCases++;stats[a.kind]++;fs[a.kind]++;if(e)stats.positiveExponents++;if(a.e>1&&e%a.e)stats.ramifiedCeilingCases++;
    norm*=p**BigInt(a.f*e);local.push([String(p),a.kind,a.e,a.f,e,a.g?.map(String)??null]);
   }
   if(P.length>1&&Math.min(...exponents)!==Math.max(...exponents))stats.asymmetricPrimePairs++;
   const E=Math.max(...P.map((a,i)=>Math.ceil(exponents[i]/a.e)));Dlocal*=p**BigInt(E);ok(E===vp(D,p),"rational exponent");ac++;
   for(const x of N){if(K.norm(x)===0n)continue;const vn=vp(K.norm(x),p);const truncated=P.map(a=>a.kind==="ramified"?Math.min(a.e*L,vn):Math.min(L,...div(x,a.g,modulus)[1].map(y=>vp(y,p))));const total=truncated.reduce((s,v,i)=>s+P[i].f*v,0);ok(total<=vn&&(!truncated.some((v,i)=>v===P[i].e*L)?total===vn:true),"norm valuation consistency");lc++}
  }
  rec(f,2,"complete rational prime support and decomposition",dc+1,[ps.map(([p,e])=>[String(p),e]),String(D0)]);ok(ps.reduce((a,[p,e])=>a*p**BigInt(e),1n)===D0,"complete support");
  rec(f,3,"truncated local valuation certificates",lc,local);
  ok(Dlocal===D,"global rational denominator");ok(D**BigInt(n)%norm===0n,"ideal inclusion index");rec(f,4,"global ideal norm and clearing",ac+2,[String(D),String(norm)]);
  let B=I(n);for(const y of Y)for(const row of K.mat(y))B=intersect(B,row,D);
  const idx=B.reduce((a,r,i)=>a*r[i],1n);ok(idx===norm,"independent lattice norm");ok(abs(det(B))===norm,"lattice determinant");rec(f,5,"independent congruence lattice",2,[String(idx),B.map(r=>r.map(String))]);
  let cl=0;for(let j=0;j<n;j++){const b=col(B,j);ok(Y.every(y=>K.mul(y,b).every(x=>x%D===0n)),"integral basis");cl++;ok(contains(B,K.mul(zeta,b)),"ideal closure");cl++;ok(contains(B,K.basis(j).map(x=>x*D)),"rational ideal inclusion");cl++}
  rec(f,6,"ideal closure and inclusion",cl,[]);
  let minc=0;for(const [p] of ps){if(D%p===0n){ok(!contains(B,K.one.map(x=>x*(D/p))),"rational minimality");minc++}}
  const ratio=D**BigInt(n)/norm;ok(ratio>=1n,"index ratio");rec(f,7,"minimality and comparison",minc+1,[String(ratio)]);
  if(D>1n)stats.nonintegral++;if(ratio>1n){stats.strictIndexSavings++;fs.strictSavings++}if(D>maxD)maxD=D;if(norm>maxN)maxN=norm;
  if(ratio>maxR){maxR=ratio;witness.maxRatio={checkpoint:17008+8*f,cyclotomicOrder:S.n,degree:n,D:String(D),idealNorm:String(norm),ratio:String(ratio),numerators:Y.map(r=>r.map(String)),basis:B.map(r=>r.map(String)),local}}
 }
 stats.maxRationalDenominator=String(maxD);stats.maxIdealNorm=String(maxN);stats.maxIndexRatio=String(maxR);
 ok(records.length===8000&&records[7999][0]===25000,"ledger range");return {scope:"Synthetic cyclotomic algebraic systems; no actual principal-level Hecke operator evaluated.",stats,witness,checks,columns:["checkpoint","family","checks","detail"],records};
}
console.log(JSON.stringify(run(),null,2));
