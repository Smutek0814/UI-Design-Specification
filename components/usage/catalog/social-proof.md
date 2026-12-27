# 评价展示

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

使用获准展示的真实内容，说明来源，支持暂停轮播和完整阅读。

先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。

| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |
|---|---|---|---|---|
| [Two-column testimonial wall](../../web/social-proof/lucian-207-two-column-testimonial-wall.html) | `DesignUI.mount(host, 'lucian-207')` | [base.css](../../web/base.css) | script | Rest the pointer on one of the flowing review cards |
| [Webinar sign-up card with a growing crowd](../../web/social-proof/lucian-210-webinar-sign-up-card-with-a-growing-crowd.html) | `DesignUI.mount(host, 'lucian-210')` | [base.css](../../web/base.css) | button、svg、script | Rest the pointer on the avatar stack, then save your seat |
| [Open-source star button with star history](../../web/social-proof/lucian-222-open-source-star-button-with-star-history.html) | `DesignUI.mount(host, 'lucian-222')` | [base.css](../../web/base.css) | svg、button、script | Press the Star button below |
| [Cycling customer logo wall](../../web/social-proof/lucian-234-cycling-customer-logo-wall.html) | `DesignUI.mount(host, 'lucian-234')` | [base.css](../../web/base.css) | script、svg | Rest the pointer on a logo cell |
| [Tap-to-verify security badges](../../web/social-proof/lucian-243-tap-to-verify-security-badges.html) | `DesignUI.mount(host, 'lucian-243')` | [base.css](../../web/base.css) | script、svg、button | Press a badge to flip it, then press Verify |
| [Recent purchase notification](../../web/social-proof/lucian-253-recent-purchase-notification.html) | `DesignUI.mount(host, 'lucian-253')` | [base.css](../../web/base.css) | button、svg、script | When a notice appears, rest the pointer on it to pause it, then try the close button |
| [Review filter by star bars](../../web/social-proof/lucian-261-review-filter-by-star-bars.html) | `DesignUI.mount(host, 'lucian-261')` | [base.css](../../web/base.css) | script、button、svg | Press a star bar to filter reviews, and try Helpful too |
| [Customer logo strip](../../web/social-proof/lucian-421-customer-logo-strip.html) | `DesignUI.mount(host, 'lucian-421')` | [base.css](../../web/base.css) | script、svg | Hover the logo strip |
| [Testimonial stack](../../web/social-proof/lucian-422-testimonial-stack.html) | `DesignUI.mount(host, 'lucian-422')` | [base.css](../../web/base.css) | script、svg | Drag the top card sideways. With a keyboard, focus the card and use the left and right arrows |
| [Rating summary](../../web/social-proof/lucian-446-rating-summary.html) | `DesignUI.mount(host, 'lucian-446')` | [base.css](../../web/base.css) | svg、script | Hover over the bars |
