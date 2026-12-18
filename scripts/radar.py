"""Process a small public update batch. Python 3.9+, no network or external code."""
import argparse
from copy import deepcopy
from datetime import date
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unicodedata
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ('README.md', 'UPDATES.md', 'data/catalog.json', 'data/tools.csv',
          'index.html', 'scripts/layout.html')
REQUIRED = {'group','kind','mode','use','license','terms','check'}
EXTRA = {'guide','note','alias','special','compare'}
LINKS = {'terms','guide'}
TYPES = {'软件与库','示例与原型','数据与算例','技能与连接器','在线资源'}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    d = dict(pairs)
    require(len(d) == len(pairs), 'JSON 有重复字段')
    return d


def read(path):
    return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique)


def text(value, limit=220):
    require(isinstance(value, str) and 0 < len(value) <= limit and value.strip() == value,
            '文本为空、过长或带首尾空格')
    require(not any(unicodedata.category(c)[0]=='C' for c in value), '含不可见控制字符')
    require(not re.search(r'[<>\[\]|\\\x60]|^[=+@-]|://|@|@@|(?:gh[pousr]_|github_pat_|sk-[A-Za-z0-9]{12})',value),
            '只接受可公开的纯文本。链接放入专用字段')
    return value


def url(value):
    require(isinstance(value,str) and 0 < len(value) <= 400, '链接格式错误')
    require(re.fullmatch(r"https://[A-Za-z0-9.-]+(?:/[A-Za-z0-9_~./%:+-]*)?(?:#[A-Za-z0-9_./-]+)?",value),
            '只接受不带查询串、口令或特殊标记的 HTTPS 直链')
    p = urlsplit(value)
    host = p.hostname
    require(host and re.fullmatch(r'[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z]{2,}',host)
            and host.rsplit('.',1)[-1] not in {'internal','local','localhost','invalid','test','example'}
            and host not in {'bit.ly','t.co','tinyurl.com','goo.gl','localhost'}, '请使用公开的上游站点')
    require(not re.search(r'[\x00-\x20\\<>"\[\]|]|\.\.(?:/|$)', unquote(value)), '链接含不安全分隔符')
    return value


def normalized(value):
    return re.sub(r'[\W_]+','',unicodedata.normalize('NFKC',value).casefold())


def identity(value):
    p=urlsplit(value)
    host=(p.hostname or '').lower().removeprefix('www.')
    path=unquote(p.path).rstrip('/').casefold()
    if host=='github.com':
        path=re.sub(r'\.git$|/tree/(main|master)$','',path)
        if path.endswith('/skill.md'):
            path=re.sub(r'/(tree|blob)/[^/]+/', '/', path)
    if host=='pypi.org' and path.startswith('/project/'):
        return 'pypi:'+normalized(path.split('/')[2])
    if host=='zenodo.org' and re.fullmatch(r'/records?/\d+',path):
        return 'doi.org/10.5281/zenodo.'+path.split('/')[-1]
    return host+path


def merge(catalog, batch):
    require(isinstance(batch,dict) and set(batch)=={'date','items'},'批次只能包含 date 与 items')
    day = batch['date']
    require(isinstance(day,str) and date.fromisoformat(day).isoformat()==day,'日期格式须为 YYYY-MM-DD')
    require(isinstance(batch['items'],list) and 0 < len(batch['items']) <= 25,'批次应包含 1 到 25 项')
    out=deepcopy(catalog)
    groups={g['id'] for g in out['groups']}
    items=out['items']
    by_name={normalized(i['name']):i for i in items}
    by_url={identity(i['url']):i for i in items}
    last=max([out['asof']]+[i['radar']['date'] for i in items if i.get('radar')])
    seen=set()
    for row in batch['items']:
        require(isinstance(row,dict) and set(row)=={'op','name','url','version','source','why','fields'},
                '条目字段缺失或有未许可的字段')
        op=row['op']
        require(op in ('add','update'),'只允许新增或更新')
        name=text(row['name'],80)
        main=url(row['url'])
        source=url(row['source'])
        reason=text(row['why'],140)
        version=text(row['version'],80)
        require(len(reason)>=8 and not re.fullmatch(r'latest|unknown|暂无|未知|待核|最新',version,re.I),
                '需要实际版本、提交或记录号及具体更新理由')
        key=normalized(name)
        ref=identity(main)
        require(key and key not in seen and ref not in seen,'同一批次重复')
        seen.update((key,ref))
        fields=row['fields']
        require(isinstance(fields,dict) and set(fields)<=REQUIRED|EXTRA,'增量字段超出白名单')
        for k,v in fields.items():
            if k in LINKS:
                url(v)
            elif k=='special':
                require(v is True, '只能增加许可提醒')
            else:
                text(v)
        a,b=by_name.get(key),by_url.get(ref)
        if a is None and b is None:
            require(op=='add' and REQUIRED<=set(fields),'新增条目需提交完整来源及许可信息')
            target={'name':name,'url':main}
            items.append(target)
            by_name[key]=by_url[ref]=target
        else:
            require(a is b and a is not None and a['name']==name and a['url']==main,
                    '名称、别名或链接冲突，请按原条目更新')
            old=a.get('radar',{})
            same=all(a.get(k)==v for k,v in fields.items())
            if same and old.get('version')==version and old.get('source')==source:
                continue
            require(op=='update' and not a.get('archived'), '不能重复添加或自动恢复归档条目')
            require(not ({'group','kind','mode','check'} & set(fields)), '自动更新不能改动分类、接口或核查方式')
            require(not (old.get('version')==version and same),'同一版本没有实质变化')
            target=a
        require(day>=last,'不覆盖更新的批次')
        target.update(fields)
        require(target['group'] in groups and target['kind'] in TYPES,'未知分类')
        require(set(target['mode'])<=set(out['modes']) and target['mode'],'未知接口')
        require(target['check'] in ('仓库','页面','索引'),'核查方式错误')
        require(target.get('terms') and not re.search('不明|待核|未知|未核实',target['license']),'需要许可和条款入口')
        if target['check']=='仓库':
            require(re.fullmatch(r'https://github.com/[\w.-]+/[\w.-]+',main), '仓库应直达 GitHub 项目根目录')
        if 'K' in target['mode']:
            require(target.get('note') and any(k in target['note'] for k in ('网络','权限','本地','外部','联网','离线')),
                    '技能或连接器需要运行边界说明')
        target['radar']={'date':day,'change':'新增' if op=='add' else '更新',
                         'version':version,'why':reason,'source':source}
    return out


def run(root, batch, apply):
    baseline=read(root/'data/catalog.json')
    result=merge(baseline,batch)
    if result==baseline:
        print('No change. No files written.')
        return
    require(result==merge(result,batch),'重复处理结果不稳定')
    require(all(x.get('radar') is None or x['radar']['date']>=result['asof'] for x in result['items']),
            '核对时间异常')
    with TemporaryDirectory() as tmp:
        folder=Path(tmp)/'atlas'
        shutil.copytree(root,folder,ignore=shutil.ignore_patterns('.git','.github','__pycache__','node_modules'))
        (folder/'data/catalog.json').write_text(json.dumps(result,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
        for script in ('test-radar.py','build.py','check.py'):
            subprocess.run([sys.executable,'-B','scripts/'+script],cwd=folder,check=True)
        subprocess.run(['node','scripts/test-ui.cjs'],cwd=folder,check=True)
        changes=[]
        for file in folder.rglob('*'):
            if not file.is_file():
                continue
            path=file.relative_to(folder)
            dest=root/path
            if dest.is_file() and dest.read_bytes()==file.read_bytes():
                continue
            require(path.as_posix() in PUBLIC or re.fullmatch(r'topics/[a-z0-9-]+\.md',path.as_posix()),
                    '生成文件超出白名单')
            changes.append(path)
        print('Apply' if apply else 'Preview',*[p.as_posix() for p in sorted(changes)])
        if apply:
            for path in changes:
                shutil.copyfile(folder/path,root/path)


if __name__=='__main__':
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('--apply',action='store_true',help='Write only after staging and tests pass.')
    args.add_argument('--input',type=Path,default=ROOT/'data/radar.json')
    options=args.parse_args()
    require(options.input.stat().st_size<=65536,'只接受小批量公开元数据')
    run(ROOT,read(options.input),options.apply)
