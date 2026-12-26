const fs = require('node:fs')
const {marked} = require('marked')
const pages = ['个人UI设计规范','视觉设计方法','外部设计案例','组件选型','components']
const labels = ['设计规范','视觉方法','设计案例','组件选型','组件库']
const routes = ['index','视觉设计方法','外部设计案例','组件选型','components']
function layout(i,body,aside,scripts=''){
  const nav = labels.map((label,k)=>`<a href="${routes[k]}.html" ${i===k?'aria-current="page"':''}>${label}</a>`).join('')
  return `<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${labels[i]} · UI 设计规范</title><link rel="stylesheet" href="style.css">
<header><a class="brand" href="index.html"><b aria-hidden="true">◩</b> UI 设计规范</a><nav>${nav}</nav></header>
<main>${aside}<article>${body}</article></main>${scripts}</html>`
}
pages.forEach((name,i)=>{
  if(i===4)return
  let toc=''
  let count=0
  const md=fs.readFileSync('docs/'+name+'.md','utf8').replaceAll('./个人UI设计规范.md','./index.html').replaceAll('../components/compose/README.md','./components.html?platform=compose').replaceAll('.md)', '.html)')
  const html=marked.parse(md).replace(/<h2>(.*?)<\/h2>/g,(_,title)=>{
    const id='part-'+(++count)
    toc+=`<a href="#${id}">${title}</a>`
    return `<h2 id="${id}">${title}</h2>`
  }).replaceAll('<table>','<div class="table"><table>').replaceAll('</table>','</table></div>')
  const examples=html.includes('data-ui=') ?
    '<script src="components/index.js"></script><script src="usage.js"></script>' : ''
  const content=layout(i,html,`<aside><details open><summary>本页目录</summary>${toc}</details></aside>`,
    '<script>if(matchMedia("(max-width:800px)").matches)document.querySelector("details").open=false</script>'+examples)
  fs.writeFileSync('docs/'+routes[i]+'.html',content)
  if(!i)fs.writeFileSync('docs/'+name+'.html',content)
})
fs.writeFileSync('docs/components.html',layout(4,`
<h1 id="title">组件库</h1>
<div class="actions"><button id="demo">预览</button><button id="source">源码</button><button id="copy">复制源码</button><button id="theme">深色预览</button></div>
<section id="stage" aria-live="polite"></section>
<p id="summary"></p><p id="origin"></p>
<a href="组件选型.html">查看选型与适配规则 →</a>`,
`<aside class="library"><label>搜索组件<input id="query" type="search" placeholder="按钮、switch、glass…"></label>
<select id="platform" aria-label="平台"></select><select id="group" aria-label="分类"></select>
<small id="total"></small><div id="list"></div></aside>`,
['components/index','library'].map(s=>'<script src="'+s+'.js"></script>').join('')))
