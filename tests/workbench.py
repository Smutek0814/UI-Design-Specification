from pathlib import Path
from urllib.parse import unquote,urlsplit
import tempfile,os
from playwright.sync_api import sync_playwright
d=Path(__file__).resolve().parents[1]/'docs'
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='chrome')
    p=b.new_page()
    p.set_default_timeout(3500)
    errors=[]
    p.on("pageerror",lambda e:errors.append(str(e)))
    p.goto((d/'index.html').as_uri())
    for width in [320,390,768,920,1024,1440]:
        p.set_viewport_size(dict(width=width,height=860))
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    for i in [1,2,0]:
        p.locator('.caption button').nth(i).click()
        p.wait_for_function('[...document.images].every(e=>e.complete&&e.naturalWidth>0)')
        assert p.locator('.caption [aria-pressed=true]').count()==1
        for h in p.locator('a').evaluate_all('els=>els.map(e=>e.getAttribute("href"))'):
            parsed=urlsplit(h)
            if parsed.path:assert (d/unquote(parsed.path)).is_file(),h
            elif parsed.fragment:assert p.locator('#'+parsed.fragment).count()==1
    p.fill('#product','样例 · Chrome · 390')
    p.locator('select').first.select_option(label='失败')
    p.click('#download')
    assert '补充' in p.inner_text('#status')
    p.locator('textarea').first.fill('缩小后标题截断')
    with p.expect_download() as dl:p.click('#download')
    text=dl.value.path().read_text(encoding='utf8')
    assert '失败 1' in text and '未测 9' in text and '缩小后标题截断' in text
    p.add_script_tag(path=str(Path(os.environ.get('AXE_JS',Path(tempfile.gettempdir())/'ui-design-a11y-audit/node_modules/axe-core/axe.min.js'))))
    failures=p.evaluate("""async()=>{let r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}});return r.violations.map(v=>[v.id,v.nodes.slice(0,2).map(n=>[n.target,n.failureSummary])])}""")
    assert not failures,failures
    assert not errors,errors
    print('PASS workbench: 6 widths, links, 3 previews, evidence validation, export, axe')
    b.close()
