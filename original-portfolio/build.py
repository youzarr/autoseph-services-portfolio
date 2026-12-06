from pathlib import Path
from html import escape
from PIL import Image, ImageDraw, ImageFont
p=Path('dist')
entries=[
('crm','CRM & Sales Pipeline','Every lead has an owner and a next step.','A new enquiry arrives. Who picks it up, where does it sit, and what should happen next?','In the CRM demo, assign a lead, move it through the pipeline, and inspect the activity trail.','Lead ownership','Pipeline stages','Activity history','Assign the lead, then move it to Qualified. Verify that the owner and stage remain visible and that the change is logged.','GoHighLevel pipeline, opportunity stages, owner assignment rules, tags and a handover checklist.','#5fe6c1',['New','Contacted','Qualified','Booked']),
('funnel','Sales Funnel','Give every campaign one clear next step.','Visitors arrive from a campaign but leave without making an enquiry or revealing what they need.','Try the lead form with demo details and see how a valid submission appears in a simulated lead view.','Offer page','Form validation','Source tracking','Try an invalid email first. Correct it, submit a demo enquiry, and check the captured record.','GoHighLevel funnel page, lead form, source fields, confirmation view and a submission test before launch.','#b6a1ff',['Offer','Form','Validate','Capture']),
('followup','Automated Lead Follow-Up','Follow up on time, and know when to stop.','Manual reminders are missed, but the wrong automation keeps sending even after a reply.','Simulate the next follow-up step, then compare a reply or opt-out with the no-response path.','Follow-up steps','Reply handling','Opt-out stop','Start a sequence, simulate a reply or opt-out, then advance time and verify that no further outreach is sent.','GoHighLevel workflow, approved messages, timing rules, reply stop conditions and opt-out handling.','#ffb784',['Trigger','Send','Wait','Check']),
('booking','Appointment Booking & Reminders','Keep bookings and reminders in sync.','When appointments move or are cancelled, old reminders can leave the client and the team confused.','Book using a sample slot, then reschedule or cancel to see how the reminder queue changes.','Slot selection','Reminder queue','Reschedule & cancel','Book a slot, reschedule it, then cancel. Confirm the previous reminders are replaced or removed.','GoHighLevel calendar, timezone and availability settings, booking forms, reminder workflows and cancellation tests.','#80b7ff',['Select','Book','Remind','Update']),
('chat','AI Chatbot Agent','Answer what you know. Route what you don’t.','A prospect sends a question after hours. An unbounded chatbot can confidently guess at answers.','Try a supported FAQ and ask about an unconfirmed price or availability to see the human handoff.','Approved answers','Safe fallback','Human handoff','Ask for business hours, then ask for a guaranteed price. Verify the difference between an answer and a handoff.','GoHighLevel Conversation AI setup, approved knowledge, handoff rules and a written conversation test set.','#ff9cba',['Ask','Match','Answer','Route'])]
def header(base=''):
 return f'<header><div class="wrap nav"><a href="{base}index.html" class="logo"><i aria-hidden="true"></i>AUTOSEPH</a><span>GoHighLevel Systems Portfolio</span></div></header>'
def base(title,body,depth='',js=''):
 return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>{escape(title)} | Autoseph</title><link rel="stylesheet" href="{depth}style.css"></head><body>{header(depth)}<main>{body}</main><footer><div class="wrap"><b>AUTOSEPH</b><span>Independent portfolio. Not affiliated with HighLevel.</span></div></footer>{js}</body></html>'
fonts='/usr/share/fonts/truetype/dejavu/'
def font(size,b=True):return ImageFont.truetype(fonts+('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),size)
def cover(e):
 k,t,_,*_=e; accent=e[-2]; steps=e[-1]
 im=Image.new('RGB',(1600,1200),'#10152b'); d=ImageDraw.Draw(im)
 for i in range(19):
  d.ellipse((770+i*24,-400+i*23,2100-i*14,920-i*15),outline='#222a49',width=2)
 d.rounded_rectangle((64,56,104,96),12,fill=accent)
 d.text((122,60),'AUTOSEPH',font=font(31),fill='#ffffff')
 d.text((64,173),'GOHIGHLEVEL SYSTEMS   /   PORTFOLIO',font=font(26),fill=accent)
 words=t.split(); lines=['']
 for w in words:
  s=(lines[-1]+' '+w).strip()
  if d.textlength(s,font=font(85))>1300:lines.append(w)
  else:lines[-1]=s
 for i,line in enumerate(lines):d.text((60,264+103*i),line,font=font(85),fill='#ffffff')
 d.text((64,580),'INTERACTIVE WORKFLOW DEMONSTRATION',font=font(26),fill='#aebada')
 for j,label in enumerate(steps):
  x=65+j*371
  d.rounded_rectangle((x,725,x+335,1000),25,fill='#1c2441',outline='#343f66',width=2)
  d.ellipse((x+28,761,x+47,780),fill=accent)
  d.text((x+27,858),label,font=font(37),fill='#ffffff')
 d.text((65,1092),'SAMPLE DATA  /  NORTHLINE STUDIO',font=font(22),fill='#aebada')
 im.save(p/'covers'/f'{k}.png',optimize=True)
(p/'covers').mkdir(exist_ok=True)
cards=[]
for k,t,h,problem,approach,f1,f2,f3,qa,client,accent,steps in entries:
 cover((k,t,h,problem,approach,f1,f2,f3,qa,client,accent,steps))
 cards.append(f'<article class="tile" style="--a:{accent}"><img src="covers/{k}.png" alt="" width="1600" height="1200"><div><h2>{t}</h2><p>{h}</p><a class="link" href="{k}/index.html">View portfolio <span class="sr">for {t}</span></a></div></article>')
 section=f'<div class="wrap case" style="--a:{accent}"><a class="back" href="../index.html">All portfolios</a><div class="intro"><section><p class="eyebrow">AUTOSEPH PORTFOLIO / {t.upper()}</p><h1>{h}</h1><p class="lede">{problem}</p><div class="chips"><span>{f1}</span><span>{f2}</span><span>{f3}</span></div><a class="button" href="#demo">Try this demo</a></section><img class="hero-art" src="../covers/{k}.png" alt="{escape(t)} portfolio cover" width="1600" height="1200"></div><section id="demo" class="demo-block"><p class="eyebrow">INTERACTIVE DEMO</p><h2>{t}</h2><p>{approach}</p><p class="note">Northline Studio is fictional. This browser simulation uses sample data and does not connect to a live GoHighLevel account.</p><noscript>Enable JavaScript to try the demo.</noscript><div id="mount"></div></section><div class="details"><section><p class="eyebrow">WHAT TO CHECK</p><h2>Hands-on test</h2><p>{qa}</p></section><section><p class="eyebrow">CLIENT IMPLEMENTATION</p><h2>What I would build</h2><p>{client}</p></section></div></div>'
 (p/k).mkdir(exist_ok=True)
 (p/k/'index.html').write_text(base(t,section,'../',f'<script src="../demos.js"></script><script>window.AutosephDemos.{k}(document.getElementById("mount"));</script>'))
(p/'index.html').write_text(base('Systems portfolio','<section class="wrap home"><p class="eyebrow">FIVE WORKFLOWS YOU CAN TRY</p><h1>From first enquiry to booked appointment.</h1><p class="lede">Explore how Autoseph designs GoHighLevel systems for service teams. Each portfolio is a separate, hands-on demonstration with a fictional business.</p><div class="tiles">'+''.join(cards)+'</div></section>'))
