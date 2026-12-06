from pathlib import Path
from html import escape as e
import re
from offer import p, base
data=[
('crm','CRM & Sales Pipeline','Pipeline studio','Know who owns every opportunity.','An organized sales desk where your team can assign leads, see what’s in progress and record the next move.','Open the pipeline demo','Blue glass cards arranged in a sales pipeline','Intake|Owner assigned|Qualified|Booked','01 / SALES OPERATIONS'),
('funnel','Sales Funnel','The conversion path','One offer. One clear response.','See how an offer, a short form and a confirmation work together to turn interest into a trackable enquiry.','Try the lead form','Orange sculptural rings narrowing into a funnel','Campaign visit|Offer page|Validated form|Lead created','02 / LEAD CAPTURE'),
('followup','Automated Lead Follow-Up','The follow-up relay','Stay in touch without chasing.','A lead gets a timely follow-up. A reply or an opt-out stops the sequence before the next message.','Run the sequence','Green kinetic loops and relay blocks','New enquiry|Send first touch|Wait for reply|Continue or stop','03 / WORKFLOW AUTOMATION'),
('booking','Appointment Booking & Reminders','The booking desk','From a slot to a confirmed appointment.','Book, move or cancel an appointment, and see what happens to every reminder along the way.','Book a demo slot','Teal ceramic calendar tile and metallic clock','Pick a time|Confirm|Queue reminders|Update if moved','04 / APPOINTMENTS'),
('chat','AI Chatbot Agent','Conversation studio','Helpful answers. A human when it matters.','Ask a routine question, then try something the bot cannot verify. See when the conversation needs a human.','Try the conversation','Lavender chat sculptures and a brushed-metal orb','Question|Approved answer|Unsure|Human handoff','05 / CONVERSATION DESIGN')]
def brand(s,key,depth=''):
    return s.replace('<body>',f'<body class="theme theme-{key}">',1).replace('</head>',f'<link rel="stylesheet" href="{depth}editorial.css"></head>',1).replace('<span>GoHighLevel Systems Portfolio</span>',f'<nav aria-label="Primary"><a href="{depth}index.html#portfolios">Portfolios</a><a href="{depth}free-website/index.html">Free website</a></nav>')
def image(k,alt,depth='',small=False):
    return f'<img src="{depth}art/{k}.webp" alt="{e(alt)}" fetchpriority="{"low" if small else "high"}" {"loading=lazy" if small else ""} width="1200" height="900">'
def marks(k):
    if k=='crm': x='<rect x="3" y="5" width="6" height="14" rx="1"/><rect x="10" y="5" width="6" height="10" rx="1"/><rect x="17" y="5" width="4" height="7" rx="1"/>'
    elif k=='funnel': x='<path d="M3 5h18l-5 6h-8zM8 11h8l-2 7h-4z"/><path d="M10 21h4"/>'
    elif k=='followup': x='<path d="M3 12h4l3-7 4 14 3-7h4"/><circle cx="3" cy="12" r="1"/><circle cx="21" cy="12" r="1"/>'
    elif k=='booking': x='<rect x="3" y="6" width="18" height="15" rx="2"/><path d="M7 3v6M17 3v6M3 11h18m-13 5 3 2 5-4"/>'
    else: x='<path d="M3 5h18v12H10l-4 4v-4H3zM7 11h2m2 0h2m2 0h2"/>'
    return f'<svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">{x}</svg>'
def story(k,stages):
    if k=='followup': labels=['Enquiry arrives','First touch','Wait for reply','Continue if quiet','Stop on reply or opt-out']
    elif k=='chat': labels=['Question arrives','If verified: answer','If unsure: human handoff']
    else: labels=stages.split('|')
    return f'<section class="flow" aria-label="Workflow diagram"><h2>{marks(k)} Workflow at a glance</h2><ol>'+''.join(f'<li>{e(t)}</li>' for t in labels)+'</ol></section>'
cards=[]
for k,name,tag,title,description,cta,alt,stages,number in data:
    f=p/k/'index.html'; old=f.read_text()
    old_title=re.search(r'<title>(.*?)</title>',old).group(1).split(' | ')[0]
    previous=old.split('<section id="demo"',1)[1].split('</main>',1)[0]
    tail=old.split('</footer>',1)[1].split('</body>',1)[0]
    copy=f'<div class="case-copy"><p class="eyebrow">{number}</p><p class="service-name">{e(name)}</p><h1>{e(title)}</h1><p class="lede">{e(description)}</p><a class="button" href="#demo">{e(cta)}</a></div>'
    art=f'<figure class="case-art">{image(k,alt,"../")}<figcaption>{marks(k)} {e(tag)}</figcaption></figure>'
    flow=story(k,stages)
    if k=='crm': main=f'{copy}{art}{flow}'
    elif k=='funnel': main=f'{copy}{art}{flow}'
    elif k=='followup': main=f'{copy}{art}{flow}'
    elif k=='booking': main=f'{copy}<div class="calendar-side">{art}{flow}</div>'
    else: main=f'{copy}{art}{flow}'
    hero=f'<div class="case-hero layout-{k}">{main}</div>'
    content=f'<div class="wrap case"><a class="back" href="../index.html#portfolios">All portfolios</a>{hero}<section id="demo"{previous}'
    f.write_text(brand(base(old_title,content,'../',tail),k,'../'))
    cards.append(f'<article class="editorial-card card-{k}"><a class="card-shot" tabindex="-1" aria-hidden="true" href="{k}/index.html">{image(k,"",small=True)}</a><div class="card-caption"><p class="eyebrow">{number}</p><h3>{e(name)}</h3><p>{e(title)}</p><a class="link" href="{k}/index.html">Explore {e(name)}</a></div></article>')
h='<div class="wrap editorial-home"><section class="home-hero"><div><p class="eyebrow">AUTOSEPH / WEBSITES & GOHIGHLEVEL</p><h1>A free website for your service business.</h1><p class="lede">Make it easier for customers to ask about your services or book an appointment. Start with a one-page website and add automation only if you need it.</p><div class="hero-links"><a class="button" href="free-website/index.html">See the free website offer</a><a class="link" href="#portfolios">Explore the five portfolios</a></div></div><figure class="home-art">'+image('home','Autoseph website concept shown on a laptop and phone')+'<figcaption>Website design concept / desktop and mobile</figcaption></figure></section><section class="catalogue" id="portfolios"><p class="eyebrow">THE GOHIGHLEVEL PORTFOLIOS</p><h2>Five systems you can try.</h2><p>Each portfolio is a separate, interactive simulation with fictional data.</p><div class="editorial-cards">'+''.join(cards)+'</div></section></div>'
(p/'index.html').write_text(brand(base('Systems portfolio',h),'home'))
f=p/'free-website/index.html'; old=f.read_text()
old=old.replace('<div class="offer-proof">',f'<div class="offer-aside"><figure class="case-art">{image("home","One-page website design shown on a laptop and phone","../")}<figcaption>Website concept / desktop and mobile</figcaption></figure><div class="offer-proof">',1)
old=old.replace('contact flow in the sample.</p></div></div>','contact flow in the sample.</p></div></div></div>',1)
f.write_text(brand(old,'free','../'))
f=p/'free-website/example.html';f.write_text(brand(f.read_text(),'example','../'))
