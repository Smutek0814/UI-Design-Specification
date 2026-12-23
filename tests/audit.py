"""Read only sibling project sources. Do not execute their scripts or load remote assets."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json, re
base=Path(__file__).resolve().parents[2]
blog=next(base.glob('*_Website'))/'src'
orbit=base/'Orbit'
ios=base/'StudyTrack/iOS/StudyTrack'
android=base/'StudyTrack/Android/app/src/main/java/com/repea/studytrack/ui/components'
def read(path):return path.read_text(encoding='utf-8-sig')
print('iOS',re.findall(r'Tab\("([^"]+)"',read(ios/'App/RootView.swift')))
print('Android',re.findall(r'Screen\.(\w+)',read(android/'BottomNavigationBar.kt').split('val navBackStackEntry')[0]))
layout=read(blog/'layouts/BaseLayout.astro')
assert layout.index('styles/global.css')<layout.index('styles/atlas.css')
def lum(rgb):
 return .05+sum(a*(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for a,v in zip([.2126,.7152,.0722],[x/255 for x in rgb]))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome')
 p=b.new_page()
 p.route('**/*',lambda r:r.abort())
 p.set_content('<button>示例</button><button class="copy-code-button">复制</button>')
 for f in ['global.css','atlas.css']:
  p.add_style_tag(content=re.sub(r'@import[^;]+;','',read(blog/'styles'/f)))
 p.keyboard.press('Tab')
 for bg in ['--bg','--surface']:
  for fg in ['--focus-ring','--brand']:
   colors=p.evaluate("""([bg,fg])=>{
     const css=getComputedStyle(document.documentElement), c=document.createElement('canvas').getContext('2d')
     return [bg,fg].map(key=>{
       const color=css.getPropertyValue(key).trim()
       c.fillStyle=color;c.fillRect(0,0,1,1)
       return [color,Array.from(c.getImageData(0,0,1,1).data).slice(0,3)]
     })
   }""",[bg,fg])
   a,c=[lum(rgb) for _,rgb in colors]
   print(colors,round(max(a,c)/min(a,c),2))
 print('outline',p.locator('button').first.evaluate("b=>getComputedStyle(b).outline"))
 p.keyboard.press('Tab')
 print('copy',p.locator('.copy-code-button').evaluate("b=>getComputedStyle(b).outline"))
 # Run a local override in the isolated fixture, never in the blog.
 colors=[]
 for mode in ['original','candidate']:
  if mode=='candidate':
   p.add_style_tag(content='.copy-code-button:focus-visible{outline-color:var(--brand)}')
  for bg in ['--bg','--surface']:
   pair=p.locator('.copy-code-button').evaluate("""(button,bg)=>{
    const c=document.createElement('canvas').getContext('2d')
    return [getComputedStyle(document.documentElement).getPropertyValue(bg),getComputedStyle(button).outlineColor].map(color=>{
      c.fillStyle=color;c.fillRect(0,0,1,1)
      return Array.from(c.getImageData(0,0,1,1).data).slice(0,3)
    })
   }""",bg)
   a,c=map(lum,pair)
   colors.append([mode,bg,round(max(a,c)/min(a,c),2)])
 print('copy A/B',colors)
 assert all(x[2]>=3 for x in colors[2:])
 p.set_content('<div class="orbit-dashboard"><div class="orbit-heat-cell" tabindex="0" role="button"></div></div>')
 p.add_style_tag(content=read(orbit/'styles.css'))
 print('isolated heat cell',p.locator('.orbit-heat-cell').bounding_box())
 assert 'cellEl.tabIndex = 0' in read(orbit/'src/dashboard/view.ts').split('private renderHeatCell(')[1].split('private ')[0]
 p.set_content('<div class="orbit-dashboard">'+('<div class="orbit-heat-cell" tabindex="0" role="button"></div>'*98)+'</div><button id="after">结束</button>')
 p.add_style_tag(content=read(orbit/'styles.css'))
 p.focus('.orbit-heat-cell')
 for steps in range(1,100):
  p.keyboard.press('Tab')
  if p.evaluate('document.activeElement.id==="after"'):break
 assert steps==98
 p.unroute('**/*')
 p.goto((Path(__file__).resolve().parents[1]/'docs/lab/panel.html').as_uri())
 p.focus('#map [tabindex="0"]');p.keyboard.press('Tab')
 assert p.evaluate('document.activeElement.id==="date"')
 print('Tab steps from first active cell to exit, fixture vs prototype',steps,1)
 (Path(__file__).resolve().parents[1]/'docs/evidence/isolated.json').write_text(json.dumps({'copyButton':colors,'tabSteps':[steps,1]},indent=2),encoding='utf8')
 b.close()
