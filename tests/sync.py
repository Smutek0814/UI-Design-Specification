from pathlib import Path
import re
import zipfile

docs = Path("docs")
for folder in (".agents", ".claude"):
    skill = Path(folder) / "skills/product-ui"
    for notice in ("LICENSE","NOTICE.md"):
        (skill / notice).write_bytes(Path(notice).read_bytes())
    for name, reference in [("个人UI设计规范","core"),("视觉设计方法","visual"),("组件选型","components")]:
        text = (docs / (name+".md")).read_text(encoding="utf-8-sig")
        text = re.sub(r"\[([^\]]+)\]\(\..*?\)",r"\1",text)
        (skill / "references" / (reference+".md")).write_text(text,encoding="utf8",newline="\n")
with zipfile.ZipFile(docs/"product-ui.zip","w",8) as package:
    for path in sorted(Path(".agents/skills/product-ui").rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts:
            package.write(path,path.relative_to(".agents/skills"))
