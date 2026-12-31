from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright, expect
from urllib.parse import urlsplit, unquote
import json
import re
from tempfile import TemporaryDirectory

docs = Path(__file__).resolve().parents[1] / 'docs'
assets = docs.parent / 'dist/components'
src = docs.parent/'components'
catalog = json.loads((src/'registry.json').read_text(encoding='utf8'))
assert len(catalog)==len({row['id'] for row in catalog})==4418
assert not list(assets.glob('*zip*'))
assert not list(assets.rglob('*.html'))
files={row['path'] for row in catalog}
assert {file.relative_to(src).as_posix() for file in (src/'web').rglob('*.html')} == {path for path in files if path.endswith('.html')}
assert {file.relative_to(src).as_posix() for file in (src/'usage').rglob('*.md') if 'components' in file.relative_to(src).parts or file.parent.name in ('basic','extended','glass')} == {path for path in files if path.endswith('.md')}
for row in catalog:
    assert (src/row['path']).is_file()
generated=json.loads('['+(assets/'catalog.js').read_text(encoding='utf8').removeprefix('DesignUI.register(').rstrip()[:-1]+']')
assert generated[1]==json.loads((src/'tokens.json').read_text())
def luminance(color):
    channels = [int(color[i:i+2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return sum(c * weight for c, weight in zip(linear, (0.2126, 0.7152, 0.0722)))


def check_pair(fg, bg, minimum):
    low, high = sorted((luminance(theme[fg]), luminance(theme[bg])))
    ratio = (high + 0.05) / (low + 0.05)
    assert ratio >= minimum, (mode, fg, bg, ratio)


for mode, theme in generated[1].items():
    check_pair('onPrimary', 'primary', 4.5)
    for background in ('page', 'surface', 'selected'):
        for role in ('ink', 'secondary', 'error'):
            check_pair(role, background, 4.5)
        for role in ('boundary', 'focus'):
            check_pair(role, background, 3)

for chunk in set(item['chunk'] for item in generated[0]):
    block=json.loads((assets/chunk).read_text(encoding='utf8').removeprefix('DesignUI.define(').rstrip()[:-1])
    for row in generated[0]:
        if row['chunk']!=chunk:
            continue
        data=block[row['id']]
        for path,value in data.items():
            if path.endswith('.html'):
                assert not re.search(r'<!doctype\s+html|<html\b',value,re.I),path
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
print(len(catalog),'个源码索引与组件模块一致')
assert all(path.suffix=='.md' for path in docs.rglob('*') if path.is_file())
guides = list((src / "usage" / "catalog").glob("*.md"))
guide_text = "\n".join(path.read_text(encoding="utf8") for path in guides)
paths = re.findall(r"\]\(\.\./\.\./((?:web|usage)/[^)]+\.(?:md|html))\)", guide_text)
assert sorted(paths) == sorted(row["path"] for row in catalog)
targets = [
    *guides, *docs.parent.glob('*.md'), *docs.glob('*.md'),
    src/'compose/README.md', docs.parent/'demos/README.md', src/'upstream/README.md',
]
for doc in targets:
    for link in re.findall(r'\]\(([^)]+)\)',doc.read_text(encoding='utf8')):
        url=urlsplit(link)
        if not url.scheme and url.path:
            assert (doc.parent/unquote(url.path)).exists(),(doc.name,link)

# 入口文件和发布预览必须与实际交付的平台一致。交互测试见 demos/web/tests。

demo = docs.parent / 'demos'
for entry in ('android/src/main/java/design/ledger/LedgerActivity.kt',
              'apple/Sources/Ledger.swift', 'windows/Kinetic.csproj', 'web/src/main.jsx'):
    assert (demo / entry).is_file(), entry
for name in ('android', 'ios', 'windows', 'web', 'library'):
    with Image.open(demo / 'previews' / f'{name}.gif') as recording:
        assert recording.is_animated and recording.n_frames > 2, name
readme = (docs.parent / 'README.md').read_text(encoding='utf8')
previews = re.findall(r'!\[[^\]]*\]\(([^)]+)\)', readme)
assert len(previews) >= 9
for filename in previews:
    assert filename.endswith('.gif'), filename
    with Image.open(docs.parent / filename) as preview:
        assert preview.is_animated, filename

with TemporaryDirectory() as temp, sync_playwright() as tool:
    browser=tool.chromium.launch(channel='msedge')
    page=browser.new_page()
    page.set_default_timeout(6500)
    errors=[]
    page.on('pageerror',lambda err: errors.append(str(err)))
    # 使用浏览器真实解码测试资源，禁止自动播放。
    upstream = docs.parent / "components/upstream"
    media = {
        "primitives/apps/storybook/stories/test.mp3": 30,
        "magicui/apps/www/tests/browser/fixtures/video.webm": None,
        "floating-ui/website/public/safe-polygon.mp4": None,
        "axe-core/test/assets/moon-speech.mp3": 27,
        "axe-core/test/assets/video.mp4": 14,
        "axe-core/test/assets/video.webm": 14,
    }
    probe = Path(temp) / "media.html"
    probe.write_text("<!doctype html>", encoding="utf8")
    page.goto(probe.as_uri())
    for name, seconds in media.items():
        duration = page.evaluate("""url => new Promise((resolve, reject) => {
            const clip = document.createElement("video")
            clip.preload = "metadata"
            clip.onloadedmetadata = () => resolve(Math.round(clip.duration))
            clip.onerror = () => reject(new Error(url + " " + clip.error.message))
            clip.src = url
        })""", (upstream / name).as_uri())
        assert seconds is None or duration == seconds, (name, duration)
    fixture=Path(temp)/'mount.html'
    fixture.write_text(f'<div data-ui></div><script src="{(assets/"index.js").as_uri()}"></script>',encoding='utf8')
    page.goto(fixture.as_uri())
    page.evaluate("DesignUI.ready")
    assert page.evaluate("DesignUI.list().map(row=>row.id)")==[row['id'] for row in catalog]
    for row in catalog:
        if row['platform']=='compose' and row['id'].endswith('-button'):
            assert page.evaluate("async id=>Object.keys(await DesignUI.read(id)).some(p=>p.endsWith('Button.kt'))",row['id'])
    assert page.evaluate('''async () => {
        const host = document.querySelector('[data-ui]')
        const one = DesignUI.mount(host,'galaxy-0001')
        const two = DesignUI.mount(host,'lucian-001',{theme:'dark'})
        await Promise.all([one,two])
        return host.childElementCount===1 && host.firstChild.srcdoc.includes('data-theme="dark"')
    }''')
    frame=page.frame_locator('iframe')
    frame.locator('.u001-btn').press('Enter')
    expect(frame.locator('.u001')).to_have_attribute('data-state','load')
    expect(frame.locator('.u001')).to_have_attribute('data-state','ok')
    assert not errors, errors[:4]
    browser.close()
