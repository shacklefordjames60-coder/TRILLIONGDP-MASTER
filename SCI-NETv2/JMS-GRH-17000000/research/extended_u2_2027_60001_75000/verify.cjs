'use strict';
const fs=require('node:fs'),path=require('node:path');
function run(input,spectral){
 const d=input.data.find(x=>x.q===7),n=d.classes,primes=[29,37,41,53,61,73,89,97];
 const mod=(x,p)=>((x%p)+p)%p,add=([a,b],[c,d])=>[a+c,b+d],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],bar=([a,b])=>[a,-b],neg=([a,b])=>[-a,-b],norm=([a,b])=>a*a+b*b;
 const q=7,r=z=>z.map(x=>mod(x,q)),z=[0,0],one=[1,0],units=[[1,0],[0,1],[6,0],[0,6]],key=A=>A.flat().join(",");
 const mm=([a,b,c,d],[e,f,g,h])=>[r(add(mul(a,e),mul(b,g))),r(add(mul(a,f),mul(b,h))),r(add(mul(c,e),mul(d,g))),r(add(mul(c,f),mul(d,h)))];
 const star=([a,b,c,d])=>[r(bar(a)),r(bar(c)),r(bar(b)),r(bar(d))];
 const Gamma=[];for(const a of units)for(const b of units)Gamma.push([a,z,z,b],[z,a,b,z]);
 const cmap=new Map(),gset=new Set(Gamma.map(key));
 const count={},runs=[];let checks=0;
 const ok=(b,k)=>{if(!b)throw Error(k);checks++;count[k]=(count[k]||0)+1};
 for(let i=0;i<n;i++)for(const g of Gamma){const k=key(mm(g,d.reps[i]));ok(!cmap.has(k),"coset_disjoint");cmap.set(k,i)}
 ok(cmap.size===2688,"coset_complete");
 const M=f=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>f(i,j))),I=M((i,j)=>i===j?1n:0n),Z=()=>M(()=>0n);
 const plus=(a,b)=>M((i,j)=>a[i][j]+b[i][j]),scale=(a,c)=>a.map(r=>r.map(x=>x*c)),tp=a=>M((i,j)=>a[j][i]),trace=a=>a.reduce((s,r,i)=>s+r[i],0n);
 const prod=(a,b)=>{const c=Z();for(let i=0;i<n;i++)for(let k=0;k<n;k++)if(a[i][k])for(let j=0;j<n;j++)if(b[k][j])c[i][j]+=a[i][k]*b[k][j];return c};
 const cmp=(a,b,tag)=>{let start=checks;for(let i=0;i<n;i++)for(let j=0;j<n;j++)ok(a[i][j]===b[i][j],tag);runs.push([tag,start,checks])};
 const chi=spectral.detCharacter.map(BigInt),old=d.operators.filter((_,i)=>i%2===0).map(o=>o.matrix.map(r=>r.map(BigInt)));
 const blocks=spectral.spectral.map(s=>({a:s.projectorNumerator.map(r=>r.map(BigInt)),c:BigInt(s.projectorDenominator),dim:BigInt(s.rationalDimension),anchor:s.anchor,h:BigInt(s.square)}));
 const anchors=blocks.map(g=>prod(old[g.anchor],g.a));
 const rs=d.reps.map(star),out=[];
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const frac=(a,b)=>{if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [String(a/g),String(b/g)]};
 for(const p of primes){
  let root=0n,P=BigInt(p);while((root*root+1n)%P!==0n)root++;
  let modulus=P;for(let k=1;k<4;k++){let a=root;while((a*a+1n)%(modulus*P)!==0n)a+=modulus;ok(a<root+modulus*P,"hensel_unique_range");root=a;modulus*=P}
  ok((root*root+1n)%modulus===0n,"hensel_root");
  const g=[],by=new Map();for(let a=-p;a<=p;a++)for(let b=-p;b<=p;b++)if(a*a+b*b<=p*p){const x=[a,b],s=norm(x);g.push(x);if(!by.has(s))by.set(s,[]);by.get(s).push(x)}
  const cols=[];for(const a of g)for(const c of by.get(p*p-norm(a))??[])cols.push([a,c]);
  const mats=[],wdata=[];
  for(const rr of [root,modulus-root]){
   const rootN=Number(rr),ev=(x,m)=>mod(x[0]+rootN*x[1],m);
   const eligible=cols.filter(c=>c.every(x=>ev(x,p)===0)),lines=new Map();
   for(const [a,c] of eligible)for(const [b,d] of eligible){
    if(add(mul(bar(a),b),mul(bar(c),d)).some(Boolean))continue;
    const A=[a,b,c,d],D=add(mul(a,d),neg(mul(b,c))),val=ev(D,p**4);
    if(!val||val%p**3)continue;
    const [A0,B0,C0,D0]=A.map(x=>ev(x,p*p)/p);
    ok([A0,B0,C0,D0].every(Number.isInteger)&&mod(A0*D0-B0*C0,p)===0&&(A0||B0||C0||D0),"rank_one");
    let [x,y]=(A0||C0)?[A0,C0]:[B0,D0],line=p;if(x){let i=1;while(mod(i*x,p)!==1)i++;line=mod(y*i,p)}
    if(!lines.has(line))lines.set(line,[]);lines.get(line).push(A)
   }
   ok(lines.size===p+1,"all_neighbors");let pinv=1;while(mod(p*pinv,q)!==1)pinv++;
   const red=A=>A.map(x=>r(x.map(y=>y*pinv))),neighbors=[];
   for(const [line,As] of lines){ok(As.length===32,"witness_count");const a=red(As[0]);for(const A of As)ok(gset.has(key(mm(star(a),red(A)))),"witness_choice");neighbors.push({line,A:As[0],gamma:a})}
   const inv=neighbors.map(x=>star(x.gamma)),H=Array.from({length:n},()=>Array(n).fill(0));
   const start=checks;
   for(let i=0;i<n;i++){
    const X=inv.map(a=>mm(a,d.reps[i]));
    for(const a of X){const j=cmap.get(key(a));ok(j!==undefined,"coset_lookup");H[i][j]++}
    // Independent full finite membership test, for each target.
    for(let j=0;j<n;j++){let v=0;for(const a of X)if(gset.has(key(mm(a,rs[j]))))v++;ok(v===H[i][j],"matrix_entry")}
   }
   runs.push(["matrix_entry_and_lookup",start,checks]);
   for(let i=0;i<n;i++)ok(H[i].reduce((s,v)=>s+v,0)===p+1&&H.reduce((s,row)=>s+row[i],0)===p+1,"regularity");
   mats.push(H.map(r=>r.map(BigInt)));wdata.push({root:String(rr),eligible:eligible.length,neighbors:neighbors.map(({line,A})=>({line,A}))});
  }
  const T=mats[0],A=mats[1];cmp(tp(T),A,"adjoint");cmp(prod(T,A),prod(A,T),"normality");
  for(const o of old){cmp(prod(T,o),prod(o,T),"old_commutation");cmp(prod(T,tp(o)),prod(tp(o),T),"old_adjoint_commutation")}
  for(let i=0;i<n;i++){ok(T[i].reduce((s,x)=>s+x,0n)===BigInt(p+1),"constant");ok(T[i].reduce((s,x,j)=>s+x*chi[j],0n)===BigInt(p+1)*chi[i]||T[i].reduce((s,x,j)=>s+x*chi[j],0n)===-BigInt(p+1)*chi[i],"character_abs")}
  const char=T[0].reduce((s,x,j)=>s+x*chi[j],0n)*chi[0];
  for(let i=0;i<n;i++)ok(T[i].reduce((s,x,j)=>s+x*chi[j],0n)===char*chi[i],"character_eigenvalue");
  const coefficients=[];let allScalar=true,maxSquared=0;
  for(let k=0;k<blocks.length;k++){
   const B=blocks[k],TP=prod(T,B.a),AP=anchors[k],anum=trace(TP),aden=B.c*B.dim,bnum=trace(prod(old[B.anchor],TP)),bden=aden*B.h;
   // T P = a P + b T_anchor P, with rational a,b. Exact component comparisons.
   const lhs=scale(TP,aden*bden),rhs=plus(scale(B.a,anum*bden),scale(AP,bnum*aden));
   const match=lhs.every((row,i)=>row.every((x,j)=>x===rhs[i][j]));
   if(match)cmp(lhs,rhs,"spectral_scalar");else allScalar=false;
   let sq=null;
   if(match){const a=Number(anum)/Number(aden),b=Number(bnum)/Number(bden),h=Number(B.h);sq=Math.max((a+b*Math.sqrt(Math.max(0,h)))**2,(a-b*Math.sqrt(Math.max(0,h)))**2)+ (h<0?-h*b*b:0);if(k<6)maxSquared=Math.max(maxSquared,sq)}
   coefficients.push({block:k+1,a:frac(anum,aden),b:frac(bnum,bden),anchorSquare:String(B.h),scalarOnPriorJointEigenspaces:match,maxSquared:sq});
  }
  // Exact positive definiteness certificate for 4p I - S on the character-free space.
  // Add full character eigenvalues back to make the full-space matrix positive definite.
  const S=prod(T,A),C=plus(scale(plus(scale(I,BigInt(4*p)),scale(S,-1n)),BigInt(n)),M((i,j)=>BigInt((p+1)**2)*(1n+chi[i]*chi[j])));
  const B=C.map(r=>r.slice());let prev=1n,pivots=[];
  for(let k=0;k<n;k++){const v=B[k][k];ok(v>0n,"positive_leading_minor");pivots.push(String(v));if(k===n-1)break;for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){let w=B[i][j]*v-B[i][k]*B[k][j];ok(w%prev===0n,"bareiss_exact");B[i][j]=w/prev}prev=v;for(let i=k+1;i<n;i++)B[i][k]=0n}
  out.push({p,columns:cols.length,characterEigenvalue:String(char),allScalar,maxSquared:allScalar?maxSquared:null,coefficients,positiveLeadingMinors:pivots,witnesses:wdata,matrices:mats.map(a=>a.map(row=>row.map(Number)))});
 }
 // Count recorded assertions, not independent mathematical results.
 const records=Array.from({length:15000},(_,i)=>{let lo=Math.floor(i*checks/15000),hi=Math.floor((i+1)*checks/15000);return [60001+i,lo,hi,hi-lo]});
 return {scope:"Standalone level-7 U(2) only; exact positive-definite certificates, not master operator.",stats:{checks,blocks:records.length,counts:count,primes},out,runs,records,recordColumns:["checkpoint","firstAssertionInclusive","endAssertionExclusive","recordedChecks"]};
}
const read=p=>JSON.parse(fs.readFileSync(path.join(__dirname,p),'utf8'));console.log(JSON.stringify(run(read('../u2_2027_35001_55000/results.json'),read('../spectral_2027_55001_60000/results.json')),null,2));
