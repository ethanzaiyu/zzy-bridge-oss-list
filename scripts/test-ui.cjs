// Exercise the shipped inline script with an in-memory DOM stub. No network access.
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path')
const page=fs.readFileSync(process.argv[2]||path.join(__dirname,'../index.html'),'utf8')
const html=(page.includes('id="sealed" type="application/json"')||page.includes('id="awaiting"'))
 ? require('node:child_process').execFileSync('python3',['-B','-c',
   'from build import renderWeb;import sys;sys.stdout.buffer.write(renderWeb(personal=True).encode("utf-8"))'],
   {cwd:__dirname,encoding:'utf8',maxBuffer:8388608})
 : page
const source=html.split('<script>')[1].split('</script>')[0]
for(const width of [320,390,768,1280]){
 const elements={},memory={}
 function get(id){return elements[id]??={id,hidden:false,open:false,innerHTML:'',value:'',dataset:{},classList:{toggle(){}},
 addEventListener(){},setAttribute(){},removeAttribute(){},focus(){},appendChild(){},close(){this.open=false},showModal(){this.open=true}}}
 get('dataset').textContent=html.split('id="dataset" type="application/json">')[1].split('</script>')[0]
 const ctx={assert,console,width,URLSearchParams,localStorage:{getItem:k=>memory[k],setItem:(k,v)=>memory[k]=v},
 location:{hash:''},history:{replaceState(){},pushState(){}},
 document:{body:get('body'),documentElement:get('root'),getElementById:get,querySelectorAll:()=>[],querySelector:get,addEventListener(){}},
 window:{scrollY:0,scrollTo(){},addEventListener(){},matchMedia:q=>({matches:width<=parseInt(q.split(':')[1]),addEventListener(){}})}}
 vm.runInNewContext(source+';\n('+tests.toString()+')()',ctx,{timeout:10000})
}
function tests(){
 assert.equal(state.view,'home')
 assert.equal(($('picks').innerHTML.match(/<article/g)||[]).length,width<=625?3:6)
 assert.equal(($('directions').innerHTML.match(/data-topic=/g)||[]).length,6)
 assert.equal(perPage(),width<=890?5:10)
 assert.equal(compact,width<=890)
 view('all');page(pageCount)
 let anchor=pageRows[0]
 tablet.matches=!tablet.matches;layoutChanged()
 assert(pageRows.includes(anchor));assert.equal(compact,width>890)
 tablet.matches=!tablet.matches;layoutChanged()
 assert.equal(compact,width<=890)
 menu('edit');assert.equal(($('pins').innerHTML.match(/data-pin=/g)||[]).length,6)
 dismiss()
 for(const v of ['all','ways','focus','datasets','plan','updates']){
  if(v==='plan'&&!plans.length)continue
  view(v)
  let found=[]
  for(let p=1;p<=pageCount;p++){
   page(p);assert.equal(state.page,p);assert(pageRows.length<=perPage())
   found.push(...pageRows)
   if(isTools())for(const t of pageRows)assert($('results').innerHTML.includes(t.url))
  }
  assert.equal(new Set(found).size,current.length)
  if(v==='updates'){
   assert.deepEqual(found.map(x=>x.name),news)
   for(const t of found){
    assert(t.radar.date>=data.asof)
    toolDetails(t.name);assert($('sheet').innerHTML.includes(t.radar.source));dismiss()
   }
   assert.equal(readParams(stateHash(state)).view,'updates')
  }
  if(v==='all'){assert.equal(found.length,items.length);assert(csvText(current).includes(items[0].url))}
 }
 for(const g of groups){
  go({...defaultState('all'),group:g.id,page:999})
  assert.equal(current.length,byGroup.get(g.id).num);assert.equal(state.page,pageCount)
 }
 for(const key of Object.keys(modes)){
  go({...defaultState('all'),mode:key});assert(current.length>0&&current.every(t=>t.mode.includes(key)))
 }
 for(let [q,name] of [['MIDAS','OpenSeesPy'],['双目','OpenCV'],['pyOMA-2','pyOMA2'],['Vänersborg','瑞典钢桥监测']]){
  go({...defaultState('all'),query:q});assert(current.some(t=>t.name===name));assert(!stateHash(state).includes(q))
 }
 go({...defaultState('all'),query:'xyzyq123xyz'});assert.equal(current.length,0)
 const filt=readParams('#view=all&flag=pip,terms&page=2')
 assert(collect(filt).every(t=>t.pip&&t.terms))
 assert.equal(readParams(stateHash(filt)).page,2)
 for(let n of ['WNTR','PySensors']){record(n);setSaved(n,true);toolDetails(n);assert($('sheet').innerHTML.includes(byName.get(n).url))}
 view('saved');assert.equal(current.length,2);setSaved('WNTR',false);renderResults();assert.equal(current.length,1)
 view('recent');assert.equal(current[0].name,'PySensors')
 go(readParams('#view=ways&route=17'));assert($('sheet').innerHTML.includes(routes[16].method))
 for(const r of routes)assert(trial(r.tools.map(n=>byName.get(n)),r).includes(r.check))
 view('bridges')
 for(const s of studies){
  selectBridge(s.id,0);assert.notEqual(state.left,state.right)
  for(const part of ['base','channels','scope','full']){
   state.part=part;renderCompare()
   const doc=$('comparison').innerHTML
   assert(doc.includes(byName.get(s.name).url))
   if(part==='channels')assert(doc.includes(esc(s.sensors)))
   if(part==='scope')assert(doc.includes(esc(s.limit)))
  }
 }
 assert.equal(fieldTable().length,data.fieldRows.length+1);assert.equal(evidenceTable(studies).length,studies.length+1)
 assert.equal(readParams('#view=all&group=energy').group,'energy')
 assert.equal(readParams('#view=bridges&left=bogus').left,'galena')
 assert.equal(readParams('#view=__proto__').view,'home')
 for(let pair of ['topics','edit','filters','exports','notes','sheet','more'])menu(pair)
 console.log(width+' px · '+items.length+' catalogue links · '+studies.length+' comparisons · OK')
}
