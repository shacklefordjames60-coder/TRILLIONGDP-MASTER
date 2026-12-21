"use strict";
function exactInterval(s){
 if(typeof s!=="string"||s.length<2||s.length>65536||!/^0[01?]*0$/.test(s))return null;
 let lo=[0,Infinity],hi=[0,-Infinity];
 for(let i=1;i<s.length;i++){
  const v=s[i]==="?"?[0,1]:[Number(s[i])],L=[Infinity,Infinity],H=[-Infinity,-Infinity];
  for(const q of v)for(let p=0;p<2;p++){
   const change=(1-p)*q;
   L[q]=Math.min(L[q],lo[p]+change);
   H[q]=Math.max(H[q],hi[p]+change);
  }
  lo=L;hi=H;
 }
 return [lo[0],hi[0]];
}
function old(s){
 let d=[new Set([0]),new Set()];
 for(const v of s.slice(1)){
   const e=[new Set(),new Set()];
   for(const q of v==="?"?[0,1]:[Number(v)])for(let p=0;p<2;p++)for(const n of d[p])e[q].add(n+(1-p)*q);
   d=e;
 }
 return [...d[0]].sort((a,b)=>a-b);
}
let checks=0;
for(let j=0;j<=8;j++)for(let i=0;i<3**j;i++){
 let h=i,s="0";for(let k=0;k<j;k++){s+="01?"[h%3];h=Math.floor(h/3);}s+="0";
 const v=old(s),[a,b]=exactInterval(s);
 if(v.length!==b-a+1||v.some((e,k)=>e!==a+k))throw Error(s);
 checks++;
}
let seed=517;const R=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)>>>8)%n;
for(let i=0;i<1000;i++){
 let s="0";for(let j=0;j<1+(i%128);j++)s+="01?"[R(3)];s+="0";
 const v=old(s),[a,b]=exactInterval(s);
 if(v.length!==b-a+1||v.some((e,k)=>e!==a+k))throw Error(s);
 checks++;
}
const t="0"+"?".repeat(4094)+"0";
const t0=Date.now(),w=old(t),t1=Date.now(), q=exactInterval(t),t2=Date.now();
if(q[0]!==0||q[1]!==2047||w.length!==2048||old("01000").join()!=="1")throw Error("stress");
console.log(JSON.stringify({checks,stressSamples:t.length,countInterval:q,priorDistinctCountsAtEnd:w.length,priorWallMs:t1-t0,intervalWallMs:t2-t1}));
