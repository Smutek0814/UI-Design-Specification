const el = id => document.getElementById(id)
const names = {mochi:'Mochi Compose',lucian:'Lucian',miuix:'Miuix',galaxy:'Galaxy'}
const params = new URLSearchParams(location.search)
const groupLabels = {
  buttons:'按钮', cards:'卡片', charts:'图表', selection:'选择与开关',
  forms:'表单', inputs:'输入', loaders:'加载与进度', navigation:'导航',
  feedback:'状态反馈', tooltips:'提示', notifications:'通知', patterns:'纹理',
  'app-screens':'应用界面', 'commerce-pricing':'商品与定价', 'cursor-hover':'悬停反馈',
  'document-data-editing':'文档与数据编辑','hero-backgrounds':'主视觉与背景',
  'layout-schedule-design':'布局与日程','promos-rewards':'促销与奖励',
  'scroll-motion':'滚动动效',sections:'内容区块','sign-in-sign-up':'注册与登录',
  'site-builder-tools':'建站工具','social-proof':'用户评价','text-motion':'文字动效',
  'workflow-systems':'流程组件'
}
const aliases = {按钮:'button',加载:'load',开关:'switch',输入:'input',表单:'form',动画:'animated',卡片:'card',玻璃:'glass',进度:'progress',弹窗:'dialog',图表:'chart',菜单:'menu',提示:'tooltip',复选:'checkbox',单选:'radio',滑块:'slider',搜索:'search',导航:'nav',列表:'list'}
const platforms={web:'Web',compose:'Compose'}
const rows=[]
let current, revision=0, theme='light'
function groups(){
  const options=rows.filter(row=>!el('platform').value||row.platform===el('platform').value)
  el('group').replaceChildren(new Option('全部分类',''))
  for(const value of [...new Set(options.map(r=>r.group))].sort()){
    el('group').add(new Option(groupLabels[value]||value,value))
  }
}
function search(){
  el('list').setAttribute('aria-label','组件列表')
  const words=el('query').value.toLowerCase().trim().split(/\s+/)
  const results=rows.filter(row=>(!el('platform').value||row.platform===el('platform').value)
    &&(!el('group').value||row.group===el('group').value)
    &&words.every(word=>row.search.includes(word)||aliases[word]&&row.search.includes(aliases[word])))
  el('total').textContent=results.length+' 个结果'
  const buttons=results.map(row=>{
    const button=document.createElement('button')
    button.tabIndex=-1
    button.textContent=row.title
    button.title=row.name+' / '+row.path
    button.onclick=()=>select(row,button)
    button.setAttribute('aria-label',row.name+' '+row.title)
    return button
  })
  el('list').replaceChildren(...buttons)
  el('list').scrollTop=0
  if(results.length){
    const idx=Math.max(0,results.findIndex(r=>r.id===params.get('id')||r.path===params.get('file')))
    buttons[idx].click()
    el('list').scrollTop=buttons[idx].offsetTop-buttons[0].offsetTop
  }else{
    revision++
    current=null
    el('title').textContent='没有匹配的组件'
    el('stage').textContent='试试更短的关键词，或切换到全部平台。'
    el('summary').textContent=el('origin').textContent=''
    document.querySelector('.actions').hidden=true
  }
}
function select(row,button){
  document.querySelector('.actions').hidden=false
  const old=el('list').querySelector('[aria-pressed]')
  if(old){
    old.removeAttribute('aria-pressed')
    old.tabIndex=-1
  }
  button.tabIndex=0
  button.setAttribute('aria-pressed','true')
  current=row
  const url=new URL(location.href)
  url.searchParams.set('platform',row.platform)
  url.searchParams.set('id',row.id)
  url.searchParams.delete('file')
  if(el('query').value)url.searchParams.set('q',el('query').value)
  else url.searchParams.delete('q')
  if(location.protocol!=='file:'){
    url.searchParams.set('scope',el('platform').value)
    url.searchParams.set('group',el('group').value)
    history.replaceState(null,'',url)
  }
  el('title').textContent=row.title
  el('summary').textContent=row.description.replaceAll('`','')
  const license=document.createElement('a')
  license.href='components/'+row.source+'.txt'
  license.textContent='许可证'
  el('origin').replaceChildren(row.id+' · components/'+row.path+' · '+row.name+' · ',license)
  el('theme').hidden=row.platform==='compose'
  el('demo').textContent=row.path.endsWith('.md')?'用法':'预览'
  render(false)
}
function showCode(code){
  const pre=document.createElement('pre')
  pre.tabIndex=0
  pre.textContent=code
  el('stage').append(pre)
  el('copy').onclick=async ()=>{
    try{
      await navigator.clipboard.writeText(code)
      el('copy').textContent='已复制'
    }catch{
      const range=document.createRange()
      range.selectNodeContents(pre)
      getSelection().removeAllRanges()
      getSelection().addRange(range)
      el('copy').textContent='已选中，请复制'
    }
  }
}
async function render(source){
  const row=current
  const tick=++revision
  const native=row.platform==='compose'
  const stage=el('stage')
  el('demo').setAttribute('aria-pressed',!source)
  el('source').setAttribute('aria-pressed',source)
  el('copy').textContent='复制源码'
  el('copy').hidden=true
  el('theme').hidden=source||native
  stage.textContent='正在加载组件…'
  try{
    const files=await DesignUI.read(row.id)
    if(tick!==revision)return
    stage.replaceChildren()
    if(source){
      const menu=document.createElement('select')
      menu.ariaLabel='源码文件'
      const all={...files}
      if(!native){
        all['组件调用.js']="await DesignUI.mount(document.querySelector('#target'), '"+row.id+"', {theme:'"+theme+"'})"
        all['独立预览.html']=DesignUI.documentFor(row.id,files,{theme})
      }
      for(const path of Object.keys(all)){
        const label=path==='theme.css'?'配套样式 · CSS':path
        menu.add(new Option(label,path))
      }
      menu.onchange=()=>{
        stage.querySelector('pre')?.remove()
        el('copy').textContent='复制源码'
        showCode(all[menu.value])
      }
      el('copy').hidden=false
      stage.append(menu)
      menu.onchange()
    }else if(native){
      const code=files[row.path]
      const examples=Array.from(code.matchAll(/\x60\x60\x60(?:kotlin|kt)\s*\n([\s\S]*?)\x60\x60\x60/gi))
      const example=examples.find(m=>m[1].includes('('))||examples[0]
      if(example){
        el('copy').hidden=false
        showCode(example[1].trim())
        stage.lastChild.style.height='auto'
      }
      const info=document.createElement('details')
      const label=document.createElement('summary')
      label.textContent='用法与参数'
      info.open=!example
      const raw=document.createElement('pre')
      raw.textContent=code.replace(/<!--.*?-->/gs,'')
      info.append(label,raw)
      stage.append(info)
    }else{
      const host=document.createElement('div')
      host.style.height='clamp(320px,54vh,670px)'
      stage.append(host)
      await DesignUI.mount(host,row.id,{theme})
    }
  }catch(error){
    if(tick===revision)stage.textContent=error.message
  }
}
el('list').onkeydown=event=>{
  const button=event.target
  const next={ArrowDown:button.nextElementSibling,ArrowUp:button.previousElementSibling,
    Home:el('list').firstElementChild,End:el('list').lastElementChild}[event.key]
  if(!next)return
  event.preventDefault()
  next.focus()
  next.click()
}
el('theme').onclick=()=>{
  theme=theme==='light'?'dark':'light'
  el('theme').textContent=theme==='light'?'深色预览':'浅色预览'
  render(false)
}
DesignUI.ready.then(()=>{
  for(const entry of DesignUI.list()){
    const name=names[entry.source]
    const search=[entry.title,entry.tags,entry.group,groupLabels[entry.group],entry.path,entry.description,name,entry.id].join(' ').toLowerCase()
    rows.push({...entry,name,search})
  }
  el('platform').add(new Option('全部平台',''))
  for(const [key,label] of Object.entries(platforms)){
    el('platform').add(new Option(label+' · '+rows.filter(row=>row.platform===key).length,key))
  }
  el('query').value=params.get('q')||''
  el('platform').value=params.get('scope')??params.get('platform')??''
  el('platform').onchange=()=>{groups();search()}
  el('group').onchange=search
  el('query').oninput=search
  el('demo').onclick=()=>render(false)
  el('source').onclick=()=>render(true)
  groups()
  el('group').value=params.get('group')||''
  search()
}).catch(error=>{el('stage').textContent=error.message})
