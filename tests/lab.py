"""Run real browser scenarios and generate a coverage ledger. Does not touch product files."""
import os, json, tempfile, sys
from io import BytesIO
from PIL import Image, ImageChops
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
docs=root/'docs'
cache=Path(tempfile.gettempdir())/'ui-design-a11y-audit'
if (cache/'engines').exists(): os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH',str(cache/'engines'))
axe=Path(os.environ.get('AXE_JS',cache/'node_modules/axe-core/axe.min.js'))
out=docs/'evidence'
out.mkdir(exist_ok=True)
checks={}
def ok(name):
    assert name not in results
    results.append(name)
    print(engine,name,flush=True)
def size(width):
    page.set_viewport_size({'width':width,'height':844})
    page.evaluate("new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'), (page.url,width,page.evaluate('document.documentElement.scrollWidth'))
def focus(s):
    assert page.evaluate('s=>document.activeElement.matches(s)',s),(s,page.evaluate('document.activeElement.outerHTML.slice(0,140)'))
def go(path):
    page.goto((docs/path).as_uri())
    page.evaluate('document.fonts.ready')
def audit():
    if not page.evaluate('!!window.axe'):page.add_script_tag(path=str(axe))
    issues=page.evaluate("""async()=>{let r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}});return r.violations.map(v=>[v.id,v.nodes.slice(0,3).map(n=>[n.target,n.failureSummary])])}""")
    assert not issues,(page.url,issues)
def pixel_ratio(actual,expected):
    changed=1.0
    if actual.size==expected.size:
        diff=ImageChops.difference(actual,expected)
        r,g,b=diff.split()
        worst=ImageChops.lighter(ImageChops.lighter(r,g),b)
        changed=sum(worst.histogram()[17:])/(actual.width*actual.height)
    return changed

def run():
    press=page.keyboard.press
    for name in ['reading','panel','signal']:
        go('lab/'+name+'.html')
        for w in [320,390,640,768,1024,1440]:
            size(w)
            if engine=='Chrome' and w in (390,1440):
                device='mobile' if w==390 else 'wide'
                baseline=out/(name+'-'+device+'.png')
                capture=page.screenshot(full_page=True,animations='disabled')
                actual=Image.open(BytesIO(capture)).convert('RGB')
                expected=Image.open(baseline).convert('RGB')
                changed=pixel_ratio(actual,expected)
                if changed>.002:
                    candidate=out/('candidate-'+baseline.name)
                    candidate.write_bytes(capture)
                    raise AssertionError((candidate,actual.size,expected.size,changed))
                print('visual',baseline.name,round(changed*100,4),'%')
                if name=='signal' and w==390:
                    page.add_style_tag(content='main {visibility:hidden!important}')
                    altered=Image.open(BytesIO(page.screenshot(full_page=True))).convert('RGB')
                    assert pixel_ratio(actual,altered)>.002
                    go('lab/signal.html')
        size(320)
        page.evaluate('document.documentElement.style.fontSize="200%"')
        size(320)
        ok(name+' · 六档宽度与 320 宽根字号 200% 无页面横向溢出')
    go('lab/reading.html')
    size(390)
    assert page.evaluate("document.querySelector('img').naturalWidth>0")
    base=page.locator('.copy').evaluate('e=>parseFloat(getComputedStyle(e).fontSize)')
    page.click('#font');page.click('#night')
    assert page.locator('.copy').evaluate('e=>parseFloat(getComputedStyle(e).fontSize)')>base
    assert page.locator('html').get_attribute('class')=='night'
    size(320)
    if engine=='Chrome':audit()
    ok('阅读 · 图像载入、字号切换与夜间阅读')
    go('lab/panel.html');size(1280)
    for w in [280,390,550,640]:
        page.locator('#width').evaluate('(e,w)=>{e.value=w;e.dispatchEvent(new Event("input"))}',w)
        assert page.locator('#host').evaluate('e=>e.offsetWidth===e.scrollWidth+2') and page.locator('#host').bounding_box()['width']==w
    assert page.locator('#map button[tabindex="0"]').count()==1
    page.focus('#map button[tabindex="0"]');press('ArrowLeft');assert page.input_value('#date')=='86'
    press('ArrowDown');assert page.input_value('#date')=='87'
    press('Enter');focus('#heading')
    page.click('#back');focus('#map [aria-pressed=true]')
    press('Tab');focus('#date')
    page.select_option('#date','0');page.click('#show');page.click('#back');focus('#show')
    assert page.locator('#map button').first.get_attribute('aria-pressed')=='true'
    page.click('#theme')
    if engine=='Chrome':audit()
    ok('面板 · 四档独立宽度、单 Tab 入口、方向键、等价选择与返回')
    go('lab/signal.html');size(390)
    page.focus('#time');press('ArrowRight');assert page.inner_text('#stamp')=='00:25'
    page.fill('#label','测试标记');page.click('#add')
    assert page.locator('.row').count()==4
    page.fill('#label','测试标记');page.click('#add')
    assert page.locator('.row').count()==4 and '同名' in page.inner_text('#msg')
    size(1440);page.locator('.row button:last-child').nth(1).click()
    assert '测试标记' not in page.inner_text('#list')
    page.click('#undo');assert '测试标记' in page.inner_text('#list')
    page.locator('.row button:first-child').last.click();focus('#time');assert page.input_value('#time')=='43'
    if engine=='Chrome':audit()
    ok('标注 · 时间定位、添加、阻止重复、跨宽度保留、删除与撤销')
    page.emulate_media(color_scheme='dark')
    go('reference/components.html');size(1280)
    assert page.locator('html').evaluate("e=>e.classList.contains('dark')")
    for w in [280,640]:
        page.locator('.viewport').evaluate('(e,w)=>e.style.width=w+"px"',w)
        assert page.locator('main').evaluate('e=>e.scrollWidth<=e.offsetWidth')
        assert page.locator('main').evaluate('e=>getComputedStyle(e).paddingLeft')=='16px'
        dates=page.locator('.dates>div').evaluate_all('ns=>ns.map(e=>e.offsetTop)')
        assert (dates[0]==dates[1])==(w==640)
    ok('组件页 · 系统深色与独立窄容器布局')
    page.focus('#next');press('Enter');focus('#grid tbody tr:first-child input')
    press('Space');page.focus('#prev');press('Enter');focus('#grid tbody tr:first-child input')
    assert '1 项' in page.inner_text('#count')
    page.click('#uncheck');focus('#query')
    ok('分页 · 键盘往返焦点与跨页选择')
    page.fill('#start','2026-12-01');page.fill('#notes','保留草稿')
    page.focus('#denied');press('Space')
    fields=page.locator('section[aria-labelledby=settings] :is(input,button,select,textarea):not(#offline,#denied)')
    assert fields.count()==8 and fields.evaluate_all('ns=>ns.every(e=>e.disabled)')
    press('Space')
    assert fields.evaluate_all('ns=>ns.every(e=>!e.disabled)')
    assert page.input_value('#start')=='2026-12-01' and page.input_value('#notes')=='保留草稿'
    if engine=='Chrome':audit()
    ok('只读 · 8 项控件锁定和恢复，日期与草稿保留')
    go('reference/index.html');size(390);page.click('#item3');page.fill('#clock','9:13')
    size(1120);assert page.input_value('#clock')=='9:13'
    page.click('#save');page.wait_for_selector('form[aria-busy=false]')
    assert '09:13' in page.inner_text('#rows')
    ok('参考页 · 窄窗编辑、跨栏输入、保存与时间补零')
    assert not errors,errors
with sync_playwright() as pw:
    for engine,api,kwargs in [('Chrome',pw.chromium,{'channel':'chrome'}),('Firefox',pw.firefox,{}),('WebKit',pw.webkit,{})]:
        results=[];errors=[]
        browser=api.launch(**kwargs)
        page=browser.new_page(color_scheme='light')
        page.set_default_timeout(3500)
        page.on('pageerror',lambda e:errors.append(str(e)))
        try:run()
        finally:browser.close()
        checks[engine]={'version':browser.version,'passed':results}
assert len({tuple(v['passed']) for v in checks.values()})==1
(out/'engines.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),encoding='utf8')
