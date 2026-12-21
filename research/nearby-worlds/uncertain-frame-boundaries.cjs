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

// Every candidate cut shares a known/conditioned-low sample between frames.
// Retain joint per-cut intervals; do not merge across incompatible cuts.
function alternatives(trace, cuts){
 if(typeof trace!=="string"||trace.length<3||trace.length>4096||!/^0[01?]*0$/.test(trace)||
    !Array.isArray(cuts)||cuts.length>256||cuts.some(x=>!Number.isInteger(x)||x<=0||x>=trace.length-1))
   return {state:"INVALID",alternatives:[],meaning:"UNKNOWN"};
 const a=[];
 for(const k of [...new Set(cuts)].sort((x,y)=>x-y)){
   if(trace[k]==="1")continue;
   const left=exactInterval(trace.slice(0,k)+"0"),right=exactInterval("0"+trace.slice(k+1));
   a.push({cut:k,left,right,boundaryObserved:trace[k]==="0"});
 }
 return {state:a.length===0?"NO_FEASIBLE_BOUNDARY":a.length===1?"ONE_BOUNDARY_HYPOTHESIS":"MULTIPLE_BOUNDARIES",alternatives:a,meaning:"UNKNOWN",origin:"UNKNOWN",transmit:false,execute:false};
}
module.exports={alternatives};
if(require.main===module){
function brute(t,k){
 const out=new Set();
 function walk(i,p,l,r){
  if(i===t.length){out.add(l+":"+r);return;}
  const allowed=i===k?(t[i]==="1"?[]:[0]):t[i]==="?"?[0,1]:[Number(t[i])];
  for(const q of allowed){const x=!p&&q?1:0;walk(i+1,q,l+(i<=k?x:0),r+(i>k?x:0));}
 }
 walk(0,0,0,0);return out;
}
let frames=0,checked=0;
for(let n=1;n<=7;n++)for(let v=0;v<3**n;v++){
 let w=v,t="0";for(let j=0;j<n;j++){t+="01?"[w%3];w=Math.floor(w/3);}t+="0";
 const cuts=Array.from({length:n},(_,i)=>i+1), out=alternatives(t,cuts);frames++;
 for(const k of cuts){
   const r=out.alternatives.find(v=>v.cut===k),actual=brute(t,k);
   const expect=new Set();if(r)for(let l=r.left[0];l<=r.left[1];l++)for(let rr=r.right[0];rr<=r.right[1];rr++)expect.add(l+":"+rr);
   if(actual.size!==expect.size||[...actual].some(x=>!expect.has(x)))throw Error(t+" @"+k);
   checked++;
 }
}
const example=alternatives("010?1010010",[2,3,6,7,8]);
console.log(JSON.stringify({frames,boundaryChecks:checked,example},null,2));
}
