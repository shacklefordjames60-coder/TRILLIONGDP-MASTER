// JS-PHSE-091–100 / v1.1.0 — JShackleford / Trillion GDP Consulting.
// SIMULATED_NOT_EXPERIMENTAL. 091 independent algorithm (Sturm bisection vs Jacobi), same team/runtime, floating point.
// 092 hash-linked evidence metadata, NOT signed/authenticated or protected against truncation without an external head.
// 093 residual test with supplied tolerance, synthetic only. 094 local finite differences, not global robustness.
// 096 prototype evidence checklist; 099/100 fail-closed research gate. Literature and reproducibility docs separate.
function finite(...v){if(v.some(x=>!Number.isFinite(x)))throw Error("Nonfinite");}

function sturmSpectrum(n,J,g,q){
 finite(n,J,g,q);if(!Number.isInteger(n)||n<2||n>64||J<=0||g<0)throw Error("Invalid chain");
 const off=Array.from({length:n-1},(_,i)=>J+(i%2?-1:1)*g*q),scale=Math.max(J,...off.map(Math.abs));if(!Number.isFinite(scale)||scale<=0)throw Error("Invalid scale");
 const b=off.map(x=>x/scale);
 function count(x){let p=-x,m=0;const tiny=1e-280;if(Math.abs(p)<tiny)p=-tiny;if(p<0)m++;for(const t of b){p=-x-t*t/p;if(Math.abs(p)<tiny)p=-tiny;if(p<0)m++;}return m;}
 const radius=2*Math.max(...b.map(Math.abs))+1;
 return Array.from({length:n},(_,k)=>{let lo=-radius,hi=radius;for(let i=0;i<65;i++){const mid=(lo+hi)/2;if(count(mid)>k)hi=mid;else lo=mid;}return (lo+hi)/2*scale;});
}

function ledgerAppend(ledger,record,hash){
 if(!Array.isArray(ledger)||ledger.length>10000||!record||typeof hash!=="function")throw Error("Invalid ledger");
 const {id,kind,source,digest}=record;
 if(typeof id!=="string"||!/^[A-Za-z0-9._-]{1,80}$/.test(id)||ledger.some(r=>r.id===id)||!["SIMULATED","EXTERNAL_LITERATURE","EXPERIMENTAL_UNVERIFIED"].includes(kind)||typeof source!=="string"||!/^[ -~]{1,500}$/.test(source)||typeof digest!=="string"||!/^[a-f0-9]{64}$/.test(digest))throw Error("Invalid record");
 const previous=ledger.length?ledger.at(-1).entryHash:"0".repeat(64),body={id,kind,source,digest,previous};
 const entryHash=hash(Uint8Array.from([...JSON.stringify(body)].map(c=>c.charCodeAt(0))));
 return [...ledger,{...body,entryHash}];
}

function verifyLedger(ledger,hash){
 if(!Array.isArray(ledger)||ledger.length>10000)return false;
 try{let copy=[];for(const r of ledger){copy=ledgerAppend(copy,r,hash);const expected=copy.at(-1);if(Object.keys(r).length!==Object.keys(expected).length||Object.keys(expected).some(k=>expected[k]!==r[k]))return false;}return true;}catch{return false;}
}

function falsification(prediction,observation,tolerance){
 finite(prediction,tolerance);if(tolerance<0)throw Error("Invalid tolerance");
 if(observation===null)return {status:"UNKNOWN_NO_OBSERVATION"};
 finite(observation);const residual=prediction-observation;
 return {status:Math.abs(residual)>tolerance?"INCONSISTENT_WITH_TEST":"NOT_FALSIFIED_BY_TEST",residual,tolerance};
}

function sensitivity(fn,x,steps){
 finite(x);if(typeof fn!=="function"||!Array.isArray(steps)||steps.length<2||steps.length>100||steps.some(h=>!Number.isFinite(h)||h<=0))throw Error("Invalid sensitivity");
 const derivatives=steps.map(h=>(fn(x+h)-fn(x-h))/(2*h));derivatives.forEach(v=>finite(v));return {status:"FINITE_DIFFERENCE_SAMPLES",derivatives,spread:Math.max(...derivatives)-Math.min(...derivatives)};
}

function prototypeEvaluation(metrics){
 const requirements=["measuredOpticalConstants","measuredSwitching","measuredRetention","thermalSafety","cycleEndurance","independentLab"];
 if(!metrics||typeof metrics!=="object")throw Error("Invalid evidence");
 return {status:"HOLD_REQUIRES_AUTHENTICATED_REVIEW",missing:requirements.filter(k=>typeof metrics[k]!=="string"||!/^[a-f0-9]{64}$/.test(metrics[k])),deviceReady:false};
}

function releaseGate(numerical,ledgerOK){
 return {status:numerical===true&&ledgerOK===true?"NUMERICAL_RESEARCH_ONLY":"HOLD",experimentalCertified:false,noveltyEstablished:false,productionReady:false};
}

function selfTest(api){
 const checks=[];function c(n,v,l=1e-10){if(!Number.isFinite(v)||Math.abs(v)>l)throw Error(n+": "+v);checks.push({name:n,value:v,limit:l});}
 let max=0,cases=0;
 for(const n of [2,4,8,16])for(const g of [0,.02,.04])for(const q of [-.5,0,.5]){
  const a=sturmSpectrum(n,.12,g,q),b=api.model({n,J:.12,g,q}).values;
  for(let i=0;i<n;i++){const error=Math.abs(a[i]-b[i]);max=Math.max(max,error);c("Sturm-Jacobi "+n+":"+g+":"+q+":"+i,error,1e-10);cases++;}
 }
 const uniform=sturmSpectrum(8,.12,0,0);for(let k=1;k<=8;k++)c("uniform analytic "+k,uniform[k-1]+.24*Math.cos(k*Math.PI/9));
 const disconnected=sturmSpectrum(4,.12,.12,-1);c("disconnected trace",disconnected.reduce((a,b)=>a+b,0));c("disconnected negative",disconnected[0]+.24);c("disconnected zero 1",disconnected[1]);c("disconnected zero 2",disconnected[2]);c("disconnected positive",disconnected[3]-.24);
 const bytes=Uint8Array.from([97,98,99]),digest=api.sha256(bytes),record={id:"SIM-001",kind:"SIMULATED",source:"synthetic fixture",digest},l=ledgerAppend([],record,api.sha256),l2=ledgerAppend(l,{...record,id:"SIM-002"},api.sha256);
 c("ledger valid",verifyLedger(l2,api.sha256)?0:1,0);c("ledger tamper",verifyLedger([{...l2[0],source:"changed"},l2[1]],api.sha256)?1:0,0);c("ledger reorder",verifyLedger(l2.slice().reverse(),api.sha256)?1:0,0);
 c("no data unknown",falsification(30,null,5).status==="UNKNOWN_NO_OBSERVATION"?0:1,0);c("synthetic mismatch",falsification(30,50,5).status==="INCONSISTENT_WITH_TEST"?0:1,0);c("synthetic within tolerance",falsification(30,32,5).status==="NOT_FALSIFIED_BY_TEST"?0:1,0);
 const s=sensitivity(x=>x*x,2,[.1,.01,.001]);c("analytic derivative",Math.max(...s.derivatives.map(d=>Math.abs(d-4))),1e-10);
 const fs=sensitivity(d=>api.film(550,[{n:1.7,k:.005,d}],1,1.5).T,200,[1,.1,.01]);c("film sensitivity stable",fs.spread,1e-5);
 c("missing lab",prototypeEvaluation({}).missing.length-6,0);c("digest not readiness",prototypeEvaluation(Object.fromEntries(["measuredOpticalConstants","measuredSwitching","measuredRetention","thermalSafety","cycleEndurance","independentLab"].map(k=>[k,digest]))).deviceReady?1:0,0);
 c("numerical pass remains research",releaseGate(true,true).status==="NUMERICAL_RESEARCH_ONLY"?0:1,0);c("failed gate",releaseGate(false,true).status==="HOLD"?0:1,0);c("production false",releaseGate(true,true).productionReady?1:0,0);
 let bad=false;try{ledgerAppend(l,record,api.sha256)}catch{bad=true}c("duplicate id rejected",bad?0:1,0);
 return {status:"PASS",checks,cases,maxEigenvalueDifference_eV:max,filmSensitivity:fs,gate:releaseGate(true,true)};
}
export {sturmSpectrum,ledgerAppend,verifyLedger,falsification,sensitivity,prototypeEvaluation,releaseGate,selfTest};
