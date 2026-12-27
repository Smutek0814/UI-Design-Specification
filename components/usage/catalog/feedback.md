# 结果反馈

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

区分首次为空、筛选为空和失败，按实际情况提供创建、清除或重试。

先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。

| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |
|---|---|---|---|---|
| [Empty folder that swallows paper](../../web/feedback/lucian-088-empty-folder-that-swallows-paper.html) | `DesignUI.mount(host, 'lucian-088')` | [base.css](../../web/base.css) | button、svg、script | Hover a template button and then press it to create your first project. Delete them all with the trash icons to bring the empty screen back |
| [404 that fixes the typo](../../web/feedback/lucian-089-404-that-fixes-the-typo.html) | `DesignUI.mount(host, 'lucian-089')` | [base.css](../../web/base.css) | svg、button、script | Move the mouse over the card to turn the compass. Press a similar address below to fix the typo in the address bar |
| [Error widget that plugs back in](../../web/feedback/lucian-090-error-widget-that-plugs-back-in.html) | `DesignUI.mount(host, 'lucian-090')` | [base.css](../../web/base.css) | svg、button、script | Wait and it retries on its own, or press “Retry now” to try right away. The first retry fails and the second one connects |
| [Offline message queue](../../web/feedback/lucian-091-offline-message-queue.html) | `DesignUI.mount(host, 'lucian-091')` | [base.css](../../web/base.css) | button、svg、form、input、script | Send a few messages while offline, then turn on the Wi‑Fi switch in the top right. Turn it off again to go back offline |
| [Empty search that loosens filters](../../web/feedback/lucian-092-empty-search-that-loosens-filters.html) | `DesignUI.mount(host, 'lucian-092')` | [base.css](../../web/base.css) | label、svg、input、button、script | Press a “N results” button on the empty screen or the × on a filter chip. Change the search to a misspelling like “runer” to get a spelling suggestion |
| [Celebration when every task is done](../../web/feedback/lucian-093-celebration-when-every-task-is-done.html) | `DesignUI.mount(host, 'lucian-093')` | [base.css](../../web/base.css) | svg、button、canvas、script | Check the two remaining tasks. “Try again” on the celebration screen brings back the starting state |
| [First-run empty state](../../web/feedback/lucian-440-first-run-empty-state.html) | `DesignUI.mount(host, 'lucian-440')` | [base.css](../../web/base.css) | svg、button、script | Press “Create first project” |
