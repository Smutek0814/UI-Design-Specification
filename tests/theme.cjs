// Only the optional Web profile owns these colors. Native and host projects supply their own mapping.
const fs = require('fs')
const dir = 'docs/reference/'
const {color} = JSON.parse(fs.readFileSync(dir+'tokens.json','utf8'))
const roles=Object.values(color)
if(new Set(roles.map(r=>r.css)).size!==roles.length)throw Error('重复的颜色变量')
const output=['light','dark'].map(theme=>{
  const lines=roles.map(r=>{
    if(!/^--[A-Za-z-]+$/.test(r.css)||!/^#[0-9a-f]{6}$/i.test(r[theme]))throw Error('颜色映射无效')
    return '  '+r.css+': '+r[theme]+';'
  })
  return (theme==='light'?':root':':root.dark')+' {\n'+lines.join('\n')+'\n  color-scheme: '+theme+';\n}\n'
}).join('')
if(process.argv.includes('--check')){
 if(fs.readFileSync(dir+'colors.css','utf8').replaceAll('\r\n','\n')!==output)throw Error('请执行 node tests/theme.cjs')
}else fs.writeFileSync(dir+'colors.css',output)
