# 主视觉

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

按容器裁切，保证前景文字可读，加载失败回退实底。

先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。

| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |
|---|---|---|---|---|
| [Glow-border sign-up CTA](../../web/hero-backgrounds/lucian-211-glow-border-sign-up-cta.html) | `DesignUI.mount(host, 'lucian-211')` | [base.css](../../web/base.css) | button、svg、script | Hover the main button, then press it |
| [Staggered hero entrance](../../web/hero-backgrounds/lucian-216-staggered-hero-entrance.html) | `DesignUI.mount(host, 'lucian-216')` | [base.css](../../web/base.css) | button、svg、script | Press Replay in the top right to watch the entrance order again |
| [Grid-beam hero background](../../web/hero-backgrounds/lucian-226-grid-beam-hero-background.html) | `DesignUI.mount(host, 'lucian-226')` | [base.css](../../web/base.css) | canvas、script | Move the cursor over the card to light up the grid around it |
| [Tilt-to-flat product screen](../../web/hero-backgrounds/lucian-231-tilt-to-flat-product-screen.html) | `DesignUI.mount(host, 'lucian-231')` | [base.css](../../web/base.css) | svg、script | Scroll down inside the card to watch the product screen straighten |
| [Rotating-example AI prompt box](../../web/hero-backgrounds/lucian-233-rotating-example-ai-prompt-box.html) | `DesignUI.mount(host, 'lucian-233')` | [base.css](../../web/base.css) | textarea、button、svg、script | Press a suggestion chip to fill the box, then press send |
| [Scroll-to-fill intro video](../../web/hero-backgrounds/lucian-247-scroll-to-fill-intro-video.html) | `DesignUI.mount(host, 'lucian-247')` | [base.css](../../web/base.css) | svg、script | Scroll down inside the card to watch the video grow |
| [Shining expandable announcement pill](../../web/hero-backgrounds/lucian-252-shining-expandable-announcement-pill.html) | `DesignUI.mount(host, 'lucian-252')` | [base.css](../../web/base.css) | button、svg、a、script | Hover the announcement pill, then press it to expand |
| [Count-up site preloader](../../web/hero-backgrounds/lucian-256-count-up-site-preloader.html) | `DesignUI.mount(host, 'lucian-256')` | [base.css](../../web/base.css) | button、script | Press Reload in the bottom right to see the loading screen again |
| [Cursor-parallax floating UI hero](../../web/hero-backgrounds/lucian-270-cursor-parallax-floating-ui-hero.html) | `DesignUI.mount(host, 'lucian-270')` | [base.css](../../web/base.css) | svg、script | Move the cursor around over the card |
| [Video-through-text headline](../../web/hero-backgrounds/lucian-310-video-through-text-headline.html) | `DesignUI.mount(host, 'lucian-310')` | [base.css](../../web/base.css) | button、svg、script | Switch scenes with the chips below and move the cursor over the headline |
| [Cursor-following aurora background](../../web/hero-backgrounds/lucian-319-cursor-following-aurora-background.html) | `DesignUI.mount(host, 'lucian-319')` | [base.css](../../web/base.css) | canvas、script | Move the cursor over the background and switch the palette at top right |
| [Hold-to-warp starfield](../../web/hero-backgrounds/lucian-330-hold-to-warp-starfield.html) | `DesignUI.mount(host, 'lucian-330')` | [base.css](../../web/base.css) | canvas、button、script | Press and hold on the screen. Steer with the cursor |
| [Cursor-linked constellation mesh](../../web/hero-backgrounds/lucian-341-cursor-linked-constellation-mesh.html) | `DesignUI.mount(host, 'lucian-341')` | [base.css](../../web/base.css) | canvas、script | Move the cursor around, and press an empty spot to burst new dots |
| [Swirling flow field](../../web/hero-backgrounds/lucian-352-swirling-flow-field.html) | `DesignUI.mount(host, 'lucian-352')` | [base.css](../../web/base.css) | canvas、script | Hover to create a vortex, and press to change colors |
| [Dot grid waves from the cursor](../../web/hero-backgrounds/lucian-363-dot-grid-waves-from-the-cursor.html) | `DesignUI.mount(host, 'lucian-363')` | [base.css](../../web/base.css) | canvas、script | Move the cursor over the dots, and press to send a big wave |
| [Rising contour map](../../web/hero-backgrounds/lucian-371-rising-contour-map.html) | `DesignUI.mount(host, 'lucian-371')` | [base.css](../../web/base.css) | canvas、script | Move the cursor over the map, and press to raise a peak |
| [Particles that form words](../../web/hero-backgrounds/lucian-378-particles-that-form-words.html) | `DesignUI.mount(host, 'lucian-378')` | [base.css](../../web/base.css) | canvas、script | Move the cursor over the letters to scatter them, and press to change the word |
| [Live dotted globe](../../web/hero-backgrounds/lucian-385-live-dotted-globe.html) | `DesignUI.mount(host, 'lucian-385')` | [base.css](../../web/base.css) | canvas、script | Drag the globe sideways to spin it, and hover over a city dot |
| [SaaS hero](../../web/hero-backgrounds/lucian-419-saas-hero.html) | `DesignUI.mount(host, 'lucian-419')` | [base.css](../../web/base.css) | a、svg、script | Watch the entrance, then move the pointer over the buttons |
| [CTA card](../../web/hero-backgrounds/lucian-425-cta-card.html) | `DesignUI.mount(host, 'lucian-425')` | [base.css](../../web/base.css) | button、svg、script | Move the pointer over the card, then press the button |
