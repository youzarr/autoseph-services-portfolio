from pathlib import Path
import re
from cinematic import P,E,base,img,source,work

row=[
('crm','00','GOHIGHLEVEL PORTFOLIO','Where does your next lead go?','I’m Youssef. I build the websites and GoHighLevel systems that take a customer from the first enquiry to a booked appointment.','GoHighLevel opportunity board','THE PIPELINE'),
('funnel','01','CAPTURE','It starts with one enquiry.','A visitor finds a service, fills out a short form and knows what happens next. The enquiry comes in with its source.', 'GoHighLevel funnel builder','FORM SUBMITTED'),
('crm','02','ASSIGN','Now someone owns it.','The lead has a stage and a person responsible for the next move. Your team doesn’t have to guess who’s following up.', 'GoHighLevel CRM pipeline','LEAD ASSIGNED'),
('followup','03','FOLLOW UP','Reply at the right time.','The workflow sends an approved follow-up, then stops when the prospect replies or opts out.', 'GoHighLevel workflow builder','FOLLOW-UP QUEUED'),
('booking','04','BOOK','Give the lead a time to meet.','The prospect books a slot. The calendar confirms it, and reminders can update if the appointment moves.', 'GoHighLevel booking setup','APPOINTMENT BOOKED')
]
def shot(k,number,label,hero=False,alt=''):
    screen=img(k,hero=hero)
    if not hero:screen=screen.replace('loading=lazy','loading=eager')
    detail=f'<div class="stage-screenbar"><i></i><i></i><i></i><b>{E(label.upper())}</b></div>{screen}'
    return f'<figure class="stage-shot stage-shot-{number}" data-shot="{int(number)}" aria-hidden="true">{detail}<figcaption>HIGHLEVEL PRODUCT INTERFACE / {number}</figcaption></figure>'
frames=''.join(shot(k,n,label,n=='00') for k,n,_,_,_,label,_ in row)
trail=''.join(f'<i style="--ring:{i}" aria-hidden="true"></i>' for i in range(7))
particles=''.join(f'<i style="--x:{(i*53+7)%100}%;--y:{(i*71+19)%100}%;--s:{1+i%3}px;--p:{(i%9+2)/18:.2f}"></i>' for i in range(46))
scenes=[]
for k,n,l,t,d,screen,stamp in row:
    heading=f'<h1>Where does your<br><em>next lead go?</em></h1>' if n=='00' else f'<h2>{E(t)}</h2>'
    quick='<a class="button cinema-cta" href="free-website/index.html">See the free website offer</a><a class="cinema-link" href="#services">Skip to portfolios</a>' if n=='00' else f'<a class="cinema-link" href="{k}/index.html">Try this demo</a><a class="screen-source" href="{E(source(k))}" target="_blank" rel="noopener noreferrer">Screenshot: HighLevel documentation</a>'
    scenes.append(f'''<article class="stage-copy" id="act-{n}" data-chapter="{int(n)}"><div class="wrap stage-words"><p class="eyebrow"><span>{n}</span> / {l}</p>{heading}<p class="stage-description">{E(d)}</p><div class="hero-links">{quick}</div></div><figure class="inline-shot">{img(k,hero=n=='00')}<figcaption>{E(screen)} · product reference</figcaption></figure></article>''')
tabs=''.join(f'<a href="#act-{n}" data-stage-link="{int(n)}">{label}</a>' for (_,n,*_),label in zip(row,['Intro','Capture','Assign','Follow up','Book']))
hero=f'''<section class="theater" id="showcase" aria-label="Follow an enquiry through the system"><div class="stage-camera" aria-hidden="true" data-active="0"><div class="stage-glow"></div><div class="stage-dust">{particles}</div><div class="stage-orbit">{trail}</div><div class="stage-floor"></div><div class="stage-framing"><i></i><i></i><i></i><i></i></div><div class="stage-layers">{frames}</div><div class="stage-marker"><i></i><span>LIVE DEMO SEQUENCE</span><b>01 / 05</b></div></div><nav class="stage-controls wrap" aria-label="Film chapters"><div class="stage-index">{tabs}</div><a class="stage-skip" href="#services">Explore all portfolios</a></nav>{''.join(scenes)}</section>'''
intro='''<div class="studio-strip"><div class="wrap"><p>AN INTERACTIVE PORTFOLIO BY AUTOSEPH</p><p>Website • CRM • Follow-up • Appointments • AI</p></div></div>'''
end='''<section id="about" class="wrap cin-about reveal"><div class="about-title"><p class="eyebrow">THE PERSON BEHIND AUTOSEPH</p><h2>I’m Youssef.</h2><p>I set up GoHighLevel for service businesses. I start by tracing what happens after someone contacts you, then build and test the parts your team actually needs.</p></div><div class="about-steps"><div><span>01</span><div><b>Map the customer journey</b><p>Work out where leads come from and what should happen at each step.</p></div></div><div><span>02</span><div><b>Build around your team</b><p>Pick the right workflow, calendar or pipeline for how you already work.</p></div></div><div><span>03</span><div><b>Test and hand over</b><p>Check replies, cancellations and other exceptions before you rely on the setup.</p></div></div></div></section>
<section class="wrap cin-cta reveal"><div><p class="eyebrow">A FREE ONE-PAGE WEBSITE</p><h2>Start with the page your customers need.</h2><p>Available to eligible service businesses. No paid automation required to request the site.</p><div class="hero-links"><a class="button" href="free-website/index.html">See what’s included</a><a class="link" href="free-website/example.html">View a sample site</a></div></div></section>'''
page=base('home','Youssef | GoHighLevel Automation Portfolio','GoHighLevel automation and website portfolio by Youssef at Autoseph.',hero+intro+work()+end,js='<script src="theater.js" defer></script>')
page=page.replace('<body class="theme theme-home client">','<body class="theme theme-home client cin theatrical">').replace('</head>','<link rel="stylesheet" href="cinematic.css"><link rel="stylesheet" href="theater.css"></head>').replace('<a href="index.html#services">Services</a>','<a href="#services">Portfolio</a><a href="#about">About</a>')
(P/'index.html').write_text(page)
