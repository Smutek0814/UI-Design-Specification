# 通知

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

按事件 ID 合并重复通知，区分紧急程度，持久化必要的恢复操作。

先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。

| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |
|---|---|---|---|---|
| [Stacking toasts](../../web/notifications/lucian-070-stacking-toasts.html) | `DesignUI.mount(host, 'lucian-070')` | [base.css](../../web/base.css) | button、script、svg | Fire a few toasts with the buttons above, then hover the stack to fan it out. Swipe a toast sideways or close it with × |
| [Swipe-to-delete with undo](../../web/notifications/lucian-071-swipe-to-delete-with-undo.html) | `DesignUI.mount(host, 'lucian-071')` | [base.css](../../web/base.css) | button、svg、script | Drag a row left to delete it, or hover a row and press the trash icon. Delete a few, then press Undo to bring them all back. With a keyboard, press Delete on a row |
| [Collapsing inline alerts](../../web/notifications/lucian-072-collapsing-inline-alerts.html) | `DesignUI.mount(host, 'lucian-072')` | [base.css](../../web/base.css) | svg、button、script | Dismiss alerts with ×, and open the log with Details on the error. After clearing them all, use “Show alerts again” |
| [Rolling announcement banner](../../web/notifications/lucian-073-rolling-announcement-banner.html) | `DesignUI.mount(host, 'lucian-073')` | [base.css](../../web/base.css) | button、svg、script | Watch the announcements roll, or advance them with the arrow. Close it with ×, then reopen it with the bell in the top right |
| [Notification bell dropdown](../../web/notifications/lucian-074-notification-bell-dropdown.html) | `DesignUI.mount(host, 'lucian-074')` | [base.css](../../web/base.css) | button、svg、script | Wait a moment for a new notification. Click items to mark them read, then try “Mark all read” and fold the list with the bell. Esc closes it too |
| [Upload progress panel](../../web/notifications/lucian-075-upload-progress-panel.html) | `DesignUI.mount(host, 'lucian-075')` | [base.css](../../web/base.css) | button、svg、script | Press “Upload files” to start. When the video fails midway, press retry, and click the panel header to fold and unfold it |
| [Gliding tooltip](../../web/notifications/lucian-076-gliding-tooltip.html) | `DesignUI.mount(host, 'lucian-076')` | [base.css](../../web/base.css) | button、svg、script | Move the cursor over the buttons on both toolbars, slowly and then quickly. Tab moves the tooltip too, and Esc hides it |
| [Reaction popover](../../web/notifications/lucian-077-reaction-popover.html) | `DesignUI.mount(host, 'lucian-077')` | [base.css](../../web/base.css) | button、svg、script | Pick an emoji in the open popover. Reopen it with the smiley button, and click existing chips to add or remove your reaction. Arrow keys move inside the popover |
| [Swipe-to-reply chat](../../web/notifications/lucian-078-swipe-to-reply-chat.html) | `DesignUI.mount(host, 'lucian-078')` | [base.css](../../web/base.css) | button、svg、form、input、script | Drag a message from the other person to the right, or hover it and press the reply arrow. Type in the composer below and press Enter to get a reply |
| [Toast notifications](../../web/notifications/lucian-435-toast-notifications.html) | `DesignUI.mount(host, 'lucian-435')` | [base.css](../../web/base.css) | button、script、svg | Press Save a few times, then hover the toasts. Swipe one sideways to dismiss |
| [Delete confirmation](../../web/notifications/lucian-436-delete-confirmation.html) | `DesignUI.mount(host, 'lucian-436')` | [base.css](../../web/base.css) | button、script、svg | Press Delete. Cancel or Esc also closes it |
| [Tooltip](../../web/notifications/lucian-437-tooltip.html) | `DesignUI.mount(host, 'lucian-437')` | [base.css](../../web/base.css) | button、svg、script | Move the pointer slowly across the buttons. Tab focus shows it too, and Esc closes it |
| [Tool call approval](../../web/notifications/lucian-455-tool-call-approval.html) | `DesignUI.mount(host, 'lucian-455')` | [base.css](../../web/base.css) | svg、label、input、button、script | Turn on Always allow and press Allow, or press Deny |
| [Dynamic Island](../../web/notifications/lucian-459-dynamic-island.html) | `DesignUI.mount(host, 'lucian-459')` | [base.css](../../web/base.css) | button、svg、script | Tap the pill to expand it, swipe sideways to switch activities |
| [Fuzzy fly 47](../../web/notifications/galaxy-2535-activeicedigital-fuzzy-fly-47.html) | `DesignUI.mount(host, 'galaxy-2535')` | 片段自带 | 查看结构 | 观察动画 |
| [Slimy vampirebat 16](../../web/notifications/galaxy-2536-fujitawa-slimy-vampirebat-16.html) | `DesignUI.mount(host, 'galaxy-2536')` | 片段自带 | button、svg | 指针悬停、点击按钮、观察动画 |
| [Funny impala 78](../../web/notifications/galaxy-2537-gianluks90-funny-impala-78.html) | `DesignUI.mount(host, 'galaxy-2537')` | 片段自带 | 查看结构 | 观察动画 |
| [Tasty ape 73](../../web/notifications/galaxy-2538-jkhuger-tasty-ape-73.html) | `DesignUI.mount(host, 'galaxy-2538')` | 片段自带 | 查看结构 | 指针悬停、观察动画 |
| [Quiet puma 22](../../web/notifications/galaxy-2539-john-cfo-quiet-puma-22.html) | `DesignUI.mount(host, 'galaxy-2539')` | 片段自带 | svg | 观察动画 |
| [Tiny mayfly 20](../../web/notifications/galaxy-2540-m4nt-tiny-mayfly-20.html) | `DesignUI.mount(host, 'galaxy-2540')` | 片段自带 | 查看结构 | 指针悬停、观察动画 |
| [Curvy mole 83](../../web/notifications/galaxy-2541-mazonthemoon-curvy-mole-83.html) | `DesignUI.mount(host, 'galaxy-2541')` | 片段自带 | 查看结构 | 指针悬停、观察动画 |
| [Swift fireant 79](../../web/notifications/galaxy-2542-mijailvillegas-swift-fireant-79.html) | `DesignUI.mount(host, 'galaxy-2542')` | 片段自带 | 查看结构 | 指针悬停、观察动画 |
| [Ugly walrus 48](../../web/notifications/galaxy-2543-praashoo7-ugly-walrus-48.html) | `DesignUI.mount(host, 'galaxy-2543')` | 片段自带 | 查看结构 | 观察动画 |
| [White eagle 79](../../web/notifications/galaxy-2544-sameer2244-white-eagle-79.html) | `DesignUI.mount(host, 'galaxy-2544')` | 片段自带 | svg | 观察动画 |
| [Massive dingo 46](../../web/notifications/galaxy-2545-santaval-massive-dingo-46.html) | `DesignUI.mount(host, 'galaxy-2545')` | 片段自带 | svg | 指针悬停、观察动画 |
| [Weak rattlesnake 4](../../web/notifications/galaxy-2546-stealthworm-weak-rattlesnake-4.html) | `DesignUI.mount(host, 'galaxy-2546')` | 片段自带 | svg | 指针悬停、观察动画 |
| [Nervous zebra 0](../../web/notifications/galaxy-2547-wittyhydra-nervous-zebra-0.html) | `DesignUI.mount(host, 'galaxy-2547')` | 片段自带 | button | 指针悬停、点击按钮、观察动画 |
| [Smooth seahorse 63](../../web/notifications/galaxy-2548-yaya12085-smooth-seahorse-63.html) | `DesignUI.mount(host, 'galaxy-2548')` | 片段自带 | svg、button | 指针悬停、按下并释放、点击按钮、观察动画 |
| [Terrible shrimp 45](../../web/notifications/galaxy-2549-ahmed150up-terrible-shrimp-45.html) | `DesignUI.mount(host, 'galaxy-2549')` | 片段自带 | svg | 观察动画 |
| [Gentle octopus 87](../../web/notifications/galaxy-2550-alexruix-gentle-octopus-87.html) | `DesignUI.mount(host, 'galaxy-2550')` | 片段自带 | svg | 观察动画 |
| [Quiet liger 31](../../web/notifications/galaxy-2551-andrew-demchenk0-quiet-liger-31.html) | `DesignUI.mount(host, 'galaxy-2551')` | 片段自带 | svg | 观察动画 |
| [Red goat 27](../../web/notifications/galaxy-2552-devsleonardo-red-goat-27.html) | `DesignUI.mount(host, 'galaxy-2552')` | 片段自带 | svg | 指针悬停、观察动画 |
| [White cat 52](../../web/notifications/galaxy-2553-guilhermeyohan-white-cat-52.html) | `DesignUI.mount(host, 'galaxy-2553')` | 片段自带 | 查看结构 | 观察动画 |
| [Unlucky bird 53](../../web/notifications/galaxy-2554-jyefu013-unlucky-bird-53.html) | `DesignUI.mount(host, 'galaxy-2554')` | 片段自带 | button | 指针悬停、点击按钮、观察动画 |
| [Warm deer 90](../../web/notifications/galaxy-2555-newbiners-warm-deer-90.html) | `DesignUI.mount(host, 'galaxy-2555')` | 片段自带 | 查看结构 | 观察动画 |
| [Gentle kangaroo 69](../../web/notifications/galaxy-2556-tursynbek-gentle-kangaroo-69.html) | `DesignUI.mount(host, 'galaxy-2556')` | 片段自带 | 查看结构 | 指针悬停、观察动画 |
| [Stupid shrimp 89](../../web/notifications/galaxy-2557-yaroslavas2001-stupid-shrimp-89.html) | `DesignUI.mount(host, 'galaxy-2557')` | 片段自带 | svg、button | 指针悬停、点击按钮、观察动画 |
