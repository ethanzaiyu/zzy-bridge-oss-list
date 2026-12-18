"""Validate local cross-references and generated outputs without network requests."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import csv, json, hashlib, re, base64, subprocess, sys, xml.etree.ElementTree as ET
sys.dont_write_bytecode=True
from build import renderWeb
R=Path(__file__).resolve().parents[1]
def read(p):
    return (R/p).read_text(encoding="utf-8")
d=json.loads(read('data/catalog.json'))
data=d["items"]
urls={x["url"] for x in data}
assert len(urls)==len(data)==len({x["name"].casefold() for x in data})
assert len({x["id"] for x in d["groups"]})==len(d["groups"])
home=read("README.md")
topics={g['id']:read("topics/"+g['id']+".md") for g in d['groups']}
md="\n".join(topics.values())
assert len(home.encode()) < 10000 and home.count('<details>')==len(d['sections'])
for key,body in topics.items():
    assert '(topics/'+key+'.md)' in home
    assert '<a name="'+key+'">' in home
    assert body.count('| **[')==sum(t['group']==key for t in data),key
assert {t['url'] for t in data}==set(re.findall(r'\| \*\*\[[^\]]+\]\((https://[^)]+)\)\*\*',md))
def anchors(body):
    names=set(re.findall('<a name="([^"]+)"',body))
    names.update(h.strip().lower().replace(' ','-') for h in re.findall(r'^#+ (.+)$',body,flags=re.M))
    return names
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
# Regenerate the pre-encryption application in memory for link and data checks.
locked=read('index.html')
web=renderWeb(personal=True).strip()+'\n'
assert 'id="app"' not in locked and 'id="dataset"' not in locked and 'data/catalog.json' not in locked
assert not any(t['url'] in locked for t in data)
profile=json.loads(read('assets/lock.json'))
owner=read('setup.html')
assert owner.count('type="password"')==2 and "connect-src 'none'" in owner and "form-action 'none'" in owner
assert 'assets/setup.js' in owner and 'atlas-access.json' in owner
if profile=={'state':'pending'}:
    assert 'id="awaiting"' in locked and './setup.html' in locked
    assert '<script' not in locked and '@@' not in locked
else:
    assert '<script id="sealed" type="application/json">' in locked
    assert '<input id="pass" type="password"' in locked
    packet=json.loads(locked.split('id="sealed" type="application/json">')[1].split('</script>')[0])
    assert set(profile)=={'public','lock'} and packet['v']==1 and packet['lock']==profile['lock']
    assert len(base64.b64decode(packet['box']['data']))==len(web.encode('utf-8'))+16
    assert len(base64.b64decode(packet['box']['iv']))==12
    assert len(base64.b64decode(packet['box']['key']))==384
    assert locked.split('<script>')[1].split('</script>')[0]==read('assets/lock-client.js')
    for full in [web,locked]:
        js=full.split('<script>')[1].split('</script>')[0]
        token='sha256-'+base64.b64encode(hashlib.sha256(js.encode()).digest()).decode()
        assert token in locked
subprocess.run(['node',str(R/'scripts/lock.cjs'),'test'],check=True)
revision=hashlib.sha256((R/"index.html").read_bytes()).hexdigest()[:12]
fixture=read('scripts/layout.html')
assert fixture.count("?rev="+revision)==fixture.count('<iframe ')+1
doc=Scan()
doc.feed(web)
assert urls<=doc.urls
assert '@@' not in web
assert json.loads(web.split('id="dataset" type="application/json">')[1].split('</script>')[0])==d
assert set(re.findall(r'url\(#([^)]+)\)',web))<=doc.ids
for t in data:
    assert ']('+t['url']+')' in topics[t['group']],t['name']
    assert not any(ord(k)<32 for k in t['url'])
    for field in ('guide','package','terms','url'):
        if field not in t:continue
        u=urlsplit(t[field])
        assert not u.username and u.scheme=='https' and u.netloc and not u.query,t
for path in R.rglob("*.md"):
    s=path.read_text(encoding='utf-8')
    assert s.count('<details>')==s.count('</details>'),path
    for a in re.findall(r'\]\(([^)]+)\)',s)+re.findall(r'(?:src|href|srcset)="([^"]+)"',s):
        if a.startswith('https://'):continue
        dest,_,fragment=a.partition('#')
        p=(path.parent/dest).resolve() if dest else path
        assert p.is_file() and R in p.parents,(a,path)
        if fragment:assert fragment in anchors(p.read_text(encoding='utf-8')),(a,path)
for path in (R/'assets').glob('*.svg'):
    ET.parse(path)
    assert not re.search(r'<script|<foreignObject|href=|onload=',path.read_text(encoding="utf-8"),re.I)
with (R/"data/tools.csv").open(encoding="utf-8-sig",newline="") as f:
    values=list(csv.reader(f))
    assert len(values)==len(data)+1 and {v[5] for v in values[1:]}==urls
    assert {len(v) for v in values}=={len(values[0])}
    assert all(not re.match('^[+=@-]',c) for v in values for c in v)
news=sorted([x for x in data if x.get('radar')],key=lambda t:t['radar']['date'],reverse=True)
assert '#view=updates' in home and 'data-feed="updates"' in web
log=read('UPDATES.md')
for x in news[:20]:
    meta=x['radar']
    assert all(v in log for v in [x['url'],meta['date'],meta['version'],meta['why'],meta['source']])
for t,row in zip(data,values[1:]):
    assert row[5]==t['url']
    assert row[14]==t.get('radar',{}).get('date',d['asof'])
    if 'radar' in t:
        assert t['radar']['source']==row[-1] and t['radar']['source'] in topics[t['group']]
study=d['studies']
refs=read('BRIDGES.md')
all_ids={x['id'] for x in study}
source={x['name']:x['url'] for x in data}
assert len(all_ids)==len(study)>=2
assert 'id="comparison"' in web and 'id="pager"' in web
assert doc.urls.issuperset(urls)
assert read('assets/app.js') in web and read('assets/theme.css') in web
assert read('ROUTES.md').count('<details>')==len(d['routes'])
assert refs.count('<details>')==len(study)+1
assert 'plans' not in d
for x in study:
    assert '<a name="'+x['id']+'"></a>' in refs
    assert '(../BRIDGES.md#'+x['id']+')' in md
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
