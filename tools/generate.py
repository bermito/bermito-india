"""Build the static home, roastery and journal pages. Needs only Python 3."""
from pathlib import Path
from html import escape as esc
import json, re, math
from datetime import date
from xml.sax.saxutils import escape as xml_escape
from journal import posts, TRADE, TRIAL, SHOP

OUT = Path(__file__).resolve().parents[1]
SITE = 'https://www.bermito.in'
ARCHIVE = '/journal/'
MAIL = 'hello@bermito.com'
ORG = {'@type':'Organization','@id':SITE+'/#organisation','name':'Bermito Coffee Roasters','legalName':'Bermito Coffee Labs LLP','url':SITE+'/',
       'sameAs':['https://bermito.com/', 'https://www.instagram.com/bermitoindia/'],
       'logo':SITE+'/assets/bermito-logo.svg','email':MAIL,
       'address':{'@type':'PostalAddress','addressLocality':'Kozhikode','addressRegion':'Kerala','addressCountry':'IN'},
       'brand':[{'@type':'Brand','name':'Bermito Coffee Roasters','url':'https://bermito.com/'},
                {'@type':'Brand','name':'Ploomi Coffee by Bermito','url':TRADE}]}
WEBSITE = {'@type':'WebSite','@id':SITE+'/#website','name':'Bermito','alternateName':'Bermito Coffee Roasters','url':SITE+'/','publisher':{'@id':ORG['@id']},'inLanguage':'en-IN'}
# Dates reflect the first public release on Bermito.in. Keep them stable on rebuilds.
LAUNCH = '2026-12-17'
pages = {}
def readable(day):
    d = date.fromisoformat(day)
    return f"{d.day} {d:%B %Y}"

catalog = {post['slug']:post for post in posts}
topics = list(dict.fromkeys(post['topic'] for post in posts))
def out(path, data):
    f = OUT/path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(data.strip()+'\n', encoding='utf-8')
def clean(raw):
    return re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',raw)).strip()
def encode(obj):
    return json.dumps(obj, ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
for p in posts:
    p.setdefault('published', LAUNCH)
    p.setdefault('modified', p['published'])
    p['url'] = ARCHIVE+p['slug']+'/'
    words = clean(p['lead']+' '+' '.join(s[1]+' '+s[2] for s in p['sections']))
    p['minutes'] = math.ceil(len(words.split())/210)
    p['words'] = len(words.split())
    p['text'] = words + ' ' + ' '.join(p['cta'][:2])
    p['thumb'] = 'thumbs/' + p['slug'] + '.webp'
index = [{key:p[key] for key in ('topic','title','deck','cover','thumb','url','keywords','text')} for p in posts]
out('assets/stories.json',encode(index))

SEARCH = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" width="21" height="21" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="10.6" cy="10.6" r="7.5"/><path d="m16.3 16.2 5 5"/></svg>'
CLOSE = '<svg viewBox="0 0 24 24" aria-hidden="true" width="24" height="24" stroke="currentColor" stroke-width="1.6"><path d="m5 5 14 14M5 19 19 5"/></svg>'
SHARE = '<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M9.5 14.5l5-5m-4.8-2.3 2.7-2.7a5 5 0 0 1 7.1 7.1l-2.7 2.7M7.2 9.7l-2.7 2.7a5 5 0 0 0 7.1 7.1l2.7-2.7"/></svg>'
LOGO = '<img src="/assets/bermito-logo.svg" alt="Bermito" width="138" height="38">'
def header(page):
    links = [('home','/','Our brands'),('journal',ARCHIVE,'Journal'),('about','/roastery/','Our roastery'),('trade',TRADE,'Ploomi'),('footer','#contact','Contact')]
    nav = ''
    for key, path, name in links:
        active = ' aria-current="page"' if page==key else (' aria-current="location"' if page=='article' and key=='journal' else '')
        external = ' <span class="external" aria-hidden="true">↗</span>' if key=='trade' else ''
        nav += f'<a href="{path}"{active}>{name}{external}</a>'
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="mast" id="top"><div class="wrap mast-row">
  <a class="logo" href="/" aria-label="Bermito home">{LOGO}</a>
  <nav class="primary" aria-label="Main">{nav}</nav>
  <a class="phone-journal" href="/journal/">Journal</a>
  <a class="lookup" href="/journal/#find" aria-label="Search the journal">{SEARCH}<span>Search</span></a>
  <details class="menubar"><summary aria-label="Navigation menu"><span></span></summary><nav aria-label="Mobile">{nav}</nav></details>
</div></header>"""

FOOT = f"""<footer id="contact">
<div class="wrap">
  <div class="footer-grid">
    <div class="foot-brand"><a href="/" aria-label="Bermito home">{LOGO}</a><p>Specialty coffee roasters<br>Kozhikode, Kerala, India</p></div>
    <div><h2>Our brands</h2><a href="{SHOP}">Shop Bermito coffee</a><a href="{TRADE}">Ploomi Coffee wholesale</a><a href="{TRIAL}">Café samples</a></div>
    <div><h2>Explore</h2><a href="/journal/">Coffee journal</a><a href="/roastery/">Our roastery</a><a href="/journal/kerala-specialty-coffee/">Kerala coffee guide</a><a href="/journal/coffee-by-the-sea/">The beach film</a></div>
    <div><h2>Get in touch</h2><a href="mailto:{MAIL}">{MAIL}</a><a href="https://bermito.com/pages/contact">Contact the roastery</a><a href="https://www.instagram.com/bermitoindia/">Instagram</a></div>
    <a class="footer-symbol" href="#top" aria-label="Back to top"><img src="/assets/live-through-coffee-disk.svg" alt="" loading="lazy" width="108" height="108"></a>
  </div>
  <div class="base"><span>© 2026 Bermito Coffee Labs LLP</span><a href="#top">Back to top</a></div>
</div></footer>
<dialog class="search-popup" aria-labelledby="search-title">
  <div class="popup-inner"><div class="popup-head"><h2 id="search-title">Search the journal</h2><button type="button" class="close" aria-label="Close search">{CLOSE}</button></div>
  <form method="get" action="/journal/" role="search" class="query">{SEARCH}<input type="search" id="quick" name="q" placeholder="Try Kerala, espresso or pour-over" aria-label="Search stories" autocomplete="off" maxlength="100" autofocus><button class="see-all" type="submit">View all</button></form>
  <div class="direct" hidden></div><p class="quick-status micro" role="status"></p><div class="suggestions"></div></div>
</dialog>"""

def page(route, kind, title, desc, card, alt, content, extra, crumbs):
    post = next((p for p in posts if p['url']==route), None)
    updated = post['modified'] if post else (max(p['modified'] for p in posts) if kind == 'journal' else '2026-12-18')
    pages[route] = updated
    reading_font = '<link rel="preload" as="font" crossorigin type="font/woff2" href="/assets/fonts/Fraunces_400Regular.woff2">' if kind in ('article','journal') else ''
    article_meta = ''
    if post:
        article_meta = f'''<meta property="article:published_time" content="{post['published']}">
<meta property="article:modified_time" content="{post['modified']}">
<meta property="article:section" content="{post['topic']}">
<meta name="author" content="Bermito Coffee Roasters">'''
    address = SITE+route
    graph = [ORG, WEBSITE,{'@type':{'home':'WebPage','journal':'CollectionPage','article':'WebPage','about':'AboutPage'}[kind],
             '@id':address+'#webpage','url':address,'name':title,'description':desc,'isPartOf':{'@id':WEBSITE['@id']},'inLanguage':'en-IN',
             'primaryImageOfPage':{'@type':'ImageObject','url':SITE+'/assets/'+card}}]
    if kind in ('article', 'journal'):
        graph[-1]['mainEntity']={'@id':address+('#story' if post else '#journal')}
    if crumbs:
        graph[-1]['breadcrumb'] = {'@id':address+'#breadcrumbs'}
        graph.append({'@type':'BreadcrumbList','@id':address+'#breadcrumbs','itemListElement':[
          {'@type':'ListItem','position':n+1,'name':label,'item':SITE+url} for n,(label,url) in enumerate([('Home','/')]+crumbs)]})
    metadata = encode({'@context':'https://schema.org','@graph':graph+extra})
    out(route.strip('/')+'/index.html' if route!='/' else 'index.html',f"""<!DOCTYPE html>
<html lang="en-IN"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{address}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="alternate" type="application/rss+xml" title="Bermito Coffee Journal" href="{SITE}/journal/feed.xml">
<meta name="theme-color" content="#fcfaf5">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta property="og:locale" content="en_IN">
<meta property="og:type" content="{'article' if kind=='article' else 'website'}">
<meta property="og:site_name" content="Bermito">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{address}">
<meta property="og:image" content="{SITE}/assets/{card}">
<meta property="og:image:alt" content="{esc(alt)}">
{article_meta}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{SITE}/assets/{card}">
<meta name="twitter:image:alt" content="{esc(alt)}">
<link rel="preload" as="font" crossorigin type="font/woff2" href="/assets/fonts/BrunswickGrotesque-Regular.woff2">
{reading_font}
<link rel="stylesheet" href="/assets/site.css">
<noscript><style>.tools,[data-recipe],[data-recipe-intro],[data-costs]{{display:none!important}}</style></noscript>
<script type="application/ld+json">{metadata}</script>
<script src="/assets/site.js" defer></script>
</head>
<body class="{kind}">
{header(kind)}
<main id="main">{content}</main>
{FOOT}
</body></html>""")

def card(p, heading=2, eager=False):
    return f"""<article class="story-tile {p['slug']}" data-topic="{p['topic']}">
<a href="{p['url']}" aria-labelledby="title-{p['slug']}"><div class="frame"><img src="/assets/{p['cover']}" alt="{esc(p['alt'])}" {'fetchpriority="high"' if eager else 'loading="lazy"'} decoding="async"></div>
<div class="category"><span>{p['topic']}</span><span>{p['minutes']} min read</span></div>
<h{heading} id="title-{p['slug']}">{p['title']}</h{heading}><p>{p['deck']}</p></a></article>"""

STAMP = """<a class="seal" href="/roastery/" aria-label="Roasted in Kozhikode, Kerala, India. Visit our roastery story.">
<svg viewBox="0 0 124 124" aria-hidden="true">
<defs><path id="upper" d="M 14,62 A 48,48 0 1 1 110,62"/><path id="lower" d="M 9,62 A 53,53 0 0 0 115,62"/></defs>
<g><text text-anchor="middle"><textPath href="#upper" startOffset="50%">ROASTED IN KOZHIKODE</textPath></text>
<text text-anchor="middle"><textPath href="#lower" startOffset="50%">KERALA, INDIA</textPath></text>
<path d="M13 70l1.6 4.2L19 76l-4.4 1.6L13 82l-1.6-4.4L7 76l4.4-1.8zM111 70l1.6 4.2L117 76l-4.4 1.6L111 82l-1.6-4.4L105 76l4.4-1.8z"/></g>
</svg><img src="/assets/bermito-logomark.svg" width="24" height="64" alt=""></a>"""

def home():
    body = f"""<h1 class="visually">Bermito and Ploomi, specialty coffee roasters in Kozhikode, Kerala</h1>
<section class="brands" id="brands" aria-label="Our two brands">
  <a class="choice retail" href="{SHOP}">
    <img class="panorama" src="/assets/pour.jpg" alt="" width="910" height="512" fetchpriority="high">
    <div class="brand-content"><h2><img src="/assets/bermito-logo.svg" width="280" height="78" alt="Bermito Coffee Roasters"></h2>
    <p>Specialty coffee roasted in Kozhikode, Kerala.</p>
    <span class="pill">Shop coffee</span></div>
  </a>
  <a class="choice trade" href="{TRADE}">
    <img class="panorama" src="/assets/training.webp" alt="" width="933" height="1400" fetchpriority="high">
    <div class="brand-content"><h2><img src="/assets/ploomi-white.svg" width="334" height="72" alt="Ploomi Coffee by Bermito"></h2>
    <p>Wholesale coffee for cafés and businesses.</p>
    <span class="pill">Visit Ploomi <span aria-hidden="true" class="external">↗</span></span></div>
  </a>
  {STAMP}
</section>
<section class="wrap highlights" id="journal" aria-labelledby="journal-heading">
<div class="section-line"><h2 id="journal-heading">The Coffee <em>Journal</em></h2><a class="under" href="/journal/"><span class="view-all">View all</span><span class="all">All</span> stories</a></div>
<div class="grid tiles">{''.join(card(p,3) for p in posts[:3])}</div>
</section>"""
    page('/','home','Specialty Coffee Roasters in Kerala | Bermito & Ploomi',
    'Meet Bermito Coffee Roasters in Kozhikode, Kerala. Shop coffee for home, visit Ploomi for wholesale, or explore Kerala estates and brewing guides.',
    'beach-brew.jpg','A pour-over on the Kerala coast',body,[],[])

def journal():
    intro = 'Explore Indian coffee farms, learn to brew at home and find practical guides for cafés from Bermito Coffee Roasters in Kozhikode.'
    filters = ''.join(f'<button type="button" data-filter="{t}" aria-pressed="false">{t}</button>' for t in topics)
    # Keep the feature, then surface other stories than the two already shown on home.
    order = posts[:1] + posts[3:5] + posts[1:3] + posts[5:]
    body = f"""<div class="wrap archive"><header class="archive-title"><h1>The Coffee <em>Journal</em></h1>
      <p>Stories from Indian coffee farms, recipes for your kitchen and notes from behind the café counter.</p></header>
      <div class="tools" id="find"><div class="topics" role="group" aria-label="Choose a topic"><button type="button" data-filter="" aria-pressed="true">All stories</button>{filters}</div>
      <form class="query" role="search">{SEARCH}<input name="q" aria-label="Search the journal" placeholder="Search the journal" autocomplete="off" type="search" maxlength="100"></form></div>
      <div class="direct" hidden></div><div class="count visually" role="status"></div>
      <div class="empty" hidden><h2>No stories found</h2><p>Try a shorter search or choose another topic.</p><button class="under" type="button">Show all stories</button></div>
      <div class="grid tiles" id="stories">{''.join(card(p,eager=i==0) for i,p in enumerate(order))}</div></div>"""
    schema = {'@type':'Blog','name':'The Coffee Journal','@id':SITE+ARCHIVE+'#journal','url':SITE+ARCHIVE,
      'description':intro,'publisher':{'@id':ORG['@id']},'inLanguage':'en-IN','blogPost':[
        {'@type':'BlogPosting','url':SITE+p['url'],'headline':p['title'],'@id':SITE+p['url']+'#story'} for p in posts]}
    page(ARCHIVE,'journal','Indian Coffee Journal, Brewing & Café Guides | Bermito',intro,
         posts[0]['cover'],posts[0]['alt'],body,[schema],[('Journal',ARCHIVE)])

def article(p):
    toc = ''.join(f'<a href="#{anchor}">{title}</a>' for anchor,title,_ in p['sections'])
    sections = ''.join(f'<h2 id="{anchor}">{title}</h2>{section}' for anchor,title,section in p['sections'])
    cross = ''.join(card(catalog[s],3) for s in p['related'])
    caption,action,target = p['cta']
    stamp = f'<time datetime="{p["published"]}">{readable(p["published"])}</time>'
    if p['published'] != p['modified']:
        stamp += f' · Updated <time datetime="{p["modified"]}">{readable(p["modified"])}</time>'
    body = f"""<article class="wrap reading {p['slug']}">
<header class="opening">
<div><nav class="crumb" aria-label="Breadcrumb"><a href="/journal/">Journal</a><span>/</span><a href="/journal/?topic={p['topic'].lower().replace('é','e').replace(' ','-')}">{p['topic']}</a></nav>
<h1>{p['title']}</h1><p>{p['deck']}</p>
<div class="credit"><img src="/assets/bermito-logomark.svg" alt="" width="13" height="34"><div><a href="/roastery/" rel="author">Bermito Coffee Roasters</a><div class="dateline">{stamp}<span>{p['minutes']} min read</span></div></div></div></div>
<div class="frame"><img src="/assets/{p['cover']}" alt="{p['alt']}" fetchpriority="high"></div>
</header>
<div class="page-columns">
<aside class="contents"><div><h2>In this story</h2><nav aria-label="Sections">{toc}</nav>
<button class="share" hidden type="button">{SHARE}<span aria-live="polite">Copy link</span></button></div></aside>
<div class="prose">{p['lead']}{sections}
<div class="invite"><p>{caption}</p><a class="under" href="{target}">{action}</a></div>
</div></div></article>
<section class="wrap more"><div class="section-line"><h2>Read <em>next</em></h2><a class="under" href="/journal/">All stories</a></div><div class="grid tiles">{cross}</div></section>"""
    address = SITE+p['url']
    schema = {'@type':'BlogPosting','@id':address+'#story','url':address,'headline':p['title'],'description':p['deck'],'articleSection':p['topic'],
         'datePublished':p['published'],'dateModified':p['modified'],
         'image':SITE+'/assets/'+p['cover'],'inLanguage':'en-IN','mainEntityOfPage':{'@id':address+'#webpage'},'wordCount':p['words'],
         'isPartOf':{'@type':'Blog','@id':SITE+ARCHIVE+'#journal','name':'The Coffee Journal','url':SITE+ARCHIVE},
         'author':{'@type':'Organization','name':'Bermito Coffee Roasters','url':SITE+'/roastery/'},'publisher':{'@id':ORG['@id']}}
    if p['slug']=='coffee-by-the-sea':
        schema['video']={'@type':'VideoObject','name':'Coffee by the sea in Kozhikode','description':p['deck'],
              'thumbnailUrl':SITE+'/assets/hero-desktop.jpg','contentUrl':SITE+'/assets/hero-desktop.mp4',
              'uploadDate':p['published'],'duration':'PT14.6S'}
    page(p['url'],'article',p['seo']+' | Bermito',p['deck'],p['cover'],p['alt'],body,[schema],[('Journal',ARCHIVE),(p['title'],p['url'])])


def roastery():
    process = [
    ('selection', 'green-beans.webp', 'Unroasted coffee in cupped hands', 'Choosing a lot', 'We start with the farm, the people who grew the coffee and the choices they made after harvest. A small sample roast gives us a first taste. We write down what we’d like to keep in the cup.'),
    ('roasting', 'cooling.webp', 'Beans moving in a roaster’s cooling tray', 'Finding the roast', 'Here in Kozhikode, we roast in small batches. For each lot, we adjust the heat, airflow and timing. We’re looking for the point where we can taste the sweetness and still pick out the fruit or spice we found in that first sample.'),
    ('tasting', 'bermito-tasting.webp', 'A member of our team tasting coffee at the brew bench', 'Tasting as it cools', 'We smell the coffee first. Then we taste it warm and come back to it as it cools. A note like sweet lime might only show up after a few minutes. Those are the moments we try to describe on the pack.')]
    guide = '<a class="under" href="/journal/kerala-specialty-coffee/">Compare three Kerala coffees</a>'
    steps = ''.join(f'<section id="{key}"><div class="frame"><img src="/assets/{image}" alt="{alt}" loading="lazy"></div><h3>{label}</h3><p>{copy}</p>{guide if key=="selection" else ""}</section>' for key,image,alt,label,copy in process)
    body = f"""<div class="wrap about-page"><section class="opening" id="roastery">
<div><p class="micro">Our roastery</p><h1>Roasted in <em>Kozhikode.</em></h1>
<p>It started with a small lot of coffee. We wanted to know where its sweetness came from, and how much of it we could bring out in the roast.</p>
<p>Here in Kozhikode, also known as Calicut, we roast for home brewers through <a href="{SHOP}">Bermito Coffee Roasters</a> and for cafés through <a href="{TRADE}">Ploomi Coffee</a>. <a href="/journal/two-coffee-bars/">How we choose coffee for each.</a></p>
</div><figure><div class="frame"><img src="/assets/founders.webp" fetchpriority="high" alt="The two brothers behind Bermito sitting by the sea in Kozhikode"></div>
<figcaption>The brothers behind Bermito, Kozhikode.</figcaption></figure></section>
<section id="process"><div class="section-line"><h2>From green bean <em>to cup</em></h2></div><div class="grid">{steps}</div></section>
<section class="coast"><img src="/assets/beach-brew.jpg" alt="A pour-over on Kozhikode beach at sunset" loading="lazy"><div><p class="micro">Beyond the roastery</p><h2>Coffee by <em>the sea</em></h2><p>When the light starts to turn, there’s time for one more coffee on the beach. We took our grinder and kettle and made a short film of it.</p><a class="under" href="/journal/coffee-by-the-sea/#a-brew-in-a-few-frames">Watch the film</a></div></section>
</div>"""
    page('/roastery/','about','Inside Bermito Coffee Roastery in Kozhikode, Kerala',
    'Meet the brothers behind Bermito and Ploomi, and follow a coffee from the first green sample to the tasting table in our Kozhikode roastery.',
    'founders.webp','Bermito’s founders by the sea',body,[],[('Our roastery','/roastery/')])

if __name__ == '__main__':
    home()
    journal()
    for post in posts:
        article(post)
    roastery()
    out('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+
        ''.join(f'  <url><loc>{SITE}{route}</loc><lastmod>{pages[route]}</lastmod></url>\n' for route in pages)+'</urlset>')
    out('robots.txt',f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml')
    items = []
    for p in sorted(posts,key=lambda p:p['published'],reverse=True):
        uri = SITE+p['url']
        items.append(f'''<item><title>{xml_escape(p['title'])}</title><link>{uri}</link>
<guid isPermaLink="true">{uri}</guid><description>{xml_escape(p['deck'])}</description>
<category>{xml_escape(p['topic'])}</category></item>''')
    out('journal/feed.xml', f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>
<title>The Coffee Journal by Bermito</title><link>{SITE}/journal/</link>
<atom:link href="{SITE}/journal/feed.xml" rel="self" type="application/rss+xml"/>
<description>Indian coffee farms, home brewing and café guides from Kozhikode, Kerala.</description>
<language>en-IN</language>
{''.join(items)}
</channel></rss>''')
    out('404.html', f'''<!DOCTYPE html><html lang="en-IN"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>Page not found | Bermito</title>
<link rel="stylesheet" href="/assets/site.css"><link rel="icon" href="/assets/favicon.svg">
<script defer src="/assets/site.js"></script></head><body class="missing">{header('missing')}
<main class="wrap archive" id="main"><div class="opening">
<div><p class="micro">404</p><h1>We couldn’t find that page.</h1>
<p>Try the <a href="/journal/">Coffee Journal</a>, <a href="{SHOP}">shop Bermito</a> or <a href="{TRADE}">visit Ploomi</a> for wholesale coffee.</p></div>
<div class="frame"><img src="/assets/hero-desktop.jpg" alt="A yellow umbrella and a chair on the beach in Kozhikode"></div>
</div></main>{FOOT}</body></html>''')
    print('Generated',len(pages),'static pages including',len(posts),'journal stories')

