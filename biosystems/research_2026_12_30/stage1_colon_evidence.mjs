// JS-DCR Stage I evidence synchronization, 2026-12-30.
// Metadata-only reference registry. Not a medical device, simulator, or treatment recommender.
// Source URLs support human review; the classifier does not authenticate claims.
// No patient data, laboratory methods, biological execution, or clinical authorization.
// Run: node stage1_colon_evidence.mjs
const records = [
  {
    "id": "nci-stage1",
    "species": "human",
    "stage": "I",
    "site": "colon",
    "endpoint": "standard_of_care",
    "value": "surgery",
    "source": "https://www.cancer.gov/types/colorectal/hp/colon-treatment-pdq"
  },
  {
    "id": "denmark-stage1",
    "species": "human",
    "stage": "I",
    "site": "colon",
    "endpoint": "recurrence_cumulative_incidence",
    "years": 5,
    "value": 0.068,
    "ci": [
      0.059,
      0.078
    ],
    "cohort": "2014-2019",
    "source": "https://pubmed.ncbi.nlm.nih.gov/37971197/"
  },
  {
    "id": "acs-localized",
    "species": "human",
    "stage": "SEER localized",
    "site": "colon",
    "endpoint": "relative_survival",
    "years": 5,
    "value": 0.91,
    "cohort": "2014-2020",
    "source": "https://www.cancer.org/cancer/types/colon-rectal-cancer/detection-diagnosis-staging/survival-rates.html"
  },
  {
    "id": "jaist-mouse",
    "species": "mouse",
    "stage": "not applicable",
    "site": "colorectal model",
    "endpoint": "complete_response",
    "value": 1,
    "n": 5,
    "source": "https://www.jaist.ac.jp/english/whatsnew/press/2025/12/17-1.html"
  }
];
function classify(r) {
 if (!r || typeof r!=="object" || typeof r.source!=="string" || !r.source.startsWith("https://")) return "REJECT";
 if (r.species==="mouse" && r.endpoint==="complete_response" && Number.isInteger(r.n) && r.n>0 && Number.isFinite(r.value) && r.value>=0 && r.value<=1) return "PRECLINICAL_ONLY";
 if (r.species!=="human" || r.site!=="colon") return "REVIEW";
 if (r.stage==="I" && r.endpoint==="standard_of_care" && r.value==="surgery") return "REFERENCE_ONLY";
 if (r.years!==5 || !Number.isFinite(r.value) || r.value<0 || r.value>1) return "REVIEW";
 if (r.stage==="I" && r.endpoint==="recurrence_cumulative_incidence" && Array.isArray(r.ci) && r.ci.length===2 && r.ci.every(Number.isFinite) && 0<=r.ci[0] && r.ci[0]<=r.value && r.value<=r.ci[1] && r.ci[1]<=1) return "REFERENCE_ONLY";
 if (r.stage==="SEER localized" && r.endpoint==="relative_survival") return "CONTEXT_ONLY";
 return "REVIEW";
}

function comparable(a,b) {
 return !!a && !!b && ["species","stage","site","endpoint","years"].every(k=>a[k]!==undefined && a[k]===b[k]);
}

function exactAllSuccessLower(n,alpha=0.05) {
 if (!Number.isInteger(n)||n<1||!Number.isFinite(alpha)||alpha<=0||alpha>=1) throw new RangeError("invalid inputs");
 return (alpha/2)**(1/n);
}

function selfTest(){
 let n=0;
 function check(ok){n++;if(!ok)throw Error("test "+n+" failed");}
 const expected=["REFERENCE_ONLY","REFERENCE_ONLY","CONTEXT_ONLY","PRECLINICAL_ONLY"];
 records.forEach((r,i)=>check(classify(r)===expected[i]));
 for(const r of records){
  check(classify({...r,source:""})==="REJECT");
  check(classify({...r,endpoint:"cure"})==="REVIEW");
  check(classify({...r,species:"unknown"})==="REVIEW");
 }
 for(let i=0;i<records.length;i++)for(let j=0;j<records.length;j++)if(i!==j)check(!comparable(records[i],records[j]));
 for(const v of [-1,2,NaN,Infinity,null,"0.1"])check(classify({...records[1],value:v})==="REVIEW");
 for(const ci of [[0.07,0.08],[0.01,0.06],[-1,1],[0,2],[NaN,1],[]])check(classify({...records[1],ci})==="REVIEW");
 check(Math.abs(exactAllSuccessLower(5)-0.4781762498950185)<1e-12);
 return n;
}
console.log(JSON.stringify({testsPassed:selfTest(),clinicalAuthorization:false,records:records.map(r=>({...r,classification:classify(r)})),mouseResponseExact95Lower:exactAllSuccessLower(5)},null,2));
export {records,classify,comparable,exactAllSuccessLower,selfTest};
