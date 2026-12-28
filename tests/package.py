from pathlib import Path
import zipfile

root = Path(__file__).resolve().parents[1]
out = root / 'UI-Design-规范与组件库.zip'
paths = [root / file for file in ['README.md','NOTICE.md','LICENSE','CONTRIBUTING.md','CHANGELOG.md']]
paths += [root / file for file in ['package.json','package-lock.json','.github/workflows/gallery-apple.yml']]
for folder in ['docs','demos','components','tests','.agents/skills/product-ui','.claude/skills/product-ui']:
    paths += sorted((root/folder).rglob('*'))
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as package:
    for path in paths:
        if path.is_file() and path.is_relative_to(root / 'components/upstream'):
            package.write(path, path.relative_to(root))
        elif path.is_file() and not set(path.relative_to(root).parts).intersection({'evidence','__pycache__','.gradle','build','.kotlin','node_modules','bin','obj','.vs'}) and path.name!='local.properties':
            package.write(path,path.relative_to(root))
with zipfile.ZipFile(out) as package:
    assert package.testzip() is None
    assert 'components/registry.json' in package.namelist()
    assert sum(p.startswith('components/web/') and p.endswith('.html') for p in package.namelist())==4282
    assert sum(p.endswith('/DesignUI.kt') for p in package.namelist())==2
    assert 'components/upstream/manifest.json' in package.namelist()
    assert not any('jszip' in p or p.endswith(('.part','.class','.log')) for p in package.namelist() if not p.startswith('components/upstream/'))
    assert 'components/compose/gradle.properties' in package.namelist()
    assert 'components/compose/gradle/wrapper/gradle-wrapper.jar' in package.namelist()
    assert not any(name.startswith('docs/') and not name.endswith('.md') for name in package.namelist())
    assert 'docs/组件选型.md' in package.namelist()
    assert all(f'demos/media/{n}.{ext}' in package.namelist() for n in range(3) for ext in ('mp3', 'jpg'))
    assert 'demos/windows/MainWindow.xaml' in package.namelist()
    assert 'demos/android/build.gradle.kts' in package.namelist()
    assert 'demos/apple/project.yml' in package.namelist()
    print(len(package.namelist()),out.stat().st_size)
