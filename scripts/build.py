"""Build the directory, Markdown landing page and portable HTML using only Python 3.9+."""
from pathlib import Path
from urllib.parse import urlsplit
from html import escape as h
import csv,json,re,sys
from collections import Counter
R=Path(__file__).resolve().parents[1]
url='https://github.com/ethanzaiyu/zzy-bridge-oss-list'
data=json.loads((R/'data/catalog.json').read_text(encoding='utf-8'))
groups,items,routes,focus,modes=(data[k] for k in ['groups','items','routes','focus','modes'])
N,G,F,T=map(len,[items,groups,focus,routes])
day=data['asof']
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
 if t.get('guide'):more.append('[指南]('+t['guide']+')')
 if t.get('compare'):more.append('功能对照 '+t['compare'])
 name='**'+n+'**'
 des=t['use']+('。'+t['note'] if t.get('note') else '')
 return '| '+name+'<br>'+op+' | '+des+(' <br>'+ ' · '.join(more) if more else '')+' |'
def mdsection(a):
 return '\n'.join(['| 资源与入口 | 科研用途与核查线索 |','| --- | --- |']+[listing(t) for t in a])
def renderMD():
 head=f'''<picture>
  <source media="(max-width: 600px)" srcset="assets/small.svg">
  <img src="assets/cover.svg" width="100%" alt="Bridge Atlas · 桥梁科研工具图谱">
</picture>

<p align="center">
  <strong>{N} 个独立入口</strong>　·　{G} 个方向　·　{T} 条实战路线
</p>
<p align="center">
  <a href="https://ethanzaiyu.github.io/zzy-bridge-oss-list/"><strong>打开在线图谱 ↗</strong></a> · <a href="#目录">全部资源</a> · <a href="BRIDGES.md">桥梁档案</a> · <a href="ROUTES.md">实战路线</a> · <a href="METHOD.md">核验说明</a>
</p>

从一根拉索的频率识别，到一座城市的管网与桥梁韧性。**点击资源名直达上游**。每个项目写明能解决的问题、使用方式和核查线索。

**[并排比较桥梁数据 ↗]({weburl}#view=bridges)** · [20 项优先试用](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=focus) · [按任务选工具](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways) · [数据基准](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=datasets)

**[下载离线版 HTML](https://raw.githubusercontent.com/ethanzaiyu/zzy-bridge-oss-list/main/index.html)**　·　[浏览 CSV](data/tools.csv)　·　[结构化数据](data/catalog.json)

> [在线版](https://ethanzaiyu.github.io/zzy-bridge-oss-list/)支持搜索、收藏、筛选替代软件、导出 CSV 和复制 Codex / Claude Code 试用任务。需离线使用时，在 [HTML 文件页](index.html) 点击下载图标并用浏览器打开。

## 桥梁监测专题

[查看 {len(studies)} 份档案](BRIDGES.md) · [布点核查表](data/field-template.csv) · [按布点与采集筛选]({weburl}#view=all&group=placement)

| 现在要回答的问题 | 先看哪些数据 | 关键区别 |
| --- | --- | --- |
| 加速度计数量与安装位置怎样区分？ | [Galena Creek 和 6 米钢桁架]({weburl}#view=bridges&left=galena&right=q235) | 实桥系统设计和模型试验通道需分开核对 |
| 能否在不同试次识别损伤？ | [Hell Bridge 和 Route 345]({weburl}#view=bridges&left=hell&right=rt345) | 激振、车辆通过、静载需分别标注 |
| 异常源于环境还是结构变化？ | [Vänersborg 和 KW51]({weburl}#view=bridges&left=van&right=kw51) | 经核实的断裂和计划内加固需要不同标签 |
| 这些数据能验证瞬时触发吗？ | [openLAB 和 FLOOD-SHAB]({weburl}#view=bridges&left=openload&right=flood) | 时程与半小时特征的时间分辨率不同 |

## 优先试用

| 研究任务 | 推荐起点 |
| --- | --- |
'''
 for title,names in [('实桥监测','pyOMA2,SciPy,ruptures,DuckDB'),('测点与采集','PySensors,OptiSens,PyMeasure,h5py'),('有限元与抗震','OpenSeesPy,opstool,Gmsh,PyVista'),('双目与巡检','OpenCV,OpenCorr,Open3D'),('压电与装置','SfePy,ngspice,build123d'),('生命线与火灾','WNTR,PySWMM,FDS,FDSReader'),('论文与专利','ZZY Paper Review,Patent Drafting Skills')]:
  head+='| '+title+' | '+' · '.join(link(n) for n in names.split(','))+' |\n'
 head+='''
[进入实战路线 →](ROUTES.md)　按准备材料、操作步骤和验收条件组合使用。工具顺序仅供选型，数据接口需单独验证。

## 目录

点击方向跳到对应列表。GitHub 页面可用浏览器查找项目名。交互版可搜索 MIDAS、Abaqus、COMSOL、ArcGIS、MATLAB、Origin 等软件名，按具体功能筛选替代方案。

'''
 for title,gs in data['sections']:
  head+='**'+title+'**　'+' · '.join(f'[{cg[g]["name"]} {count[g]}](#{g})' for g in gs.split())+'\n\n'
 head+=f'''> [!NOTE]
> 核对日期为 {day}。{ck["仓库"]} 个公开仓库经 GitHub 元数据核对，{ck["页面"]} 个网页已核对入口。{pending}开源工具、研究原型、数据及在线服务分列。公开访问不代表可自由再分发，代码、权重、数据及商业服务需分别看许可。

'''
 for j,g in enumerate(groups,1):
  key=g['id']
  head+=f'<a name="{key}"></a>\n\n## {j:02}　{g["name"]}\n\n{g["desc"]}　·　{count[key]} 项　·　[回目录 ↑](#目录)\n\n'
  head+=mdsection([t for t in items if t['group']==key])+'\n\n'
 head+='---\n\n[回到目录](#目录) · [核验与维护](METHOD.md) · [实战路线](ROUTES.md)\n'
 output('README.md',head)
 s='# 从问题到验证\n\n[返回图谱](README.md) · [数据表](data/tools.csv) · [核验说明](METHOD.md)\n\n选择最贴近的任务，再点具体工具名。每条路线都需按本地数据格式、版本和安全要求校核。\n\n'
 s+=' · '.join(f'[{r["title"]}](#r{i})' for i,r in enumerate(routes,1))+'\n'
 for i,r in enumerate(routes,1):
  s+=f'\n<a name="r{i}"></a>\n\n## {i:02}　{r["title"]}\n\n'+' · '.join(link(n) for n in r['tools'])+'\n\n'
  for a,k in [('准备','inputs'),('步骤','method'),('验收','check')]:s+=f'- **{a}**　{r[k]}\n'
 output('ROUTES.md',s)
def renderStudies():
 s=['# 桥梁监测与试验档案','',
    f'[并排比较]({weburl}#view=bridges) · [返回图谱](README.md) · [全部档案 CSV](data/bridges.csv) · [布点核查表](data/field-template.csv)','',
    '按证据类型选数据。这里收录在役监测、受控试验、模型试件、现场检测、工程报告与历史案例，同一座桥可以有多个研究阶段。主记录和补充材料均可直接打开。','']
 s.extend('- '+note for note in data['studyNotes'])
 s.extend(['','## 按工况找数据','','| 档案 | 证据类型 | 适合回答的问题 |','| --- | --- | --- |'])
 for b in studies:
  s.append(f'| [{b["title"]}](#{b["id"]}) | {b["tag"]} | {b["task"]} |')
 s.extend(['','## 布点核查表','',
 '复制 [空白记录表](data/field-template.csv)，每份记录对应一个工况和一组通道。不同构件和测轴逐项增加通道行，关键参数标明资料页码或文件编号。先登记证据类型，缺项填“待核”，不在公开仓库填写现场信息。','',
 '参见 '+link('LTBP 现场研究规程')+'（2016 年版）。下列链接按官方馆藏 PDF 页序定位，阅读器忽略页码时可在文件内搜索章节编号。工程项目另核适用标准。','',
 *[f'- [{c["name"]} · PDF 第 {c["page"]} 页]({c["url"]})　`{c["code"]}`' for c in data['chapters']],'',
 '配套路线包括 [报警器选点与盲测](ROUTES.md#r17)、[多源采集与时间对齐](ROUTES.md#r18)、[多源检测与桥面脱层复核](ROUTES.md#r19) 和 [地震触发与事后研判](ROUTES.md#r20)。'])
 for i,b in enumerate(studies,1):
  n=b['name']
  links=[link(n)]+[f'[{title}]({src})' for title,src in b['refs']]
  s.extend(['',f'<a name="{b["id"]}"></a>','',f'## {i:02}　{b["title"]} · {b["tag"]}','',' · '.join(links),'',
            '| 维度 | 研究记录 |','| --- | --- |'])
  s.extend(f'| {label} | {b[k]} |' for k,label in fields.items())
  s.extend(['',f'[与另一份档案比较]({weburl}#view=bridges&left={b["id"]}) · [回目录 ↑](#按工况找数据)'])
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
  c.writerow(['名称','方向','类别','入口','研究用途','直达链接','功能对照','核查方式','许可线索','条款入口','安装包','发行页','说明','归档','日期'])
  for t in items:
   pp=t.get('pip','')
   row=[t['name'],cg[t['group']]['name'],t['kind'],interfaces(t),t['use'],t['url'],t.get('compare',''),t['check'],t['license'],t.get('terms',''),pp,t.get('package',t['url'] if pp else ''),t.get('note',''),'已归档' if t.get('archived') else '',day]
   c.writerow([("'"+x if x.startswith(('=','+','-','@')) else x) for x in row])
def renderWeb(personal=False):
 s=(R/'assets/template.html').read_text(encoding='utf-8')
 def svg(n):
  v=(R/('assets/'+n+'.svg')).read_text(encoding='utf-8')
  if n=='small':
   v=re.sub(r'(id="|url\\?\(#)([\w-]+)',r'\1sm-\2',v).replace('aria-labelledby="aTitle aDesc"','aria-labelledby="sm-aTitle sm-aDesc"')
  return v
 policy=f'''<article class="policy">
<h3>如何挑工具</h3>
<p>从项目名进入原仓库、开发者网站或数据记录。先看用途，再看所需接口。对照软件只表示所列任务有交集，迁移要检查求解精度、格式、单位与验收规范。</p>
<p>“Python”包括 Python 包和脚本接口。“命令行”包括求解器、文件驱动和批处理。使用图形界面的工具不一定支持无头运行。数据平台、SDK、示例和研究技能也有各自的授权限制。</p>
<h3>核对到了哪一步</h3>
<ul><li>核对日期为 {day}，共 {N} 个不同的主链接。项目、文档、插件和数据记录可以分别成项。</li><li>核对 {ck["仓库"]} 个 GitHub 仓库的公开状态和规范地址，标记 {ret} 个归档仓库。{ck["页面"]} 个网页返回了对应入口。{pending}链接核对不含大文件下载测试。</li><li>{tt} 项提供条款或许可原文入口，名称只是阅读线索。未见许可时不推定可以再分发。数据集、模型权重和商用组件需另核。</li><li>{pip} 项给出 Python 包名和安装示例。未对全部软件进行本地安装、兼容性测试或精度验证。</li></ul>
<h3>如何试用</h3>
<p>在独立环境使用不含敏感信息的已知小算例，记录系统、版本、硬件、输入、单位、日志和失败条件。对采集数据保留原始值，区分实测、受控试验、合成数据及仿真。工程结论须按适用规范独立复核。</p>
<h3>本地收藏</h3><p>目录本身不会外发查询和选项。浏览器可能限制本地文件的存储或剪贴板。可导出当前结果，或从收藏页导出个人清单。访问资源链接时会离开本页面。</p></article>'''
 nojs='<h2>按方向浏览</h2>'+''.join('<h3>'+h(g['name'])+'</h3><ul>'+''.join('<li><a href="'+h(t['url'])+'">'+h(t['name'])+'</a> · '+h(t['use'])+'</li>' for t in items if t['group']==g['id'])+'</ul>' for g in groups)
 nojs+=f'<h2>桥梁研究</h2><a href="{url}/blob/main/BRIDGES.md">查看桥梁监测与试验档案</a>'
 top='个人研读版' if personal else 'OPEN RESEARCH'
 lead='从桥梁监测、压电俘能到城市生命线。按任务选择工具，收藏后可复制给 Codex 或 Claude Code 试用。' if personal else '从现场监测到论文复算。按任务选工具，比较实桥与试验数据的工况、测点和使用边界。'
 subs=dict(COVER=svg('cover'),SMALL=svg('small'),DATE=day,TOP=top,YEAR=day[:4],LEAD=lead,GIT=url,PLAIN=nojs,POLICY=policy,DATA=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c'),N=N,G=G,F=F,R=T,B=len(studies))
 s=re.sub(r'@@([A-Z]+)@@',lambda m:str(subs[m[1]]),s)
 assert '@@' not in s
 if personal:return s
 output('index.html',s)
if __name__=='__main__':
 renderMD();renderStudies();renderCSV();renderWeb()
 print('Built',N,'entries in',G,'groups and',T,'workflows.',dict(ck))
