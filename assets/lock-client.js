'use strict'
// Web Crypto only. The passphrase and decrypted keys live in memory for one unlock.
async function openAtlas(envelope, password) {
  const cryptoAPI = globalThis.crypto.subtle
  const bytes = value => Uint8Array.from(atob(value), c => c.charCodeAt(0))
  const utf8 = new TextEncoder()
  const {lock, box} = envelope
  if (envelope.v !== 1 || lock.iterations !== 600000) throw new Error('format')
  const material = await cryptoAPI.importKey('raw',utf8.encode(password.normalize('NFC')),'PBKDF2',false,['deriveKey'])
  const protector = await cryptoAPI.deriveKey(
    {name:'PBKDF2',hash:'SHA-256',salt:bytes(lock.salt),iterations:lock.iterations},
    material, {name:'AES-GCM',length:256}, false,['unwrapKey'])
  const recipient = await cryptoAPI.unwrapKey('pkcs8',bytes(lock.wrapped),protector,
    {name:'AES-GCM',iv:bytes(lock.iv),additionalData:utf8.encode('BridgeAtlas/recipient/v1')},
    {name:'RSA-OAEP',hash:'SHA-256'},false,['unwrapKey'])
  const key = await cryptoAPI.unwrapKey('raw',bytes(box.key),recipient,{name:'RSA-OAEP'},
    {name:'AES-GCM',length:256},false,['decrypt'])
  const plain = await cryptoAPI.decrypt({name:'AES-GCM',iv:bytes(box.iv),
    additionalData:utf8.encode('BridgeAtlas/page/v1')},key,bytes(box.data))
  return new TextDecoder('utf-8',{fatal:true}).decode(plain)
}

function showAtlas(html) {
  const page = new DOMParser().parseFromString(html,'text/html')
  const entries = page.querySelectorAll('script:not([type="application/json"])')
  const root = page.getElementById('app')
  if (entries.length !== 1 || entries[0].src || !root || !page.getElementById('dataset')) throw new Error('page')
  const js = entries[0].textContent
  entries[0].remove()
  page.querySelectorAll('noscript').forEach(e=>e.remove())
  document.documentElement.lang = page.documentElement.lang
  document.head.replaceChildren(...Array.from(page.head.childNodes))
  document.body.replaceChildren(...Array.from(page.body.childNodes))
  const boot = document.createElement('script')
  boot.textContent = js
  document.body.appendChild(boot)
  if (document.getElementById('app').hidden) {
    document.body.textContent = '载入图谱失败。请刷新后重试。'
    return
  }
  const button = document.getElementById('lockAtlas')
  button.hidden = false
  button.addEventListener('click',()=>{
    document.body.replaceChildren()
    location.reload()
  })
  window.addEventListener('pageshow',e=>{if(e.persisted)location.reload()})
  window.addEventListener('pagehide',()=>{document.body.replaceChildren()},{once:true})
}

function startGate() {
  const byId = k=>document.getElementById(k)
  const form=byId('unlock'), field=byId('pass'), submit=byId('open'), eye=byId('reveal'), msg=byId('hint')
  if (!globalThis.crypto?.subtle || !globalThis.isSecureContext) {
    msg.textContent='请在支持 Web Crypto 的浏览器中，通过 HTTPS 打开图谱。'
    return
  }
  const envelope=JSON.parse(byId('sealed').textContent)
  function visible(on) {
    field.type=on?'text':'password'
    eye.setAttribute('aria-pressed',String(on))
    eye.textContent=on?'隐藏':'显示'
    eye.setAttribute('aria-label',eye.textContent+'访问密码')
  }
  eye.addEventListener('click',()=>{visible(field.type==='password');field.focus()})
  field.addEventListener('input',()=>{field.removeAttribute('aria-invalid');msg.textContent=''})
  form.addEventListener('submit',async e=>{
    e.preventDefault()
    if(submit.disabled)return
    if(!field.value){msg.textContent='请输入访问密码。';field.focus();return}
    visible(false)
    submit.disabled=field.disabled=eye.disabled=true
    submit.textContent='正在解锁…'
    msg.textContent=''
    let html
    try {
      const pending=openAtlas(envelope,field.value)
      field.value=''
      html=await pending
    } catch {
      field.value=''
      field.setAttribute('aria-invalid','true')
      msg.textContent='未能解锁。请检查密码，注意大小写。'
      submit.disabled=field.disabled=eye.disabled=false
      submit.textContent='打开图谱'
      field.focus()
      return
    }
    showAtlas(html)
  })
  field.disabled=submit.disabled=eye.disabled=false
}

if (typeof document !== 'undefined') startGate()
