const reader=require('./reader-ui.cjs')
const fs=require('fs')
const {marked}=require(process.env.MARKED_DIR||process.env.TEMP+'/ui-design-a11y-audit/node_modules/marked')
const css=`
*{box-sizing:border-box}html{scroll-padding-top:24px}body{margin:0;background:#f8f7f4;color:#1b1c1e;font:16px/1.8 system-ui,"Microsoft YaHei",sans-serif;overflow-wrap:anywhere}
a{color:#953f20;text-underline-offset:4px}main{margin:auto;max-width:1270px;padding:0 36px;display:grid;grid-template-columns:230px minmax(0,1fr);gap:48px}
nav{position:sticky;top:0;align-self:start;max-height:100vh;overflow:auto;padding:36px 8px 48px 0}
nav a{display:block;text-decoration:none;color:inherit;font-size:14px;padding:6px 10px}nav a[aria-current],nav a:hover{color:#953f20;background:#eeeae1;box-shadow:inset 3px 0 #a34b25}
nav span{display:inline-block;font:13px Georgia;width:32px;color:#666}
article{min-width:0;padding:44px 0 100px}h1,h2{font:600 42px/1.35 Georgia,"Songti SC",SimSun,serif;margin:0 0 20px}h1:after{display:block;content:"";width:24px;height:3px;background:#a34b25;margin-top:8px}h2{font-size:30px;margin-top:52px;border-top:1px solid #d6d1c8;padding-top:30px}h3{margin-top:32px}
table{width:100%;border-collapse:collapse;font-size:14px;line-height:1.7;background:white}th,td{text-align:left;padding:12px;vertical-align:top;border-bottom:1px solid #dfdcd4}th{background:#edeae3}td:first-child{min-width:104px}li{margin:8px 0}code{font-size:.92em}pre{white-space:pre-wrap}i{display:inline-block;width:16px;height:16px;margin-right:6px;vertical-align:middle;border:1px solid #888;border-radius:4px}details{display:none}
@media(max-width:850px){main{display:block;padding:0 16px}article{padding-top:24px}nav{display:none}details{display:block;margin-top:20px}summary{cursor:pointer;color:#953f20}details a{display:inline-block;padding:8px}details span{display:none}h1{font-size:32px}h2{font-size:24px}th,td{padding:7px;font-size:13px}td:first-child{min-width:0}table{table-layout:fixed}}
@media print{main{display:block;padding:0}nav,details{display:none}tr,h2,h3{break-inside:avoid}h2,h3{break-after:avoid}body{background:white}}
`
const files=['个人UI设计规范','验收记录','跨项目审查','Web示例库','外部设计案例','项目接入','视觉设计方法','AI接入','交付验收']
for(const file of files){
 const md=fs.readFileSync('docs/'+file+'.md','utf8')
 const sections=[...md.matchAll(/^## (.+)$/gm)].map(m=>m[1])
 const menu=sections.map((s,i)=>'<a href="#'+s+'"><span>'+String(i+1).padStart(2,'0')+'</span>'+s+'</a>').join('')
 let html=marked.parse(md.replace(/^\[适用范围\].+$/m,'')).replace(/<h2>([^<]+)<\/h2>/g,'<h2 id="$1">$1</h2>').replace(/<td>(#[A-F0-9]{6})<\/td>/g,'<td><i style="background:$1"></i>$1</td>').replaceAll('./验收记录.md','./验收记录.html')
 for(const target of files)html=html.replaceAll('./'+target+'.md','./'+target+'.html')
 fs.writeFileSync('docs/'+file+'.html','<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+file+'</title><style>'+css+reader.extra+'</style><main><nav aria-label="目录">'+reader.filter+menu+'</nav><article><a href="./个人UI设计规范.html">通用规范</a>　<a href="./index.html">设计工作台</a>　<a href="./'+file+'.md">Markdown 原文</a><details><summary>章节目录</summary>'+reader.filter+menu+'</details><br>'+html+'</article></main><script>'+reader.script+'</script></html>')
}
