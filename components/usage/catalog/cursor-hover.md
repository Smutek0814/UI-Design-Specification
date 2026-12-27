# 指针反馈

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

仅在支持悬停时启用，保留原点击区与键盘焦点，触控可直接操作。

先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。

| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |
|---|---|---|---|---|
| [Cursor-lit glowing card borders](../../web/cursor-hover/lucian-228-cursor-lit-glowing-card-borders.html) | `DesignUI.mount(host, 'lucian-228')` | [base.css](../../web/base.css) | script、svg | Move the cursor slowly across the cards |
| [Photo-following work list](../../web/cursor-hover/lucian-276-photo-following-work-list.html) | `DesignUI.mount(host, 'lucian-276')` | [base.css](../../web/base.css) | script | Move the cursor slowly up and down over the list |
| [Target-shaped morphing cursor](../../web/cursor-hover/lucian-314-target-shaped-morphing-cursor.html) | `DesignUI.mount(host, 'lucian-314')` | [base.css](../../web/base.css) | button、svg、a、script | Move the cursor over the buttons, text, photo and link |
| [Cursor-dropped photo trail](../../web/cursor-hover/lucian-323-cursor-dropped-photo-trail.html) | `DesignUI.mount(host, 'lucian-323')` | [base.css](../../web/base.css) | button、script | Sweep the cursor around widely, and press anywhere |
| [Enter-side overlay tiles](../../web/cursor-hover/lucian-335-enter-side-overlay-tiles.html) | `DesignUI.mount(host, 'lucian-335')` | [base.css](../../web/base.css) | script | Cross the cursor over the tiles from different directions |
| [Hidden line inside the cursor](../../web/cursor-hover/lucian-346-hidden-line-inside-the-cursor.html) | `DesignUI.mount(host, 'lucian-346')` | [base.css](../../web/base.css) | button、script | Move the cursor over the sentence to find the hidden words, and press to reveal it all |
| [Proximity-weighted letters](../../web/cursor-hover/lucian-357-proximity-weighted-letters.html) | `DesignUI.mount(host, 'lucian-357')` | [base.css](../../web/base.css) | button、script | Move the cursor slowly over the headline, and press to flip the mode |
| [Hover-scrub video previews](../../web/cursor-hover/lucian-366-hover-scrub-video-previews.html) | `DesignUI.mount(host, 'lucian-366')` | [base.css](../../web/base.css) | script、canvas | Move the cursor slowly side to side over a thumbnail |
