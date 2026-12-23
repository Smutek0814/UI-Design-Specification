"""Build a portable, allowlisted release. No machine settings or sibling files."""
from pathlib import Path
import zipfile,json,tempfile,shutil,subprocess,sys
root=Path(__file__).resolve().parents[1]
run=json.loads((root/'docs/evidence/run.json').read_text(encoding='utf8'))
if run['status']!='passed':raise SystemExit('Complete the test run first.')
bundle=root/'UI-Design-v2.1.zip'
paths=[root/name for name in ['README.md','LICENSE','NOTICE.md','CONTRIBUTING.md','CHANGELOG.md']]
for folder in ['docs','tests','.agents/skills/product-ui','.claude/skills/product-ui']:
    for p in (root/folder).rglob('*'):
        if p.is_symlink() or not p.is_file() or p.name.startswith('candidate-') or p.name=='wide-review.png':continue
        if p.suffix in {'.png','.md','.html','.css','.js','.cjs','.svg','.json','.py'} or p.name in {'product-ui.zip','LICENSE'}:
            paths.append(p)
with tempfile.TemporaryDirectory() as tmp:
    temp=Path(tmp)/bundle.name
    with zipfile.ZipFile(temp,'w',compression=zipfile.ZIP_DEFLATED) as z:
        for p in sorted(paths):
            z.write(p,p.relative_to(root).as_posix())
    with zipfile.ZipFile(temp) as z:
        assert z.testzip() is None
        assert not any('settings.local' in name or '.env' in name for name in z.namelist())
        z.extractall(tmp)
    for test in ['readers.py','workbench.py','skill_checks.py']:
        subprocess.run([sys.executable,'-X','utf8','tests/'+test],cwd=tmp,check=True)
    shutil.copyfile(temp,bundle)
print('Packaged',len(paths),'files,',bundle.stat().st_size,'bytes')
