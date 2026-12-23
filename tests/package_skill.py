"""Build a self-contained project skill from the canonical source. Never install globally."""
from pathlib import Path
import re, zipfile, shutil
root=Path(__file__).resolve().parents[1]
source=root/'.agents/skills/product-ui'
dest=root/'.claude/skills/product-ui'
docs=root/'docs'
core=(docs/'个人UI设计规范.md').read_text(encoding='utf8')
core=re.sub(r'\[([^\]]+)\]\(\./[^)]+\)',r'\1',core)
core='\n'.join(line for line in core.splitlines() if not line.startswith(('设计工作台 ·','项目接入表 ·')))
(source/'references/core.md').write_text(core+'\n',encoding='utf8',newline='\n')
files=['SKILL.md','references/core.md','references/visual.md','references/behavior.md','scripts/inspect_ui.py']
# The standalone skill must retain the same attribution and terms as the repository.
for notice in ['LICENSE','NOTICE.md']:
    shutil.copyfile(root/notice,source/notice)
    files.append(notice)
with zipfile.ZipFile(docs/'product-ui.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
    for file in files:
        p=source/file
        to=dest/file
        to.parent.mkdir(exist_ok=True,parents=True)
        shutil.copyfile(p,to)
        z.write(p,'product-ui/'+file)
print('Built',len(files),'files in local Codex, Claude and ZIP packages')
