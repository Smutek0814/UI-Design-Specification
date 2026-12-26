from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlsplit, unquote
import json

docs = Path(__file__).resolve().parents[1] / 'docs'
assets = docs / 'components'
src = docs.parent/'components'
catalog = json.loads((src/'registry.json').read_text(encoding='utf8'))
assert len(catalog)==len({row['id'] for row in catalog})==4418
assert not list(assets.glob('*zip*'))
files={row['path'] for row in catalog}
assert {file.relative_to(src).as_posix() for file in (src/'web').rglob('*.html')} == {path for path in files if path.endswith('.html')}
assert {file.relative_to(src).as_posix() for file in (src/'usage').rglob('*.md') if 'components' in file.relative_to(src).parts or file.parent.name in ('basic','extended','glass')} == {path for path in files if path.endswith('.md')}
for row in catalog:
    assert (src/row['path']).is_file()
generated=json.loads('['+(assets/'catalog.js').read_text(encoding='utf8').removeprefix('DesignUI.register(').rstrip()[:-1]+']')
assert generated[1]==json.loads((src/'tokens.json').read_text())
for chunk in set(item['chunk'] for item in generated[0]):
    block=json.loads((assets/chunk).read_text(encoding='utf8').removeprefix('DesignUI.define(').rstrip()[:-1])
    for row in generated[0]:
        if row['chunk']!=chunk:
            continue
        data=block[row['id']]
        for path,value in data.items():
            assert (src/path).read_text(encoding='utf-8-sig')==value,path
        assert row['path'] in data
        if row['platform']=='compose':
            assert any(path.endswith('.kt') and not path.endswith('DesignUI.kt') for path in data),row['id']
for file in (src/'compose').rglob('DesignUI.kt'):
    code=file.read_text(encoding='utf8')
    assert 'ColorScheme()(' not in code
    assert 'fun DesignButton(' in code and 'fun DesignTheme(' in code
    for line in code.splitlines():
        if line.startswith('import ') and '.compose.' not in line:
            name=line.split('.')[-1]
            folder=file.parents[2]/'/'.join(line[7:].split('.')[:-1])
            assert any(name in path.read_text(encoding='utf8') for path in folder.glob('*.kt')),line
print(len(catalog),'个源码索引与离线构建一致')
with sync_playwright() as tool:
    browser=tool.chromium.launch(channel='msedge')
    page=browser.new_page()
    errors=[]
    page.on('pageerror',lambda err: errors.append(str(err)))
    for width in [320,390,1280]:
        page.set_viewport_size({'width':width,'height':810})
        for path in docs.glob('*.html'):
            page.goto(path.as_uri())
            for href in page.locator('a[href]').evaluate_all('(links)=>links.map(a=>a.getAttribute("href"))'):
                url=urlsplit(href)
                if not url.scheme and url.path:
                    assert (docs/unquote(url.path)).exists(),href
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(path,width)
    page.goto((docs/'组件选型.html').as_uri())
    page.frame_locator('[data-ui] iframe').locator('.u001-btn').wait_for(state='visible')
    assert page.evaluate("DesignUI.list().length")==len(catalog)
    assert page.evaluate('''async () => {
        const host = document.querySelector('[data-ui]')
        const one = DesignUI.mount(host,'galaxy-0001')
        const two = DesignUI.mount(host,'lucian-001',{theme:'dark'})
        await Promise.all([one,two])
        return host.childElementCount===1 && host.firstChild.srcdoc.includes('data-theme="dark"')
    }''')
    page.goto((docs/'components.html').as_uri())
    page.locator('#query').fill('按钮')
    assert page.locator('#list button').count()>0
    page.locator('#list button').first.focus()
    page.keyboard.press('ArrowDown')
    assert page.locator('#list button').nth(1).get_attribute('aria-pressed')=='true'
    page.keyboard.press('Tab')
    assert not page.locator('#list :focus').count()
    page.set_default_timeout(6000)
    for component in ['mochi-components-button','miuix-basic-button','lucian-001','galaxy-0001']:
        page.fill('#query',component)
        page.wait_for_function("document.querySelector('#stage iframe, #stage pre')")
        if component.startswith(('mochi','miuix')):
            assert 'Button(' in page.locator('#stage pre').first.inner_text()
        else:
            assert page.locator('iframe').count()==1
            page.click('#theme')
            page.frame_locator('iframe').locator('html[data-theme=dark]').wait_for(state='attached')
            if component=='lucian-001':
                frame=page.frame_locator('iframe')
                frame.locator('.u001-btn').click(force=True)
                assert frame.locator('.u001').get_attribute('data-state')=='load'
            page.click('#theme')
        page.click('#source')
        page.wait_for_selector('#stage pre')
        path=page.locator('#stage select').input_value()
        print(component,path)
        if component.startswith(('mochi','miuix')):
            assert path.endswith('Button.kt')
        assert page.locator('pre').inner_text().strip()
        page.click('#copy')
        page.wait_for_function("document.getElementById('copy').textContent!=='复制源码'")
    page.fill('#query','nonexistent-123456789')
    assert not page.locator('iframe,pre').count()
    assert not errors,errors[:4]
    browser.close()
