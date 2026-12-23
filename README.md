# UI Design Specification

个人 UI 设计规范 · v2.1

面向独立开发者和 AI 协作者的 UI 设计规范。用同一套方法确定手机、PC 和宿主插件的交互规则，再按产品选择视觉风格和组件。

[打开设计工作台](docs/index.html) · [开始项目评审](docs/index.html#review) · [阅读通用规范](docs/个人UI设计规范.html) · [下载 AI 技能包](docs/product-ui.zip)

![设计工作台并排预览桌面和手机阅读页，下方列出规范与案例入口](docs/evidence/overview.png)

## 第一次使用

在 GitHub 下载源码 ZIP，或运行 `git clone https://github.com/Smutek0814/UI-Design-Specification.git`。在浏览器中打开本地的 `docs/index.html`。工作台、原型和评审导出可离线使用。外部案例链接需要联网。

1. 打开[项目接入表](docs/项目接入.md)，复制到目标项目，填写平台、宿主、输入方式和最高频流程。
2. 在工作台切换「阅读页」「标注工具」「宿主面板」，参考原型整理目标产品的窄窗、取消和恢复路径。原型使用模拟数据，刷新会还原。
3. 在[项目评审](docs/index.html#review)填写产品、环境和版本，逐项记录结果与证据。
4. 点击「导出 Markdown」，打开下载文件，确认有评审汇总和刚填写的记录。表单内容只保留在当前页面，关闭或刷新前先导出。

## 按任务查阅

| 任务 | 入口 |
| --- | --- |
| 确定交互和视觉约束 | [通用规范](docs/个人UI设计规范.html) · [视觉设计方法](docs/视觉设计方法.html) |
| 对照组件和视觉风格 | [Web 示例库](docs/Web示例库.html) · [可操作组件](docs/reference/components.html) · [外部案例](docs/外部设计案例.html) |
| 审查已有界面 | [跨项目审查](docs/跨项目审查.html) · [交付验收](docs/交付验收.html) |

## 在 AI 项目里使用

1. 下载并解压[技能包](docs/product-ui.zip)。在目标项目中，将 `product-ui` 目录放到 Codex 的 `.agents/skills/` 或 Claude Code 的 `.claude/skills/` 下。已有同名技能时先比较版本。
2. 在目标项目打开会话，要求读取 `product-ui/SKILL.md`。如果宿主没有自动加载，直接向会话提供技能文件路径。
3. 试一次只读评审。

   > 使用 product-ui 检查当前项目最常用的一条流程。复用现有组件，核对窄窗、键盘操作和失败后的返回路径。输出界面位置、复现步骤、预期结果和未验证项。只做评审。

检查结果能否定位到现有页面和控件，再选一条按步骤复现。[AI 接入指南](docs/AI接入.html)有更多提示词和静态页面检查用法。

## 验证范围

[交付验收](docs/交付验收.html)和[测试记录](docs/evidence/run.json)记录已测试的环境。原生真机、真实读屏、宿主运行时及不同 AI 客户端的长期执行仍待验证。接入时在目标环境记录实际结果。

## 维护文档与交付包

- 文档源在 `docs/`，修改后从项目根目录运行 `node tests/render.cjs` 更新阅读页。
- 技能维护源位于 [`.agents/skills/product-ui/`](.agents/skills/product-ui/SKILL.md)。运行 `python -X utf8 tests/package_skill.py` 重建技能 ZIP、规范快照和 Claude Code 副本。
- 本机完整复验依赖 Python、Node.js、Chrome、Playwright、Pillow、axe-core 和 marked，浏览器像素比对受字体及渲染环境影响。在 PowerShell 从项目根目录运行以下命令安装本版使用的依赖并复验。

```powershell
python -m venv .venv
$python = ".\.venv\Scripts\python.exe"
& $python -m pip install playwright==1.65.3 pillow==13.0.0
$env:PLAYWRIGHT_BROWSERS_PATH = "$env:TEMP\ui-design-a11y-audit\engines"
& $python -m playwright install firefox webkit
npm.cmd install --prefix "$env:TEMP/ui-design-a11y-audit" --ignore-scripts axe-core@4.10.3 marked@15.0.12
& $python -X utf8 tests/check_all.py
```

复验结果写到 [`docs/evidence/run.json`](docs/evidence/run.json)。默认仅检查当前工作区。已有同级 StudyTrack、Orbit 和博客源码时，可追加 `--siblings` 执行跨项目测量。完成检查后运行 `python -X utf8 tests/release.py` 打包。

## 许可与署名

本项目由 **Smutek0814** 创作，原创内容按 **CC BY-NC 4.0** 授权。可非商业使用、分享和改编。发布原版或改版时保留作者、来源和许可，改版需说明变更。商业使用需另行授权。详见[许可全文](LICENSE)和[署名示例](NOTICE.md)。

欢迎提交规范反馈和复验结果。见[贡献指南](CONTRIBUTING.md)和[变更记录](CHANGELOG.md)。
