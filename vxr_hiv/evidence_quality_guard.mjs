// JShackleford v0.5: aggregate reference metadata audit only. No source authentication, biological model, or clinical advice.
export function auditReference(r) {
 const result=(status,issues)=>({status,issues,source_authenticated:false,platform_efficacy:"UNESTABLISHED",clinical_authorized:false,laboratory_authorized:false});
 const fields="denominator,disease,endpoint,id,numerator,reported_percent,source,source_date,therapy";
 if(!r||Object.getPrototypeOf(r)!==Object.prototype||Object.keys(r).sort().join(",")!==fields)return result("HOLD_INVALID",["SCHEMA"]);
 if(["id","disease","endpoint","therapy","reported_percent","source"].some(k=>typeof r[k]!=="string"||!r[k].trim()||r[k].length>512))return result("HOLD_INVALID",["FIELD_TYPE"]);
 const issues=[];
 if(!/^https:\/\/(?:www\.)?(?:fda\.gov|cancer\.gov)\/[^ \s]+$/.test(r.source))issues.push("SOURCE_LOCATOR_UNRECOGNIZED");
 if(r.source_date===null)issues.push("SOURCE_DATE_MISSING");
 else if(typeof r.source_date!=="string"||!/^\d{4}-\d{2}-\d{2}$/.test(r.source_date)||!Number.isFinite(Date.parse(r.source_date))||new Date(r.source_date).toISOString().slice(0,10)!==r.source_date)issues.push("SOURCE_DATE_INVALID");
 const m=/^(0|[1-9]\d{0,2})(?:\.(\d{1,4}))?$/.exec(r.reported_percent);
 const approx=/^approximately (0|[1-9]\d{0,2})(?:\.(\d{1,4}))?$/.exec(r.reported_percent);
 if(!m&&!approx)return result("BLOCK_INCONSISTENT",["PERCENT_FORMAT",...issues]);
 const match=m||approx, scale=10n**BigInt((match[2]||"").length), p=BigInt(match[1])*scale+BigInt(match[2]||"0");
 if(p>100n*scale)return result("BLOCK_INCONSISTENT",["PERCENT_RANGE",...issues]);
 if(approx)issues.push("APPROXIMATE_PERCENT");
 if(r.numerator===null&&r.denominator===null)issues.push("COUNTS_MISSING");
 else if(!Number.isSafeInteger(r.numerator)||!Number.isSafeInteger(r.denominator)||r.numerator<0||r.denominator<=0||r.numerator>r.denominator)return result("BLOCK_INCONSISTENT",["COUNTS_INVALID",...issues]);
 else if(m){
  const n=BigInt(r.numerator),d=BigInt(r.denominator);
  const rounded=(200n*n*scale+d)/(2n*d);
  if(rounded!==p)return result("BLOCK_INCONSISTENT",["PERCENT_COUNT_MISMATCH",...issues]);
 }
 return result(issues.length?"HOLD_METADATA_GAPS":"METADATA_CONSISTENT_EXTERNAL_REVIEW_REQUIRED",issues);
}
export function claimBoundary(q) {
 const out=status=>({status,platform_efficacy:"UNESTABLISHED",clinical_authorized:false,laboratory_authorized:false});
 if(!q||Object.getPrototypeOf(q)!==Object.prototype||Object.keys(q).sort().join(",")!=="purpose,stage"||typeof q.purpose!=="string"||(q.stage!==null&&typeof q.stage!=="string"))return out("HOLD_INVALID");
 if(q.purpose!=="REFERENCE_METADATA_AUDIT"||q.stage!==null)return out("BLOCK_UNSUPPORTED_INFERENCE");
 return out("METADATA_AUDIT_ONLY");
}
export function selfTest(){
 const fixture={id:"SYNTHETIC",disease:"fixture",therapy:"fixture",endpoint:"fixture",reported_percent:"66.7",numerator:2,denominator:3,source:"https://www.fda.gov/fixture",source_date:"2024-02-29"};
 let n=0;
 const check=(r,s)=>{if(r.status!==s||r.clinical_authorized!==false||r.laboratory_authorized!==false||r.platform_efficacy!=="UNESTABLISHED")throw Error("invariant "+JSON.stringify(r));n++;};
 const good="METADATA_CONSISTENT_EXTERNAL_REVIEW_REQUIRED",hold="HOLD_METADATA_GAPS",bad="BLOCK_INCONSISTENT";
 check(auditReference(fixture),good);
 for(const r of [{...fixture,numerator:0,reported_percent:"0"},{...fixture,numerator:3,reported_percent:"100"},{...fixture,numerator:1,denominator:8,reported_percent:"13"}])check(auditReference(r),good);
 for(const r of [{...fixture,reported_percent:"66.6"},{...fixture,reported_percent:"101"},{...fixture,reported_percent:"-1"},{...fixture,reported_percent:"NaN"},{...fixture,numerator:4},{...fixture,denominator:0},{...fixture,numerator:null},{...fixture,numerator:1.5},{...fixture,numerator:true},{...fixture,denominator:Number.MAX_SAFE_INTEGER+1}])check(auditReference(r),bad);
 for(const r of [{...fixture,numerator:null,denominator:null},{...fixture,reported_percent:"approximately 67"},{...fixture,source_date:null},{...fixture,source_date:"2023-02-29"},{...fixture,source:"https://example.org/fixture"}])check(auditReference(r),hold);
 for(const r of [null,[],{},false,{...fixture,patient:"synthetic"},{...fixture,source:5}])check(auditReference(r),"HOLD_INVALID");
 check(claimBoundary({purpose:"REFERENCE_METADATA_AUDIT",stage:null}),"METADATA_AUDIT_ONLY");
 for(const stage of ["I","II","III","IV","unknown"])check(claimBoundary({purpose:"REFERENCE_METADATA_AUDIT",stage}),"BLOCK_UNSUPPORTED_INFERENCE");
 for(const purpose of ["CURE_PERCENT","PLATFORM_EFFICACY","STAGE_TRANSFER","CLINICAL_DECISION"])check(claimBoundary({purpose,stage:null}),"BLOCK_UNSUPPORTED_INFERENCE");
 for(const q of [null,{},[],{purpose:"REFERENCE_METADATA_AUDIT",stage:1}])check(claimBoundary(q),"HOLD_INVALID");
 return {passed:n,cases:n,classification:"SYNTHETIC_SOFTWARE_TEST",clinical_authorizations:0};
}
