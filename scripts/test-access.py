"""Offline UI smoke test with a temporary catalogue copy and a fresh disposable key."""
import json,os,secrets,shutil,subprocess as sp,tempfile,threading
from pathlib import Path
from urllib.parse import urlsplit,parse_qs
from playwright.sync_api import sync_playwright
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a): pass

source=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix="atlas-browser-") as new:
    total=len(json.loads((source/'data/catalog.json').read_text())['items'])
    folder=Path(new)/'site'
    shutil.copytree(source,folder,ignore=shutil.ignore_patterns('.git','.github','__pycache__','node_modules','atlas-access.json'))
    os.chdir(folder)
    def build():
        sp.run(['python3','-B','scripts/build.py'],check=True)
    Path('assets/lock.json').write_text('{"state":"pending"}')
    build()
    host=ThreadingHTTPServer(('127.0.0.1',0),Quiet)
    threading.Thread(target=host.serve_forever,daemon=True).start()
    base='http://127.0.0.1:'+str(host.server_port)+'/'
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium'),headless=True,args=['--disable-dev-shm-usage'])
        tab=browser.new_page(viewport={'width':390,'height':844})
        tab.set_default_timeout(15000)
        tab.route('**/*',lambda route: route.continue_() if route.request.url.startswith(base) or route.request.url.startswith('blob:') else route.abort())
        errors=[]
        tab.on('pageerror',lambda e:errors.append(str(e)[:200]))
        tab.on('console',lambda e:errors.append(e.text[:180]) if e.type=='error' and '404' not in e.text else None)
        req=[]
        tab.on('request',lambda r:req.append(r.url))
        tab.goto(base)
        assert tab.locator('#awaiting').is_visible() and not tab.locator('#dataset').count()
        tab.locator('#awaiting small a').click()
        tab.wait_for_selector('#first:enabled')
        assert tab.locator('input[type=password]').count()==2
        assert tab.locator('[name][type=password]').count()==0
        assert not tab.locator('input[maxlength],input[minlength],input[pattern]').count()
        tab.click('#create')
        assert tab.locator('#first:invalid').count() and not tab.locator('#result').is_visible()
        password=' '+secrets.token_urlsafe(258)+'桥🌉<&"\'{}!　'
        tab.fill('#first',password)
        assert tab.input_value('#first')==password
        tab.fill('#second','bad-value')
        tab.click('#create')
        assert '不一致' in tab.inner_text('#hint')
        tab.fill('#second',password)
        before=len(req)
        tab.click('#create')
        tab.wait_for_selector('#result:visible')
        assert before==len(req)
        assert tab.input_value('#first')==tab.input_value('#second')==''
        url=urlsplit(tab.locator('#publish').get_attribute('href'))
        fields=parse_qs(url.query)
        assert url.netloc=='github.com' and url.path=='/ethanzaiyu/zzy-bridge-oss-list/new/main'
        blob=fields['value'][0]
        assert password not in blob and fields['filename']==['data/atlas-access.json']
        assert set(json.loads(blob))=={'public','lock'}
        with tab.expect_download() as dn: tab.click('#download')
        assert dn.value.suggested_filename=='atlas-access.json'
        assert dn.value.path().read_text().strip()==blob
        assert all(password not in link for link in req)
        assert not errors, errors
        print('Password form OK. No requests at generation. Prefill and download identical.',flush=True)
        sp.run(['node','scripts/lock.cjs','apply'],input=blob,text=True,check=True)
        build()
        assert not Path('data/atlas-access.json').exists()
        assert password not in Path('index.html').read_text()
        assert 'id="dataset"' not in Path('index.html').read_text()
        tab.goto(base+'?access=1#view=all')
        tab.wait_for_selector('#pass:enabled')
        assert not tab.locator('#pass[maxlength],#pass[minlength],#pass[pattern]').count()
        tab.fill('#pass',password.strip())
        tab.click('#open')
        tab.wait_for_selector('#pass[aria-invalid]')
        assert tab.input_value('#pass')=='' and not tab.locator('#app').count()
        tab.fill('#pass',password)
        tab.click('#open')
        try:tab.wait_for_selector('#app:visible')
        except:
            print('failed unlock',errors[:4],tab.locator('body').inner_text()[:100])
            raise
        assert tab.locator('#results').is_visible()
        assert len(json.loads(tab.text_content('#dataset'))['items'])==total
        for width in (320,390,768,1280):
            tab.set_viewport_size({'width':width,'height':845})
            assert tab.locator('#lockAtlas').is_visible()
            assert tab.evaluate('document.documentElement.scrollWidth<=window.innerWidth'),str(width)
        tab.locator('#lockAtlas').click()
        tab.wait_for_selector('#pass:enabled')
        assert not tab.locator('#app').count()
        print('Real browser unlock + reject + relock + deep link OK',flush=True)
        old=Path('assets/lock.json').read_bytes()
        build()
        assert old==Path('assets/lock.json').read_bytes()
        tab.goto(base+'?access=2#view=updates')
        tab.fill('#pass',password)
        tab.click('#open')
        tab.wait_for_selector('#app:visible')
        assert len(json.loads(tab.text_content('#dataset'))['items'])==total
        assert not errors,errors[:3]
        print('Long Unicode password, symbols, edge spaces and rebuild OK.',flush=True)
        for i,short in enumerate(('7',' ')):
            tab.goto(base+'setup.html?v=2')
            tab.fill('#first',short)
            tab.fill('#second',short)
            tab.click('#create')
            tab.wait_for_selector('#result:visible')
            link=urlsplit(tab.locator('#publish').get_attribute('href'))
            profile=parse_qs(link.query)['value'][0]
            sp.run(['node','scripts/lock.cjs','apply'],input=profile,text=True,check=True)
            build()
            tab.goto(base+'?test='+str(i))
            tab.fill('#pass',short)
            tab.click('#open')
            tab.wait_for_selector('#app:visible')
        assert not errors,errors[:3]
        print('Single digit and single space both unlock. Empty password rejected.',flush=True)
        browser.close()
    host.shutdown()
