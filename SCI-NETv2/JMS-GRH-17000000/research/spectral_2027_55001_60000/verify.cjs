'use strict';
// JShackleford project attribution; exact standalone spectral verification.
const fs=require('node:fs');const path=require('node:path');
function run(input) {
 const d=input.data.find(x=>x.q===7), n=d.classes;
 const M=f=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>f(i,j)));
 const I=M((i,j)=>i===j?1n:0n), Z=()=>M(()=>0n);
 const add=(a,b)=>M((i,j)=>a[i][j]+b[i][j]);
 const sc=(a,c)=>a.map(r=>r.map(x=>x*c));
 const sub=(a,b)=>add(a,sc(b,-1n));
 const tp=a=>M((i,j)=>a[j][i]);
 const mul=(a,b)=>{let c=Z();for(let i=0;i<n;i++)for(let k=0;k<n;k++)if(a[i][k])for(let j=0;j<n;j++)if(b[k][j])c[i][j]+=a[i][k]*b[k][j];return c};
 const tr=a=>a.reduce((s,r,i)=>s+r[i],0n);
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const counts={},runs=[];let checks=0;
 function ok(b,tag){if(!b)throw Error(tag);checks++;counts[tag]=(counts[tag]||0)+1}
 function cmp(a,b,tag){const start=checks;for(let i=0;i<n;i++)for(let j=0;j<n;j++)ok(a[i][j]===b[i][j],tag);runs.push({tag,start,end:checks})}
 function reduce(a,c){if(c<0n){a=sc(a,-1n);c=-c}const g=a.flat().reduce((h,x)=>gcd(h,x),c);return {a:a.map(r=>r.map(x=>x/g)),c:c/g}}
 const plus=(p,q)=>reduce(add(sc(p.a,q.c),sc(q.a,p.c)),p.c*q.c);
 const T=d.operators.filter((_,i)=>i%2===0).map(o=>o.matrix.map(r=>r.map(BigInt)));
 const A=T.map(tp);
 ok(n===84&&T.length===3,"input");
 for(let i=0;i<3;i++){cmp(A[i],d.operators[2*i+1].matrix.map(r=>r.map(BigInt)),"source_adjoint");cmp(mul(T[i],A[i]),mul(A[i],T[i]),"normality")}
 for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){cmp(mul(T[i],T[j]),mul(T[j],T[i]),"commutation");cmp(mul(T[i],A[j]),mul(A[j],T[i]),"adjoint_commutation")}
 const S=T.map((a,i)=>mul(a,A[i]));
 const R=T.map((a,i)=>add(a,A[i]));
 const ops=[...S,...R.map(a=>mul(a,a))];
 const vals=[[0,2,8,9,36],[0,4,16,18,196],[2,9,36,324],[0,8,32,36,144],[0,16,72,784],[0,8,36,1296]];
 const ps=ops.map((B,k)=>{
  cmp(B,tp(B),"symmetric_generators");
  let f=I;for(const v of vals[k])f=mul(f,sub(B,sc(I,BigInt(v))));
  cmp(f,Z(),"annihilator");
  let sum={a:Z(),c:1n};
  const out=vals[k].map(v=>{
   let a=I,c=1n;
   for(const w of vals[k])if(w!==v){a=mul(a,sub(B,sc(I,BigInt(w))));c*=BigInt(v-w)}
   const p=reduce(a,c);
   cmp(mul(p.a,p.a),sc(p.a,p.c),"individual_idempotence");
   cmp(mul(B,p.a),sc(p.a,BigInt(v)),"individual_eigenspace");
   ok(tr(p.a)>0n&&tr(p.a)%p.c===0n,"individual_rank");
   sum=plus(sum,p);
   return {...p,v,dim:Number(tr(p.a)/p.c)};
  });
  cmp(sum.a,sc(I,sum.c),"individual_resolution");return out;
 });
 let groups=[{a:I,c:1n,values:[],dim:n}];
 for(const list of ps){
  const next=[];
  for(const g of groups)for(const h of list){
   const p=reduce(mul(g.a,h.a),g.c*h.c),t=tr(p.a);
   ok(t>=0n&&t%p.c===0n,"intersection_trace");
   if(t===0n){cmp(p.a,Z(),"empty_intersection");continue}
   next.push({...p,values:[...g.values,h.v],dim:Number(t/p.c)});
  }groups=next;
 }
 const expected=[
 [[0,16,36,0,0,0],14,1,-16,[[0,1],[1,1],[3,2]],["0","4i","6i"]],
 [[2,18,2,0,0,0],12,0,-2,[[1,1],[-3,1],[1,1]],["i√2","-3i√2","i√2"]],
 [[2,18,2,8,72,8],12,0,2,[[1,1],[3,1],[1,1]],["√2","3√2","√2"]],
 [[8,0,2,32,0,8],12,0,8,[[1,1],[0,1],[-1,2]],["2√2","0","-√2"]],
 [[9,4,9,0,0,0],16,0,-9,[[1,1],[-2,3],[1,1]],["3i","-2i","3i"]],
 [[9,4,9,36,16,36],16,0,9,[[1,1],[2,3],[1,1]],["3","2","3"]],
 [[36,196,324,144,784,1296],2,0,36,[[1,1],[7,3],[3,1]],["6","14","18"]]
 ];
 ok(groups.length===expected.length,"joint_count");
 let sum={a:Z(),c:1n};const spectral=[];
 for(let k=0;k<groups.length;k++){
  const g=groups[k];
  const [v,dim,anchor,square,ratios,lambda]=expected[k];
  ok(String(g.values)===String(v)&&g.dim===dim,"joint_labels_rank");
  cmp(g.a,tp(g.a),"joint_symmetry");
  cmp(mul(g.a,g.a),sc(g.a,g.c),"joint_idempotence");
  for(let i=0;i<k;i++)cmp(mul(g.a,groups[i].a),Z(),"joint_orthogonality");
  for(let i=0;i<6;i++)cmp(mul(ops[i],g.a),sc(g.a,BigInt(g.values[i])),"joint_eigenvalues");
  const B=mul(T[anchor],g.a);
  cmp(mul(T[anchor],B),sc(g.a,BigInt(square)),"anchor_square");
  ok(tr(B)===0n&&g.dim%2===0,"anchor_trace");
  for(let j=0;j<3;j++){const [u,v]=ratios[j];cmp(sc(mul(T[j],g.a),BigInt(v)),sc(B,BigInt(u)),"hecke_proportionality")}
  sum=plus(sum,g);
  spectral.push({squaredSingular:g.values.slice(0,3),squaredRealDouble:g.values.slice(3),rationalDimension:g.dim,lambdaPlus:lambda,lambdaMinus:lambda.map(x=>x==="0"?x:x[0]==="-"?x.slice(1):"-"+x),multiplicityEach:g.dim/2,anchor,square,ratios,projectorDenominator:String(g.c),projectorNumerator:g.a.map(r=>r.map(String))});
 }
 cmp(sum.a,sc(I,sum.c),"joint_resolution");
 const mod=x=>((x%7)+7)%7;
 const ga=(a,b)=>[mod(a[0]+b[0]),mod(a[1]+b[1])];
 const gm=(a,b)=>[mod(a[0]*b[0]-a[1]*b[1]),mod(a[0]*b[1]+a[1]*b[0])];
 const chi=d.reps.map(([a,b,c,e])=>{
  let z=ga(gm(a,e),gm(b,c).map(x=>-x));z=gm(gm(z,z),gm(z,z));
  ok(z[1]===0&&(z[0]===1||z[0]===6),"det_character_value");
  return BigInt(z[0]===1?1:-1);
 });
 ok(chi.reduce((s,x)=>s+x,0n)===0n,"det_character_orthogonal");
 const primes=[5,13,17],degree=[6,14,18];
 for(let j=0;j<3;j++)for(let i=0;i<n;i++){
  ok(T[j][i].reduce((s,x)=>s+x,0n)===BigInt(degree[j]),"constant_character");
  ok(T[j][i].reduce((s,x,k)=>s+x*chi[k],0n)===-BigInt(degree[j])*chi[i],"det_character_eigenvalue");
 }
 const top=groups.at(-1);
 cmp(sc(top.a,BigInt(n)),sc(M((i,j)=>1n+chi[i]*chi[j]),top.c),"character_projector");
 const nonchar=[9,18,36];
 for(let j=0;j<3;j++){
  ok(Math.max(...groups.slice(0,-1).map(g=>g.values[j]))===nonchar[j],"noncharacter_max");
  ok(nonchar[j]<=4*primes[j],"ramanujan_scaled_bound");
 }
 const old=input.data.find(a=>a.q===3);
 for(let i=0;i<3;i++){
  const a=[0,2,0][i],b=[2,4,6][i],mat=old.operators[2*i].matrix;
  for(let j=0;j<3;j++)for(let k=0;k<3;k++)ok(mat[j][k]===b+(j===k?a:0),"level3_replay");
 }
 const records=Array.from({length:5000},(_,i)=>{const lo=Math.floor(i*checks/5000),hi=Math.floor((i+1)*checks/5000);return [55001+i,lo,hi,hi-lo]});
 return {scope:"Exact simultaneous spectrum of standalone trivial-weight U(2) level 7, not the master marked Hecke operator.",input:{commit:"06f84fd2c58b2bc8c56ef3c5f2a1f5ca2b51d619",blob:"62246032450f6b1017efde6660c4320a1bd20cbc",dimension:n},stats:{checks,blocks:records.length,counts,individualSpectra:ps.map(p=>p.map(x=>[x.v,x.dim])),jointRationalBlocks:groups.length,jointComplexEigenspaces:2*groups.length,characterFreeDimension:82,constantFreeDimension:83,constantFreeSquaredNorms:[36,196,324],characterFreeSquaredNorms:nonchar},spectral,detCharacter:chi.map(Number),matrixCheckRuns:runs,records,recordColumns:["checkpoint","firstAssertionInclusive","endAssertionExclusive","recordedChecks"]};
}
const input=JSON.parse(fs.readFileSync(process.argv[2]||path.join(__dirname,'../u2_2027_35001_55000/results.json'),'utf8'));console.log(JSON.stringify(run(input),null,2));
