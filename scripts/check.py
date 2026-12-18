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
print('OK. Validated',len(data),'distinct main URLs in Markdown, CSV and HTML, including non-JavaScript navigation.')
