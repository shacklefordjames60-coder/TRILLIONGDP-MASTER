// JS-DCR research evidence synchronization: exact arithmetic metadata checks only.
// Rates in thousandths of a proportion; source: https://jamanetwork.com/journals/jamaoncology/fullarticle/2812113 Table 2.
// Historical Danish surgical cohort 2014-2019; not a prediction or efficacy estimate.
// No patient data, biological intervention, or clinical authorization.
const data=[{"year":1,"lo":11,"estimate":15,"hi":20},{"year":3,"lo":37,"estimate":44,"hi":52},{"year":5,"lo":59,"estimate":68,"hi":78}];
const amphibianEnzyme=Object.freeze({name:"ranpirnase",evidence:"human mesothelioma research; no established stage I colon cancer benefit",classification:"OTHER_DISEASE_CONTEXT_ONLY",source:"https://pmc.ncbi.nlm.nih.gov/articles/PMC2727885/"});
// Exact integer bracket for the two-sided 95% Clopper-Pearson lower bound for n successes in n independent trials.
function validSeries(rows){
 if(!Array.isArray(rows)||rows.length!==3)return false;
 return rows.every((r,i)=>r&&r.year===[1,3,5][i]&&[r.lo,r.estimate,r.hi].every(v=>Number.isSafeInteger(v)&&v>=0&&v<=1000)&&r.lo<=r.estimate&&r.estimate<=r.hi&&(!i||r.estimate>=rows[i-1].estimate));
}

function allSuccessBracket(n,lo,hi,scale){
 if(!Number.isInteger(n)||n<1||n>100||![lo,hi,scale].every(Number.isSafeInteger)||scale<=0||lo<0||hi<lo||hi>scale)return false;
 const s=BigInt(scale)**BigInt(n);
 return 40n*BigInt(lo)**BigInt(n)<=s&&40n*BigInt(hi)**BigInt(n)>=s;
}

function test(){
 let count=0;const check=x=>{if(!x)throw Error("failed "+(count+1));count++};
 check(validSeries(data));check(!validSeries([]));
 for(let i=0;i<3;i++)for(const v of [-1,1001,NaN,Infinity,1.2,"15",null])for(const k of ["lo","estimate","hi"]){const rows=data.map(r=>({...r}));rows[i][k]=v;check(!validSeries(rows))}
 check(!validSeries([{year:1,lo:11,estimate:50,hi:60},...data.slice(1)]));
 check(allSuccessBracket(5,478176,478177,1000000));
 check(!allSuccessBracket(5,478177,478178,1000000));
 check(!allSuccessBracket(5,478175,478176,1000000));
 check(!allSuccessBracket(0,0,1,1));
 return count;
}
console.log(JSON.stringify({testsPassed:test(),clinicalAuthorization:false,sourceAuthentication:"manual review required",data,amphibianEnzyme,mouseLowerBoundBracket:[0.478176,0.478177]},null,2));
export {data,amphibianEnzyme,validSeries,allSuccessBracket,test};
