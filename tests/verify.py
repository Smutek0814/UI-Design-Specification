"""Run from the workspace with python -X utf8 tests/verify.py."""
from pathlib import Path
from urllib.parse import urlsplit,unquote
from playwright.sync_api import sync_playwright
import json, tempfile, os, re, datetime
root=Path(__file__).resolve().parents[1]
docs=root/'docs'
url=(docs/'reference/index.html').as_uri()
axe=Path(os.environ.get('AXE_JS',Path(tempfile.gettempdir())/'ui-design-a11y-audit/node_modules/axe-core/axe.min.js'))
passed=[]
def ok(label):
    passed.append(label)
    print('PASS',label,flush=True)
def viewport(w):
    p.set_viewport_size({'width':w,'height':860})
    p.wait_for_timeout(85)
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),w
def load(state='',w=1440):
    p.goto(url+'?state='+state)
    viewport(w)
def focus(sel):
    assert p.evaluate('s=>document.activeElement.matches(s)',sel),p.evaluate('document.activeElement.outerHTML.slice(0,90)')
def audit():
    if not p.evaluate('!!window.axe'):p.add_script_tag(path=str(axe))
    errors=p.evaluate("""async()=>{const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}});return r.violations.map(v=>[v.id,v.nodes.map(n=>n.target)])}""")
    assert not errors,errors
def contrast(h):
    rgb=[v/255 for v in bytes.fromhex(h[1:])]
    return .05+sum(a*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x,a in zip(rgb,[.2126,.7152,.0722]))
def key(k):p.keyboard.press(k)
def tab(sel):
    for _ in range(40):
        if p.evaluate('s=>document.activeElement.matches(s)',sel):return
        key('Tab')
    raise AssertionError(sel)
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='chrome')
    errors=[]
    def page(**options):
        t=b.new_page(**options)
        t.set_default_timeout(3000)
        t.on('pageerror',lambda e:errors.append(str(e)))
        return t
    p=page()
    spec=(docs/'个人UI设计规范.md').read_text(encoding='utf8')
    tokens=json.loads((docs/'reference/tokens.json').read_text(encoding='utf8'))
    assert len(tokens['color'])==8 and len(tokens['typography'])==5
    assert not any(x in spec for x in ['今日计划','新建任务','任务列表','#A34B25','1120'])
    assert all(x in spec for x in ['产品标志','平台与宿主','冲突处理','页面模式','外部设计案例'])
    ok('通用规范 · 与示例业务、具体主题色和示例断点隔离')
    for name in ['个人UI设计规范','跨项目审查','Web示例库','外部设计案例','项目接入','视觉设计方法','AI接入','交付验收']:
        document=(docs/(name+'.md')).read_text(encoding='utf8')
        for link in re.findall(r'\]\(([^)]+)\)',document):
            if link.startswith('#'):assert '\n## '+link[1:]+'\n' in document,link
            elif link.startswith('.'):
                address=urlsplit(link)
                target=docs/unquote(address.path)
                assert target.is_file(),link
                if address.fragment:
                    assert 'id="'+unquote(address.fragment)+'"' in target.read_text(encoding='utf8'),link
        for block in document.split('\n\n'):
            rows=[row.count('|') for row in block.splitlines() if row.startswith('|')]
            assert len(set(rows))<2,block
    ok('文档结构 · 8 份文档的目录、相对链接和表格列数')
    spec=(docs/'Web示例库.md').read_text(encoding='utf8')
    load()
    for w,expected in [(320,[288]),(390,[358]),(799,[767]),(800,[368,360]),(1119,[687,360]),(1120,[224,384,400]),(1440,[224,704,400]),(1920,[224,864,400])]:
        viewport(w)
        widths=p.evaluate('[...document.querySelector("main").children].map(x=>x.offsetWidth).filter(Boolean)')
        assert widths==expected,(w,widths)
        font=tokens['typography']['展示标题']['single' if w<800 else 'multi']
        assert p.locator('h1').evaluate('e=>[Math.round(parseFloat(getComputedStyle(e).fontSize)),Math.round(parseFloat(getComputedStyle(e).lineHeight))]')==font
        assert p.locator('#add').bounding_box()['height']>=(48 if w<800 else 40)
    ok('布局 · 8 个宽度，逐栏核对尺寸和页面横向溢出')
    viewport(1440)
    p.click('#item3');p.fill('#clock','09:05')
    p.screenshot(path=str(docs/'reference/desktop.png'))
    for w in [1119,799,390,800,1120,1440]:
        viewport(w)
        assert p.input_value('#clock')=='09:05' and p.is_visible('form') and not p.get_attribute('form','data-attempts')
    ok('编辑连续性 · 跨两个断点往返保留输入且不自动保存')
    p.click('#item4');focus('#choices button:first-child');key('Escape');p.wait_for_timeout(100);focus('#clock')
    p.click('#item4');p.click('#choices button:last-child')
    assert p.input_value('#clock')=='14:00'
    ok('未保存确认 · Esc 保留输入并恢复焦点，放弃修改后切换')
    for value in ['24:00','12:60','','9:5','-1:00','23:59:00']:
        p.fill('#clock',value);p.click('#save');focus('#clock')
        assert p.input_value('#clock')==value and p.get_attribute('#clock','aria-invalid')=='true' and not p.get_attribute('form','data-attempts')
    for value in ['00:00','9:05','23:59']:
        p.fill('#clock',value);key('Tab')
        assert p.input_value('#clock')==value.zfill(5) and not p.inner_text('#clockError')
    ok('时间输入 · 3 个有效值和 6 个无效值')
    load('save');p.click('#item1');p.fill('#clock','16:01')
    p.evaluate('document.querySelector("#save").click();document.querySelector("#save").click()')
    assert p.get_attribute('form','aria-busy')=='true'
    p.wait_for_selector('#fail:not(:empty)')
    assert p.get_attribute('form','data-attempts')=='1' and p.input_value('#clock')=='16:01'
    p.click('#save');p.wait_for_selector('form[aria-busy=false]')
    assert '16:01' in p.inner_text('#rows')
    ok('重复提交 · 两次触发只执行一次模拟保存，失败保留输入，重试成功')
    load(w=320)
    p.evaluate('document.documentElement.style.fontSize="200%"')
    p.click('#item3');p.fill('#title','验收标题测试'*5);p.fill('#clock','26:61');p.click('#save')
    assert p.is_visible('#clockError')
    viewport(320)
    p.fill('#clock','10:30');p.click('#save');p.wait_for_selector('#item3:visible')
    assert len(p.inner_text('#item3'))==30 and p.locator('#item3').bounding_box()['height']>100
    viewport(320)
    ok('文字放大 · 320 宽、根字号 200%、30 个汉字、校验与返回列表')
    load()
    tab('#item2');key('Enter');focus('#clock');key('Control+a');p.keyboard.type('13:20')
    tab('#back');key('Enter');focus('#choices button:first-child');key('Enter');focus('#clock')
    tab('#save');key('Space');p.wait_for_selector('form[aria-busy=false]');focus('#clock')
    assert '13:20' in p.inner_text('#rows')
    ok('纯键盘 · 打开、取消离开、保存、焦点恢复')
    load()
    for dark in [False,True]:
        if dark:p.click('#theme')
        palette=p.evaluate("['page','raised','ink','muted','accent','on','error'].map(k=>getComputedStyle(document.documentElement).getPropertyValue('--'+k).trim())")
        for name,entry in tokens['color'].items():
            assert '| '+name+' | '+entry['light']+' | '+entry['dark']+' |' in spec
            assert p.evaluate('v=>getComputedStyle(document.documentElement).getPropertyValue(v).trim()',entry['css'])==entry['dark' if dark else 'light']
        vals=list(map(contrast,palette))
        ratios=[max(vals[a],vals[c])/min(vals[a],vals[c]) for a,c in [(i,j) for i in [0,1] for j in [2,3,4,6]]+[(4,5)]]
        assert min(ratios)>=4.5
        ok(('深色' if dark else '浅色')+' · 9 组颜色，最低对比度 %.2f∶1'%min(ratios))
    p.emulate_media(reduced_motion='reduce')
    p.locator('#theme').hover();p.mouse.down()
    assert p.locator('#theme').evaluate("e=>getComputedStyle(e).transform==='none' && getComputedStyle(e).transitionDuration==='0s' && getComputedStyle(e).boxShadow!=='none'")
    p.mouse.up()
    ok('减少动效 · 按下无缩放、无过渡且内描边可见')
    for state,txt in [('empty','今天还没有任务'),('loading','正在加载任务'),('error','暂时无法读取任务'),('refresh','刷新失败')]:
        load(state)
        assert txt in p.inner_text('#rows')
        if state in ['error','refresh']:
            p.locator('#rows button').first.click()
            assert p.locator('.row').count()==6
    load('empty');p.click('#add');p.fill('#title','测试');p.fill('#clock','09:30');p.click('#save');p.wait_for_selector('#item7')
    p.locator('#side button').last.click();assert '清除筛选' in p.inner_text('#rows')
    p.click('#rows button');p.click('.row [data-tip]');p.get_by_text('删除',exact=True).click();p.get_by_text('删除任务',exact=True).click()
    assert '今天还没有任务' in p.inner_text('#rows')
    ok('数据状态 · 加载、空列表、筛选无结果、首次失败、刷新失败、新建与确认删除')
    focus('#add')
    load()
    for task,neighbor in [(3,4),(6,5)]:
        p.locator('.row').filter(has=p.locator('#item'+str(task))).locator('[data-tip]').click()
        p.get_by_text('删除',exact=True).click();p.get_by_text('删除任务',exact=True).click()
        focus('#item'+str(neighbor))
    ok('删除焦点 · 中间行返回下一项，末行返回上一项，空列表返回新建')
    load();p.locator('#side button').nth(1).click()
    assert '待完成 4 项' in p.inner_text('#progress')
    p.click('#item3');p.fill('#clock','12:34')
    p.locator('.check').first.click();p.click('#choices button:first-child')
    assert p.input_value('#clock')=='12:34' and not p.locator('.check input').first.is_checked()
    p.locator('.check').first.click();p.click('#choices button:last-child')
    assert p.is_hidden('form') and '待完成 3 项' in p.inner_text('#progress') and '3 / 6' in p.inner_text('#progress')
    focus('.row:first-child input')
    ok('筛选与编辑 · 保留草稿并撤销勾选，确认放弃后关闭详情、更新匹配数和全量进度')
    load();p.click('#item2')
    assert p.get_attribute('#item2','aria-current')=='true' and p.get_by_role('checkbox',checked=True).count()==2
    p.fill('#clock','25:00');p.click('#save')
    assert p.get_attribute('#clock','aria-describedby')=='clockError' and p.inner_text('#clockError')
    audit();p.click('#theme');audit()
    load(w=390);audit();p.click('#open');audit()
    key('Escape');focus('#open')
    p.click('#item3');audit()
    p.click('#back')
    p.click('#theme');audit()
    ok('无障碍自动检查 · 选中、勾选与错误关联，axe-core 扫描浅深错误表单、单栏浅深列表、详情和导航抽屉')
    p.close()
    p=page(has_touch=True,is_mobile=True)
    load(w=390);p.screenshot(path=str(docs/'reference/mobile.png'))
    p.tap('#item1');p.tap('#clock');p.keyboard.press('Control+a');p.keyboard.type('09:30')
    p.tap('#back');p.tap('#choices button:first-child');p.tap('#save')
    p.wait_for_selector('#item1:visible');focus('#item1')
    assert '09:30' in p.inner_text('#rows')
    p.tap('#open');p.tap('#choices button:nth-child(2)')
    assert p.locator('.row').count()==4
    ok('模拟触控 · 点按编辑、键入时间、取消离开、点按保存、抽屉筛选')
    for w in [320,390,800,1440]:
        load(w=w)
        assert p.evaluate('''[...document.querySelectorAll('button,.check')].filter(e=>e.offsetWidth).every(e=>e.offsetWidth>=44 && e.offsetHeight>=44)''')
    ok('触控热区 · 4 个宽度下列表按钮与复选框标签至少 44 × 44')
    for w in [320,390,800,1440]:
        viewport(w)
        for i in range(4):
            p.goto((docs/'设计样例.html').as_uri())
            p.locator('nav button').nth(i).click()
            assert p.locator('.edit').count()==6 and p.evaluate('document.body.scrollWidth<=innerWidth')
            p.locator('.check').last.click();p.locator('.filters button').last.click()
            assert p.locator('.edit').count()==3
    p.goto((docs/'reference/components.html').as_uri())
    for w in [320,390,800,1440]:viewport(w)
    p.click('#tab1');key('ArrowRight');focus('#tab2');key('Enter')
    assert p.is_visible('#chart') and p.locator('meter').count()==3 and p.locator('#chart tbody tr').count()==3
    p.click('#tab1');p.fill('#query','笔记');p.fill('#query','沿河');key('Enter');p.wait_for_timeout(420)
    assert '沿河散步' in p.inner_text('#grid tbody') and p.locator('#grid tbody tr').count()==1
    p.click('#clear');p.wait_for_selector('#grid tbody tr:nth-child(3)')
    ok('搜索与标签页 · 4 个宽度无横向溢出，最新查询生效，键盘激活图表与数据表')
    p.locator('tbody input').first.check();p.click('#next');p.locator('tbody input').last.check()
    assert '2 项' in p.inner_text('#count')
    p.click('#sort');assert p.locator('tbody input').first.is_checked()
    p.click('#finish');assert '已完成' in p.inner_text('#grid tbody')
    p.click('#next');assert '已完成' in p.inner_text('#grid tbody')
    p.locator('tbody input').first.check();p.fill('#query','无结果');key('Enter');p.wait_for_timeout(100)
    assert '0 项' in p.inner_text('#count') and p.is_disabled('#finish')
    ok('批量操作 · 跨页勾选、反向排序保留选择、完成两项、筛选清空选择')
    p.click('#reminder');p.check('#offline');p.click('#reminder')
    assert p.get_attribute('#reminder','aria-checked')=='true' and '连接中断' in p.inner_text('#problem')
    p.uncheck('#offline');p.check('#denied');assert p.is_disabled('#apply') and p.is_disabled('#notes')
    p.uncheck('#denied');p.locator('input[type=radio]').last.check();p.select_option('#lead',index=2)
    p.fill('#start','2026-12-21');p.fill('#end','2026-12-20');p.click('#apply')
    focus('#end');assert '不能早于' in p.inner_text('#rangeError') and not p.inner_text('#saved')
    p.fill('#end','2026-12-22');p.click('#apply');assert '已保存' in p.inner_text('#saved')
    ok('表单 · 开关离线回滚、只读权限、单选、下拉、日期倒置拦截与修正')
    p.click('#retry');p.wait_for_selector('#alt:not(:empty)')
    assert p.locator('img').bounding_box()['width']==48
    p.click('#retry');p.wait_for_function('document.querySelector("img").naturalWidth>0')
    p.click('#clear');p.wait_for_timeout(120);audit();p.click('#theme');audit()
    ok('媒体与辅助技术 · 失败保留缩略图尺寸、重试恢复，组件页双主题 axe-core 扫描')
    assert not errors,errors
    ok('对照样例 · 四款各 4 个宽度，加载、勾选、筛选，无脚本异常')
    version=b.version
    b.close()
report=['# Web 参考页验收记录','',str(datetime.date.today())+' · Chrome '+version+' · Playwright · axe-core 4.10.3','',
        '本次运行通过 '+str(len(passed))+' 组检查。每组包含的操作见下表。','','| 编号 | 已通过的检查 |','|---|---|']
report += ['| W%02d | %s |'%(i,v) for i,v in enumerate(passed,1)]
report+=['','[PC 截图](./reference/desktop.png) · [手机视口截图](./reference/mobile.png) · [测试源码](../tests/verify.py)','',
'## 未覆盖的检查','',
'浏览器模拟触控使用键盘注入文本。未在 iOS、Android 真机上验证系统选择器、软键盘、安全区、动态字体和手势。未试听 VoiceOver、TalkBack 或 NVDA 的播报。自动扫描仅覆盖列出的状态，不代表完整无障碍认证。保存使用内存模拟，未验证服务端幂等性或持久化。','',
'## 文档范围','',
'已检查通用规范与示例隔离、正文目录、相对路径、表格列数、8 个颜色角色与 Web 变量映射，以及标题字号和行高。四套风格对照页只执行加载、勾选、筛选和横向溢出检查。','',
'[扩展组件页](./reference/components.html) 使用本地数据模拟查询、断网、权限和提交，不涉及真实接口。Logo 随产品独立设计，具体图形在对应产品中验收。','',
'## 复跑','',
'Windows 下安装 Python、Playwright、Chrome 和 Node.js。在项目根目录执行以下 PowerShell 命令。测试成功后会重新生成本记录及两张截图。','','```powershell','python -m pip install playwright','npm.cmd install --prefix "$env:TEMP/ui-design-a11y-audit" --ignore-scripts axe-core@4.10.3 marked@15','node tests/theme.cjs --check','python -X utf8 tests/verify.py','node tests/render.cjs','```']
(docs/'验收记录.md').write_text('\n'.join(report)+'\n',encoding='utf8')
