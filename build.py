#!/usr/bin/env python3
"""Generates the static AGUUJI Africa site (HTML pages). Run: python3 build.py"""
import os
ROOT=os.path.dirname(os.path.abspath(__file__))
EMAIL="hello@aguuji.com"
NAV=[("work","Work"),("services","Services"),("about","About"),("contact","Contact")]

def rings(n=6,step=80,start=90):
    return '<svg class="rings" viewBox="0 0 1000 1000" aria-hidden="true">'+''.join(f'<circle cx="500" cy="500" r="{start+i*step}"/>' for i in range(n))+'</svg>'

def head(title,desc,page):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#B85A22">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://aguuji-africa.vercel.app/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@500&family=Playfair+Display:ital@0;1&family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/styles.css">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"AGUUJI Africa","description":"Pan-African creative agency: branding, marketing, design, production and technology.","email":"{EMAIL}"}}</script>
</head>
<body class="page-{page}">
<a class="skip" href="#main">Skip to content</a>
'''

def header(page,solid):
    cur=' aria-current="page"'
    links=''.join('<li><a href="/%s"%s>%s</a></li>'%(k,cur if k==page else '',v) for k,v in NAV)
    return f'''<header class="site-header{' solid' if solid else ''}">
<div class="wrap bar">
<a class="logo" href="/" aria-label="AGUUJI home"><img class="light" src="/assets/logo-light.svg" alt="AGUUJI"><img class="dark" src="/assets/logo.svg" alt="" aria-hidden="true"></a>
<button class="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="nav"><span></span><span></span></button>
<nav id="nav" aria-label="Primary"><ul>{links}<li><a class="btn btn-light" href="/contact">Start a project <span class="arr">→</span></a></li></ul></nav>
</div>
</header>
<main id="main">
'''

def footer():
    return f'''</main>
<footer class="site-footer">
<div class="wrap">
<div class="top">
<div><a class="logo" href="/" aria-label="AGUUJI home"><img src="/assets/logo-light.svg" alt="AGUUJI"></a><p>Pan-African creative agency. Creativity without borders.</p></div>
<div><h4>Explore</h4><ul><li><a href="/work">Work</a></li><li><a href="/services">Services</a></li><li><a href="/about">About</a></li><li><a href="/contact">Contact</a></li></ul></div>
<div><h4>Services</h4><ul><li><a href="/services#branding">Branding</a></li><li><a href="/services#marketing">Marketing</a></li><li><a href="/services#design">Design</a></li><li><a href="/services#production">Production</a></li><li><a href="/services#technology">Technology</a></li></ul></div>
<div><h4>Say hello</h4><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="/contact">Start a project</a></li></ul></div>
</div>
<div class="bottom"><span>© <span id="yr">2026</span> AGUUJI Africa. All rights reserved.</span><span>Rooted in Africa. Built for the world.</span></div>
</div>
</footer>
<script src="/js/main.js"></script>
</body>
</html>
'''

def cta():
    return f'''<section class="cta-band">
<div class="wrap">
<h2 class="reveal">Let’s build something <span>without borders.</span></h2>
<div class="reveal d1" style="display:grid;gap:16px;justify-items:start"><a class="btn btn-dark" href="/contact">Start a project <span class="arr">→</span></a><a class="mono" href="mailto:{EMAIL}" style="text-decoration:underline;text-underline-offset:6px">{EMAIL}</a></div>
</div>
</section>
'''

SERVICES=[
 ("branding","01","Branding & identity","c-terra","Names, logos and identity systems with guidelines that keep every touchpoint consistent.",["Naming","Logo systems","Brand guidelines"],["Brand strategy and positioning","Naming and verbal identity","Logo and symbol design","Colour, type and graphic systems","Brand guidelines and templates","Brand rollout support"]),
 ("marketing","02","Marketing & advertising","c-forest","Campaigns with a point of view, built for culture and built to perform.",["Campaigns","Social","Media"],["Campaign concepts and creative direction","Social media strategy and content","Out-of-home and print advertising","Digital advertising creative","Content calendars and series","Performance reporting"]),
 ("design","03","Design","c-char","Graphic, product and packaging design with strong typography and deliberate layout.",["Graphic","UI/UX","Packaging"],["Editorial and print design","Social and digital graphics","UI/UX for websites and apps","Packaging and labels","Presentations and pitch decks","Stationery and brand collateral"]),
 ("production","04","Production","c-wine","Photography, film and content made with respect for the people and places in front of the lens.",["Photo","Video","Content"],["Photography direction and shoots","Short-form video and motion","Campaign content production","Art direction and styling","Editing and post-production","Asset libraries for ongoing use"]),
 ("technology","05","Technology","c-amber","Websites, products and tools that carry the brand into the digital world.",["Websites","Apps","Automation"],["Brand websites and landing pages","E-commerce builds","Web and mobile app design","Content systems and CMS","Analytics and tracking set-up","Hosting and maintenance support"]),
 ("fashion","06","Fashion & merchandise","c-celadon","Apparel and objects that put the brand in people’s hands and on their shoulders.",["Apparel","Merch","Collabs"],["Capsule and merchandise concepts","Apparel and accessories graphics","Tote, cap and tee production artwork","Lookbooks and styling","Collaboration design","Packaging for physical products"]),
]

def svc_card(s,i):
    return f'''<article class="svc {s[3]} reveal d{i%3+1}"><div><span class="n">{s[1]}</span><h3>{s[2]}</h3><p>{s[4]}</p></div><ul>{''.join(f"<li>{t}</li>" for t in s[5])}</ul></article>'''

def tile_art(kind):
    if kind=="billboard":
        return '''<div class="pat" style="background:#E8E2D9"></div><div class="billboard"><div class="b1"><img src="/assets/logo-light.svg" alt=""><h4>Creativity<br>without<br><span>borders.</span></h4></div><div class="b2" role="img" aria-label="Portrait in red and teal light"></div><div class="b3"><img src="/assets/logo-light.svg" alt=""><h4>Think.<br>Make.<br><span class="a">Move.</span></h4></div></div>'''
    if kind=="brand":
        return '''<div class="pat pat-rings"></div><div class="center"><img src="/assets/logo-light.svg" alt=""></div><div class="pat pat-cross" style="top:auto;height:22%"></div>'''
    if kind=="series":
        return '''<div class="pat" style="background:#E8E2D9"></div><div class="covers"><div class="cover" style="background:var(--forest);color:var(--alabaster)"><small>SERIES 01</small>ROOTS</div><div class="cover" style="background:var(--terracotta);color:var(--alabaster)"><small>SERIES 02</small>PROCESS</div><div class="cover" style="background:var(--amber);color:var(--charcoal)"><small>SERIES 05</small>STORIES</div></div>'''
    if kind=="site":
        return '''<div class="pat" style="background:#E8E2D9"></div><div class="mini-site"><div class="bar"><i></i><i></i><i></i></div><img src="/assets/logo-light.svg" alt=""><div class="labels"><span>BRANDING</span><span>MARKETING</span><span>DESIGN</span><span>STRATEGY</span></div></div>'''
    if kind=="merch":
        return '''<div class="pat pat-diamond"></div><div class="center"><div style="background:var(--terracotta);border-radius:50%;width:52%;aspect-ratio:1;display:grid;place-items:center;box-shadow:0 24px 40px -20px rgba(0,0,0,.5)"><img src="/assets/mark-light.svg" alt="" style="width:26%"></div></div><div class="labels" style="left:0;right:0;bottom:6%;display:flex;justify-content:center;gap:26px;font-family:var(--mono);font-size:12px;letter-spacing:.16em;color:var(--charcoal)"><span>TEE</span><span>CAP</span><span>TOTE</span></div>'''
    if kind=="social":
        return '''<div class="pat pat-star"></div><div class="covers" style="inset:18% 8%;grid-template-columns:1fr;gap:6%"><div class="cover" style="background:var(--terracotta);color:var(--alabaster);flex-direction:row;align-items:center"><span>X</span><small>1500 × 500</small></div><div class="cover" style="background:var(--forest);color:var(--alabaster);flex-direction:row;align-items:center"><span>LinkedIn</span><small>1584 × 396</small></div><div class="cover" style="background:var(--charcoal);color:var(--alabaster);flex-direction:row;align-items:center"><span>YouTube</span><small>2560 × 1440</small></div></div>'''

TILES=[
 ("billboard","wide","campaign","Campaign: Creativity Without Borders","Out-of-home concept pairing bold type, portraiture and the Forest and Terracotta palette.","Campaign"),
 ("brand","","brand","The AGUUJI brand system","Logo, colour, type and graphic patterns that work across every channel.","Brand identity"),
 ("series","","digital","Editorial series","Six recurring series that carry the content pillars into a publishing rhythm.","Digital"),
 ("site","","digital","Website and mobile","A full-bleed hero with minimal navigation and discipline labels along the base.","Digital"),
 ("merch","","merch","Apparel and merchandise","Tees, caps and totes carrying the symbol with confidence.","Merchandise"),
 ("social","","digital","Social banners","Platform-ready covers for X, LinkedIn, Facebook, YouTube and Behance.","Digital"),
]

def tile(t,i,filt=False,size=None):
    kind,size0,cat,title,desc,tag=t
    size=(size0 if size is None else size) or ''
    return f'''<article class="tile {size} reveal d{i%3+1}"{f' data-cat="{cat}"' if filt else ''}><div class="art">{tile_art(kind)}</div><div class="meta"><div><h3>{title}</h3><p>{desc}</p></div><span class="tag">{tag}</span></div></article>'''

DIMS=[("01","Editorial","Considered storytelling, strong typography and deliberate layout.","var(--charcoal)",""),
      ("02","Cultural","Rooted in African heritage, language and living traditions.","var(--forest)",""),
      ("03","Experimental","New forms, materials and technology, led by OJUJU.","var(--wine)"," ojuju"),
      ("04","Commercial","Creative that performs and earns its place in the market.","var(--terracotta)","")]
PILLARS=["Culture and heritage","Creative process","Strategy and insight","Innovation and technology","Client stories","Pan-African voices","Behind the studio"]

def write(name,html):
    path=os.path.join(ROOT,name)
    os.makedirs(os.path.dirname(path),exist_ok=True)
    open(path,'w',encoding='utf-8').write(html)

# ---------------- HOME
home=head("AGUUJI Africa | Creativity without borders","AGUUJI is a Pan-African creative agency: branding, marketing, design, production and technology under one roof.","home")+header("home",False)+f'''
<section class="hero">
{rings(5,95,100)}
<div class="wrap" style="position:relative;width:100%">
<h1>Creativity without <span class="ink">borders.</span></h1>
<div class="sub">
<p>AGUUJI is a Pan-African creative agency. We bring branding, marketing, design, production and technology together to build brands that belong everywhere.</p>
<div class="cta"><a class="btn btn-light" href="/contact">Start a project <span class="arr">→</span></a><a class="btn btn-ghost" href="/work">See our work</a></div>
</div>
<div class="disc mono"><span>Branding</span><span>Marketing</span><span>Design</span><span>Strategy</span></div>
</div>
</section>
<div class="marquee" aria-hidden="true"><div class="track">{''.join(f"<span>{w}</span>" for w in ["Branding","Marketing & advertising","Design","Production","Technology","Fashion & merchandise","Strategy"]*2)}</div></div>

<section class="sec"><div class="wrap statement">
<div class="reveal"><p class="kicker">Who we are</p><h2 style="margin-top:22px">A 360 creative agency, rooted in Africa, built for the world.</h2></div>
<div class="reveal d1 lead"><p>AGUUJI exists to make creativity without borders: work that carries African heritage, language and living traditions into every channel and every market.</p>
<p>From first idea to final launch, one team handles strategy, identity, campaigns, content and the digital products that carry them. That keeps every touchpoint consistent, and every decision accountable.</p>
<p style="font-size:18px;margin-top:28px"><em>Reference, never replicate.</em> We credit and compensate the cultures and creators we draw from.</p></div>
</div></section>

<section class="sec on-linen" id="services"><div class="wrap">
<div class="sec-head"><div class="reveal"><p class="kicker">What we do</p><h2 style="margin-top:20px">Six disciplines. One team.</h2></div><p class="reveal d1">Pick one, or let us run the whole thing. Every service is built to work with the others.</p></div>
<div class="grid g3">{''.join(svc_card(s,i) for i,s in enumerate(SERVICES))}</div>
<p style="margin-top:34px" class="reveal"><a class="btn btn-dark" href="/services">Explore all services <span class="arr">→</span></a></p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><div class="reveal"><p class="kicker">Selected work</p><h2 style="margin-top:20px">The brand, in practice.</h2></div><p class="reveal d1">A look at how the AGUUJI identity travels across campaigns, content and products.</p></div>
<div class="work-grid">{''.join(tile(t,i,False,'' if i==0 else 'third') for i,t in enumerate(TILES[:4]))}</div>
<p style="margin-top:34px" class="reveal"><a class="btn btn-terra" href="/work">View all work <span class="arr">→</span></a></p>
</div></section>

<section class="sec on-dark"><div class="wrap">
<div class="sec-head"><div class="reveal"><p class="kicker">How we create</p><h2 style="margin-top:20px">Four creative dimensions.</h2></div><p class="reveal d1">Every project leans into one or more of these. Together they give the work depth, rooting and reach.</p></div>
<div class="grid g4">{''.join(f'<article class="dim{d[4]} reveal d{i%3+1}" style="background:{d[3]};{"border:1px solid rgba(250,248,245,.25)" if i==0 else ""}"><span class="n">{d[0]}</span><h3>{d[1]}</h3><p style="opacity:.85;font-size:16px">{d[2]}</p></article>' for i,d in enumerate(DIMS))}</div>
</div></section>

<section class="sec on-forest"><div class="wrap">
<div class="sec-head"><div class="reveal"><p class="kicker">What we talk about</p><h2 style="margin-top:20px">Seven content pillars.</h2></div><p class="reveal d1">The conversations that shape our publishing rhythm, from heritage and craft to technology and the studio itself.</p></div>
<div class="pillars reveal">{''.join(f'<span class="pillar"><b>0{i+1}</b>{p}</span>' for i,p in enumerate(PILLARS))}</div>
</div></section>
'''+cta()+footer()
write("index.html",home)

# ---------------- SERVICES
rows=''.join(f'''<div class="srow reveal" id="{s[0]}"><span class="n">{s[1]}</span><div><h3>{s[2]}</h3><p style="margin-top:16px;max-width:36ch">{s[4]}</p></div><div><ul>{''.join(f"<li>{x}</li>" for x in s[6])}</ul></div></div>''' for s in SERVICES)
steps=[("Listen","We start with your goals, your audience and the context you work in."),("Define","Strategy, positioning and a clear creative direction, agreed before design begins."),("Create","Concepts, craft and iteration with regular check-ins so nothing surprises you."),("Launch","Delivery, rollout and support, with guidelines so the work keeps its shape.")]
faq=[("How do you price projects?","Every project is scoped individually. Share your brief and goals through the contact form and we will reply with a proposal covering scope, timeline and cost."),
     ("Can you work on just one service?","Yes. Many clients start with a single discipline, such as an identity or a website. Because everything is built to work together, you can add more later."),
     ("Do you work with clients outside Nigeria?","Yes. AGUUJI is a Pan-African agency and we work with clients across Africa and beyond."),
     ("Who owns the work?","Once the project is paid for in full, you own the final deliverables. Specific terms are set out in the proposal."),
     ("How do we get started?","Send a short brief through the contact page. We will set up a call to talk through goals and next steps.")]
services=head("Services | AGUUJI Africa","Branding, marketing, design, production, technology and merchandise from one Pan-African creative team.","services")+header("services",True)+f'''
<section class="page-hero on-linen" style="background:var(--linen)">{rings(6,110,120)}<div class="wrap" style="position:relative"><p class="kicker">Services</p><h1 style="margin-top:24px">Everything under one roof.</h1><p class="lead">Six disciplines that work as one team, so your brand looks, sounds and behaves the same everywhere it shows up.</p></div></section>
<section class="sec"><div class="wrap">{rows}</div></section>
<section class="sec on-dark"><div class="wrap">
<div class="sec-head"><div class="reveal"><p class="kicker">Our process</p><h2 style="margin-top:20px">Simple, clear, collaborative.</h2></div></div>
<div class="grid g4 steps">{''.join(f'<div class="step reveal d{i%3+1}"><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(steps))}</div>
</div></section>
<section class="sec"><div class="wrap" style="max-width:960px">
<div class="sec-head"><div class="reveal"><p class="kicker">Questions</p><h2 style="margin-top:20px">Good to know.</h2></div></div>
{''.join(f"<details class='reveal'><summary>{q}</summary><p>{a}</p></details>" for q,a in faq)}
</div></section>
'''+cta()+footer()
write("services.html",services)

# ---------------- WORK
covers=[("ROOTS","Culture and heritage","var(--forest)","var(--alabaster)"),("PROCESS","Creative process","var(--terracotta)","var(--alabaster)"),("INSIGHT","Strategy and insight","var(--linen)","var(--charcoal)"),("FUTURE","Innovation and technology","var(--charcoal)","var(--alabaster)"),("STORIES","Client stories","var(--amber)","var(--charcoal)"),("VOICES","Pan-African voices","var(--celadon)","var(--charcoal)")]
work=head("Work | AGUUJI Africa","A look at how the AGUUJI identity travels across campaigns, content, digital and merchandise.","work")+header("work",True)+f'''
<section class="page-hero" style="background:var(--alabaster)">{rings(6,110,120)}<div class="wrap" style="position:relative;color:var(--terracotta)"><p class="kicker">Work</p><h1 style="margin-top:24px;color:var(--charcoal)">The brand, in practice.</h1><p class="lead" style="color:var(--charcoal)">Showcase pieces from the AGUUJI brand system: campaigns, content, digital and merchandise.</p></div></section>
<section class="sec" style="padding-top:20px"><div class="wrap">
<div class="filters" role="group" aria-label="Filter work"><button class="chip" data-filter="all" aria-pressed="true">All</button><button class="chip" data-filter="brand" aria-pressed="false">Brand</button><button class="chip" data-filter="campaign" aria-pressed="false">Campaign</button><button class="chip" data-filter="digital" aria-pressed="false">Digital</button><button class="chip" data-filter="merch" aria-pressed="false">Merchandise</button></div>
<div class="work-grid">{''.join(tile(t,i,True,['wide','third','third','third','',''][i]) for i,t in enumerate(TILES))}</div>
</div></section>
<section class="sec on-linen"><div class="wrap">
<div class="sec-head"><div class="reveal"><p class="kicker">Editorial series</p><h2 style="margin-top:20px">Six series, one rhythm.</h2></div><p class="reveal d1">Recurring series carry the content pillars into the studio’s publishing calendar.</p></div>
<div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(200px,1fr))">{''.join(f'<div class="cover reveal d{i%3+1}" style="background:{c[2]};color:{c[3]};aspect-ratio:4/5;font-size:clamp(28px,3vw,42px);border-radius:14px;padding:20px"><small style="font-size:11px">AGUUJI · SERIES 0{i+1}</small><div>{c[0]}<br><small style="font-size:11px;opacity:.8">{c[1].upper()}</small></div></div>' for i,c in enumerate(covers))}</div>
<p style="margin-top:28px;font-size:14px;opacity:.7">Portrait photography by Andrey Zvyagintsev on Unsplash.</p>
</div></section>
'''+cta()+footer()
write("work.html",work)

# ---------------- ABOUT
about=head("About | AGUUJI Africa","AGUUJI is a Pan-African creative agency, rooted in African heritage and built for the world.","about")+header("about",True)+f'''
<section class="page-hero on-terra" style="background:var(--terracotta);color:var(--alabaster)">{rings(6,110,120)}<div class="wrap" style="position:relative"><p class="kicker" style="color:var(--charcoal)">About</p><h1 style="margin-top:24px">Rooted in Africa. Built for the world.</h1></div></section>
<section class="sec"><div class="wrap about-split">
<div class="photo reveal"><img src="/assets/img/portrait.jpg" alt="Portrait in teal and red studio light" loading="lazy"></div>
<div class="reveal d1"><p class="kicker">Our story</p><h2 style="font-size:clamp(34px,4.4vw,60px);margin:22px 0 26px">A creative agency without borders.</h2>
<p class="lead">AGUUJI is a Pan-African creative agency. We combine branding, marketing, design, production and technology so brands can speak with one confident voice.</p>
<p style="margin-top:20px;max-width:56ch">Our work draws on African heritage, language and living traditions, and meets the world with modern, diverse and specific storytelling. We avoid cliché. We show the continent as it is: contemporary, varied and full of ideas.</p>
<p style="margin-top:20px;max-width:56ch">AGUUJI was founded by John Agu, who leads the agency’s direction and growth.</p></div>
</div></section>
<section class="sec on-dark"><div class="wrap">
<div class="grid g4">
<div class="stat reveal"><b>6</b><span>Core services</span></div>
<div class="stat reveal d1"><b>4</b><span>Creative dimensions</span></div>
<div class="stat reveal d2"><b>7</b><span>Content pillars</span></div>
<div class="stat reveal d3"><b>1</b><span>Continent, no borders</span></div>
</div></div></section>
<section class="sec"><div class="wrap">
<div class="sec-head"><div class="reveal"><p class="kicker">How we work</p><h2 style="margin-top:20px">Three principles.</h2></div></div>
<div class="grid g3">
<article class="svc c-linen reveal"><div><span class="n">01</span><h3>Reference, never replicate</h3><p>We interpret African cultures with respect and research, never copy them.</p></div></article>
<article class="svc c-forest reveal d1"><div><span class="n">02</span><h3>Credit and compensate</h3><p>We credit and compensate the cultures and creators we draw from.</p></div></article>
<article class="svc c-terra reveal d2"><div><span class="n">03</span><h3>Avoid cliché</h3><p>We show the continent as modern, diverse and specific.</p></div></article>
</div>
</div></section>
'''+cta()+footer()
write("about.html",about)

# ---------------- CONTACT
contact=head("Contact | AGUUJI Africa","Tell us about your project. We reply within two working days.","contact")+header("contact",True)+f'''
<section class="page-hero" style="background:var(--linen)">{rings(6,110,120)}<div class="wrap" style="position:relative"><p class="kicker">Contact</p><h1 style="margin-top:24px">Start a project.</h1><p class="lead">Tell us what you are building. We reply within two working days.</p></div></section>
<section class="sec"><div class="wrap contact-grid">
<div class="contact-info reveal"><p class="kicker">Email</p><a href="mailto:{EMAIL}">{EMAIL}</a>
<p class="kicker">Based in</p><p style="margin:10px 0 28px;font-size:20px">Nigeria, working across Africa.</p>
<p class="kicker">Follow</p><p style="margin-top:10px;font-size:18px">X · LinkedIn · Facebook · YouTube · Behance</p></div>
<form id="contact-form" class="reveal d1" data-to="{EMAIL}" data-endpoint="">
<div class="row2"><div class="field"><label for="name">Name</label><input id="name" name="name" required autocomplete="name"></div><div class="field"><label for="email">Email</label><input id="email" name="email" type="email" required autocomplete="email"></div></div>
<div class="field"><label for="company">Company (optional)</label><input id="company" name="company" autocomplete="organization"></div>
<div class="row2"><div class="field"><label for="service">Service</label><select id="service" name="service"><option>Branding & identity</option><option>Marketing & advertising</option><option>Design</option><option>Production</option><option>Technology</option><option>Fashion & merchandise</option><option>Not sure yet</option></select></div>
<div class="field"><label for="budget">Budget</label><select id="budget" name="budget"><option>Not sure yet</option><option>Under $2,000</option><option>$2,000 – $5,000</option><option>$5,000 – $15,000</option><option>$15,000+</option></select></div></div>
<div class="field"><label for="message">About your project</label><textarea id="message" name="message" required></textarea></div>
<button class="btn btn-terra" type="submit" style="justify-self:start">Send message <span class="arr">→</span></button>
<p class="form-note">By sending this form you agree that we may contact you about your enquiry.</p>
<div id="toast" class="toast" role="status" aria-live="polite"></div>
</form>
</div></section>
'''+footer()
write("contact.html",contact)

# ---------------- 404
nf=head("Page not found | AGUUJI Africa","This page could not be found.","404")+header("404",True)+'''
<section class="page-hero" style="background:var(--forest);color:var(--alabaster);min-height:80vh;display:flex;align-items:center"><div class="wrap"><p class="kicker" style="color:var(--amber)">404</p><h1 style="margin-top:24px">Lost without borders.</h1><p class="lead">That page does not exist, but plenty of others do.</p><p style="margin-top:28px"><a class="btn btn-light" href="/">Back home <span class="arr">→</span></a></p></div></section>
'''+footer()
write("404.html",nf)
print("built")
