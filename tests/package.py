from pathlib import Path
import json
import zipfile

root = Path(__file__).resolve().parents[1]
out = root / 'UI-Design-规范与组件库.zip'
paths = [root / file for file in ['README.md','NOTICE.md','LICENSE','CONTRIBUTING.md','CHANGELOG.md']]
paths += [root / file for file in ['package.json','package-lock.json','.github/workflows/gallery-apple.yml']]
for folder in ['docs','components','tests','.agents/skills/product-ui','.claude/skills/product-ui']:
    paths += sorted((root/folder).rglob('*'))
# 只收集运行所需的工程目录，避免递归遍历 npm、Gradle 和 .NET 的缓存。
for item in ['web/public','web/src','web/tests','web/.storybook','android/src','apple/Sources','apple/UITests','previews']:
    paths += sorted((root / 'demos' / item).rglob('*'))
for item in ['', 'android', 'apple', 'windows', 'web']:
    paths += [p for p in (root/'demos'/item).iterdir() if p.is_file() and p.name!='local.properties']
paths = sorted(set(paths))
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as package:
    for path in paths:
        if path.is_file() and path.is_relative_to(root / 'components/upstream'):
            package.write(path, path.relative_to(root))
        elif path.is_file() and not set(path.relative_to(root).parts).intersection({'test-results','playwright-report','storybook-static','cache','evidence','__pycache__','.gradle','build','.kotlin','node_modules','bin','obj','.vs'}) and path.name not in ('local.properties', 'storybook.lock'):
            package.write(path,path.relative_to(root))
with zipfile.ZipFile(out) as package:
    assert package.testzip() is None
    manifest = json.loads(package.read('components/upstream/manifest.json'))
    for key, record in manifest.items():
        prefix = 'components/upstream/' + key + '/'
        assert sum(name.startswith(prefix) for name in package.namelist()) == record['files'], key
    assert 'components/registry.json' in package.namelist()
    assert sum(p.startswith('components/web/') and p.endswith('.html') for p in package.namelist())==4282
    assert sum(p.endswith('/DesignUI.kt') for p in package.namelist())==2
    assert 'components/upstream/manifest.json' in package.namelist()
    assert not any('jszip' in p or p.endswith(('.part','.class','.log')) for p in package.namelist() if not p.startswith('components/upstream/'))
    assert 'components/compose/gradle.properties' in package.namelist()
    assert 'components/compose/gradle/wrapper/gradle-wrapper.jar' in package.namelist()
    assert not any(name.startswith('docs/') and not name.endswith('.md') for name in package.namelist())
    assert 'docs/组件选型.md' in package.namelist()
    for preview in ('android','ios','windows','web','library'):
        assert f'demos/previews/{preview}.gif' in package.namelist()
    assert 'demos/web/package-lock.json' in package.namelist()
    assert 'demos/windows/Kinetic.csproj' in package.namelist()
    assert 'demos/apple/Sources/Ledger.swift' in package.namelist()
    assert not any(name.startswith('demos/web/node_modules/') for name in package.namelist())
    assert 'demos/windows/MainWindow.xaml' in package.namelist()
    assert 'demos/android/build.gradle.kts' in package.namelist()
    assert 'demos/apple/project.yml' in package.namelist()
    print(len(package.namelist()),out.stat().st_size)
