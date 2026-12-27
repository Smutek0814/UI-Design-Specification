# 活动反馈

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

由实际规则决定可用性、结果与截止时间，移除演示倒计时和虚构记录。

先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。

| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |
|---|---|---|---|---|
| [Don’t-show-today event popup](../../web/promos-rewards/lucian-311-don-t-show-today-event-popup.html) | `DesignUI.mount(host, 'lucian-311')` | [base.css](../../web/base.css) | button、svg、script | Drag the banner sideways, then press Don’t show today |
| [Coin-scratch instant ticket](../../web/promos-rewards/lucian-320-coin-scratch-instant-ticket.html) | `DesignUI.mount(host, 'lucian-320')` | [base.css](../../web/base.css) | canvas、button、script | Rub the silver area with the cursor to scratch it |
| [Flick-to-spin prize wheel](../../web/promos-rewards/lucian-331-flick-to-spin-prize-wheel.html) | `DesignUI.mount(host, 'lucian-331')` | [base.css](../../web/base.css) | svg、button、script | Drag to flick the wheel, or press the Spin button |
| [Unribbon-and-open gift box](../../web/promos-rewards/lucian-342-unribbon-and-open-gift-box.html) | `DesignUI.mount(host, 'lucian-342')` | [base.css](../../web/base.css) | button、svg、script | Press the gift box to open it |
| [Stamp-collecting coffee card](../../web/promos-rewards/lucian-353-stamp-collecting-coffee-card.html) | `DesignUI.mount(host, 'lucian-353')` | [base.css](../../web/base.css) | svg、button、script | Press Stamp several times to fill all ten slots |
| [One-door-a-day advent calendar](../../web/promos-rewards/lucian-364-one-door-a-day-advent-calendar.html) | `DesignUI.mount(host, 'lucian-364')` | [base.css](../../web/base.css) | script、svg | Press the doors up to today to open them, and try a future one too |
| [Fill-to-level-up XP bar](../../web/promos-rewards/lucian-372-fill-to-level-up-xp-bar.html) | `DesignUI.mount(host, 'lucian-372')` | [base.css](../../web/base.css) | script | Press the activity buttons below several times to level up |
| [Growing streak flame](../../web/promos-rewards/lucian-379-growing-streak-flame.html) | `DesignUI.mount(host, 'lucian-379')` | [base.css](../../web/base.css) | svg、button、script | Press Done today to keep your streak going |
| [Glowing unlockable badges](../../web/promos-rewards/lucian-386-glowing-unlockable-badges.html) | `DesignUI.mount(host, 'lucian-386')` | [base.css](../../web/base.css) | button、script、svg | Press Unlock to earn a badge, then press an unlocked badge to flip it |
