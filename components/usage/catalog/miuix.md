# Miuix

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

按基础、偏好与材质选模块，核对浮层宿主和实色回退。

点击名称查看参数与示例。按 ID 调用 DesignUI.read 可提取参考文件，实际编译请引用完整模块。

| 用法 | ID | 分类 | 适用场景 |
|---|---|---|---|
| [Badge](../../usage/miuix/basic/badge.md) | `miuix-basic-badge` | 基础组件 | `Badge` 是 Miuix 中的小型状态元素，用于将动态信息（例如未读消息数或待处理请求数）叠加到图标等锚点元素上。参照 Material 3，`BadgedBox` 将 `Badge` 相对其 `content` 定位；徽章可以是一个小圆点（仅图标），也可以包含简短文字。 |
| [BasicComponent](../../usage/miuix/basic/basiccomponent.md) | `miuix-basic-basiccomponent` | 基础组件 | `BasicComponent` 是 Miuix 中的基础标准组件。提供了标题、摘要以及左右两侧的可自定义内容区域，常用于构建列表项、设置项等界面元素。 |
| [BreadcrumbBar](../../usage/miuix/basic/breadcrumbbar.md) | `miuix-basic-breadcrumbbar` | 基础组件 | `BreadcrumbBar` 是 Miuix 中的水平导航组件，以箭头图标分隔显示路径段，每段呈现为胶囊形状。当内容超出可用宽度时，组件会水平滚动而非折叠（考虑到 miuix 通常用于移动设备）。 |
| [Button](../../usage/miuix/basic/button.md) | `miuix-basic-button` | 基础组件 | `Button` 是 Miuix 中的基础交互组件，用于触发操作或事件。提供了多种风格选择，包括主要按钮、次要按钮和文本按钮。 |
| [Card](../../usage/miuix/basic/card.md) | `miuix-basic-card` | 基础组件 | `Card` 是 Miuix 中的基础容器组件，用于承载相关内容和操作。它提供了具有 Miuix 风格的卡片容器，适用于信息展示、内容分组等场景。支持静态显示和交互式两种模式。 |
| [Checkbox](../../usage/miuix/basic/checkbox.md) | `miuix-basic-checkbox` | 基础组件 | `Checkbox` 是 Miuix 中的基础选择组件，支持三种状态：选中、未选中和半选中。它提供了具有动画效果的交互式选择控件，适用于多选场景和配置项的启用与禁用。 |
| [ColorPalette](../../usage/miuix/basic/colorpalette.md) | `miuix-basic-colorpalette` | 基础组件 | `ColorPalette` 默认按 HSV 生成 7 行色块，包括 12 个色相列和可选的灰度列。色板填满可用宽度，高度最多为 180.dp。白色选中圆环的外半径最大为 10.dp，色块较小时会按比例缩小。组件内置透明度滑条和颜色预览。 |
| [ColorPicker](../../usage/miuix/basic/colorpicker.md) | `miuix-basic-colorpicker` | 基础组件 | `ColorPicker` 是 Miuix 中的颜色选择组件，允许用户通过调整色相、饱和度、明度和透明度来选择颜色。组件提供了直观的滑块界面，支持触觉反馈和实时颜色预览。 |
| [Divider](../../usage/miuix/basic/divider.md) | `miuix-basic-divider` | 基础组件 | `Divider` 是 Miuix 中的基础布局组件，用于在列表和布局中分隔内容。提供了水平分割线和垂直分割线两种形式。 |
| [FloatingActionButton](../../usage/miuix/basic/floatingactionbutton.md) | `miuix-basic-floatingactionbutton` | 基础组件 | `FloatingActionButton` 是 Miuix 中的悬浮按钮组件，通常用于展示页面中最重要或最常用的操作。它通常悬浮在界面上方，具有突出的视觉效果，便于用户快速访问。 |
| [FloatingToolbar](../../usage/miuix/basic/floatingtoolbar.md) | `miuix-basic-floatingtoolbar` | 基础组件 | `FloatingToolbar` 是 Miuix 中的悬浮工具栏组件，它将其内容渲染在一个具有圆角背景的容器中，可以水平或垂直排列。实际的屏幕放置由父组件（通常是 `Scaffold`）处理。 |
| [Icon](../../usage/miuix/basic/icon.md) | `miuix-basic-icon` | 基础组件 | `Icon` 是 Miuix 中的基础图标组件，用于在界面中展示各种矢量图标、位图图标或自定义绘制内容。它提供了多种绘制图标的方式，适应不同的图标资源类型。 |
| [IconButton](../../usage/miuix/basic/iconbutton.md) | `miuix-basic-iconbutton` | 基础组件 | `IconButton` 是 Miuix 中的图标按钮组件，用于提供辅助操作的交互点。它们通常用于需要紧凑按钮的场景，如工具栏或图片列表中。 |
| [基础组件](../../usage/miuix/basic/index.md) | `miuix-basic-index` | 基础组件 | `miuix-ui` 提供应用布局、导航、基础控件与 Overlay/Window 浮层。 |
| [NavigationBar](../../usage/miuix/basic/navigationbar.md) | `miuix-basic-navigationbar` | 基础组件 | `NavigationBar` 是 Miuix 中的底部导航栏组件，用于在应用底部创建导航菜单，支持 2 到 5 个导航项，提供不同的显示模式（仅图标、图标和文本、仅选中项显示文本）。 |
| [NavigationRail](../../usage/miuix/basic/navigationrail.md) | `miuix-basic-navigationrail` | 基础组件 | `NavigationRail` 是适用于宽屏设备的侧边导航组件，支持固定收起、固定展开和状态控制三种布局。 |
| [NumberPicker](../../usage/miuix/basic/numberpicker.md) | `miuix-basic-numberpicker` | 基础组件 | `NumberPicker` 是 Miuix 中的基础交互组件，用于通过垂直滚动从一组数字中选择值。选中项居中并高亮显示，周围的项目逐渐淡出并缩小。通过 `wrapAround` 参数支持无限循环滚动。 |
| [OverlayBottomSheet](../../usage/miuix/basic/overlaybottomsheet.md) | `miuix-basic-overlaybottomsheet` | 基础组件 | title: OverlayBottomSheet |
| [OverlayCascadingListPopup](../../usage/miuix/basic/overlaycascadinglistpopup.md) | `miuix-basic-overlaycascadinglistpopup` | 基础组件 | title: OverlayCascadingListPopup |
| [OverlayDialog](../../usage/miuix/basic/overlaydialog.md) | `miuix-basic-overlaydialog` | 基础组件 | title: OverlayDialog |
| [OverlayListPopup](../../usage/miuix/basic/overlaylistpopup.md) | `miuix-basic-overlaylistpopup` | 基础组件 | title: OverlayListPopup |
| [ProgressIndicator](../../usage/miuix/basic/progressindicator.md) | `miuix-basic-progressindicator` | 基础组件 | `ProgressIndicator` 是 Miuix 中的进度指示组件，用于展示操作的进度状态。提供了线性进度条、环形进度条和无限旋转指示器三种样式，适用于不同场景下的加载和进度展示需求。 |
| [PullToRefresh](../../usage/miuix/basic/pulltorefresh.md) | `miuix-basic-pulltorefresh` | 基础组件 | `PullToRefresh` 是 Miuix 中的下拉刷新组件，可为列表和其他可滚动内容提供刷新功能。它采用“状态提升”模式，提供了带动画的交互式刷新指示器，适用于需要刷新数据的各种场景。 |
| [RadioButton](../../usage/miuix/basic/radiobutton.md) | `miuix-basic-radiobutton` | 基础组件 | `RadioButton` 是 Miuix 中的基础选择组件，支持两种状态：选中和未选中。选中时显示对勾动画指示器，未选中时不显示任何指示器。适用于单选场景，即从一组选项中只能选择一个。 |
| [Scaffold](../../usage/miuix/basic/scaffold.md) | `miuix-basic-scaffold` | 基础组件 | `Scaffold` 是 Miuix 中的脚手架组件，用于实现基本设计视觉布局结构。它提供了应用程序界面的基本框架，包括顶部栏、底部栏、悬浮按钮等元素的容器。 |
| [SearchBar](../../usage/miuix/basic/searchbar.md) | `miuix-basic-searchbar` | 基础组件 | `SearchBar` 是 Miuix 中用于用户输入搜索内容的组件。它提供了一个直观且易用的搜索界面，支持展开/收起状态切换以及搜索建议展示。 |
| [Slider](../../usage/miuix/basic/slider.md) | `miuix-basic-slider` | 基础组件 | `Slider` 是 Miuix 中的基础交互组件，用于在连续的数值范围内进行选择。用户可以通过拖动滑块来调整值，适用于诸如音量调节、亮度控制、进度显示等场景。 |
| [SmallTitle](../../usage/miuix/basic/smalltitle.md) | `miuix-basic-smalltitle` | 基础组件 | `SmallTitle` 是 Miuix 中的基础小标题组件，用于快速创建小型标题文本。采用 Miuix 的设计风格，具有预设的字体大小、字重和内边距。 |
| [Snackbar](../../usage/miuix/basic/snackbar.md) | `miuix-basic-snackbar` | 基础组件 | `Snackbar` 是 Miuix 中用于在屏幕底部展示简短提示信息的轻量反馈组件。它可以附带操作按钮（例如“撤销”），并支持多种显示时长。 |
| [Surface](../../usage/miuix/basic/surface.md) | `miuix-basic-surface` | 基础组件 | `Surface` 是 Miuix 中的基础容器组件，用于为应用内容提供一致的背景和边框效果，为界面元素提供统一的视觉基础。支持一些简单的自定义样式。 |
| [Switch](../../usage/miuix/basic/switch.md) | `miuix-basic-switch` | 基础组件 | `Switch` 是 Miuix 中的基础切换组件，用于在两种状态之间进行切换。它提供了具有动画效果的交互式开关控件，适用于设置项的启用与禁用场景。 |
| [TabRow](../../usage/miuix/basic/tabrow.md) | `miuix-basic-tabrow` | 基础组件 | `TabRow` 是 Miuix 中的导航组件，用于创建可横向滚动的标签页。提供了标准样式和带轮廓（Contour）样式两种变体，适用于内容分类和导航场景。 |
| [Text](../../usage/miuix/basic/text.md) | `miuix-basic-text` | 基础组件 | `Text` 组件是 Miuix 中的基础文本组件，用于显示文字内容。支持自定义各种文本样式、对齐方式和装饰效果。 |
| [TextField](../../usage/miuix/basic/textfield.md) | `miuix-basic-textfield` | 基础组件 | `TextField` 是 Miuix 中的基础输入组件，用于接收用户的文本输入。组件提供了丰富的自定义选项，支持标签动画、前置和后置图标等功能。 |
| [Tooltip](../../usage/miuix/basic/tooltip.md) | `miuix-basic-tooltip` | 基础组件 | `Tooltip` 是 Miuix 中用于简短描述锚点元素的组件。参照 Material 3，统一由 `TooltipBox` 将 tooltip 锚定到内容上；你在它的 `tooltip` 槽里填入 `PlainTooltip`（反色表面短标签）或 `RichTooltip`（带可选标题与操作的 surfaceContainer 卡片）。tooltip 在悬停（光标）或长按（触摸）时显示，也可通过 `TooltipState` 以编程方式显示。 |
| [TopAppBar](../../usage/miuix/basic/topappbar.md) | `miuix-basic-topappbar` | 基础组件 | `TopAppBar` 是 Miuix 中的顶部应用栏组件，用于在界面顶部提供导航、标题和操作按钮。支持大标题模式和普通模式，以及滚动时的动态效果。 |
| [WindowBottomSheet](../../usage/miuix/basic/windowbottomsheet.md) | `miuix-basic-windowbottomsheet` | 基础组件 | title: WindowBottomSheet |
| [WindowCascadingListPopup](../../usage/miuix/basic/windowcascadinglistpopup.md) | `miuix-basic-windowcascadinglistpopup` | 基础组件 | title: WindowCascadingListPopup |
| [WindowDialog](../../usage/miuix/basic/windowdialog.md) | `miuix-basic-windowdialog` | 基础组件 | title: WindowDialog |
| [WindowListPopup](../../usage/miuix/basic/windowlistpopup.md) | `miuix-basic-windowlistpopup` | 基础组件 | title: WindowListPopup |
| [ArrowPreference](../../usage/miuix/extended/arrowpreference.md) | `miuix-extended-arrowpreference` | 扩展组件 | `ArrowPreference` 是 Miuix 中的箭头指示组件，通常用于导航或展示更多内容。提供了标题、摘要和右侧箭头图标，支持点击交互，常用于设置项、菜单项或列表项中。 |
| [CheckboxPreference](../../usage/miuix/extended/checkboxpreference.md) | `miuix-extended-checkboxpreference` | 扩展组件 | `CheckboxPreference` 是 Miuix 中的复选框组件，提供了标题、摘要和复选框控件，支持点击交互，常用于多选项设置和选择列表中。 |
| [扩展组件](../../usage/miuix/extended/index.md) | `miuix-extended-index` | 扩展组件 | `miuix-preference` 在 `miuix-ui` 之上提供设置项与下拉菜单。 |
| [OverlayDropdownMenu](../../usage/miuix/extended/overlaydropdownmenu.md) | `miuix-extended-overlaydropdownmenu` | 扩展组件 | title: OverlayDropdownMenu |
| [OverlayDropdownPreference](../../usage/miuix/extended/overlaydropdownpreference.md) | `miuix-extended-overlaydropdownpreference` | 扩展组件 | title: OverlayDropdownPreference |
| [OverlayIconCascadingDropdownMenu](../../usage/miuix/extended/overlayiconcascadingdropdownmenu.md) | `miuix-extended-overlayiconcascadingdropdownmenu` | 扩展组件 | title: OverlayIconCascadingDropdownMenu |
| [OverlayIconDropdownMenu](../../usage/miuix/extended/overlayicondropdownmenu.md) | `miuix-extended-overlayicondropdownmenu` | 扩展组件 | title: OverlayIconDropdownMenu |
| [OverlaySpinnerPreference](../../usage/miuix/extended/overlayspinnerpreference.md) | `miuix-extended-overlayspinnerpreference` | 扩展组件 | title: OverlaySpinnerPreference |
| [RadioButtonPreference](../../usage/miuix/extended/radiobuttonpreference.md) | `miuix-extended-radiobuttonpreference` | 扩展组件 | `RadioButtonPreference` 是 Miuix 中的单选按钮组件，提供标题、摘要和单选按钮控件。它支持点击交互，常用于单选设置和选择列表。选项被选中时，其标题和摘要会以主题色着色。 |
| [RangeSliderPreference](../../usage/miuix/extended/rangesliderpreference.md) | `miuix-extended-rangesliderpreference` | 扩展组件 | `RangeSliderPreference` 是 Miuix 中的范围滑块偏好设置组件，将标题/摘要与范围滑块控件结合在一起。范围滑块放置在 `BasicComponent` 的底部操作区域中，适用于设置界面中需要选择数值范围的场景，如价格筛选、频段选择或双阈值控制。 |
| [SliderPreference](../../usage/miuix/extended/sliderpreference.md) | `miuix-extended-sliderpreference` | 扩展组件 | `SliderPreference` 是 Miuix 中的滑块偏好设置组件，将标题/摘要与滑块控件结合在一起。滑块放置在 `BasicComponent` 的底部操作区域中，适用于设置界面中需要调整数值的场景，如音量、亮度或字体大小控制。 |
| [SwitchPreference](../../usage/miuix/extended/switchpreference.md) | `miuix-extended-switchpreference` | 扩展组件 | `SwitchPreference` 是 Miuix 中的开关组件，提供了标题、摘要和右侧开关控件，支持点击交互，常用于设置项和偏好切换中。 |
| [WindowDropdownMenu](../../usage/miuix/extended/windowdropdownmenu.md) | `miuix-extended-windowdropdownmenu` | 扩展组件 | title: WindowDropdownMenu |
| [WindowDropdownPreference](../../usage/miuix/extended/windowdropdownpreference.md) | `miuix-extended-windowdropdownpreference` | 扩展组件 | title: WindowDropdownPreference |
| [WindowIconCascadingDropdownMenu](../../usage/miuix/extended/windowiconcascadingdropdownmenu.md) | `miuix-extended-windowiconcascadingdropdownmenu` | 扩展组件 | title: WindowIconCascadingDropdownMenu |
| [WindowIconDropdownMenu](../../usage/miuix/extended/windowicondropdownmenu.md) | `miuix-extended-windowicondropdownmenu` | 扩展组件 | title: WindowIconDropdownMenu |
| [WindowSpinnerPreference](../../usage/miuix/extended/windowspinnerpreference.md) | `miuix-extended-windowspinnerpreference` | 扩展组件 | title: WindowSpinnerPreference |
| [GlassBottomSheet](../../usage/miuix/glass/glassbottomsheet.md) | `miuix-glass-glassbottomsheet` | 玻璃组件 | title: GlassBottomSheet |
| [GlassCard](../../usage/miuix/glass/glasscard.md) | `miuix-glass-glasscard` | 玻璃组件 | title: GlassCard |
| [GlassDialog](../../usage/miuix/glass/glassdialog.md) | `miuix-glass-glassdialog` | 玻璃组件 | title: GlassDialog |
| [GlassDropdownPopup](../../usage/miuix/glass/glassdropdownpopup.md) | `miuix-glass-glassdropdownpopup` | 玻璃组件 | title: GlassDropdownPopup |
| [GlassDropdownPreference](../../usage/miuix/glass/glassdropdownpreference.md) | `miuix-glass-glassdropdownpreference` | 玻璃组件 | title: GlassDropdownPreference |
| [GlassFloatingActionButton](../../usage/miuix/glass/glassfloatingactionbutton.md) | `miuix-glass-glassfloatingactionbutton` | 玻璃组件 | `GlassFloatingActionButton` 是圆形悬浮操作按钮，玻璃表面默认使用主题主色。按钮按下时缩放至 90%，松手或取消按压时回弹。 |
| [GlassFloatingToolbar](../../usage/miuix/glass/glassfloatingtoolbar.md) | `miuix-glass-glassfloatingtoolbar` | 玻璃组件 | `GlassFloatingToolbar` 是承载工具栏操作的玻璃悬浮容器，通常配合 Scaffold 使用。 |
| [GlassIconButton](../../usage/miuix/glass/glassiconbutton.md) | `miuix-glass-glassiconbutton` | 玻璃组件 | `GlassIconButton` 是用于工具栏控件和悬浮操作的圆形玻璃按钮。在 GlassTopAppBar 中，它继承顶栏的按钮表面。 |
| [GlassNavigationBar](../../usage/miuix/glass/glassnavigationbar.md) | `miuix-glass-glassnavigationbar` | 玻璃组件 | `GlassNavigationBar` 是用于主要页面切换的悬浮玻璃导航栏，支持独立尾部操作。选中状态和页面导航由调用方管理。 |
| [GlassNavigationRail](../../usage/miuix/glass/glassnavigationrail.md) | `miuix-glass-glassnavigationrail` | 玻璃组件 | `GlassNavigationRail` 是面向宽屏布局的悬浮玻璃侧边栏。展开时是位于起始边的面板，按“图标 + 文字”列出目标；折叠后变为顶部居中的纯文字胶囊，带有展开开关，并采用与 `GlassNavigationBar` 相同的拖拽选择交互。 |
| [GlassPopup](../../usage/miuix/glass/glasspopup.md) | `miuix-glass-glasspopup` | 玻璃组件 | title: GlassPopup |
| [GlassSearchOverlay](../../usage/miuix/glass/glasssearchoverlay.md) | `miuix-glass-glasssearchoverlay` | 玻璃组件 | `GlassSearchOverlay` 是一个全屏液态玻璃搜索浮层组件，包含顶部渐进模糊过渡带、玻璃态搜索输入框胶囊、动画取消按钮以及可滚动的搜索结果容器。 |
| [GlassSecondaryPopup](../../usage/miuix/glass/glasssecondarypopup.md) | `miuix-glass-glasssecondarypopup` | 玻璃组件 | title: GlassSecondaryPopup |
| [GlassTabRow](../../usage/miuix/glass/glasstabrow.md) | `miuix-glass-glasstabrow` | 玻璃组件 | `GlassTabRow` 提供 primary 和 neutral 配色的等宽玻璃标签；`GlassScrollableTabRow` 按标签内容自适应宽度并支持横向滚动；`GlassSegmentedTabRow` 使用相连轨道和滑动指示器。三者的选中状态均由调用方管理。 |
| [GlassTextField](../../usage/miuix/glass/glasstextfield.md) | `miuix-glass-glasstextfield` | 玻璃组件 | `GlassTextField` 是适配 GlassDialog 与 GlassBottomSheet 等半透明玻璃表面的文本输入框。它基于 TextField 并默认使用 `GlassTextFieldDefaults.textFieldColors()`，以在磨砂玻璃背景上保持清晰的容器边界与占位标签对比度。 |
| [GlassTopAppBar](../../usage/miuix/glass/glasstopappbar.md) | `miuix-glass-glasstopappbar` | 玻璃组件 | `GlassTopAppBar` 是支持折叠标题和操作插槽的玻璃顶栏。使用 GlassIconButton 为导航和操作按钮提供一致的样式。 |
| [GlassTransformPopup](../../usage/miuix/glass/glasstransformpopup.md) | `miuix-glass-glasstransformpopup` | 玻璃组件 | title: GlassTransformPopup |
| [Glass 组件](../../usage/miuix/glass/index.md) | `miuix-glass-index` | 玻璃组件 | `miuix-glass` 提供玻璃按钮、导航栏与侧边栏、标签栏、菜单、对话框与底部抽屉。 |
| [组件库](../../usage/miuix/components/index.md) | `miuix-components-index` | 组件库 | Miuix 提供了丰富的 UI 组件，严格遵循 Xiaomi HyperOS 设计规范。每个组件都经过精心设计，确保视觉与交互效果与小米原生体验一致。 |
