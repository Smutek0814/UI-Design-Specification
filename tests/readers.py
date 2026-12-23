"""Check generated standalone readers, including offline navigation."""
from pathlib import Path
from urllib.parse import unquote,urlsplit
from playwright.sync_api import sync_playwright
docs=Path(__file__).resolve().parents[1]/'docs'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome')
 p=b.new_page()
 errors=[]
 p.on('pageerror',lambda e: errors.append(str(e)))
 for name in ['个人UI设计规范','项目接入','跨项目审查','外部设计案例','Web示例库','验收记录','视觉设计方法','交付验收','AI接入']:
  p.goto((docs/(name+'.html')).as_uri())
  assert p.locator('article h1').count()==1
  assert p.locator('nav a').count()==p.locator('h2').count()>0
  assert p.evaluate('[...document.querySelectorAll("nav a")].every(a=>document.getElementById(a.getAttribute("href").slice(1)))')
  for link in p.locator('article a').evaluate_all('(links)=>links.map(a=>a.getAttribute("href"))'):
   if link.startswith('.'):assert (docs/unquote(urlsplit(link).path)).is_file(),link
  for w in [320,390,800,900,1120,1440]:
   p.set_viewport_size(dict(width=w,height=900))
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),(name,w)
  search=p.locator('nav input')
  search.fill('zz_unmatched_392')
  assert not p.locator('nav a:visible').count()
  search.press('Escape')
  assert p.locator('nav a:visible').count()==p.locator('h2').count()
  p.locator('nav a').last.click()
  assert unquote(urlsplit(p.url).fragment)==p.locator('h2').last.inner_text()
  p.set_viewport_size(dict(width=390,height=844))
  p.emulate_media(color_scheme='dark')
  assert p.locator('body').evaluate("e=>getComputedStyle(e).backgroundColor")=='rgb(22, 30, 27)'
  p.locator('summary').click()
  p.locator('details input').fill(p.locator('h2').first.inner_text())
  p.locator('details input').press('Enter')
  p.wait_for_timeout(70)
  assert unquote(urlsplit(p.url).fragment)==p.locator('h2').first.inner_text()
  assert not p.locator('details').evaluate('e=>e.open')
  p.emulate_media(color_scheme='light')
  print('PASS',name,p.locator('h2').count())
 assert not errors,errors
 b.close()
