'use strict'
const $=id=>document.getElementById(id),data=JSON.parse($('dataset').textContent)
const {groups,modes,items,routes,focus,sections}=data,byName=new Map(items.map(t=>[t.name,t])),byGroup=new Map(groups.map((g,i)=>[g.id,{...g,i,num:items.filter(t=>t.group===g.id).length}]))
const esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))
const link=(u,t)=>'<a href="'+esc(u)+'" target="_blank" rel="noopener noreferrer">'+esc(t)+' <span>↗</span></a>'
const store=(k,v)=>{try{localStorage.setItem('bridge-atlas-1-'+k,JSON.stringify(v));return true}catch{return false}}
const restore=(k,f)=>{try{return JSON.parse(localStorage.getItem('bridge-atlas-1-'+k))??f}catch{return f}}
const idx=n=>String(n).padStart(2,'0'),modeText=t=>[...t.mode].map(m=>modes[m]).join(' · ')
const opts=(a,t)=>'<option value="">'+t+'</option>'+a.map(([v,n])=>'<option value="'+esc(v)+'">'+esc(n)+'</option>').join('')

const chips={pip:'有安装命令',compare:'商业软件替代',terms:'有条款原文',special:'许可提醒',archive:'已归档'}
const statusName={'仓库':'公开仓库已核对','页面':'网页入口已核对','索引':'已查到原始记录，未实开'}

const folded=s=>String(s).normalize('NFKC').toLowerCase().replace(/[\s._-]/g,'')
const searchIndex=new Map(items.map(t=>[t.name,folded([t.name,t.alias,t.use,t.note,t.radar?.version,t.radar?.why,t.kind,t.pip,modeText(t),t.compare,t.license,byGroup.get(t.group).name,t.url].join(' '))]))

const studies=data.studies, studyMap=new Map(studies.map(b=>[b.id,b])), studyByName=new Map(studies.map(b=>[b.name,b]))
studyByName.set('KW51 有限元模型',studyMap.get('kw51'))
for(let [name,b] of studyByName)searchIndex.set(name,searchIndex.get(name)+folded(Object.values(b).join(' ')))
const fields=Object.entries(data.studyFields)

const chapterLinks=()=>data.chapters.map(c=>link(c.url,c.name+' · PDF '+c.page+' 页')).join('　')

function evidenceTable(list){
 return [['档案','证据类型',...fields.map(f=>f[1]),'主记录','补充来源','核对日期'],...list.map(b=>[b.title,b.tag,...fields.map(f=>b[f[0]]),byName.get(b.name).url,b.refs.map(x=>x[1]).join(' | '),data.asof])]
}
function fieldTable(){return [data.fieldHead,...data.fieldRows.map(r=>[...r,'','',''])]}

function trial(a,r){
 let start=r?'研究任务：'+r.title+'\n准备材料：'+r.inputs+'\n工作步骤：'+r.method+'\n验收：'+r.check:'请按以下工具的用途设计可复现的最小验证，分批处理并记录未完成项。'
 return start+'\n\n'+a.map(t=>t.name+'  '+t.url+'\n'+t.use+(t.note?'。'+t.note:'')).join('\n\n')+'\n\n请先核实上游许可、维护状态、Python 版本、CLI、无界面与容器支持。只在授权的独立工作区运行，保留原始数据，先用公开样例或明确标记的合成数据。不要上传未公开资料。逐项报告版本、平台、输入、可复现命令、输出、对照、误差和失败原因。未运行项不能写成通过。'
}
function csvText(a){
 let rows=[['名称','研究方向','类型','接口','用途','直接链接','对照软件','核查状态','许可线索','条款','归档','安装包','说明','核对日期','变动','版本或记录号','收录理由','证据'],...a.map(t=>[t.name,byGroup.get(t.group).name,t.kind,modeText(t),t.use,t.url,t.compare,statusName[t.check],t.license,t.terms,t.archived?'是':'',t.pip,t.note,t.radar?.date||data.asof,t.radar?.change,t.radar?.version,t.radar?.why,t.radar?.source])]
 return encodeRows(rows)
}
function encodeRows(rows){
 return '\uFEFF'+rows.map(r=>r.map(x=>'"'+String(x??'').replace(/^[=+@-]/,"'$&").replaceAll('"','""')+'"').join(',')).join('\r\n')
}

function saveBlob(csv,name){let a=document.createElement('a'),url=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8'}));a.href=url;a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),30000)}


// Shared controls. Path glyphs keep the standalone version self-contained.
const icons={
 home:'M3 10.5 12 3l9 7.5V21h-6v-7H9v7H3Z',
 grid:'M3 3h7v7H3zm11 0h7v7h-7zM3 14h7v7H3zm11 0h7v7h-7z',
 list:'M8 5h13M8 12h13M8 19h13M3 5h.2M3 12h.2M3 19h.2',
 route:'M6 9a3 3 0 1 1 .01 0H16a3 3 0 0 1 0 6H8a3 3 0 0 0 0 6h10M16 18l3 3-3 2',
 bridge:'M2 17h20M6 20V5m12 15V5M2 15l4-8 6 9 6-9 4 8M9 13v4m6-4v4',
 wave:'M2 12h4l3-8 4 16 3-11 2 3h4',
 book:'M6 3h12a1 1 0 0 1 1 1v17l-7-4.5L5 21V4a1 1 0 0 1 1-1Z',
 search:'M18 10.5a7.5 7.5 0 1 1-15 0 7.5 7.5 0 0 1 15 0ZM16 16l5 5',
 moon:'M21 13.3A9 9 0 0 1 10.7 3 9 9 0 1 0 21 13.3Z',
 sun:'M17 12a5 5 0 1 1-10 0 5 5 0 0 1 10 0ZM12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5',
 git:'M9 21v-3c-3.5 1-4-1.5-5-2m11 5v-3.4a3 3 0 0 0-.9-2.3c3-.4 6-1.4 6-6.1 0-1.3-.5-2.3-1.3-3.2.3-1 .3-2.2-.1-3.4-1-.2-2.6.5-4 1.4a15 15 0 0 0-5.4 0c-1.4-.9-3-1.6-4-1.4C4.9 3.8 4.9 5 5.2 6A4.7 4.7 0 0 0 4 9.2c0 4.6 2.8 5.7 5.9 6.1A3.4 3.4 0 0 0 9 18',
 east:'M4 12h16m-7-7 7 7-7 7',out:'M5 19 19 5M6 5h13v13',close:'M5 5l14 14M5 19 19 5',
 left:'m15 5-7 7 7 7',right:'m9 5 7 7-7 7',up:'M12 20V4m-7 7 7-7 7 7',down:'m5 9 7 7 7-7',
 filter:'M3 7h4m4 0h10M3 17h10m4 0h4M11 7a2 2 0 1 1-4 0 2 2 0 0 1 4 0Zm6 10a2 2 0 1 1-4 0 2 2 0 0 1 4 0Z',
 menu:'M3 6h18M3 12h18M3 18h18',more:'M5 12h.2m6.8 0h.2m6.8 0h.2',
 data:'M20 6a8 3 0 1 1-16 0 8 3 0 1 1 16 0ZM4 6v12a8 3 0 1 0 16 0V6M4 12a8 3 0 0 0 16 0',
 focus:'M12 2l2.6 7L22 12l-7.4 2.7L12 22l-2.8-7.3L2 12l7.2-3z',
 lens:'M3 8V4h4m10 0h4v4m0 8v4h-4M7 20H3v-4m13-4a4 4 0 1 1-8 0 4 4 0 1 1 8 0Z',
 energy:'M14 2 4 14h7l-1 8 10-12h-7z',
 cube:'M12 2 3 7v10l9 5 9-5V7zM3 7l9 5 9-5m-9 5v10',
 paper:'M5 3h10l4 4v14H5ZM14 3v5h5M9 12h6m-6 4h4',
 code:'M7 6 2 12l5 6M17 6l5 6-5 6M14 3l-4 18',
 map:'M3 5l6-2 6 3 6-2v15l-6 2-6-3-6 2zM9 3v15m6-12v15',
 copy:'M9 9h11v12H9zM5 15H4V3h11v2',
 save:'M12 3v12m-5-5 5 5 5-5M4 16v5h16v-5',ok:'M4 12l5 5L20 6',info:'M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0ZM12 11v5m0-9v.5'
}
const icon=k=>'<svg aria-hidden="true" class="ic" viewBox="0 0 24 24"><path d="'+(icons[k]||icons.grid)+'"'+(k==='more'?' style="stroke-width:3.6"':'')+'/></svg>'
const labels={
 shm:['结构监测','wave'],placement:['传感器布点','lens'],quality:['信号质量','wave'],fatigue:['疲劳耐久','wave'],bridge:['车桥耦合','bridge'],fem:['有限元仿真','cube'],mesh:['网格处理','cube'],wind:['桥梁风工程','wave'],vision:['双目视觉','lens'],inspect:['巡检与检测','lens'],cloud:['点云重建','cube'],cad:['工程制图','cube'],energy:['压电俘能','energy'],bim:['数字孪生','cube'],quake:['地震韧性','bridge'],water:['城市水务','wave'],fire:['火灾疏散','energy'],gis:['空间分析','map'],traffic:['交通应急','route'],iot:['物联网','data'],science:['数值计算','code'],inverse:['参数反演','wave'],papers:['论文与专利','paper'],library:['文献检索','paper'],write:['科研绘图','paper'],local:['本地 AI','code'],repro:['科研复现','code'],data:['实桥数据','data'],bench:['灾害数据','data']
}
const colorMap={wave:'#2867db',lens:'#078886',cube:'#7253c8',energy:'#c96c1a',bridge:'#2879b6',paper:'#b0577f',map:'#247872',route:'#2766bc',code:'#4959cb',data:'#057e9f'}
const glyph=k=>labels[k]?.[1]||'cube'
const hue=k=>'style="--hue:'+colorMap[glyph(k)]+'"'
const swatch=k=>'<span class="swatch" '+hue(k)+'>'+icon(glyph(k))+'</span>'
const artPaths={
 wave:['M5 28h9l4-10 6 20 7-32 5 22 5-9 3 9h13M5 13v8m6-12v12m33-8v3m6-8v12m6-6v6M5 35h10m18 0h24','M5 21h12l7 14L31 8l7 21 6-8 13-2v18H5z'],
 lens:['M5 15V7h12m28 0h12v8M5 30v8h12m28 0h12v-8M10 22Q31 0 52 22Q31 44 10 22ZM40 22a9 9 0 1 1-18 0 9 9 0 1 1 18 0ZM34 22a3 3 0 1 1-6 0 3 3 0 1 1 6 0Z','M10 22Q31 0 52 22Q31 44 10 22Z'],
 cube:['M8 13 30 3l22 10v18L30 41 8 31ZM8 13l22 10 22-10M30 23v18M19 8l22 10v18m0-28L19 18v18M8 22l22 10 22-10M8 13l11 14 11-4 11 4 11-14M19 27l11 14 11-14M19 8h22L30 23z','M8 13l22 10 22-10v18L30 41 8 31Z'],
 energy:['M21 10 7 15l14 5M14 19l-7 3 15 6M14 26l-7 3 23 10 24-10-7-3m-7 2 14-6-7-3m-5 1 12-5-12-5M35 2 22 20h8l-3 12 14-18h-9Z','M7 29l23 10 24-10-8-4-15 6-16-6ZM35 2 22 20h8l-3 12 14-18h-9Z'],
 bridge:['M3 31h55M4 35h54M15 39V7m31 32V7M4 30 15 10l15 20 16-20 11 20M9 30l6-12 9 12m13 0 9-12 6 12M19 12q11 11 23 0M30 18v12','M3 31h55v5H3zm1-1L15 10l15 20 16-20 11 20Z'],
 paper:['M36 9V5H12v33h27V27M17 12h12m-12 6h9m-9 6h5m26-20 6 6-19 19-9 3 3-9ZM43 9l6 6m-20 8 6 6M7 10v31h25','M12 5h24v33H12zm36-1 6 6-19 19-9 3 3-9Z'],
 data:['M51 10a20 6 0 1 1-40 0 20 6 0 1 1 40 0ZM11 10v23a20 6 0 0 0 40 0V10M11 21a20 6 0 0 0 40 0M17 20v1m0 9v1','M11 10v23a20 6 0 0 0 40 0V10Z']
}
function art(k){
 const [outline,fill]=artPaths[glyph(k)]||artPaths.cube
 return '<svg class="art" aria-hidden="true" viewBox="0 0 62 44" '+hue(k)+'><path d="'+fill+'" fill="currentColor" opacity=".15" stroke="none"/><path d="'+outline+'"/></svg>'
}
const views={home:'首页',all:'资源库',ways:'实战路线',bridges:'桥梁档案',datasets:'数据集',focus:'精选工具',saved:'我的收藏',recent:'最近打开',updates:'最近更新',plan:'自建计划',notes:'收录说明'}
const plans=data.plans||[]
const news=items.filter(t=>t.radar).sort((a,b)=>b.radar.date.localeCompare(a.radar.date)).map(t=>t.name)
function changeText(t){
 const r=t.radar
 return r?r.date+' '+r.change+' · '+r.why:t.use
}
const initial=['shm','placement','fem','energy','quake','papers']
const shortcuts=['pyOMA2','OpenSeesPy','OpenCV','SfePy','PySWMM','ZZY Paper Review'].filter(n=>byName.has(n))
const names=a=>Array.isArray(a)?[...new Set(a.filter(n=>byName.has(n)))]:[]
const saved=new Set(names(restore('saved',[])))
let recent=names(restore('recent',[])).slice(0,24)
let fav=restore('topics',initial)
if(!Array.isArray(fav)||fav.length!==6||new Set(fav).size!==6||fav.some(k=>!byGroup.has(k)))fav=initial.slice()
const phone=window.matchMedia('(max-width:625px)')
const tablet=window.matchMedia('(max-width:890px)')
const simple=(n,d=1)=>Number.isSafeInteger(+n)&&+n>0?+n:d
const valid=(m,k)=>k&&Object.hasOwn(m,k)
const homeLink='https://ethanzaiyu.github.io/zzy-bridge-oss-list/'
// A narrow screen and a desktop can have different preferences on one device.
const layoutKey=()=>tablet.matches?'narrow':'wide'
const layouts={narrow:!!restore('compact-narrow',true),wide:!!restore('compact-wide',false)}
const sizes=Object.fromEntries(['narrow','wide'].map(k=>{
 const n=restore('size-'+k,0)
 return [k,[5,10,20].includes(n)?n:0]
}))
let current=[],pageRows=[],pageCount=1,tab='focus',compact=layouts[layoutKey()],timer,topicSet,topicSection=0,dialogId='',choosing=0
let size=sizes[layoutKey()]
const perPage=()=>size||(tablet.matches?5:10)
const defaultState=(view='home')=>({view,query:'',group:'',mode:'',kind:'',flag:'',page:1,left:'galena',right:'q235',part:'base',route:0})
let state=defaultState()
const panelNames={base:'桥型工况',channels:'测点采样',scope:'适用边界',full:'全部'}
const toast=message=>{
 clearTimeout(timer);let el=$('toast');($('dialog').open?$('dialog'):$('app')).appendChild(el)
 el.textContent=message;el.hidden=false;timer=setTimeout(()=>el.hidden=true,2100)
}
const dismiss=()=>{if($('dialog').open)$('dialog').close();dialogId=''}
async function copy(s){try{await navigator.clipboard.writeText(s);toast('已复制')}catch{$('manual').value=s;$('copydlg').showModal();$('manual').select()}}
function popup(id,title,body,wide=false){
 const dlg=$('dialog');dialogId=id
 $('dialogTitle').textContent=title;$('sheet').innerHTML=body;dlg.classList.toggle('wide',wide)
 if(!dlg.open)dlg.showModal()
 dlg.scrollTop=0
}
function theme(t){
 document.documentElement.dataset.theme=t
 $('theme').innerHTML=icon(t==='dark'?'sun':'moon')
}
function star(n){
 let on=saved.has(n)
 return '<button class="save icon '+(on?'on':'')+'" aria-pressed="'+on+'" aria-label="'+(on?'取消收藏 ':'收藏 ')+esc(n)+'" data-pick="'+esc(n)+'">'+icon('book')+'</button>'
}
function updateSaved(){
 $('savedTop').innerHTML=icon('book')+'收藏'+(saved.size?' '+saved.size:'')
 for(const b of document.querySelectorAll('[data-pick]')){
  const n=b.dataset.pick,on=saved.has(n)
  b.classList.toggle('on',on);b.setAttribute('aria-pressed',on);b.setAttribute('aria-label',(on?'取消收藏 ':'收藏 ')+n)
 }
}
function setSaved(n,on){
 if(!byName.has(n))return false
 on?saved.add(n):saved.delete(n)
 return store('saved',[...saved])
}
function record(n){
 if(!byName.has(n))return
 recent=[n,...recent.filter(x=>x!==n)].slice(0,24);store('recent',recent)
}
const titleLink=(t,inner,cls='')=>'<a class="'+cls+'" href="'+esc(t.url)+'" data-visit="'+esc(t.name)+'" target="_blank" rel="noopener noreferrer">'+inner+'</a>'
function pageButton(v,label,key=''){return '<button data-view="'+v+'">'+(key?icon(key):'')+esc(label)+'</button>'}
function renderHome(){
 $('directions').innerHTML=fav.map(k=>'<button class="dir" data-topic="'+k+'" title="'+esc(byGroup.get(k).name)+'">'+art(k)+'<b>'+esc(labels[k]?.[0]||byGroup.get(k).name)+'</b><small>'+byGroup.get(k).num+' 项资源</small>'+icon('out')+'</button>').join('')
 for(let b of document.querySelectorAll('[data-feed]'))b.setAttribute('aria-pressed',b.dataset.feed===tab)
 let a=tab==='recent'?recent:tab==='updates'?news:shortcuts
 $('homeActions').innerHTML=(tab==='recent'&&recent.length?'<button class="low" data-clearrecent>清除</button>':'')+'<button class="textlink" data-view="'+tab+'">查看全部 <span>→</span></button>'
 $('picks').innerHTML=a.slice(0,phone.matches?3:6).map(n=>{
  const t=byName.get(n)
  return '<article class="pick">'+titleLink(t,swatch(t.group)+'<span class="pickbody"><strong><span class="truncate">'+esc(n)+'</span>'+icon('out')+'</strong><small>'+esc(tab==='updates'?changeText(t):t.use)+'</small></span>')+star(n)+'</article>'
 }).join('')||'<div class="empty">'+(tab==='updates'?'下一批核实后会显示在这里。':'打开资源后，最近的访问记录会保存在此浏览器。')+'</div>'
}

// Preserve search text and scroll position in the current history entry only.
function stateHash(s){
 const p=new URLSearchParams()
 if(s.view==='home')return '#view=home'
 p.set('view',s.view)
 if(s.view==='bridges'){
  p.set('left',s.left);p.set('right',s.right)
  if(s.part!=='base')p.set('part',s.part)
 }else{
  for(let k of ['group','mode','kind','flag','route'])if(s[k])p.set(k,s[k])
  if(s.page>1)p.set('page',s.page)
 }
 return '#'+p
}
function readParams(hash,query=''){
 const p=new URLSearchParams(hash.slice(1)),v=p.get('view')||(hash==='#all'?'all':'home')
 let s=defaultState(valid(views,v)&&(v!=='plan'||plans.length)?v:'home')
 if(v==='bridges'){
  if(studyMap.has(p.get('left')))s.left=p.get('left')
  if(studyMap.has(p.get('right')))s.right=p.get('right')
  if(s.left===s.right)s.right=studies.find(t=>t.id!==s.left).id
  if(valid(panelNames,p.get('part')))s.part=p.get('part')
 }else{
  s.page=simple(p.get('page'));s.query=typeof query==='string'?query:''
  if(v==='ways'&&simple(p.get('route'),0)<=routes.length)s.route=simple(p.get('route'),0)
  if(!['ways','plan','home'].includes(v)){
   if(byGroup.has(p.get('group')))s.group=p.get('group')
   if(valid(modes,p.get('mode')))s.mode=p.get('mode')
   if(v!=='datasets'&&items.some(t=>t.kind===p.get('kind')))s.kind=p.get('kind')
   s.flag=(p.get('flag')||'').split(',').filter(k=>valid(chips,k)).join(',')
  }
 }
 return s
}
function saveLocation(push=false,y=window.scrollY){
 const hash=stateHash(state)
 try{history[push?'pushState':'replaceState']({q:state.query,y,hash},'',hash)}
 catch{if(location.hash!==hash)location.hash=hash}
}
function toStart(){window.scrollTo(0,0)}
function go(next,push=true){
 dismiss()
 if(push)saveLocation()
 state=next;render();saveLocation(push,0);toStart()
}
function view(v){go(defaultState(v))}
function init(){
 dismiss()
 const cached=history.state?.hash===location.hash?history.state:{}
 state=readParams(location.hash,cached.q)
 if(state.view==='notes'){state=defaultState();render();menu('notes');return}
 render()
 window.scrollTo(0,cached.y||0)
}
function matches(t,s){
 if(s.view==='updates'&&!t.radar)return false
 if(s.group&&t.group!==s.group||s.mode&&!t.mode.includes(s.mode)||s.kind&&t.kind!==s.kind)return false
 if(s.view==='saved'&&!saved.has(t.name)||s.view==='datasets'&&t.kind!=='数据与算例'||s.view==='focus'&&!focus.includes(t.name)||s.view==='recent'&&!recent.includes(t.name))return false
 if(s.flag&&!s.flag.split(',').every(k=>k==='archive'?t.archived:t[k]))return false
 return words(s.query).every(q=>searchIndex.get(t.name).includes(q))
}
const words=q=>q.trim().split(/\s+/).map(folded)
const isRoute=()=>state.view==='ways'
const isPlan=()=>state.view==='plan'
const isTools=()=>!isRoute()&&!isPlan()
function collect(s){
 const keys=words(s.query)
 if(s.view==='ways')return routes.filter(r=>keys.every(k=>folded([r.title,...r.tools,r.method,r.inputs,r.check].join(' ')).includes(k)))
 if(s.view==='plan')return plans.filter(p=>keys.every(k=>folded(Object.values(p).join(' ')).includes(k)))
 let a=items.filter(t=>matches(t,s))
 let order=s.view==='recent'?recent:s.view==='focus'?focus:s.view==='updates'?news:null
 if(order)a.sort((a,b)=>order.indexOf(a.name)-order.indexOf(b.name))
 if(s.query.trim()){
  const q=folded(s.query),rank=x=>folded(x.name)===q?0:folded(x.name).startsWith(q)?1:folded(x.name).includes(q)?2:3
  a.sort((a,b)=>rank(a)-rank(b))
 }
 return a
}
function tile(t){
 let meta='<small>'+esc(labels[t.group]?.[0]||byGroup.get(t.group).name)+'</small><small>'+esc(modeText(t))+'</small>'
 if(t.radar&&state.view==='updates')meta='<small class="changeTag">'+esc(t.radar.version)+'</small>'+meta
 if(t.archived||t.special)meta+='<small class="flag">'+(t.archived?'已归档':'许可提醒')+'</small>'
 if(t.compare)meta+='<small>对照 '+esc(t.compare)+'</small>'
 return '<article class="tool">'+swatch(t.group)+'<div class="core">'+titleLink(t,'<span>'+esc(t.name)+'</span>'+icon('out'),'name')+'<div class="description">'+esc(state.view==='updates'?changeText(t):t.use)+'</div><div class="meta">'+meta+'</div></div><div class="miniTools">'+star(t.name)+'<button class="low" aria-label="'+esc(t.name)+' 详情" data-detail="'+esc(t.name)+'">详情</button></div></article>'
}
function wayRow(r){
 const i=(isPlan()?plans:routes).indexOf(r)+1
 return '<button class="route" data-path="'+i+'"><span class="routeNo">'+idx(i)+'</span><span class="rb"><b>'+esc(r.title)+'</b><small class="truncate">'+esc(isPlan()?r.skill:r.tools.join('  ·  '))+'</small></span>'+icon('right')+'</button>'
}
function pagination(){
 const n=perPage(),p=state.page,total=current.length,max=pageCount
 $('pager').hidden=total<=5
 const options=(list,k,label)=>list.map(v=>'<option value="'+v+'"'+(k===v?' selected':'')+'>'+label(v)+'</option>').join('')
 let a=Array.from({length:max},(_,i)=>i+1),start=Math.max(1,Math.min(max-4,p-2))
 const num=a.slice(start-1,start+4).map(i=>'<button data-page="'+i+'" '+(i===p?'aria-current="page"':'')+'>'+i+'</button>').join('')
 $('pager').innerHTML='<label><span>每页</span><select id="size" aria-label="每页显示">'+options([0,5,10,20],size,v=>v?v+' 项':'自动 · '+(tablet.matches?5:10))+'</select></label><span class="pgRange">'+((p-1)*n+1)+' – '+Math.min(p*n,total)+' / '+total+'</span><div class="row"><button aria-label="上一页" data-page="'+(p-1)+'" '+(p===1?'disabled':'')+'>'+icon('left')+'</button><div class="row pgnums">'+num+'</div><label><span>跳至</span><select id="jump" aria-label="跳到指定页">'+options(a,p,v=>v+' / '+max+' 页')+'</select></label><button aria-label="下一页" data-page="'+(p+1)+'" '+(p===max?'disabled':'')+'>'+icon('right')+'</button></div>'
}
function renderResults(){
 current=collect(state)
 pageCount=Math.max(1,Math.ceil(current.length/perPage()))
 state.page=Math.max(1,Math.min(state.page,pageCount))
 const start=(state.page-1)*perPage()
 pageRows=current.slice(start,start+perPage())
 $('itemCount').textContent=current.length+(isRoute()?' 条':' 项')
 $('results').className='grid'+(compact&&isTools()?' list':'')
 let empty=state.view==='saved'&&!saved.size?'还没有收藏。点击工具旁的书签即可保存。':state.view==='recent'&&!recent.length?'暂无最近访问记录。':'没有匹配项，请更换关键词或清除筛选。'
 $('results').innerHTML=pageRows.map(isTools()?tile:wayRow).join('')||'<div class="empty">'+empty+'<br><button class="outline" data-clear>清除筛选</button> <button class="tone" data-view="all">全部资源</button></div>'
 $('sectionName').textContent=views[state.view]
 $('catTools').innerHTML=(isTools()?'<button class="outline" id="density" data-density>'+icon(compact?'grid':'list')+(compact?'卡片':'列表')+'</button><button class="outline" data-popup="exports">'+icon('save')+'导出</button>':'')+(state.view==='recent'?'<button class="low" data-clearrecent>清除记录</button>':'')
 let s=state
 $('selectors').innerHTML=isTools()?'<button class="outline" data-popup="topics">'+icon('grid')+'方向</button><button class="outline" data-popup="filters" aria-pressed="'+!!(s.mode||s.kind||s.flag)+'">'+icon('filter')+'筛选</button>':''
 let active=[]
 if(s.group)active.push(['group',byGroup.get(s.group).name])
 if(s.mode)active.push(['mode',modes[s.mode]])
 if(s.kind)active.push(['kind',s.kind])
 if(s.flag)for(let f of s.flag.split(','))active.push([f,chips[f]])
 $('activeFilters').innerHTML=active.map(([k,t])=>'<button class="pill" data-drop="'+k+'">'+esc(t)+icon('close')+'</button>').join('')+(active.length?'<button class="low" data-clear>重置</button>':'')
 pagination()
}
function render(){
 const v=state.view,home=v==='home',compare=v==='bridges'
 $('landing').hidden=!home;$('comparison').hidden=!compare;$('catalog').hidden=home||compare
 for(let b of document.querySelectorAll('.bar [data-view],#dock [data-view]')){
  b.removeAttribute('aria-current')
  if(b.dataset.view===v||(b.dataset.view==='all'&&['recent','focus','updates'].includes(v)))b.setAttribute('aria-current','page')
 }
 if(home){$('homeQuery').value='';renderHome()}
 else if(compare)renderCompare()
 else{
  $('q').value=state.query
  $('q').placeholder=isRoute()?'搜研究任务、工具或操作步骤':isPlan()?'搜索自建计划':v==='datasets'?'搜桥梁、传感器或数据集':state.group?'在当前方向搜索':'搜索名称、用途或替代'
  renderResults()
  if(isRoute()&&state.route)openRoute(state.route)
 }
 updateSaved()
 document.title=home?'桥梁科研工具图谱 · Bridge Atlas':views[v]+' · Bridge Atlas'
}
function toolDetails(n){
 const t=byName.get(n),b=studyByName.get(n),cmd='python -m pip install '+t.pip
 let html='<div class="row"><span class="tag">'+esc(byGroup.get(t.group).name)+'</span><span class="tag">'+esc(modeText(t))+'</span>'+(t.archived?'<span class="tag flag">已归档</span>':'')+star(n)+'</div><p class="lead">'+esc(t.use)+'</p>'+
 '<div class="row">'+titleLink(t,'打开项目 '+icon('out'),'button primary')+(b?'<button class="outline" data-compare="'+b.id+'">查看档案并对比</button>':'')+'<button class="outline" data-trial="'+esc(n)+'">复制试用任务</button></div>'
 if(t.radar){
  const r=t.radar
  html+='<div class="sourceNote"><strong>'+esc(r.date+' '+r.change)+'</strong>　'+link(r.source,r.version)+'<p>'+esc(r.why)+'</p></div>'
 }
 if(t.compare)html+='<p>功能对照 '+esc(t.compare)+'。迁移前请用已知算例验证。</p>'
 if(t.note)html+='<p>'+esc(t.note)+'</p>'
 if(t.pip)html+='<h3>安装命令</h3><div class="codeblock"><code>'+esc(cmd)+'</code><button class="tone" data-copy="'+esc(cmd)+'">复制</button></div><p>在独立环境中先核对依赖与系统支持。'+link(t.package||t.url,'PyPI')+'</p>'
 if(t.name==='LTBP 现场研究规程')html+='<p>'+chapterLinks()+'</p>'
 html+='<h3>来源与许可</h3><p>'+esc(t.kind)+' · '+esc(statusName[t.check])+' · '+esc(t.radar?.date||data.asof)+'</p><div class="row">'+(t.guide?link(t.guide,'官方说明'):'')+(t.terms?link(t.terms,t.license==='见原文'?'条款原文':t.license):esc(t.license))+(t.special?'<small>请另行核查使用范围</small>':'')+'</div>'
 popup('details',n,html)
}
function openRoute(i){
 const r=(isPlan()?plans:routes)[i-1];if(!r)return
 if(isPlan()){popup('plan',r.title,'<small>'+esc(r.skill)+'</small><p>'+esc(r.desc)+'</p>'+titleLink(byName.get(r.name),'参考 '+esc(r.name)+icon('out'),'button primary')+'<p>这是自建计划，名称不代表已发布的项目。</p>');return}
 popup('way',r.title,'<h3>准备材料</h3><p>'+esc(r.inputs)+'</p><div class="row">'+r.tools.map(n=>titleLink(byName.get(n),esc(n)+' ↗','button tone')).join('')+'</div><h3>怎么做</h3><p>'+esc(r.method)+'</p><h3>怎么验收</h3><p>'+esc(r.check)+'</p><div class="row"><button class="primary" data-task="'+i+'">复制任务</button><button class="outline" data-add="'+i+'">收藏整组</button><button class="outline" data-copy="'+homeLink+'#view=ways&amp;route='+i+'">复制路线链接</button></div>')
}

// Every long subject list is scoped to a picker or a page.
function startTopics(edit){
 topicSet=fav.slice();topicSection=0
 popup(edit?'edit':'topics',edit?'自定义常用方向':'研究方向',(edit?'<div id="pins"></div>':'')+'<label class="pickSearch">'+icon('search')+'<input type="search" id="topicQuery" aria-label="搜索方向" placeholder="搜方向、工具或关键词"></label><div id="subnav" class="railTabs"></div><div id="topicList" class="topicGrid"></div><div class="shelf" id="topicFooter"></div>',true)
 paintTopics()
}
function paintTopics(){
 const edit=dialogId==='edit',q=folded($('topicQuery').value.trim())
 if(edit){
  $('pins').innerHTML='<small>'+(topicSet.length===6?'点 × 移除一个方向，再从下方补选':'还可添加 '+(6-topicSet.length)+' 个方向')+'</small><div class="pinGrid">'+topicSet.map(k=>{
   const n=esc(labels[k]?.[0]||byGroup.get(k).name)
   return '<button class="pill" data-pin="'+k+'" aria-label="移除'+n+'">'+n+icon('close')+'</button>'
  }).join('')+'</div>'
 }
 $('subnav').innerHTML=q?'':sections.map(([n],i)=>'<button data-section="'+i+'" class="'+(i===topicSection?'selected':'')+'">'+esc(n)+'</button>').join('')
 let set=sections[topicSection][1].split(' ')
 if(q)set=groups.filter(g=>folded([g.name,g.desc,labels[g.id]?.[0]].join(' ')).includes(q)||items.some(t=>t.group===g.id&&folded([t.name,t.alias].join(' ')).includes(q))).map(g=>g.id)
 $('topicList').innerHTML=set.map(k=>{
  const g=byGroup.get(k),on=edit?topicSet.includes(k):state.group===k
  return '<button class="branch" aria-pressed="'+on+'" data-'+(edit?'pin':'topic')+'="'+k+'">'+icon(on?'ok':glyph(k))+esc(g.name)+'<small>'+(on&&edit?'已选':g.num)+'</small></button>'
 }).join('')||'<p class="quiet">未找到方向，试试“监测”或“检测”。</p>'
 $('topicFooter').innerHTML=edit?'<button class="low" data-defaults>恢复默认</button><small>选 6 项 · 已选 '+topicSet.length+'</small><button class="primary" data-usepins '+(topicSet.length===6?'':'disabled')+'>保存</button>':'<button class="low" data-topic="">全部方向</button><button class="tone" data-view="all">浏览 '+items.length+' 项资源</button>'
}
function pickTopic(k){
 if(!k||byGroup.has(k)){
  const keep=['all','focus','recent','updates','saved','datasets'].includes(state.view)
  go({...keep?state:defaultState('all'),group:k,page:1})
 }
}
function filters(){
 let s=state,allKinds=Array.from(new Set(items.map(t=>t.kind)))
 popup('filters','筛选资源','<div class="filterFields"><label>使用方式<select id="fMode">'+opts(Object.entries(modes),'不限')+'</select></label><label>资源类型<select id="fKind" '+(s.view==='datasets'?'disabled':'')+'>'+opts(allKinds.map(n=>[n,n]),'不限')+'</select></label></div><h3>附加条件</h3><div class="filterChecks">'+Object.entries(chips).map(([k,t])=>'<label><input type="checkbox" value="'+k+'" '+(s.flag.split(',').includes(k)?'checked':'')+'>'+esc(t)+'</label>').join('')+'</div><div class="shelf"><button class="low" data-resetfilters>清除条件</button><button class="primary" data-apply>应用筛选</button></div>')
 $('fMode').value=s.mode;$('fKind').value=s.view==='datasets'?'数据与算例':s.kind;filterEstimate()
}
function filterState(){
 let flags=Array.from(document.querySelectorAll('.filterChecks input:checked')).map(el=>el.value).join(',')
 return {...state,flag:flags,mode:$('fMode').value,kind:state.view==='datasets'?'':$('fKind').value,page:1}
}
function filterEstimate(){document.querySelector('[data-apply]').textContent='查看 '+collect(filterState()).length+' 项'}
function menu(k){
 if(k==='notes'){popup(k,'收录说明',$('policy').innerHTML);return}
 if(k==='filters'){filters();return}
 if(k==='edit'||k==='topics'){startTopics(k==='edit');return}
 if(k==='exports'){
  let lock=!current.length?' disabled':''
  popup('exports','导出与试用','<p>当前筛选共 '+current.length+' 项，包含所有分页。</p><button class="menuItem" data-export="current"'+lock+'>'+icon('save')+'导出匹配结果 CSV<small>'+current.length+' 项</small></button><button class="menuItem" data-export="page"'+lock+'>'+icon('save')+'仅导出本页 CSV<small>'+pageRows.length+' 项</small></button><button class="menuItem" data-export="task"'+lock+'>'+icon('copy')+'复制试用任务<small>全部匹配项</small></button>')
  return
 }
 if(k==='sheet'){
  popup(k,'布点核查表','<div class="row"><button data-export="sheet" class="primary">'+icon('save')+'下载空表 CSV</button>'+link(byName.get('LTBP 现场研究规程').url,'规程馆藏')+'</div><p>'+chapterLinks()+'</p><p>共 '+data.fieldRows.length+' 个核查项。请在本地填写，逐通道记录来源和不确定性。</p>'+[...new Set(data.fieldRows.map(r=>r[0]))].map(g=>'<details><summary>'+esc(g)+'</summary>'+data.fieldRows.filter(r=>r[0]===g).map(r=>'<p><b>'+esc(r[1])+'</b>　'+esc(r[2])+'</p>').join('')+'</details>').join(''))
  return
 }
 if(k==='studyTools'){
  popup(k,'档案工具','<button class="menuItem" data-export="pair">'+icon('save')+'导出对比 CSV</button><button class="menuItem" data-export="bank">'+icon('save')+'全部档案 CSV<small>'+studies.length+' 份</small></button><button class="menuItem" data-export="sheet">'+icon('save')+'布点核查表 CSV</button><button class="menuItem" data-topic="placement">'+icon('lens')+'布点与同步采集工具</button>'+data.studyNotes.map(s=>'<p>'+esc(s)+'</p>').join(''))
  return
 }
 const links=[['updates','最近更新','list'],['datasets','数据集','data'],['focus','全部精选工具','focus'],['recent','最近打开','list'],['saved','我的收藏','book']]
 if(plans.length)links.unshift(['plan','自建计划','paper'])
 popup(k,'更多功能',links.map(([v,t,k])=>pageButton(v,t,k).replace('<button ','<button class="menuItem" ')).join('')+'<button class="menuItem" data-popup="topics">'+icon('grid')+'全部研究方向</button><button class="menuItem" data-popup="sheet">'+icon('paper')+'布点核查表</button><button class="menuItem" data-popup="notes">'+icon('info')+'收录说明</button><a class="menuItem" href="https://github.com/ethanzaiyu/zzy-bridge-oss-list" target="_blank" rel="noopener noreferrer">'+icon('git')+'GitHub 仓库 ↗</a>')
}
function pair(){return [studyMap.get(state.left),studyMap.get(state.right)]}
function renderCompare(){
 const a=pair(),n=state.part
 const ids={base:['structure','event'],channels:['sensors','signal'],scope:['task','limit'],full:fields.map(([k])=>k)}
 const select=a.map((b,i)=>'<button class="chooseBridge" data-side="'+i+'" aria-label="选择档案 '+(i?'B':'A')+'，当前为 '+esc(b.title)+'"><span class="letter">'+(i?'B':'A')+'</span><span><b>'+esc(b.title)+'</b><small>'+esc(b.tag)+'</small></span>'+icon('down')+'</button>').join('')
 const tabs=Object.entries(panelNames).map(([k,t])=>'<button data-part="'+k+'" aria-pressed="'+(k===n)+'">'+t+'</button>').join('')
 $('comparison').innerHTML='<div class="sectionhead heading"><div class="row"><h1>桥梁档案</h1><small>'+studies.length+' 份</small></div><div class="row"><button class="outline" data-popup="sheet">布点表</button><button class="outline" data-popup="studyTools">导出</button><button class="tone" data-copy="'+esc(homeLink+stateHash(state))+'">'+icon('copy')+'分享</button></div></div><div class="comparePick">'+select+'</div><div class="compareTabs">'+tabs+'</div><div class="twins">'+a.map(b=>{
  let info=fields.filter(([k])=>ids[n].includes(k)).map(([k,title])=>'<section class="part '+k+'"><h3>'+esc(title)+'</h3><p>'+esc(b[k])+'</p></section>').join('')
  let sources=titleLink(byName.get(b.name),'主记录 ↗')+b.refs.map(([name,u])=>link(u,name)).join('')
  return '<article class="twin">'+info+'<div class="origin">'+sources+star(b.name)+'</div></article>'
 }).join('')+'</div><div class="boxnote">'+esc(data.studyNotes[3])+'</div><button class="textlink" data-topic="placement">布点与同步采集工具 →</button>'
}
function studyPicker(i){
 choosing=i;popup('picker','选择档案 '+(i?'B':'A'),'<div class="row"><label class="pickSearch" style="flex:1;margin:0;min-width:120px">'+icon('search')+'<input id="studyQ" type="search" aria-label="搜索桥梁档案" placeholder="搜桥名、桥型或测点"></label><select id="studyTag" aria-label="证据类型">'+opts([...new Set(studies.map(b=>b.tag))].map(t=>[t,t]),'全部类型')+'</select></div><p id="pickCount" role="status"></p><div id="bank" class="topicGrid"></div><div class="shelf" id="bankNav"></div>',true)
 paintBank(1)
}
function paintBank(n){
 const type=$('studyTag').value,q=words($('studyQ').value),a=studies.filter(b=>(!type||b.tag===type)&&q.every(k=>searchIndex.get(b.name).includes(k)))
 let take=phone.matches?6:10,pages=Math.ceil(a.length/take)
 $('pickCount').textContent=a.length+' 份档案'
 $('bank').innerHTML=a.slice((n-1)*take,n*take).map(b=>'<button class="choose '+(pair()[choosing]===b?'on':'')+'" data-id="'+b.id+'">'+esc(b.title)+'<small>'+esc(b.tag)+'</small></button>').join('')||'<p>没有匹配项，请更换关键词。</p>'
 $('bankNav').innerHTML=pages<2?'':'<button class="outline" data-bank="'+(n-1)+'" '+(n===1?'disabled':'')+'>上一页</button><small>'+n+' / '+pages+'</small><button class="outline" data-bank="'+(n+1)+'" '+(n===pages?'disabled':'')+'>下一页</button>'
}
function selectBridge(id,i){
 const left=i===0?id:state.left,right=i===1?id:state.right
 const next=left===right?{left:state.right,right:state.left}:{left,right}
 go({...state,...next})
}
function exportAs(k){
 if(k==='task'){copy(trial(current));return}
 let rows={sheet:()=>fieldTable(),bank:()=>evidenceTable(studies),pair:()=>evidenceTable(pair())}
 if(Object.hasOwn(rows,k)){
  const file={sheet:'field-template',bank:'bridges',pair:state.left+'-'+state.right}
  saveBlob(encodeRows(rows[k]()),file[k]+'.csv')
 }else{
  const a=k==='page'?pageRows:current
  saveBlob(csvText(a),'bridge-atlas-'+a.length+'.csv')
 }
 dismiss()
}

// Detail content is constructed only when opened, so the page never grows with the library.
function page(n){
 if(n>0&&n<=pageCount&&n!==state.page)go({...state,page:n},false)
}
function submitHome(){
 const q=$('homeQuery').value.trim()
 go({...defaultState('all'),query:q})
 if(!q)$('q').focus()
}
function clearSearch(){go(defaultState(state.view),false)}
document.addEventListener('click',e=>{
 const b=e.target.closest('button,a')
 if(!b)return
 const d=b.dataset
 if(d.visit)record(d.visit)
 if(d.view)view(d.view)
 else if(d.popup)menu(d.popup)
 else if(d.close!==undefined)dismiss()
 else if(d.feed){tab=d.feed;renderHome()}
 else if(d.clearrecent!==undefined){recent=[];store('recent',[]);render()}
 else if(d.detail)toolDetails(d.detail)
 else if(d.path)openRoute(+d.path)
 else if(d.copy)copy(d.copy)
 else if(d.pick){
  let n=d.pick,ok=setSaved(n,!saved.has(n))
  if(state.view==='saved'){renderResults();saveLocation()}
  updateSaved()
  toast(!ok?'本次会话已更新，浏览器未允许持久保存':saved.has(n)?'已收藏 '+n:'已移出收藏')
 }
 else if(d.add){
  let ok=true;for(let n of routes[+d.add-1].tools)if(!setSaved(n,true))ok=false
  updateSaved();toast(ok?'已收藏本路线工具':'收藏仅在当前会话生效')
 }
 else if(d.task){const r=routes[+d.task-1];copy(trial(r.tools.map(n=>byName.get(n)),r))}
 else if(d.trial)copy(trial([byName.get(d.trial)]))
 else if(d.pin){
  const k=d.pin
  if(topicSet.includes(k))topicSet=topicSet.filter(x=>x!==k)
  else if(topicSet.length<6)topicSet.push(k)
  else{toast('请先点选一个已选方向，将它移出首页');return}
  paintTopics()
 }
 else if(d.section!==undefined){topicSection=+d.section;paintTopics()}
 else if(d.defaults!==undefined){topicSet=initial.slice();$('topicQuery').value='';topicSection=0;paintTopics()}
 else if(d.usepins!==undefined&&topicSet.length===6){
  fav=topicSet.slice();const ok=store('topics',fav);dismiss();renderHome();toast(ok?'常用方向已更新':'仅在本次会话显示')
 }
 else if(d.topic!==undefined)pickTopic(d.topic)
 else if(d.clear!==undefined)clearSearch()
 else if(d.resetfilters!==undefined){
  $('fMode').value='';if(state.view!=='datasets')$('fKind').value=''
  for(const x of document.querySelectorAll('.filterChecks input'))x.checked=false
  filterEstimate()
 }
 else if(d.apply!==undefined)go(filterState())
 else if(d.drop){
  let n={...state,page:1}
  if(valid(chips,d.drop))n.flag=state.flag.split(',').filter(k=>k!==d.drop).join(',')
  else n[d.drop]=''
  go(n,false)
 }
 else if(d.page)page(+d.page)
 else if(d.density!==undefined){const k=layoutKey();compact=layouts[k]=!compact;store('compact-'+k,compact);renderResults()}
 else if(d.export)exportAs(d.export)
 else if(d.part){state.part=d.part;renderCompare();saveLocation()}
 else if(d.compare){
  let next=defaultState('bridges');next.left=d.compare
  if(next.right===next.left)next.right='galena'
  go(next)
 }
 else if(d.side!==undefined)studyPicker(+d.side)
 else if(d.bank)paintBank(+d.bank)
 else if(d.id)selectBridge(d.id,choosing)
})
document.addEventListener('change',e=>{
 const v=e.target.value
 switch(e.target.id){
 case 'size':{
  let start=(state.page-1)*perPage()
  const k=layoutKey();size=sizes[k]=+v;store('size-'+k,size);go({...state,page:Math.floor(start/perPage())+1},false);break}
 case 'jump':page(+v);break
 case 'studyTag':paintBank(1);break
 default:if(dialogId==='filters')filterEstimate()
 }
})
document.addEventListener('input',e=>{
 if(e.target.id==='topicQuery')paintTopics()
 if(e.target.id==='studyQ')paintBank(1)
})
$('q').oninput=e=>{
 state.query=e.target.value;state.page=1;state.route=0;renderResults();saveLocation(false,0)
}
$('q').onkeydown=e=>{if(e.key==='Enter')$('q').blur()}
$('homeForm').onsubmit=e=>{e.preventDefault();submitHome()}
$('dialog').addEventListener('click',e=>{
 if(e.target===$('dialog')){
  const r=e.target.getBoundingClientRect()
  if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dismiss()
 }
})
$('dialog').addEventListener('close',()=>{
 if($('dialog').open)return
 dialogId=''
 if(state.route){state.route=0;saveLocation()}
})
document.addEventListener('keydown',e=>{
 if(e.ctrlKey||e.altKey||e.metaKey||e.isComposing||$('dialog').open||$('copydlg').open||/INPUT|TEXTAREA|SELECT/.test(e.target.tagName))return
 if(e.key==='/'){
  e.preventDefault()
  if(state.view==='bridges'){studyPicker(0);$('studyQ').focus()}
  else{toStart();$(state.view==='home'?'homeQuery':'q').focus()}
 }else if(!$('catalog').hidden){
  if(e.key==='ArrowRight')page(state.page+1)
  if(e.key==='ArrowLeft')page(state.page-1)
 }
})
$('theme').onclick=()=>{const k=document.documentElement.dataset.theme==='dark'?'light':'dark';theme(k);store('theme',k)}
$('toTop').onclick=toStart
window.addEventListener('scroll',()=>{$('toTop').hidden=window.scrollY<320},{passive:true})
function layoutChanged(){
 const start=(state.page-1)*(size||(tablet.matches?10:5)),k=layoutKey()
 compact=layouts[k];size=sizes[k]
 if(!$('catalog').hidden){
  state.page=Math.floor(start/perPage())+1
  renderResults();saveLocation(false,0);toStart()
 }
}
tablet.addEventListener('change',layoutChanged)
phone.addEventListener('change',()=>{if(state.view==='home')renderHome()})
window.addEventListener('popstate',init)
window.addEventListener('hashchange',init)
window.addEventListener('pageshow',e=>{if(e.persisted&&state.view==='home')renderHome()})
if('scrollRestoration' in history)history.scrollRestoration='manual'
$('desktop').innerHTML=['home','all','ways','bridges','datasets'].map(v=>pageButton(v,views[v])).join('')+(plans.length?pageButton('plan','自建计划'):'')
$('dock').innerHTML=[['home','首页','home'],['all','资源库','grid'],['ways','路线','route'],['bridges','档案','bridge'],['saved','收藏','book']].map(a=>pageButton(...a)).join('')
for(const [id,k] of Object.entries({glass:'search',queryGlass:'search',heroGo:'east',more:'menu',git:'git',toTop:'up'}))$(id).innerHTML=icon(k)
document.querySelector('[data-close]').innerHTML=icon('close')
theme(restore('theme',window.matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light'))
$('app').hidden=false;init()
