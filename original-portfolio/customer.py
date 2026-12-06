from pathlib import Path
from html import escape as E
import json, re
P=Path('dist')
S=[
('crm','CRM & Sales Pipeline','Give every lead a clear owner.','See who’s following up, what stage a lead is at, and what needs to happen next.','Pipeline stages, owner assignment, source tags and a handoff checklist.','Assign and move a sample lead','New enquiry|Assign an owner|Qualify|Book or close'),
('funnel','Sales Funnels','Give visitors one clear next step.','Send campaign traffic to a focused page, capture enquiries, and track where they came from.','A landing page, lead form, confirmation page, source tracking and submission testing.','Try the sample lead form','Campaign visit|Offer page|Lead form|Confirmation'),
('followup','Automated Lead Follow-Up','Follow up while the enquiry is fresh.','Send a timely response and stop the sequence when the lead replies or opts out.','An approved message sequence, timing rules, reply and opt-out stops, and workflow testing.','Test the follow-up sequence','New enquiry|First response|Wait|Stop on reply or opt-out'),
('booking','Booking & Reminders','Make it easier to book and show up.','Let clients choose an available time and keep reminders in sync after a reschedule or cancellation.','A booking calendar with your availability, confirmations, reminders and reschedule/cancel handling.','Try booking a sample slot','Choose a slot|Confirm|Send reminders|Update on changes'),
('chat','AI Chatbot','Answer routine questions and hand off the rest.','Help visitors get answers after hours. Send pricing, availability or unusual requests to your team when the bot can’t verify them.','Conversation AI configured with your approved FAQ, clear handoff rules and conversation tests.','Try a sample conversation','Visitor asks|Check approved answers|Answer or hand off')]
meta_path=next(iter(Path('dist/product').glob('*.json')),None)
M=json.loads(meta_path.read_text()) if meta_path else {}
if isinstance(M,dict) and 'assets' in M:M=M['assets']
if isinstance(M,list):M={v.get('key') or v.get('slug') or v.get('service'):v for v in M}
if not isinstance(M,dict):M={}
def img(k,d='',hero=False):
    file=P/'product'/f'{k}.webp'
    if not file.is_file(): raise FileNotFoundError(file)
    from PIL import Image
    with Image.open(file) as im: w,h=im.size
    m=M.get(k,{})
    return f'<img src="{d}product/{k}.webp" width="{w}" height="{h}" alt="{E(m.get("alt") or "HighLevel "+next(s[1] for s in S if s[0]==k)+" interface")}" {("fetchpriority=high" if hero else "loading=lazy")} decoding="async">'
def fig(k,d='',hero=False):
    m=M.get(k,{})
    u=m.get('article') or m.get('article_url') or m.get('articleUrl') or m.get('source_url') or m.get('source') or m.get('url') or ''
    link=f'<a href="{E(u)}" target="_blank" rel="noopener noreferrer">HighLevel documentation</a>' if isinstance(u,str) and u.startswith('https://') else 'HighLevel documentation'
    return f'<figure class="product-shot">{img(k,d,hero)}<figcaption>Product screenshot from {link}. Not client work.</figcaption></figure>'
def base(k,title,desc,body,d='',js=''):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{E(desc)}"><meta name="robots" content="noindex"><title>{E(title)} | Autoseph</title><link rel="stylesheet" href="{d}style.css"><link rel="stylesheet" href="{d}editorial.css"><link rel="stylesheet" href="{d}customer.css"></head><body class="theme theme-{k} client"><header><div class="wrap nav"><a class="logo" href="{d}index.html"><i aria-hidden="true"></i>AUTOSEPH</a><nav aria-label="Primary"><a href="{d}index.html#services">Services</a><a class="nav-cta" href="{d}free-website/index.html">Free website</a></nav></div></header><main>{body}</main><footer><div class="wrap"><b>AUTOSEPH</b><span>Independent GoHighLevel implementation. Not affiliated with HighLevel.</span></div></footer>{js}</body></html>'''
offer='free-website/index.html'
cards=''.join(f'<article class="editorial-card card-{k}"><div class="card-shot">{img(k)}</div><div class="card-caption"><h3>{E(name)}</h3><p>{E(head)}</p><a class="link" href="{k}/index.html">Explore {E(name)}</a></div></article>' for k,name,head,_,_,_,_ in S)
home=f'''<div class="wrap editorial-home"><section class="client-hero">
<div><p class="eyebrow">WEBSITES & GOHIGHLEVEL FOR SERVICE BUSINESSES</p><h1>Get more enquiries out of the traffic you already have.</h1><p class="lede">Start with a free one-page website. When you’re ready, add a GoHighLevel system to track every enquiry, follow up and book more calls.</p><div class="hero-links"><a class="button" href="{offer}">See the free website offer</a><a class="link" href="#services">Explore GoHighLevel services</a></div><p class="small-print">Website build for eligible businesses. No paid automation required.</p></div>
<div class="hero-product">{fig("crm",hero=True)}<p>From a new enquiry to its next action, in one pipeline.</p></div></section>
<section class="offer-band"><div><p class="eyebrow">THE FREE WEBSITE</p><h2>One page, built around what customers need next.</h2><p>Show your main service, answer common questions, and give visitors a clear way to contact you or book.</p></div><a class="button" href="{offer}">See what’s included</a></section>
<section class="catalogue" id="services"><p class="eyebrow">GOHIGHLEVEL SERVICES</p><h2>Fix the part of your sales process that’s costing you enquiries.</h2><p>Explore what each setup includes and try a sample workflow before deciding what you need.</p><div class="editorial-cards">{cards}</div></section>
<section class="offer-band" aria-label="Get started"><div><p class="eyebrow">START WITH YOUR WEBSITE</p><h2>What’s the one service you want more enquiries for?</h2><p>Start there. You can add a CRM, a booking calendar or follow-up later.</p></div><a class="button" href="{offer}#request">Prepare your website request</a></section></div>'''
(P/'index.html').write_text(base('home','Websites & GoHighLevel for Service Businesses','Get a free one-page website and explore GoHighLevel setup for your service business.',home))
for k,name,head,desc,scope,cta,flow in S:
    demo=f'<section id="demo" class="demo-block"><p class="eyebrow">TRY IT</p><h2>See how it works</h2><p class="note">Interactive example with fictional data. It doesn’t connect to your GoHighLevel account or send real messages.</p><noscript>Enable JavaScript to try this example.</noscript><div id="mount"></div></section>'
    steps=''.join(f'<li>{E(x)}</li>' for x in flow.split('|'))
    copy=f'<div class="case-copy"><p class="eyebrow">GOHIGHLEVEL / {E(name.upper())}</p><h1>{E(head)}</h1><p class="lede">{E(desc)}</p><a class="button" href="#demo">{E(cta)}</a></div>'
    visual=fig(k,'../',True)
    hero=f'<section class="case-hero layout-{k}">{copy}{visual}</section>'
    scope_section=f'<div class="details client-details"><section><p class="eyebrow">YOUR SETUP</p><h2>What’s included</h2><p>{E(scope)}</p></section><section class="flow"><h2>How the workflow runs</h2><ol>{steps}</ol></section></div>'
    box=f'<section class="offer-band"><div><p class="eyebrow">START WITH THE BASICS</p><h2>Need a page to send customers to first?</h2><p>See whether your business qualifies for the free one-page website.</p></div><a href="../{offer}" class="button">See the website offer</a></section>'
    page=f'<div class="wrap case"><a class="back" href="../index.html#services">All services</a>{hero}{scope_section}{demo}{box}</div>'
    (P/k/'index.html').write_text(base(k,name,desc,page,'../',f'<script src="../demos.js"></script><script>window.AutosephDemos.{k}(document.getElementById("mount"));</script>'))
body=f'''<div class="wrap case free-client"><a class="back" href="../index.html">Autoseph home</a><section class="client-hero"><div><p class="eyebrow">A FREE ONE-PAGE WEBSITE</p><h1>Give customers one place to learn about your service and get in touch.</h1><p class="lede">For service businesses that need a clear site before investing in a larger build. The one-page design and build is free for eligible businesses.</p><div class="hero-links"><a class="button" href="#request">Prepare your website request</a><a class="link" href="example.html">See a sample site</a></div></div>{fig("funnel","../",True)}</section>
<div class="details client-details"><section><p class="eyebrow">WHAT YOU GET</p><h2>A focused, mobile-friendly page.</h2><ul><li>A clear description of your main service</li><li>Answers to questions customers ask before they call</li><li>One way to contact you or book, using your existing contact or calendar link if you have one</li></ul></section><section><p class="eyebrow">WHAT’S SEPARATE</p><h2>Automation is optional.</h2><p>GoHighLevel setup, follow-up, chatbots and ongoing maintenance are separate. Any third-party costs, such as a custom domain, are separate too. You don’t need to buy automation to request a website.</p></section></div>
<section class="offer-band"><div><p class="eyebrow">HOW IT WORKS</p><h2>Start with the service you want to sell.</h2><p>Share your main service and the action you want visitors to take. We’ll discuss fit and agree on scope before any work begins.</p></div></section>
<section id="request" class="demo-block"><p class="eyebrow">YOUR WEBSITE REQUEST</p><h2>Prepare a short request for Autoseph.</h2><p>Use this tool to write a message you can send to Autoseph in the channel where you received this offer. It doesn’t submit or store your details.</p><form id="brief-form" class="d-card brief"><label>Business name <input name="business" required maxlength="100" autocomplete="organization"></label><label>Main service <input name="service" required maxlength="120"></label><label>What should visitors do? <select name="action"><option>Request a quote or ask a question</option><option>Book an appointment</option></select></label><button class="button" type="submit">Create my request</button></form><div id="brief-result" class="d-card brief" hidden><label for="brief-text">Your request</label><textarea id="brief-text" readonly rows="5"></textarea><button class="button" type="button" id="copy-brief">Copy request</button><p id="copy-status" aria-live="polite"></p></div></section></div>'''
(P/'free-website'/'index.html').write_text(base('free','Free One-Page Website','See what’s included in Autoseph’s free website offer for service businesses.',body,'../','<script src="offer.js"></script>'))
sample=P/'free-website'/'example.html'
s=sample.read_text().replace('../index.html#portfolios','../index.html#services').replace('Fictional example','Sample client website').replace('<li>Show the service you want to sell.</li>','<li>Show your main service.</li>')
sample.write_text(s)
