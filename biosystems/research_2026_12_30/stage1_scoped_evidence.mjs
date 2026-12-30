// Scope-separated evidence inventory, research metadata only.
// Reported means a source was identified, not that the domain is satisfied.
// No clinical authorization, biological execution, or treatment recommendations.
const records=[
  {
    "scope": "stage1_surgery_reference",
    "domain": "recurrence_followup",
    "state": "REPORTED",
    "source": "https://pubmed.ncbi.nlm.nih.gov/37971197/",
    "note": "Historical human surgical cohort; not evidence for experimental agents."
  },
  {
    "scope": "amphibian_microbiome_research",
    "domain": "acute_toxicity",
    "state": "REPORTED",
    "source": "https://pmc.ncbi.nlm.nih.gov/articles/PMC12710904/",
    "note": "Animal-only observations; human safety not established."
  },
  {
    "scope": "amphibian_enzyme_research",
    "domain": "independent_review",
    "state": "REPORTED",
    "source": "https://australianprescriber.tg.org.au/articles/medical-management-of-mesothelioma.html",
    "note": "Other cancer context; no demonstrated overall survival advantage in cited phase III trial."
  }
];
const scopes=["stage1_surgery_reference","amphibian_microbiome_research","amphibian_enzyme_research","stage1_crispr_research"];
const domains=["healthy_cell_safety","acute_toxicity","long_term_toxicity","independent_review","recurrence_followup","source_authentication"];
function scopedCoverage(input,scope){
 const hold=(reason)=>({status:"HOLD",reason,clinicalAuthorization:false});
 if(!scopes.includes(scope)||!Array.isArray(input)||input.length>1000)return hold("invalid input");
 const seen=new Set(), reported=[];
 for(const r of input){
  if(!r||!scopes.includes(r.scope)||!domains.includes(r.domain)||!["REPORTED","UNKNOWN","CONFLICT"].includes(r.state))return hold("invalid metadata");
  const key=r.scope+"|"+r.domain;
  if(seen.has(key))return hold("duplicate or conflicting metadata");
  seen.add(key);
  if(r.state==="REPORTED"&&(typeof r.source!=="string"||!/^https:\/\/[^\s]+$/.test(r.source)))return hold("missing reference");
  if(r.scope===scope&&r.state==="CONFLICT")return hold("unresolved conflict");
  if(r.scope===scope&&r.state==="REPORTED")reported.push(r.domain);
 }
 return {status:reported.length===domains.length?"REVIEW_ONLY":"HOLD",reported,missing:domains.filter(d=>!reported.includes(d)),clinicalAuthorization:false};
}
function checks(){
 let n=0;const check=x=>{if(!x)throw Error("failure "+(n+1));n++};
 for(const scope of scopes){
  const expected=records.filter(r=>r.scope===scope).length;
  const out=scopedCoverage(records,scope);
  check(out.reported.length===expected);check(out.missing.length===domains.length-expected);check(out.status==="HOLD"&&!out.clinicalAuthorization);
  for(const domain of domains){
   const foreign=scopes.find(s=>s!==scope);
   const fixture={scope:foreign,domain,state:"REPORTED",source:"https://example.invalid/"};
   const out2=scopedCoverage([fixture],scope);
   check(out2.reported.length===0&&out2.status==="HOLD");
   check(scopedCoverage([fixture,fixture],scope).status==="HOLD");
   check(scopedCoverage([{...fixture,scope,state:"CONFLICT"}],scope).status==="HOLD");
  }
  const full=domains.map(domain=>({scope,domain,state:"REPORTED",source:"https://example.invalid/"}));
  check(scopedCoverage(full,scope).status==="REVIEW_ONLY");
  check(!scopedCoverage(full,scope).clinicalAuthorization);
 }
 for(const v of [null,{},[null],[{scope:"bad",domain:"acute_toxicity",state:"REPORTED"}]])check(scopedCoverage(v,scopes[0]).status==="HOLD");
 return n;
}
console.log(JSON.stringify({checksPassed:checks(),coverage:scopes.map(scope=>({scope,...scopedCoverage(records,scope)}))},null,2));
export {records,scopes,domains,scopedCoverage,checks};
