from pathlib import Path
import tempfile, subprocess, sys, json, zipfile, re
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as d:
    folder=Path(d)
    with zipfile.ZipFile(root/'docs/product-ui.zip') as package:
        assert set(package.namelist())=={
            'product-ui/'+p for p in ['SKILL.md','LICENSE','NOTICE.md','references/core.md','references/components.md',
                                     'references/visual.md','references/behavior.md','scripts/inspect_ui.py']
        }
        for name in ['LICENSE','NOTICE.md']:
            assert package.read('product-ui/'+name)==(root/name).read_bytes()
        for file in package.namelist():
            assert not Path(file).is_absolute() and '..' not in Path(file).parts and file.startswith('product-ui/')
            for flavor in ['.agents','.claude']:
                assert (root/flavor/'skills'/file).read_bytes()==package.read(file)
        package.extractall(folder)
    skill=folder/'product-ui'
    for link in re.findall(r'\]\(([^)]+)\)',(skill/'SKILL.md').read_text(encoding='utf8')):
        assert (skill/link).is_file(),link
    fixture=folder/'broken.html'
    fixture.write_text('<html><button id="x"></button><div id="x" style="width:850px">visible content</div><script>throw Error("sample")</script></html>',encoding='utf8')
    def run(page,rc):
        res=subprocess.run([sys.executable,'-X','utf8',str(skill/'scripts/inspect_ui.py'),str(page),'--widths','320','1024'],capture_output=True,encoding='utf8')
        assert res.returncode==rc,(res.stderr,res.stdout)
        return [set(row['issues']) for row in json.loads(res.stdout)]
    small,wide=run(fixture,1)
    assert small=={'missing-title','missing-language','duplicate-id','unnamed-button','page-overflow','javascript-error'},small
    assert wide==small-{'page-overflow'}
    for page in ['index.html','视觉设计方法.html','组件选型.html','components.html']:
        assert run(root/'docs'/page,0)==[set(),set()]
print('PASS skill · 3 distributions, offline links, 6 negative conditions, 4 clean pages x 2 widths')
