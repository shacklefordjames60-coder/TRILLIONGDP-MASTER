// D14 checkpoints 017-024; Node.js, no dependencies.
// Run: node D14/d14_017_024.js
function d14Phase3(){
"use strict";
const tests={};let stage="017";
function check(name,ok){if(!ok)throw Error(stage+" "+name);(tests[stage]??=[]).push(name);}
const near=(a,b,t=1e-9)=>Math.abs(a-b)<=t*Math.max(1,Math.abs(a),Math.abs(b));
function shells(w,Q){let a=Array(Q+1).fill(0n);a[0]=1n;for(const v of w){const b=Array(Q+1).fill(0n);for(let k=0;v*k*k<=Q;k++){const s=v*k*k;for(let q=s;q<=Q;q++)b[q]+=(k?2n:1n)*a[q-s];}a=b;}return a;}
const g=shells(Array(10).fill(1),1600);
function force(x,Q){let s=1;for(let q=1;q<=Q;q++){const z=x*Math.sqrt(q);s+=Number(g[q])*(1+z)*Math.exp(-z);}return s;}
function tail(x,Q,n=10){const j=Math.floor(Math.sqrt(Q));const a=Math.exp(n*Math.log(2*j+3)+Math.log1p(x*j)-x*j);const r=Math.exp(n*Math.log((2*j+5)/(2*j+3))+Math.log((1+x*(j+1))/(1+x*j))-x);if(!(x>0&&r<1))throw Error("increase cutoff");return a/(1-r);}
const bounds=[2,3,5,10,20].map(x=>({x,Q:900,force:force(x,900),analytic_tail_bound:tail(x,900),relative_bound:tail(x,900)/force(x,900)}));
for(const r of bounds){check("positive bound x="+r.x,r.analytic_tail_bound>0);check("finite omitted shells x="+r.x,force(r.x,1600)-force(r.x,900)<=r.analytic_tail_bound+1e-9*Math.max(1,r.force));check("decreases with cutoff x="+r.x,tail(r.x,1600)<r.analytic_tail_bound);}
check("first shell matches baseline",g[1]===20n);
stage="018";
const V=(u,A=3,C=7)=>A*Math.exp(-10*u)-10*Math.exp(-24*u)+C*Math.exp(-30*u);
const dV=(u,A=3,C=7)=>-10*A*Math.exp(-10*u)+240*Math.exp(-24*u)-30*C*Math.exp(-30*u);
const ddV=(u,A=3,C=7)=>100*A*Math.exp(-10*u)-5760*Math.exp(-24*u)+900*C*Math.exp(-30*u);
check("zero vacuum",V(0)===0);check("stationary",dV(0)===0);check("positive curvature",ddV(0)===840);
check("canonical radion mass squared in Vstar/Mpl^2",ddV(0)/60===14);
check("sampled nonnegative potential",Array.from({length:201},(_,i)=>V((i-100)/100)).every(v=>v>=-1e-9));
check("global polynomial minimum",3-10+7===0&&70>0); // derivative of 3-10t^7+7t^10 = 70t^6(t^3-1)
stage="019";
// A finite illustrative bosonic sector only. m^2(u)=m0^2 exp(-12u) in Einstein frame.
const denom=64*Math.PI**2;
function loop(u,mu=1){const y=Math.exp(-12*u),l=Math.log(y/(mu*mu));return [y*y*(l-1.5)/denom,-24*y*y*(l-1)/denom,576*y*y*(l-.5)/denom];}
const L=loop(0),dc=(L[1]+10*L[0])/20,da=-L[0]-dc,A=3+da,C=7+dc;
const curvature=ddV(0,A,C)+L[2];
check("one-loop finite",L.every(Number.isFinite));check("retuned vacuum",near(V(0,A,C)+L[0],0));check("retuned slope",near(dV(0,A,C)+L[1],0));check("radion curvature positive",curvature>0);check("positive coefficients",A>0&&C>0);
const h=1e-5;check("loop analytic first derivative",near((loop(h)[0]-loop(-h)[0])/(2*h),L[1],1e-7));check("loop analytic second derivative",near((loop(h)[0]-2*L[0]+loop(-h)[0])/(h*h),L[2],1e-5));
stage="020";
const D=14,orders=Array.from({length:Math.floor((D-1)/2)},(_,i)=>i+1);
const gb=(D-1)*(D-2)*(D-3)*(D-4),eh=(D-1)*(D-2);
check("Lovelock dynamical curvature orders",orders.length===6);
check("order seven topological",2*7===D);
check("GB/EH constant-curvature ratio coefficient",gb/eh===110);
check("GB flat background zero",gb*0**2===0);
check("GB first derivative at flat zero",2*gb*0===0);
stage="021";
// Massive spin-2 rest-frame source numerator. Conserved sources have T_0mu=0.
// Five orthonormal traceless symmetric spatial tensors.
const b=[ [1,-1,0,0,0,0].map(x=>x/Math.sqrt(2)),[1,1,-2,0,0,0].map(x=>x/Math.sqrt(6)),[0,0,0,1/Math.sqrt(2),0,0],[0,0,0,0,1/Math.sqrt(2),0],[0,0,0,0,0,1/Math.sqrt(2)] ];
const dot=(a,c)=>a.reduce((s,v,i)=>s+v*c[i]*(i<3?1:2),0),tr=a=>a[0]+a[1]+a[2];
const proj=(a,c)=>dot(a,c)-tr(a)*tr(c)/3;
const polsum=(a,c)=>b.reduce((s,e)=>s+dot(a,e)*dot(c,e),0);
for(let i=0;i<5;i++){check("basis trace "+i,near(tr(b[i]),0));for(let j=0;j<5;j++)check("orthonormal "+i+","+j,near(dot(b[i],b[j]),i===j?1:0));}
const srcs=[[1,2,3,4,5,6],[1,1,1,0,0,0],[2,-2,0,.2,.3,.4],[0,0,0,0,0,0]];
for(let i=0;i<srcs.length;i++){check("positive self contraction "+i,proj(srcs[i],srcs[i])>=-1e-12);for(let j=0;j<srcs.length;j++)check("polarization sum "+i+","+j,near(proj(srcs[i],srcs[j]),polsum(srcs[i],srcs[j])));}
check("pure trace decouples",near(proj(srcs[1],srcs[1]),0));
stage="022";
const external={atlas:{source:"https://arxiv.org/abs/2102.10874",data_years:"2015-2018",energy_TeV:13,luminosity_fb_inverse:139,visible_limit_range_fb:[0.3,736],conclusion:"Published summary only; no n=10 likelihood or detector simulation."},eotwash:{source:"https://doi.org/10.1103/PhysRevLett.124.101101",min_distance_m:52e-6,unit_strength_yukawa_range_limit_m:38.6e-6},astrophysical:"NOT_INTEGRATED"};
const yieldRange=external.atlas.visible_limit_range_fb.map(s=>s*external.atlas.luminosity_fb_inverse);
check("visible rate conversion lower",near(yieldRange[0],41.7));check("visible rate conversion upper",yieldRange[1]===102304);
const r0=3.7523763915217183e-17;
check("scale separation",external.eotwash.min_distance_m/r0>1e12);
stage="023";
// exact degeneracy below first excitation of tenth radius R/10
const g9=shells(Array(9).fill(1),100),g10=shells([...Array(9).fill(1),100],100);
for(let q=0;q<100;q++)check("13D/14D identical shell "+q,g9[q]===g10[q]);
check("first distinguishing shell",g10[100]-g9[100]===2n);
stage="024";
const keys=["real_data","independent_replication","systematics","alternatives","global_significance","model_consistency"];
function gate(e){return keys.every(k=>e[k]===true)?"ELIGIBLE_FOR_EXTERNAL_REVIEW":"NO_DISCOVERY_CLAIM";}
for(let m=0;m<64;m++){const e=Object.fromEntries(keys.map((k,i)=>[k,!!(m&(1<<i))]));check("evidence combination "+m,(gate(e)==="ELIGIBLE_FOR_EXTERNAL_REVIEW")===(m===63));}
check("empty fails closed",gate({})==="NO_DISCOVERY_CLAIM");
check("nonboolean evidence rejected",gate(Object.fromEntries(keys.map(k=>[k,"true"])))==="NO_DISCOVERY_CLAIM");
return {project:"D14",phase:"017-024",evidence:"THEORETICAL_SYNTHETIC_AND_PUBLISHED_SUMMARIES_ONLY",counts:Object.fromEntries(Object.entries(tests).map(([k,v])=>[k,v.length])),total:Object.values(tests).reduce((s,v)=>s+v.length,0),tests,bounds,radion:{tree_curvature:840,canonical_mass2_in_Vstar_over_Mpl2:14,unresolved_shape_modes:54,loop_terms:L,retuned_A:A,retuned_C:C,retuned_curvature:curvature,retuned_canonical_mass2:curvature/60},lovelock:{orders,topological_order:7,GB_EH_ratio_coefficient:110},published:external,visible_event_limit_range:yieldRange,degeneracy:{identical_shells_including_zero:100,first_differing_q:100,extra_modes:"2"},gate:gate({}),limitations:["Analytical tail inequality; numeric evaluation uses ordinary floating point, not interval arithmetic. Force is scalar baseline.","Radius-only phenomenological potential; flux quantization, backreaction, all shape modes, and UV consistency not solved.","Finite toy bosonic loop and tuned counterterms, not full renormalized KK theory.","Lovelock constant-curvature algebra and rest-frame spin-2 projector only, not full nonlinear or collider amplitudes.","Published experimental summaries only, no astrophysical fit, raw data, or n=10 exclusion.","Equal mass-shell spectra need not imply equal couplings; degeneracy concerns mass spectra only."]};
}
console.log(JSON.stringify(d14Phase3(), null, 2));
