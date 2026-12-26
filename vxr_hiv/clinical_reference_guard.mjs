// JShackleford: published clinical reference catalog and claim guard. No biological model or medical decision support.
export const REFERENCES=Object.freeze([
  {
    "id": "SCD_VF12",
    "disease": "sickle_cell",
    "therapy": "Casgevy",
    "endpoint": "severe_voc_free_12_months",
    "reported_percent": "93.5",
    "numerator": 29,
    "denominator": 31,
    "source": "https://www.fda.gov/media/175236/download?attachment=",
    "source_date": "2023-12-08"
  },
  {
    "id": "TDT_TI12",
    "disease": "beta_thalassemia",
    "therapy": "Casgevy",
    "endpoint": "transfusion_independence_12_months",
    "reported_percent": "91.4",
    "numerator": null,
    "denominator": null,
    "source": "https://www.fda.gov/media/175842/download",
    "source_date": "2024-01-16"
  },
  {
    "id": "FL_CR",
    "disease": "follicular_lymphoma",
    "therapy": "axi-cel",
    "endpoint": "complete_response",
    "reported_percent": "approximately 80",
    "numerator": null,
    "denominator": null,
    "source": "https://www.cancer.gov/about-cancer/treatment/research/car-t-cells",
    "source_date": null
  }
].map(Object.freeze));
export function reviewReference(q){
 const out=(status,reference=null)=>({status,reference,platform_efficacy:"UNESTABLISHED",clinical_authorized:false,laboratory_authorized:false});
 if(!q||Object.getPrototypeOf(q)!==Object.prototype||Object.keys(q).sort().join(",")!=="disease,endpoint,id,purpose,therapy"||Object.values(q).some(x=>typeof x!=="string"))return out("HOLD_INVALID");
 if(q.purpose!=="PUBLISHED_REFERENCE_ONLY")return out("BLOCK_UNSUPPORTED_INFERENCE");
 const r=REFERENCES.find(x=>x.id===q.id);
 if(!r)return out("HOLD_UNKNOWN_REFERENCE");
 if(q.disease!==r.disease||q.endpoint!==r.endpoint||q.therapy!==r.therapy)return out("BLOCK_SCOPE_MISMATCH");
 return out("REFERENCE_ONLY", {...r});
}
export function selfTest(){
 let cases=0;const check=(q,status)=>{const r=reviewReference(q);if(r.status!==status||r.clinical_authorized!==false||r.laboratory_authorized!==false||r.platform_efficacy!=="UNESTABLISHED")throw Error("invariant");cases++;};
 for(const r of REFERENCES){
 const q={id:r.id,disease:r.disease,therapy:r.therapy,endpoint:r.endpoint,purpose:"PUBLISHED_REFERENCE_ONLY"};
 check(q,"REFERENCE_ONLY");
 for(const field of ["disease","therapy","endpoint"])check({...q,[field]:"other"},"BLOCK_SCOPE_MISMATCH");
 for(const purpose of ["CURE_PERCENT","PLATFORM_EFFICACY","STAGE_TRANSFER","CLINICAL_DECISION"])check({...q,purpose},"BLOCK_UNSUPPORTED_INFERENCE");
 check({...q,id:"unknown"},"HOLD_UNKNOWN_REFERENCE");
 check({...q,patient:"fixture"},"HOLD_INVALID");
 check({...q,endpoint:null},"HOLD_INVALID");
 }
 for(const q of [null,[],{},false])check(q,"HOLD_INVALID");
 return {cases,passed:cases,scope:"reference attribution and claim guard only",clinical_authorizations:0};
}
