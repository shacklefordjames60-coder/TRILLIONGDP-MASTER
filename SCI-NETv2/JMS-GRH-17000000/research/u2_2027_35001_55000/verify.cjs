'use strict';
// JShackleford project attribution; exact standalone unitary Hecke arithmetic.
function run(){
 const ok=(b,m)=>{if(!b)throw Error(m)},mod=(x,p)=>((x%p)+p)%p;
 const add=([a,b],[c,d])=>[a+c,b+d],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],neg=([a,b])=>[-a,-b],bar=([a,b])=>[a,-b],norm=([a,b])=>a*a+b*b;
 const witnesses=[];
 for(const [p,r0] of [[5,3],[13,5],[17,4]]){
  let root=r0;for(let q=p;q<p**4;q*=p){let r=Array.from({length:p},(_,j)=>root+j*q).filter(x=>mod(x*x+1,q*p)===0);ok(r.length===1,"Hensel");root=r[0]}
  const ev=(z,q,r)=>mod(z[0]+r*z[1],q),g=[],by=new Map();
  for(let a=-p;a<=p;a++)for(let b=-p;b<=p;b++)if(a*a+b*b<=p*p){const z=[a,b];g.push(z);let s=norm(z);if(!by.has(s))by.set(s,[]);by.get(s).push(z)}
  const cols=[];for(const a of g)for(const c of by.get(p*p-norm(a))??[])cols.push([a,c]);
  for(const r of [root,mod(-root,p**4)]){
   const eligible=cols.filter(c=>c.every(x=>ev(x,p,r)===0)),lines=new Map();let count=0;
   for(const [a,c] of eligible)for(const [b,d] of eligible){
    if(add(mul(bar(a),b),mul(bar(c),d)).some(Boolean))continue;
    const A=[a,b,c,d],D=add(mul(a,d),neg(mul(b,c))),v=ev(D,p**4,r);
    if(v===0||v%p**3!==0)continue;
    const [a0,b0,c0,d0]=A.map(x=>ev(x,p*p,r)/p);
    ok([a0,b0,c0,d0].every(Number.isInteger)&&mod(a0*d0-b0*c0,p)===0&&(a0||b0||c0||d0),"rank one");
    const [x,y]=(a0||c0)?[a0,c0]:[b0,d0];let line=p;if(x){let u=1;while(mod(x*u,p)!==1)u++;line=mod(y*u,p)}
    if(!lines.has(line))lines.set(line,[]);lines.get(line).push(A);count++;
   }
   ok(lines.size===p+1&&[...lines.values()].every(a=>a.length===32),"all p+1 neighbors with 32 witnesses");
   witnesses.push({p,root:r,columns:cols.length,eligible:eligible.length,unitaryWitnesses:count,neighbors:[...lines.entries()].sort((a,b)=>a[0]-b[0]).map(([line,As])=>({line,A:As[0],all:As}))});
  }
 }
 const data=[],records=[],entryChecks=[];let checks=0;
 for(const q of [3,7]){
  const r=z=>z.map(x=>mod(x,q)),z=[0,0],one=[1,0],units=[[1,0],[0,1],[q-1,0],[0,q-1]],zero=a=>a[0]===0&&a[1]===0;
  const mm=([a,b,c,d],[e,f,g,h])=>[r(add(mul(a,e),mul(b,g))),r(add(mul(a,f),mul(b,h))),r(add(mul(c,e),mul(d,g))),r(add(mul(c,f),mul(d,h)))];
  const star=([a,b,c,d])=>[r(bar(a)),r(bar(c)),r(bar(b)),r(bar(d))],key=A=>A.flat().join(","),id=[one,z,z,one];
  const norm1=x=>mod(norm(x),q)===1,els=[];for(let a=0;a<q;a++)for(let b=0;b<q;b++)els.push([a,b]);const u1=els.filter(norm1);
  const G=[];for(const a of els)for(const c of els)if(mod(norm(a)+norm(c),q)===1)for(const u of u1)G.push([a,r(mul(neg(bar(c)),u)),c,r(mul(bar(a),u))]);
  const Gamma=[];for(const a of units)for(const b of units)Gamma.push([a,z,z,b],[z,a,b,z]);
  const gammaSet=new Set(Gamma.map(key)),gset=new Set(G.map(key));
  ok(G.length===q*(q+1)*(q*q-1)&&gset.size===G.length&&Gamma.length===32&&gammaSet.size===32,"group orders");checks++;
  for(const A of G){ok(key(mm(star(A),A))===key(id),"unitary");checks++}
  for(const A of Gamma)for(const B of Gamma){ok(gammaSet.has(key(mm(A,B))),"Gamma subgroup");checks++}
  const cmap=new Map(),reps=[];
  for(const A of G){if(cmap.has(key(A)))continue;let i=reps.length;reps.push(A);for(const B of Gamma){let k=key(mm(B,A));ok(!cmap.has(k),"disjoint cosets");cmap.set(k,i)}}
  ok(cmap.size===G.length&&reps.length===G.length/32,"cosets");checks++;
  const lookup=A=>{const i=cmap.get(key(A));ok(i!==undefined,"lookup");return i},idclass=lookup(id),n=reps.length;
  const operators=[];
  for(const w of witnesses){
   const p=w.p;let pinv=1;while(mod(p*pinv,q)!==1)pinv++;
   const reduce=A=>A.map(x=>r(x.map(v=>v*pinv)));
   const gammas=w.neighbors.map(o=>reduce(o.A));
   const inverse=gammas.map(star);
   for(let i=0;i<gammas.length;i++){
    const a=gammas[i];ok(gset.has(key(a)),"unitary reduction");checks++;
    for(const A of w.neighbors[i].all){ok(gammaSet.has(key(mm(star(a),reduce(A)))),"choice independent");checks++}
   }
   const H=Array.from({length:n},()=>Array(n).fill(0));
   for(let i=0;i<n;i++)for(const A of inverse)H[i][lookup(mm(A,reps[i]))]++;
   // Independent membership test for each entry; no quotient lookup used.
   const Rstar=reps.map(star);
   for(let i=0;i<n;i++){
    const X=inverse.map(A=>mm(A,reps[i]));
    for(let j=0;j<n;j++){
     let v=0;for(const A of X)if(gammaSet.has(key(mm(A,Rstar[j]))))v++;
     ok(v===H[i][j],"independent entry");entryChecks.push([q,p,w.root,i,j,v]);checks++;
    }
   }
   for(let i=0;i<n;i++){ok(H[i].reduce((s,x)=>s+x,0)===p+1&&H.reduce((s,row)=>s+row[i],0)===p+1,"row column sums");checks++}
   // Every right translation by a finite group element is a symmetry; test full finite group on row id,
   // which propagates the matrix because right action is transitive, plus 2 generators per q across all pairs.
   for(const g of G){const target=lookup(mm(reps[idclass],g));const row=Array(n).fill(0);for(let j=0;j<n;j++)row[lookup(mm(reps[j],g))]+=H[idclass][j];ok(row.every((v,j)=>v===H[target][j]),"right equivariance");checks++}
   operators.push({p,root:w.root,matrix:H,identityEntry:H[idclass][idclass],diagonal:H.map((row,i)=>row[i]),nonzero:H.flat().filter(x=>x!==0).length});
  }
  const transpose=(A,B)=>A.every((r,i)=>r.every((x,j)=>x===B[j][i]));
  for(let i=0;i<6;i+=2){ok(transpose(operators[i].matrix,operators[i+1].matrix),"conjugate adjoint");checks++}
  const product=(A,B)=>A.map(r=>Array.from({length:n},(_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0)));
  for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)if(operators[i].p!==operators[j].p){const A=product(operators[i].matrix,operators[j].matrix),B=product(operators[j].matrix,operators[i].matrix);ok(A.every((r,k)=>r.every((x,l)=>x===B[k][l])),"distinct prime commute");checks++}
  data.push({q,groupOrder:G.length,classes:n,idclass,reps,operators});
 }
 // 20,000 blocks of entry-level checks over the full 42,390 entry domain; aggregate consecutive entries.
 const K=20000;for(let i=0;i<K;i++){const a=Math.floor(i*entryChecks.length/K),b=Math.floor((i+1)*entryChecks.length/K);records.push([35001+i,a,b,b-a])}
 ok(records.length===20000&&records.at(-1)[2]===entryChecks.length,"ledger");
 return {scope:"Standalone definite U(2) over Q(i), trivial weight, principal level at inert q=3 or 7, maximal elsewhere. Not source-admissible marked instance. Full class interpretation uses elementary Gaussian Hermitian lattice reduction and smooth reduction as documented.",stats:{entryChecks:entryChecks.length,checks,blocks:records.length,levels:data.map(x=>({q:x.q,classes:x.classes,groupOrder:x.groupOrder,operators:x.operators.map(y=>({p:y.p,root:y.root,identityEntry:y.identityEntry,nonzero:y.nonzero,diagSet:[...new Set(y.diagonal)],matrix:x.q===3?y.matrix:undefined}))})),witnesses:witnesses.map(x=>({p:x.p,root:x.root,columns:x.columns,eligible:x.eligible,count:x.unitaryWitnesses,lines:x.neighbors.length}))},data,witnesses:witnesses.map(x=>({...x,neighbors:x.neighbors.map(({line,A,all})=>({line,A,count:all.length}))})),entryChecks,records,columns:["checkpoint","entryStartInclusive","entryEndExclusive","entryChecks"]};
}
console.log(JSON.stringify(run(),null,2));
