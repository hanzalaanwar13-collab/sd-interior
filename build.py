#!/usr/bin/env python3
"""Regenerates the pages in site/.  Usage:  python3 build.py https://www.yourdomain.in
Settings live in site.config.json. A domain given on the command line or in SITE_URL overrides it. Without a domain the pages still work, but canonical tags and sitemap.xml are left out."""
import base64, hashlib, json, os, sys, datetime, html
from pathlib import Path
from urllib.parse import quote

SITE = Path(__file__).resolve().parent / 'site'
CFG = json.loads((SITE.parent / 'site.config.json').read_text(encoding='utf-8'))
DOMAIN = (sys.argv[1] if len(sys.argv) > 1 else os.environ.get('SITE_URL') or CFG['domain']).strip().rstrip('/')
JS_FLAG = "document.documentElement.className='js'"
# Spellings people may type. Used only in search data, never shown on the pages.
ALIASES = ['SD Interior', 'SD Interior Gaya']
if DOMAIN and not DOMAIN.startswith('https://'):
    sys.exit('Give the full address, starting with https://')

DIGITS = ''.join(c for c in CFG['phone'] if c.isdigit())
PHONE, TEL, EMAIL = DIGITS[:5] + ' ' + DIGITS[5:], '+' + CFG['country_code'] + DIGITS, CFG['email']
PERSON, CITY, STATE = CFG['contact_person'], CFG['city'], CFG['state']
ADDRESS = f"{CFG['street']}, {CITY}, {STATE} {CFG['pincode']}"
STATES = CFG['states_served']
AREAS = ', '.join(STATES[:-1]) + ' and ' + STATES[-1] if len(STATES) > 1 else STATES[0]
MAP = 'https://www.google.com/maps/search/?api=1&query=' + quote('SDInterior, ' + ADDRESS)
WA_BASE = 'https://wa.me/' + TEL[1:]
WA = WA_BASE + '?text=' + quote('Hello SDInterior, I would like to discuss a project.')

def mail(topic=''):
    """Email link with a ready subject and message."""
    subject = f'Project enquiry: {topic}' if topic else 'Project enquiry for SDInterior'
    body = (f'Dear {PERSON},\r\n\r\nI would like to discuss a project'
            + (f' ({topic.lower()})' if topic else '') +
            '.\r\n\r\nLocation:\r\nWork required:\r\nApproximate budget:\r\nPreferred time to call:\r\n\r\nRegards,\r\n')
    return html.escape(f'mailto:{EMAIL}?subject={quote(subject)}&body={quote(body)}')
SIZES = {'kitchen': (1280, 960), 'bedroom': (1200, 1600), 'living': (1080, 1188), 'showroom': (1600, 1200),
         'passage': (1200, 1600), 'drawingroom': (1600, 700), 'office': (1600, 1200)}

NAV = [('about.html', 'About'), ('services.html', 'Services'), ('projects.html', 'Projects'),
       ('how-we-work.html', 'How we work'), ('contact.html', 'Contact')]

SERVICES = [
 ('interior-exterior', 'Interior and exterior', 'Solutions for inside and outside your property, from rooms to shopfronts.'),
 ('furniture', 'Furniture', 'Furniture work suited to your space, such as modular kitchens and fitted wardrobes.'),
 ('false-ceiling', 'False ceiling', 'Ceilings that give rooms a finished look, including designs with cove lighting.'),
 ('painting', 'Painting', 'Interior and exterior paint finishes.'),
 ('civil-work', 'Civil work', 'Construction and renovation support.'),
]
STEPS = [('Discuss', 'We understand your needs and budget.'),
         ('Plan', 'We agree the design, scope and cost.'),
         ('Execute', 'We carry out the agreed work.'),
         ('Hand over', 'We review the finished space with you.')]
WHY = ['Multiple services under one roof', 'A single point of contact for your project',
       f'Established in {CITY}, working in {AREAS}', 'Work planned around your requirements']

# Dots are (x%, y%, name, description). Check these against the real jobs.
PROJECTS = [
 dict(file='modular-kitchen-gaya.html', img='kitchen', name='Modular kitchen', wide=True,
  title='Modular Kitchen Design in Gaya | SDInterior',
  desc='A modular kitchen by SDInterior in Gaya: full-height storage, a smooth worktop and a marble-look backsplash.',
  summary='Full-height storage, a smooth worktop and a marble-look backsplash.',
  alt='Modular kitchen with glossy beige cabinets, white worktop and marble-look backsplash',
  body='The cabinets run along two walls and continue up towards the ceiling, with open shelves at one end. A short return counter closes the layout.',
  dots=[(38,31,'Full-height storage','Wall cabinets carried up towards the ceiling.'),
        (59,51,'Marble-look backsplash','A veined surface behind the hob and counter.'),
        (67,59,'Smooth worktop','A continuous light counter for preparation.'),
        (28,67,'Base drawers and cabinets','Dark slim handles against a beige gloss finish.'),
        (94,21,'Open shelves','Display space at the end of the run.'),
        (51,7,'False ceiling','Stepped ceiling with recessed lights.')]),
 dict(file='bedroom-interior-gaya.html', img='bedroom', name='Bedroom interior', wide=False,
  title='Bedroom Interior and Wardrobe Design in Gaya | SDInterior',
  desc='Bedroom interior by SDInterior in Gaya with a fitted wardrobe, lit display, false ceiling and wall panelling.',
  summary='Fitted wardrobe with lit display, false ceiling and wall panelling.',
  alt='Bedroom with a fitted wardrobe, lit glass display, panelled wall and cove-lit false ceiling',
  body='Storage, ceiling and walls were treated as one composition: a glass display beside closed wardrobe doors, with a warm line of light running overhead.',
  dots=[(11,13,'Cove lighting','Warm light hidden in the ceiling edge.'),
        (45,7,'False ceiling','A raised panel pattern around the fan.'),
        (25,49,'Lit display','Glass-fronted shelves with their own lighting.'),
        (55,54,'Fitted wardrobe','Full-height doors in a gloss finish.'),
        (87,55,'Wall panelling','Framed mouldings in a light colour.')]),
 dict(file='living-area-gaya.html', img='living', name='Living area', wide=False,
  title='Living Room False Ceiling Design in Gaya | SDInterior',
  desc='Living area by SDInterior in Gaya with a cove-lit false ceiling, wood-finish doors and a wash unit.',
  summary='False ceiling with cove lighting, wood-finish doors and a wash unit.',
  alt='Living area with cove-lit false ceiling, wood-finish doors and a wash basin unit',
  body='The ceiling design carries the eye from the entrance through to the sitting room, while matching wood finishes tie the doorways together.',
  dots=[(27,32,'Cove-lit false ceiling','Indirect light around a curved ceiling panel.'),
        (13,66,'Wood-finish doors','A consistent grain across the doorways.'),
        (42,78,'Wash unit','Basin and mirror above a closed cabinet.')]),
 dict(file='showroom-exterior-gaya.html', img='showroom', name='Showroom exterior', wide=True,
  title='Showroom Front and Exterior Work in Gaya | SDInterior',
  desc='Showroom exterior by SDInterior in Gaya with a glass frontage, panel cladding and stone-finish steps.',
  summary='Glass frontage, panel cladding and stone-finish steps.',
  alt='Corner showroom with glass frontage, panel cladding and granite-look entrance steps',
  body='A corner frontage designed to be read from the road: clear glazing on both faces, a clad canopy above and wide steps up to the entrance.',
  dots=[(62,49,'Glass frontage','Large panes keep the display visible.'),
        (45,36,'Panel cladding','Flat panels wrap the corner column and fascia.'),
        (30,13,'Lit canopy','Dark overhead panels with recessed lights.'),
        (38,86,'Stone-finish steps','Wide steps that turn the corner.')]),

 dict(file='entrance-passage-design.html', img='passage', name='Entrance passage', wide=False,
  title='Passage and Corridor Interior Design | SDInterior', desc='Entrance passage by SDInterior with a wood-finish ceiling band, panelled wall, wall lights and a slatted wooden partition.',
  summary='Wood-finish ceiling band, panelled wall, wall lights and a slatted partition.',
  alt='Long passage with wood-finish ceiling band, taupe panelled wall and glossy tiled floor',
  body='A long, narrow passage given depth: warm wood overhead, framed panels and paired lights along one side, and a timber screen closing the view.',
  dots=[(25,12,'Wood-finish ceiling band','A glossy wood-grain strip with recessed lights, running the length of the passage.'),
        (57,30,'Recessed ceiling lights','Evenly spaced along a plain white ceiling.'),
        (30,55,'Framed wall panelling','Moulded frames above raised vertical strips.'),
        (33,45,'Up-and-down wall lights','Black fittings washing the panels with warm light.'),
        (56,50,'Slatted wooden partition','Screens the far end while letting light through.'),
        (77,66,'Stone door frames','Dark speckled stone around the doorways and window.'),
        (11,62,'Glass-panel door','Wood-grain door with frosted, patterned glass.'),
        (50,82,'Glossy floor tiles','Large light tiles that reflect the lighting.')]),
 dict(file='drawing-room-design.html', img='drawingroom', name='Drawing room', wide=True,
  title='Drawing Room Ceiling and Wall Design | SDInterior', desc='Drawing room by SDInterior with a layered false ceiling, ring chandelier, wall mouldings and a glass partition.',
  summary='Layered false ceiling, ring chandelier, wall mouldings and a glass partition.',
  alt='Drawing room with layered false ceiling, ring chandelier, grey wall panels and a frosted glass partition',
  body='Raised ceiling panels step down the length of the room, grey mouldings frame the walls and a wood and glass partition separates the space beyond.',
  dots=[(29,8,'Layered false ceiling','Floating panels with recessed lights around them.'),
        (46,54,'Ring chandelier','A gold and white looped light at the centre.'),
        (16,76,'Gold wall lights','Slim vertical lamps between the panels.'),
        (13,92,'Grey wall mouldings','Raised frames on a light grey wall.'),
        (4,80,'Wood-grain door','Full-height door with a long handle and glass above.'),
        (42,83,'Frosted glass partition','Patterned glass set in a wood-finish frame.')]),
 dict(file='office-lounge-design.html', img='office', name='Office lounge', wide=True,
  title='Office and Lounge Interior Design | SDInterior', desc='Office lounge by SDInterior with a curved cove ceiling, TV unit, wooden slats, textured wall panels and wood-finish flooring.',
  summary='Curved cove ceiling, TV unit, wooden slats and textured wall panels.',
  alt='Office lounge with curved ceiling lights, oval table, TV unit, wooden slats and textured white wall',
  body='Curves overhead and at the table are balanced by straight lines on the walls, with one wood tone carried through the ceiling, shelving and storage.',
  dots=[(36,6,'Curved cove ceiling','Sweeping bands lit from hidden edges.'),
        (58,15,'Wooden ceiling strip','A wood-finish band with spotlights.'),
        (12,59,'Curved table','White tapered base with a wood-finish top.'),
        (15,32,'Box wall shelves','Four open wooden boxes, stacked.'),
        (34,36,'TV wall unit','White back panel with floating drawers.'),
        (68,31,'Backlit wooden slats','Vertical fins with warm light between them.'),
        (90,23,'3D textured wall','Raised circular pattern in white.'),
        (83,68,'Sideboard storage','Drawers and cabinets with metal handles.'),
        (47,83,'Wood-finish flooring','Plank flooring across the room.')]),
]

def e(s): return html.escape(s, quote=True)

def pic(name, alt, sizes, lazy=True, style=''):
    w, h = SIZES[name]
    attr = 'loading="lazy" decoding="async"' if lazy else 'fetchpriority="high"'
    return (f'<picture><source type="image/webp" sizes="{sizes}" srcset="/assets/img/{name}-640.webp 640w, '
            f'/assets/img/{name}-1000.webp 1000w, /assets/img/{name}-full.webp {w}w">'
            f'<img src="/assets/img/{name}.jpg" width="{w}" height="{h}" alt="{e(alt)}" {attr}{style}></picture>')

def link(path):
    """Cloudflare serves about.html at /about, so link to the clean address."""
    name, _, query = path.partition('?')
    name = '/' if name == 'index.html' else '/' + name.removesuffix('.html')
    return name + ('?' + query if query else '')

def url(path): return DOMAIN + link(path)

def version(name):
    return hashlib.sha256((SITE / 'assets' / name).read_bytes()).hexdigest()[:8]

def business():
    d = {'@context': 'https://schema.org', '@type': 'HomeAndConstructionBusiness', 'name': 'SDInterior', 'alternateName': ALIASES,
         'description': f'Interior and exterior solutions, established in {CITY}, {STATE}. Working in {AREAS}.', 'telephone': TEL, 'email': EMAIL,
         'address': {'@type': 'PostalAddress', 'streetAddress': CFG['street'],
                     'addressLocality': CITY, 'addressRegion': STATE, 'postalCode': CFG['pincode'], 'addressCountry': 'IN'},
         'areaServed': [{'@type': 'State', 'name': n} for n in STATES]}
    if DOMAIN:
        d.update({'@id': DOMAIN + '/#business', 'url': DOMAIN + '/', 'logo': DOMAIN + '/assets/img/icon-512.png',
                  'image': [DOMAIN + f'/assets/img/{n}.jpg' for n in SIZES]})
    return d

def page(path, title, desc, body, og='kitchen', current=None, crumbs=(), noindex=False):
    ld = [business()]
    if DOMAIN and path == 'index.html':  # tells Google the site name and its other spellings
        ld.append({'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'SDInterior',
                   'alternateName': ALIASES, 'url': DOMAIN + '/'})
    if DOMAIN and crumbs:
        ld.append({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': url(p)} for i, (p, n) in enumerate(crumbs)]})
    head = [f'<title>{e(title)}</title>', f'<meta name="description" content="{e(desc)}">',
            '<meta name="robots" content="noindex">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">',
            '<meta property="og:type" content="website">', '<meta property="og:site_name" content="SDInterior">',
            '<meta property="og:locale" content="en_IN">', f'<meta property="og:title" content="{e(title)}">',
            f'<meta property="og:description" content="{e(desc)}">', '<meta name="twitter:card" content="summary_large_image">']
    if DOMAIN and not noindex:
        head += [f'<link rel="canonical" href="{url(path)}">', f'<meta property="og:url" content="{url(path)}">',
                 f'<meta property="og:image" content="{DOMAIN}/assets/img/og-{og}.jpg">',
                 '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">']
    links = ''.join(f'<li><a href="{link(h)}"{" aria-current=\"page\"" if h == current else ""}>{n}</a></li>' for h, n in NAV)
    doc = f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{chr(10).join(head)}
<meta name="theme-color" content="#8f3b29">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/young-serif-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css?v={version("style.css")}">
<script>{JS_FLAG}</script>
<script type="application/ld+json">{json.dumps(ld).replace("<", chr(92) + "u003c")}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap">
<a class="brand" href="/"><img src="/assets/img/logo.png" width="222" height="164" alt="SDInterior home"></a>
<button class="menu" type="button" aria-expanded="false" aria-controls="nav"><i></i><span>Menu</span></button>
<nav id="nav" aria-label="Main"><ul>{links}</ul></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="site"><div class="wrap">
<div><h3>SDInterior</h3><p>Established in {CITY}, {STATE}. Working in {AREAS}.</p><address>{ADDRESS}</address></div>
<ul>{"".join(f'<li><a href="{link(h)}">{n}</a></li>' for h, n in NAV)}</ul>
<ul><li><a href="tel:{TEL}">{PHONE}</a></li><li><a href="{WA}">WhatsApp</a></li><li><a href="{mail()}">{EMAIL}</a></li></ul>
</div><p class="wrap legal">&copy; {datetime.date.today().year} SDInterior, Gaya. All rights reserved.</p></footer>
<div class="callbar"><a href="tel:{TEL}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.500 1.500a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>Call</a><a class="wa" href="{WA}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 11.5a8.5 8.5 0 0 1-12.6 7.4L3 21l2.1-5.4A8.5 8.5 0 1 1 21 11.500Z"/></svg>WhatsApp</a><a href="{mail()}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18v12H3zM3 7l9 7 9-7"/></svg>Email</a></div>
<script src="/assets/main.js?v={version("main.js")}" defer></script>
</body>
</html>
'''
    (SITE / path).write_text(doc, encoding='utf-8')

def room(p, lazy=True):
    dots = ''.join(f'<button type="button" class="dot" data-part="{i}" style="left:{x}%;top:{y}%" aria-label="{e(n)}"></button>'
                   for i, (x, y, n, _) in enumerate(p['dots']))
    items = ''.join(f'<li><button type="button" data-part="{i}"><b>{e(n)}</b><span>{e(t)}</span></button></li>'
                    for i, (_, _, n, t) in enumerate(p['dots']))
    return (f'<div class="room{" wide" if p["wide"] else ""}"><figure class="stage"><div class="pin">'
            f'{pic(p["img"], p["alt"], "(max-width:860px) 100vw, 700px", lazy)}{dots}</div><figcaption class="now" aria-live="polite"></figcaption></figure>'
            f'<ul class="parts">{items}</ul></div>')

def cards(tag):
    out = ''
    for p in PROJECTS:
        out += (f'<a class="card" href="{link(p["file"])}"><div class="pic">'
                f'{pic(p["img"], p["alt"], "(max-width:700px) 100vw, 560px", style=f" style=\"view-transition-name:{p['img']}\"")}</div>'
                f'<{tag}>{p["name"]}</{tag}><p>{p["summary"]}</p></a>')
    return f'<div class="gallery">{out}</div>'

def head(h1, lead, crumb=''):
    c = f'<nav class="crumbs" aria-label="Breadcrumb">{crumb}</nav>' if crumb else ''
    return f'<div class="page-head"><div class="wrap">{c}<h1>{h1}</h1><p>{lead}</p></div></div>'

def cta(about=''):
    q = f'?about={quote(about)}' if about else ''
    return (f'<section class="dark"><div class="wrap"><h2>Tell us about your space</h2>'
            f'<p>Share what you want done and your budget. We will discuss the design, scope and cost with you.</p>'
            f'<div class="actions"><a class="btn" href="{link("contact.html")}{q}">Send an enquiry</a>'
            f'<a class="btn ghost" href="tel:{TEL}">Call {PHONE}</a><a class="btn ghost" href="{mail(about)}">Email us</a></div></div></section>')

def areas_band():
    items = ''.join(f'<li>{n}</li>' for n in STATES)
    return (f'<section><div class="wrap split"><div><h2>Where we work</h2><p>SDInterior was established in {CITY}, {STATE}, '
            f'and takes on projects in {AREAS}.</p><p><a href="/contact">Ask about work in your area</a></p></div>'
            f'<ul class="states">{items}</ul></div></section>')

def steps(tag):
    return '<ol class="steps">' + ''.join(f'<li><{tag}>{n}</{tag}><p>{t}</p></li>' for n, t in STEPS) + '</ol>'

# Photo and crop shown for each service, in the order of SERVICES
SHOTS = [('showroom', '50% 50%'), ('kitchen', '50% 55%'), ('living', '50% 20%'), ('bedroom', '85% 55%'), ('showroom', '30% 100%')]

def shot(i, cls=''):
    name, pos = SHOTS[i]
    c = f' class="{cls}"' if cls else ''
    return (f'<img{c} src="/assets/img/{name}-1000.webp" alt="" width="{SIZES[name][0]}" height="{SIZES[name][1]}" '
            f'style="object-position:{pos}" loading="lazy" decoding="async">')

DRAWING = '''<svg viewBox="0 0 400 320" role="img" aria-label="Line drawing of a room that fills in at each step">
<defs><radialGradient id="glow"><stop offset="0" stop-color="#ffc36b" stop-opacity=".75"/><stop offset="1" stop-color="#ffc36b" stop-opacity="0"/></radialGradient></defs>
<g class="stage-g" data-from="3" style="stroke:none"><path d="M90 70H310V230H90Z" fill="#edc9a4"/><path d="M20 300L90 230H310L380 300Z" fill="#d9a06b" opacity=".5"/></g>
<g class="stage-g draw" data-from="1"><path pathLength="1" d="M20 20H380V300H20Z"/><path pathLength="1" d="M90 70H310V230H90Z"/><path pathLength="1" d="M20 20L90 70M380 20L310 70M20 300L90 230M380 300L310 230"/></g>
<g class="stage-g plan" data-from="2" style="stroke-dasharray:6 6"><path d="M108 100H170V230H108ZM190 180H296V230H190ZM190 96H296V136H190ZM100 48H300L280 60H120Z"/><path d="M90 252H310M90 245V259M310 245V259M334 70V230M327 70H341M327 230H341"/></g>
<g class="stage-g draw" data-from="3"><path pathLength="1" fill="#8f3b29" d="M108 100H170V230H108Z"/><path pathLength="1" d="M139 100V230M133 155V178M145 155V178"/><path pathLength="1" fill="#fff6ea" d="M186 180H298V188H186Z"/><path pathLength="1" fill="#b96a45" d="M190 188H296V230H190ZM190 96H296V136H190Z"/><path pathLength="1" d="M225 188V230M261 188V230M225 96V136M261 96V136"/><path pathLength="1" fill="#fff6ea" d="M100 48H300L280 60H120Z"/></g>
<g class="stage-g" data-from="4"><ellipse cx="200" cy="70" rx="170" ry="60" fill="url(#glow)" stroke="none"/><path d="M120 60H280" stroke="#e59a47" stroke-width="5"/><path d="M243 20V145"/><path d="M229 160Q243 132 257 160Z" fill="#e59a47"/><path d="M330 262H352L348 288H334Z" fill="#8f3b29"/><path d="M341 262C318 250 322 228 341 250C340 218 362 222 345 252C368 232 372 256 341 262Z" fill="#6f8f5a"/></g>
</svg>'''

FLOW = [('You tell us what you need', 'Which rooms or areas, what you want to change, and the budget you have in mind.'),
        ('We settle the details', 'You know what will be done and what it will cost before work starts.'),
        ('The work gets done', 'Furniture, ceiling, painting or civil work, as agreed, with one point of contact.'),
        ('We look at it together', 'We review the finished space with you.')]

def build():
    home = ('index.html', 'Home')
    bed = PROJECTS[1]
    short = ''.join(f'<li><a href="/services#{i}">{shot(k, "thumb")}<h3>{n}</h3><p>{d}</p></a></li>' for k, (i, n, d) in enumerate(SERVICES))
    views = ''.join(shot(k) for k in range(len(SERVICES)))
    page('index.html', f'SDInterior {CITY} | Interior Designers in Bihar, Jharkhand, Bengal',
         f'SDInterior, {CITY}: modular kitchens, false ceilings, furniture, painting and civil work in {AREAS}.',
f'''<div class="hero"><div class="hero-text">
<h1>Spaces you will love to live and work in</h1><div class="cove" aria-hidden="true"></div>
<p>Established in {CITY}, SDInterior handles furniture, false ceilings, painting and civil work across {AREAS}, from one team.</p>
<div class="actions"><a class="btn" href="/contact">Discuss your project</a><a class="btn ghost" href="/projects">See our projects</a></div>
</div><figure>{pic("kitchen", PROJECTS[0]["alt"], "(max-width:860px) 100vw, 60vw", lazy=False)}</figure></div>
<section><div class="wrap"><div class="intro"><h2>One room, several kinds of work</h2>
<p>A finished room is ceiling, lighting, furniture and walls working together. Select a point to look closer at this bedroom.</p></div>
{room(bed)}<p class="actions"><a class="btn ghost" href="{link(bed["file"])}">View the bedroom project</a></p></div></section>
<section class="tint"><div class="wrap"><h2>What we do</h2><div class="svc"><ul>{short}</ul><div class="svc-view" aria-hidden="true">{views}</div></div></div></section>
<section><div class="wrap"><h2>Recent projects</h2>{cards("h3")}</div></section>
<section class="tint"><div class="wrap split"><div><h2>How a project runs</h2><p>Four steps, with the scope and cost agreed before work begins.</p><p><a href="/how-we-work">Read how we work</a></p></div>{steps("h3")}</div></section>
{areas_band()}
{cta()}''')

    page('about.html', 'About SDInterior Gaya | Bihar, Jharkhand, West Bengal',
         f'SDInterior is an interior and exterior solutions provider established in {CITY}, {STATE}, working in {AREAS}.',
         head('About SDInterior', f'An interior and exterior solutions provider established in {CITY}, {STATE}, working in {AREAS}.') +
f'''<section><div class="wrap split"><div><h2>Practical, well finished, pleasant to be in</h2>
<p>We help clients create spaces that are practical, well finished and pleasant to live and work in.</p>
<p>From furniture and false ceilings to painting and civil work, several parts of your project can be handled by one team.</p></div>
<div><h2>Why SDInterior</h2><ul class="ticks">{"".join(f"<li>{w}</li>" for w in WHY)}</ul></div></div></section>{areas_band()}{cta()}''',
         og='living', current='about.html', crumbs=[home, ('about.html', 'About')])

    full = ''.join(f'<li id="{i}"><div class="shot">{shot(k)}</div><div><h2>{n}</h2><p>{d}</p><p><a href="/contact?about={quote(n)}">Enquire about {n.lower()}</a></p></div></li>' for k, (i, n, d) in enumerate(SERVICES))
    page('services.html', 'Furniture, False Ceiling and Painting Services | SDInterior Gaya',
         f'Furniture, false ceiling, painting, civil and exterior work from SDInterior, {CITY}, for projects in {AREAS}.',
         head('Our services', 'Take one service, or have several parts of your project handled by the same team.') +
         f'<section><div class="wrap"><ul class="services">{full}</ul></div></section>{cta()}',
         og='bedroom', current='services.html', crumbs=[home, ('services.html', 'Services')])

    page('projects.html', 'Interior Design Projects in Gaya | SDInterior',
         'Photos of SDInterior work in Gaya: kitchen, bedroom, living and drawing rooms, passage, office lounge and showroom.',
         head('Our projects', 'Homes, an office and a shopfront. Open a project to see what went into it.') +
         f'<section><div class="wrap">{cards("h2")}</div></section>{cta()}',
         og='showroom', current='projects.html', crumbs=[home, ('projects.html', 'Projects')])

    for n, p in enumerate(PROJECTS):
        nxt = PROJECTS[(n + 1) % len(PROJECTS)]
        view = room(p, lazy=False).replace('<img ', f'<img style="view-transition-name:{p["img"]}" ')
        page(p['file'], p['title'], p['desc'],
             head(p['name'], p['summary'], '<a href="/projects">Projects</a> / ' + p['name']) +
f'''<section><div class="wrap">{view}
<div class="intro" style="margin:48px 0 0"><h2>About this space</h2><p>{p["body"]}</p>
<div class="actions"><a class="btn" href="/contact?about={quote(p["name"])}">Enquire about similar work</a>
<a class="btn ghost" href="{link(nxt["file"])}">Next: {nxt["name"].lower()}</a></div></div></div></section>''',
             og=p['img'], current='projects.html', crumbs=[home, ('projects.html', 'Projects'), (p['file'], p['name'])])

    flow = ''.join(f'<li data-caption="Step {k + 1} of 4: {n.lower()}"><div class="mini s{k + 1}" aria-hidden="true">{DRAWING.replace("glow", f"glow{k}")}</div><h2>{n}</h2><h3>{h}</h3><p>{t}</p></li>'
                   for k, ((n, _), (h, t)) in enumerate(zip(STEPS, FLOW)))
    page('how-we-work.html', 'How We Work: From Discussion to Handover | SDInterior, Gaya',
         'How an SDInterior project runs: we discuss your needs and budget, agree design and cost, carry out the work and hand over.',
         head('How we work', 'Four steps from the first conversation to the finished room. See it take shape.') +
         f'''<section><div class="wrap flow"><figure class="drawing">{DRAWING}<figcaption></figcaption></figure><ol>{flow}</ol></div></section>
<section class="tint"><div class="wrap split"><div><h2>Before you call</h2><p>A few things make the first conversation quicker.</p></div>
<ul class="ticks"><li>The rooms or areas you want worked on</li><li>Photos of the space as it is now</li><li>Rough measurements, if you have them</li><li>The budget you have in mind</li></ul></div></section>{cta()}''',
         og='living', current='how-we-work.html', crumbs=[home, ('how-we-work.html', 'How we work')])

    opts = ''.join(f'<option>{o}</option>' for o in ['A general enquiry'] + [p['name'] for p in PROJECTS] + [s[1] for s in SERVICES])
    regions = ''.join(f'<option>{n}</option>' for n in STATES + ['Another state'])
    page('contact.html', f'Contact SDInterior, {CITY} | {PHONE}',
         f'Call, WhatsApp or email {PERSON} at SDInterior, {ADDRESS}. Working in {AREAS}.',
         head('Contact us', 'Call, message or visit us at Anugrah College More.') +
f'''<section><div class="wrap split"><div><h2>Reach us</h2><dl class="facts">
<dt>Contact person</dt><dd>{PERSON}</dd><dt>Phone</dt><dd><a href="tel:{TEL}">{PHONE}</a></dd>
<dt>WhatsApp</dt><dd><a href="{WA}">Start a chat</a></dd><dt>Email</dt><dd><a href="{mail()}">{EMAIL}</a></dd>
<dt>Areas we work in</dt><dd>{AREAS}</dd><dt>Office</dt><dd><address>{ADDRESS}</address><a href="{MAP}">Find on Google Maps</a></dd></dl></div>
<div><h2>Send an enquiry</h2><form id="enquiry" data-wa="{WA_BASE}" data-email="{EMAIL}" data-person="{PERSON}">
<label>Your name<input name="fullname" autocomplete="name" required></label>
<label>What is it about?<select name="service">{opts}</select></label>
<label>State<select name="region">{regions}</select></label>
<label>Town or locality<input name="place" autocomplete="address-level2"></label>
<label>What would you like done?<textarea name="details" rows="5" required></textarea></label>
<div class="send"><button class="btn" type="submit" value="whatsapp">Send on WhatsApp</button>
<button class="btn ghost" type="submit" value="email">Send by email</button></div>
<p class="hint">This opens WhatsApp or your email app with the message filled in. You press send there.</p></form>
<noscript><p>Please call or email us using the details on this page.</p></noscript></div></div></section>''',
         og='showroom', current='contact.html', crumbs=[home, ('contact.html', 'Contact')])

    page('404.html', 'Page not found | SDInterior', 'This page does not exist.',
         head('Page not found', 'The address may be wrong or the page may have moved.') +
         '<section><div class="wrap"><a class="btn" href="/">Go to the home page</a></div></section>', noindex=True)

    (SITE / 'site.webmanifest').write_text(json.dumps({'name': 'SDInterior', 'short_name': 'SDInterior',
        'start_url': '/', 'display': 'browser', 'theme_color': '#8f3b29', 'background_color': '#ffffff',
        'icons': [{'src': f'/assets/img/icon-{s}.png', 'sizes': f'{s}x{s}', 'type': 'image/png'} for s in (192, 512)]}))
    robots = 'User-agent: *\nAllow: /\n'
    sm = SITE / 'sitemap.xml'
    if DOMAIN:
        paths = ['index.html'] + [n[0] for n in NAV] + [p['file'] for p in PROJECTS]
        sm.write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
            ''.join(f'  <url><loc>{url(p)}</loc></url>\n' for p in paths) + '</urlset>\n')
        robots += f'Sitemap: {DOMAIN}/sitemap.xml\n'
    elif sm.exists():
        sm.unlink()
    (SITE / 'robots.txt').write_text(robots)
    sha = base64.b64encode(hashlib.sha256(JS_FLAG.encode()).digest()).decode()
    headers = f'''/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Content-Security-Policy: default-src 'self'; script-src 'self' 'sha256-{sha}'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'

/assets/fonts/*
  Cache-Control: public, max-age=31536000, immutable

/assets/img/*
  Cache-Control: public, max-age=86400
'''
    # Keep the temporary Cloudflare address out of Google once a real domain is set
    if DOMAIN and not DOMAIN.endswith(('.workers.dev', '.pages.dev')):
        headers += '\nhttps://:project.:subdomain.workers.dev/*\n  X-Robots-Tag: noindex\n\nhttps://:project.pages.dev/*\n  X-Robots-Tag: noindex\n'
    (SITE / '_headers').write_text(headers)
    print('Built', len(list(SITE.glob('*.html'))), 'pages', 'for ' + DOMAIN if DOMAIN else '(no domain set)')

build()
