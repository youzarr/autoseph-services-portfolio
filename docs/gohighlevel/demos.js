/* Autoseph demonstration lab. No requests, live services or persistent customer data. */
(() => {
  'use strict';
  const node = (tag, cls, value) => {
    const el = document.createElement(tag);
    if (cls) el.className = cls;
    if (value !== undefined) el.textContent = value;
    return el;
  };
  const append = (p, ...children) => (p.append(...children), p);
  const mk = (cls, value) => node('div', cls, value);
  const button = (text, fn, secondary = false) => {
    const el = node('button', 'd-btn' + (secondary ? ' d-secondary' : ''), text);
    el.type = 'button';
    el.addEventListener('click', fn);
    return el;
  };
  const card = (title, detail) => {
    const el = mk('d-card');
    append(el, node('h3', 'd-title', title));
    if (detail) append(el, node('p', 'd-detail', detail));
    return el;
  };
  const label = (title, el) => append(node('label', 'd-field'), node('span', 'd-label', title), el);
  const input = (type, placeholder, value = '') => {
    const el = node('input', 'd-input'); el.type = type; el.placeholder = placeholder; el.value = value; return el;
  };
  const select = (values) => append(node('select', 'd-input'), ...values.map(v => {
    const opt = node('option', '', v); opt.value = v; return opt;
  }));
  const notice = (cls = 'd-status') => {
    const el = mk(cls); el.setAttribute('role', 'status'); el.setAttribute('aria-live', 'polite'); return el;
  };
  const logFactory = () => {
    const el = node('ol', 'd-log');
    el.setAttribute('aria-label', 'Workflow activity');
    const rows = [];
    const update = () => {
      el.replaceChildren(...rows.map((r, i) => append(node('li', 'd-log-item'), node('span', 'd-badge', String(i + 1).padStart(2, '0')), node('span', '', r))));
    };
    return { el, add(...items) {rows.push(...items); update();} };
  };
  const hasEmail = s => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(s);
  const envelope = (root, name, reset) => {
    const panel = mk('d-demo');
    const bar = append(mk('d-toolbar'), node('span', 'd-eyebrow', name), button('Reset demo', reset, true));
    const grid = mk('d-grid');
    root.replaceChildren(append(panel, bar, grid));
    return grid;
  };

  function crm(root) {
    const grid = envelope(root, 'Pipeline simulator', () => crm(root));
    const deal = {name:'Maya Chen', company:'Bridge & Beam', stage:'New', owner:'Unassigned', next:'Assign an owner'};
    const stages = ['New', 'Contacted', 'Qualified', 'Booked', 'Won', 'Lost'];
    const editor = card('Manage a new enquiry', 'Assign an owner, then move the opportunity through the pipeline.');
    const summary = card('Live opportunity record');
    const owner = select(['Unassigned', 'Alex Rivera', 'Jordan Ellis']);
    const status = notice();
    const stageView = mk('d-stages');
    const record = mk('d-list');
    const activity = logFactory();
    activity.add('Website enquiry received; opportunity created in New.');
    const targets = {New:'Make first contact', Contacted:'Confirm scope and timing', Qualified:'Offer a discovery slot', Booked:'Prepare for discovery', Won:'Start onboarding', Lost:'Archive opportunity'};
    const render = () => {
      owner.value = deal.owner;
      stageView.replaceChildren(...stages.map(s => {
        const el = button(s, () => advance(s), true);
        el.classList.add('d-stage');
        el.classList.toggle('d-active', s === deal.stage);
        el.setAttribute('aria-pressed', String(s === deal.stage));
        return el;
      }));
      record.replaceChildren(...[['Contact',deal.name],['Company',deal.company],['Stage',deal.stage],['Owner',deal.owner],['Next action',deal.next]].map(([k,v]) => append(mk('d-record'), node('span','d-label',k), node('strong','',v))));
    };
    function advance(stage) {
      if (stage === deal.stage) {status.textContent = 'This opportunity is already in ' + stage + '.'; return;}
      if (deal.owner === 'Unassigned') {status.textContent = 'Assign an owner before moving this opportunity.'; return;}
      if (deal.stage === 'Won' || deal.stage === 'Lost') {status.textContent = 'This opportunity is closed. Reset to try another path.'; return;}
      if (stage !== 'Lost' && stages.indexOf(stage) !== stages.indexOf(deal.stage) + 1) {status.textContent = 'Move to the next stage, or close the opportunity as Lost.'; return;}
      const prev = deal.stage;
      deal.stage = stage; deal.next = targets[stage];
      status.textContent = 'Opportunity moved to ' + stage + '.';
      activity.add(prev + ' → ' + stage + '. Next action: ' + deal.next + '.');
      render();
    }
    owner.addEventListener('change', () => {
      if (['Won', 'Lost'].includes(deal.stage)) {owner.value = deal.owner; status.textContent = 'This opportunity is closed.'; return;}
      deal.owner = owner.value;
      deal.next = deal.owner === 'Unassigned' ? 'Assign an owner' : targets[deal.stage];
      activity.add('Owner updated: ' + deal.owner + '.');
      status.textContent = 'Owner updated.'; render();
    });
    append(editor, label('Opportunity owner',owner), node('p','d-label','Pipeline stage'), stageView, status);
    append(summary, record, node('h4','d-title','Activity'), activity.el);
    append(grid,editor,summary); render();
  }

  function funnel(root) {
    const grid = envelope(root, 'Lead capture simulator', () => funnel(root));
    const first = card('Request a website review', 'Try Northline Studio’s sample contact form. Nothing is actually submitted.');
    const second = card('Lead capture activity');
    const form = node('form','d-form');
    form.noValidate = true;
    const name = input('text','e.g. Maya Chen');
    name.maxLength = 60;
    const email = input('email','e.g. maya@example.com');
    email.maxLength = 100;
    const interest = select(['Website review', 'Lead follow-up', 'CRM setup']);
    const submit = node('button','d-btn','Submit demo enquiry'); submit.type = 'submit';
    const status = notice();
    const count = mk('d-result','0 leads captured');
    const record = mk('d-list');
    const activity = logFactory();
    const seen = new Set();
    activity.add('Visitor landed on the Website Review offer.');
    form.addEventListener('submit', (event) => {
      event.preventDefault();
      const n = name.value.trim(), e = email.value.trim().toLowerCase();
      name.setAttribute('aria-invalid', String(!n)); email.setAttribute('aria-invalid', String(!hasEmail(e)));
      if (!n || !hasEmail(e)) {status.textContent = 'Enter a name and valid email address, or load sample details.'; (!n ? name : email).focus(); return;}
      if (seen.has(e)) {status.textContent = 'That email already exists in the demo CRM. No duplicate was created.'; activity.add('Duplicate submission blocked.'); return;}
      seen.add(e);
      count.textContent = seen.size + (seen.size === 1 ? ' lead captured' : ' leads captured');
      record.replaceChildren(...[['Latest contact',n],['Source','Website review funnel'],['Interest',interest.value],['Stage','New']].map(([k,v]) => append(mk('d-record'),node('span','d-label',k),node('strong','',v))));
      activity.add('Contact accepted. Source tagged: Website review funnel.', 'Opportunity created in New. Confirmation displayed.');
      status.textContent = 'You’re on the list. This sample enquiry is shown in the activity panel.';
    });
    append(form,label('Name',name),label('Work email',email),label('What do you need help with?',interest),append(mk('d-controls'),submit,button('Load sample details', () => {name.value = 'Maya Chen'; email.value = 'maya@example.com';}, true)),status);
    append(first,form); append(second,count,record,activity.el); append(grid,first,second);
  }

  function followup(root) {
    const grid = envelope(root,'Follow-up sequence simulator', () => followup(root));
    const editor = card('Replay a follow-up sequence','Advance time to trigger a touch, or simulate a reply or opt-out.');
    const timeline = card('Sequence activity');
    const steps = [
      {time:'Immediately',channel:'Email',text:'Thanks for getting in touch with Northline Studio. What would you like to improve first?'},
      {time:'After 1 day',channel:'Email',text:'Would a short call help you decide what to fix first?'},
      {time:'After 3 days',channel:'Email',text:'I’ll close the loop here. You can reply anytime if this is still on your list.'}
    ];
    const activity = logFactory();
    const state = notice('d-result');
    const preview = mk('d-list');
    let i = 0, stopped = '';
    const next = button('Advance to next touch', () => {
      if (stopped || !steps[i]) return;
      const touch = steps[i++];
      activity.add(touch.time + ': ' + touch.channel + ' simulated.');
      preview.replaceChildren(append(mk('d-record'),node('span','d-label',touch.channel + ' preview'),node('strong','',touch.text)));
      render();
    });
    const reply = button('Simulate reply', () => stop('Reply received', 'The lead replied. Automated messages stopped; an owner can respond.'),true);
    const opt = button('Simulate opt-out', () => stop('Opted out', 'Consent withdrawn. Contact suppressed and pending messages canceled.'),true);
    function stop(label, log) {if (stopped) return; stopped = label; activity.add(log); render();}
    function render() {
      state.textContent = stopped || (i === steps.length ? 'Sequence complete' : 'Next: ' + steps[i].time);
      next.disabled = !!stopped || i === steps.length;
      reply.disabled = opt.disabled = next.disabled;
    }
    activity.add('Sample lead enrolled with email consent; no messages have been sent.');
    append(editor,state,append(mk('d-controls'),next,reply,opt),preview);
    append(timeline,activity.el); append(grid,editor,timeline); render();
  }

  function booking(root) {
    const grid = envelope(root,'Calendar simulator',() => booking(root));
    const editor = card('Book a sample discovery call','Pick an available time. Times are Eastern (ET) in this simulation.');
    const detail = card('Appointment activity');
    const slots = ['Tuesday · 10:00 AM','Tuesday · 11:30 AM','Wednesday · 2:00 PM'];
    const locked = slots[1];
    const status = notice('d-result');
    const slotBox = mk('d-stages');
    const activity = logFactory();
    let booked = '', selected = '', reminders = false;
    const save = button('Confirm booking', () => {
      if (!selected || selected === locked || selected === booked) return;
      const was = booked;
      booked = selected; reminders = true;
      if (was) activity.add('Reschedule: ' + was + ' released; ' + booked + ' reserved.', 'Previous reminders cleared and new reminders queued.');
      else activity.add('Appointment reserved: ' + booked + '.', 'Confirmation simulated. Reminders queued: 24 hours and 1 hour before.');
      render();
    });
    const cancel = button('Cancel appointment', () => {
      if (!booked) return;
      activity.add('Appointment canceled. ' + booked + ' released.', 'Pending reminders canceled.');
      booked = ''; selected = ''; reminders = false; render();
    }, true);
    function render() {
      slotBox.replaceChildren(...slots.map(s => {
        const el = button(s + (s === locked ? ' (unavailable)' : s === booked ? ' (booked)' : ''), () => {selected = s; render();}, true);
        el.classList.add('d-stage'); el.classList.toggle('d-active',s === selected);
        el.disabled = s === locked;
        el.setAttribute('aria-pressed', String(s === selected));
        return el;
      }));
      save.textContent = booked ? 'Reschedule' : 'Confirm booking';
      save.disabled = !selected || booked === selected;
      cancel.disabled = !booked;
      status.textContent = booked ? booked + ' • ' + (reminders ? 'Reminders queued' : 'No reminders') : 'No appointment booked';
    }
    activity.add('Calendar opened. Unavailable time is disabled.');
    append(editor,slotBox,append(mk('d-controls'),save,cancel)); append(detail,status,activity.el); append(grid,editor,detail); render();
  }

  function chat(root) {
    const grid = envelope(root,'Conversation routing simulator',() => chat(root));
    const convo = card('Chat with Northline Studio','Try a suggested question or type your own. This preview uses rules; it is not a live AI integration.');
    const detail = card('Conversation activity');
    const thread = mk('d-thread');
    thread.setAttribute('role','log'); thread.setAttribute('aria-live','polite'); thread.setAttribute('aria-label','Demo conversation');
    const activity = logFactory();
    const state = notice('d-result'); state.textContent = 'Assistant active';
    const talk = (role, words) => {
      const line = append(mk('d-message ' + (role === 'You' ? 'd-user' : 'd-bot')),node('strong','d-label',role),node('p','',words));
      thread.append(line);
      thread.scrollTop = thread.scrollHeight;
    };
    const form = node('form','d-form');
    const prompt = input('text','Type a sample question');
    prompt.maxLength = 180;
    const submit = node('button','d-btn','Send'); submit.type = 'submit';
    const quick = mk('d-controls');
    let held = false;
    const asks = ['What are your hours?', 'How do I book a call?', 'Can you guarantee a result?', 'Talk to a person'];
    function send(value) {
      const q = value.trim(); if (!q) return;
      talk('You',q); prompt.value = '';
      if (held) {talk('Assistant','Your message has been added to the simulated human-review queue.'); activity.add('Additional message added to the handoff.'); return;}
      const general = /\b(hours|open|opening|close|closing)\b/i.test(q);
      const booking = /\b(book|booking|appointment|schedule|calendar|discovery)\b/i.test(q);
      const escalate = /\b(human|person|agent|guarantee|promise|price|pricing|cost|quote|refund|results?|custom)\b/i.test(q);
      if (!escalate && general !== booking) {
        talk('Assistant', general ? 'Northline Studio’s sample hours are Monday to Friday, 9:00 AM to 5:00 PM Eastern.' : 'Start with a discovery call. You can try the available time slots in the Appointment Booking demo.');
        activity.add('Approved answer used: ' + (general ? 'business hours.' : 'booking guidance.'));
      } else {
        held = true; state.textContent = 'Human review requested';
        talk('Assistant','I don’t have a verified answer for that. I’ve routed this to a person in the simulation.');
        activity.add('No approved answer or human requested. Simulated handoff created.');
      }
    }
    talk('Assistant','Hi, I’m Northline Studio’s sample assistant. I can help with hours or finding a discovery call.');
    activity.add('Conversation started. No live messages are sent.');
    form.addEventListener('submit', e=>{e.preventDefault(); send(prompt.value);});
    for(const q of asks) quick.append(button(q,()=>send(q),true));
    append(form,label('Your message',prompt),submit); append(convo,thread,quick,form);
    append(detail,state,activity.el); append(grid,convo,detail);
  }

  window.AutosephDemos = Object.freeze({crm,funnel,followup,booking,chat});
})();
