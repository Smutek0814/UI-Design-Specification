# 个人 UI 设计规范与组件库

[网页展厅](demos/web) · [Windows 桌面版](demos/windows) · [Android 账本](demos/android) · [iOS 账本](demos/apple) · [构建与验收](demos/README.md)

[下载 iOS 26 液态玻璃版](https://github.com/Smutek0814/UI-Design-Specification/releases/tag/ledger-ios-v1.1) · [下载 Web、Windows 与 Android](https://github.com/Smutek0814/UI-Design-Specification/releases/tag/after-hours-v1) · Windows 需 WebView2，Android 提供调试包。iOS 提供模拟器实录及需自行签名的设备包。

## After Hours · 一张雨夜照片，四幕交互

点击「探索组件」进入展厅。滑轮、左右方向键和触摸手势都能推进镜头。切换霓虹反射，收藏镜头，调整回弹时长，再复制色彩变量。整段使用同一幅[雨夜街头实拍](demos/web/public/CREDITS.txt)。

![Edge 实际操作录制，从雨伞全景推进到组件、缓动曲线和颜色变量，再回到开场](demos/previews/web.gif)

### 搜索并运行组件

进入「组件库 → 浏览全部组件」，输入编号或分类。4,282 个 Web 片段可在沙箱中预览和切换浅深主题，136 条 Compose 记录提供 Kotlin 源码或分类用法。下面这段操作还展示了滑动切换和对话框的打开与关闭。

![搜索 Web 组件、切换源码、查找 Compose 记录，再打开摄影信息](demos/previews/library.gif)

### Windows · 独立窗口

.NET 10 WPF 用 WebView2 加载本机打包资源。窗口支持全屏和键盘翻页。下图取自运行中的 Windows 应用。

![Windows WebView2 实际运行，从序幕推进到组件库、时间曲线和夜色采样](demos/previews/windows.gif)

## 小账 · 同一笔支出如何改变两端账单

Android 通过本地 Miuix 和 Compose 实现，iOS 26+ 使用 SwiftUI 原生 Liquid Glass。底部玻璃胶囊可切换月份，旁边的「记一笔」打开表单。开启降低透明度后，底栏切换为实底。录入金额后，分类占比、支出和结余一起刷新。切换月份或重启应用可以复核保存结果。

| Android · 模拟器 | iOS 26 · Liquid Glass |
| :---: | :---: |
| ![Android 打开记账弹层、选交通、输入 42 元并保存，明细和占比同步刷新](demos/previews/android.gif) | ![iOS 26 浮动操作栏打开记账表单、切换月份、展开详情与删除确认](demos/previews/ios.gif) |
| [Kotlin 入口](demos/android/src/main/java/design/ledger/LedgerActivity.kt) | [SwiftUI 入口](demos/apple/Sources/Ledger.swift) · [构建与 UI 测试](.github/workflows/gallery-apple.yml) |

## 快速体验

[构建与操作说明](demos/README.md) · [雨夜实拍来源及授权](demos/web/public/CREDITS.txt) · [动效与色彩故事](demos/web/src/Controls.stories.jsx)

安装 Python、Node.js 和 npm。在仓库根目录运行以下命令，然后用浏览器访问 [本地展厅](http://127.0.0.1:4173)。

```sh
npm --prefix demos/web ci
npm --prefix demos/web run build
python -m http.server 4173 --bind 127.0.0.1 --directory dist/showroom
```

生成目录包含静态页面、字体、照片和按需读取的组件源码。Windows 打包、APK 构建、iOS 录屏与签名条件见[各端说明](demos/README.md)。

## 设计与开发

[通用规范](docs/个人UI设计规范.md) · [视觉方法](docs/视觉设计方法.md) · [外部案例](docs/外部设计案例.md) · [组件接入](docs/组件选型.md) · [页面规划](docs/页面与组件规划.md) · [来源与验收](docs/资源与验收.md)

## 直接使用源码

[上游源码目录](components/upstream) · [固定提交清单](components/upstream/manifest.json)

按任务选用 shadcn/ui、Tailwind CSS、Radix UI、Lucide、Fontsource、Magic UI、Motion、Floating UI、Embla Carousel、Sonner、dnd kit 和 Recharts。axe-core 随库提供。13 份快照共 46,968 个文件，独立于原有片段索引。克隆后执行 `python tests/upstream.py` 核对内容。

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

[设计工具与检查流程](docs/资源与验收.md)涵盖两份清单里的 20 个项目，列出原型、素材、控件、交互动效和回归测试的入口。

将 [product-ui](.agents/skills/product-ui) 目录复制到目标仓库的 `.agents/skills/` 或 `.claude/skills/`。技能包含通用规范、视觉方法、组件选型、交互验证与静态页面检查脚本。[查看技能入口](.agents/skills/product-ui/SKILL.md)

## 本地维护

只阅读规范或查看源码时，可直接打开 Markdown 和对应的组件目录。构建需要 Python 和 npm。预览测试还需要 Pillow。浏览器测试还需安装 Python Playwright 和 Edge。

```sh
python -m pip install pillow playwright
npm test
python -X utf8 tests/sync.py
python -X utf8 tests/skill_checks.py
```

- `npm run build` 生成 `dist/components/` 下的可调用模块，并同步两个 Compose 主题入口。
- `npm test` 先构建，再核对索引、源码、规范链接，抽查组件挂载、主题与交互。
- `tests/sync.py` 将规范同步到两份项目技能。`tests/skill_checks.py` 检查内容一致性和验收脚本。
- `python -X utf8 tests/package.py` 按需打包规范、组件源码、项目技能和构建脚本。

完整源码校验运行 `python tests/upstream.py`。展厅单独运行 `npm --prefix demos/web test`。组件故事与可执行样例见[运行说明](demos/README.md)。

## 来源与许可

项目原创内容采用 [CC BY-NC 4.0](LICENSE)。组件、图标、样式与第三方依赖分别保留原有许可。复用时可按[来源记录](components/sources.json)核对具体提交，并查阅[许可与修改说明](NOTICE.md)。
