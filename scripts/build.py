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
def link(n):return '['+n+']('+by[n]['url']+')'
def interfaces(t):return ' · '.join(modes[k] for k in t['mode'])
def output(path,text):
 p=R/path;p.parent.mkdir(exist_ok=True,parents=True)
 with p.open('w',encoding='utf-8',newline='\n') as f:f.write(text.strip()+'\n')
def listing(t):
 n=link(t['name']);op=interfaces(t)
 more=[]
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
  <a href="https://ethanzaiyu.github.io/zzy-bridge-oss-list/"><strong>打开在线图谱 ↗</strong></a> · <a href="#目录">全部资源</a> · <a href="ROUTES.md">实战路线</a> · <a href="METHOD.md">核验说明</a>
</p>

从一根拉索的频率识别，到一座城市的管网与桥梁韧性。**点击资源名直达上游**。每个项目写明能解决的问题、使用方式和核查线索。

[20 项优先试用](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=focus) · [按任务选工具](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=ways) · [数据基准](https://ethanzaiyu.github.io/zzy-bridge-oss-list/#view=datasets)

**[下载离线版 HTML](https://raw.githubusercontent.com/ethanzaiyu/zzy-bridge-oss-list/main/index.html)**　·　[浏览 CSV](data/tools.csv)　·　[结构化数据](data/catalog.json)

> [在线版](https://ethanzaiyu.github.io/zzy-bridge-oss-list/)支持搜索、收藏、筛选替代软件、导出 CSV 和复制 Codex / Claude Code 试用任务。需离线使用时，在 [HTML 文件页](index.html) 点击下载图标并用浏览器打开。

## 优先试用

| 研究任务 | 推荐起点 |
| --- | --- |
'''
 for title,names in [('实桥监测','pyOMA2,SciPy,ruptures,DuckDB'),('有限元与抗震','OpenSeesPy,opstool,Gmsh,PyVista'),('双目与巡检','OpenCV,OpenCorr,Open3D'),('压电与装置','SfePy,ngspice,build123d'),('生命线与火灾','WNTR,PySWMM,FDS,FDSReader'),('论文与专利','ZZY Paper Review,Patent Drafting Skills')]:
  head+='| '+title+' | '+' · '.join(link(n) for n in names.split(','))+' |\n'
 head+='''
[进入实战路线 →](ROUTES.md)　按准备材料、操作步骤和验收条件组合使用。工具顺序仅供选型，数据接口需单独验证。

## 目录

点击方向跳到对应列表。GitHub 页面可用浏览器查找项目名。交互版可搜索 MIDAS、Abaqus、COMSOL、ArcGIS、MATLAB、Origin 等软件名，按具体功能筛选替代方案。

'''
 for title,gs in data['sections']:
  head+='**'+title+'**　'+' · '.join(f'[{cg[g]["name"]} {count[g]}](#{g})' for g in gs.split())+'\n\n'
 head+=f'''> [!NOTE]
> 核对日期为 {day}。{ck["仓库"]} 个公开仓库经 GitHub 元数据核对，{ck["页面"]} 个页面返回了对应入口，另有 {ck["索引"]} 个原始记录按发布方索引核对，未逐页实开。开源工具、研究原型、数据及在线服务分列。公开访问不代表可自由再分发，代码、权重、数据及商业服务需分别看许可。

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
<ul><li>核对日期为 {day}，共 {N} 个不同的主链接。项目、文档、插件和数据记录可以分别成项。</li><li>核对 {ck["仓库"]} 个 GitHub 仓库的公开状态和规范地址，标记 {ret} 个归档仓库。{ck["页面"]} 个网页返回了对应入口。另有 {ck["索引"]} 个记录通过发布方索引查到，未确认页面实开或文件下载。</li><li>{tt} 项提供条款或许可原文入口，名称只是阅读线索。未见许可时不推定可以再分发。数据集、模型权重和商用组件需另核。</li><li>{pip} 项给出 Python 包名和安装示例。未对全部软件进行本地安装、兼容性测试或精度验证。</li></ul>
<h3>如何试用</h3>
<p>在独立环境使用不含敏感信息的已知小算例，记录系统、版本、硬件、输入、单位、日志和失败条件。对采集数据保留原始值，区分实测、受控试验、合成数据及仿真。工程结论须按适用规范独立复核。</p>
<h3>本地收藏</h3><p>目录本身不会外发查询和选项。浏览器可能限制本地文件的存储或剪贴板。可导出当前结果，或从收藏页导出个人清单。访问资源链接时会离开本页面。</p></article>'''
 nojs='<h2>按方向浏览</h2>'+''.join('<h3>'+h(g['name'])+'</h3><ul>'+''.join('<li><a href="'+h(t['url'])+'">'+h(t['name'])+'</a> · '+h(t['use'])+'</li>' for t in items if t['group']==g['id'])+'</ul>' for g in groups)
 top='个人研读版' if personal else 'OPEN RESEARCH'
 lead='从桥梁监测、压电俘能到城市生命线。按任务选择工具，收藏后可复制给 Codex 或 Claude Code 试用。' if personal else '从现场数据到论文和工程交付。按任务挑选工具，核对接口、证据与许可，再用算例验证。'
 subs=dict(COVER=svg('cover'),SMALL=svg('small'),DATE=day,TOP=top,YEAR=day[:4],LEAD=lead,GIT=url,PLAIN=nojs,POLICY=policy,DATA=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c'),N=N,G=G,F=F,R=T)
 s=re.sub(r'@@([A-Z]+)@@',lambda m:str(subs[m[1]]),s)
 assert '@@' not in s
 if personal:return s
 output('index.html',s)
if __name__=='__main__':
 renderMD();renderCSV();renderWeb()
 print('Built',N,'entries in',G,'groups and',T,'workflows.',dict(ck))
