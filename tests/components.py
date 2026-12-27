"""从组件源码和设计变量生成 Web 模块与 Compose 主题入口。"""
from pathlib import Path
from collections import defaultdict
import json
import re
import shutil
from usage import build_usage

root = Path(__file__).resolve().parents[1]
src = root / 'components'
out = root / 'dist/components'
out.mkdir(parents=True, exist_ok=True)
chunks = out / 'modules'
chunks.mkdir(exist_ok=True)
tokens = json.loads((src/'tokens.json').read_text(encoding='utf8'))
rows = json.loads((src/'registry.json').read_text(encoding='utf8'))


def read(path):
    return path.read_text(encoding='utf-8-sig')

def js(obj):
    return json.dumps(obj,ensure_ascii=False,separators=(',',':'))

def write(path,content):
    path.parent.mkdir(exist_ok=True,parents=True)
    if not path.exists() or content != read(path):
        path.write_text(content,encoding='utf8',newline='\n')

def palette(name):
    values=tokens[name]
    return ',\n'.join('        '+role+' = Color(0xFF'+values[key][1:].upper()+')'
        for role,key in [('primary','primary'),('onPrimary','onPrimary'),('background','page'),('onBackground','ink')])

def native_entry(key,module,package,theme,button):
    path=src/'compose'/key/module/'src/commonMain/kotlin/design/ui/DesignUI.kt'
    suffix='().copy' if key=='mochi' else ''
    defaults='' if key=='mochi' else f'import {package}.basic.ButtonDefaults\n'
    primary='' if key=='mochi' else '        colors = ButtonDefaults.buttonColorsPrimary(),\n'
    write(path,f'''// 由 components/tokens.json 生成。请修改统一设计变量后执行 npm run build。
package design.ui

import androidx.compose.foundation.layout.RowScope
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import {package}.basic.{button}
{defaults}import {package}.theme.{theme}
import {package}.theme.darkColorScheme
import {package}.theme.lightColorScheme

@Composable
public fun DesignTheme(dark: Boolean = false, content: @Composable () -> Unit) {{
    val colors = if (dark) darkColorScheme{suffix}(
{palette("dark")}
    ) else lightColorScheme{suffix}(
{palette("light")}
    )
    {theme}(colors = colors, content = content)
}}

@Composable
public fun DesignButton(
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    enabled: Boolean = true,
    content: @Composable RowScope.() -> Unit,
) {{
    {button}(
        onClick = onClick,
        modifier = modifier,
        enabled = enabled,
{primary}        content = content,
    )
}}
''')
    return path

entries={
 'mochi':native_entry('mochi','mochi-compose','ui.feice.mochi','MochiTheme','MochiButton'),
 'miuix':native_entry('miuix','miuix-ui','top.yukonga.miuix.kmp','MiuixTheme','Button')
}
def symbols_for(key):
    symbols=defaultdict(list)
    for path in sorted((src/'compose'/key).rglob('*.kt')):
        if not re.search(r'/src/[^/]+Main/',path.as_posix()) or 'build' in path.parts:
            continue
        for name in re.findall(r'^(?:public |inline |actual |expect |open |data |sealed |value |enum |suspend )*(?:fun|object|class|interface|typealias)\s+(?:<[^>]+>\s*)?([A-Z]\w+)',read(path),re.M):
            if path not in symbols[name]:
                symbols[name].append(path)
    return symbols

symbols={key:symbols_for(key) for key in entries}
def implementation(row,doc):
    key=row['source']
    compact=row['tags'].replace('-','').lower()
    names=list(dict.fromkeys(re.findall(r'\b[A-Z]\w+(?=\s*\(|\x60)',doc)))
    index=symbols[key]
    prefix='mochi' if key=='mochi' else ''
    matches=[n for n in index if n.lower()==prefix+compact]
    matches.extend(n for n in names if n in index and len(n)>2)
    if compact not in ('index','basiccomponent'):
        matches.extend(n for n in index if compact in n.lower())
    paths=[]
    for name in dict.fromkeys(matches):
        for path in sorted(index[name],key=lambda p:(not 'commonMain' in p.parts,p.stem!=name)):
            if path not in paths:
                paths.append(path)
        if len(paths)>=5:
            break
    return paths[:5]

def payload(row):
    path=src/row['path']
    code=read(path)
    key=row['source']
    files={}
    if key in entries:
        paths=implementation(row,code)
        if not paths:
            print('仅使用说明与公共入口',row['id'])
        for file in [*paths,entries[key]]:
            files[file.relative_to(src).as_posix()]=read(file)
    files[row['path']]=code
    if key=='lucian':
        for suffix in ('.txt','.source.txt'):
            file=src/'prompts'/(row['id']+suffix)
            files[file.relative_to(src).as_posix()]=read(file)
    return files

build_usage(src, rows, write)

buckets=defaultdict(dict)
for row in rows:
    if row['id'] in buckets[row['platform']]:
        raise ValueError('重复组件编号 '+row['id'])
    buckets[row['platform']][row['id']]=row
used=set()
for platform,collection in buckets.items():
    entries_list=list(collection.values())
    size=40 if platform=='web' else 8
    for start in range(0,len(entries_list),size):
        filename=f'modules/{platform}-{start//size}.js'
        used.add(filename)
        block={}
        for row in entries_list[start:start+size]:
            row['chunk']=filename
            block[row['id']]=payload(row)
        write(out/filename,'DesignUI.define('+js(block)+')\n')
for old in chunks.glob('*.js'):
    if old.relative_to(out).as_posix() not in used:
        old.unlink()
write(out/'catalog.js','DesignUI.register('+js(rows)+','+js(tokens)+')\n')
write(out/'index.js',read(src/'web/index.js'))
for name in ['utilities','base']:
    write(out/(name+'.js'),'DesignUI.styles.'+name+'='+js(read(src/'web'/(name+'.css')))+'\n')
for path in (src/'licenses').glob('*.txt'):
    shutil.copyfile(path,out/path.name)
print('已构建',len(rows),'项')
