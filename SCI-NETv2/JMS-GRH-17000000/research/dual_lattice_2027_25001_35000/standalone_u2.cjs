'use strict';
// Separate standalone arithmetic replay; not marked master instance.
function run(){
 const ok=(b,m)=>{if(!b)throw Error(m)},mod=(x,p)=>((x%p)+p)%p;
 const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],add=([a,b],[c,d])=>[a+c,b+d],neg=([a,b])=>[-a,-b],bar=([a,b])=>[a,-b],norm=([a,b])=>a*a+b*b;
 const output=[];
 for(const [p,r0] of [[5,3],[13,5],[17,4]]){
  let root=r0;for(let q=p;q<p**4;q*=p){let r=Array.from({length:p},(_,j)=>root+j*q).filter(x=>mod(x*x+1,q*p)===0);ok(r.length===1,"Hensel");root=r[0]}
  const ev=(z,q)=>mod(z[0]+root*z[1],q),g=[];
  for(let a=-p;a<=p;a++)for(let b=-p;b<=p;b++)if(a*a+b*b<=p*p)g.push([a,b]);
  const by=new Map();for(const z of g){let s=norm(z);if(!by.has(s))by.set(s,[]);by.get(s).push(z)}
  let cols=[];for(const a of g)for(const c of by.get(p*p-norm(a))??[])cols.push([a,c]);
  const level=(z,a)=>mod(z[0]-a,3)===0&&mod(z[1],3)===0;
  const first=cols.filter(([a,c])=>level(a,p)&&level(c,0)&&ev(a,p)===0&&ev(c,p)===0);
  const second=cols.filter(([b,d])=>level(b,0)&&level(d,p)&&ev(b,p)===0&&ev(d,p)===0);
  const line=(a,b,c,d)=>{
   const v=[a,b,c,d],det=add(mul(a,d),neg(mul(b,c))),nd=ev(det,p**4);
   if(nd===0||nd%p**3!==0)return null;
   const [A,B,C,D]=v.map(z=>ev(z,p*p)/p);
   ok([A,B,C,D].every(Number.isInteger)&&mod(A*D-B*C,p)===0&&(A||B||C||D),"rank one");
   const [x,y]=(A||C)?[A,C]:[B,D];if(x===0)return "inf";
   let u=1;while(mod(u*x,p)!==1)u++;
   return String(mod(y*u,p));
  };
  const collect=(left,right,filter)=>{let out=[],unitary=0,congruent=0,integral=0;for(const [a,c] of left)for(const [b,d] of right){
   if(add(mul(bar(a),b),mul(bar(c),d)).some(Boolean))continue;unitary++;
   if(filter&&(!level(a,p)||!level(c,0)||!level(b,0)||!level(d,p)))continue;congruent++;
   if(filter&&[a,b,c,d].some(z=>ev(z,p)!==0))continue;integral++;
   const l=line(a,b,c,d);if(l!==null)out.push({line:l,A:[a,b,c,d]});
  }return {out,unitary,congruent,integral}};
  const base=collect(cols,cols,true),fast=collect(first,second,false);
  const key=x=>x.map(v=>JSON.stringify(v)).sort().join("|");ok(key(base.out)===key(fast.out),"same exact witnesses");
  const lines=[...new Set(base.out.map(x=>x.line))].sort();if(p===5)ok(base.unitary===1440&&base.congruent===13&&base.integral===4&&lines.length===2,"prior replay");
  output.push({p,root,columns:cols.length,baselinePairs:cols.length**2,filteredPairs:first.length*second.length,unitary:base.unitary,congruent:base.congruent,integral:base.integral,witnesses:base.out,identityEntry:lines.length,lines});
 }
 return {scope:"Standalone definite U(2) over Q(i), trivial weight, principal level mod 3; unnormalized spherical indicator, local K volume 1. Not the marked master instance.",output}
}
console.log(JSON.stringify(run(),null,2));
