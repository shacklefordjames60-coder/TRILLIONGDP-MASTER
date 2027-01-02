'use strict';
// JShackleford attribution; rational scalar regression, not a formal proof.
function run(){
 const ok=(x,m)=>{if(!x)throw Error(m);checks++};let checks=0;
 // Exact certificates for elementary constants used in universal proof.
 ok(10n*3n**48n<2n**81n,"power bound");
 ok(12n*2500n<2n**16n,"residual budget constant");
 ok(4n*10n**8n*2500n===10n**12n,"local budget fraction");
 ok(2n*1000n<2500n,"uniform 1/1000 fraction");
 const f=120n;let num=0n,fac=1n;for(let j=0n;j<=5n;j++){if(j)fac*=j;num+=f/fac*11n**j*10n**(5n-j)}
 ok(num>3n*f*10n**5n,"exp(1.1)>3");
 const group=[];let strict=0,profiles=0,smallestSlack=null,witness=null;
 // L is a rational surrogate for log b. Use L>=56, b>=L^2.
 // Each profile tests coverage loss u = 4j/(1000 L^4), j=1..1000,
 // and the exact completion-preserving covolume coefficient.
 for(let L=56;L<3056;L++){
  const l=BigInt(L),l4=l**4n;
  // R/E <= 1+(41+22/L+2/L^4)/(1-u).
  const A=41n*l*l4+22n*l4+2n*l;
  let minSlack=null,sum=0n;
  for(let j=1;j<=1000;j++){
   const jn=BigInt(j),cover=1000n*l4-4n*jn;
   // Comparing 1 + (41+22/L+2/L^4)/(1-u) against 42+23/L.
   const left=1000n*A,right=(41n*l+23n)*cover;
   ok(cover>0n,"positive coverage");
   ok(left<=right,"refined bound");
   ok((42n*l+23n)<43n*l,"constant below 43");
   const slack=right-left;if(slack>0n)strict++;
   if(minSlack===null||slack<minSlack)minSlack=slack;
   if(smallestSlack===null||slack<smallestSlack){smallestSlack=slack;witness={L,j,checkpoint:3000001+(L-56)*1000+j-1,slack:String(slack)}}
   sum=(sum+slack)%1000000007n;profiles++;
  }
  if(L%100===55||L===3055)group.push({L,firstCheckpoint:3000001+(L-56)*1000,lastCheckpoint:3000000+(L-55)*1000,minSlack:String(minSlack),checksum:String(sum)})
 }
 ok(profiles===3000000,"range");
 return {scope:"Exact rational regression of a source-grounded scalar inequality; no master proof or admissible instance.",profiles,checks,strict,smallestSlack:String(smallestSlack),witness,group,encoding:"checkpoint 3000001+(L-56)*1000+j-1, L=56..3055,j=1..1000; finite rational surrogate profiles, not actual Data P. All profiles reproducible from code. Group summaries sampled every 100 L values.",constants:{sourceLocalCoefficient:"exp(180)",refinedLocalCoefficient:25,aggregateBudgetFractionUpper:"1/1000",sourceFinalCoefficient:56,refinedFinalCoefficient:"42+23/log b <43"}};
}
console.log(JSON.stringify(run(),null,2));
