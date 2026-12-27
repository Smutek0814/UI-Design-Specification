# 外部设计案例

[CoDesign 的设计规范资源导读](https://codesign.qq.com/hc/article/design-system-references/)给出五个入口。下面用一套相册里的五个具体决定说明如何读这些资料。各节中的布局、取值和测试是本项目的设计判断。厂商资料用于核对方法，配图来自本仓库的 Web Demo。

## 腾讯 TDesign ｜同一个“选中”如何跨实现表达

桌面侧栏选中「山野」，用户又把指针移到「水岸」。如果两处都只靠同一块浅底标记，移开指针之前很难判断当前相册。

TDesign 的公共样式分别定义页面、容器及悬停、按下、选中等状态，各技术栈有各自的组件实现。[公共变量源码](https://github.com/Tencent/tdesign-common/blob/develop/style/web/_variables.less) · [多端组件入口](https://github.com/Tencent/tdesign)

| 用户操作 | 状态归属 | 本项目表达 |
|---|---|---|
| 打开山野 | 导航记录 | 当前项标记、持续底色和程序状态 |
| 指向水岸 | 指针位置 | 临时底色，移出清除 |
| Tab 到草木 | 键盘焦点 | 轮廓独立显示，保留山野的标记 |
| 切换深色 | 主题 | 更新颜色角色，保留相册 ID 与焦点 |

在插件里先把这些用途映射到宿主主题。宿主已有当前行指示时，去掉重复绘制的色条。复验时同时制造选中、悬停与焦点三种状态，再启用强制颜色。

## Google Material ｜相册在不同宽度下怎么展开

样张说明：Android 相册，首张宽幅封面，下方是并列相册与收藏

Material 3 将配色、字形、形状交给主题。列表详情布局则根据可用空间和导航状态安排窗格。[Material 3 主题](https://developer.android.com/develop/ui/compose/designsystems/material3) · [列表与详情](https://developer.android.com/develop/ui/compose/layouts/adaptive/list-detail) · [Compose 命中区](https://developer.android.com/develop/ui/compose/accessibility/api-defaults)

**做法。** 窄窗先选相册再看照片，组名、数量和封面合并为一个目标。进入详情后，若列表和照片都能保留必要宽度，可以恢复并排。把当前相册、照片 ID 和返回目标留在界面状态中。动态颜色只作用于工具，原图保持原色。

**取舍。** 第一张宽幅封面适合浏览精选。若用户在做同等条件下的逐项比较，所有封面恢复同一比例。窗口加宽时先问列表是否有价值，沉浸看图仍可独占画布。

**复验。** 选中第二组第三张图，旋转、收窄、取消返回，再完成返回。检查相册、选中记录和列表位置。当前 Web 原型演示窄屏相册，原生双栏转换另测。

## Apple HIG ｜让导航让出画面，又能随时找回工具

样张说明：iOS 图库，照片之外显示精选标题，下面是缩略图和底部导航

HIG 可用于核对不同设备的导航、排版与输入习惯。Apple 的 iPad 布局案例讨论了分栏、布局变化和未选择状态。[Apple HIG](https://developer.apple.com/design/human-interface-guidelines/) · [iPad 界面组织案例](https://developer.apple.com/videos/play/wwdc2022/10058/)

**手机。** 首图交代内容，图注放到画面下方。常用目的地留在底部，详情的返回、收藏和信息靠近当前对象。放大文字时让图注换行。操作图标通过名称说明行为。

**桌面。** 保留同一照片 ID，把相邻内容放入胶片条，参数放在检查器中。左右键逐张移动，Esc 退回图库。关闭检查器时让画布恢复可用空间。

样张说明：macOS 查看器的深色画布、胶片条和检查器

**复验。** 连续翻三张后收藏，再关信息栏并返回。核对收藏对象和返回位置。系统返回手势中断、动态字体和 VoiceOver 要在对应设备复核。

## Microsoft Fluent ｜常驻区域与临时界面怎么分层

样张说明：Windows 图库，左侧按相册导航，上方按内容筛选，照片和图注共用列线

Fluent 的布局说明讨论间距、对齐与适配，Windows 的材质文档区分应用背景和临时表面。模态对话框另有焦点与关闭规则。[Fluent 2 布局](https://fluent2.microsoft.design/layout) · [Windows 材质](https://learn.microsoft.com/en-us/windows/apps/design/signature-experiences/materials) · [对话框](https://fluent2.microsoft.design/components/web/react/core/dialog/usage)

**做法。** 侧栏负责位置，搜索负责范围，内容区负责结果。让图注贴近对应缩略图，主工作区用稳定实底。右键菜单可以盖住局部内容，检查器必须给画布让出空间。需要阻断操作时，明确询问「删除原文件」还是「移出相册」。

**复验。** 关闭透明，窗口左右吸附，Tab 走到最后一行。在弹窗里取消后应返回原命令。没有实际窗口权限的 Web 页面应保留浏览器的窗口操作。

## IBM Design Language ｜从作品浏览转到文件管理

样张说明：等宽缩略图、文件名和右对齐容量

IBM 2x Grid 用重复的比例组织空间，Carbon 数据表把选择、行操作、排序与批量命令组织在表格内。[2x Grid](https://www.ibm.com/design/language/2x-grid/) · [Carbon 表格](https://carbondesignsystem.com/components/data-table/usage/) · [Carbon 排版](https://carbondesignsystem.com/elements/typography/overview/)

**试排。** 先固定缩略图宽度，把空间留给文件名。时间和容量按最长值预留。点击容量表头改变排序并公开方向。选择两项后，批量操作与选择数量相邻。跨页全选须说明是本页还是全部匹配。

**反例。** 已选 8 张，筛选后仅 3 张可见。若仍保留 8 张，提示「已选 8 张，其中 5 张被筛选隐藏」，提供清除入口。执行失败只保留失败项供重试。比较精度另参考[Ant Design 数字对齐](https://ant.design/docs/spec/alignment-cn)。

**复验。** 按原始字节排序，核对单位转换和四舍五入。键盘改变选择，检查排序后选择身份。窄窗保留比较列或局部横滚。图中是静态试排，批量处理为接入规则。

## 一处冲突怎样裁决

| 遇到的选择 | 决定依据 | 复验办法 |
|---|---|---|
| 画册大图或等宽网格 | 欣赏构图给主图面积，逐项筛选保持同尺度 | 同一批图分别找封面和重复文件 |
| 品牌色或系统色 | 产品图形保留识别，系统与宿主控件使用语义资源 | 切换系统主题，核对当前项、错误和焦点 |
| 浮层或独立面板 | 暂时选择用菜单，持续比较用并排区域 | 连续查看五项，统计重复开关次数 |
| 滑动快捷操作或显式命令 | 高频手势保留同义入口 | 单手、键盘与读屏分别恢复误操作 |
| 密度或命中面积 | 分开定义图形大小和实际热区 | 检查相邻目标与替代入口，核对 [WCAG 2.2](https://www.w3.org/TR/WCAG22/) |

新增案例须写出原始问题、来源链接、本项目采取的措施、放弃该方案的条件，以及能推翻当前判断的试验。厂商截图只说明当时的画面，行为结论要有操作或文档依据。
