// JS-PHSE-071–080 / v0.9.0 — JShackleford / Trillion GDP Consulting.
// SIMULATED_NOT_EXPERIMENTAL. 071 hysteresis controller; 072 isothermal steady pane energy balance;
// 073 parallel gray surface radiation; 074 first-order optical-state kinetics; 075 fixed-setpoint energy proxy.
// 076 finite multilayer candidate search using actual devices.mjs film function; 077 assumed contrast decay;
// 078 assumed temperature/humidity acceleration; 079 27-point tolerance sample, not certified extrema;
// 080 integrated hypothetical visible-band model, NOT a real solar spectrum, SHGC, building energy or product certification.
function finite(...x){if(x.some(v=>!Number.isFinite(v)))throw Error("Nonfinite input");}

function unit(x){finite(x);if(x<0||x>1)throw Error("Fraction outside [0,1]");return x;}

function control(state,I,t,config={}){
 const {low=300,high=500,dwell=60}=config;finite(I,t,low,high,dwell);
 if(I<0||low<0||high<=low||dwell<0||!state||!["clear","dark"].includes(state.mode)||!Number.isFinite(state.changedAt)||t<state.changedAt)throw Error("Invalid controller inputs");
 const target=I>=high?"dark":I<=low?"clear":state.mode,change=target!==state.mode&&t-state.changedAt>=dwell;
 return {mode:change?target:state.mode,changedAt:change?t:state.changedAt,changed:change};
}

function heat(o={}){
 const p={I:800,Tout:308,Tin:298,hout:20,hin:8,R:.1,T:.5,A:.4,...o};Object.values(p).forEach(x=>finite(x));[p.R,p.T,p.A].forEach(unit);
 if(p.I<0||p.Tout<=0||p.Tin<=0||p.hout<=0||p.hin<=0||Math.abs(p.R+p.T+p.A-1)>1e-9)throw Error("Invalid heat model");
 const pane=(p.hout*p.Tout+p.hin*p.Tin+p.I*p.A)/(p.hout+p.hin),inside=p.hin*(pane-p.Tin),outside=p.hout*(pane-p.Tout);
 return {status:"STEADY_ISOTHERMAL_PANE_PROXY",pane_K:pane,inwardSurface_W_m2:inside,outwardSurface_W_m2:outside,transmitted_W_m2:p.I*p.T,netInward_W_m2:inside+p.I*p.T,balance:inside+outside-p.I*p.A};
}

function infrared(T1,T2,e1,e2){
 finite(T1,T2);unit(e1);unit(e2);if(T1<=0||T2<=0)throw Error("Invalid temperature");
 const effective=e1===0||e2===0?0:1/(1/e1+1/e2-1);
 return {status:"LARGE_PARALLEL_GRAY_SURFACES",effective,flux_W_m2:5.670374419e-8*effective*(T1**4-T2**4)};
}

function coating(current,target,dt,tau){unit(current);unit(target);finite(dt,tau);if(dt<0||tau<=0)throw Error("Invalid coating dynamics");return target+(current-target)*Math.exp(-dt/tau);}

function spectrum(filmFn,layersAt,samples,n0=1,ns=1){
 if(typeof filmFn!=="function"||typeof layersAt!=="function"||!Array.isArray(samples)||samples.length<2||samples.length>1000)throw Error("Invalid spectrum");
 const rows=samples.map((s,i)=>{finite(s.lambda_nm,s.weight);if(s.lambda_nm<=0||s.weight<0||(i&&s.lambda_nm<=samples[i-1].lambda_nm))throw Error("Invalid wavelength grid");const r=filmFn(s.lambda_nm,layersAt(s.lambda_nm),n0,ns);for(const k of ["R","T","A"]){if(!Number.isFinite(r[k])||r[k]<-1e-10||r[k]>1+1e-10)throw Error("Nonpassive solver output");}if(Math.abs(r.R+r.T+r.A-1)>1e-9)throw Error("Energy imbalance");return {...s,R:Math.max(0,r.R),T:Math.max(0,r.T),A:Math.max(0,r.A)};});
 let w=0,R=0,T=0,A=0;for(let i=1;i<rows.length;i++){const a=rows[i-1],b=rows[i],h=(b.lambda_nm-a.lambda_nm)/2;w+=h*(a.weight+b.weight);R+=h*(a.weight*a.R+b.weight*b.R);T+=h*(a.weight*a.T+b.weight*b.T);A+=h*(a.weight*a.A+b.weight*b.A);}
 if(w<=0)throw Error("Zero spectral weight");return {R:R/w,T:T/w,A:A/w};
}

function optimizeModes(modes,scenario){
 if(!Array.isArray(modes)||!modes.length||modes.length>1000)throw Error("No modes");
 const {I,Tout,Tin,hout=20,hin=8,coolingCOP=3,heatingCOP=3,lightingMax=20,minDaylight=.4}=scenario;finite(I,Tout,Tin,hout,hin,coolingCOP,heatingCOP,lightingMax,minDaylight);
 if(coolingCOP<=0||heatingCOP<=0||lightingMax<0||minDaylight<=0||minDaylight>1)throw Error("Invalid scenario");
 const candidates=modes.map(m=>{unit(m.visibleT);const h=heat({I,Tout,Tin,hout,hin,R:m.R,T:m.T,A:m.A}),lighting=lightingMax*Math.max(0,1-m.visibleT/minDaylight),HVAC=Math.max(0,h.netInward_W_m2+lighting)/coolingCOP+Math.max(0,-h.netInward_W_m2-lighting)/heatingCOP;return {name:m.name,lighting_W_m2:lighting,HVAC_W_m2:HVAC,score_W_m2:HVAC+lighting,netHeat_W_m2:h.netInward_W_m2};});
 return {status:"FIXED_SETPOINT_WINDOW_AREA_PROXY",candidates,best:candidates.reduce((a,b)=>b.score_W_m2<a.score_W_m2?b:a)};
}

function optimizeStack(filmFn,candidates,samples,minT){
 unit(minT);if(!Array.isArray(candidates)||!candidates.length||candidates.length>500)throw Error("Invalid candidates");
 const rows=candidates.map(c=>({name:c.name,...spectrum(filmFn,()=>c.layers,samples,1,1.5)}));return {status:"FINITE_CANDIDATE_SEARCH",rows,best:rows.filter(r=>r.T>=minT).reduce((a,b)=>!a||b.R<a.R?b:a,null)};
}

function fatigue(initial,N,decay){unit(initial);finite(N,decay);if(!Number.isSafeInteger(N)||N<0||decay<0)throw Error("Invalid fatigue");return initial*Math.exp(-decay*N);}

function aging(o={}){
 const p={Ea:.5,T:333,Tref:298,RH:.6,RHref:.5,humidityExponent:2,...o};Object.values(p).forEach(x=>finite(x));unit(p.RH);unit(p.RHref);
 if(p.Ea<0||p.T<=0||p.Tref<=0||p.RHref<=0||p.humidityExponent<0)throw Error("Invalid aging assumptions");
 const acceleration=Math.exp(p.Ea/8.617333262e-5*(1/p.Tref-1/p.T))*(p.RH/p.RHref)**p.humidityExponent;
 if(!Number.isFinite(acceleration))throw Error("Acceleration overflow");return {status:"ASSUMED_ARRHENIUS_HUMIDITY_FACTOR",acceleration};
}

function tolerances(filmFn,lambda,layer,delta){
 finite(lambda,layer.n,layer.k,layer.d,delta.n,delta.k,delta.d);
 if(delta.n<0||delta.k<0||delta.d<0||layer.n-delta.n<=0||layer.k-delta.k<0||layer.d-delta.d<0)throw Error("Invalid tolerance box");
 const rows=[];for(const a of [-1,0,1])for(const b of [-1,0,1])for(const c of [-1,0,1]){const l={n:layer.n+a*delta.n,k:layer.k+b*delta.k,d:layer.d+c*delta.d};rows.push({layer:l,T:filmFn(lambda,[l],1,1.5).T});}
 return {status:"SAMPLED_TOLERANCE_GRID_NOT_WORST_CASE_PROOF",samples:rows.length,minT:Math.min(...rows.map(x=>x.T)),maxT:Math.max(...rows.map(x=>x.T))};
}

function windowTwin(filmFn){
 const samples=Array.from({length:31},(_,i)=>({lambda_nm:400+10*i,weight:1}));
 const modes=[["clear",.005],["dark",.35]].map(([name,k])=>{const r=spectrum(filmFn,()=>[{n:1.7,k,d:200}],samples,1,1.5);return {name,...r,visibleT:r.T};});
 return {status:"HYPOTHETICAL_VISIBLE_BAND_ONLY",modes,summer:optimizeModes(modes,{I:800,Tout:308,Tin:298}),winter:optimizeModes(modes,{I:200,Tout:273,Tin:293}),gates:{measuredSolarSpectrum:false,measuredMaterial:false,certifiedSHGC:false,deviceReady:false}};
}

function selfTest(filmFn){
 const checks=[];function c(name,value,limit=1e-9){if(!Number.isFinite(value)||Math.abs(value)>limit)throw Error(name+": "+value);checks.push({name,value,limit});}
 const init={mode:"clear",changedAt:0};c("high irradiance switch",control(init,600,61).mode==="dark"?0:1,0);c("dwell prevents switch",control(init,600,20).changed?1:0,0);c("deadband holds",control({mode:"dark",changedAt:0},400,100).changed?1:0,0);c("low irradiance clears",control({mode:"dark",changedAt:0},200,100).mode==="clear"?0:1,0);
 const h=heat();c("pane energy balance",h.balance);c("no solar equal temperature",heat({I:0,Tout:298,Tin:298}).netInward_W_m2);c("no absorption conduction",heat({I:0,Tout:308,Tin:298,R:0,T:1,A:0}).netInward_W_m2-20*8/28*10);
 const rad=infrared(310,290,1,1);c("blackbody flux",rad.flux_W_m2-5.670374419e-8*(310**4-290**4));c("radiative antisymmetry",rad.flux_W_m2+infrared(290,310,1,1).flux_W_m2);c("zero emissivity",infrared(310,290,0,1).flux_W_m2);c("low e reduction",infrared(310,290,.1,.9).flux_W_m2<rad.flux_W_m2?0:1,0);
 c("coating initial",coating(.2,.9,0,2)-.2);c("coating one time constant",coating(0,1,2,2)-(1-Math.exp(-1)));c("coating semigroup",coating(coating(.2,.9,3,2),.9,4,2)-coating(.2,.9,7,2));
 const samples=[{lambda_nm:500,weight:1},{lambda_nm:550,weight:1},{lambda_nm:600,weight:1}],bare=spectrum(filmFn,()=>[],samples,1,1.5);c("broadband bare Fresnel",bare.T-.96);c("broadband conservation",bare.R+bare.T+bare.A-1);
 const opt=optimizeStack(filmFn,[{name:"bare",layers:[]},{name:"quarter wave",layers:[{n:Math.sqrt(1.5),k:0,d:550/(4*Math.sqrt(1.5))}]}],samples,.95);c("AR stack selected",opt.best.name==="quarter wave"?0:1,0);c("infeasible optical search",optimizeStack(filmFn,[{name:"bare",layers:[]}],samples,1).best===null?0:1,0);
 c("fatigue initial",fatigue(.72,0,.001)-.72);c("fatigue monotonic",fatigue(.72,1000,.001)<fatigue(.72,100,.001)?0:1,0);c("no degradation",fatigue(.72,100000,0)-.72);
 c("reference aging",aging({T:298,RH:.5}).acceleration-1);c("temperature acceleration",aging({T:333,RH:.5}).acceleration>1?0:1,0);c("humidity ratio",aging({T:298,RH:1}).acceleration-4);
 const tol=tolerances(filmFn,550,{n:1.7,k:.005,d:200},{n:.02,k:.001,d:10});c("tolerance sample count",tol.samples-27,0);const nominal=filmFn(550,[{n:1.7,k:.005,d:200}],1,1.5).T;c("nominal enclosed by samples",tol.minT<=nominal&&nominal<=tol.maxT?0:1,0);const z=tolerances(filmFn,550,{n:1.7,k:.005,d:200},{n:0,k:0,d:0});c("zero tolerance",z.maxT-z.minT);
 const twin=windowTwin(filmFn);c("twin clear contrast",twin.modes[0].T>twin.modes[1].T?0:1,0);c("summer score minimized",twin.summer.best.score_W_m2-Math.min(...twin.summer.candidates.map(x=>x.score_W_m2)));c("winter score minimized",twin.winter.best.score_W_m2-Math.min(...twin.winter.candidates.map(x=>x.score_W_m2)));c("device gate",twin.gates.deviceReady?1:0,0);
 for(const [n,f] of [["bad energy balance",()=>heat({A:.1})],["negative dwell",()=>control(init,600,60,{dwell:-1})],["bad emissivity",()=>infrared(300,290,2,1)],["bad tau",()=>coating(0,1,1,0)],["bad fatigue",()=>fatigue(.5,-1,0)],["negative tolerance",()=>tolerances(filmFn,550,{n:1,k:0,d:100},{n:-1,k:0,d:0})]]){let ok=false;try{f()}catch{ok=true}c("reject "+n,ok?0:1,0);}
 return {status:"PASS",checks,heat:h,infrared:rad,stack:opt,tolerances:tol,twin,aging:aging()};
}
export {control,heat,infrared,coating,spectrum,optimizeModes,optimizeStack,fatigue,aging,tolerances,windowTwin,selfTest};
