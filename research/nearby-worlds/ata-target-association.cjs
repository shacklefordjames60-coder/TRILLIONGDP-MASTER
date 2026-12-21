'use strict';
const assert=require('node:assert/strict');
const rad=Math.PI/180;
const arc=(a,b)=>{
  const vec=([ra,d])=>[Math.cos(d*rad)*Math.cos(ra*rad),Math.cos(d*rad)*Math.sin(ra*rad),Math.sin(d*rad)];
  const [x,y,z]=vec(a),[i,j,k]=vec(b);
  return Math.atan2(Math.hypot(y*k-z*j,z*i-x*k,x*j-y*i),x*i+y*j+z*k)/rad;
};
const coord=x=>Array.isArray(x)&&x.length===2&&x.every(Number.isFinite)&&x[0]>=0&&x[0]<360&&Math.abs(x[1])<=90;
function positionRelation(m) {
  if(!m || m.pointingVerified!==true || m.timeAligned!==true ||
     !coord(m.pointing) || !coord(m.transmitter) ||
     !Number.isFinite(m.radiusDeg) || m.radiusDeg<=0 || m.radiusDeg>180 ||
     !Number.isFinite(m.totalErrorDeg) || m.totalErrorDeg<0 || m.totalErrorDeg>180) return 'unknown';
  const d=arc(m.pointing,m.transmitter);
  if(d+m.totalErrorDeg<m.radiusDeg)return 'inside-main-beam';
  if(Math.max(0,d-m.totalErrorDeg)>m.radiusDeg)return 'outside-main-beam';
  return 'uncertain-boundary';
}
// "knownTrackMatch" requires a time-matched comparison, not frequency alone.
// A known-track association is a triage label, not proof of transmitter identity.
function triage(x) {
  if(x.knownTrackMatch===true&&x.positionRelation==='outside-main-beam')return 'hold-off-target-human-alternative';
  if(x.knownTrackMatch===true&&x.positionRelation==='inside-main-beam')return 'known-source-control';
  if(x.directionalEvidence===true&&x.observationIndependent===true&&x.knownTrackMatch===false)return 'expert-review-only';
  return 'unresolved';
}
function exampleThreshold(dot,attenuation){
  if(!Number.isFinite(dot)||dot<0||dot>1||!Number.isFinite(attenuation)||attenuation<=0)return null;
  return 0.9*attenuation*Math.cbrt(dot-0.05);
}
function replay(){
  const ref='https://arxiv.org/html/2409.08313v1#S3.F7';
  const examples=[
    {name:'Emirates Hope',dot:0.99,ratio:5.69,position:'inside-main-beam',want:'known-source-control'},
    {name:'Mars Odyssey',dot:0.76,ratio:9.72,position:'inside-main-beam',want:'known-source-control'},
    {name:'STEREO-A',dot:0.70,ratio:4.20,position:'outside-main-beam',want:'hold-off-target-human-alternative'}
  ].map(e=>{
    // Labels and positions are the authors' interpretations, not independently queried ephemerides.
    const cut=exampleThreshold(e.dot,4);
    assert.equal(e.ratio>cut,true);
    const state=triage({knownTrackMatch:true,positionRelation:e.position,directionalEvidence:true});
    assert.equal(state,e.want);
    return {name:e.name,figure:ref,ratio:e.ratio,publishedCutoffAtDot:Number(cut.toFixed(3)),disposition:state};
  });
  const base={pointing:[359.9,0],transmitter:[0.1,0],radiusDeg:0.3,totalErrorDeg:0.05,pointingVerified:true,timeAligned:true};
  assert.equal(positionRelation(base),'inside-main-beam');
  assert.equal(positionRelation({...base,radiusDeg:0.1}),'outside-main-beam');
  assert.equal(positionRelation({...base,radiusDeg:0.2}),'uncertain-boundary');
  assert.equal(positionRelation({...base,timeAligned:false}),'unknown');
  assert.equal(positionRelation({...base,pointingVerified:false}),'unknown');
  assert.equal(positionRelation({...base,transmitter:[180,91]}),'unknown');
  assert.equal(positionRelation({...base,pointing:[0,90],transmitter:[180,90]}),'inside-main-beam');
  assert.equal(triage({knownTrackMatch:false,directionalEvidence:true}), 'unresolved');
  assert.equal(triage({knownTrackMatch:undefined,directionalEvidence:true,observationIndependent:true}), 'unresolved');
  assert.equal(triage({knownTrackMatch:false,directionalEvidence:true,observationIndependent:true}), 'expert-review-only');
  return {examples,fixedSyntheticChecks:10,rawDataReplayed:false,ephemeridesRecomputed:false};
}
if(require.main===module)console.log(JSON.stringify(replay(),null,2));
module.exports={positionRelation,triage,replay};
