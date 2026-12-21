"use strict";
const gate=(x)=>{if(x.complete!==true||x.controls<2)return "INSUFFICIENT_DATA";if(x.knownRfi||x.offTarget)return "INTERFERENCE";if(x.siteCount<2)return "UNVERIFIED";return "CANDIDATE_REVIEW";};
const receive=(r)=>{
 if(r.source!=="synthetic")return {state:"SOURCE_NOT_ENABLED",transmit:false,execute:false,meaning:"UNKNOWN"};
 if(!Array.isArray(r.samples)||r.samples.length>1024||!r.samples.every(x=>x===0||x===1))
 return {state:"REJECT_FORMAT",transmit:false,execute:false,meaning:"UNKNOWN"};
 let periods=[];for(let p=1;2*p<=r.samples.length;p++)if(r.samples.length%p===0&&r.samples.every((x,i)=>x===r.samples[i%p])){periods=[p];break;}
 return {state:gate(r),features:{length:r.samples.length,ones:r.samples.reduce((a,b)=>a+b,0),repeatPeriod:periods[0]??null},meaning:"UNKNOWN",transmit:false,execute:false};
};
module.exports={receive};
if(require.main===module){
const result=receive({source:"synthetic",samples:[1,0,1,0],complete:true,controls:2,siteCount:2});
if(result.transmit||result.execute||result.meaning!=="UNKNOWN"||result.features.repeatPeriod!==2)throw Error("receive-only contract");
console.log(JSON.stringify(result,null,2));}
