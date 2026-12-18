// JS-PHSE v0.7.0 partial expansion; JShackleford / Trillion GDP Consulting.
// SIMULATED_NOT_EXPERIMENTAL. 053 dimer phase condition; 055 population relaxation;
// 057 sample statistics (not calibrated uncertainty); 058 passive Lorentz oscillator;
// 059 independent constant-hazard endurance surrogate. No physical device claims.
function finite(x){if(!Number.isFinite(x))throw Error("nonfinite");return x}
function phase(J,g,K){[J,g,K].forEach(finite);if(J<=0||g<0||K<=0)throw Error("domain");return g*g>K*J}
function dielectric(E,E0,f,gamma,background=1){[E,E0,f,gamma,background].forEach(finite);if(E<0||E0<=0||f<0||gamma<=0||background<=0)throw Error("domain");const a=E0*E0-E*E,b=gamma*E,d=a*a+b*b;return {re:background+f*a/d,im:f*b/d}}
function relaxation(p,t,down,up){[p,t,down,up].forEach(finite);if(p<0||p>1||t<0||down<0||up<0)throw Error("domain");const s=down+up;return s===0?p:up/s+(p-up/s)*Math.exp(-s*t)}
function survival(cycles,hazard){[cycles,hazard].forEach(finite);if(!Number.isSafeInteger(cycles)||cycles<0||hazard<0||hazard>1)throw Error("domain");return cycles===0?1:Math.exp(cycles*Math.log1p(-hazard))}
function uncertainty(values){if(!Array.isArray(values)||values.length<2)throw Error("samples");values.forEach(finite);const mean=values.reduce((a,b)=>a+b,0)/values.length;return {mean,sd:Math.sqrt(values.reduce((a,b)=>a+(b-mean)**2,0)/(values.length-1))}}
function selfTest(){const checks=[];function c(n,v){if(!v)throw Error(n);checks.push(n)}
c("phase below",!phase(.12,.04,.08));c("phase above",phase(.12,.2,.08));c("static dielectric",dielectric(0,2,3,.1).re===1.75);c("passive loss",dielectric(2,2,3,.1).im>0);c("resonant real",dielectric(2,2,3,.1).re===1);c("relaxation initial",Math.abs(relaxation(.8,0,.2,.1)-.8)<1e-14);c("relaxation equilibrium",Math.abs(relaxation(.8,1000,.2,.1)-1/3)<1e-14);c("zero rates",relaxation(.8,10,0,0)===.8);c("zero cycles",survival(0,1)===1);c("zero hazard",survival(100,0)===1);c("certain failure",survival(1,1)===0);c("survival monotonic",survival(100,.01)<survival(10,.01));c("sample mean",uncertainty([1,2,3]).mean===2);c("sample sd",uncertainty([1,2,3]).sd===1);return {status:"PASS",checks}}
export {phase,dielectric,relaxation,survival,uncertainty,selfTest};
