"""Build the single-scroll home from the existing official product assets."""
from pathlib import Path
from html import escape as esc
from urllib.parse import urlparse
import json, re
from PIL import Image

DIST=Path('dist')
meta=json.loads((DIST/'product/sources.json').read_text())
config=Path('portfolio-contact.json')
contact_data=json.loads(config.read_text()) if config.exists() else {}
def contact(kind):
    v=contact_data.get(kind,'').strip()
    p=urlparse(v)
    if kind=='booking' and p.scheme=='https' and p.netloc in ('cal.com','www.cal.com','calendly.com','www.calendly.com') and p.path.strip('/'):return v
    if kind=='email' and re.fullmatch(r'[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+',v):return 'mailto:'+v
    return ''
def profile_link(kind):
    v=contact_data.get(kind,'').strip()
    p=urlparse(v)
    hosts={
        'linkedin':{'linkedin.com','www.linkedin.com','ma.linkedin.com','fr.linkedin.com'},
        'upwork':{'upwork.com','www.upwork.com'},
    }
    if p.scheme!='https' or p.netloc not in hosts.get(kind,set()) or p.username or p.password:
        return ''
    if kind=='linkedin' and not p.path.startswith('/in/'):
        return ''
    if kind=='upwork' and not p.path.startswith('/freelancers/~'):
        return ''
    return v
booking=contact('booking')
email=contact('email')
linkedin=profile_link('linkedin')
upwork=profile_link('upwork')
profile_links=''
if linkedin or upwork:
    profile_links='<nav class="profile-links" aria-label="Professional profiles">'
    if linkedin:profile_links+=f'<a href="{esc(linkedin)}">LinkedIn profile</a>'
    if upwork:profile_links+=f'<a href="{esc(upwork)}">Upwork profile</a>'
    profile_links+='</nav>'
rows=[
 ('crm','GoHighLevel CRM & Sales Pipeline','Give every enquiry an owner.','Leads arrive from different places and no one knows who should follow up.','Capture the source, assign an owner and move the opportunity as the conversation progresses.','A pipeline with clear stages, a visible owner and an activity history.','Opportunity board','lead arrives|owner assigned|next step recorded'),
 ('funnel','Sales Funnels','Give the campaign one clear goal.','Visitors land on a page but leave without taking the next step.','Send visitors to one focused offer, validate their details and show a confirmation.','A landing page, enquiry form, confirmation page and lead source.','Funnel builder','offer page|lead form|confirmation'),
 ('followup','Automated Lead Follow-Up','Follow up before the lead goes cold.','Good leads get missed when follow-up depends on someone remembering.','Start a sequence after an enquiry. End it when the prospect replies or opts out.','An example sequence with message timing, a response check and stop conditions.','Workflow builder','enquiry captured|first response|stop on reply'),
 ('booking','Appointment Booking & Reminders','Make the appointment easy to keep.','Manual scheduling creates back-and-forth, and moved appointments leave stale reminders.','Let prospects choose a slot, then update reminders when they reschedule or cancel.','A booking flow, confirmation and a reminder queue.','Calendar setup','pick a slot|confirm|update reminders'),
 ('chat','AI Chatbot Agent','Answer what you know. Route the rest.','People ask the same questions after hours, but some answers need a real person.','Use your approved FAQs and hand off questions the bot can’t verify.','An example chat with approved answers, a fallback and human handoff.','Conversation AI','visitor asks|check approved FAQ|answer or hand off'),
]
def src(key):
    m=meta[key];return m.get('article') or m.get('article_url')
def img(key):
    img=f'product/{key}.webp'
    with Image.open(DIST/img) as im:w,h=im.size
    return f'<img src="{img}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{esc(meta[key]["alt"])}">'
def atmos():
    return '<div class="emberfield" aria-hidden="true">'+''.join(f'<i style="--x:{(i*53+6)%100}%;--y:{(i*71+19)%100}%;--size:{i%3+1}px;--opacity:{(i%6+2)/17:.2f}"></i>' for i in range(36))+'</div>'
def logo():
    return '<svg class="brand-mark" viewBox="0 0 40 40" aria-hidden="true"><path d="M4 32 18 6h5l13 26h-7l-3-6H14l-3 6Zm13-12h6l-3-7Z" fill="currentColor"/><path d="M14 34h12" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
ambient="""<div class="atmosphere" aria-hidden="true"><div class="atmosphere-veils"><i></i><i></i></div><svg class="atmosphere-contours" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice" focusable="false"><defs><linearGradient id="contour-ink"><stop stop-color="#f48374" stop-opacity=".77"/><stop offset=".69" stop-color="#ad425f" stop-opacity=".32"/><stop offset="1" stop-color="#713055" stop-opacity="0"/></linearGradient></defs><g fill="none" stroke="url(#contour-ink)"><path d="M-250 810C100 770 234 572 363 411 507 231 671 194 935 182s487-19 776-210"/><path d="M-250 845C102 812 248 624 391 452 533 282 677 230 945 223s495-40 767-197"/><path d="M-280 886C87 857 260 677 417 491 545 338 691 272 954 265s497-46 751-187"/><path d="M-260 929C90 901 290 711 446 528 579 372 721 313 969 305s494-52 744-180"/><path d="M-275 970C90 945 307 752 472 568 618 406 745 351 989 343s502-54 741-169"/><path d="M-280 1014C105 994 325 787 499 609 646 457 763 390 1006 384s494-69 702-159"/><path d="M-275 1057C112 1025 354 831 526 644 687 469 796 430 1024 423s482-54 695-155"/></g></svg><div class="atmosphere-grain"></div></div>"""
hero=f'''
<section class="hero scene" id="top" aria-labelledby="hero-title">
{atmos()}
<div class="wrap hero-inner">
 <div class="hero-copy"><p class="eyebrow"><span></span> YOUSSEF / GOHIGHLEVEL AUTOMATION SPECIALIST</p>
 <h1 id="hero-title">From first enquiry to <em>booked call.</em></h1>
 <p>I build practical GoHighLevel systems for service businesses, so leads have a clear next step and your team knows what to do next.</p>
 <div class="actions"><a class="cta" href="{esc(booking) if booking else "#contact"}">{"Book a discovery call" if booking else "Get in touch"}</a><a class="text-link" href="#services">Explore the portfolio</a></div></div>
 <div class="hero-art" data-scene="capture">
  <div class="instrument-bar" aria-hidden="true"><span>AI AUTOSEPH</span><span>01 / SYSTEM MAP</span></div>
  <div class="hero-stage" aria-hidden="true">
  <svg class="hero-geometry" viewBox="0 0 660 570" focusable="false">
    <defs>
      <linearGradient id="metal" x2="1" y2="1"><stop stop-color="#1d1017"/><stop offset=".34" stop-color="#6d2639"/><stop offset=".56" stop-color="#321422"/><stop offset=".79" stop-color="#190d15"/><stop offset="1" stop-color="#090609"/></linearGradient>
      <linearGradient id="blade" x2="1" y2=".45"><stop stop-color="#ed5048"/><stop offset=".43" stop-color="#791722"/><stop offset="1" stop-color="#170a10"/></linearGradient>
      <linearGradient id="beam"><stop stop-color="#6d1324" stop-opacity=".15"/><stop offset=".52" stop-color="#ff7061"/><stop offset=".83" stop-color="#fa3029"/><stop offset="1" stop-color="#372030" stop-opacity=".2"/></linearGradient>
      <clipPath id="metal-silhouette"><path d="M130 448 273 99h91L220 448Z M366 98l149 350h-89L284 98Z M297 336h109l25 52H274Z"/></clipPath>
      <linearGradient id="moving-light"><stop stop-color="#ff644f" stop-opacity="0"/><stop offset=".44" stop-color="#f35b58" stop-opacity=".18"/><stop offset=".55" stop-color="#ffc2a0" stop-opacity=".74"/><stop offset=".67" stop-color="#f96a72" stop-opacity=".28"/><stop offset="1" stop-color="#cf435c" stop-opacity="0"/></linearGradient>
      <radialGradient id="redhalo"><stop stop-color="#fa292f" stop-opacity=".55"/><stop offset="1" stop-color="#8c1020" stop-opacity="0"/></radialGradient>
    </defs>
    <ellipse cx="392" cy="287" rx="270" ry="250" fill="url(#redhalo)"/>
    <g class="blades">
      <path d="M130 448 273 99h91L220 448Z" fill="url(#metal)" stroke="#733238"/>
      <path d="M218 448 363 99l32 30L259 462Z" fill="url(#blade)"/>
      <path d="m366 98 149 350h-89L284 98Z" fill="url(#metal)" stroke="#733238"/>
      <path d="m365 98 33 29 153 318-36 3Z" fill="url(#blade)"/>
      <path d="M297 336h109l25 52H274Z" fill="url(#metal)" stroke="#8a2a33"/>
      <path d="M273 388h158l-14 26H265Z" fill="url(#blade)"/>
      <path d="M130 448 273 99h91M366 98l149 350M273 388h158" fill="none" stroke="url(#beam)" stroke-width="2"/>
      <g clip-path="url(#metal-silhouette)"><g class="metal-scan"><path d="M48 0h88l258 570h-88Z" fill="url(#moving-light)"/><path d="M112 0 370 570" stroke="#ffb086" stroke-opacity=".29" stroke-width="2"/></g></g>
    </g>
    <g class="orbit-trace" fill="none"><ellipse cx="341" cy="301" rx="266" ry="102" stroke="#c53746" stroke-opacity=".45" transform="rotate(-24 341 301)"/><ellipse cx="341" cy="301" rx="284" ry="116" stroke="#ed4852" stroke-opacity=".19" transform="rotate(-24 341 301)"/><path d="M94 406C76 376 116 301 269 232c139-63 298-77 332-26" stroke="url(#beam)" stroke-width="2"/><circle cx="538" cy="188" r="3" fill="#ffc3a2"/></g>
    <g fill="#e67370"><circle cx="163" cy="136" r="2"/><circle cx="569" cy="312" r="2"/><circle cx="453" cy="468" r="2"/><circle cx="108" cy="307" r="1.5"/><circle cx="562" cy="87" r="1.5"/></g>
  </svg>
  <div class="hero-canvas"></div>
  <svg class="hero-orbits" viewBox="0 0 660 470" focusable="false">
   <defs><radialGradient id="hero-ignition"><stop stop-color="#ffd0a5" stop-opacity=".52"/><stop offset=".21" stop-color="#ff795f" stop-opacity=".37"/><stop offset="1" stop-color="#ff5545" stop-opacity="0"/></radialGradient></defs>
   <g class="orbit-pack" fill="none">
    <ellipse class="orbit-line orbit-line-a" cx="330" cy="244" rx="265" ry="94" transform="rotate(-24 330 244)"/>
    <ellipse class="orbit-line orbit-line-b" cx="330" cy="242" rx="250" ry="106" transform="rotate(25 330 242)"/>
    <ellipse class="orbit-run orbit-run-a" cx="330" cy="244" rx="265" ry="94" pathLength="100" transform="rotate(-24 330 244)"/>
    <ellipse class="orbit-run orbit-run-b" cx="330" cy="242" rx="250" ry="106" pathLength="100" transform="rotate(25 330 242)"/>
   </g>
   <g class="orbit-node node-capture" transform="translate(131 291)"><circle class="node-flare" r="30" fill="url(#hero-ignition)"/><circle class="node-ring" r="10"/><circle class="node-dot" r="3"/></g>
   <g class="orbit-node node-followup" transform="translate(503 124)"><circle class="node-flare" r="30" fill="url(#hero-ignition)"/><circle class="node-ring" r="10"/><circle class="node-dot" r="3"/></g>
   <g class="orbit-node node-booking" transform="translate(545 337)"><circle class="node-flare" r="30" fill="url(#hero-ignition)"/><circle class="node-ring" r="10"/><circle class="node-dot" r="3"/></g>
  </svg>
  <div class="instrument-caption">ENQUIRY <b>→</b> APPOINTMENT</div>
  </div>
  <div class="system-explorer" aria-label="Explore the workflow">
   <div class="system-controls" role="group" aria-label="Workflow stage" hidden>
    <button type="button" data-system="capture" aria-pressed="true"><span aria-hidden="true">01</span> Lead capture</button>
    <button type="button" data-system="followup" aria-pressed="false"><span aria-hidden="true">02</span> Follow-up</button>
    <button type="button" data-system="booking" aria-pressed="false"><span aria-hidden="true">03</span> Booking</button>
   </div>
   <p class="system-info"><span class="system-description" aria-live="polite">A website enquiry becomes a lead in your pipeline.</span><a class="system-demo" href="/crm/#demo">Try the CRM demo</a></p>
  </div>
 </div>
</div>
<div class="wrap hero-bottom"><a href="#services" aria-label="Scroll to selected projects"><b aria-hidden="true">↓</b> Selected projects</a><button class="motion-toggle" type="button" hidden>Pause effects</button></div>
</section>'''
intro='''<section class="section-intro wrap" id="services" aria-labelledby="work-heading"><div><p class="eyebrow"><span></span> SELECTED PROJECTS / 01–05</p><h2 id="work-heading">Five systems.<br>One customer journey.</h2></div><p>Start with the part of your workflow that needs attention. These examples use real GoHighLevel product screenshots and separate interactive demos with sample data.</p></section>'''
catalogue=''.join(f'<li><a href="/{key}/#demo">{esc(label)}</a></li>' for key,label in (
    ('crm','CRM & pipeline'),('funnel','Sales funnel'),('followup','Lead follow-up'),
    ('booking','Appointment booking'),('chat','AI chatbot')))
intro=intro.replace('</section>',f'<nav class="demo-nav" aria-label="Jump straight to an interactive demo"><p>Pick a demo to try</p><ul>{catalogue}</ul></nav></section>')
projects=[]
for i,(k,name,headline,problem,flow,output,screen,steps) in enumerate(rows,1):
    tags=''.join(f'<li>{esc(word)}</li>' for word in steps.split('|'))
    projects.append(f'''
<section class="scene campaign campaign-{k}" id="project-{k}" data-chapter="{i}" aria-labelledby="title-{k}">
 <div class="wrap campaign-grid">
  <div class="campaign-copy reveal">
   <p class="eyebrow"><span></span> PROJECT 0{i} / 05 <b>DEMO SYSTEM</b></p>
   <p class="service-label">{esc(name)}</p><h2 id="title-{k}">{esc(headline)}</h2>
   <dl><div><dt>The problem</dt><dd>{esc(problem)}</dd></div><div><dt>The workflow</dt><dd>{esc(flow)}</dd></div><div><dt>What you’ll see</dt><dd>{esc(output)}</dd></div></dl>
   <a class="cta" href="/{k}/#demo">Open the interactive demo</a>
  </div>
  <div class="campaign-media reveal">
   <figure class="product-card">
    <a class="demo-preview" href="/{k}/#demo" aria-label="Try the {esc(name)} demo"><div class="product-chrome"><i></i><i></i><i></i><b>HIGHLEVEL / {esc(screen.upper())}</b></div>{img(k)}<span class="preview-cta" aria-hidden="true">Try this demo</span></a>
    <figcaption><span>Product reference, not client work</span><a href="{esc(src(k))}" target="_blank" rel="noopener noreferrer">Screenshot source</a></figcaption>
   </figure>
   <ol class="flow-strip" aria-label="Workflow overview">{tags}</ol>
  </div>
 </div>
</section>''')
process='''<section class="wrap process" id="process" aria-labelledby="process-heading"><div class="reveal"><p class="eyebrow"><span></span> HOW I WORK</p><h2 id="process-heading">Map it. Build it. Test it.</h2><p>We start with the moment where leads are being missed, then build the steps your team actually needs.</p></div><ol class="reveal"><li><span>01</span><div><h3>Map the next step</h3><p>Agree on where enquiries come from, who handles them and where they should go.</p></div></li><li><span>02</span><div><h3>Build the setup</h3><p>Configure the page, pipeline, calendar or workflow around what you already use.</p></div></li><li><span>03</span><div><h3>Test and hand it over</h3><p>Walk through a normal enquiry and exceptions like replies, opt-outs or cancellations.</p></div></li></ol></section>'''
about=f'''<section class="scene about" id="about" aria-labelledby="about-title"><div class="wrap about-grid">
<figure class="about-portrait reveal"><img src="portraits/youssef.webp" width="1050" height="1050" alt="Portrait of Youssef, GoHighLevel Automation Specialist" loading="lazy" decoding="async"><figcaption>YOUSSEF / AI autoseph</figcaption></figure>
<div class="reveal"><p class="eyebrow"><span></span> ABOUT ME</p><h2 id="about-title">I’m Youssef.</h2><p class="about-role">GoHighLevel Automation Specialist</p><p>I build practical systems that help businesses organize leads, follow up consistently, manage their sales pipeline, and simplify appointment booking.</p><p>My work includes CRM setup, funnels, automated follow-up, booking workflows, and AI chatbots. The projects on this page are demonstrations of how these systems can work.</p>
<h3>Core skills</h3><ul class="skills"><li>GoHighLevel CRM</li><li>Sales funnels</li><li>Workflow automation</li><li>Calendars and reminders</li><li>Conversation AI</li></ul>{profile_links}<a class="text-link" href="#contact">Let’s talk about your setup</a>
</div></div></section>'''
if booking or email:
 contact_buttons=''
 if booking:contact_buttons+=f'<a class="cta" href="{esc(booking)}">Book a discovery call</a>'
 if email:contact_buttons+=f'<a class="text-link" href="{esc(email)}">{esc(email.removeprefix("mailto:"))}</a>'
 contact_intro = "Book a 30-minute call or email me to talk through how you handle enquiries today and which step you want to improve." if booking and email else ("Book a 30-minute call to talk through how you handle enquiries today and which step you want to improve." if booking else "Email me to talk through how you handle enquiries today and which step you want to improve.")
 contact_panel=f'<p>{contact_intro}</p><div class="actions">{contact_buttons}</div>' 
else:
 contact_panel='''<p>Tell me what happens when a lead contacts your business and which step you want to improve. If we’re already in touch, you can draft a short message here and reply in that conversation.</p>
<details class="brief"><summary>Prepare a project brief</summary><form id="project-brief">
<label>Business name <input name="business" maxlength="100" required autocomplete="organization"></label>
<label>What would you like to improve? <textarea name="goal" maxlength="400" required rows="3"></textarea></label>
<button class="cta" type="submit">Create my message</button></form>
<div id="project-result" hidden><label for="project-message">Your message</label><textarea id="project-message" readonly rows="5"></textarea><button class="cta" type="button" id="project-copy">Copy message</button><p id="project-status" aria-live="polite"></p></div><p class="contact-note">Nothing is sent or stored by this site. Direct booking isn’t available here yet.</p></details>'''
end=f'''<section class="scene ending" id="contact" aria-labelledby="contact-title">{atmos()}<div class="wrap ending-grid"><div class="reveal"><p class="eyebrow"><span></span> START A CONVERSATION</p><h2 id="contact-title">Which step should we fix first?</h2>{contact_panel}<p class="offer-note"><a href="/free-website/">Looking for a website? See the free one-page offer.</a></p></div><div class="closing-brand reveal" aria-label="AI autoseph">{logo()}<b>AI <em>autoseph</em></b><span>GOHIGHLEVEL AUTOMATION / YOUSSEF</span></div></div></section>'''
footer='<footer><div class="wrap footer-inner"><span>AI autoseph</span><p>Independent GoHighLevel implementation. Not affiliated with HighLevel.</p><a href="#top">Back to top</a></div></footer>'
page=f'''<!doctype html><html lang="en" class="portfolio-page"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><meta name="description" content="AI autoseph is Youssef’s GoHighLevel automation portfolio. Explore five interactive demos for service businesses."><title>AI autoseph | Youssef, GoHighLevel Automation Specialist</title><link rel="stylesheet" href="portfolio-atmosphere.css"><script src="portfolio-atmosphere.js" defer></script></head><body>
{ambient}
<a class="skip" href="#top">Skip to content</a><header class="top"><div class="wrap top-inner"><a href="#top" class="wordmark">{logo()} <span>AI autoseph</span></a><nav aria-label="Main navigation"><a href="/work/">Work &amp; credentials</a><a href="#process">Process</a><a href="#about">About</a><a href="#contact" class="nav-contact">Contact</a></nav></div><div class="read-progress" aria-hidden="true"></div></header><main>{hero}{intro}{''.join(projects)}{process}{about}{end}</main>{footer}</body></html>'''
(DIST/'index.html').write_text(page)
# Align the brand label on existing intermediate pages without changing their demos or navigation.
for path in [DIST/key/'index.html' for key,*_ in rows]+[DIST/'free-website'/'index.html',DIST/'free-website'/'example.html']:
    current=path.read_text().replace('>AUTOSEPH</a>','>AI autoseph</a>').replace('<b>AUTOSEPH</b>','<b>AI autoseph</b>').replace(' | Autoseph</title>',' | AI autoseph</title>')
    current=re.sub(r'href="\.\./([a-z-]+/)?index\.html(?=["#])',lambda m:'href="/'+(m[1] or ''),current)
    path.write_text(current)
