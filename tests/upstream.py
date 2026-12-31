"""逐项校验固定版本的源码、资源和路径。推文列出的组件库与 axe 单独计数。"""
from hashlib import sha256
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "components/upstream"
repos = json.loads((root / "manifest.json").read_text(encoding="utf8"))
assert len(repos) == 13
for name, spec in repos.items():
    for omitted in spec["excluded"]:
        assert name == "motion" and omitted.startswith(".yarn/cache/"), (name, omitted)
    folder = root / name
    assert len(spec["revision"]) == 40 and list(folder.glob("LICENSE*")), name
    rows = (root / f"{name}.sha256").read_text(encoding="utf8").splitlines()
    assert len(rows) == spec["files"]
    expected = set()
    for row in rows:
        digest, path = row.split("  ", 1)
        file = folder / path
        assert path not in expected and '..' not in Path(path).parts, path
        assert not Path(path).is_absolute() and not file.is_symlink(), path
        expected.add(path)
        # 依赖安装在工作区外完成，校验不执行上游脚本。
        assert file.is_file() and sha256(file.read_bytes()).hexdigest() == digest, file
    actual = {file.relative_to(folder).as_posix() for file in folder.rglob("*") if file.is_file()}
    extras = actual - expected
    assert not extras, (name, sorted(extras)[:5])
    print(name, len(rows))
