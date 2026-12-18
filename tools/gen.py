#!/usr/bin/env python3
"""Builds ACT inner pages + shared css/js, and patches index.html nav/footer/services."""
import re, html, json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
E = html.escape
LOGO = '<svg viewBox="0 0 424 100" width="{w}" height="{h}" aria-hidden="true"><path d="M0 100 L55 0 H75 L130 100 H112 L65 14.5 L18 100 Z" fill="{c}"/><path d="M38.9 62 H91.1 L98.8 76 H31.2 Z" fill="{c}"/><path d="M292 0 H202 A50 50 0 0 0 202 100 H292 V85 H210 A35 35 0 0 1 210 15 H292 Z" fill="#1FBF8F"/><circle cx="240" cy="50" r="8" fill="{c}"/><path d="M314 0 H424 V15 H377.5 V100 H360.5 V15 H314 Z" fill="{c}"/></svg>'

LOGOTAG = ('<svg class="lt" viewBox="0 0 424 134" width="132" height="42" aria-hidden="true">'
  '<path d="M0 100 L55 0 H75 L130 100 H112 L65 14.5 L18 100 Z" fill="#fff"/><path d="M38.9 62 H91.1 L98.8 76 H31.2 Z" fill="#fff"/>'
  '<path d="M292 0 H202 A50 50 0 0 0 202 100 H292 V85 H210 A35 35 0 0 1 210 15 H292 Z" fill="#1FBF8F"/><circle cx="240" cy="50" r="8" fill="#fff"/>'
  '<path d="M314 0 H424 V15 H377.5 V100 H360.5 V15 H314 Z" fill="#fff"/>'
  '<text x="0" y="132" textLength="424" lengthAdjust="spacingAndGlyphs" fill="#fff" fill-opacity=".85" style="font:19px Michroma,Arial,sans-serif">ADVANCED CRESCENT TRADING</text></svg>')

BASE='https://www.actgulf.com/'
ORG={"@context":"https://schema.org","@type":"Organization","@id":BASE+"#org","name":"Advanced Crescent Trading FZC LLC","alternateName":["ACT","الهلال المتقدم للتجارة"],
 "url":BASE,"logo":BASE+"img/icon-512.png","image":BASE+"img/og-image.jpg","email":"info@actgulf.com","telephone":"+968 9248 5155",
 "description":"General trading and petrochemical trading company in Sohar Free Zone, Oman, supplying chemicals, solvents and industrial products to businesses across the GCC.",
 "address":{"@type":"PostalAddress","streetAddress":"Sohar Free Zone","addressLocality":"Sohar","addressRegion":"North Al Batinah","addressCountry":"OM"},
 "areaServed":["Oman","United Arab Emirates","Saudi Arabia","Qatar","Bahrain","Kuwait"],
 "contactPoint":{"@type":"ContactPoint","telephone":"+968 9248 5155","email":"info@actgulf.com","contactType":"sales","availableLanguage":["English","Arabic"]}}
def ld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False)+'</script>'
def crumbs(items): return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(n,u) in enumerate(items)]}
def faqld(qa): return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qa]}
def seo(path,title,desc,extra=()):
    url=BASE+('' if path=='index.html' else path)
    t=E(title);d=E(desc)
    return f"""<title>{t}</title>
<meta name="description" content="{d}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#05322B">
<meta name="author" content="Advanced Crescent Trading FZC LLC">
<meta name="geo.region" content="OM-BS"><meta name="geo.placename" content="Sohar">
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="ACT · Advanced Crescent Trading">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}img/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="ACT logo over petrochemical storage spheres in Sohar, Oman"><meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{d}"><meta name="twitter:image" content="{BASE}img/og-image.jpg">
{ld(ORG)}
{''.join(ld(x) for x in extra)}"""

SVCS = [
 dict(slug='storage', name='Storage solutions', img='svc-storage', img2='spheres',
  h1='Stock held close to your plant',
  intro='Tank and warehouse space in Sohar, so the chemicals you depend on are a short drive from your production line instead of a long voyage away.',
  over='Holding stock near your site takes the risk out of long lead times. ACT arranges bulk tank storage for liquids and covered warehouse space for packed goods in and around Sohar Free Zone, and keeps you informed of what is in stock at all times.',
  feats=[('Bulk tank storage','Space for liquid chemicals and solvents, segregated by product and grade.'),
         ('Warehouse for packed goods','Drums, IBCs and bags stored under cover, on racks, ready to dispatch.'),
         ('Stock reporting','Regular updates on levels and movements, so you know what is available.'),
         ('Safe handling','Products stored and moved according to their safety data sheets.')],
  steps=[('Agree volumes','We confirm the products, grades and quantities you want held in Sohar.'),
         ('Receive and inspect','Material is checked, documented and placed into storage on arrival.'),
         ('Call off when needed','Release stock by order, and we arrange delivery to your plant.')],
  prods=['Alcohols','Glycols','Hydrocarbons','Ketones','Esters','Glycol ethers'],
  faq=[('Where is the storage located?','In and around Sohar Free Zone, close to the port and main road links.'),
       ('Can you store hazardous chemicals?','Storage is arranged to match each product\u2019s safety requirements; tell us the product and we will confirm what is possible.'),
       ('How do I release stock?','Send a call-off with the quantity and delivery address, and we schedule the dispatch.')]),
 dict(slug='drumming', name='Drumming & packing', img='svc-drum', img2='fleet-van',
  h1='Bulk product, packed your way',
  intro='Chemicals filled from bulk into drums, IBCs or smaller packs, labelled and documented for your plant or your customers.',
  over='Not every buyer needs a full tanker. ACT arranges filling of bulk product into the pack size that suits you, with correct hazard labels, batch details and documents on every unit.',
  feats=[('Steel and plastic drums','Standard 200-litre drums for solvents and liquid chemicals.'),
         ('IBC totes','1,000-litre intermediate bulk containers for mid-size volumes.'),
         ('Smaller packs','Cans and pails for samples, trials and specialty use.'),
         ('Labels and documents','Hazard labels, batch numbers and safety data with every shipment.')],
  steps=[('Choose your pack','Tell us the product, pack type, quantity and any labelling needs.'),
         ('Fill and label','Product is filled, sealed, weighed and labelled to specification.'),
         ('Palletise and ship','Packs are palletised, wrapped and dispatched by road or sea.')],
  prods=['Alcohols','Esters','Ketones','Glycol ethers','Automotive fluids','Ethanolamines'],
  faq=[('What is the minimum order?','It depends on the product and pack type; ask for a quote with your quantity.'),
       ('Can you print our brand on the labels?','Private labelling can be discussed for regular orders.'),
       ('Do packs come with documents?','Yes, each shipment includes safety data sheets and a certificate of analysis.')]),
 dict(slug='blending', name='Blending & tolling', img='svc-blend', img2='pipes',
  h1='Blends made to your formula',
  intro='Custom chemical blends and toll processing, produced to your specification and checked batch by batch.',
  over='When you need a mixture rather than a single product, ACT arranges blending to your formulation. Your recipe stays confidential, and every batch is tested against the agreed specification before it leaves.',
  feats=[('Custom blends','Solvent mixtures, coolant concentrates and other formulations to order.'),
         ('Toll processing','Your raw materials processed to your recipe.'),
         ('Batch quality control','Each batch sampled and tested before release.'),
         ('Confidential formulas','Your formulations kept private and used only for your orders.')],
  steps=[('Share the specification','Send the formula or target specification and expected volumes.'),
         ('Trial and approve','A trial batch is made and tested for your approval.'),
         ('Produce and deliver','Approved blends are produced, packed and shipped on schedule.')],
  prods=['Glycols','Glycol ethers','Hydrocarbons','Alcohols','Automotive fluids','Plasticizers'],
  faq=[('Can you match an existing product?','Share its specification or data sheet and we will look at what is possible.'),
       ('Is a trial batch possible?','Yes, trials are part of the approval process before full production.'),
       ('Who owns the formula?','You do. Your formulations are used only for your orders.')]),
 dict(slug='delivery', name='Just-in-time delivery', img='svc-jit', img2='fleet-tanker',
  h1='Material that arrives when your line needs it',
  intro='Scheduled call-offs by road and sea, so your plant runs without overstocking or running dry.',
  over='ACT plans deliveries around your production, not around a shipping calendar. Regular call-offs, road tankers across Oman and the GCC, and sea freight from Sohar port keep material arriving at the right time.',
  feats=[('Scheduled call-offs','Agreed delivery plans based on your consumption.'),
         ('Road tankers','Bulk liquid delivery across Oman and to neighbouring GCC countries.'),
         ('Sea freight from Sohar','Export shipments through Sohar port to the wider region.'),
         ('Shipment updates','Clear updates from dispatch to delivery.')],
  steps=[('Share your forecast','Tell us expected monthly volumes and delivery points.'),
         ('Agree a schedule','We set call-off dates and quantities that match your plan.'),
         ('Deliver and review','Material arrives on time, and the plan adjusts as demand changes.')],
  prods=['Hydrocarbons','Glycols','Alcohols','Monomers','Ketones','Automotive fluids'],
  faq=[('Which countries do you deliver to?','Across Oman by road, and to GCC and regional markets by road or sea from Sohar.'),
       ('Can the schedule change?','Yes, call-offs can be adjusted when your production plan changes.'),
       ('Do you deliver in bulk and packed?','Both. Bulk by road tanker, packed goods by truck or container.')]),
 dict(slug='account', name='Account management', img='svc-account', img2='engineer',
  h1='One contact for every order',
  intro='A dedicated account manager for pricing, documents, forecasts and order tracking, so you deal with one person, not a queue.',
  over='Buying chemicals involves quotes, specifications, documents and logistics. Your ACT account manager keeps it all in one place, answers quickly and knows your products and plant.',
  feats=[('Dedicated contact','One account manager who knows your business.'),
         ('Pricing and quotes','Clear quotations with terms, packing and delivery spelled out.'),
         ('Forecast planning','Help planning volumes ahead to secure supply and price.'),
         ('Documents in one place','Safety data, certificates and shipping papers for every order.')],
  steps=[('Meet your manager','We learn your products, volumes and delivery points.'),
         ('Plan supply together','Quotes, forecasts and schedules agreed in advance.'),
         ('Order with ease','Every order, document and delivery handled through one contact.')],
  prods=['Alcohols','Glycols','Ketones','Esters','Monomers','Other chemicals'],
  faq=[('How do I get an account manager?','Send your first enquiry and we will assign a contact for your company.'),
       ('Can I get prices on a regular basis?','Yes, regular price updates can be arranged for frequent buyers.'),
       ('What documents can you provide?','Safety data sheets, certificates of analysis and export documents.')]),
]

ICONS = [
 '<path d="M4 20h18M6 20V9l7-4 7 4v11M10 20v-6h6v6"/>',
 '<rect x="5" y="4" width="16" height="18" rx="2"/><path d="M5 10h16M5 16h16"/>',
 '<path d="M5 19V9M11 19V5M17 19v-7M3 21h20"/>',
 '<path d="M13 3l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V6z"/><path d="M9 13l3 3 5-6"/>',
]

def nav(prefix_home):
    h = prefix_home
    items = ''.join(f'<a href="service-{v["slug"]}.html"><img src="img/{v["img"]}.jpg" alt=""><span>{E(v["name"])}<small>Explore ↗</small></span></a>' for v in SVCS)
    return f'''<nav class="top" id="nav"><div class="wrap in">
  <a class="logo" href="index.html" aria-label="ACT home">{LOGOTAG}</a>
  <div class="links">
    <a href="index.html">Home</a><a href="about.html">About</a><a href="{h}#products">Products</a><a href="{h}#industries">Industries</a>
    <div class="dd"><button type="button" class="ddb" aria-expanded="false">Services <i>▾</i></button><div class="ddp">{items}</div></div>
    <a href="contact.html">Contact</a>
  </div>
  <a class="cta" href="contact.html">Get in touch</a>
  <button type="button" class="burger" id="burger" aria-label="Open menu" aria-expanded="false"><i></i><i></i></button>
</div></nav>
<div class="mm" id="mm" aria-hidden="true"><div class="wrap">
  <a href="index.html">Home</a><a href="about.html">About</a><a href="index.html#products">Products</a><a href="index.html#industries">Industries</a>
  <p>Services</p>{''.join(f'<a class="s" href="service-{v["slug"]}.html">{E(v["name"])}</a>' for v in SVCS)}
  <a href="contact.html">Contact</a>
  <div class="mmf">+968 9248 5155 · info@actgulf.com<br>Sohar Free Zone, Oman</div>
</div></div>'''

def footer():
    return f'''<footer><div class="wrap">
  <div class="big" aria-hidden="true">ACT</div>
  <div class="g">
    <div>{LOGO.format(w=140,h=33,c="#fff")}
      <p lang="ar" dir="rtl" style="font-family:'Noto Kufi Arabic',Tahoma,sans-serif;text-align:left;color:#fff;margin:16px 0 4px">الهلال المتقدم للتجارة</p>
      <p style="margin:0">General trading and petrochemical trading from Sohar Free Zone, Oman.</p></div>
    <div><h4>Company</h4><a href="about.html">About ACT</a><a href="index.html#products">Products</a><a href="index.html#industries">Industries</a><a href="contact.html">Contact</a></div>
    <div><h4>Services</h4>{''.join(f'<a href="service-{v["slug"]}.html">{E(v["name"])}</a>' for v in SVCS)}</div>
    <div><h4>Get in touch</h4><a href="tel:+96892485155">+968 9248 5155</a><a href="mailto:info@actgulf.com">info@actgulf.com</a><a href="contact.html">Sohar Free Zone, Oman</a><a href="contact.html">Send an enquiry</a></div>
  </div>
  <div class="bt"><span>© 2026 Advanced Crescent Trading FZC LLC</span><span>Sohar Free Zone · Sultanate of Oman</span></div>
</div></footer>'''

PRODS = ['Alcohols','Automotive & performance fluids','Chlorinated solvents','Esters','Ethanolamines','Glycol ethers & esters','Glycols','Hydrocarbons','Ketones','Monomers','Plasticizers','Other chemicals']

def form(sel=''):
    opts = ''.join(f'<option{" selected" if p==sel else ""}>{E(p)}</option>' for p in PRODS)
    sv = ''.join(f'<option>{E(v["name"])}</option>' for v in SVCS)
    return f'''<form class="f rv">
    <div class="two"><label>Name<input name="nm" autocomplete="name" required></label><label>Company<input name="co" autocomplete="organization"></label></div>
    <div class="two"><label>Email<input name="em" type="email" autocomplete="email" required></label><label>Phone<input name="ph" type="tel" autocomplete="tel"></label></div>
    <div class="two"><label>Product family<select name="pr">{opts}</select></label><label>Service<select name="sv"><option>Supply only</option>{sv}</select></label></div>
    <label>Message<textarea name="ms" placeholder="Grade, quantity, packing, destination…"></textarea></label>
    <button class="btn" type="submit" style="justify-self:start"><span>Send enquiry</span> <i>↗</i></button>
    <div class="ok" role="status">Thank you. Your email app should open with the enquiry ready to send. If it doesn’t, email us at <a href="mailto:info@actgulf.com">info@actgulf.com</a>.</div>
  </form>'''

def cta():
    return f'''<section class="band cta" id="contact"><canvas class="fxc" aria-hidden="true"></canvas><div class="wrap g">
  <div><div class="lab rv" style="color:#C4DAD3">Contact</div><h2>Ready to talk supply?</h2>
    <p class="rv">Tell us the product, grade, quantity and destination. Our team will come back with availability and a quotation.</p>
    <div class="info rv"><span>Advanced Crescent Trading FZC LLC</span><span>Sohar Free Zone, Sohar, Sultanate of Oman</span><span>Phone: <a href="tel:+96892485155">+968 9248 5155</a></span><span>Email: <a href="mailto:info@actgulf.com">info@actgulf.com</a></span></div></div>
  {form()}
</div></section>'''

HEAD = '''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{seo}
<meta name="claude:search" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Unbounded:wght@300;400;500&family=Inter:wght@400;500;600&family=Michroma&family=Noto+Kufi+Arabic:wght@500&display=swap">
<link rel="stylesheet" href="css/site.css"><link rel="stylesheet" href="css/pages.css">
</head><body class="inner">
<div id="wp" aria-hidden="true"><i></i></div><div id="bar"></div>
'''

def phero(crumb, label, h1, intro, img, alt, chip=None, btn2=None):
    chip_html = f'<div class="chip"><b>{chip[0]}</b><span>{E(chip[1])}</span></div>' if chip else ''
    b2 = f'<a class="btn ghost2 mg" href="{btn2[1]}"><span>{E(btn2[0])}</span> <i>↓</i></a>' if btn2 else ''
    return f'''<header class="ph"><canvas class="fxp" aria-hidden="true"></canvas><div class="wrap phg">
  <div class="pht">
    <div class="crumb ldin" style="--d:.1s"><a href="index.html">Home</a><span>/</span>{crumb}</div>
    <div class="lab ldin" style="--d:.2s;color:#C4DAD3">{E(label)}</div>
    <h1 class="sp">{E(h1)}</h1>
    <p class="ldin" style="--d:.7s">{E(intro)}</p>
    <div class="btns ldin" style="--d:.85s"><a class="btn mg" href="contact.html"><span>Request a quote</span> <i>↗</i></a>{b2}</div>
  </div>
  <div class="phi"><div class="mask"><img src="img/{img}.jpg" alt="{E(alt)}"></div>{chip_html}<div class="ring" aria-hidden="true"></div></div>
</div></header>'''

def page(fname, title, desc, body, home_hash='index.html', stitle='', sdesc='', extra=()):
    doc = HEAD.replace('{seo}', seo(fname, stitle or title, sdesc or desc, extra)).replace('{desc}', E(desc)) + nav(home_hash) + '\n<main>' + body + '</main>\n' + footer() + '\n<script src="js/common.js"></script><script src="js/inner.js"></script>\n</body></html>\n'
    open(fname, 'w').write(doc)

STT={'storage':('Chemical Storage in Sohar, Oman | ACT','Bulk tank and warehouse storage for chemicals and solvents in Sohar Free Zone, Oman. Hold stock close to your plant with ACT. Request a quote.'),
 'drumming':('Chemical Drumming & Packing in Oman | ACT','Bulk chemicals filled into drums, IBCs and smaller packs in Sohar, Oman, with hazard labels and documents. Packing to your specification by ACT.'),
 'blending':('Chemical Blending & Toll Processing, Oman | ACT','Custom chemical blends and toll processing in Oman, made to your formula and tested batch by batch. Confidential formulations with ACT.'),
 'delivery':('Just-in-Time Chemical Delivery, Oman & GCC | ACT','Scheduled chemical deliveries by road tanker across Oman and the GCC and by sea from Sohar port. Supply planned around your production.'),
 'account':('Chemical Supply Account Management | ACT Oman','One dedicated contact for chemical pricing, forecasts, documents and order tracking. Account management for buyers across Oman and the GCC.')}
# ---------------- service pages ----------------
for k, v in enumerate(SVCS):
    feats = ''.join(f'<div class="fc rv" style="transition-delay:{i*.08}s"><div class="ic"><svg width="26" height="26" viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="1.6">{ICONS[i]}</svg></div><small>0{i+1}</small><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i,(t,d) in enumerate(v['feats']))
    steps = ''.join(f'<div class="st"><div class="nd">0{i+1}</div><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i,(t,d) in enumerate(v['steps']))
    prods = ''.join(f'<a class="pchip" href="index.html#products">{E(p)}<i>↗</i></a>' for p in v['prods'])
    faq = ''.join(f'<details{" open" if i==0 else ""}><summary>{E(q)}</summary><p>{E(a)}</p></details>' for i,(q,a) in enumerate(v['faq']))
    others = [o for o in SVCS if o is not v]
    oc = ''.join(f'<a class="oc rv" style="transition-delay:{i*.08}s" href="service-{o["slug"]}.html"><img src="img/{o["img"]}.jpg" alt="" loading="lazy"><div><small>0{SVCS.index(o)+1}</small><h3>{E(o["name"])}</h3><span>Explore ↗</span></div></a>' for i,o in enumerate(others))
    nxt = SVCS[(k+1) % len(SVCS)]
    body = phero(f'<a href="index.html#services">Services</a><span>/</span><em>{E(v["name"])}</em>', f'Service 0{k+1}', v['h1'], v['intro'], v['img'], v['name'], chip=(f'0{k+1}', v['name']), btn2=('How it works', '#how')) + f'''
<section class="band ov"><div class="wrap ovg">
  <div><div class="lab rv">Overview</div><p class="lead" data-lit>{E(v["over"])}</p></div>
  <div class="ovi ri"><img src="img/{v["img2"]}.jpg" alt="" loading="lazy"></div>
</div></section>
<section class="band mist"><div class="wrap">
  <div class="lab rv">What’s included</div><h2>What you get with<br>{E(v["name"].lower())}</h2>
  <div class="fgrid">{feats}</div>
</div></section>
<section class="band dark lat" id="how"><div class="orb" aria-hidden="true"></div><div class="wrap" style="position:relative;z-index:1">
  <div class="lab rv">How it works</div><h2>Three simple steps</h2>
  <div class="pl"><div class="track"></div><div class="fill"></div><div class="steps">{steps}</div></div>
</div></section>
<section class="band"><div class="wrap two2">
  <div><div class="lab rv">Related products</div><h2>Often used with<br>this service</h2></div>
  <div class="pchips rv">{prods}</div>
</div></section>
<section class="band faq"><div class="wrap g"><div><div class="lab rv">FAQ</div><h2>Questions about<br>this service</h2></div><div class="rv">{faq}</div></div></section>
<section class="band"><div class="wrap">
  <div class="ohead"><div><div class="lab rv">More services</div><h2>Explore other services</h2></div>
  <a class="nextl rv" href="service-{nxt["slug"]}.html"><small>Next service</small><b>{E(nxt["name"])} →</b></a></div>
  <div class="ogrid">{oc}</div>
  <p class="note">Services to be confirmed with ACT; some may be delivered through partner facilities in Sohar.</p>
</div></section>
''' + cta()
    st,sd=STT[v['slug']]
    svc={"@context":"https://schema.org","@type":"Service","name":v['name'],"serviceType":v['name'],"description":v['over'],"provider":{"@id":BASE+"#org"},"areaServed":["Oman","GCC"],"url":BASE+f"service-{v['slug']}.html","image":BASE+f"img/{v['img']}.jpg"}
    page(f'service-{v["slug"]}.html', f'{v["name"]} · ACT', f'ACT {v["name"]} service page: {v["intro"]}', body, stitle=st, sdesc=sd,
         extra=(svc, crumbs([('Home',''),('Services','index.html#services'),(v['name'],f"service-{v['slug']}.html")]), faqld(v['faq'])))

# ---------------- about ----------------
why = [('port','Next to Sohar port','A deep-water port linking Oman to the Gulf, the Indian subcontinent, Asia and East Africa.'),
       ('spheres','Inside an industrial cluster','Refining, petrochemical and polymer plants nearby, so supply is close at hand.'),
       ('road','Free-zone advantages','Sohar Free Zone status and road links across Oman and into the GCC.')]
whyh = ''.join(f'<div class="wc rv" style="transition-delay:{i*.1}s"><div class="wci ri"><img src="img/{a}.jpg" alt="" loading="lazy"></div><small>0{i+1}</small><h3>{E(b)}</h3><p>{E(c)}</p></div>' for i,(a,b,c) in enumerate(why))
pchips = ''.join(f'<a class="pchip" href="index.html#products">{E(p)}<i>↗</i></a>' for p in PRODS)
tl = [('Sourcing','Producers in Sohar and abroad'),('Trading','Grades, prices and terms agreed'),('Logistics','Storage, packing and shipping'),('Delivery','To plants across the region')]
tlh = ''.join(f'<div class="tl rv" style="transition-delay:{i*.1}s"><i></i><small>0{i+1}</small><h3>{E(a)}</h3><p>{E(b)}</p></div>' for i,(a,b) in enumerate(tl))
about = phero('<em>About</em>', 'About ACT', 'Built in Sohar, trading across the region', 'Advanced Crescent Trading is an Omani general trading and petrochemical trading company based in Sohar Free Zone, connecting producers with the manufacturers who need their products.', 'flags', 'ACT flags in Sohar Free Zone', chip=('FZC','Sohar Free Zone, Oman'), btn2=('Our story','#story')) + f'''
<section class="band ov" id="story"><div class="wrap ovg">
  <div><div class="lab rv">Our story</div>
    <p class="lead" data-lit>Our Arabic name, Al Hilal Al Mutaqaddim, means “the advanced crescent”. The crescent marks a new beginning, and that is what we aim to be for our customers: a modern, dependable way to buy chemicals in Oman.</p>
    <p class="rv sub">From our base in Sohar Free Zone we source solvents, intermediates and additives from producers in Oman and abroad, and deliver them to manufacturers across the GCC and the wider region, with the documents and care that chemical trade demands.</p></div>
  <div class="ovi ri"><img src="img/dhow.jpg" alt="Traditional Omani dhow" loading="lazy"></div>
</div></section>
<section class="band mist"><div class="wrap">
  <div class="stats" id="stats" style="margin-top:0;border-top:0">
    <div class="stat rv"><b data-n="12">0</b><span>Product families</span></div>
    <div class="stat rv" style="transition-delay:.1s"><b data-n="12">0</b><span>Industries served</span></div>
    <div class="stat rv" style="transition-delay:.2s"><b data-n="5">0</b><span>Trade services</span></div>
    <div class="stat rv" style="transition-delay:.3s"><b data-n="6">0</b><span>GCC markets in reach</span></div>
  </div>
</div></section>
<section class="band"><div class="wrap">
  <div class="lab rv">Mission &amp; vision</div><h2>Why we exist</h2>
  <div class="mv">
    <div class="mvc rv"><small>Mission</small><h3>Make chemical supply simple and dependable</h3><p>Supply the right product, at the right grade, on time and with complete documents, so our customers can focus on production.</p></div>
    <div class="mvc dk rv" style="transition-delay:.12s"><small>Vision</small><h3>The trusted chemical trading partner from Oman</h3><p>Be the first call for manufacturers in the GCC and beyond who need chemicals from a reliable, responsive partner.</p></div>
  </div>
</div></section>
<section class="band dark lat"><div class="orb" aria-hidden="true"></div><div class="wrap" style="position:relative;z-index:1">
  <div class="lab rv">What we do</div><h2>From producer<br>to production line</h2>
  <div class="tls">{tlh}</div>
</div></section>
<section class="band"><div class="wrap">
  <div class="lab rv">Why Sohar</div><h2>The right place<br>to trade from</h2>
  <div class="wgrid">{whyh}</div>
</div></section>
<section class="band mist"><div class="wrap two2">
  <div><div class="lab rv">What we trade</div><h2>Twelve product<br>families</h2></div>
  <div class="pchips rv">{pchips}</div>
</div></section>
<section class="band"><div class="wrap">
  <div class="ohead"><div><div class="lab rv">Services</div><h2>How we help</h2></div></div>
  <div class="ogrid five">{''.join(f'<a class="oc rv" style="transition-delay:{i*.06}s" href="service-{o["slug"]}.html"><img src="img/{o["img"]}.jpg" alt="" loading="lazy"><div><small>0{i+1}</small><h3>{E(o["name"])}</h3><span>Explore ↗</span></div></a>' for i,o in enumerate(SVCS))}</div>
</div></section>
''' + cta()
page('about.html', 'About · ACT', 'About Advanced Crescent Trading: story, mission and vision, what we do and why Sohar.', about, stitle='About ACT | General & Petrochemical Trading, Oman', sdesc='ACT is an Omani general trading and petrochemical trading company in Sohar Free Zone. Learn our story, mission, values and why we trade from Sohar.', extra=({"@context":"https://schema.org","@type":"AboutPage","url":BASE+"about.html","about":{"@id":BASE+"#org"}}, crumbs([('Home',''),('About','about.html')])))

# ---------------- contact ----------------
cities = [('Sohar',56.75,24.35,1,10,-10,'start'),('Muscat',58.4,23.6,0,10,14,'start'),('Dubai',55.3,25.2,0,-4,-10,'end'),('Abu Dhabi',54.4,24.45,0,-10,14,'end'),('Doha',51.5,25.3,0,-10,4,'end'),('Manama',50.6,26.2,0,-10,4,'end'),('Riyadh',46.7,24.7,0,10,4,'start'),('Kuwait City',48.0,29.4,0,10,4,'start'),('Karachi',67.0,24.9,0,10,4,'start'),('Mumbai',72.9,19.1,0,-10,4,'end'),('Salalah',54.1,17.0,0,10,4,'start')]
P = lambda lon,lat: (round((lon-45)*31), round((30.5-lat)*31))
sx, sy = P(56.75, 24.35)
routes = ''.join(f'<path class="rt" style="--d:{i*.18}s" d="M{sx} {sy} Q{(sx+x)//2} {min(sy,y)-40-abs(sx-x)//5} {x} {y}"/>' for i,(n,lo,la,m,dx,dy,an) in enumerate(cities) if not m for x,y in [P(lo,la)])
dots = ''.join(f'<g class="ct{" me" if m else ""}" transform="translate({x} {y})"><circle r="{6 if m else 3.5}"/>{"<circle class=pg r=6 /><circle class=pg r=6 style=animation-delay:1s />" if m else ""}<text x="{dx}" y="{dy}" text-anchor="{an}">{n}</text></g>' for n,lo,la,m,dx,dy,an in cities for x,y in [P(lo,la)])
grid = ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="440"/>' for x in range(0,900,60)) + ''.join(f'<line x1="0" y1="{y}" x2="900" y2="{y}"/>' for y in range(0,440,60))
contact = phero('<em>Contact</em>', 'Contact', 'Let’s talk about your next order', 'Ask for a quotation, check availability or arrange a call with our team in Sohar Free Zone.', 'svc-account', 'ACT team reviewing a shipment plan', chip=('SFZ','Sohar Free Zone, Oman'), btn2=('Send an enquiry','#form')) + f'''
<section class="band"><div class="wrap">
  <div class="ccards">
    <a class="cc rv" href="tel:+96892485155"><div class="ic"><svg width="26" height="26" viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M6 3h4l2 5-3 2a12 12 0 0 0 5 5l2-3 5 2v4a2 2 0 0 1-2 2C11 20 4 13 4 5a2 2 0 0 1 2-2z"/></svg></div><small>Call us</small><h3>+968 9248 5155</h3><span>Tap to call ↗</span></a>
    <div class="cc rv" style="transition-delay:.1s"><div class="ic"><svg width="26" height="26" viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M13 23s7-7 7-13a7 7 0 0 0-14 0c0 6 7 13 7 13z"/><circle cx="13" cy="10" r="2.5"/></svg></div><small>Visit us</small><h3>Sohar Free Zone</h3><span>Sohar, Sultanate of Oman</span></div>
    <a class="cc dk rv" href="mailto:info@actgulf.com" style="transition-delay:.2s"><div class="ic"><svg width="26" height="26" viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="6" width="20" height="14" rx="2"/><path d="M3 8l10 7 10-7"/></svg></div><small>Email us</small><h3>info@actgulf.com</h3><span>Write to us ↗</span></a>
  </div>
</div></section>
<section class="band mist" id="form"><div class="wrap fwrap">
  <div><div class="lab rv">Enquiry</div><h2>Request a quotation</h2>
    <p class="rv sub">The more detail you share, the faster we can reply with an accurate price.</p>
    <ul class="chk rv"><li>Product and grade</li><li>Quantity and pack type</li><li>Delivery city and country</li><li>When you need it</li></ul></div>
  {form()}
</div></section>
<section class="band dark" style="overflow:hidden"><div class="wrap">
  <div class="ohead"><div><div class="lab rv">Our reach</div><h2>From Sohar to the region</h2></div><p class="rv sub" style="max-width:380px;color:#C4DAD3">By road across Oman and the GCC, and by sea from Sohar port to the Gulf, the Indian subcontinent and beyond.</p></div>
  <div class="map rv"><svg viewBox="0 0 900 440" aria-label="Map showing routes from Sohar to cities across the region"><g class="gr">{grid}</g>{routes}{dots}</svg></div>
</div></section>
<section class="band faq"><div class="wrap g"><div><div class="lab rv">FAQ</div><h2>Before you<br>get in touch</h2></div><div class="rv">
  <details open><summary>What should I include in an enquiry?</summary><p>The product, grade, quantity, pack type, delivery location and timing. Safety data or a specification sheet helps too.</p></details>
  <details><summary>Can I visit your office?</summary><p>Yes, by appointment. Call us to arrange a meeting in Sohar Free Zone.</p></details>
  <details><summary>Do you supply outside Oman?</summary><p>Yes, to GCC and regional markets by road or by sea from Sohar port.</p></details>
</div></div></section>
'''
page('contact.html', 'Contact · ACT', 'Contact Advanced Crescent Trading in Sohar Free Zone, Oman: phone, location, enquiry form and regional reach map.', contact, stitle='Contact ACT | General Trading Company in Sohar, Oman', sdesc='Request a quote from ACT, general and petrochemical trading in Sohar Free Zone, Oman. Call +968 9248 5155 or email info@actgulf.com.', extra=({"@context":"https://schema.org","@type":"ContactPage","url":BASE+"contact.html","about":{"@id":BASE+"#org"}}, crumbs([('Home',''),('Contact','contact.html')]), faqld([('What should I include in an enquiry?','The product, grade, quantity, pack type, delivery location and timing. Safety data or a specification sheet helps too.'),('Can I visit your office?','Yes, by appointment. Call us to arrange a meeting in Sohar Free Zone.'),('Do you supply outside Oman?','Yes, to GCC and regional markets by road or by sea from Sohar port.')])))

# ---------------- shared css ----------------
allcss = open('/tmp/allcss.css').read()
extra = r'''
/* nav dropdown, burger, mobile menu, page wipe */
nav.top .links{align-items:center}
.dd{position:relative}
.ddb{background:none;border:0;color:inherit;font:15px Inter,sans-serif;opacity:.85;cursor:pointer;padding:0;display:flex;gap:6px;align-items:center}
.ddb i{font-style:normal;font-size:11px;transition:transform .3s}
.dd:hover .ddb i,.dd.open .ddb i{transform:rotate(180deg)}
.ddp{position:absolute;left:50%;top:calc(100% + 18px);transform:translate(-50%,10px);width:560px;display:grid;grid-template-columns:1fr 1fr;gap:6px;padding:10px;background:rgba(3,35,30,.96);backdrop-filter:blur(14px);border:1px solid rgba(255,255,255,.1);opacity:0;visibility:hidden;transition:opacity .3s,transform .4s var(--ease),visibility .3s}
.ddp:before{content:"";position:absolute;left:0;right:0;top:-20px;height:20px}
.dd:hover .ddp,.dd.open .ddp{opacity:1;visibility:visible;transform:translate(-50%,0)}
.ddp a{display:flex;gap:12px;align-items:center;padding:8px;text-decoration:none;opacity:1!important;transition:background .3s}
.ddp a:after{display:none}
.ddp a:hover{background:rgba(31,191,143,.12)}
.ddp img{width:64px;height:44px;object-fit:cover;flex:none}
.ddp span{display:flex;flex-direction:column;font-size:14px}.ddp small{color:var(--mint);font-size:12px}
.burger{display:none;width:44px;height:44px;background:none;border:1px solid rgba(255,255,255,.3);cursor:pointer;position:relative}
.burger i{position:absolute;left:12px;right:12px;height:1.5px;background:#fff;transition:transform .4s var(--ease),top .3s}
.burger i:first-child{top:17px}.burger i:last-child{top:25px}
body.menu .burger i:first-child{top:21px;transform:rotate(45deg)}body.menu .burger i:last-child{top:21px;transform:rotate(-45deg)}
.mm{position:fixed;inset:0;z-index:55;background:var(--night);color:#fff;padding-top:96px;clip-path:circle(0 at calc(100% - 40px) 40px);transition:clip-path .8s var(--ease);overflow:auto}
body.menu .mm{clip-path:circle(150% at calc(100% - 40px) 40px)}
.mm a{display:block;font:300 28px/1.5 Unbounded,sans-serif;text-decoration:none;opacity:0;transform:translateY(20px);transition:opacity .5s,transform .6s var(--ease),color .3s}
.mm a.s{font-size:18px;color:#C4DAD3;padding-left:16px}
.mm a:hover{color:var(--mint)}
body.menu .mm a{opacity:1;transform:none}
.mm p{font:11px Michroma;color:var(--mint);letter-spacing:2px;margin:18px 0 6px}
.mmf{margin:28px 0;color:#C4DAD3;font-size:14px}
@media(max-width:900px){.burger{display:block}nav.top .cta{display:none}}
body.menu{overflow:hidden}
#wp{position:fixed;inset:0;z-index:95;pointer-events:none;display:grid;place-items:center}
#wp:before{content:"";position:absolute;inset:0;background:var(--night);transform-origin:50% 0;transform:scaleY(0);transition:transform .6s cubic-bezier(.8,0,.2,1)}
#wp i{position:relative;width:46px;height:46px;border:2px solid rgba(31,191,143,.25);border-top-color:var(--mint);border-radius:50%;opacity:0;transition:opacity .2s;animation:spin .8s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
#wp.cover:before{transform-origin:50% 100%;transform:scaleY(1)}
#wp.cover i{opacity:1}
body.inner #wp:before{transform:scaleY(1);transition:none}
body.inner.shown #wp:before{transform:scaleY(0);transition:transform .9s cubic-bezier(.8,0,.2,1)}
body.inner.shown #wp.cover:before{transform-origin:50% 100%;transform:scaleY(1);transition:transform .6s cubic-bezier(.8,0,.2,1)}
'''
open('css/site.css','w').write(allcss + extra)

pages_css = r'''
.inner .cta canvas{opacity:.7}
.ok{display:none;background:var(--mist);padding:12px;font-size:15px}
.f{background:#fff;color:var(--ink);padding:28px;display:grid;gap:14px;box-shadow:0 30px 60px -30px rgba(5,50,43,.35)}
/* page hero */
.ph{position:relative;background:radial-gradient(120% 90% at 80% 0%,#0A4A3E 0%,var(--night) 62%);color:#fff;overflow:hidden;padding-top:clamp(120px,14vw,160px);padding-bottom:clamp(56px,7vw,90px)}
.ph canvas{position:absolute;inset:0;width:100%;height:100%}
.phg{position:relative;z-index:2;display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:56px;align-items:center}
.ph h1{font-size:clamp(34px,5vw,66px);font-weight:300;max-width:15ch}
.ph p{color:#D8E9E3;font-size:18px;max-width:500px;margin:24px 0 28px}
.crumb{font-size:14px;color:#9FC2B8;display:flex;gap:10px;margin-bottom:22px;flex-wrap:wrap}.crumb a{text-decoration:none}.crumb a:hover{color:var(--mint)}.crumb em{font-style:normal;color:#fff}
.btns{display:flex;gap:12px;flex-wrap:wrap}
.btn.ghost2{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.3)}.btn.ghost2 i{background:rgba(255,255,255,.1);color:var(--mint)}.btn.ghost2:before{background:rgba(31,191,143,.15)}
.ldin{opacity:0;transform:translateY(24px);transition:opacity 1s var(--ease) var(--d),transform 1s var(--ease) var(--d)}
body.shown .ldin{opacity:1;transform:none}
.phi{position:relative}
.phi .mask{aspect-ratio:4/5;overflow:hidden;clip-path:inset(100% 0 0 0);transition:clip-path 1.4s var(--ease) .35s}
.phi .mask img{width:100%;height:100%;object-fit:cover;transform:scale(1.3);transition:transform 2s var(--ease) .35s}
body.shown .phi .mask{clip-path:inset(0)}body.shown .phi .mask img{transform:scale(1)}
.phi .chip{position:absolute;left:-28px;bottom:36px;background:var(--mint);color:var(--night);padding:14px 18px;display:flex;gap:12px;align-items:center;opacity:0;transform:translateX(-20px);transition:opacity .8s 1.2s,transform .8s var(--ease) 1.2s;z-index:2}
.phi .chip b{font:400 22px Unbounded}.phi .chip span{font-size:14px;font-weight:600;max-width:150px;line-height:1.25}
body.shown .phi .chip{opacity:1;transform:none}
.phi .ring{position:absolute;right:-40px;top:-40px;width:140px;height:140px;border:1px solid rgba(31,191,143,.4);border-radius:50%;animation:rot 18s linear infinite}
.phi .ring:before{content:"";position:absolute;left:50%;top:-5px;width:10px;height:10px;border-radius:50%;background:var(--mint);box-shadow:0 0 18px var(--mint)}
@keyframes rot{to{transform:rotate(360deg)}}
@media(max-width:860px){.phg{grid-template-columns:1fr;gap:36px}.phi .mask{aspect-ratio:16/11}.phi .chip{left:12px}.phi .ring{display:none}}
/* sections */
.mist{background:var(--mist)}
.ovg{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:56px;align-items:center}
.lead{font-family:Unbounded,Arial,sans-serif;font-weight:300;font-size:clamp(22px,2.6vw,32px);line-height:1.3;margin:0}
.lead .k{color:#C9D6D1;transition:color .5s}.lead .k.lit{color:var(--ink)}
.sub{color:var(--soft);font-size:17px;max-width:560px;margin-top:24px}
.ovi{aspect-ratio:4/5}.ovi img{width:100%;height:100%;object-fit:cover}
@media(max-width:860px){.ovg{grid-template-columns:1fr}.ovi{aspect-ratio:16/11}}
.fgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:48px}
.fc{background:#fff;padding:26px;min-height:270px;display:flex;flex-direction:column;position:relative;overflow:hidden;transition:transform .5s var(--ease),box-shadow .5s}
.fc:after{content:"";position:absolute;left:0;bottom:0;height:3px;width:100%;background:var(--mint);transform:scaleX(0);transform-origin:left;transition:transform .6s var(--ease)}
.fc:hover{transform:translateY(-6px);box-shadow:0 24px 50px -24px rgba(5,50,43,.3)}.fc:hover:after{transform:scaleX(1)}
.fc .ic{width:52px;height:52px;background:var(--dg);color:var(--mint);display:grid;place-items:center;transition:transform .6s var(--ease)}
.fc:hover .ic{transform:rotate(-8deg) scale(1.08)}
.fc small{font:11px Michroma;color:var(--soft);margin-top:auto;padding-top:28px}.fc h3{margin-top:10px;font-size:18px}.fc p{color:var(--soft);margin:8px 0 0;font-size:15px}
@media(max-width:1000px){.fgrid{grid-template-columns:1fr 1fr}}@media(max-width:560px){.fgrid{grid-template-columns:1fr}}
.dark .st .nd{background:var(--dg);border-color:rgba(255,255,255,.2);color:#C4DAD3}
.dark .pl .track{background:rgba(255,255,255,.15)}
.dark .st h3{color:#fff;margin-top:22px}.dark .st p{color:#C4DAD3}
.dark .st.lit .nd{background:var(--mint);color:var(--night);border-color:var(--mint)}
.two2{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:48px;align-items:center}
@media(max-width:860px){.two2{grid-template-columns:1fr;gap:28px}}
.pchips{display:flex;flex-wrap:wrap;gap:10px}
.pchip{display:inline-flex;gap:10px;align-items:center;padding:14px 18px;border:1px solid var(--line);text-decoration:none;font-weight:500;background:#fff;transition:background .3s,color .3s,border-color .3s,transform .4s var(--ease)}
.pchip i{font-style:normal;color:var(--mint);transition:transform .3s}
.pchip:hover{background:var(--dg);color:#fff;border-color:var(--dg);transform:translateY(-3px)}.pchip:hover i{transform:rotate(45deg)}
.ohead{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap;margin-bottom:36px}
.nextl{text-decoration:none;text-align:right}.nextl small{display:block;color:var(--soft);font-size:13px}.nextl b{font:400 20px Unbounded;color:var(--dg);transition:color .3s}.nextl:hover b{color:var(--mint)}
.ogrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}.ogrid.five{grid-template-columns:repeat(5,minmax(0,1fr))}
.oc{position:relative;aspect-ratio:3/4;overflow:hidden;color:#fff;text-decoration:none;display:block}
.oc img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform 1.2s var(--ease)}
.oc:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 30%,rgba(3,35,30,.92));transition:background .5s}
.oc:hover img{transform:scale(1.08)}.oc:hover:after{background:linear-gradient(180deg,rgba(5,50,43,.2),rgba(3,35,30,.95))}
.oc div{position:absolute;left:20px;right:20px;bottom:20px;z-index:1}.oc small{font:11px Michroma;color:var(--mint)}.oc h3{margin-top:8px;font-size:17px}
.oc span{display:block;margin-top:10px;font-size:14px;color:var(--mint);opacity:0;transform:translateY(8px);transition:.4s var(--ease)}.oc:hover span{opacity:1;transform:none}
@media(max-width:1000px){.ogrid,.ogrid.five{grid-template-columns:1fr 1fr}}@media(max-width:520px){.ogrid,.ogrid.five{grid-template-columns:1fr}.oc{aspect-ratio:16/10}.oc span{opacity:1;transform:none}}
/* about */
.mv{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:48px}
.mvc{background:var(--mist);padding:36px;min-height:300px;display:flex;flex-direction:column;justify-content:flex-end;position:relative;overflow:hidden}
.mvc small{font:11px Michroma;color:var(--mint);letter-spacing:2px;position:absolute;top:32px;left:36px}
.mvc h3{font-size:clamp(20px,2.2vw,28px);font-weight:400;max-width:18ch}.mvc p{color:var(--soft);max-width:460px}
.mvc.dk{background:var(--dg);color:#fff}.mvc.dk p{color:#C4DAD3}
.mvc.dk:before{content:"";position:absolute;right:-80px;top:-80px;width:300px;height:300px;border:1px solid rgba(31,191,143,.3);border-radius:50%;box-shadow:0 0 0 40px rgba(31,191,143,.05),0 0 0 80px rgba(31,191,143,.03);animation:pulse 6s ease-in-out infinite}
@keyframes pulse{50%{transform:scale(1.08)}}
@media(max-width:760px){.mv{grid-template-columns:1fr}}
.tls{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:56px;position:relative}
.tls:before{content:"";position:absolute;left:0;right:0;top:7px;height:1px;background:rgba(255,255,255,.18)}
.tl{position:relative;padding-top:36px}
.tl i{position:absolute;left:0;top:0;width:15px;height:15px;border-radius:50%;background:var(--mint);box-shadow:0 0 0 6px rgba(31,191,143,.18)}
.tl.in i{animation:ping 2.4s ease-out infinite}
@keyframes ping{0%{box-shadow:0 0 0 0 rgba(31,191,143,.5)}100%{box-shadow:0 0 0 18px rgba(31,191,143,0)}}
.tl small{font:11px Michroma;color:var(--mint)}.tl h3{color:#fff;margin-top:8px}.tl p{color:#C4DAD3;margin:6px 0 0}
@media(max-width:860px){.tls{grid-template-columns:1fr 1fr;row-gap:36px}.tls:before{display:none}}
.wgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:48px}
.wci{aspect-ratio:4/3;margin-bottom:20px}.wci img{width:100%;height:100%;object-fit:cover}
.wc small{font:11px Michroma;color:var(--soft)}.wc h3{margin-top:8px}.wc p{color:var(--soft);margin:8px 0 0}
@media(max-width:820px){.wgrid{grid-template-columns:1fr}}
/* contact */
.ccards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.cc{background:var(--mist);padding:28px;min-height:240px;display:flex;flex-direction:column;text-decoration:none;transition:transform .5s var(--ease),background .4s}
.cc:hover{transform:translateY(-6px)}
.cc .ic{width:52px;height:52px;background:#fff;color:var(--dg);display:grid;place-items:center;margin-bottom:auto}
.cc small{color:var(--soft);font-size:14px;margin-top:28px}.cc h3{font-size:22px;margin-top:6px}.cc span{color:var(--mint);font-size:14px;margin-top:8px;font-weight:600}
.cc.dk{background:var(--dg);color:#fff}.cc.dk .ic{background:var(--dg2);color:var(--mint)}.cc.dk small{color:#C4DAD3}
@media(max-width:820px){.ccards{grid-template-columns:1fr}}
.fwrap{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:56px;align-items:start}
.chk{list-style:none;padding:0;margin:28px 0 0;display:grid;gap:12px}
.chk li{display:flex;gap:12px;align-items:center}.chk li:before{content:"✓";width:26px;height:26px;display:grid;place-items:center;background:var(--dg);color:var(--mint);font-size:13px}
@media(max-width:860px){.fwrap{grid-template-columns:1fr;gap:28px}}
.map{margin-top:12px;border:1px solid rgba(255,255,255,.1);background:radial-gradient(60% 80% at 45% 40%,rgba(31,191,143,.12),transparent)}
.map svg{width:100%;height:auto;display:block}
.map .gr line{stroke:rgba(255,255,255,.05)}
.map .rt{fill:none;stroke:var(--mint);stroke-width:1.4;stroke-dasharray:4 6;opacity:.75;animation:flow 1.4s linear infinite}
@keyframes flow{to{stroke-dashoffset:-20}}
.map.in .rt{animation:flow 1.4s linear infinite,draw2 1.6s var(--ease) var(--d) backwards}
@keyframes draw2{from{opacity:0}}
.map .ct circle{fill:#BFF5E2}.map .ct text{fill:#D8E9E3;font:12px Inter}
.map .ct.me circle{fill:var(--mint)}.map .ct.me text{fill:#fff;font:600 16px Unbounded}
.map .ct.me .pg{fill:none;stroke:var(--mint);animation:pg 2s ease-out infinite;transform-box:fill-box;transform-origin:center}
@keyframes pg{0%{transform:scale(1);opacity:1}100%{transform:scale(5);opacity:0}}
'''
os.makedirs('css', exist_ok=True); os.makedirs('js', exist_ok=True)
open('css/pages.css','w').write(pages_css)

common_js = r'''
{
const b=document.body,bg=document.getElementById('burger'),mm=document.getElementById('mm');
if(bg){bg.addEventListener('click',()=>{const o=!b.classList.contains('menu');b.classList.toggle('menu',o);bg.setAttribute('aria-expanded',o);mm.setAttribute('aria-hidden',!o)});
 mm.querySelectorAll('a').forEach((a,i)=>{a.style.transitionDelay=(.15+i*.04)+'s';a.addEventListener('click',()=>{b.classList.remove('menu')})})}
document.querySelectorAll('.dd').forEach(d=>{const t=d.querySelector('.ddb');t.addEventListener('click',()=>{const o=!d.classList.contains('open');d.classList.toggle('open',o);t.setAttribute('aria-expanded',o)});
 document.addEventListener('click',e=>{if(!d.contains(e.target)){d.classList.remove('open');t.setAttribute('aria-expanded',false)}})});
const wp=document.getElementById('wp'),rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cur=location.pathname.split('/').pop()||'index.html';
document.querySelectorAll('nav.top .links a,.mm a').forEach(a=>{if(a.getAttribute('href')===cur)a.setAttribute('aria-current','page')});
document.addEventListener('click',e=>{const a=e.target.closest('a[href]');if(!a||rm||!wp)return;const h=a.getAttribute('href');
 if(!/\.html(#.*)?$/.test(h)||a.target||e.metaKey||e.ctrlKey||e.shiftKey)return;
 const [p,hash]=h.split('#');if((p||cur)===cur&&hash)return;
 e.preventDefault();wp.classList.add('cover');setTimeout(()=>{location.href=h},560)});
addEventListener('pageshow',e=>{if(e.persisted&&wp)wp.classList.remove('cover')});
}
'''
open('js/common.js','w').write(common_js)

inner_js = '''
{
const $=i=>document.getElementById(i);
const rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const fine=matchMedia('(pointer:fine)').matches;
''' + open('/tmp/split.js').read() + '''
document.querySelectorAll('h2').forEach(h=>split(h));
document.querySelectorAll('h1.sp').forEach(h=>split(h,.3,.08));
document.querySelectorAll('[data-lit]').forEach(p=>{const ws=p.textContent.split(' ');p.innerHTML=ws.map(w=>'<span class="k">'+w.replace(/&/g,'&amp;').replace(/</g,'&lt;')+'</span>').join(' ')});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);if(e.target.id==='stats')count()}}),{threshold:.15,rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('.rv,.ri,.lab,h2,#stats,.tl,.map').forEach(el=>io.observe(el));
function count(){document.querySelectorAll('[data-n]').forEach(b=>{const n=+b.dataset.n;if(rm){b.innerHTML=n+'<sup>+</sup>';return}
 const t0=performance.now();const f=t=>{const p=Math.min(1,(t-t0)/1600),v=Math.round(n*(1-Math.pow(1-p,4)));b.innerHTML=String(v).padStart(2,'0')+(p===1?'<sup>+</sup>':'');if(p<1)requestAnimationFrame(f)};requestAnimationFrame(f)})}
const nav=$('nav'),bar=$('bar');let lastY=0;
const lits=[...document.querySelectorAll('[data-lit]')];
function onScroll(){const y=scrollY,h=document.documentElement.scrollHeight-innerHeight;
 bar.style.transform='scaleX('+(h>0?y/h:0)+')';nav.classList.toggle('solid',y>40);nav.classList.toggle('hide',y>600&&y>lastY&&!document.body.classList.contains('menu'));lastY=y;
 lits.forEach(st=>{const ks=[...st.querySelectorAll('.k')],r=st.getBoundingClientRect(),p=Math.min(1,Math.max(0,(innerHeight*.85-r.top)/(r.height+innerHeight*.3)));const lit=Math.round(p*ks.length);ks.forEach((k,i)=>k.classList.toggle('lit',i<lit||rm))});
 document.querySelectorAll('.pl').forEach(pl=>{const pr=pl.getBoundingClientRect(),q=Math.min(1,Math.max(0,(innerHeight*.75-pr.top)/(pr.width*.55)));pl.querySelector('.fill').style.transform='scaleX('+q+')';pl.querySelectorAll('.st').forEach((s,i)=>s.classList.toggle('lit',q>=i/2-.02||rm))});}
addEventListener('scroll',onScroll,{passive:true});onScroll();
if(fine&&!rm){document.querySelectorAll('.mg').forEach(b=>{b.addEventListener('mousemove',e=>{const r=b.getBoundingClientRect();b.style.transform='translate('+(e.clientX-r.left-r.width/2)*.18+'px,'+(e.clientY-r.top-r.height/2)*.3+'px)'});b.addEventListener('mouseleave',()=>b.style.transform='')});
 const im=document.querySelector('.phi .mask');if(im)document.querySelector('.ph').addEventListener('mousemove',e=>{const x=e.clientX/innerWidth-.5,y=e.clientY/innerHeight-.5;im.style.transform='translate('+(x*-14)+'px,'+(y*-10)+'px)'});}
const mailto=f=>{const d=Object.fromEntries(new FormData(f));const sub='Enquiry: '+(d.pr||'Products')+(d.co?' ('+d.co+')':'');
 const body=['Name: '+(d.nm||''),'Company: '+(d.co||''),'Email: '+(d.em||''),'Phone: '+(d.ph||''),'Product family: '+(d.pr||''),'Service: '+(d.sv||''),'','Message:',(d.ms||'')].join('\\n');
 location.href='mailto:info@actgulf.com?subject='+encodeURIComponent(sub)+'&body='+encodeURIComponent(body)};
document.querySelectorAll('form.f').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();mailto(f);f.querySelector('.ok').style.display='block'}));
''' + open('/tmp/waves.js').read() + '''
let ready=false;
const ph=document.querySelector('.fxp');if(ph)waves(ph,{rows:28,mols:5,amp:.8,base:.66,pipe:true,intro:true,go:()=>ready});
document.querySelectorAll('.fxc').forEach(c=>waves(c,{rows:22,mols:3,amp:.8,base:.7,pipe:false,intro:false,go:()=>true}));
requestAnimationFrame(()=>requestAnimationFrame(()=>{document.body.classList.add('shown');setTimeout(()=>{document.querySelectorAll('h1.sp').forEach(h=>h.classList.add('in'));ready=true},350)}));
}
'''
open('js/inner.js','w').write(inner_js)

# ---------------- patch index ----------------
s = open('index.html').read()
a = s.index('<nav class="top" id="nav">'); b = s.index('</div></nav>', a) + len('</div></nav>')
s = s[:a] + nav('') .replace('href="#products"','href="#products"') + s[b:]
a = s.index('<footer>'); b = s.index('</footer>') + len('</footer>')
s = s[:a] + footer() + s[b:]
if 'css/site.css' not in s:
    s = s.replace('</head>', '<link rel="stylesheet" href="css/site.css">\n</head>', 1)
if 'js/common.js' not in s:
    s = s.replace('</body>', '<script src="js/common.js"></script>\n</body>', 1)
    s = s.replace('<div id="bar"></div>', '<div id="bar"></div><div id="wp" aria-hidden="true"><i></i></div>', 1)
# services panels -> div + learn-more link
s = s.replace("`<button type=\"button\" class=\"pa${k?'':' on'}\" aria-expanded=\"${!k}\"><img src=\"img/${i}.jpg\" alt=\"\" loading=\"lazy\"><div class=\"tx\"><small>${String(k+1).padStart(2,'0')}</small><h3>${esc(t)}</h3><p>${esc(d)}</p></div></button>`",
 "`<div class=\"pa${k?'':' on'}\" tabindex=\"0\" role=\"button\" aria-expanded=\"${!k}\"><img src=\"img/${i}.jpg\" alt=\"\" loading=\"lazy\"><div class=\"tx\"><small>${String(k+1).padStart(2,'0')}</small><h3>${esc(t)}</h3><p>${esc(d)}</p><a class=\"more\" href=\"service-${sl}.html\">Explore service ↗</a></div></div>`")
s = s.replace("$('acc').innerHTML=svcs.map(([i,t,d],k)=>", "$('acc').innerHTML=svcs.map(([i,t,d,sl],k)=>")
for sl,nm in [('storage','Storage solutions'),('drumming','Drumming & packing'),('blending','Blending & tolling'),('delivery','Just-in-time delivery'),('account','Account management')]:
    s = re.sub(r"(\['svc-[a-z]+','%s','[^']*')\]" % re.escape(nm), r"\1,'%s']" % sl, s)
s = s.replace("$('fs').innerHTML=svcs.map(s=>`<a href=\"#services\">${esc(s[1])}</a>`).join('');", "")
s = s.replace("$('fp').innerHTML=prods.slice(0,6).map(p=>`<a href=\"#products\">${esc(p[1])}</a>`).join('');", "")
s = s.replace("pas.forEach(p=>{p.addEventListener('click',()=>openPa(p));", "pas.forEach(p=>{p.addEventListener('click',()=>openPa(p));p.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){if(e.target===p){e.preventDefault();openPa(p)}}});")
if '.pa .more' not in s:
    s = s.replace('.pa.on p{opacity:1;transform:none;transition-delay:.35s}', '.pa.on p{opacity:1;transform:none;transition-delay:.35s}\n.pa .more{display:inline-block;margin-top:14px;color:var(--mint);font-weight:600;text-decoration:none;opacity:0;transform:translateY(10px);transition:opacity .5s,transform .6s var(--ease);pointer-events:none}.pa.on .more{opacity:1;transform:none;transition-delay:.5s;pointer-events:auto}.pa .more:hover{color:#fff}')
s = s.replace('<a class="btn ghost rv mg" href="#contact"><span>Talk to our team</span> <i>↗</i></a>', '<a class="btn ghost rv mg" href="about.html"><span>More about ACT</span> <i>↗</i></a>')
s = s.replace("nav.top.classList.toggle('hide',y>600&&y>lastY)", "nav.top.classList.toggle('hide',y>600&&y>lastY)")
s = s.replace("nav.classList.toggle('hide',y>600&&y>lastY);", "nav.classList.toggle('hide',y>600&&y>lastY&&!document.body.classList.contains('menu'));")
open('index.html','w').write(s)
print('ok')

# ---- index SEO ----
s=open('index.html').read()
s=re.sub(r'<!--seo-->.*?<!--/seo-->\n','',s,flags=re.S)
s=re.sub(r'<title>[^<]*</title>\n','',s)
idx_qa=[('What does ACT supply?','Twelve chemical and petrochemical families, including alcohols, glycols, ketones, esters, hydrocarbons, monomers and plasticizers, in bulk or packed.'),
 ('Where is ACT based?','In Sohar Free Zone, Sultanate of Oman, next to Sohar port and its petrochemical cluster.'),
 ('Which industries do you serve?','Paints and coatings, packaging, construction chemicals, lubricants, oil and gas, polymers, pharma and more.'),
 ('Can you pack or blend to my specification?','Yes. Drumming, packing and blending can be arranged; tell us your specification when you ask for a quote.'),
 ('How do I get a quotation?','Send the product, grade, quantity and destination through the form below or by phone, and the team will reply with availability and pricing.'),
 ('Do you provide product documents?','Yes. Safety data sheets, certificates of analysis and export documents come with each order.')]
web={"@context":"https://schema.org","@type":"WebSite","@id":BASE+"#web","url":BASE,"name":"ACT · Advanced Crescent Trading","alternateName":"ACT General & Petrochemical Trading","publisher":{"@id":BASE+"#org"},"inLanguage":"en"}
cat={"@context":"https://schema.org","@type":"OfferCatalog","name":"ACT chemical product families","itemListElement":[{"@type":"OfferCatalog","name":p} for p in PRODS]}
blk='<!--seo-->\n'+seo('index.html','ACT | General & Petrochemical Trading Company in Oman','ACT is a general trading and petrochemical trading company in Sohar Free Zone, Oman, supplying chemicals, solvents and industrial products across the GCC.',(web,cat,faqld(idx_qa)))+'\n<!--/seo-->\n'
s=s.replace('<meta name="viewport" content="width=device-width, initial-scale=1">\n','<meta name="viewport" content="width=device-width, initial-scale=1">\n'+blk,1)
open('index.html','w').write(s)
urls=['','about.html','contact.html']+[f"service-{v['slug']}.html" for v in SVCS]
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>2026-12-18</lastmod><priority>{"1.0" if u=="" else "0.8"}</priority></url>\n' for u in urls)+'</urlset>\n')
open('robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
print('seo ok')
