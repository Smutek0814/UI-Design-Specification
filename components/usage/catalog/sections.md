# 内容分区

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

传入标题层级、内容与真实去向，检查空集合和窄窗阅读顺序。

先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。

| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |
|---|---|---|---|---|
| [Step-by-step automation flow](../../web/sections/lucian-201-step-by-step-automation-flow.html) | `DesignUI.mount(host, 'lucian-201')` | [base.css](../../web/base.css) | button、svg、script | Press the Run button in the top right to watch the flow play out |
| [Auto-advancing feature tabs](../../web/sections/lucian-213-auto-advancing-feature-tabs.html) | `DesignUI.mount(host, 'lucian-213')` | [base.css](../../web/base.css) | button、svg、script | Press a tab, or rest the pointer on the screen to pause the auto-advance |
| [Living bento feature grid](../../web/sections/lucian-214-living-bento-feature-grid.html) | `DesignUI.mount(host, 'lucian-214')` | [base.css](../../web/base.css) | svg、script | Hover each tile to see its own motion |
| [Feature request board that reorders on votes](../../web/sections/lucian-248-feature-request-board-that-reorders-on-votes.html) | `DesignUI.mount(host, 'lucian-248')` | [base.css](../../web/base.css) | script、button、svg | Press the arrow on the left of an item to vote, and again to take it back |
| [Blur-up photo loading](../../web/sections/lucian-258-blur-up-photo-loading.html) | `DesignUI.mount(host, 'lucian-258')` | [base.css](../../web/base.css) | button、svg、script | Press reload, then turn on slow connection and reload again |
| [Store locator map synced with a list](../../web/sections/lucian-262-store-locator-map-synced-with-a-list.html) | `DesignUI.mount(host, 'lucian-262')` | [base.css](../../web/base.css) | svg、script | Press a store in the list, then try pressing a pin on the map |
| [Filterable changelog](../../web/sections/lucian-271-filterable-changelog.html) | `DesignUI.mount(host, 'lucian-271')` | [base.css](../../web/base.css) | script | Press a chip at the top to filter by type, then scroll the list |
| [Filter-and-reflow gallery](../../web/sections/lucian-292-filter-and-reflow-gallery.html) | `DesignUI.mount(host, 'lucian-292')` | [base.css](../../web/base.css) | script、svg | Filter by shape with the chips at the top |
| [Orbiting integrations](../../web/sections/lucian-306-orbiting-integrations.html) | `DesignUI.mount(host, 'lucian-306')` | [base.css](../../web/base.css) | svg、script、button | Rest the pointer on one of the orbiting icons |
| [Grid-to-list morph](../../web/sections/lucian-308-grid-to-list-morph.html) | `DesignUI.mount(host, 'lucian-308')` | [base.css](../../web/base.css) | button、svg、script | Switch between grid and list with the buttons at the top right |
| [Sort list with flying rows](../../web/sections/lucian-317-sort-list-with-flying-rows.html) | `DesignUI.mount(host, 'lucian-317')` | [base.css](../../web/base.css) | button、svg、script | Pick a sort key at the top, or press the same key again to flip ascending and descending |
| [Card that expands into detail](../../web/sections/lucian-328-card-that-expands-into-detail.html) | `DesignUI.mount(host, 'lucian-328')` | [base.css](../../web/base.css) | button、svg、script | Tap a card to open it, and use the close button at the top left to go back |
| [Drag-and-snap card carousel](../../web/sections/lucian-339-drag-and-snap-card-carousel.html) | `DesignUI.mount(host, 'lucian-339')` | [base.css](../../web/base.css) | button、svg、script | Drag the card row sideways or press the arrows |
| [Pixel-dissolve photo transition](../../web/sections/lucian-349-pixel-dissolve-photo-transition.html) | `DesignUI.mount(host, 'lucian-349')` | [base.css](../../web/base.css) | button、svg、script | Change photos with the arrows below, and pick a spread pattern on the right |
| [Venetian-blind slide flip](../../web/sections/lucian-361-venetian-blind-slide-flip.html) | `DesignUI.mount(host, 'lucian-361')` | [base.css](../../web/base.css) | button、svg、script | Press the arrows or a dot below to change scenes |
| [Photo stack that fans out](../../web/sections/lucian-369-photo-stack-that-fans-out.html) | `DesignUI.mount(host, 'lucian-369')` | [base.css](../../web/base.css) | script | Hover the stack, tap it to spread it out, then tap a photo to gather them again |
| [Tap-through stories](../../web/sections/lucian-376-tap-through-stories.html) | `DesignUI.mount(host, 'lucian-376')` | [base.css](../../web/base.css) | button、script | Tap the right or left of the screen to move, and press and hold to pause |
| [Liquid-wave onboarding](../../web/sections/lucian-383-liquid-wave-onboarding.html) | `DesignUI.mount(host, 'lucian-383')` | [base.css](../../web/base.css) | svg、button、script | Press ‘Next’ to move on, and ‘Get started’ on the last page |
| [Side-expanding photo panels](../../web/sections/lucian-389-side-expanding-photo-panels.html) | `DesignUI.mount(host, 'lucian-389')` | [base.css](../../web/base.css) | script | Hover or tap a photo strip. ←/→ keys move between them too |
| [Platform-aware download section](../../web/sections/lucian-393-platform-aware-download-section.html) | `DesignUI.mount(host, 'lucian-393')` | [base.css](../../web/base.css) | button、svg、script | Switch platform tabs, then press Download |
| [Wave-flipping tile picture](../../web/sections/lucian-397-wave-flipping-tile-picture.html) | `DesignUI.mount(host, 'lucian-397')` | [base.css](../../web/base.css) | button、script、svg | Press anywhere on the picture, and pass the cursor over the tiles |
| [Feature tiles](../../web/sections/lucian-420-feature-tiles.html) | `DesignUI.mount(host, 'lucian-420')` | [base.css](../../web/base.css) | a、svg、script | Move the pointer across the tiles to see each icon move |
| [FAQ accordion](../../web/sections/lucian-424-faq-accordion.html) | `DesignUI.mount(host, 'lucian-424')` | [base.css](../../web/base.css) | button、script | Press questions to open and close them. With a keyboard, move between questions with the up and down arrows |
| [Stats](../../web/sections/lucian-426-stats.html) | `DesignUI.mount(host, 'lucian-426')` | [base.css](../../web/base.css) | script | Hover a number to roll it again |
