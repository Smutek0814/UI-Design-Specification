from pathlib import Path
import tempfile, subprocess, sys, json, re
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as d:
    folder=Path(d)
    skill=root/'.agents/skills/product-ui'
    other=root/'.claude/skills/product-ui'
    def contents(folder):
        return {p.relative_to(folder):p.read_bytes() for p in folder.rglob('*')
                if p.is_file() and '__pycache__' not in p.parts}
    assert contents(skill)==contents(other)
    for name in ['LICENSE','NOTICE.md']:
        assert (skill/name).read_bytes()==(root/name).read_bytes()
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
    valid=folder/'valid.html'
    valid.write_text('<!doctype html><html lang="zh"><title>保存</title><body><button>保存</button></body></html>',encoding='utf8')
    assert run(valid,0)==[set(),set()]
print('PASS skill · 2 copies, links, positive and negative fixtures')
