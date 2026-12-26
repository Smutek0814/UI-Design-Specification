# 个人 UI 设计规范与组件库

这套规范把界面设计、组件实现和验收放在一起。可以从一项操作查起，选好控件，试用交互，再把对应源码接入 Web 或 Kotlin Compose 项目。

**在线阅读**　[设计规范](docs/个人UI设计规范.md) · [视觉方法](docs/视觉设计方法.md) · [设计案例](docs/外部设计案例.md) · [组件选型](docs/组件选型.md)

**离线使用**　下载并解压项目，或克隆仓库。双击 `docs/index.html` 阅读规范，双击 `docs/components.html` 搜索和预览组件。仓库已包含构建好的页面，浏览时无需安装开发工具。

## 从一次保存操作开始

以“保存草稿”为例，打开组件库，搜索 `lucian-001`，可以看到按钮如何从可点击切换到加载和完成状态。在“源码”中可复制 HTML、样式、调用代码或独立预览页。想查看原生实现，搜索 `mochi-components-button` 或 `miuix-basic-button`，再从源码菜单打开对应的 Kotlin 文件。

接入产品时，把示例计时器换成实际保存请求。试着在保存期间继续编辑，再让上一次请求返回。界面应只确认已经写入的版本，并保留后续修改。[组件选型](docs/组件选型.md)里的“保存草稿”示例列出了每一步的反馈与恢复方式。

## 设计规范

| 想解决的问题 | 读哪一篇 |
| --- | --- |
| 同一个操作在手机和桌面上如何表现？弹窗关闭后焦点去哪？ | [通用规范](docs/个人UI设计规范.md)涵盖平台约定、布局、交互、异常恢复、无障碍与验收。 |
| 首屏该突出什么？密集内容怎么排？ | [视觉设计方法](docs/视觉设计方法.md)介绍构图、间距、中英混排、色彩、材质与动效。 |
| 什么时候用分栏、菜单或快捷键？ | [外部设计案例](docs/外部设计案例.md)按问题整理参考依据、采用条件和验证步骤。 |
| 怎样根据任务选按钮、开关、滑块或对话框？ | [组件选型与适配](docs/组件选型.md)列出组件入口、用法与需要优先验证的边界。 |

## 组件库

[组件清单](components/registry.json)共 **4,418 条索引**。其中 4,282 条指向 Web 片段，136 条指向 Compose 中文用法与分类总览。同一控件可以有多种外观和交互示例。

| 来源 | 索引条目 | 主要内容 |
| --- | ---: | --- |
| Galaxy | 3,802 | 按钮、卡片、加载效果、选择控件、表单与背景纹理 |
| Lucian | 480 | 图表、导航、输入反馈、页面区块与交互动效 |
| Mochi Compose | 60 | 按钮、选择器、列表详情、图表和桌面窗口 |
| Miuix | 76 | 基础控件、扩展组件、偏好设置和玻璃材质 |

[Web 源码](components/web)按用途分类，[Compose 源码](components/compose)按模块和平台组织。[中文用法](components/usage)与实现通过索引关联。每条记录的 `id` 用于检索和调用，`path` 指向 `components/` 下的可编辑文件。

### 在 Web 页面调用

把 [docs/components](docs/components) 整个目录复制到目标 HTML 文件旁边，保留目录内的相对路径。下面的代码会在容器中显示一个浅色按钮，将 `light` 改为 `dark` 可切换深色主题。

```html
<div id="save" style="height: 360px"></div>
<script src="components/index.js"></script>
<script>
  DesignUI.mount(document.getElementById('save'), 'lucian-001', { theme: 'light' })
</script>
```

等待 `DesignUI.ready` 完成后，调用 `DesignUI.list()` 查询 ID 和平台。`await DesignUI.read(id)` 返回文件路径与源码的映射。预览与业务接入共用 [Web 入口](components/web/index.js)。

`mount` 在隔离的 iframe 中运行示例，限制外部请求、表单提交和跨窗口操作。依赖远程字体或图片的示例可能缺少资源。要绑定业务事件，可从源码菜单取得原始片段和配套 CSS，在产品内接入数据与回调。

### 在 Compose 中调用

按[本地依赖接入说明](components/compose/README.md)选择 Mochi 或 Miuix。两套实现分别解析 Kotlin 插件版本，共用 `design.ui.DesignTheme` 和 `design.ui.DesignButton`。同一编译目标选用一套实现，其他控件沿用各模块的包名和参数。

```kotlin
import androidx.compose.runtime.Composable
import design.ui.DesignButton
import design.ui.DesignTheme

@Composable
fun SaveAction(onSave: () -> Unit, label: @Composable () -> Unit) {
    DesignTheme {
        DesignButton(onClick = onSave) { label() }
    }
}
```

Windows 下在项目根目录运行以下命令，编译 Mochi 和 Miuix 的桌面核心模块。首次构建需要联网下载 Gradle 与依赖。项目为 Gradle 设置了 4 GB 堆和最多两个工作线程。

```powershell
.\components\compose\gradlew.bat -p components/compose compileComponents
```

组件页提供 Compose 用法与 Kotlin 源码。原生界面需要在对应的 Compose 应用中运行。桌面编译已通过，移动端真机、系统读屏与原生交互仍待验证。

## 修改规范和组件

| 修改内容 | 编辑位置 |
| --- | --- |
| 规范正文与选型规则 | [docs 下的 Markdown](docs) |
| Web 结构、样式和交互 | [components/web](components/web) |
| Compose 控件和平台适配 | [components/compose](components/compose) |
| 浅深主题的主色、前景、背景和焦点色 | [components/tokens.json](components/tokens.json) |
| 组件 ID、分类、关键词和源码位置 | [components/registry.json](components/registry.json) |

修改设计变量后，构建脚本会更新 Web 预览和两个 Compose 模块的 `DesignUI.kt`。新增组件时请登记唯一 ID，并按[贡献说明](CONTRIBUTING.md)记录来源、依赖与边界条件。

## 使用项目技能

将 [product-ui.zip](docs/product-ui.zip) 内的 `product-ui` 目录解压到目标仓库的 `.agents/skills/` 或 `.claude/skills/`。技能包含通用规范、视觉方法、组件选型、交互验证与静态页面检查脚本。[查看技能入口](.agents/skills/product-ui/SKILL.md)

## 本地维护

页面构建需要 Python 和 Node.js。浏览器检查另需 Python Playwright、本机 Edge 和 Chrome。以下命令都在项目根目录执行。

```sh
npm ci
npm run build
python -X utf8 tests/sync.py
npm test
python -X utf8 tests/skill_checks.py
```

- `npm run build` 从组件源码生成离线模块、主题入口和规范页面。修改生成文件时，请回到上表中的源文件编辑。
- `tests/sync.py` 同步两份项目技能并生成独立技能包。
- `npm test` 核对索引、源码与离线模块，检查本地链接、窗口宽度、键盘选择和部分示例交互。交互测试采用抽样方式。
- `tests/skill_checks.py` 检验技能目录、压缩包内容和页面检查脚本的通过与失败用例。

需要分发时，执行 `python -X utf8 tests/package.py` 在根目录生成 `UI-Design-规范与组件库.zip`。该文件包含规范、组件源码、构建脚本和离线页面，已从 Git 跟踪范围排除。

## 来源与许可

项目原创内容采用 [CC BY-NC 4.0](LICENSE)。组件、图标、样式与第三方依赖分别保留原有许可。复用时可按[来源记录](components/sources.json)核对具体提交，并查阅[许可与修改说明](NOTICE.md)。
