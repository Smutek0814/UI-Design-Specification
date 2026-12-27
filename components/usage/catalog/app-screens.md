# 整页界面

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

拆分路由、数据与操作，替换样本数据，分别复验加载、错误和返回。

先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。

| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |
|---|---|---|---|---|
| [Support chat from a launcher bubble](../../web/app-screens/lucian-215-support-chat-from-a-launcher-bubble.html) | `DesignUI.mount(host, 'lucian-215')` | [base.css](../../web/base.css) | input、button、svg、script | Press the chat bubble in the bottom right and pick a quick question |
| [Mini player that docks on scroll](../../web/app-screens/lucian-218-mini-player-that-docks-on-scroll.html) | `DesignUI.mount(host, 'lucian-218')` | [base.css](../../web/base.css) | svg、button、script | Press play, scroll down, then press the mini bar at the bottom |
| [AI answer with traceable sources](../../web/app-screens/lucian-224-ai-answer-with-traceable-sources.html) | `DesignUI.mount(host, 'lucian-224')` | [base.css](../../web/base.css) | script | Rest the pointer on a sentence number or a source card below |
| [AI TL;DR that folds long text](../../web/app-screens/lucian-235-ai-tl-dr-that-folds-long-text.html) | `DesignUI.mount(host, 'lucian-235')` | [base.css](../../web/base.css) | button、svg、script | Press Summarize, then switch to Show original |
| [Status page with uptime bars](../../web/app-screens/lucian-238-status-page-with-uptime-bars.html) | `DesignUI.mount(host, 'lucian-238')` | [base.css](../../web/base.css) | script、button、svg | Rest the pointer on the bars, then press a component name to open its history |
| [Unsaved changes bar](../../web/app-screens/lucian-250-unsaved-changes-bar.html) | `DesignUI.mount(host, 'lucian-250')` | [base.css](../../web/base.css) | a、label、input、button、script | Change a setting, try another menu at the top, then save |
| [Share dialog with link access](../../web/app-screens/lucian-254-share-dialog-with-link-access.html) | `DesignUI.mount(host, 'lucian-254')` | [base.css](../../web/base.css) | svg、button、script | Change who has access, then press Copy link |
| [Drag-to-move kanban cards](../../web/app-screens/lucian-255-drag-to-move-kanban-cards.html) | `DesignUI.mount(host, 'lucian-255')` | [base.css](../../web/base.css) | script | Pick up a card and drop it in another column |
| [Mention list that follows @](../../web/app-screens/lucian-268-mention-list-that-follows.html) | `DesignUI.mount(host, 'lucian-268')` | [base.css](../../web/base.css) | textarea、button、script | Type @ and the first letter of a name in the comment box, then pick a teammate |
| [Type-the-name delete confirmation](../../web/app-screens/lucian-269-type-the-name-delete-confirmation.html) | `DesignUI.mount(host, 'lucian-269')` | [base.css](../../web/base.css) | button、input、script | Press Delete, type the project name and delete it |
| [Detail side panel from a list row](../../web/app-screens/lucian-273-detail-side-panel-from-a-list-row.html) | `DesignUI.mount(host, 'lucian-273')` | [base.css](../../web/base.css) | button、svg、script | Press a row in the list, then use the panel arrows to go to the next customer |
| [AI image generation from noise](../../web/app-screens/lucian-280-ai-image-generation-from-noise.html) | `DesignUI.mount(host, 'lucian-280')` | [base.css](../../web/base.css) | input、button、svg、script | Press Generate, pick a tile, then press Vary |
| [Team invites through to acceptance](../../web/app-screens/lucian-285-team-invites-through-to-acceptance.html) | `DesignUI.mount(host, 'lucian-285')` | [base.css](../../web/base.css) | input、button、svg、script | Enter an email, press Invite and watch it get accepted |
| [Ask-first notification permission](../../web/app-screens/lucian-290-ask-first-notification-permission.html) | `DesignUI.mount(host, 'lucian-290')` | [base.css](../../web/base.css) | svg、button、script | Press Turn on, then Allow in the box that appears above |
| [Usage meter that warns near the limit](../../web/app-screens/lucian-299-usage-meter-that-warns-near-the-limit.html) | `DesignUI.mount(host, 'lucian-299')` | [base.css](../../web/base.css) | button、script | Watch for a moment, then turn on the forecast and rest the pointer on a bar |
| [Drag-to-trash bin](../../web/app-screens/lucian-315-drag-to-trash-bin.html) | `DesignUI.mount(host, 'lucian-315')` | [base.css](../../web/base.css) | button、svg、script | Drag a file onto the bin at the bottom right. With a file focused, Delete works too |
| [Push navigation stack](../../web/app-screens/lucian-324-push-navigation-stack.html) | `DesignUI.mount(host, 'lucian-324')` | [base.css](../../web/base.css) | button、script、svg | Tap a list item, then press ‘Back’ at the top left or drag right from the left edge of the screen |
| [Bottom sheet with three detents](../../web/app-screens/lucian-336-bottom-sheet-with-three-detents.html) | `DesignUI.mount(host, 'lucian-336')` | [base.css](../../web/base.css) | svg、button、script | Drag or fling the top of the sheet. Tap the handle to step through heights |
| [Picture-in-picture corner throw](../../web/app-screens/lucian-347-picture-in-picture-corner-throw.html) | `DesignUI.mount(host, 'lucian-347')` | [base.css](../../web/base.css) | button、svg、script | Press minimize, then throw the small window around or push it off the side |
| [Long-press message peek](../../web/app-screens/lucian-358-long-press-message-peek.html) | `DesignUI.mount(host, 'lucian-358')` | [base.css](../../web/base.css) | button、script、svg | Long-press a conversation row. A short press opens it straight away |
