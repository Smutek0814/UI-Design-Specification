# Mochi

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

先核对源码所在模块与目标平台，再用产品状态驱动控件。

点击名称查看参数与示例。按 ID 调用 DesignUI.read 可提取参考文件，实际编译请引用完整模块。

| 用法 | ID | 分类 | 适用场景 |
|---|---|---|---|
| [徽标、头像与仪表](../../usage/mochi/components/badge.md) | `mochi-components-badge` | 数据展示 | 角标显示未读数或小红点，头像代表一个人或一个群，仪表显示电量、温度这类有上下限的数值。 |
| [MochiBrowserSheet](../../usage/mochi/components/browser-sheet.md) | `mochi-components-browser-sheet` | 反馈 | 在应用里用底部面板打开网页，看完关掉就回到原来的页面。需要把网页放进自己的布局时，用 `MochiBrowserView`。 |
| [按钮](../../usage/mochi/components/button.md) | `mochi-components-button` | 操作 | 按钮用来触发一个操作。`MochiButton` 显示文字，`MochiIconButton` 只显示图标。 |
| [日历](../../usage/mochi/components/calendar.md) | `mochi-components-calendar` | 输入与选择 | 直接显示在页面里的月历，可以选一天，也可以选一段日期。左右滑动翻月，点标题里的年月可以快速跳转。 |
| [堆叠卡片](../../usage/mochi/components/card-stack.md) | `mochi-components-card-stack` | 数据展示 | 把同一组通知或卡片叠在一起，点一下展开成列表，适合通知较多但不想占满屏幕的地方。 |
| [MochiChart](../../usage/mochi/components/chart.md) | `mochi-components-chart` | 数据展示 | 在页面或卡片里显示数据。三种图表各有用途： |
| [选择芯片](../../usage/mochi/components/chip.md) | `mochi-components-chip` | 操作 | 小号的胶囊标签，用来筛选内容或显示已经添加的条件。 |
| [颜色选择](../../usage/mochi/components/color-picker.md) | `mochi-components-color-picker` | 输入与选择 | 让用户选择颜色。 |
| [MochiComposerBar](../../usage/mochi/components/composer-bar.md) | `mochi-components-composer-bar` | 导航 | 聊天、评论或对话助手页面底部的输入栏，包含输入框、「+」按钮和发送按钮。普通表单用文字输入。 |
| [上下文菜单](../../usage/mochi/components/context-menu.md) | `mochi-components-context-menu` | 操作 | 长按卡片、图片或消息，或者用鼠标右键点击它们时，显示预览和相关操作。点击按钮打开的菜单用下拉菜单，选中文字后的横向操作条用编辑菜单。 |
| [MochiDateRangeField](../../usage/mochi/components/date-range-field.md) | `mochi-components-date-range-field` | 输入与选择 | 显示一段日期的小按钮，点击后弹出月历，先点起点，再点终点。适合入住和离开、请假、出行，常放在列表行尾。 |
| [桌面窗口与顶栏导航](../../usage/mochi/components/desktop-window.md) | `mochi-components-desktop-window` | 导航 | > 桌面端处于 Alpha 阶段，本页的接口可能在任何版本中改变。 |
| [对话框](../../usage/mochi/components/dialog.md) | `mochi-components-dialog` | 反馈 | 在屏幕中间弹出，请用户确认操作、了解重要信息或输入一小段内容。 |
| [下拉菜单](../../usage/mochi/components/dropdown.md) | `mochi-components-dropdown` | 通用组件 | 点击按钮后显示一列操作或选项。可以按住按钮直接滑到某一项再松手。 |
| [编辑菜单与文本工具栏](../../usage/mochi/components/edit-menu.md) | `mochi-components-edit-menu` | 操作 | 显示在文字或内容上方的一排横向操作，例如剪切、复制和粘贴。 |
| [MochiEditableGrid](../../usage/mochi/components/editable-grid.md) | `mochi-components-editable-grid` | 导航 | 可以长按拖动排序的卡片网格，适合快捷操作、小工具这类数量不多的内容。卡片还可以占用多列，拖动底部的手柄或点击它来调整宽度。 |
| [可展开的长文字](../../usage/mochi/components/expandable-text.md) | `mochi-components-expandable-text` | 通用组件 | 长文字先显示前几行，末尾是「展开」，点一下看全文，再点「收起」恢复。适合简介、评论和更新说明。文字本来就放得下时，不会出现「展开」。 |
| [分步引导](../../usage/mochi/components/guide-host.md) | `mochi-components-guide-host` | 通用组件 | `ui.feice.mochi.navigation.MochiGuideHost` 在目标控件旁显示提示，其他区域用遮罩压暗。用户仍然操作原来的控件。应用决定何时开始、哪一步已经完成以及是否记住进度。只需说明一个按钮时，可以用工具提示或提示气泡。 |
| [图标](../../usage/mochi/components/icons.md) | `mochi-components-icons` | 通用组件 | 按名称显示图标，内置 Lucide 的 2,170 个图标。需要单独添加 `mochi-icons` 模块。 |
| [MochiIntField](../../usage/mochi/components/int-field.md) | `mochi-components-int-field` | 输入与选择 | 输入一个整数，适合端口号、预算这类范围较大的值。范围很小时用步进器，点按钮就能调整。 |
| [MochiIntensitySlider](../../usage/mochi/components/intensity-slider.md) | `mochi-components-intensity-slider` | 输入与选择 | 调整强弱程度的滑块，适合推理强度、效果强度这类「越往右越强」的设置。接近最大时会出现流动的光效。可以连续调整，也可以分成几档。 |
| [列表与详情](../../usage/mochi/components/list-detail.md) | `mochi-components-list-detail` | 数据展示 | 宽屏上左边显示列表、右边显示详情，窄屏上一次只显示一个。适合邮件、设置这类应用。 |
| [列表](../../usage/mochi/components/list.md) | `mochi-components-list` | 数据展示 | 分组列表把设置项、键值和入口放进圆角卡片。`MochiListSection` 是卡片，`MochiListRow` 是其中一行。 |
| [加载更多](../../usage/mochi/components/load-more.md) | `mochi-components-load-more` | 通用组件 | 放在长列表最后一行，告诉用户下一页正在加载、加载失败，或者没有更多了。快滑到底时可以自动加载。 |
| [MochiLoadingButton](../../usage/mochi/components/loading-button.md) | `mochi-components-loading-button` | 操作 | 点击后会显示转圈的按钮，适合登录、发送验证码这类要等一会儿的操作。加载时不能重复点击，完成后恢复原样。 |
| [MochiLogView](../../usage/mochi/components/log-view.md) | `mochi-components-log-view` | 通用组件 | 显示构建输出、诊断信息等只读日志，新内容到来时可以自动滚到底部。记录很多时也能流畅滚动，文字可以选取。 |
| [M3Switch](../../usage/mochi/components/m3-switch.md) | `mochi-components-m3-switch` | 输入与选择 | 这组组件在 `mochi-material3` 模块里，包名 `ui.feice.mochi.material3`。它们按 Material 3 的几何绘制（52×32 轨道、会变大小的拇指、G2 圆角盒），组件本身不调用 Material 3 的控件，配色读自 `MochiTheme.colorScheme` 的同名角色。需要 Material 3 的外观与动效时使用；不需要 M3 形变时用 `MochiSwitch` 家族。 |
| [MochiMarkdown](../../usage/mochi/components/markdown.md) | `mochi-components-markdown` | 通用组件 | 把 Markdown 文字按当前主题显示出来，适合更新日志、协议和 README。字体、颜色跟随主题，深色模式不用另外处理。 |
| [MochiMarqueeText](../../usage/mochi/components/marquee-text.md) | `mochi-components-marquee-text` | 通用组件 | 放不下时自动滚动的单行文字，适合歌名、文件名这类不想截断的标题。放得下时保持静止。 |
| [聊天气泡](../../usage/mochi/components/message-bubble.md) | `mochi-components-message-bubble` | 通用组件 | 聊天页里的消息气泡。自己发的靠右，收到的靠左，同一个人连续发的几条会靠在一起。 |
| [大标题页面与搜索栏](../../usage/mochi/components/navbar.md) | `mochi-components-navbar` | 导航 | 标题骨架是一个完整的可滚动页面，包含顶栏、标题和返回按钮的位置。大标题在上滑时收进顶栏。 |
| [常驻侧栏](../../usage/mochi/components/navigation-rail.md) | `mochi-components-navigation-rail` | 导航 | 固定在屏幕侧边的导航栏，适合平板、横屏和桌面窗口，用来切换几个主要页面。 |
| [轮播与页面指示器](../../usage/mochi/components/pager.md) | `mochi-components-pager` | 导航 | 横向滑动浏览一组卡片，并用圆点显示当前在第几页。 |
| [滚筒与时间日期](../../usage/mochi/components/picker.md) | `mochi-components-picker` | 输入与选择 | 用滚轮选择时间、日期、时长或一组有顺序的选项。 |
| [弹出层、确认与轮盘菜单](../../usage/mochi/components/popover.md) | `mochi-components-popover` | 通用组件 | 从按钮或其他内容旁边弹出一小块界面，不离开当前页面。按用途选择： |
| [隐私遮罩](../../usage/mochi/components/privacy.md) | `mochi-components-privacy` | 通用组件 | 遮住余额、手机号、照片等敏感内容，点击后再显示。遮住时屏幕上不会画出原内容，截图也无法还原，读屏同样读不到。 |
| [单选按钮](../../usage/mochi/components/radio-button.md) | `mochi-components-radio-button` | 输入与选择 | 从几个选项里只选一个，适合选项需要说明、或希望全部列出来的情况。选项很短时用分段选择器，可以选多个时用勾选框。 |
| [下拉刷新、空状态与加载进度](../../usage/mochi/components/refresh.md) | `mochi-components-refresh` | 通用组件 | 告诉用户正在加载、加载到哪里，或者没有内容。 |
| [滚动指示器、滚动过渡、弹性头图与速度模糊](../../usage/mochi/components/scroll-effects.md) | `mochi-components-scroll-effects` | 通用组件 | 给滚动内容添加效果，可以单独使用： |
| [分段选择器](../../usage/mochi/components/segmented.md) | `mochi-components-segmented` | 通用组件 | 从两到五个短选项里选一个，切换后立即生效，例如「日、周、月」。所有选项始终可见，也可以拖着选中块滑动选择。 |
| [选择卡片与缩小预览](../../usage/mochi/components/select-frame.md) | `mochi-components-select-frame` | 通用组件 | 可以单选的预览卡片，适合选择主题、壁纸或布局。 |
| [表现力形状与变形](../../usage/mochi/components/shapes.md) | `mochi-components-shapes` | 通用组件 | 卡片和按钮使用的平滑圆角，以及花瓣形、星形等可以互相变形的形状。 |
| [MochiShareSheet](../../usage/mochi/components/share-sheet.md) | `mochi-components-share-sheet` | 反馈 | 应用自己的分享面板，可以显示常用联系人、分享目标和一列操作。只需要交给系统处理时，直接使用系统分享即可。 |
| [MochiSheet](../../usage/mochi/components/sheet.md) | `mochi-components-sheet` | 反馈 | 底部面板从屏幕底部升起，用来编辑、选择或完成一小段流程，不离开当前页面。 |
| [侧边栏](../../usage/mochi/components/sidebar.md) | `mochi-components-sidebar` | 导航 | 用 `MochiSidebarLayout` 在内容左侧显示导航、会话列表或文件夹。手机可用推开式或浮动式抽屉，平板可让侧栏与正文并排显示。组件位于 `ui.feice.mochi.navigation`。 |
| [MochiSlider](../../usage/mochi/components/slider.md) | `mochi-components-slider` | 输入与选择 | 拖动来调整数值，适合音量、亮度这类不需要精确数字的设置。 |
| [图片灯箱与焦点镜头](../../usage/mochi/components/spotlight.md) | `mochi-components-spotlight` | 通用组件 | 看清图片的两种方式： |
| [读数](../../usage/mochi/components/stat.md) | `mochi-components-stat` | 通用组件 | 一个数值，后面跟着小字单位，下面是名称，例如「24 ms」和「延迟」，或者「128」和「关注」。它直接放在页面背景上，不带卡片和图标。 |
| [MochiStepper](../../usage/mochi/components/stepper.md) | `mochi-components-stepper` | 通用组件 | 用减号和加号按钮调整一个整数，适合份数、人数这类范围不大的值。长按按钮会连续加减，到达上下限时对应的按钮不可用。 |
| [MochiSuggestionField](../../usage/mochi/components/suggestion-field.md) | `mochi-components-suggestion-field` | 输入与选择 | 带候选列表的输入框，例如搜索历史或标签补全。获得焦点后，候选显示在输入框下方，后面的内容会往下移。 |
| [实色容器与分隔线](../../usage/mochi/components/surface.md) | `mochi-components-surface` | 通用组件 | 带底色和形状的基础容器，用来搭建库里没有的卡片或色块。里面的文字会自动使用合适的颜色，内边距需要自己添加。 |
| [MochiSwitch](../../usage/mochi/components/switch.md) | `mochi-components-switch` | 输入与选择 | 放在列表行里时，让整行可点会更容易操作，下面有例子。 |
| [符号效果](../../usage/mochi/components/symbol-effects.md) | `mochi-components-symbol-effects` | 通用组件 | 让图标动起来，用来回应操作或表示状态。 |
| [页内标签](../../usage/mochi/components/tab-row.md) | `mochi-components-tab-row` | 导航 | 页面里的一排文字标签，用来切换同一主题下的内容，例如「全部、未读、已归档」。标签较多或文字较长时，设置 `scrollable = true` 横向滚动。 |
| [MochiTabBar](../../usage/mochi/components/tabbar.md) | `mochi-components-tabbar` | 导航 | 底部标签栏在应用的几个主要页面之间切换。屏幕较宽时，它自动变成侧栏。 |
| [MochiTaskProgressCard](../../usage/mochi/components/task-progress-card.md) | `mochi-components-task-progress-card` | 反馈 | 显示一个正在进行的任务，例如下载、导出或同步，包含名称、状态、进度和取消按钮。只需要一条进度时用进度条。 |
| [文字输入](../../usage/mochi/components/textfield.md) | `mochi-components-textfield` | 输入与选择 | 输入文字。按使用的地方选择： |
| [顶部提示与横幅通知](../../usage/mochi/components/toast.md) | `mochi-components-toast` | 反馈 | 从屏幕顶部出现、几秒后自动消失，不影响用户继续操作。 |
| [工具栏与长按确认](../../usage/mochi/components/toolbar.md) | `mochi-components-toolbar` | 操作 | 页面底部的一排操作。先用 `MochiToolbarScaffold` 包住页面，再选择合适的工具栏： |
| [工具提示](../../usage/mochi/components/tooltip.md) | `mochi-components-tooltip` | 通用组件 | 长按或鼠标悬停时，显示一句简短说明，适合只有图标的按钮。普通点击仍然执行按钮自己的操作。 |
