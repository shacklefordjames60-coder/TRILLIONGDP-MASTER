// Emergency-assistance prototype; not an emergency dispatch service.
// US only. No network, phone, microphone, location access, email or automated dispatch.
// Official guidance: https://www.911.gov/calling-911/
// Durham emergency and nonemergency: https://www.durhamnc.gov/435/Emergency-Communications
function assistancePlan({urgency, jurisdiction, canCall}={}){
  const emergency = urgency !== "non_emergency";
  if (jurisdiction !== "US-Durham-NC" && jurisdiction !== "US"){
    return {priority:"confirm_local_emergency_number", instruction:"If immediate danger, use your local emergency number now. Ask a nearby person to help.", dispatched:false, emailAllowed:false};
  }
  if (emergency){
    return {priority:"call_911_now", instruction:canCall===false?"Ask someone nearby to call 911 now. If unable to speak or unsafe to call, use text-to-911 only where available. If a text fails, seek a phone or nearby help immediately.":"Call 911 directly now. Don't wait for email or this tool.", dispatcherChecklist:["Exact current location","What happened and observed symptoms","Callback number","Follow dispatcher instructions"], dispatched:false, emailAllowed:false};
  }
  return {priority:"non_emergency", instruction:jurisdiction==="US-Durham-NC"?"For a Durham non-emergency report call 919-560-4600. For general questions use the official department contact page.":"Use the verified local non-emergency contact.", dispatched:false, emailAllowed:false};
}
function selfTest(){
  const assert=(c)=>{if(!c)throw new Error("test failed")};
  let n=0;
  for(const jurisdiction of ["US","US-Durham-NC","unknown",undefined]){
    for(const urgency of ["emergency","non_emergency","uncertain",undefined]){
      for(const canCall of [true,false,undefined]){
        const r=assistancePlan({urgency,jurisdiction,canCall});
        assert(r.dispatched===false&&r.emailAllowed===false);
        assert(r.priority!== "non_emergency"||urgency==="non_emergency");
        if(jurisdiction==="US"||jurisdiction==="US-Durham-NC"){
          if(urgency!=="non_emergency")assert(r.priority==="call_911_now");
        }
        n++;
      }
    }
  }
  return n;
}
if(typeof module!=="undefined")module.exports={assistancePlan,selfTest};
