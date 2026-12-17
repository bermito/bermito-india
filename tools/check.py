"""Offline release check. Run with python3 -B check.py after build.py."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,urljoin
from xml.etree import ElementTree
import json
import re

base=Path(__file__).resolve().parents[1]
host='https://www.bermito.in'
sitemap=ElementTree.parse(base/'sitemap.xml')
listed=[n.text for n in sitemap.iter() if n.tag.endswith('}loc')]
assert len(listed)==len(set(listed))
assert 'Sitemap: '+host+'/sitemap.xml' in (base/'robots.txt').read_text()
class Document(HTMLParser):
    def __init__(self, file):
        super().__init__()
        self.tags=[]
        self.ids=set()
        self.source=file.read_text()
        self.feed(self.source)
        self.close()
    def handle_starttag(self,name,attributes):
        attrs=dict(attributes)
        self.tags.append((name,attrs))
        if 'id' in attrs:
            assert attrs['id'] not in self.ids, attrs['id']
            self.ids.add(attrs['id'])
    def select(self,tag,**kw):
        return [atts for name,atts in self.tags if tag==name and all(atts.get(k)==v for k,v in kw.items())]
docs={ '/'+str(p.relative_to(base))[:-len('index.html')]:Document(p) for p in [base/'index.html',base/'roastery/index.html',*(base/'journal').rglob('index.html')]}
assert {host+url for url in docs}==set(listed)
assert {'/','/journal/','/journal/tasting-tsiese/','/journal/two-coffee-bars/','/journal/coffee-by-the-sea/','/roastery/'} <= docs.keys()
seen=set()
descriptions=set()
external=set()
internal=0
index=json.loads((base/'assets/stories.json').read_text())
assert len(index)==len(docs)-3
for item in index:
    assert item['url'] in docs
    assert (base/'assets'/item['thumb']).is_file()
    assert (base/'assets'/item['cover']).is_file()
    assert item['title'] in docs[item['url']].source
    assert item['url'] in docs['/journal/'].source
for url,page in docs.items():
    origin=host+url
    assert len(page.select('h1'))==1,url
    assert len(page.select('main'))==1,url
    assert len(page.select('a',href='https://www.ploomi.in/'))>=3, url
    assert page.select('meta',name='robots')[0]['content'].startswith('index,follow')
    assert '/blogs/journal' not in page.source and 'chatgpt.site' not in page.source
    assert all(el.get('aria-labelledby','') in page.ids for el in page.select('a') if 'aria-labelledby' in el)

    assert len(page.select('title'))==1,url
    title=re.search('<title>([^<]+)</title>',page.source).group(1)
    assert title not in seen
    seen.add(title)
    desc=page.select('meta',name='description')[0]['content']
    assert desc and desc not in descriptions,url
    descriptions.add(desc)
    assert [x['href'] for x in page.select('link',rel='canonical')]==[origin]
    assert page.select('meta',property='og:url')[0]['content']==origin
    image=page.select('meta',property='og:image')[0]['content']
    assert (base/urlsplit(image).path.lstrip('/')).is_file()
    graph=json.loads(re.search('<script type="application/ld\\+json">(.*?)</script>',page.source,re.S).group(1))['@graph']
    assert any(item['@type'] in ('WebPage','AboutPage','CollectionPage') and item['url']==origin for item in graph)
    if url.startswith('/journal/') and url!='/journal/':
        assert any(item['@type']=='BlogPosting' and item['url']==origin and item['headline'] for item in graph),url
        assert any(item['@type']=='BreadcrumbList' for item in graph),url
        story=next(i for i in graph if i['@type']=='BlogPosting')
        assert story['datePublished']==page.select('time')[0]['datetime']
        assert story['author']['url']==host+'/roastery/'

    for tag,attrs in page.tags:
        if tag=='img': assert 'alt' in attrs,url
        for name in ('src','href','poster'):
            if name not in attrs: continue
            value=attrs[name]
            absolute=urljoin(origin,value)
            link=urlsplit(absolute)
            if link.netloc!='www.bermito.in':
                assert link.scheme in ('https','mailto'), value
                external.add(value)
                continue
            if link.path in docs:
                assert not link.fragment or link.fragment in docs[link.path].ids,(url,value)
                internal+=1
            else:
                f=(base/link.path.lstrip('/'))
                assert f.is_file() and f.stat().st_size>0,(url,value)
assert set(e.text for e in ElementTree.parse(base/'journal/feed.xml').findall('.//item/link'))=={host+i['url'] for i in index}
assert Document(base/'404.html').select('meta',name='robots')[0]['content']=='noindex'
for image in (base/'assets').glob('*.svg'):
    ElementTree.parse(image)
for path in re.findall(r'url\(([^)]+)\)',(base/'assets/site.css').read_text()):
    assert (base/'assets'/path.strip('"')).is_file(),path
print(f'{len(docs)} pages, {len(index)} articles, {internal} internal links including fragments, {len(external)} distinct external destinations')
print('Sitemap, canonical URLs, titles, descriptions, structured data, media and fonts passed.')
