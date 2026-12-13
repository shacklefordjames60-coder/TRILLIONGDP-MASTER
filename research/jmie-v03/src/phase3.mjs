// JShackleford JMIE Phase III — standalone mathematical research utilities.
const abs=x=>x<0n?-x:x;
function integer(x){if(typeof x!=='bigint'||abs(x)>=2n**4096n)throw new RangeError('bounded bigint required');return x;}
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;}
export function rational(n,d=1n){integer(n);integer(d);if(!d)throw new RangeError('zero denominator');if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return Object.freeze({n:n/g,d:d/g});}
const q=x=>rational(x.n,x.d);
export function addQ(a,b){a=q(a);b=q(b);return rational(a.n*b.d+b.n*a.d,a.d*b.d);}
export function mulQ(a,b){a=q(a);b=q(b);return rational(a.n*b.n,a.d*b.d);}
function subQ(a,b){return addQ(a,rational(-b.n,b.d));}
function divQ(a,b){return mulQ(a,rational(b.d,b.n));}
function cmp(a,b){return a.n*b.d-b.n*a.d;}
function dense(a,max){if(!Array.isArray(a)||a.length<1||a.length>max||Object.keys(a).length!==a.length||Array.from({length:a.length},(_,i)=>i).some(i=>!Object.hasOwn(a,i)))throw new RangeError('array bounds');return a;}
// Exact symmetric elimination: a zero diagonal requires a zero remaining row.
export function psd(matrix){const m=dense(matrix,24).map(r=>dense(r,24).map(x=>rational(x)));const n=m.length;if(m.some(r=>r.length!==n))throw new RangeError('square matrix required');for(let i=0;i<n;i++)for(let j=0;j<i;j++)if(cmp(m[i][j],m[j][i]))throw new RangeError('symmetric matrix required');for(let k=0;k<n;k++){const p=m[k][k];if(p.n<0n)return {status:'NOT_PSD',pivot:k};if(!p.n){if(m[k].slice(k+1).some(x=>x.n!==0n))return {status:'NOT_PSD',pivot:k};continue;}for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++)m[i][j]=subQ(m[i][j],divQ(mulQ(m[i][k],m[k][j]),p));}return {status:'PSD',method:'EXACT_SCHUR_COMPLEMENT'};}
// Descriptive DFT, not a certified spectral enclosure.
export function dft(samples){const x=dense(samples,256);if(x.some(v=>typeof v!=='number'||!Number.isFinite(v)||Math.abs(v)>1e100))throw new RangeError('invalid samples');return x.map((_,k)=>{let re=0,im=0;for(let t=0;t<x.length;t++){const a=2*Math.PI*k*t/x.length;re+=x[t]*Math.cos(a);im-=x[t]*Math.sin(a);}return {re,im,power:(re*re+im*im)/x.length**2};});}
// Enumerate all fixed-size label allocations under exchangeability.
export function permutationTest(a,b){a=dense(a,16).map(integer);b=dense(b,16).map(integer);const x=[...a,...b],n=x.length,k=a.length;if(n>16)throw new RangeError('exact enumeration limit');const total=x.reduce((s,v)=>s+v,0n),stat=s=>abs(BigInt(n)*s-BigInt(k)*total),obs=stat(a.reduce((s,v)=>s+v,0n));let trials=0n,extreme=0n;function visit(i,left,s){if(!left){trials++;if(stat(s)>=obs)extreme++;return;}for(let j=i;j<=n-left;j++)visit(j+1,left-1,s+x[j]);}visit(0,k,0n);return {p:rational(extreme,trials),trials,extreme,assumption:'EXCHANGEABLE_LABELS',causalClaim:false};}
export function holm(values,alpha=rational(1n,20n)){alpha=q(alpha);const one=rational(1n),zero=rational(0n);const valid=p=>cmp(p,zero)>=0n&&cmp(p,one)<=0n;if(!valid(alpha))throw new RangeError('alpha');const sorted=dense(values,256).map((p,i)=>({p:q(p),i}));if(sorted.some(x=>!valid(x.p)))throw new RangeError('p value');sorted.sort((a,b)=>cmp(a.p,b.p)<0n?-1:cmp(a.p,b.p)>0n?1:a.i-b.i);let prior=zero;const out=Array(sorted.length);sorted.forEach(({p,i},j)=>{let adj=mulQ(p,rational(BigInt(sorted.length-j)));if(cmp(adj,one)>0n)adj=one;if(cmp(adj,prior)<0n)adj=prior;prior=adj;out[i]={adjusted:adj,reject:cmp(adj,alpha)<=0n};});return out;}
// Binary hypothesis posterior envelope, conditional on supplied endpoint bounds.
export function posteriorBounds(prior,lr){const p=prior.map(q),r=lr.map(q),one=rational(1n),zero=rational(0n);if(p.length!==2||r.length!==2||cmp(p[0],zero)<0n||cmp(p[1],one)>0n||cmp(p[0],p[1])>0n||cmp(r[0],zero)<0n||cmp(r[0],r[1])>0n)throw new RangeError('invalid bounds');const f=(a,b)=>{const w=mulQ(a,b),d=addQ(subQ(one,a),w);return d.n?divQ(w,d):null;};const lo=f(p[0],r[0]),hi=f(p[1],r[1]);if(!lo||!hi||(cmp(p[1],one)===0n&&r[0].n===0n))return {status:'INDETERMINATE'};return {status:'MODEL_CONDITIONAL',lo,hi};}
export function intervalConflict(a,b){a=a.map(integer);b=b.map(integer);if(a.length!==2||b.length!==2||a[0]>a[1]||b[0]>b[1])throw new RangeError('invalid interval');return {status:a[1]<b[0]||b[1]<a[0]?'DISJOINT':'OVERLAP',truthEstablished:false};}
