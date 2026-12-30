// JS-DCR stage I safety evidence completeness gate, research metadata only.
// No patient records, laboratory procedures, treatment selection or biological execution.
// Reported metadata is not authenticated evidence. All test fixtures are fabricated.
// Run: node stage1_safety_evidence.mjs
const domains=Object.freeze(["healthy_cell_safety","acute_toxicity","long_term_toxicity","independent_review","recurrence_followup","source_authentication"]);
function assess(entries){
 const result=(status,reason,missing=[])=>({status,reason,missing,clinicalAuthorization:false,biologicalExecution:false});
 if(!Array.isArray(entries)||entries.length>domains.length)return result("HOLD","invalid evidence collection");
 const seen=new Map();
 for(const row of entries){
  if(!row||typeof row!=="object"||!domains.includes(row.domain)||!["UNKNOWN","REPORTED","CONFLICT"].includes(row.state)||seen.has(row.domain))return result("HOLD","invalid or duplicated evidence");
  if(row.state!=="UNKNOWN"&&(typeof row.source!=="string"||!/^https:\/\/[^\s]+$/.test(row.source)))return result("HOLD","missing source");
  seen.set(row.domain,row.state);
 }
 const missing=domains.filter(k=>!seen.has(k)||seen.get(k)==="UNKNOWN");
 if([...seen.values()].includes("CONFLICT"))return result("HOLD","unresolved conflict",missing);
 if(missing.length)return result("HOLD","evidence gaps",missing);
 return result("REVIEW_ONLY","reported metadata requires independent authentication");
}
function tests(){
 let n=0;const check=v=>{if(!v)throw Error("check "+(n+1));n++};
 const states=["UNKNOWN","REPORTED","CONFLICT"];
 for(let i=0;i<3**domains.length;i++){
  let x=i;const rows=domains.map(domain=>{const state=states[x%3];x=Math.floor(x/3);return {domain,state,source:"https://example.invalid/synthetic"}});
  const out=assess(rows);
  check(out.status===(rows.every(r=>r.state==="REPORTED")?"REVIEW_ONLY":"HOLD")&&!out.clinicalAuthorization&&!out.biologicalExecution);
 }
 const full=domains.map(domain=>({domain,state:"REPORTED",source:"https://example.invalid/synthetic"}));
 for(const row of full){
  check(assess(full.filter(r=>r.domain!==row.domain)).status==="HOLD");
  check(assess([row,row]).status==="HOLD");
  check(assess([{...row,source:""}]).status==="HOLD");
  check(assess([{...row,state:"PROVEN"}]).status==="HOLD");
 }
 for(const x of [null,{},[null],[{domain:"invalid",state:"REPORTED"}],[]])check(assess(x).status==="HOLD");
 return n;
}
console.log(JSON.stringify({checksPassed:tests(),currentEvidenceStatus:assess([])},null,2));
export {domains,assess,tests};
