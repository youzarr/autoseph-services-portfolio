from pathlib import Path
namespace = {}
exec(Path("customer.py").read_text().split("\noffer=",1)[0], namespace)
P,S,E,base,img,M = [namespace[k] for k in ("P","S","E","base","img","M")]

info={
'crm':('Keep every enquiry accountable.','Know who owns the lead, what stage it’s in and what needs to happen next.','Assign an owner, then move a sample opportunity through the pipeline.','Opportunity board'),
'funnel':('Give each campaign one clear goal.','Send visitors to one offer, collect the right information and record where each enquiry came from.','Fill a sample form and see what gets captured.','Funnel builder'),
'followup':('Follow up without chasing manually.','Set a response sequence that stops when a prospect replies or opts out.','Run a follow-up, then check what happens after a reply.','Workflow builder'),
'booking':('Make booking the easy part.','Give prospects a calendar and keep confirmations and reminders in sync when appointments change.','Book, reschedule and cancel a sample appointment.','Calendar setup'),
'chat':('Answer the basics. Hand off the rest.','Help visitors after hours and send questions your bot can’t verify to your team.','Ask about opening hours, then test a question that needs a human.','Conversation AI')
}
def src(k):
 m=M[k]
 return m.get('article') or m.get('article_url')
def shot(k,hero=False):
 return f'''<figure class="seq-shot"><div class="seq-window"><span class="seq-window-bar"><i></i><i></i><i></i><b>HIGHLEVEL / {E(info[k][3].upper())}</b></span>{img(k,hero=hero)}</div><figcaption><a href="{E(src(k))}" target="_blank" rel="noopener noreferrer">HighLevel product screenshot</a><span>Product reference</span></figcaption></figure>'''
dash=''.join(f'<a href="#{"services" if i==1 else x[0]}" aria-label="{E(x[1])}"><span>0{i}</span></a>' for i,x in enumerate(S,1))
hero=f'''<section class="seq-chapter seq-intro" id="showcase" data-sequence="0" aria-labelledby="intro-heading"><div class="seq-wrap seq-layout"><div class="seq-copy"><p class="seq-kicker">AUTOSEPH / GOHIGHLEVEL AUTOMATION</p><h1 id="intro-heading">A clear path from <em>enquiry to appointment.</em></h1><p class="seq-lede">I’m Youssef. I build websites and GoHighLevel workflows for service businesses and agencies. Explore five separate systems below, starting with the CRM.</p><div class="seq-actions"><a class="seq-btn" href="#services">Explore the portfolio</a><a class="seq-text-link" href="free-website/index.html">See the free website offer</a></div></div><div class="seq-visual">{shot('crm',True)}</div><a class="seq-next" href="#services" aria-label="Scroll to the first portfolio"><span aria-hidden="true">↓</span> FIRST PROJECT</a></div></section>'''
sections=[]
for i,(k,name,_,_,scope,_,_) in enumerate(S,1):
 head,benefit,demo,_=info[k]
 h='services' if i==1 else k
 prev='showcase' if i==1 else ('services' if i==2 else S[i-2][0])
 nex='about' if i==5 else S[i][0]
 nlabel='About Youssef' if i==5 else S[i][1]
 sections.append(f'''<section class="seq-chapter seq-{k}" id="{h}" data-sequence="{i}" aria-labelledby="heading-{k}"><div class="seq-wrap seq-layout"><div class="seq-copy"><p class="seq-kicker">PORTFOLIO 0{i} / 05</p><p class="seq-service">{E(name)}</p><h2 id="heading-{k}">{E(head)}</h2><p class="seq-lede">{E(benefit)}</p><p class="seq-demo-note"><b>Try it:</b> {E(demo)}</p><a class="seq-btn" href="{k}/index.html">Open {E(name)} demo</a></div><div class="seq-visual">{shot(k)}</div><nav class="seq-chapter-nav" aria-label="{E(name)} chapter controls"><a href="#{prev}">Previous</a><a href="#{nex}">Next: {E(nlabel)}</a></nav></div></section>''')
about='''<section class="seq-chapter seq-about" id="about" data-sequence="6" aria-labelledby="about-heading"><div class="seq-wrap"><div class="seq-bio"><div class="bio-monogram" aria-hidden="true"><span>Y</span><small>AUTOSEPH / YOUSSEF</small></div><div><p class="seq-kicker">ABOUT</p><h2 id="about-heading">I’m Youssef, the specialist behind Autoseph.</h2><p>I work with service businesses and agencies that want a clear way to capture leads, follow up and book appointments. My focus is GoHighLevel: CRM and pipelines, sales funnels, automated follow-up, booking and reminders, and AI chatbots with a clear path to a human.</p><p>I start by mapping what happens after an enquiry. Then I build the steps your team needs, test exceptions like replies and cancellations, and walk you through the setup so you can run it.</p></div></div><div class="seq-about-details"><div><h3>What we can start with</h3><p>A free one-page website for eligible service businesses, or a targeted fix to the GoHighLevel setup you already use. Automation is separate from the free website.</p></div><div><h3>How to read this portfolio</h3><p>The demos use sample data. The HighLevel screenshots show what the product looks like; they aren’t client work or client results.</p></div></div><div class="seq-actions"><a class="seq-btn" href="free-website/index.html">See the free website offer</a><a class="seq-text-link" href="#showcase">Back to the start</a></div></div></section>'''
page=base('home','Youssef | Autoseph Portfolio','Five GoHighLevel portfolios by Youssef at Autoseph, with an independent walkthrough of each service.',f'<nav class="seq-index" aria-label="Portfolio chapters"><a href="#showcase" aria-label="Introduction"><span>00</span></a>{dash}<a href="#about" aria-label="About Youssef"><span>Y</span></a></nav>'+hero+''.join(sections)+about,js='<script src="sequence.js" defer></script>')
page=page.replace('<body class="theme theme-home client">','<body class="theme theme-home seq">').replace('</head>','<link rel="stylesheet" href="sequence.css"></head>').replace('<a href="index.html#services">Services</a>','<a href="#services">Portfolios</a><a href="#about">About</a>')
(P/'index.html').write_text(page)
