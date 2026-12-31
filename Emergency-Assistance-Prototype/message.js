// User-controlled message composer. No network requests, storage or emergency dispatch.
function composeEmergencyMessage(location, whatHappened, callback, communicationNeed){
  const clean = value => typeof value === "string" ? value.trim() : "";
  const sections = [];
  if(clean(location)) sections.push("Location: "+clean(location)+".");
  if(clean(whatHappened)) sections.push("Emergency: "+clean(whatHappened)+".");
  if(clean(communicationNeed)) sections.push("Communication need: "+clean(communicationNeed)+".");
  if(clean(callback)) sections.push("Callback number: "+clean(callback)+".");
  return sections.join(" ");
}
function selfTest(){
  const expect=(x,y)=>{if(x!==y)throw new Error("test failed")};
  expect(composeEmergencyMessage("","", "", ""), "");
  expect(composeEmergencyMessage("  10 Example St "," Need medical help ", "", "I cannot speak"),"Location: 10 Example St. Emergency: Need medical help. Communication need: I cannot speak.");
  expect(composeEmergencyMessage(null,"Person unresponsive",undefined,""),"Emergency: Person unresponsive.");
  expect(composeEmergencyMessage("A","B","555-0100","C"),"Location: A. Emergency: B. Communication need: C. Callback number: 555-0100.");
  return 4;
}
if(typeof module!=="undefined") module.exports={composeEmergencyMessage,selfTest};
