'use strict'
// Standard web-crypto envelope: only an RSA public key is needed to seal a new build.
// Run "node scripts/lock.cjs init" with a NEW access phrase on stdin to rotate.
const assert=require('node:assert/strict')
const {webcrypto,createHash,createPublicKey}=require('node:crypto')
const makeProfile=require('../assets/setup.js')
const {subtle}=webcrypto
const fs=require('node:fs')
const path=require('node:path')
const vm=require('node:vm')
const dir=path.join(__dirname,'../assets')
const file=k=>path.join(dir,k)
const read=k=>fs.readFileSync(file(k),'utf8').replace(/\r\n/g,'\n')
const b64=b=>Buffer.from(b).toString('base64')
const un64=b=>Buffer.from(b,'base64')
const random=n=>webcrypto.getRandomValues(new Uint8Array(n))
const asBytes=x=>new TextEncoder().encode(x)
const digest=x=>createHash('sha256').update(x).digest('base64')
const rsa={name:'RSA-OAEP',hash:'SHA-256'}
const aes={name:'AES-GCM',length:256}
const setup=password=>makeProfile(password,webcrypto)

function validate(profile){
  function keys(obj,list){assert.deepEqual(Object.keys(obj).sort(),list.sort())}
  function bytes(str,min,max=min){
    assert(typeof str==='string' && str.length<=4096)
    const out=un64(str)
    assert(out.length>=min && out.length<=max && b64(out)===str)
    return out
  }
  keys(profile,['public','lock'])
  const l=profile.lock
  keys(l,['iterations','salt','iv','wrapped'])
  assert.equal(l.iterations,600000)
  bytes(l.iv,12)
  bytes(l.salt,20)
  bytes(l.wrapped,1700,2000)
  const pub=bytes(profile.public,422)
  const type={format:'der',type:'spki'}
  const pk=createPublicKey({...type,key:pub})
  assert.equal(pk.asymmetricKeyType,'rsa')
  assert.equal(pk.asymmetricKeyDetails.modulusLength,3072)
  assert.equal(pk.asymmetricKeyDetails.publicExponent,65537n)
  assert(pk.export(type).equals(pub))
}

function pending(){
  const content=`<section id="awaiting">
<h1>图谱访问密码设置中</h1>
<p>交互图谱暂未开放。你仍可在公开仓库按研究方向查找工具和数据集。</p>
<a id="open" style="display:grid;place-items:center;text-decoration:none" href="https://github.com/ethanzaiyu/zzy-bridge-oss-list#目录">浏览公开清单 ↗</a>
<small>仓库所有者可在<a style="color:var(--accent)" href="./setup.html?v=2">设置页</a>创建访问密码</small>
</section>
</main>
</body>
</html>`
  return read('lock.html').split('<section>')[0].replace('@@ART@@',()=>read('small.svg').trim()).replace('@@HASHES@@',"'none'")+content+'\n'
}

async function seal(plain,settings){
  const recipient=await subtle.importKey('spki',un64(settings.public),rsa,false,['wrapKey'])
  const key=await subtle.generateKey(aes,true,['encrypt','decrypt'])
  const iv=random(12)
  const alg={name:'AES-GCM',iv,additionalData:asBytes('BridgeAtlas/page/v1')}
  const data=await subtle.encrypt(alg,key,asBytes(plain))
  assert(new TextDecoder().decode(await subtle.decrypt(alg,key,data))===plain)
  const wrapped=await subtle.wrapKey('raw',key,recipient,{name:'RSA-OAEP'})
  return {v:1,lock:settings.lock,box:{key:b64(wrapped),iv:b64(iv),data:b64(data)}}
}

function client(){
  const ctx={crypto:webcrypto,TextDecoder,TextEncoder,atob,Uint8Array}
  vm.createContext(ctx)
  vm.runInContext(read('lock-client.js'),ctx)
  return ctx.openAtlas
}

function html(plain,packet) {
  const script=read('lock-client.js')
  const app=plain.match(/<script>([\s\S]+?)<\/script>/)[1]
  const hashes=[script,app].map(s=>"'sha256-"+digest(s)+"'").join(' ')
  const sub={HASHES:hashes,BOX:JSON.stringify(packet),ART:read('small.svg').trim(),CLIENT:script}
  return read('lock.html').replace(/@@([A-Z]+)@@/g,(_,k)=>sub[k]).trim()+'\n'
}

async function tests(){
  await assert.rejects(setup(''),/empty password/)
  const code=b64(random(24)),profile=await setup(code),open=client()
  const sample='<script>/* sample */</script>内部回归测试'
  validate(profile)
  assert.throws(()=>validate({...profile,password:'test'}))
  assert.throws(()=>validate({...profile,lock:{...profile.lock,iterations:1}}))
  assert.throws(()=>validate({...profile,public:profile.public+'#'}))
  const one=await seal(sample,profile),two=await seal(sample+' updated',profile)
  assert.equal(await open(one,code),sample)
  assert.equal(await open(two,code),sample+' updated')
  await assert.rejects(open(one,code+'x'))
  const changed=un64(two.box.data)
  changed[3]^=1
  two.box.data=b64(changed)
  await assert.rejects(open(two,code))
  assert(!JSON.stringify(profile).includes(code))
  console.log('OK. Fresh and repeated builds, invalid passphrase and altered payload.')
}

async function main(){
  const op=process.argv[2]
  if(op==='test')return tests()
  const input=fs.readFileSync(0,'utf8')
  if(op==='init'){
    const password=input.replace(/\r?\n$/,'')
    const profile=await setup(password)
    const packet=await seal('Bridge Atlas',profile)
    assert.equal(await client()(packet,password),'Bridge Atlas')
    fs.writeFileSync(file('lock.json'),JSON.stringify(profile,null,2)+'\n')
    return
  }
  if(op==='apply'){
    try{
      if(Buffer.byteLength(input)>8192)throw Error()
      const incoming=JSON.parse(input)
      validate(incoming)
      fs.writeFileSync(file('lock.json'),JSON.stringify(incoming,null,2)+'\n')
      return
    }catch{throw Error('Invalid atlas-access.json. Regenerate on the setup page.')}
  }
  const settings=JSON.parse(read('lock.json'))
  if(op==='seal'){
    assert(input.includes('id="dataset"') && input.includes('id="app"'))
    if(settings?.state==='pending' && Object.keys(settings).length===1){
      process.stdout.write(pending())
      return
    }
    validate(settings)
    process.stdout.write(html(input,await seal(input,settings)))
    return
  }
  throw new Error('Expected init, apply, seal or test')
}
if(require.main===module)main().catch(e=>{console.error(e.message);process.exitCode=1})
module.exports={client,html,seal}
