'use strict';
// JShackleford attribution; exact finite group valuation certificate.
function run(){
 const qs=[2,3,4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,43,47,49,53,64],ells=[2,3,5,7,11,13,17,19,23,29,31,37];
 const counts={defining:0,oddNondefining:0,twoNondefining:0,oddOrderOne:0,oddOrderGreaterOne:0,zeroValuation:0};
 let checks=0,maxVal=0,maxQ=null,maxRank=0,totalFactors=0,totalFloorTerms=0,modularSupport=0;
 const ok=(b,m)=>{if(!b)throw Error(m);checks++};
 const vp=(x,p)=>{let e=0;while(x&&x%p===0n){x/=p;e++}return e};
 const factVal=(a,p)=>{let s=0,t=0;while(a>=p){a=Math.floor(a/p);s+=a;t++}return [s,t]};
 const primePower=q=>{for(let p=2;p<=q;p++){if(q%p)continue;let x=q,k=0;while(x%p===0){x/=p;k++}return x===1?[p,k]:null}return null};
 const records=[],cases=[];
 for(const q of qs)for(const ell of ells){
  const Q=BigInt(q),L=BigInt(ell),def= q%ell===0;let h=0,c=0,b=0;
  ok(primePower(q)!==null,"prime power");
  if(def){c=vp(Q,L)}else if(ell===2){c=vp(Q-1n,L);b=vp(Q+1n,L)}else{h=1;let x=q%ell;while(x!==1){x=x*q%ell;h++}c=vp(Q**BigInt(h)-1n,L);ok((ell-1)%h===0&&c>=1,"order");}
  let power=1n,oracle=0,prev=0,localMax=0;const start=records.length;
  for(let n=1;n<=500;n++){
   power*=Q;const term=vp(power-1n,L);oracle+=term;
   const direct=oracle+vp(Q,L)*n*(n-1)/2;
   let result,terms=0;
   if(def){result=c*n*(n-1)/2;counts.defining++}
   else if(ell===2){let a=Math.floor(n/2);const [f,t]=factVal(a,ell);result=n*c+a*b+f;terms=t;counts.twoNondefining++}
   else{let a=Math.floor(n/h);const [f,t]=factVal(a,ell);result=a*c+f;terms=t;counts.oddNondefining++;if(h===1)counts.oddOrderOne++;else counts.oddOrderGreaterOne++}
   ok(result===direct,"direct product factor valuation");
   ok(result-prev===term+vp(Q,L)*(n-1),"incremental valuation");
   // Independent finite modular residue for each factor's exact valuation; no huge group order formed.
   if(term===0){ok(power%L!==1n,"unit residue")}
   else{const m=L**BigInt(term);ok((power-1n)%m===0n&&(power-1n)%(m*L)!==0n,"exact local factor");}
   modularSupport++;
   prev=result;localMax=Math.max(localMax,result);if(result===0)counts.zeroValuation++;
   if(result>maxVal){maxVal=result;maxQ={q,ell,n};maxRank=n}
   totalFactors+=n;totalFloorTerms+=terms;
   records.push(result);
  }
  cases.push({q,ell,firstCheckpoint:100001+start,lastCheckpoint:100000+records.length,defining:def,order:h||null,c,b,maxVal:localMax});
 }
 ok(records.length===150000,"checkpoint range");
 // Compact exact records: one result per checkpoint, reconstruct q,ell,n from case index and offset.
 return {scope:"Exact GL_n(F_q) valuation regressions; not a master instance or proof.",stats:{blocks:records.length,checks,counts,maxVal,maxQ,maxRank,totalFactors,totalFloorTerms,modularSupport},cases,records,recordEncoding:"cases in q-major, ell-minor order, each has 500 ranks n=1..500; records[i] is valuation at checkpoint 100001+i"};
}
console.log(JSON.stringify(run(),null,2));
