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

## 四端相册 Demo

下载仓库后打开 [demos/index.html](demos/index.html)。在图库中搜索「雪峰」，进入详情切换收藏，再换一个平台查看「个人收藏」。四种布局在页面内共享收藏，刷新后恢复示例数据。

### Windows · 按内容查找

导航确定相册，顶部输入框搜索，筛选条切换风景类别。网格下方显示名称与分组，列表模式适合逐条核对。

![Windows 的相册导航与三列照片网格](demos/previews/windows.webp)

| iOS · 先看一张作品 | Android · 先选一组照片 |
| :---: | :---: |
| ![iOS 精选照片和下方图注及缩略图](demos/previews/ios.webp) | ![Android 宽幅相册封面和分组入口](demos/previews/android.webp) |

### macOS · 对照细节

左右键逐张切换，信息按钮展开或收起检查器，Esc 回到图库。

![macOS 深色查看器、右侧检查器与胶片条](demos/previews/macos.webp)

四端相册均为 Web 原型，风光图为 AI 生成素材。筛选与收藏分别改编自 [Lucian 292](components/web/sections/lucian-292-filter-and-reflow-gallery.html) 和 [Lucian 022](components/web/selection/lucian-022-heart-burst-like.html)。[页面实现](demos/gallery.js) · [平台规则](docs/个人UI设计规范.md)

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
