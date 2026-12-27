# 滚动动效

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

保留自然滚动与锚点，离屏停止更新，减少动效时所有内容仍可见。

先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。

| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |
|---|---|---|---|---|
| [Shrinking sticky card stack](../../web/scroll-motion/lucian-223-shrinking-sticky-card-stack.html) | `DesignUI.mount(host, 'lucian-223')` | [base.css](../../web/base.css) | button、script | Scroll down inside the card |
| [Vertical scroll, horizontal track](../../web/scroll-motion/lucian-241-vertical-scroll-horizontal-track.html) | `DesignUI.mount(host, 'lucian-241')` | [base.css](../../web/base.css) | script、svg | Scroll down inside the card. After the last panel it flows vertically again |
| [Staggered scroll-in feature cards](../../web/scroll-motion/lucian-251-staggered-scroll-in-feature-cards.html) | `DesignUI.mount(host, 'lucian-251')` | [base.css](../../web/base.css) | script、svg | Scroll down inside the card to watch the cards rise one by one |
| [Scroll-filled sentence](../../web/scroll-motion/lucian-260-scroll-filled-sentence.html) | `DesignUI.mount(host, 'lucian-260')` | [base.css](../../web/base.css) | button、script | Scroll down slowly inside the card |
| [Widening photo reveal](../../web/scroll-motion/lucian-282-widening-photo-reveal.html) | `DesignUI.mount(host, 'lucian-282')` | [base.css](../../web/base.css) | script | Scroll up and down inside the card |
| [Device that assembles on scroll](../../web/scroll-motion/lucian-294-device-that-assembles-on-scroll.html) | `DesignUI.mount(host, 'lucian-294')` | [base.css](../../web/base.css) | script | Scroll down inside the card to assemble it, and back up to take it apart |
| [Layered mountain parallax](../../web/scroll-motion/lucian-309-layered-mountain-parallax.html) | `DesignUI.mount(host, 'lucian-309')` | [base.css](../../web/base.css) | svg、script | Scroll up and down inside the card |
| [Scroll-drawn travel route](../../web/scroll-motion/lucian-318-scroll-drawn-travel-route.html) | `DesignUI.mount(host, 'lucian-318')` | [base.css](../../web/base.css) | svg、script | Scroll up and down inside the card |
| [Background that shifts per section](../../web/scroll-motion/lucian-329-background-that-shifts-per-section.html) | `DesignUI.mount(host, 'lucian-329')` | [base.css](../../web/base.css) | script | Scroll down inside the card |
| [Zoom through the keyhole](../../web/scroll-motion/lucian-340-zoom-through-the-keyhole.html) | `DesignUI.mount(host, 'lucian-340')` | [base.css](../../web/base.css) | svg、script | Scroll down inside the card |
| [List that leans with velocity](../../web/scroll-motion/lucian-351-list-that-leans-with-velocity.html) | `DesignUI.mount(host, 'lucian-351')` | [base.css](../../web/base.css) | svg、script | Scroll inside the card fast, then slowly |
| [Rolling drum time picker](../../web/scroll-motion/lucian-362-rolling-drum-time-picker.html) | `DesignUI.mount(host, 'lucian-362')` | [base.css](../../web/base.css) | script | Scroll each drum up and down, or focus a drum and press ↑/↓ |
| [Timeline that lights up](../../web/scroll-motion/lucian-370-timeline-that-lights-up.html) | `DesignUI.mount(host, 'lucian-370')` | [base.css](../../web/base.css) | script | Scroll up and down inside the card |
| [Phone screens that follow the text](../../web/scroll-motion/lucian-377-phone-screens-that-follow-the-text.html) | `DesignUI.mount(host, 'lucian-377')` | [base.css](../../web/base.css) | script | Scroll the text on the right up and down |
| [Endlessly appending feed](../../web/scroll-motion/lucian-384-endlessly-appending-feed.html) | `DesignUI.mount(host, 'lucian-384')` | [base.css](../../web/base.css) | button、svg、script | Scroll to the bottom of the list, and tap the pill when it drops in |
| [Rolling chapter numbers](../../web/scroll-motion/lucian-390-rolling-chapter-numbers.html) | `DesignUI.mount(host, 'lucian-390')` | [base.css](../../web/base.css) | svg、script | Scroll the text on the right up and down |
| [Scroll-driven marquee rows](../../web/scroll-motion/lucian-394-scroll-driven-marquee-rows.html) | `DesignUI.mount(host, 'lucian-394')` | [base.css](../../web/base.css) | script | Scroll quickly up and down inside the card |
