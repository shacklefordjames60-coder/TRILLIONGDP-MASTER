// JS-PHSE-131–138/140 v1.5.0 — JShackleford / Trillion GDP Consulting.
// SIMULATED_NOT_EXPERIMENTAL. Known stationary AR1 covariance GLS; circular block bootstrap of mean;
// discrete joint posterior moments; local 2D refinement; spinless Fock bond correlations;
// equal-weight Bloch projection (not maximum likelihood); fixed-shape two-oscillator NNLS;
// innovation threshold screening; no measured data or experimental certification.
function vec(x,min=1){if(!Array.isArray(x)||x.length<min||x.length>10000||x.some(v=>!Number.isFinite(v)))throw Error("Invalid vector");}

function gls(x,y,sigma,rho){
 vec(x,3);vec(y,3);if(x.length!==y.length||!Number.isFinite(sigma)||sigma<=0||!Number.isFinite(rho)||Math.abs(rho)>=1)throw Error("Invalid GLS");
 const w=a=>a.map((v,i)=>i?(v-rho*a[i-1])/(sigma*Math.sqrt(1-rho*rho)):v/sigma),u=w(x.map(()=>1)),v=w(x),z=w(y),dot=(a,b)=>a.reduce((s,t,i)=>s+t*b[i],0);
 const A=dot(u,u),B=dot(u,v),C=dot(v,v),D=dot(u,z),E=dot(v,z),det=A*C-B*B;
 if(!(det>1e-12*A*C))throw Error("Singular design");
 const intercept=(C*D-B*E)/det,slope=(A*E-B*D)/det;
 return {status:"KNOWN_AR1_LINEAR_GLS",intercept,slope,chi2:z.reduce((s,t,i)=>s+(t-intercept*u[i]-slope*v[i])**2,0),covariance:[[C/det,-B/det],[-B/det,A/det]]};
}

function blockBootstrap(y,block,B=1000,seed=42){
 vec(y,2);if(!Number.isInteger(block)||block<1||block>y.length||!Number.isInteger(B)||B<100||B>10000||B*y.length>2e6||!Number.isSafeInteger(seed))throw Error("Invalid bootstrap");
 let s=seed>>>0;const u=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return (s+.5)/4294967296};
 const draw=[];for(let b=0;b<B;b++){let total=0;for(let i=0;i<y.length;){const start=Math.floor(u()*y.length);for(let j=0;j<block&&i<y.length;j++,i++)total+=y[(start+j)%y.length];}draw.push(total/y.length);}
 draw.sort((a,b)=>a-b);return {status:"CIRCULAR_BLOCK_BOOTSTRAP_MEAN",block,B,interval:[draw[Math.floor(.025*(B-1))],draw[Math.ceil(.975*(B-1))]]};
}

function joint(rows){
 if(!Array.isArray(rows)||!rows.length||rows.length>10000||rows.some(r=>![r.x,r.y,r.chi2,r.prior].every(Number.isFinite)||r.chi2<0||r.prior<=0))throw Error("Invalid grid");
 const l=rows.map(r=>Math.log(r.prior)-r.chi2/2),m=Math.max(...l),w=l.map(x=>Math.exp(x-m)),sum=w.reduce((a,b)=>a+b,0),p=w.map(x=>x/sum);
 const mean=["x","y"].map(k=>rows.reduce((s,r,i)=>s+p[i]*r[k],0));
 const cov=["x","y"].map((a,j)=>["x","y"].map((b,k)=>rows.reduce((s,r,i)=>s+p[i]*(r[a]-mean[j])*(r[b]-mean[k]),0)));
 return {status:"FINITE_JOINT_POSTERIOR",mean,cov,correlation:cov[0][0]*cov[1][1]>0?cov[0][1]/Math.sqrt(cov[0][0]*cov[1][1]):null,effectiveGridCells:1/p.reduce((s,x)=>s+x*x,0)};
}

function refine2(fn,bounds,n=11,rounds=4){
 if(typeof fn!=="function"||!Array.isArray(bounds)||bounds.length!==2||bounds.some(a=>!Array.isArray(a)||a.length!==2||!a.every(Number.isFinite)||a[0]>=a[1])||!Number.isInteger(n)||n<3||n>101||!Number.isInteger(rounds)||rounds<1||rounds>10)throw Error("Invalid search");
 let box=bounds.map(a=>a.slice()),best,history=[];
 for(let r=0;r<rounds;r++){const h=box.map(a=>(a[1]-a[0])/(n-1));best=null;
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){const x=box[0][0]+i*h[0],y=box[1][0]+j*h[1],value=fn(x,y);if(!Number.isFinite(value))throw Error("Invalid objective");if(!best||value<best.value)best={x,y,value,i,j};}
 history.push({step:h,best});box=[best.i,best.j].map((k,d)=>[box[d][0]+Math.max(0,k-1)*h[d],box[d][0]+Math.min(n-1,k+1)*h[d]]);
 }return {status:"LOCAL_2D_GRID",best,history};
}

function correlations(n,re,im,b,c){
 if(!Number.isInteger(n)||n<2||n>10||![b,c].every(k=>Number.isInteger(k)&&k>=0&&k<n-1))throw Error("Invalid lattice");vec(re);vec(im);if(re.length!==2**n||im.length!==re.length)throw Error("Shape mismatch");
 const norm=re.reduce((s,v,i)=>s+v*v+im[i]*im[i],0);if(Math.abs(norm-1)>1e-9)throw Error("Not normalized");
 const apply=(v,k)=>v.map((_,i)=>((i>>k)&1)!==((i>>(k+1))&1)?v[i^(3<<k)]:0);
 const exp=(r,i)=>re.reduce((s,v,k)=>s+v*r[k]+im[k]*i[k],0);
 const br=apply(re,b),bi=apply(im,b),cr=apply(re,c),ci=apply(im,c),a=exp(br,bi),d=exp(cr,ci),sym=br.reduce((s,v,k)=>s+v*cr[k]+bi[k]*ci[k],0);
 return {status:"SPINLESS_FOCK_BOND_SYMMETRIZED",a,b:d,symmetrized:sym,connected:sym-a*d};
}

function constrainedTomography(x,y,z){
 if(![x,y,z].every(Number.isFinite))throw Error("Invalid Pauli data");const norm=Math.hypot(x,y,z),s=norm>1?1/norm:1,r=[x*s,y*s,z*s],length=Math.hypot(...r);
 return {status:"EQUAL_WEIGHT_EUCLIDEAN_PROJECTION",bloch:r,projected:norm>1,eigenvalues:[Math.max(0,(1-length)/2),(1+length)/2],purity:(1+length*length)/2};
}

function multiFit(model,rows,osc,background){
 if(typeof model!=="function"||!Array.isArray(rows)||rows.length<3||rows.length>1000||!Array.isArray(osc)||osc.length!==2||!Number.isFinite(background)||background<=0)throw Error("Invalid oscillator fit");
 if(rows.some(r=>![r.E,r.re,r.im].every(Number.isFinite)||r.E<0)||osc.some(o=>![o.E0,o.gamma].every(Number.isFinite)||o.E0<=0||o.gamma<=0))throw Error("Invalid data");
 const y=rows.flatMap(r=>[r.re-background,r.im]),cols=osc.map(o=>rows.flatMap(r=>{const p=model(r.E,background,[{...o,f:1}]);return [p.re-background,p.im]}));
 const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),[u,v]=cols,A=dot(u,u),B=dot(u,v),C=dot(v,v),D=dot(u,y),E=dot(v,y),det=A*C-B*B;
 if(!(det>1e-12*A*C))throw Error("Collinear oscillators");
 const candidates=[[0,0],[Math.max(0,D/A),0],[0,Math.max(0,E/C)]],uncon=[(C*D-B*E)/det,(A*E-B*D)/det];if(uncon.every(a=>a>=0))candidates.push(uncon);
 const best=candidates.map(f=>({f,sse:y.reduce((s,t,i)=>s+(t-f[0]*u[i]-f[1]*v[i])**2,0)})).reduce((a,b)=>a.sse<=b.sse?a:b);return {status:"TWO_FIXED_SHAPE_NNLS",...best};
}

function anomaly(residual,sigma,rho,threshold=4){
 vec(residual,3);if(![sigma,rho,threshold].every(Number.isFinite)||sigma<=0||Math.abs(rho)>=1||threshold<=0)throw Error("Invalid screen");
 const z=residual.map((v,i)=>i?(v-rho*residual[i-1])/(sigma*Math.sqrt(1-rho*rho)):v/sigma);return {status:"INNOVATION_SCREEN_NOT_REMOVAL",flags:z.flatMap((v,i)=>Math.abs(v)>threshold?[i]:[])};
}

function gate(){return {status:"HOLD_EXPERIMENTAL_REVIEW",experimentalCertified:false,productionReady:false}}

function selfTest(model){
 const checks=[];function c(name,v,limit=1e-10){if(!Number.isFinite(v)||Math.abs(v)>limit)throw Error(name+": "+v);checks.push({name,value:v,limit})}
 const x=[0,1,2,3,4],y=x.map(t=>1.2+2.5*t),g=gls(x,y,.1,.7);c("GLS intercept",g.intercept-1.2);c("GLS slope",g.slope-2.5);c("GLS residual",g.chi2);c("GLS variance positive",g.covariance[1][1]>0?0:1,0);c("OLS reduction",gls(x,y,.1,0).covariance[1][1]-.001);
 const b=blockBootstrap([1,2,3,4,5,6,7,8],3,1000,42);c("block repeat",b.interval[0]-blockBootstrap([1,2,3,4,5,6,7,8],3,1000,42).interval[0]);c("block constant",blockBootstrap([2,2,2],2,100).interval[1]-2);c("block interval",b.interval[0]<=4.5&&b.interval[1]>=4.5?0:1,0);
 const j=joint([{x:0,y:0,chi2:0,prior:1},{x:1,y:1,chi2:0,prior:1}]);c("joint mean",j.mean[0]-.5);c("joint covariance",j.cov[0][1]-.25);c("joint correlation",j.correlation-1);c("effective cells",j.effectiveGridCells-2);
 const r=refine2((x,y)=>(x-.2345)**2+2*(y+.4567)**2,[[-1,1],[-1,1]],21,5);c("refine x",r.best.x-.2345,2e-5);c("refine y",r.best.y+.4567,2e-5);
 const re=Array(16).fill(0),im=Array(16).fill(0);for(const i of [5,6,9,10])re[i]=.5;
 const cor=correlations(4,re,im,0,2);c("product bond a",cor.a-1);c("product bond b",cor.b-1);c("product connected",cor.connected);
 const ent=Array(16).fill(0);ent[5]=Math.SQRT1_2;ent[10]=Math.SQRT1_2;const e=correlations(4,ent,im,0,2);c("correlated bond expectation",e.connected-1);c("bond self variance",correlations(4,ent,im,0,0).connected-1);
 const t=constrainedTomography(.9,.9,0);c("projected physical radius",Math.hypot(...t.bloch)-1);c("projected purity",t.purity-1);c("interior untouched",constrainedTomography(.2,.3,.4).bloch[2]-.4);
 const osc=[{E0:1.4,gamma:.1},{E0:2.1,gamma:.2}],rows=Array.from({length:41},(_,i)=>{const E=1+i*.04,p=model(E,1.5,osc.map((o,j)=>({...o,f:[.8,1.7][j]})));return {E,re:p.re,im:p.im}}),f=multiFit(model,rows,osc,1.5);c("strength 1",f.f[0]-.8);c("strength 2",f.f[1]-1.7);c("complex residual",f.sse);c("nonnegative boundary",multiFit(model,rows.map(r=>({E:r.E,re:1.5,im:0})),osc,1.5).f[0]);
 c("anomaly injected",anomaly([0,0,10,0],1,0).flags[0]-2,0);c("anomaly clean",anomaly([0,1,-1,0],1,0).flags.length,0);c("gate closed",gate().productionReady?1:0,0);
 for(const [name,fn] of [["singular GLS",()=>gls([1,1,1],[1,2,3],1,0)],["bad block",()=>blockBootstrap([1,2],3)],["bad prior",()=>joint([{x:0,y:0,chi2:0,prior:0}])],["bad bond",()=>correlations(4,re,im,3,0)],["collinear oscillator",()=>multiFit(model,rows,[osc[0],osc[0]],1.5)],["bad anomaly",()=>anomaly([1,2,3],1,1)]]){let ok=false;try{fn()}catch{ok=true}c("reject "+name,ok?0:1,0)}
 return {status:"PASS",checks,gls:g,block:b,joint:j,refinement:r.best,correlation:e,tomography:t,dielectric:f};
}
export {gls,blockBootstrap,joint,refine2,correlations,constrainedTomography,multiFit,anomaly,gate,selfTest};
