const assert = require('node:assert/strict');
class Element {
  constructor(tag) {Object.assign(this, {tag, cls:'', text:'', children:[], attrs:{}, handlers:{}, value:'', disabled:false});
    this.classList = {add: c => this.classList.toggle(c,true), toggle: (c,b) => {const uniq=new Set(this.className.split(/\s+/).filter(Boolean)); if(b)uniq.add(c);else uniq.delete(c);this.className=[...uniq].join(' ');}};
  }
  setAttribute(k,v) {this.attrs[k]=v;}
  addEventListener(k,h) {this.handlers[k]=h;}
  append(...c) {this.children.push(...c);}
  replaceChildren(...c) {this.children=c;this.text='';}
  set textContent(t) {this.text=String(t);this.children=[];}
  get textContent() {return this.text+this.children.map(e=>e.textContent).join('');}
  focus() {this.focused=true;}
  fire(k) {if(!this.disabled) this.handlers[k]?.({preventDefault(){}});}
}
global.document={createElement: tag=>new Element(tag)};
global.window={};
global.fetch=()=>{throw Error('network call prohibited')};
require('../dist/demos.js');
const demos=window.AutosephDemos;
const run=(name)=>{
 const root=new Element('div'); demos[name](root); return root;
};
function nodes(e,fn){return [e,...e.children.flatMap(c=>nodes(c,fn))].filter(fn);}
const control=(r,label)=>{const b=nodes(r,e=>e.tag==='button'&&e.textContent===label)[0]; assert.ok(b,' missing '+label);return b;};
const click=(r,label)=>control(r,label).fire('click');
const value=(r,tag,idx=0)=>nodes(r,e=>e.tag===tag)[idx];
const has=(r,s)=>assert.ok(r.textContent.includes(s), 'Missing: '+s);
const no=(r,s)=>assert.ok(!r.textContent.includes(s), 'Unexpected: '+s);

const crm=run('crm');
click(crm,'Contacted'); has(crm,'Assign an owner before moving');
const owner=value(crm,'select'); owner.value='Alex Rivera'; owner.fire('change');
click(crm,'Qualified'); has(crm,'Move to the next stage');
['Contacted','Qualified','Booked','Won'].forEach(s=>click(crm,s)); has(crm,'Start onboarding');
click(crm,'Lost'); has(crm,'This opportunity is closed.');
click(crm,'Reset demo'); has(crm,'Unassigned'); no(crm,'Start onboarding');

const funnel=run('funnel');
const form=value(funnel,'form'); form.fire('submit'); has(funnel,'Enter a name and valid email');
click(funnel,'Load sample details'); form.fire('submit'); has(funnel,'1 lead captured');
form.fire('submit'); has(funnel,'No duplicate was created.');
const raw='<img src=x onerror=alert(1)>';value(funnel,'input').value=raw; value(funnel,'input',1).value='sample@example.com';
form.fire('submit'); has(funnel,'2 leads captured'); has(funnel,raw);
assert.strictEqual(nodes(funnel,e=>e.tag==='img').length,0);
click(funnel,'Reset demo'); has(funnel,'0 leads captured');

const followup=run('followup');
click(followup,'Advance to next touch'); has(followup,'Immediately: Email simulated.');
click(followup,'Simulate reply'); has(followup,'Reply received'); assert.equal(control(followup,'Advance to next touch').disabled,true);
click(followup,'Reset demo'); click(followup,'Simulate opt-out'); has(followup,'pending messages canceled');
click(followup,'Reset demo'); for(let i=0;i<3;i++) click(followup,'Advance to next touch'); has(followup,'Sequence complete');

const booking=run('booking');
assert.equal(control(booking,'Tuesday · 11:30 AM (unavailable)').disabled,true);
assert.equal(control(booking,'Confirm booking').disabled,true);
click(booking,'Tuesday · 10:00 AM'); click(booking,'Confirm booking'); has(booking,'Reminders queued');
click(booking,'Wednesday · 2:00 PM'); click(booking,'Reschedule'); has(booking,'released; Wednesday · 2:00 PM reserved');
click(booking,'Cancel appointment'); has(booking,'Pending reminders canceled'); has(booking,'No appointment booked');
click(booking,'Tuesday · 10:00 AM'); click(booking,'Confirm booking'); has(booking,'Reminders queued');

const chat=run('chat');
click(chat,'What are your hours?'); has(chat,'Approved answer used: business hours');
click(chat,'How do I book a call?'); has(chat,'Approved answer used: booking guidance');
click(chat,'Can you guarantee a result?'); has(chat,'Human review requested');
click(chat,'What are your hours?'); has(chat,'Additional message added to the handoff');
click(chat,'Reset demo');
value(chat,'input').value=raw; value(chat,'form').fire('submit'); has(chat,'Human review requested'); has(chat,raw);
assert.strictEqual(nodes(chat,e=>e.tag==='img').length,0);
console.log('All workflow interaction checks passed (5 demos; browser-free DOM test).');
