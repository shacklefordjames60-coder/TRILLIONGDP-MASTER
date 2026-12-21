"use strict";
/*
Nearby Worlds: known human carrier positive control on a THIRD-PARTY
processed and clipped excerpt of real Green Bank Telescope observations.
It is not the raw HDF5 or BLC1, does not contain off-source controls, and
cannot establish precise drift, a calibrated false-positive rate or origin.
Data credit: Breakthrough Listen / UC Berkeley SETI.
Processed excerpt: Biswajit1999/technosignature-doppler-search, pinned version:
https://github.com/Biswajit1999/technosignature-doppler-search/blob/b4885123f4323039b16352e5fd5677531a56b02d/public/data/voyager1-waterfall.json
Git blob: aad31561012bc2866867d4db6ecf7163bf26fa0b
Published reference: https://github.com/UCBerkeleySETI/turbo_seti#sample-dat-file-output
Use: node voyager-processed-positive-control.cjs /path/to/voyager1-waterfall.json
No download or transmission. Only numerical arrays from the excerpt are scored;
the driftSearch field is not read. Reference frequency is used to center the
targeted scan, so this is not a blind detection.
*/
function replay(d){
 const x=d.waterfallRobustZ,t=d.timesSeconds,f=d.frequenciesMHz;
 if(x.length!==16||x.some(row=>row.length!==1024)||f.length!==1024||t.length!==16)throw Error("unexpected shape");
 if(x.some(row=>row.some(u=>!Number.isFinite(u))))throw Error("non-finite");
 const refMHz=8419.297028, published=-0.373093,df=(f[1]-f[0])*1e6;
 const center=(refMHz-f[0])*1e6/df;
 const rows=Array.from({length:16},(_,i)=>i);
 function score(rs,j,s){
  let n=0;
  for(const r of rs){const p=j+s*t[r]/df,k=Math.floor(p);if(k<0||k+1>=f.length)return -Infinity;n+=x[r][k]+(p-k)*(x[r][k+1]-x[r][k]);}
  return n/rs.length;
 }
 function fit(rs,center,half){
  let best={v:-Infinity};
  for(let i=Math.ceil(center-half);i<=Math.floor(center+half);i++)
   for(let q=-100;q<=100;q++){const rate=q/100,v=score(rs,i,rate);if(v>best.v)best={i,rate,v,mhz:f[i]};}
  return best;
 }
 const train=rows.slice(0,8),hold=rows.slice(8);
 const training=fit(train,center,14),lateIndependent=fit(hold,center,14),full=fit(rows,center,14);
 const heldOut=score(hold,training.i,training.rate);
 const sameScanShiftControls=[];
 for(let k=-300;k<=300;k++)if(Math.abs(k)>=35)sameScanShiftControls.push(score(hold,training.i+k,training.rate));
 const above=sameScanShiftControls.filter(z=>z>=heldOut).length;
 const clipCount=x.reduce((a,r)=>a+r.filter(v=>v>=20).length,0);
 const pairedAtRef=score(hold,center,published);
 return {shape:[x.length,f.length],df,training,lateIndependent,full,heldOut,sameScanShiftControls:sameScanShiftControls.length,above,published,refMHz,clipCount,pairedAtRef,observedFrequencyErrorHz:(full.mhz-refMHz)*1e6, driftDifference:full.rate-published};
}
module.exports={replay};
if(require.main===module){
 const fs=require("node:fs");
 if(process.argv.length!==3)throw Error("Supply the pinned JSON file locally.");
 const p=process.argv[2];
 if(fs.statSync(p).size>1000000)throw Error("Unexpectedly large input.");
 const y=replay(JSON.parse(fs.readFileSync(p,"utf8")));
 if(Math.abs(y.observedFrequencyErrorHz)>3||y.heldOut<16||y.clipCount===0)throw Error("Expected processed fixture did not match.");
 console.log(JSON.stringify(y,null,2));
}
