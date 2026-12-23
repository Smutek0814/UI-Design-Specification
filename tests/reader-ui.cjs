const extra=`
:root{--ink:#18221e;--paper:#f8f9f5;--muted:#505e55;--accent:#134f43;--panel:#fff;--tint:#e2eee7;--line:#ccd4cd;color-scheme:light}
@media screen and (prefers-color-scheme:dark){
:root{--ink:#e0ece7;--paper:#161e1b;--muted:#bed0c7;--accent:#a4e4bb;--panel:#1e2824;--tint:#294038;--line:#475e54;color-scheme:dark}}
body{background:var(--paper);color:var(--ink)}
a{color:var(--accent)}
nav a{color:var(--ink)}
nav span,output{color:var(--muted)}
nav a[aria-current],nav a:hover{background:var(--tint);color:var(--accent);box-shadow:inset 3px 0 var(--accent)}
h1:after{background:var(--accent)}
h2,td,th{border-color:var(--line)}
h2{font:600 1.65rem/1.45 system-ui,sans-serif}
table{background:var(--panel)}
th{background:var(--tint)}
summary{color:var(--accent)}
input{display:block;box-sizing:border-box;width:100%;max-width:420px;border-radius:6px;border:1px solid var(--muted);font:inherit;color:inherit;background:var(--panel);padding:10px 12px}
:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.search{margin:0 4px 14px;font-size:.875rem}
.search output{display:block;font-size:.8125rem;margin:4px 0}
[hidden]{display:none!important}
article>details{padding:12px 0}
h2:focus{outline:none}
.table-wrap{max-width:100%;overflow:auto}
@media(max-width:580px){.table-wrap table{min-width:33rem;table-layout:auto}.table-wrap{padding-bottom:6px}h1{font-size:1.75rem}h2{font-size:1.35rem}}
@media print{.table-wrap{overflow:visible}.table-wrap table{min-width:0}h2,h3{break-after:avoid}article>a{display:none}}
`
const filter='<div class="search"><label>查找本页章节<input type="search" placeholder="输入标题或正文关键词"></label><output aria-live="polite"></output></div>'
function setup(){
 const heads=[...document.querySelectorAll('article h2')]
 const texts=heads.map(h=>{
  h.tabIndex=-1
  let s=h.textContent
  for(let n=h.nextElementSibling;n&&n.tagName!=='H2';n=n.nextElementSibling)s+=' '+n.textContent
  return s.toLowerCase()
 })
 const menus=[document.querySelector('nav'),document.querySelector('details')]
 for(const m of menus){
  const input=m.querySelector('input'),out=m.querySelector('output'),links=[...m.querySelectorAll('a')]
  function find(){
   const q=input.value.trim().toLowerCase()
   links.forEach((a,i)=>a.hidden=!texts[i].includes(q))
   out.textContent=q?'匹配 '+links.filter(a=>!a.hidden).length+' 个章节':''
  }
  input.oninput=find
  input.onkeydown=e=>{
    if(e.key==='Escape'){input.value='';find()}
    if(e.key==='Enter'&&!e.isComposing)links.find(a=>!a.hidden)?.click()
  }
  links.forEach((a,i)=>a.addEventListener('click',()=>{
    if(m.tagName==='DETAILS')m.open=false
    requestAnimationFrame(()=>heads[i].focus({preventScroll:true}))
  }))
 }
 document.querySelectorAll('table').forEach(t=>{
  const wrap=document.createElement('div')
  wrap.className='table-wrap'
  t.before(wrap);wrap.append(t)
  wrap.tabIndex=0;wrap.setAttribute('role','region')
  wrap.setAttribute('aria-label',t.querySelector('tr')?.innerText.trim().replace(/\s+/g,'、')+' 表格')
 })
 function update(){
  const i=heads.findLastIndex(h=>h.getBoundingClientRect().top<110)
  menus[0].querySelectorAll('a').forEach((a,n)=>n===i?a.setAttribute('aria-current','location'):a.removeAttribute('aria-current'))
 }
 addEventListener('scroll',update);update()
}
module.exports={extra,filter,script:'('+setup.toString()+')()'}
