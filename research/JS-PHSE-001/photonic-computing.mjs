// JS-PHSE-081–090 / v1.0.0 — JShackleford / Trillion GDP Consulting.
// SIMULATED_NOT_EXPERIMENTAL. Ideal mathematical/digital reference models, not fabricated optical computing.
// 081 uniform level quantization; 082 extended Hamming SECDED (not optical hardware, >2 errors unsupported).
// 083 regenerated Boolean addition; 084 differential intensity algebra, no optical mesh or power normalization.
// 085 ideal hybrid ReLU network; 086 detector threshold with uncertainty margin.
// 087 assumed photon/electrical budget; 088 serial delay proxy; 089 independent error model; 090 gated report.
function finite(...v){if(v.some(x=>!Number.isFinite(x)))throw Error("Nonfinite input");}

function bit(x){if(x!==0&&x!==1)throw Error("Invalid bit");return x;}

function storage(bits,signal,error=0){
 if(!Number.isInteger(bits)||bits<1||bits>8)throw Error("Invalid bits");finite(signal,error);if(signal<0||signal>1||error<0)throw Error("Invalid read");
 const N=2**bits,spacing=1/(N-1),nearest=Math.round(signal/spacing),boundary=Array.from({length:N-1},(_,i)=>(i+.5)*spacing),margin=Math.min(...boundary.map(x=>Math.abs(x-signal)));
 return {status:"IDEAL_UNIFORM_LEVEL_READOUT",levels:N,code:margin>error?nearest:null,margin,confident:margin>error};
}

function encode(data){
 if(!Array.isArray(data)||data.length!==4)throw Error("Expected four bits");data.forEach(bit);
 const [a,b,c,d]=data,x=[0,a^b^d,a^c^d,a,b^c^d,b,c,d];x[0]=x.slice(1).reduce((s,v)=>s^v,0);return x;
}

function decode(word){
 if(!Array.isArray(word)||word.length!==8)throw Error("Expected eight bits");word.forEach(bit);const x=word.slice();
 let syndrome=0;for(let i=1;i<8;i++)if(x[i])syndrome^=i;const parity=x.reduce((s,v)=>s^v,0);
 if(syndrome!==0&&parity===0)return {status:"DOUBLE_ERROR_DETECTED",data:null};
 if(parity)x[syndrome]^=1;
 return {status:parity?"CORRECTED_SINGLE":"CLEAN",data:[x[3],x[5],x[6],x[7]],corrected:x};
}

function add(a,b,n=8){
 if(!Number.isSafeInteger(n)||n<1||n>24||!Number.isSafeInteger(a)||!Number.isSafeInteger(b)||a<0||b<0||a>=2**n||b>=2**n)throw Error("Invalid unsigned operands");
 let carry=0,sum=0;const stages=[];for(let i=0;i<n;i++){const x=(a>>i)&1,y=(b>>i)&1,s=x^y^carry,next=(x&y)|((x^y)&carry);stages.push({x,y,carryIn:carry,sum:s,carryOut:next});sum+=s*2**i;carry=next;}
 return {status:"REGENERATED_BOOLEAN_ADDER",sum,carry,stages};
}

function matvec(W,x){
 if(!Array.isArray(W)||!W.length||W.length>128||!Array.isArray(x)||!x.length||x.length>128)throw Error("Invalid matrix");x.forEach(v=>finite(v));const y=W.map(row=>{if(!Array.isArray(row)||row.length!==x.length)throw Error("Shape mismatch");row.forEach(v=>finite(v));return row.reduce((s,w,j)=>s+w*x[j],0);});y.forEach(v=>finite(v));return y;
}

function differential(W,x){
 if(!Array.isArray(x)||x.some(v=>v<0))throw Error("Nonnegative intensities required");
 const positive=matvec(W.map(r=>r.map(w=>Math.max(w,0))),x),negative=matvec(W.map(r=>r.map(w=>Math.max(-w,0))),x);
 return {status:"IDEAL_DIFFERENTIAL_INTENSITY_ALGEBRA",positive,negative,output:positive.map((v,i)=>v-negative[i])};
}

function neural(layers,x){
 if(!Array.isArray(layers)||!layers.length||layers.length>32)throw Error("Invalid layers");let y=x.slice();
 for(const l of layers){const r=differential(l.W,y);if(!Array.isArray(l.bias)||l.bias.length!==r.output.length)throw Error("Bias mismatch");y=r.output.map((v,i)=>{finite(l.bias[i]);return Math.max(0,v+l.bias[i]);});}return {status:"IDEAL_HYBRID_RELU_NETWORK",output:y};
}

function regenerate(signal,threshold,uncertainty=0){
 finite(signal,threshold,uncertainty);if(signal<0||threshold<=0||uncertainty<0)throw Error("Invalid detector");
 const margin=Math.abs(signal-threshold);return {status:margin>uncertainty?"DECIDED":"AMBIGUOUS",bit:margin>uncertainty?Number(signal>threshold):null,margin};
}

function energy(o={}){
 const p={lambda_nm:1550,photons:1000,transmission:.5,efficiency:.2,driver_J:1e-12,detector_J:1e-12,...o};Object.values(p).forEach(x=>finite(x));
 if(p.lambda_nm<=0||p.photons<0||p.transmission<=0||p.transmission>1||p.efficiency<=0||p.efficiency>1||p.driver_J<0||p.detector_J<0)throw Error("Invalid budget");
 const photon_J=6.62607015e-34*299792458/(p.lambda_nm*1e-9),received_J=p.photons*photon_J,laserElectrical_J=received_J/(p.transmission*p.efficiency);
 return {status:"ASSUMED_LINK_ENERGY_BUDGET",photon_J,received_J,laserElectrical_J,total_J:laserElectrical_J+p.driver_J+p.detector_J};
}

function latency(o={}){
 const p={length_m:.01,groupIndex:2,stages:8,stage_s:1e-10,conversion_s:2e-10,...o};Object.values(p).forEach(x=>finite(x));
 if(p.length_m<0||p.groupIndex<=0||!Number.isSafeInteger(p.stages)||p.stages<0||p.stage_s<0||p.conversion_s<0)throw Error("Invalid latency");
 const propagation_s=p.length_m*p.groupIndex/299792458;return {status:"SERIAL_LATENCY_PROXY",propagation_s,total_s:propagation_s+p.stages*p.stage_s+p.conversion_s};
}

function reliability(p,n){finite(p,n);if(p<0||p>1||!Number.isSafeInteger(n)||n<0)throw Error("Invalid reliability");return {status:"ASSUMED_INDEPENDENT_ERRORS",success:n===0?1:Math.exp(n*Math.log1p(-p)),failureUpper:Math.min(1,n*p)};}

function master(){
 const sum=add(37,59),code=encode([1,0,1,1]),corrupt=code.slice();corrupt[5]^=1;
 return {status:"SIMULATED_NOT_EXPERIMENTAL",sum:sum.sum,corrected:decode(corrupt),matrix:differential([[1,-2],[.5,1]],[2,3]),energy:energy(),latency:latency(),reliability:reliability(1e-6,1000),gates:{physicalOpticalMesh:false,measuredNoise:false,measuredEnergy:false,deviceReady:false}};
}

function selfTest(){
 const checks=[];function c(name,v,l=1e-10){if(!Number.isFinite(v)||Math.abs(v)>l)throw Error(name+": "+v);checks.push({name,value:v,limit:l});}
 for(const b of [1,2,4,8]){const N=2**b;for(const i of [0,Math.floor(N/2),N-1])c("storage "+b+":"+i,storage(b,i/(N-1),.1/(N-1)).code-i,0);}c("ambiguous level",storage(2,1/6,.01).code===null?0:1,0);
 let singles=0,doubles=0,clean=0;
 for(let d=0;d<16;d++){const a=[0,1,2,3].map(i=>(d>>i)&1),w=encode(a);if(decode(w).data.join("")!==a.join(""))throw Error("clean code");clean++;for(let i=0;i<8;i++){const e=w.slice();e[i]^=1;const r=decode(e);if(r.status!=="CORRECTED_SINGLE"||r.data.join("")!==a.join(""))throw Error("single correction");singles++;for(let j=i+1;j<8;j++){const f=e.slice();f[j]^=1;if(decode(f).status!=="DOUBLE_ERROR_DETECTED")throw Error("double detection");doubles++;}}}
 c("all clean codewords",clean-16,0);c("all single flips",singles-128,0);c("all double flips",doubles-448,0);
 let pairs=0;for(let a=0;a<256;a++)for(let b=0;b<256;b++){const r=add(a,b);if(r.sum+256*r.carry!==a+b)throw Error("adder");pairs++;}c("all 8-bit operand pairs",pairs-65536,0);
 const W=[[1,-2],[.5,1]],x=[2,3],d=differential(W,x);c("signed differential first",d.output[0]+4);c("signed differential second",d.output[1]-4);c("matrix baseline",Math.max(...matvec(W,x).map((v,i)=>Math.abs(v-d.output[i]))));c("ReLU",neural([{W,bias:[1,0]}],x).output[0]);c("two layers",neural([{W,bias:[1,0]},{W:[[1,2]],bias:[0]}],x).output[0]-8);
 c("detector high",regenerate(.9,.5,.1).bit-1);c("detector low",regenerate(.1,.5,.1).bit);c("detector ambiguous",regenerate(.51,.5,.02).bit===null?0:1,0);
 const e=energy();c("laser budget relative",e.laserElectrical_J/e.received_J-10);c("energy overhead",(e.total_J-e.laserElectrical_J)/1e-12-2);c("wavelength scaling",energy({lambda_nm:775}).photon_J/e.photon_J-2);
 const l=latency();c("propagation delay",l.propagation_s/(.02/299792458)-1);c("serial latency",(l.total_s-l.propagation_s)/1e-9-1);
 c("zero reliability errors",reliability(0,100).success-1);c("empty circuit",reliability(1,0).success-1);c("certain failure",reliability(1,1).success);c("union bound",1-reliability(.001,20).success<=reliability(.001,20).failureUpper?0:1,0);
 c("master result",master().sum-96);c("master gate",master().gates.deviceReady?1:0,0);
 for(const [n,f] of [["bad code",()=>encode([0,0,0,2])],["bad add",()=>add(256,0)],["bad shape",()=>matvec([[1]],[1,2])],["negative input",()=>differential([[1]],[-1])],["zero efficiency",()=>energy({efficiency:0})],["negative stage time",()=>latency({stage_s:-1})]]){let ok=false;try{f()}catch{ok=true}c("reject "+n,ok?0:1,0);}
 return {status:"PASS",checks,cases:{clean,singles,doubles,pairs},master:master()};
}
export {storage,encode,decode,add,matvec,differential,neural,regenerate,energy,latency,reliability,master,selfTest};
