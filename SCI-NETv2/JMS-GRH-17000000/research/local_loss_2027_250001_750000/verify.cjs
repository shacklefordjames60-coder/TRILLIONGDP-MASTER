'use strict';
// JShackleford attribution; exact crystalline-loss and source-shaped budget tests.
function run(){
 const primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97];
 const stats={cases:0,checks:0,zeroLoss:0,truncatedWindows:0,nontruncatedWindows:0,strictWindowUpperBound:0,maxLoss:"0",floorTerms:0,prefixUpdates:0,sourceRankCases:0,strictRankBudgetSavings:0};
 const ok=(x,m)=>{if(!x)throw Error(m);stats.checks++};
 const floors=(n,p)=>{let s=0n;while(n>=p){n/=p;s+=n}return s};
 const digits=(n,p)=>{let s=0n;while(n){s+=n%p;n/=p}return s};
 const flog=(n,p)=>{let s=0n;while(n>=p){n/=p;s++}return s};
 const groups=[];let maximum=0n,witness=null;
 // h in [0,19], b samples both below and above the window, and 25 prime choices.
 // Prefix oracle visits each integer once per prime; direct factorized products never constructed.
 const bOf=(h,j)=>j<500?j:5*h*h*h+(j-500)*3;
 const maxB=5*19**3+499*3,maxN=2*maxB;
 for(const ell of primes){
  const pref=new Int32Array(maxN+1);
  for(let i=1;i<=maxN;i++){let x=i,e=0;while(x%ell===0){x/=ell;e++}pref[i]=pref[i-1]+e;stats.prefixUpdates++}
  const p=BigInt(ell);
  for(let h=0;h<20;h++){
   let sum=0n,min=null,max=0n,checksum=0n,strict=0;
   const h3=BigInt(h)**3n;
   for(let j=0;j<1000;j++){
    const b=BigInt(bOf(h,j)),A=b>5n*h3?b-5n*h3:0n,B=b+5n*h3,w=B-A;
    const oracle=BigInt(pref[Number(2n*b)])+h3*BigInt(pref[Number(B)]-pref[Number(A)]);
    const v2=floors(2n*b,p),vW=floors(B,p)-floors(A,p),loss=v2+h3*vW;
    const num=2n*b-digits(2n*b,p)+h3*(w+digits(A,p)-digits(B,p));
    ok(loss===oracle,"prefix oracle");ok(num===(p-1n)*loss,"digit sum identity");
    const K=flog(B,p),base=floors(w,p),delta=vW-base;
    // carry bound for binomial B choose w: at most one carry per digit boundary.
    ok(delta>=0n&&delta<=K,"binomial carry bound");
    // Tighter residue-sensitive window bound, each layer floor(w/p^j)+ indicator residue crossing.
    let power=p,carry=0n;
    while(power<=B){carry+=((A%power)+(w%power)>=power?1n:0n);power*=p;stats.floorTerms++}
    ok(delta===carry,"residue carry formula");
    ok(loss<=v2+h3*(base+K),"local loss upper bound");
    const cp=250001+((primes.indexOf(ell)*20+h)*1000+j);
    if(loss>maximum){maximum=loss;witness={checkpoint:cp,ell,h,b:String(b),A:String(A),B:String(B),loss:String(loss),factorialVal:String(v2),windowVal:String(vW),carry:String(delta)}}
    if(loss===0n)stats.zeroLoss++;
    if(b<5n*h3)stats.truncatedWindows++;else stats.nontruncatedWindows++;
    if(h3>0n&&delta<K){stats.strictWindowUpperBound++;strict++}
    sum+=loss;checksum=(checksum*1000003n+loss)%1000000007n;
    min=min===null||loss<min?loss:min;if(loss>max)max=loss;stats.cases++;
   }
   groups.push({ell,h,firstCheckpoint:250001+(primes.indexOf(ell)*20+h)*1000,lastCheckpoint:251000+(primes.indexOf(ell)*20+h)*1000,sum:String(sum),min:String(min),max:String(max),checksum:String(checksum),strict});
  }
 }
 // Separate source-shaped symbolic arithmetic, not an admissible record.
 // r=3^j,h=r^8,t=5r,m=2^j,f=2^s, b chosen to make exact huge integer samples.
 // Verify full beta formula with rational denominator 2^ell*k and rank-specific improvement.
 const large=[];
 for(let j=1;j<=24;j++){
  const r=3n**BigInt(j),t=5n*r,h=r**8n,h3=h**3n,m=2n**BigInt(j),k=r+1n-m,f=m**22n;
  const b=10n**BigInt(15*j)+5n*h3+1n,A=b-5n*h3,B=b+5n*h3,w=B-A;
  for(const ell of primes){
   const p=BigInt(ell),L=floors(2n*b,p)+h3*(floors(B,p)-floors(A,p)),num=2n*b-digits(2n*b,p)+h3*(w+digits(A,p)-digits(B,p));
   ok(num===(p-1n)*L,"source-shaped digit oracle");
   // Illustrative nonnegative input valuations; not actual oddClassBound or chosenGroupOrder.
   const g=BigInt((ell+j)%13),o=BigInt((ell*j)%11),vM=BigInt((ell+j)%2);
   const den=k*2n**p,loc=4000000n*f*m*(b*vM+L)*(2n**p);
   const tw=((4n*f+3n)*r*g*2n**p+1n)*k;
   const err=(t*o+(8n*f*t+2n+(4n*t+1n)*h**22n+h)*g)*den;
   const beta=loc+(1n+2n*t)*tw+err+g*den;
   const rp=r,tp=t; // actual full model rank, use exact allowed twist/Selmer bound
   const refined=rp*loc+(1n+2n*tp)*tw+err+g*den;
   ok(refined<=rp*beta,"rank-sensitive numerator bound");
   ok(rp*beta-refined===(rp-1n)*((1n+2n*t)*tw+err+g*den),"exact savings identity");
   ok(beta===loc+(1n+2n*t)*tw+(t*o)*den+(8n*f*t+3n+(4n*t+1n)*h**22n+h)*g*den,"combined group coefficient");
   stats.sourceRankCases++;if(refined<rp*beta)stats.strictRankBudgetSavings++;
   if(j===24&&ell===3)large.push({j,ell,r:String(r),h:String(h),bDigits:String(b).length,loss:String(L),budgetNumerator:String(beta),budgetDenominator:String(den),rankSensitiveNumerator:String(refined),rankSensitiveDenominator:String(rp*den),inputValuations:{g:String(g),o:String(o),vM:String(vM)}});
  }
 }
 ok(stats.cases===500000,"checkpoint range");
 stats.maxLoss=String(maximum);
 return {scope:"Exact crystalline loss finite regressions and source-shaped symbolic budget fixtures; not an admissible master record.",stats,witness,large,groups,recordEncoding:"For group ell,h, one checkpoint for each j=0..999, b=j if j<500 else 5*h^3+3*(j-500). Group summaries store min,max,sum and rolling checksum; full per-case values are reproducible by the verifier, not individually stored."};
}
console.log(JSON.stringify(run(),null,2));
