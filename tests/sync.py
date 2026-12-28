from pathlib import Path
import re

docs = Path("docs")
for folder in (".agents", ".claude"):
    skill = Path(folder) / "skills/product-ui"
    for notice in ("LICENSE","NOTICE.md"):
        (skill / notice).write_bytes(Path(notice).read_bytes())
    for name, reference in [("个人UI设计规范","core"),("视觉设计方法","visual"),("组件选型","components"),("外部设计案例","examples"),("资源与验收","tools"),("页面与组件规划","pages")]:
        text = (docs / (name+".md")).read_text(encoding="utf-8-sig")
        text = re.sub(r"!\[([^\]]+)\]\(\..*?\)", r"样张说明：\1", text)
        text = re.sub(r"\[([^\]]+)\]\(\..*?\)",r"\1",text)
        (skill / "references" / (reference+".md")).write_text(text,encoding="utf8",newline="\n")
