# 个人 UI 设计规范与组件库

从一项操作开始，选控件、接数据，再到不同屏幕上检查使用结果。这里收录 4,282 个 Web 片段和 136 条 Compose 用法与分类说明。

[个人 UI 设计规范](docs/个人UI设计规范.md) · [视觉设计方法](docs/视觉设计方法.md) · [外部设计案例](docs/外部设计案例.md) · [组件选型与接入](docs/组件选型.md)

## 四个库的交互实录

| Galaxy · 分块加载 | Lucian · 收藏反馈 |
| :---: | :---: |
| ![四个蓝色方块依次伸展，表现等待过程](demos/previews/galaxy.gif) | ![心形填色、粒子散开，计数增加，再取消收藏](demos/previews/lucian.gif) |
| 用宽度变化表现未知时长的等待。[查看 CSS](components/web/loaders/galaxy-3086-a-nshuman-fluffy-fox-90.html) | 按下后心形与计数同步变化。[查看按钮实现](components/web/selection/lucian-022-heart-burst-like.html) |
| **Mochi · 弹性开关** | **Miuix · 三态复选框** |
| ![Mochi 滑块从关闭滑向开启，再回到关闭](demos/previews/mochi.gif) | ![Miuix 复选框依次展示未选、部分选中、全选和清空](demos/previews/miuix.gif) |
| 滑块切换时带有弹性过渡。[查看开关用法](components/usage/mochi/components/switch.md) | 横线表示部分选中，勾号表示全选。[查看复选框用法](components/usage/miuix/basic/checkbox.md) |

上排由 Edge 渲染 Web 片段，下排用 Compose Desktop 驱动原生组件的状态变化。动图循环播放，点击表格中的链接可以查看实现。

## 选用与接入

**[浏览全部 4,418 条记录](components/usage/catalog/README.md)**　按类别查找对应的用法、样式依赖和验证要点，也可以用 ID 在[组件索引](components/registry.json)中定位源文件。

| 组件库 | 条目 | 从哪里开始 |
|---|---:|---|
| Galaxy | 3,802 | [加载](components/usage/catalog/loaders.md)、[按钮](components/usage/catalog/buttons.md)、[纹理](components/usage/catalog/patterns.md) |
| Lucian | 480 | [图表](components/usage/catalog/charts.md)、[选择](components/usage/catalog/selection.md)、[导航](components/usage/catalog/navigation.md) |
| Mochi | 60 | [通用控件、编辑与桌面窗口](components/usage/catalog/mochi.md) |
| Miuix | 76 | [基础控件、偏好设置与材质](components/usage/catalog/miuix.md) |

Web 项目在仓库根目录执行 `npm run build`，把 `dist/components/` 放到页面旁边。

```html
<div id="preview" style="height:300px"></div>
<script src="components/index.js"></script>
<script>
  DesignUI.mount(document.querySelector('#preview'), 'lucian-022')
</script>
```

Compose 项目在 [Gradle 工程](components/compose/README.md)中选择一套主题入口，再按[接入示例](docs/组件选型.md)给开关或复选框传入业务状态和回调。

## 余音 · 四端原生播放器

三首 AI 生成的试听曲，三张独立封面。选择曲目后背景随封面换色，拖动进度条可以从指定位置继续听。素材随应用打包，支持离线播放。

| Android · 模拟器截图 | Windows · WPF 窗口截图 |
| :---: | :---: |
| <img src="demos/previews/android.webp" width="310" alt="Android 播放界面，落日人像封面与暖橙色播放控制"> | <img src="demos/previews/windows.webp" width="760" alt="Windows 桌面播放器，左侧封面，右侧进度、控制与队列"> |
| 点右上角的队列图标换歌。 | 右侧直接选择曲目，进度条支持点击定位和拖动。 |

| 平台 | 工程入口 | 实际使用的控件与播放引擎 |
|---|---|---|
| Android | [Kotlin 源码](demos/android/src/main/java/gallery/field/PlayerActivity.kt) | 仓库内 Miuix 的 Slider、IconButton、Symbol、WindowBottomSheet、Text，Android MediaPlayer |
| iOS | [SwiftUI 播放器](demos/apple/Sources/FieldNotes.swift) | SwiftUI Slider、SF Symbols、SwiftUI 队列面板、MPVolumeView 与 AVAudioPlayer |
| macOS | [SwiftUI 分栏窗口](demos/apple/Sources/FieldNotes.swift) | NavigationSplitView、List、Slider 与 AVAudioPlayer |
| Windows | [WPF 窗口](demos/windows/MainWindow.xaml) | WPF UI 的 FluentWindow、TitleBar、Button，WPF Slider 与 MediaPlayer |

[四端运行与构建](demos/README.md) · [封面与音频](demos/media) · [Android 本地组件依赖](demos/android/settings.gradle.kts) · [Apple 构建流程](.github/workflows/gallery-apple.yml)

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
