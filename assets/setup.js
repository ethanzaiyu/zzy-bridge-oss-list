'use strict'
// Only the public key and the password-encrypted private key leave this function.
async function makeAtlasProfile(password, webcrypto=globalThis.crypto) {
  const {subtle}=webcrypto
  const phrase=password.normalize('NFC')
  if (Array.from(phrase).length<12 || phrase.length>256 || phrase!==phrase.trim()) throw Error('phrase')
  const bytes=s=>new TextEncoder().encode(s)
  const random=n=>webcrypto.getRandomValues(new Uint8Array(n))
  const encode=b=>btoa(String.fromCharCode(...new Uint8Array(b)))
  const rsa={name:'RSA-OAEP',hash:'SHA-256'}, aes={name:'AES-GCM',length:256}
  const salt=random(20),iv=random(12),iterations=600000
  const pair=await subtle.generateKey({...rsa,modulusLength:3072,
    publicExponent:new Uint8Array([1,0,1])},true,['wrapKey','unwrapKey'])
  const source=await subtle.importKey('raw',bytes(phrase),'PBKDF2',false,['deriveKey'])
  const protector=await subtle.deriveKey({name:'PBKDF2',hash:'SHA-256',iterations,salt},source,aes,false,['wrapKey','unwrapKey'])
  const alg={name:'AES-GCM',iv,additionalData:bytes('BridgeAtlas/recipient/v1')}
  const wrapped=await subtle.wrapKey('pkcs8',pair.privateKey,protector,alg)
  // Exercise both halves before offering a configuration for publication.
  const restored=await subtle.unwrapKey('pkcs8',wrapped,protector,alg,rsa,false,['unwrapKey'])
  const sample=await subtle.generateKey(aes,true,['encrypt','decrypt'])
  const challenge=await subtle.wrapKey('raw',sample,pair.publicKey,{name:rsa.name})
  const answer=await subtle.unwrapKey('raw',challenge,restored,{name:rsa.name},aes,true,['decrypt'])
  if(encode(await subtle.exportKey('raw',sample))!==encode(await subtle.exportKey('raw',answer))) throw Error('roundtrip')
  return {public:encode(await subtle.exportKey('spki',pair.publicKey)),
    lock:{salt:encode(salt),iv:encode(iv),iterations,wrapped:encode(wrapped)}}
}

function startOwnerSetup(){
  const $=id=>document.getElementById(id)
  const one=$('first'), two=$('second'), eye=$('eye'), hint=$('hint'), next=$('create')
  const busy=on=>{one.disabled=two.disabled=next.disabled=eye.disabled=on}
  if(window.self!==window.top || !globalThis.isSecureContext || !globalThis.crypto?.subtle){
    hint.textContent='请直接在浏览器中用 HTTPS 打开设置页。'
    return
  }
  let payload='',download='',version=0
  function reveal(visible){
    one.type=two.type=visible?'text':'password'
    eye.textContent=visible?'隐藏':'显示'
    eye.setAttribute('aria-pressed',String(visible))
    eye.setAttribute('aria-label',eye.textContent+'两次输入的密码')
  }
  function clear(){
    version++
    reveal(false)
    one.value=two.value=hint.textContent=$('feedback').textContent=payload=''
    if(download)URL.revokeObjectURL(download)
    download=''
    $('publish').removeAttribute('href')
    $('download').removeAttribute('href')
    $('entry').hidden=false
    $('result').hidden=true
    busy(false)
    next.textContent='生成加密配置'
  }
  eye.addEventListener('click',()=>reveal(one.type==='password'))
  $('setup').addEventListener('input',()=>{hint.textContent=''})
  $('setup').addEventListener('submit',async e=>{
    e.preventDefault()
    if(next.disabled)return
    if(Array.from(one.value.normalize('NFC')).length<12 || one.value.trim()!==one.value){
      hint.textContent='至少输入 12 个字符，开头和结尾不能有空格。'
      one.focus()
      return
    }
    if(one.value!==two.value){
      hint.textContent='两次密码不一致，请重新确认。'
      two.value=''
      two.focus()
      return
    }
    const attempt=++version
    reveal(false)
    busy(true)
    hint.textContent=''
    next.textContent='正在本机生成并验证…'
    try{
      const task=makeAtlasProfile(one.value)
      one.value=two.value=''
      const profile=await task
      if(attempt!==version)return
      payload=JSON.stringify(profile)
      const github=new URL('https://github.com/ethanzaiyu/zzy-bridge-oss-list/new/main')
      github.searchParams.set('filename','data/atlas-access.json')
      github.searchParams.set('value',payload)
      $('publish').href=github.href
      download=URL.createObjectURL(new Blob([payload+'\n'],{type:'application/json'}))
      $('download').href=download
      $('entry').hidden=true
      $('result').hidden=false
      $('verified').focus()
    }catch{
      if(attempt!==version)return
      clear()
      hint.textContent='本机验证未通过，请在新版 Safari 或 Chrome 中重试。'
    }
  })
  $('copy').addEventListener('click',async()=>{
    if(!payload)return
    try{
      await navigator.clipboard.writeText(payload)
      $('feedback').textContent='已复制加密配置，可以粘贴到 GitHub 文件中。'
    }catch{$('feedback').textContent='无法复制，请下载配置文件。'}
  })
  $('reset').addEventListener('click',()=>{clear();one.focus()})
  window.addEventListener('pagehide',clear)
  clear()
}
if(typeof document!=='undefined')startOwnerSetup()
if(typeof module!=='undefined')module.exports=makeAtlasProfile
