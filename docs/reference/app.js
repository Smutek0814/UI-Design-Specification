const $=s=>document.querySelector(s), el=id=>document.getElementById(id)
const form=$('form'), modal=$('dialog'), clock=el('clock'), title=el('title'), save=el('save')
const params=new URLSearchParams(location.search)
let state=params.get('state'),failNext=state==='save',pending=false,edits=0,view=0,active=null,serial=6,scroll=0,lastField=clock
let tasks=['整理调研笔记','绘制图标草图','调整首页排版','阅读设计案例','检查手机布局','沿河散步'].map((text,i)=>({id:i+1,text,time:['08:30','10:00','11:30','14:00','16:30','18:00'][i],done:i<2}))
if(state==='empty')tasks=[]
const single=()=>document.body.clientWidth-parseFloat(getComputedStyle(document.body).paddingLeft)-parseFloat(getComputedStyle(document.body).paddingRight)<800
const btn=(text,fn,cls='')=>{const b=document.createElement('button');b.type='button';b.textContent=text;b.onclick=fn;b.className=cls;return b}
function resize(){
 const dest=single()?el('bottom'):$('.head')
 if(el('add').parentElement!==dest)dest.append(el('add'))
}
new ResizeObserver(resize).observe(document.body)
let timer
function tell(message){
 clearTimeout(timer);el('notice').textContent=message
 timer=setTimeout(()=>el('notice').textContent='',1800)
}
function theme(dark){
 document.documentElement.classList.toggle('dark',dark)
 el('theme').textContent=dark?'浅色模式':'深色模式'
}
theme(matchMedia('(prefers-color-scheme:dark)').matches)
el('theme').onclick=()=>theme(!document.documentElement.classList.contains('dark'))
function ask(message,actions,drawer=false){
 modal.classList.toggle('drawer',drawer)
 el('question').textContent=message
 el('choices').replaceChildren(...actions.map(([label,fn,style])=>btn(label,()=>{modal.close();fn()},style)))
 modal.showModal()
 $('#choices button').focus()
}
function guard(fn){
 if(pending)return
 if(active&&(title.value!==active.text||clock.value!==active.time)){
  const restore=()=>lastField.focus()
  modal.oncancel=()=>requestAnimationFrame(restore)
  ask('放弃未保存的修改？',[['继续编辑',restore,'secondary'],['放弃修改',fn,'primary']])
 }else fn()
}
modal.addEventListener('close',()=>{if(!modal.open)modal.oncancel=null})
const views=['全部任务','待完成','已完成']
function filter(i){
 guard(()=>{view=i;closeEdit();render();(single()||!el('side').offsetWidth?el('open'):$('#side [aria-pressed=true]')).focus()})
}
el('open').onclick=()=>ask('任务视图',[...views.map((name,i)=>[name,()=>filter(i),'nav']),['关闭',()=>{},'secondary']],true)
function closeEdit(){
 active=null;form.hidden=true;el('empty').hidden=false;$('main').classList.remove('editing')
}
function back(){
 const id=active?.id;closeEdit();render()
 if(single())window.scrollTo(0,scroll)
 const origin=el('item'+id)||el('add');origin.focus({preventScroll:true});const box=origin.getBoundingClientRect();if(box.top<0||box.bottom>innerHeight-el('bottom').offsetHeight)origin.scrollIntoView({block:'center'})
}
el('back').onclick=()=>guard(back)
function openEdit(t){
 guard(()=>{
  if(!active)scroll=window.scrollY
  active=t||{id:0,text:'',time:'',done:false}
  $('form h2').textContent=t?'编辑任务':'新建任务'
  title.value=active.text;clock.value=active.time;el('picker').value=active.time
  for(const x of [clock,title])error(x,'')
  el('fail').textContent='';form.hidden=false;el('empty').hidden=true;$('main').classList.add('editing')
  render();lastField=t?clock:title;lastField.focus()
 })
}
el('add').onclick=()=>openEdit()
function neighbor(visible,t){
 const i=visible.indexOf(t)
 return visible[i+1]||visible[i-1]
}
function matchesView(t){return view===0||t.done===(view===2)}
function more(t){
 ask('任务操作',[['编辑',()=>openEdit(t),'secondary'],['删除',()=>guard(()=>ask('删除这项任务？',[['取消',()=>{},'secondary'],['删除任务',()=>{
  const next=neighbor(tasks.filter(matchesView),t)
  tasks=tasks.filter(x=>x!==t);closeEdit();render()
  ;(el('item'+next?.id)||el('add')).focus();tell('任务已删除')
 },'primary']])),'secondary'],['取消',()=>{}]])
}
function render(){
 const side=el('side'),rows=el('rows'),k=tasks.filter(t=>t.done).length
 side.innerHTML='<div class="brand"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M20 13V21H3V4H12M8 11L12 15L22 3"/></svg>计划清单</div>'
 views.forEach((name,i)=>{const b=btn(name,()=>filter(i));b.setAttribute('aria-pressed',i===view);side.append(b)})
 const visible=tasks.filter(matchesView)
 el('progress').textContent=tasks.length?views[view]+' '+visible.length+' 项　·　全部任务已完成 '+k+' / '+tasks.length:'暂无任务'
 el('progress').style.setProperty('--pct',(tasks.length?k/tasks.length*100:0)+'%')
 rows.replaceChildren()
 const retry=()=>{state='';render();(rows.querySelector('button')||el('add')).focus()}
 if(state==='loading'){
  rows.innerHTML='<p role="status">正在加载任务</p>'+ '<div class="row" aria-hidden="true"><span style="height:44px;background:var(--line);width:75%"></span></div>'.repeat(3)
  return
 }
 if(state==='error'){rows.append('暂时无法读取任务 ',btn('重试',retry));return}
 if(state==='refresh')rows.append('刷新失败，仍显示上次的任务 ',btn('重新刷新',retry))

 if(!tasks.length)rows.append('今天还没有任务')
 else if(!visible.length)rows.append('没有符合条件的任务 ',btn('清除筛选',()=>filter(0)))
 for(const t of visible){
  const row=document.createElement('div');row.className='row'
  row.innerHTML='<label class="check"><input type="checkbox"></label><div class="item"></div>'
  const c=row.querySelector('input')
  c.checked=t.done;c.setAttribute('aria-label','完成 '+t.text)
  c.onchange=()=>{
   const checked=c.checked
   c.checked=t.done
   const commit=()=>{
    t.done=checked
    if(view&&active===t)closeEdit()
    const target=view?neighbor(visible,t):t
    render()
    ;(el('item'+target?.id)?.closest('.row').querySelector('input')||$('#rows button')||el('add')).focus()
    tell(t.done?'已完成':'已恢复待办')
   }
   if(view&&active===t)guard(commit)
   else commit()
  }
  const b=btn(t.text,()=>openEdit(t));b.id='item'+t.id
  if(t===active)b.setAttribute('aria-current','true')
  const time=document.createElement('time');time.textContent=t.time
  row.querySelector('.item').append(b,time)
  const menu=btn('',()=>more(t));menu.dataset.tip='更多操作';menu.setAttribute('aria-label','更多操作 '+t.text)
  menu.innerHTML='<svg viewBox="0 0 20 20" aria-hidden="true"><path stroke-linecap="round" stroke-width="3" d="M4 10h.01M10 10h.01M16 10h.01"/></svg>'
  row.append(menu);rows.append(row)
 }
}
function error(input,message){
 el(input.id+'Error').textContent=message
 input.setAttribute('aria-invalid',!!message)
}
function valid(v){return /^([01]?\d|2[0-3]):[0-5]\d$/.test(v)}
function checkTime(){
 if(valid(clock.value)){clock.value=clock.value.padStart(5,'0');el('picker').value=clock.value;error(clock,'');return true}
 error(clock,clock.value?'请输入 00:00 到 23:59 之间的时间，例如 09:05':'请选择开始时间');return false
}
for(const f of [clock,title])f.onfocus=()=>lastField=f
clock.onblur=()=>{if(clock.value)checkTime()}
clock.oninput=()=>{if(valid(clock.value))error(clock,'')}
title.oninput=()=>{if(title.value.trim())error(title,'')}
el('picker').onchange=e=>{if(e.target.value){clock.value=e.target.value;checkTime()}}
form.onsubmit=e=>{
 e.preventDefault()
 if(pending)return
 const validTime=checkTime()
 if(!title.value.trim()){error(title,'请输入任务标题');title.focus();return}
 if(!validTime){clock.focus();return}
 pending=true;edits++;form.dataset.attempts=edits
 el('fail').textContent='';save.textContent='正在保存…';save.setAttribute('aria-disabled','true');form.setAttribute('aria-busy','true')
 title.readOnly=clock.readOnly=el('picker').disabled=true
 tell('正在保存…')
 setTimeout(()=>{
  pending=false;title.readOnly=clock.readOnly=el('picker').disabled=false
  save.removeAttribute('aria-disabled');form.setAttribute('aria-busy','false');save.textContent='保存任务'
  if(failNext){failNext=false;el('notice').textContent='';el('fail').textContent='时间未保存，请重试';save.focus();return}
  if(!active.id){active.id=++serial;tasks.push(active);view=0;state=''}
  active.time=clock.value;active.text=title.value.trim();title.value=active.text
  tasks.sort((a,b)=>a.time.localeCompare(b.time))
  if(single())back()
  else{render();$('form h2').textContent='编辑任务';lastField.focus()}
  tell('任务已保存')
 },500)
}
resize();render()
if(state==='loading')setTimeout(()=>{state='';render()},2000)
