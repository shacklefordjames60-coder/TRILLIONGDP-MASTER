// Stage I colon cancer evidence integration. Research metadata only.
// No patient information, biological execution, or clinical authorization.
// Checks consistency, not the authenticity or independence of source evidence.
// Run: node stage1_master_sync.mjs
import {records,classify,selfTest} from "./stage1_colon_evidence.mjs";
import {data,validSeries,allSuccessBracket,test,amphibianEnzyme} from "./stage1_evidence_math.mjs";
function synchronize(records,rows,classify,validSeries,allSuccessBracket){
 if(!Array.isArray(records)||!validSeries(rows))return {status:"HOLD",reason:"invalid input",clinicalAuthorization:false};
 const unique=new Map();
 for(const item of records){
  if(!item||typeof item.id!=="string"||!item.id.trim()||!["REFERENCE_ONLY","CONTEXT_ONLY","PRECLINICAL_ONLY"].includes(classify(item)))return {status:"HOLD",reason:"unqualified record",clinicalAuthorization:false};
  const keys=["id","species","stage","site","endpoint","years","value","ci","cohort","n","source"];
  const fingerprint=JSON.stringify(keys.map(k=>item[k]??null));
  if(unique.has(item.id)&&unique.get(item.id).fingerprint!==fingerprint)return {status:"HOLD",reason:"conflicting record",clinicalAuthorization:false};
  unique.set(item.id,{item,fingerprint});
 }
 const required=["nci-stage1","denmark-stage1","acs-localized","jaist-mouse"];
 if(required.some(id=>!unique.has(id)))return {status:"HOLD",reason:"missing benchmark",clinicalAuthorization:false};
 const surgery=unique.get("nci-stage1").item, d=unique.get("denmark-stage1").item, m=unique.get("jaist-mouse").item, survival=unique.get("acs-localized").item;
 const last=rows[2];
 if(surgery.endpoint!=="standard_of_care"||surgery.value!=="surgery"||classify(surgery)!=="REFERENCE_ONLY"||classify(d)!=="REFERENCE_ONLY"||d.endpoint!=="recurrence_cumulative_incidence"||d.cohort!=="2014-2019"||d.value!==last.estimate/1000||d.ci[0]!==last.lo/1000||d.ci[1]!==last.hi/1000||classify(survival)!=="CONTEXT_ONLY"||classify(m)!=="PRECLINICAL_ONLY"||m.n!==5||m.value!==1||!allSuccessBracket(m.n,478176,478177,1000000))return {status:"HOLD",reason:"benchmark mismatch",clinicalAuthorization:false};
 return {status:"REFERENCE_SYNCED",count:unique.size,clinicalAuthorization:false};
}
function integrationTests(records,data,classify,validSeries,allSuccessBracket){
 let n=0;const check=ok=>{if(!ok)throw Error("integration check "+(n+1));n++};
 const run=(r,d=data)=>synchronize(r,d,classify,validSeries,allSuccessBracket);
 check(run(records).status==="REFERENCE_SYNCED");
 check(run([...records,...records]).count===records.length);
 for(const r of records){
 check(run(records.filter(x=>x.id!==r.id)).status==="HOLD");
 check(run([...records,{...r,source:"https://example.invalid"}]).status==="HOLD");
 check(run([...records,{...r,id:""}]).status==="HOLD");
 check(run([...records,{...r,id:"extra",endpoint:"cure"}]).status==="HOLD");
 }
 for(const value of [0,0.06,0.069,0.1])check(run(records.map(r=>r.id==="denmark-stage1"?{...r,value}:r)).status==="HOLD");
 for(const k of ["lo","estimate","hi"]){const rows=data.map(r=>({...r}));rows[2][k]++;check(run(records,rows).status==="HOLD")}
 for(const val of [0,0.5,0.99])check(run(records.map(r=>r.id==="jaist-mouse"?{...r,value:val}:r)).status==="HOLD");
 for(const n of [1,4,6,100])check(run(records.map(r=>r.id==="jaist-mouse"?{...r,n}:r)).status==="HOLD");
 for(const x of [null,{},[],[null]])check(run(x).status==="HOLD");
 check(run(records,[]).status==="HOLD");
 check(run(records).clinicalAuthorization===false);
 check(run([]).clinicalAuthorization===false);
 return n;
}
const integrationPassed=integrationTests(records,data,classify,validSeries,allSuccessBracket);
console.log(JSON.stringify({integrationPassed,totalPassed:selfTest()+test()+integrationPassed,referenceStatus:synchronize(records,data,classify,validSeries,allSuccessBracket),amphibianEnzyme,clinicalAuthorization:false},null,2));
export {synchronize,integrationTests};
