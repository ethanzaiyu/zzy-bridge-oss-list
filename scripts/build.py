"""Build the directory, Markdown landing page and portable HTML using Python 3.9+ and Node.js 18+."""
from pathlib import Path
from urllib.parse import urlsplit
from html import escape as h
import csv,json,re,sys,hashlib,subprocess
from collections import Counter
R=Path(__file__).resolve().parents[1]
url='https://github.com/ethanzaiyu/zzy-bridge-oss-list'
data=json.loads((R/'data/catalog.json').read_text(encoding='utf-8'))
groups,items,routes,focus,modes=(data[k] for k in ['groups','items','routes','focus','modes'])
N,G,F,T=map(len,[items,groups,focus,routes])
day=data['asof']
news=sorted([t for t in items if t.get('radar')],key=lambda t:t['radar']['date'],reverse=True)
updated=news[0]['radar']['date'] if news else day
def detail(t,k):
 return t.get('radar',{}).get(k,'')
by={t['name']:t for t in items}
cg={g['id']:g for g in groups}
count=Counter(t['group'] for t in items)
ck=Counter(t['check'] for t in items)
tt=sum(bool(t.get('terms')) for t in items)
pip=sum(bool(t.get('pip')) for t in items)
ret=sum(bool(t.get('archived')) for t in items)
assert N==len(by)==len(set(t['url'].lower() for t in items))
assert len(cg)==G and set(cg)==set(count)
assert sorted(cg)==sorted(' '.join(k[1] for k in data['sections']).split())
assert set(focus)<=set(by) and len(set(focus))==F
for t in items:
 assert t['use'] and t['mode'] and set(t['mode'])<=set(modes)
 for key in ('url','guide','package','terms'):
  if key not in t:continue
  u=t[key];parsed=urlsplit(u)
  assert parsed.scheme=='https' and parsed.hostname and '/search?' not in u and not re.search(r'[\s<>\x22]',u),u
 if t.get('pip'):assert re.fullmatch('[A-Za-z0-9._-]+',t['pip'])
for r in routes:assert r['tools'] and set(r['tools'])<=set(by) and r['group'] in cg
studies=data['studies']
fields=data['studyFields']
studied={b['name']:b['id'] for b in studies}
assert len(studies)==len(studied)==len({b['id'] for b in studies})
for b in studies:
 assert b['name'] in by and by[b['name']]['kind'] in ('数据与算例','在线资源')
 assert re.fullmatch(r'[a-z][a-z0-9-]*',b['id'])
 assert all(b[k].strip() for k in fields)
 for title,src in b['refs']:
  assert title and src.startswith('https://') and urlsplit(src).hostname
n_index=ck['索引']
pending=f'另有 {n_index} 个入口仅核对发布方索引，尚未逐页打开。' if n_index else ''
weburl='https://ethanzaiyu.github.io/zzy-bridge-oss-list/'
def link(n):return '['+n+']('+by[n]['url']+')'
def interfaces(t):return ' · '.join(modes[k] for k in t['mode'])
def output(path,text):
 p=R/path;p.parent.mkdir(exist_ok=True,parents=True)
 with p.open('w',encoding='utf-8',newline='\n') as f:f.write(text.strip()+'\n')
def listing(t):
 n=link(t['name']);op=interfaces(t)
 more=[]
 if t['name']=='LTBP 现场研究规程':
  more.extend(f'[{c["name"]} P{c["page"]}]({c["url"]})' for c in data['chapters'])
 if t['name'] in studied:more.append('[研究档案](BRIDGES.md#'+studied[t['name']]+')')
 if t.get('archived'):more.append('**已归档**')
 if t['check']=='索引':more.append('索引核对')
 if t.get('special'):more.append('条款另核')
 if t.get('terms'):more.append('[许可]('+t['terms']+')')
 if t.get('pip'):more.append('[PyPI]('+t.get('package',t['url'])+')')
 if t.get('radar'):
  more.extend([detail(t,'date')+' '+detail(t,'change'),'['+detail(t,'version')+']('+detail(t,'source')+')'])
 if t.get('guide'):more.append('[指南]('+t['guide']+')')
 if t.get('compare'):more.append('功能对照 '+t['compare'])
 name='**'+n+'**'
 des=t['use']+('。'+t['note'] if t.get('note') else '')
 return '| '+name+'<br>'+op+' | '+des+(' <br>'+ ' · '.join(more) if more else '')+' |'
def mdsection(a):
 return '\n'.join(['| 资源与入口 | 科研用途与核查线索 |','| --- | --- |']+[listing(t) for t in a])
def renderMD():
 head=f'''<a href="{weburl}">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/small.svg">
    <img src="assets/cover.svg" width="100%" alt="Bridge Atlas · 桥梁科研工具图谱">
  </picture>
</a>

<p align="center">
  <a href="{weburl}"><strong>打开在线图谱 ↗</strong></a>　·　<a href="{weburl}#view=all">搜索 {N} 项资源</a>　·　<a href="ROUTES.md">实战路线 {T}</a>　·　<a href="BRIDGES.md">桥梁档案 {len(studies)}</a>
</p>

[最近更新 ↗]({weburl}#view=updates)　·　[收录记录](UPDATES.md)　·　{updated}

<sub>{'交互图谱正在等待所有者设置访问密码。' if json.loads((R/'assets/lock.json').read_text(encoding='utf-8'))==dict(state='pending') else '交互图谱需要访问密码。'}下方分类清单、代码和数据均可公开查阅。</sub>

## 常用入口

| 研究任务 | 工具清单 | 快速开始 |
| --- | --- | --- |
| 结构健康监测 | [模态识别](topics/shm.md) · [布点采集](topics/placement.md) | [比较实桥与模型]({weburl}#view=bridges&left=galena&right=q235) |
| 桥梁分析 | [有限元](topics/fem.md) · [车桥耦合](topics/bridge.md) | [抗震与韧性]({weburl}#view=ways&route=6) |
| 现场检测 | [双目测量](topics/vision.md) · [无损检测](topics/inspect.md) | [桥面脱层]({weburl}#view=ways&route=19) |
| 智能传感 | [压电俘能](topics/energy.md) · [物联网](topics/iot.md) | [自供电节点]({weburl}#view=ways&route=5) |
| 学术成果 | [论文与专利](topics/papers.md) · [绘图](topics/write.md) | [论文预审]({weburl}#view=ways&route=14) |

## 目录

展开主题，点击方向查看独立清单。也可以[按软件名搜索替代方案]({weburl}#view=all&flag=compare)。

'''
 for i,(title,gs) in enumerate(data['sections'],1):
  keys=gs.split()
  head+=''.join(f'<a name="{k}"></a>' for k in keys)+'\n'
  head+=f'<details>\n<summary><strong>0{i}　{title}</strong>　·　{len(keys)} 个方向　·　{sum(count[g] for g in keys)} 项</summary>\n\n'
  for k in keys:
   head+=f'- [{cg[k]["name"]}](topics/{k}.md)　{count[k]}\n'
  head+='\n</details>\n\n'
 head+=f'''---

[优先试用 {F} 项]({weburl}#view=focus) · [数据集]({weburl}#view=datasets) · [布点表](data/field-template.csv) · [离线版](index.html) · [CSV](data/tools.csv) · [核验与维护](METHOD.md)

<sub>初始核对 {day} · {ck["仓库"]} 个公开仓库与 {ck["页面"]} 个网页入口。{pending}数据及模型另核许可。交互版启用后可下载 HTML 离线解锁。</sub>'''
 output('README.md',head)
 log=f'# 最近更新\n\n[首页](README.md) · [按日期浏览全部更新]({weburl}#view=updates) · [收录标准](METHOD.md)\n\n列出最近 20 个有实质变化的条目，每项显示最后一次变动。日期为目录核对日期。历史版本见 Git 提交记录。\n'
 if not news:log+='\n下一批核实后会显示在这里。\n'
 current=''
 for t in news[:20]:
  meta=t['radar']
  if meta['date']!=current:
   current=meta['date']
   log+='\n## '+current+'\n\n'
  tags=' · '.join([meta['change'],link(t['name']),'['+meta['version']+']('+meta['source']+')','[许可]('+t['terms']+')','[同类资源](topics/'+t['group']+'.md)'])
  log+='- '+tags+'  \n  '+meta['why']+('（已核对发布索引）' if t['check']=='索引' else '')+'\n'
 output('UPDATES.md',log)
 for i,g in enumerate(groups):
  key=g['id']
  nav=f'[返回图谱](../README.md#目录)　·　[在线筛选]({weburl}#view=all&group={key})'
  tools=[t for t in items if t['group']==key]
  table=mdsection(tools).replace('](BRIDGES.md#','](../BRIDGES.md#')
  t=f'{nav}\n\n# {g["name"]}\n\n{g["desc"]}　·　{count[key]} 项\n\n{table}\n\n'
  prev,nxt=groups[i-1],groups[(i+1)%G]
  t+=f'---\n\n[← {prev["name"]}]({prev["id"]}.md)　·　[回目录](../README.md#目录)　·　[{nxt["name"]} →]({nxt["id"]}.md)'
  output('topics/'+key+'.md',t)
 s=f'# 研究路线\n\n[首页](README.md) · [按任务搜索]({weburl}#view=ways) · [全部工具](data/tools.csv)\n\n展开一个任务即可查看输入、步骤和验收条件。\n'
 for i,r in enumerate(routes,1):
  s+=f'\n<a name="r{i}"></a>\n<details>\n<summary><strong>{i:02}　{r["title"]}</strong></summary>\n\n'+' · '.join(link(n) for n in r['tools'])+'\n\n'
  for a,k in [('准备','inputs'),('步骤','method'),('验收','check')]:s+=f'- **{a}**　{r[k]}\n'
  s+=f'\n[在图谱打开此路线 ↗]({weburl}#view=ways&route={i}) · [回到顶部](#研究路线)\n\n</details>\n'
 output('ROUTES.md',s)
def renderStudies():
 s=['# 桥梁监测与试验档案','',
    f'[并排比较]({weburl}#view=bridges) · [返回图谱](README.md) · [全部档案 CSV](data/bridges.csv) · [布点核查表](data/field-template.csv)','',
    '按证据类型选数据。这里收录在役监测、受控试验、模型试件、现场检测、工程报告与历史案例，同一座桥可以有多个研究阶段。主记录和补充材料均可直接打开。','']
 s.extend(['','<details>','<summary>数据使用边界与布点核查表</summary>',''])
 s.extend('- '+note for note in data['studyNotes'])
 s.extend(['','## 布点核查表','',
 '复制 [空白记录表](data/field-template.csv)，每份记录对应一个工况和一组通道。不同构件和测轴逐项增加通道行，关键参数标明资料页码或文件编号。先登记证据类型，缺项填“待核”，不在公开仓库填写现场信息。','',
 '参见 '+link('LTBP 现场研究规程')+'（2016 年版）。下列链接按官方馆藏 PDF 页序定位，阅读器忽略页码时可在文件内搜索章节编号。工程项目另核适用标准。','',
 *[f'- [{c["name"]} · PDF 第 {c["page"]} 页]({c["url"]})　`{c["code"]}`' for c in data['chapters']],'',
 '配套路线包括 [报警器选点与盲测](ROUTES.md#r17)、[多源采集与时间对齐](ROUTES.md#r18)、[多源检测与桥面脱层复核](ROUTES.md#r19) 和 [地震触发与事后研判](ROUTES.md#r20)。'])
 s.extend(['','</details>','','## 按工况找数据'])
 for i,b in enumerate(studies,1):
  n=b['name']
  links=[link(n)]+[f'[{title}]({src})' for title,src in b['refs']]
  s.extend(['',f'<a name="{b["id"]}"></a>','','<details>',f'<summary><strong>{i:02}　{b["title"]}</strong>　·　{b["tag"]}</summary>','',' · '.join(links),'',
            '| 维度 | 研究记录 |','| --- | --- |'])
  s.extend(f'| {label} | {b[k]} |' for k,label in fields.items())
  s.extend(['',f'[与另一份档案比较]({weburl}#view=bridges&left={b["id"]}) · [回目录 ↑](#按工况找数据)','','</details>'])
 output('BRIDGES.md','\n'.join(s))
 with (R/'data/bridges.csv').open('w',encoding='utf-8-sig',newline='') as f:
  c=csv.writer(f,lineterminator='\n')
  c.writerow(['档案','证据类型',*fields.values(),'主记录','补充来源','核对日期'])
  for b in studies:c.writerow([b['title'],b['tag'],*[b[k] for k in fields],by[b['name']]['url'],' | '.join(u for _,u in b['refs']),day])
 with (R/'data/field-template.csv').open('w',encoding='utf-8-sig',newline='') as f:
  c=csv.writer(f,lineterminator='\n')
  c.writerow(data['fieldHead'])
  c.writerows([*row,'','',''] for row in data['fieldRows'])
def renderCSV():
 with (R/'data/tools.csv').open('w',encoding='utf-8-sig',newline='') as f:
  c=csv.writer(f,lineterminator='\n')
  c.writerow(['名称','方向','类别','入口','研究用途','直达链接','功能对照','核查方式','许可线索','条款入口','安装包','发行页','说明','归档','核对日期','变动','版本或记录号','收录理由','证据'])
  for t in items:
   pp=t.get('pip','')
   row=[t['name'],cg[t['group']]['name'],t['kind'],interfaces(t),t['use'],t['url'],t.get('compare',''),t['check'],t['license'],t.get('terms',''),pp,t.get('package',t['url'] if pp else ''),t.get('note',''),'已归档' if t.get('archived') else '',detail(t,'date') or day,detail(t,'change'),detail(t,'version'),detail(t,'why'),detail(t,'source')]
   c.writerow([("'"+x if x.startswith(('=','+','-','@')) else x) for x in row])
def renderWeb(personal=False):
 s=(R/'assets/template.html').read_text(encoding='utf-8')
 def svg(n):
  v=(R/('assets/'+n+'.svg')).read_text(encoding='utf-8')
  v=v.split('<!-- letterpress -->')[0]+'</g></svg>'
  if n=='small':
   v=re.sub(r'(id="|url\\?\(#)([\w-]+)',r'\1sm-\2',v).replace('aria-labelledby="aTitle aDesc"','aria-labelledby="sm-aTitle sm-aDesc"')
  return v
 policy=f'''<article class="policy">
<h3>如何挑工具</h3>
<p>从项目名进入原仓库、开发者网站或数据记录。先看用途，再看所需接口。对照软件只表示所列任务有交集，迁移要检查求解精度、格式、单位与验收规范。</p>
<p>“Python”包括 Python 包和脚本接口。“命令行”包括求解器、文件驱动和批处理。使用图形界面的工具不一定支持无头运行。数据平台、SDK、示例和研究技能也有各自的授权限制。</p>
<h3>核对到了哪一步</h3>
<ul><li>首批核对日期为 {day}，最近增量更新为 {updated}。各项核对日期见详情，共 {N} 个不同的主链接。项目、文档、插件和数据记录可以分别成项。</li><li>核对 {ck["仓库"]} 个 GitHub 仓库的公开状态和规范地址，标记 {ret} 个归档仓库。{ck["页面"]} 个网页返回了对应入口。{pending}链接核对不含大文件下载测试。</li><li>{tt} 项提供条款或许可原文入口，名称只是阅读线索。未见许可时不推定可以再分发。数据集、模型权重和商用组件需另核。</li><li>{pip} 项给出 Python 包名和安装示例。未对全部软件进行本地安装、兼容性测试或精度验证。</li></ul>
<h3>如何试用</h3>
<p>在独立环境使用不含敏感信息的已知小算例，记录系统、版本、硬件、输入、单位、日志和失败条件。对采集数据保留原始值，区分实测、受控试验、合成数据及仿真。工程结论须按适用规范独立复核。</p>
<h3>本地收藏</h3><p>目录把收藏、显示偏好和最近打开的项目名保存在当前浏览器，最近记录可以在首页清除。搜索词不写入分享链接。浏览器可能限制本地文件的存储或剪贴板。可导出当前结果，或从收藏页导出个人清单。访问资源链接时会离开本页面。</p></article>'''
 nojs='<h1>桥梁科研工具图谱</h1><p>展开研究方向即可访问各项目。完整搜索、对照和收藏功能需要浏览器启用 JavaScript。</p>'+''.join('<details><summary>'+h(g['name'])+' · '+str(count[g['id']])+'</summary><ul>'+''.join('<li><a href="'+h(t['url'])+'">'+h(t['name'])+'</a> · '+h(t['use'])+'</li>' for t in items if t['group']==g['id'])+'</ul></details>' for g in groups)
 nojs+=f'<p><a href="{url}/blob/main/BRIDGES.md">桥梁档案</a> · <a href="{url}/blob/main/ROUTES.md">实战路线</a></p>'
 top='个人研读版' if personal else 'OPEN RESEARCH'
 subs=dict(THEME=(R/'assets/theme.css').read_text(encoding='utf-8'),APP=(R/'assets/app.js').read_text(encoding='utf-8'),COVER=svg('cover'),SMALL=svg('small'),DATE=updated,TOP=top,YEAR=day[:4],GIT=url,PLAIN=nojs,POLICY=policy,DATA=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c'),N=N,G=G,F=F,R=T,B=len(studies))
 s=re.sub(r'@@([A-Z]+)@@',lambda m:str(subs[m[1]]),s)
 assert '@@' not in s
 if personal:return s
 # No passphrase or unwrapped private key is required at build time.
 # Assemble in memory. Never put a plaintext HTML application in a published path.
 plain=(s.strip()+'\n').encode('utf-8')
 sealed=subprocess.run(['node',str(R/'scripts/lock.cjs'),'seal'],input=plain,capture_output=True,check=True).stdout
 if not (b'id="sealed"' in sealed or b'id="awaiting"' in sealed) or b'id="dataset"' in sealed:
  raise RuntimeError('Invalid locked output')
 output('index.html',sealed.decode('utf-8'))
 # A cached iframe can otherwise show a different version from the deployed page.
 rev=hashlib.sha256((R/'index.html').read_bytes()).hexdigest()[:12]
 output('scripts/layout.html','''<!doctype html>
<html lang="zh-CN">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Bridge Atlas · 窄屏预览</title>
<style>
body{margin:0;padding:12px;font:14px/1.5 system-ui;background:#e5eaf4;color:#13294e}main{display:flex;gap:18px;overflow:auto;padding:8px 1px}iframe{border:0;border-radius:14px;box-shadow:0 0 0 1px #c6d3eb;display:block;margin-top:5px}a{color:#204aae}section{flex:none}
</style>
<a href="../index.html?rev=__REV__">返回图谱</a>　·　窄屏预览　<small>__REV__</small>
<main>
<section>390 × 844　首页<iframe title="手机首页" src="../index.html?rev=__REV__" width="390" height="844"></iframe></section>
<section>375 × 812　资源库<iframe title="手机资源库" src="../index.html?rev=__REV__#view=all" width="375" height="812"></iframe></section>
<section>320 × 650　桥梁档案<iframe title="小屏对比" src="../index.html?rev=__REV__#view=bridges" width="320" height="650"></iframe></section>
<section>768 × 960　平板<iframe title="平板首页" src="../index.html?rev=__REV__" width="768" height="960"></iframe></section>
<section>320 × 650　资源库<iframe title="小屏资源库" src="../index.html?rev=__REV__#view=all" width="320" height="650"></iframe></section>
</main></html>
'''.replace('__REV__',rev))
if __name__=='__main__':
 renderMD();renderStudies();renderCSV();renderWeb()
 print('Built',N,'entries in',G,'groups and',T,'workflows.',dict(ck))
