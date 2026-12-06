from customer import P,S,E,base,img,M
from pathlib import Path

journey=[
('funnel','Capture the enquiry','A visitor picks a service and fills out one short form. The enquiry is saved with its source.','Website enquiry received','A prospect submits a service request.'),
('crm','Assign the next step','The lead appears in your pipeline. Your team knows who owns it and when to follow up.','Lead assigned','The enquiry is now visible to the right person.'),
('followup','Follow up and stop on reply','The workflow sends your approved response. When the prospect replies or opts out, it stops.','Follow-up triggered','The system waits for a response before sending again.'),
('booking','Book the appointment','The prospect picks a time. Confirmations and reminders can update when the booking changes.','Appointment booked','The calendar records the booking and queues reminders.')
]
def s(k):return next(x for x in S if x[0]==k)
def source(k):
    m=M[k];return m.get('article') or m.get('article_url')
def orb():return '<div class="studio-orbit" aria-hidden="true"><div></div><div></div><div></div><div></div></div>'
def movie():
    buttons=''.join(f'<button class="scene-selector" type="button" data-scene="{i}" aria-controls="scene-{i}" aria-pressed="{"true" if i==0 else "false"}"><span>0{i+1}</span>{label}</button>' for i,(k,label,*_) in enumerate(journey))
    panels=''.join(f'<article id="scene-{i}" class="scene" data-stage="{k}"><div class="scene-copy"><p class="eyebrow">SCENE 0{i+1} / 04</p><h3>{label}</h3><p>{desc}</p><div class="scene-event"><span aria-hidden="true">0{i+1}</span><div><b>{event}</b><p>{note}</p></div></div><a class="scene-link" href="{k}/index.html">Try the {E(s(k)[1])} demo</a></div><figure class="scene-screen">{img(k)}<figcaption><a href="{E(source(k))}" target="_blank" rel="noopener noreferrer">HighLevel product screenshot</a></figcaption></figure></article>' for i,(k,label,desc,event,note) in enumerate(journey))
    return f'''<section class="cin-film reveal" id="showcase" aria-labelledby="film-title"><div class="wrap">
    <div class="film-heading"><div><p class="eyebrow">THE SYSTEM IN ACTION</p><h2 id="film-title">One lead. Four moments.</h2><p>See how your website, CRM, follow-up and calendar can work together using a sample enquiry.</p></div><button id="scene-play" class="film-play" type="button" hidden aria-pressed="false"><span aria-hidden="true" id="film-icon">▶</span> <span id="play-label">Play walkthrough</span></button></div>
    <div class="scene-selectors" aria-label="Walkthrough scenes" hidden>{buttons}</div><div id="scene-stage">{panels}</div><p class="sr" id="scene-status" aria-live="polite" aria-atomic="true"></p>
    <p class="film-note">Illustrative journey. HighLevel screenshots show the product, not client data or client results.</p></div></section>'''
def work():
    articles=''.join(f'''<article class="project reel-{k} reveal"><a class="project-link" href="{k}/index.html"><div class="project-shot">{img(k)}</div><div class="project-copy"><p class="eyebrow">0{i+1} / SERVICE PORTFOLIO</p><h3>{E(name)}</h3><p>{E(head)}</p><span>Explore the portfolio <span aria-hidden="true">↗</span></span></div></a></article>''' for i,(k,name,head,*_) in enumerate(S))
    return f'<section class="wrap cin-work" id="services"><div class="work-heading reveal"><p class="eyebrow">SELECTED WORK / 01–05</p><h2>Five services.<br>Five interactive portfolios.</h2><p>Pick the part of your sales process you want to improve. Each portfolio shows what I’d build and gives you a sample workflow to try.</p></div><div class="project-grid">{articles}</div></section>'
def home():
    return f'''<section class="cin-hero">{orb()}<div class="wrap hero-grid"><div class="hero-main"><p class="eyebrow">YOUSSEF / GOHIGHLEVEL AUTOMATION SPECIALIST</p><h1>From first click to <em>booked call.</em></h1><p class="lead">I build websites and GoHighLevel systems for service businesses that want a clearer way to capture leads, follow up and book appointments.</p><div class="hero-links"><a href="free-website/index.html" class="button">See the free website offer</a><a href="#showcase" class="link">Watch how it works</a></div><p class="studio-foot">Independent implementation • Autoseph</p></div><div class="hero-frame"><div class="frame-label"><span aria-hidden="true">●</span> HIGHLEVEL / PIPELINE VIEW</div>{img('crm',hero=True)}<div class="frame-caption">Official HighLevel product screenshot</div><div class="frame-tag"><span aria-hidden="true">✓</span> Every lead has a next step</div></div></div></section>
    {movie()}{work()}
    <section class="wrap cin-about reveal" id="about"><div class="about-title"><p class="eyebrow">BEHIND AUTOSEPH</p><h2>I’m Youssef.</h2><p>I build each setup around what should happen after someone contacts your business. Your team should know who owns the lead, what to do next and where to check that it happened.</p></div><div class="about-steps"><div><span>01</span><div><b>Map your lead journey</b><p>Where enquiries come from, who handles them, and where people drop off.</p></div></div><div><span>02</span><div><b>Build only what you need</b><p>Start with a focused page or fix one part of your existing GoHighLevel setup.</p></div></div><div><span>03</span><div><b>Test and hand it over</b><p>Check the normal flow and the exceptions so your team knows how to run it.</p></div></div></div></section>
    <section class="wrap cin-cta reveal"><div><p class="eyebrow">START WITH A FREE WEBSITE</p><h2>One page. One service. One clear next step.</h2><p>For eligible service businesses. No paid automation required to request the website.</p><div class="hero-links"><a class="button" href="free-website/index.html">See what’s included</a><a class="link" href="free-website/example.html">View a sample site</a></div></div></section>'''
page=base('home','Youssef | GoHighLevel Automation Portfolio','Explore Youssef’s Autoseph portfolio, free website offer and GoHighLevel workflows.',home(),js='<script src="cinematic.js" defer></script>')
page=page.replace('<body class="theme theme-home client">','<body class="theme theme-home client cin">').replace('</head>','<link rel="stylesheet" href="cinematic.css"></head>').replace('<a href="index.html#services">Services</a>','<a href="#services">Portfolio</a><a href="#about">About</a>')
(P/'index.html').write_text(page)
for i,(k,name,*_) in enumerate(S):
    f=P/k/'index.html';page=f.read_text()
    nk,nn,*_=S[(i+1)%len(S)]
    page=page.replace('</head>','<link rel="stylesheet" href="../cinematic.css"></head>')
    page=page.replace('All services</a>','All portfolios</a>')
    page=page.replace('</div></main>',f'<nav class="next-project" aria-label="Portfolio navigation"><a class="link" href="../index.html#services">All five portfolios</a><a class="link" href="../{nk}/index.html">Next portfolio: {E(nn)}</a></nav></div></main>',1)
    f.write_text(page)
