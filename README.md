# 个人 UI 设计规范与组件库

这套规范把界面设计、组件实现和验收放在一起。可以从一项操作查起，选好控件，核对状态和边界条件，再把源码接入 Web 或 Kotlin Compose 项目。

**设计规范**　[通用规则](docs/个人UI设计规范.md) · [视觉方法](docs/视觉设计方法.md) · [设计案例](docs/外部设计案例.md) · [组件选型](docs/组件选型.md)

**组件源码**　[Web](components/web) · [Compose](components/compose) · [中文用法](components/usage) · [组件索引](components/registry.json) · [设计变量](components/tokens.json)

## 四个平台的页面 Demo

同一组风光照片，四种浏览方式。下载仓库后，用浏览器打开 [demos/index.html](demos/index.html)，在顶部切换平台。可以搜索“雪峰”、打开照片、点亮爱心，再到「个人收藏」查看结果。收藏在本次页面内跨平台共享，刷新后恢复示例数据。

### Windows · 图库

左侧切换相册，顶部搜索，筛选后可以在网格和列表之间切换。打开照片后，用左右方向键翻页，按 Esc 返回。

![Windows 浅色图库，左侧相册导航，右侧按山野、水岸和草木筛选九张照片](demos/previews/windows.webp)

### iOS 与 Android · 从照片或相册进入

| iOS · 图库 | Android · 相册 |
| :---: | :---: |
| ![iOS 图库，今日精选大图下方是照片网格，底部为标签栏](demos/previews/ios.webp) | ![Android 相册，双列封面显示相册名称和照片数，底部导航突出当前页](demos/previews/android.webp) |
| 点开「今日精选」查看大图，也可以从下方缩略图进入。 | 选择相册后浏览组内照片，底部导航可直接切换到收藏。 |

### macOS · 照片详情

深色画布突出当前照片，底部胶片条用于切换照片。右上角的信息按钮可以收起或展开侧栏，查看相册、格式与尺寸。

![macOS 深色照片查看器，中央显示雪峰，右侧为照片信息，底部是缩略图](demos/previews/macos.webp)

四个页面均为 Web 交互原型，使用 AI 生成的风光图。筛选与收藏分别改编自 [Lucian 292](components/web/sections/lucian-292-filter-and-reflow-gallery.html) 和 [Lucian 022](components/web/selection/lucian-022-heart-burst-like.html)，浅深色取自[设计变量](components/tokens.json)。[查看页面实现](demos/gallery.js) · [对照平台与宿主规则](docs/个人UI设计规范.md#平台与宿主)

## 从一次保存操作开始

保存草稿时，用户可能在上一次请求返回前继续输入。先读[保存草稿的状态表](docs/组件选型.md)，再对照 [Web 按钮源码](components/web/buttons/lucian-001-liquid-glass-button.html)，把计时器替换为真实请求。请求成功时只确认提交时的版本，保留之后的编辑。

Compose 项目可以从[Mochi 按钮用法](components/usage/mochi/components/button.md)或[Miuix 按钮用法](components/usage/miuix/basic/button.md)开始，按宿主选择实现。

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

### LeiBox 本机源码

本机扩展增加 120 项组件，合计 4,538 项。在 `components/leibox/registry.json` 按名称或框架查找，`path` 相对于 `components/`，`entry` 指向组件入口。各组件的 `reference.json` 记录依赖和使用条件。

根据[上游许可](https://github.com/leishifu666/LeiBox/blob/main/LICENSE.md)，这 120 项仅供本机使用，公开仓库和分发包包含上表中的 4,418 项。

### 在 Web 页面调用

在根目录执行 `npm run build`，将 `dist/components/` 整个目录复制到目标页面旁，保留相对路径。下面的代码会在容器中显示一个浅色按钮，将 `light` 改为 `dark` 可切换深色主题。

```html
<div id="save" style="height: 360px"></div>
<script src="components/index.js"></script>
<script>
  DesignUI.mount(document.getElementById('save'), 'lucian-001', { theme: 'light' })
</script>
```

等待 `DesignUI.ready` 完成后，调用 `DesignUI.list()` 查询 ID 和平台。挂载和读取组件的实现见 [Web 入口](components/web/index.js)。

在产品里绑定业务事件时，使用 `await DesignUI.read(id)` 读取原始片段和配套 CSS，在宿主中接入数据与回调。 `mount` 使用独立的 iframe，依赖外部图片或字体的组件需要产品提供对应资源。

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

[中文用法](components/usage)按库和控件分类。原生界面需要在对应的 Compose 应用中运行。桌面编译已通过，移动端真机、系统读屏与原生交互仍待验证。

## 修改规范和组件

| 修改内容 | 编辑位置 |
| --- | --- |
| 规范正文与选型规则 | [docs 下的 Markdown](docs) |
| Web 结构、样式和交互 | [components/web](components/web) |
| Compose 控件和平台适配 | [components/compose](components/compose) |
| 浅深主题的主色、前景、背景和焦点色 | [components/tokens.json](components/tokens.json) |
| 组件 ID、分类、关键词和源码位置 | [components/registry.json](components/registry.json) |

修改设计变量后，构建脚本会更新 Web 组件样式和两个 Compose 模块的 `DesignUI.kt`。新增组件时请登记唯一 ID，并按[贡献说明](CONTRIBUTING.md)记录来源、依赖与边界条件。

## 使用项目技能

将 [product-ui](.agents/skills/product-ui) 目录复制到目标仓库的 `.agents/skills/` 或 `.claude/skills/`。技能包含通用规范、视觉方法、组件选型、交互验证与静态页面检查脚本。[查看技能入口](.agents/skills/product-ui/SKILL.md)

## 本地维护

只阅读规范或查看源码时，可直接打开 Markdown 和对应的组件目录。构建需要 Python 和 npm。浏览器测试还需安装 Python Playwright 和 Edge。

```sh
npm test
python -X utf8 tests/sync.py
python -X utf8 tests/skill_checks.py
```

- `npm run build` 生成 `dist/components/` 下的可调用模块，并同步两个 Compose 主题入口。
- `npm test` 先构建，再核对索引、源码、规范链接，抽查组件挂载、主题与交互。
- `tests/sync.py` 将规范同步到两份项目技能。`tests/skill_checks.py` 检查内容一致性和验收脚本。
- `python -X utf8 tests/package.py` 按需打包规范、组件源码、项目技能和构建脚本。

## 来源与许可

项目原创内容采用 [CC BY-NC 4.0](LICENSE)。组件、图标、样式与第三方依赖分别保留原有许可。复用时可按[来源记录](components/sources.json)核对具体提交，并查阅[许可与修改说明](NOTICE.md)。
