"""Validate local cross-references and generated outputs without network requests."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import csv, json, re, xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1]
def read(p):
    return (R/p).read_text(encoding="utf-8")
d=json.loads(read('data/catalog.json'))
data=d["items"]
urls={x["url"] for x in data}
assert len(urls)==len(data)==len({x["name"].casefold() for x in data})
assert len({x["id"] for x in d["groups"]})==len(d["groups"])
md=read("README.md")
class Scan(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=set()
        self.urls=set()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if "id" in a:
            assert a["id"] not in self.ids, a["id"]
            self.ids.add(a["id"])
        if tag=='a':
            if a.get("target")=="_blank":
                assert 'noopener' in a.get('rel','')
            if a.get('href','').startswith('https://'):
                self.urls.add(a["href"])
web=read("index.html")
doc=Scan()
doc.feed(web)
assert urls<=doc.urls
assert '@@' not in web
assert json.loads(web.split('id="dataset" type="application/json">')[1].split('</script>')[0])==d
assert set(re.findall(r'url\(#([^)]+)\)',web))<=doc.ids
for t in data:
    assert ']('+t['url']+')' in md,t['name']
    assert not any(ord(k)<32 for k in t['url'])
    for field in ('guide','package','terms','url'):
        if field not in t:continue
        u=urlsplit(t[field])
        assert not u.username and u.scheme=='https' and u.netloc and not u.query,t
    assert '<a name="'+t['group']+'">' in md
for path in R.glob('*.md'):
    s=path.read_text(encoding='utf-8')
    names=set(re.findall('<a name="([^"]+)"',s))
    names.update(h.strip().lower().replace(' ','-') for h in re.findall(r'^#+ (.+)$',s,flags=re.M))
    for a in re.findall(r'\]\(([^)]+)\)',s)+re.findall(r'(?:src|srcset)="([^"]+)"',s):
        if a.startswith('https://'):continue
        if a.startswith('#'):assert a[1:] in names,(a,path)
        else:assert (R/a.split('#')[0]).is_file(),(a,path)
for path in (R/'assets').glob('*.svg'):
    ET.parse(path)
    assert not re.search(r'<script|<foreignObject|href=|onload=',path.read_text(encoding="utf-8"),re.I)
with (R/"data/tools.csv").open(encoding="utf-8-sig",newline="") as f:
    values=list(csv.reader(f))
    assert len(values)==len(data)+1 and {v[5] for v in values[1:]}==urls
    assert {len(v) for v in values}=={len(values[0])}
    assert all(not re.match('^[+=@-]',c) for v in values for c in v)
study=d['studies']
refs=read('BRIDGES.md')
all_ids={x['id'] for x in study}
source={x['name']:x['url'] for x in data}
assert len(all_ids)==len(study)>=2
assert 'data-view="bridges"' in web
for x in study:
    assert '<a name="'+x['id']+'"></a>' in refs
    assert '(BRIDGES.md#'+x['id']+')' in md
    assert ']('+source[x['name']]+')' in refs
    assert all(x[k].strip() and x[k] in refs for k in d['studyFields'])
    for label,url in x['refs']:
        assert '['+label+']('+url+')' in refs
        u=urlsplit(url)
        assert u.scheme=='https' and u.hostname and not u.username and not u.query
for c in d['chapters']:
    assert c['url'].endswith('#page='+str(c['page']))
    assert c['url'] in refs and c['url'] in md and c['code'] in refs
for path in R.glob('*.md'):
    body=path.read_text(encoding='utf-8')
    for filename,key in re.findall(r'\]\(([A-Z]+\.md)#([a-z0-9-]+)\)',body):
        assert '<a name="'+key+'"></a>' in read(filename),(filename,key)
    assert set(re.findall(r'&(?:left|right)=([a-z0-9-]+)',body))<=all_ids
for filename,num in [('bridges',len(study)),('field-template',len(d['fieldRows']))]:
    with (R/'data'/(filename+'.csv')).open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.reader(f))
    assert len(rows)==num+1
    assert all(len(row)==len(rows[0]) for row in rows)
    assert all(not re.match('^[+=@-]',c) for row in rows for c in row)
    if filename=='bridges':
        assert {row[-3] for row in rows[1:]}=={source[x['name']] for x in study}
    else:
        assert rows[0]==d['fieldHead'] and all(row[3:]==['','',''] for row in rows[1:])
assert all(x['check'] in ('仓库','页面','索引') for x in data)
print('OK. Verified',len(data),'distinct URLs,',len(study),'study records and',len(d['fieldRows']),'field checks in Markdown, HTML and CSV.')
