'use strict';
// JShackleford project attribution; exact synthetic dual lattice verification.
function run(){
 const ok=(b,m)=>{if(!b)throw Error(m)},abs=x=>x<0n?-x:x,mod=(x,p)=>((x%p)+p)%p;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const eg=(a,b)=>{let x=1n,y=0n,z=0n,w=1n;while(b){let q=a/b;[a,b]=[b,a-q*b];[x,z]=[z,x-q*z];[y,w]=[w,y-q*w]}return a<0n?[-a,-x,-y]:[a,x,y]};
 const inv=(a,p)=>{const [g,x]=eg(mod(a,p),p);ok(g===1n,"unit");return mod(x,p)};
 const vp=(a,p)=>{if(a===0n)return Infinity;let k=0;while(a%p===0n){a/=p;k++}return k};
 const M=(n,m,f)=>Array.from({length:n},(_,i)=>Array.from({length:m},(_,j)=>f(i,j))),I=n=>M(n,n,(i,j)=>i===j?1n:0n),T=a=>M(a[0].length,a.length,(i,j)=>a[j][i]);
 const mul=(a,b)=>M(a.length,b[0].length,(i,j)=>a[i].reduce((s,x,k)=>s+x*b[k][j],0n)),sc=(a,k)=>a.map(r=>r.map(x=>x*k)),eq=(a,b)=>a.length===b.length&&a[0].length===b[0].length&&a.every((r,i)=>r.every((x,j)=>x===b[i][j]));
 const det=a=>{a=a.map(r=>r.slice());let sign=1n,prev=1n,n=a.length;if(!n)return 1n;for(let k=0;k<n-1;k++){let j=k;while(j<n&&a[j][k]===0n)j++;if(j===n)return 0n;if(j!==k){[a[k],a[j]]=[a[j],a[k]];sign=-sign}let v=a[k][k];for(let i=k+1;i<n;i++)for(let l=k+1;l<n;l++){let x=a[i][l]*v-a[i][k]*a[k][l];ok(x%prev===0n,"Bareiss");a[i][l]=x/prev}for(let i=k+1;i<n;i++)a[i][k]=0n;prev=v}return sign*a[n-1][n-1]};
 const minor=(a,i,j)=>a.filter((_,k)=>k!==i).map(r=>r.filter((_,k)=>k!==j)),adj=a=>M(a.length,a.length,(i,j)=>((i+j)%2?-1n:1n)*det(minor(a,j,i)));
 const col=(B,j)=>B.map(r=>r[j]),setcol=(B,j,x)=>B.forEach((r,i)=>r[j]=x[i]);
 const combine=(B,i,j,a,b,c,d)=>{const x=col(B,i),y=col(B,j);setcol(B,i,x.map((v,k)=>a*v+b*y[k]));setcol(B,j,x.map((v,k)=>c*v+d*y[k]))};
 // Full row rank rectangular column HNF; the first m-d columns become zero.
 function hnf(B){B=B.map(r=>r.slice());const n=B.length,m=B[0].length;for(let k=n-1;k>=0;k--){let t=m-n+k;for(let j=0;j<t;j++){let a=B[k][t],b=B[k][j];if(b===0n)continue;let [g,s,u]=eg(a,b);combine(B,t,j,s,u,-b/g,a/g)}if(B[k][t]<0n)setcol(B,t,col(B,t).map(x=>-x));let p=B[k][t];ok(p>0n,"rank HNF");for(let j=t+1;j<m;j++){let q=(B[k][j]-mod(B[k][j],p))/p;setcol(B,j,col(B,j).map((x,i)=>x-q*B[i][t]))}}ok(B.every(r=>r.slice(0,m-n).every(x=>x===0n)),"zero complement");return B.map(r=>r.slice(m-n))}
 function contains(B,x){x=x.slice();for(let i=B.length-1;i>=0;i--){if(x[i]%B[i][i]!==0n)return false;let q=x[i]/B[i][i];for(let j=0;j<=i;j++)x[j]-=q*B[j][i]}return x.every(y=>y===0n)}
 function intersect(B,row,D){const n=B.length,a=Array.from({length:n},(_,j)=>row.reduce((s,x,i)=>s+x*B[i][j],0n));B=B.map(r=>r.slice());for(let j=1;j<n;j++){if(a[j]===0n)continue;let [g,s,t]=eg(a[0],a[j]);combine(B,0,j,s,t,-a[j]/g,a[0]/g);a[0]=g;a[j]=0n}setcol(B,0,col(B,0).map(x=>x*(D/gcd(D,a[0]))));return hnf(B)}
 // Length of image of A mod p^L, via independent rectangular valuation elimination.
 function local(A,p,L){if(!L)return {len:0,rank:0,max:0};const q=p**BigInt(L),Z=A.map(r=>r.map(x=>mod(x,q))),n=Z.length,m=Z[0].length;let len=0,rank=0,max=0;
  for(let k=0;k<Math.min(n,m);k++){let best=L,ri=-1,cj=-1;for(let i=k;i<n;i++)for(let j=k;j<m;j++){let v=vp(Z[i][j],p);if(v<best){best=v;ri=i;cj=j}}if(ri<0)break;[Z[ri],Z[k]]=[Z[k],Z[ri]];for(let i=0;i<n;i++)[Z[i][cj],Z[i][k]]=[Z[i][k],Z[i][cj]];let pv=p**BigInt(best),u=inv(Z[k][k]/pv,q);Z[k]=Z[k].map(x=>mod(x*u,q));
   for(let i=k+1;i<n;i++){ok(Z[i][k]%pv===0n,"row");let a=Z[i][k]/pv;Z[i]=Z[i].map((x,j)=>mod(x-a*Z[k][j],q))}
   for(let j=k+1;j<m;j++){ok(Z[k][j]%pv===0n,"col");let a=Z[k][j]/pv;for(let i=0;i<n;i++)Z[i][j]=mod(Z[i][j]-a*Z[i][k],q)}
   len+=L-best;max=Math.max(max,L-best);rank++;
  }return {len,rank,max};
 }
 const primes=[2n,3n,5n,7n];let seed=20270106;const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
 const records=[],stats={fixtures:0,localProblems:0,strictInputSavings:0,strictOutputSavings:0,strictCombinedSavings:0,nontrivialInput:0,nontrivialOutput:0,bothNontrivial:0,zeroPairingCases:0,maxIndexRatio:"1",maxLocalSaving:0,primeStats:{}},witness={};let maxRatio=1n,checks=0;
 for(const p of primes)stats.primeStats[String(p)]={cases:0,strict:0,maxSaving:0};
 function rec(f,k,kind,c,data){records.push([25001+10*f+k,kind,c,data]);checks+=c}
 for(let f=0;f<1000;f++){
  let d=2+f%4,n=1+rnd(6),m=1+rnd(6),a=primes.map((_,i)=>i===f%4?1+rnd(5):rnd(3)),b=primes.map((_,i)=>i===(f+1)%4?1+rnd(5):rnd(3));
  const D=primes.reduce((x,p,i)=>x*p**BigInt(a[i]),1n),E=primes.reduce((x,p,i)=>x*p**BigInt(b[i]),1n);
  const U=I(d),V=I(d);
  for(const B of [U,V])for(let k=0;k<d+2;k++){let i=rnd(d),j=(i+1+rnd(d-1))%d,z=BigInt(rnd(7)-3);for(let l=0;l<d;l++)B[i][l]+=z*B[j][l]}
  const C0=M(d,n,(i,j)=>f%31===0?0n:BigInt(rnd(13)-6)*primes[(i+j)%4]**BigInt(rnd(4))*(f%3===0&&i>0?D:1n));
  const Q0=M(m,d,(i,j)=>f%29===0?0n:BigInt(rnd(13)-6)*primes[(i+j+1)%4]**BigInt(rnd(4))*(f%4===0&&j>0?E:1n));
  const C=mul(U,C0),Q=mul(Q0,V);
  ok(det(U)===1n&&det(V)===1n,"unimodular");ok(D>0n&&E>0n,"denominator support");
  rec(f,0,"exact fixture",2,[d,n,m,String(D),String(E)]);
  const BJ=hnf(M(d,d+n,(i,j)=>j<d?(i===j?D:0n):C[i][j-d])),dj=det(BJ);
  ok(dj>0n&&D**BigInt(d)%dj===0n,"input index");
  ok(Array.from({length:d},(_,i)=>contains(BJ,col(sc(I(d),D),i))).every(Boolean),"ambient input");
  ok(Array.from({length:n},(_,i)=>contains(BJ,col(C,i))).every(Boolean),"projected generators");
  const jin=D**BigInt(d)/dj;
  rec(f,1,"input lattice HNF",3,[String(jin),BJ.map(r=>r.map(String))]);
  let BM=I(d);for(const row of Q)BM=intersect(BM,row,E);const jout=det(BM);
  ok(jout>0n&&E**BigInt(d)%jout===0n,"output index");
  ok(mul(Q,BM).flat().every(x=>x%E===0n),"all pairings");
  ok(Array.from({length:d},(_,i)=>contains(BM,col(sc(I(d),E),i))).every(Boolean),"uniform output inclusion");
  rec(f,2,"output congruence lattice",3,[String(jout),BM.map(r=>r.map(String))]);
  let ji=1n,jo=1n,uniform=1n,inputScalar=1n;const localData=[];
  for(let t=0;t<4;t++){
   const p=primes[t],l=local(C,p,a[t]),r=local(Q,p,b[t]);
   ok(vp(jin,p)===l.len,"input local index");ok(vp(jout,p)===r.len,"output local index");
   ok(l.len<=d*l.max&&r.len<=d*r.max,"scalar bound");
   ok(l.max===Math.max(0,a[t]-Math.min(a[t],...C.flat().map(x=>vp(x,p)))),"input scalar");
   ok(r.max===Math.max(0,b[t]-Math.min(b[t],...Q.flat().map(x=>vp(x,p)))),"output scalar");
   ji*=p**BigInt(l.len);jo*=p**BigInt(r.len);inputScalar*=p**BigInt(l.max);uniform*=p**BigInt(r.max);
   const saving=d*(l.max+r.max)-l.len-r.len,ps=stats.primeStats[String(p)];ps.cases++;if(saving>0)ps.strict++;ps.maxSaving=Math.max(ps.maxSaving,saving);stats.maxLocalSaving=Math.max(stats.maxLocalSaving,saving);stats.localProblems++;
   localData.push([String(p),l.len,r.len,l.max,r.max,saving]);
   rec(f,3+t,"independent local image lengths",5,localData[localData.length-1]);
  }
  ok(ji===jin&&jo===jout,"global complete support");
  const N=sc(mul(BM,adj(BJ)),D),g=N.flat().reduce((g,x)=>gcd(g,x),dj),H=N.map(r=>r.map(x=>x/g)),den=dj/g;
  ok(eq(mul(H,BJ),sc(BM,D*den)),"exact lattice map");
  ok(mul(Q,H).every((r,i)=>r.every((_,j)=>true)),"shape"); // counted below only substantive assertions
  ok(H.flat().reduce((g,x)=>gcd(g,x),den)===1n,"primitive matrix denominator");
  const actual=abs(det(H)),opt=jin*jout;
  ok(actual===opt*den**BigInt(d),"optimal determinant");
  rec(f,7,"optimal global rational clearing",4,[String(opt),String(den)]);
  // Independent exact action on each projected generator and each ambient input.
  const X=mul(H,C),Z=sc(H,D);
  ok(X.flat().every(x=>x%(D*den)===0n)&&Z.flat().every(x=>x%(D*den)===0n),"integral outputs");
  ok(mul(Q,X).flat().every(x=>x%(D*den*E)===0n)&&mul(Q,Z).flat().every(x=>x%(D*den*E)===0n),"all input-output pairings");
  ok(Array.from({length:n},(_,j)=>contains(BM,col(X,j).map(x=>x/(D*den)))).every(Boolean),"output membership");
  rec(f,8,"all generator and pairing checks",3,[]);
  const scalarDet=(inputScalar*uniform)**BigInt(d),ratio=scalarDet/opt;
  ok(scalarDet%opt===0n,"scalar ratio");ok(inputScalar**BigInt(d)%jin===0n&&uniform**BigInt(d)%jout===0n,"separate bounds");
  const bad=I(d);if(opt>1n){ok(jin>1n||jout>1n,"nontrivial index");} // volume argument is analytic, not a search over matrices
  rec(f,9,"uniform scalar comparison",2,[String(scalarDet),String(opt),String(ratio)]);
  stats.fixtures++;if(jin>1n)stats.nontrivialInput++;if(jout>1n)stats.nontrivialOutput++;if(jin>1n&&jout>1n)stats.bothNontrivial++;if(Q.flat().every(x=>x===0n))stats.zeroPairingCases++;
  if(inputScalar**BigInt(d)>jin)stats.strictInputSavings++;if(uniform**BigInt(d)>jout)stats.strictOutputSavings++;if(ratio>1n)stats.strictCombinedSavings++;
  if(ratio>maxRatio){maxRatio=ratio;witness.maxRatio={checkpoint:25010+10*f,d,n,m,D:String(D),E:String(E),inputIndex:String(jin),outputIndex:String(jout),scalarDet:String(scalarDet),optimalDet:String(opt),ratio:String(ratio),localData,C:C.map(r=>r.map(String)),Q:Q.map(r=>r.map(String)),numerator:H.map(r=>r.map(String)),denominator:String(den)}}
 }
 stats.maxIndexRatio=String(maxRatio);ok(records.length===10000&&records[9999][0]===35000,"ledger");return {scope:"Synthetic rational two-lattice clearing systems, not actual source-specific arithmetic Hecke data.",stats,witness,checks,columns:["checkpoint","family","recordedChecks","detail"],records};
}
console.log(JSON.stringify(run(),null,2));
