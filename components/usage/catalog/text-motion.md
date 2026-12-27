# 文字动效

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

保留完整可读文本，动效副本对读屏隐藏，减弱动态时直接显示终态。

先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。

| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |
|---|---|---|---|---|
| [Rippling letter logo](../../web/text-motion/lucian-205-rippling-letter-logo.html) | `DesignUI.mount(host, 'lucian-205')` | [base.css](../../web/base.css) | label、input、button、script | Move the cursor across the letters. Change the wave height with the slider and press ‘Send a wave’ |
| [Selection quote-share tooltip](../../web/text-motion/lucian-220-selection-quote-share-tooltip.html) | `DesignUI.mount(host, 'lucian-220')` | [base.css](../../web/base.css) | button、svg、script | Press or drag-select a sentence in the article, then use the tooltip buttons |
| [Line-by-line mask reveal headline](../../web/text-motion/lucian-237-line-by-line-mask-reveal-headline.html) | `DesignUI.mount(host, 'lucian-237')` | [base.css](../../web/base.css) | svg、button、script | Use the arrows at the bottom right to change copy, and ‘Replay’ to bring the same copy up again |
| [Scramble-decoding headline](../../web/text-motion/lucian-245-scramble-decoding-headline.html) | `DesignUI.mount(host, 'lucian-245')` | [base.css](../../web/base.css) | button、script | Switch lines with the numbers below or hover the headline. Change the speed on the right |
| [Flowing gradient headline and thinking text](../../web/text-motion/lucian-263-flowing-gradient-headline-and-thinking-text.html) | `DesignUI.mount(host, 'lucian-263')` | [base.css](../../web/base.css) | button、script | Switch color sets above, then press Ask to see the thinking text |
| [Sweeping highlighter](../../web/text-motion/lucian-281-sweeping-highlighter.html) | `DesignUI.mount(host, 'lucian-281')` | [base.css](../../web/base.css) | button、script | Pick a pen color below or press ‘Redraw’ |
| [Typewriter rotating keyword](../../web/text-motion/lucian-307-typewriter-rotating-keyword.html) | `DesignUI.mount(host, 'lucian-307')` | [base.css](../../web/base.css) | button、script | Press a chip below to rewrite the word right away. Hover the sentence to pause the rotation |
| [Glitching signal title](../../web/text-motion/lucian-327-glitching-signal-title.html) | `DesignUI.mount(host, 'lucian-327')` | [base.css](../../web/base.css) | button、label、input、script | Tap the title for one glitch, or turn on ‘Unstable’ and raise the strength |
| [Rolling word cube](../../web/text-motion/lucian-338-rolling-word-cube.html) | `DesignUI.mount(host, 'lucian-338')` | [base.css](../../web/base.css) | button、svg、script | Roll it up or down with the arrows, or press a dot below to jump to that word |
| [Spinning circular text badge](../../web/text-motion/lucian-348-spinning-circular-text-badge.html) | `DesignUI.mount(host, 'lucian-348')` | [base.css](../../web/base.css) | button、svg、script | Hover the badge to spin it faster, and press it to change the text |
| [Scatter and reassemble letters](../../web/text-motion/lucian-360-scatter-and-reassemble-letters.html) | `DesignUI.mount(host, 'lucian-360')` | [base.css](../../web/base.css) | button、script | Tap the word, or drag a single letter and throw it |
| [Sentence-following reading focus](../../web/text-motion/lucian-368-sentence-following-reading-focus.html) | `DesignUI.mount(host, 'lucian-368')` | [base.css](../../web/base.css) | button、script | Hover the sentences. Click the paragraph and use ↑/↓, or press ‘Focus off’ to make everything sharp again |
| [Word-by-word kinetic captions](../../web/text-motion/lucian-375-word-by-word-kinetic-captions.html) | `DesignUI.mount(host, 'lucian-375')` | [base.css](../../web/base.css) | button、svg、script | Tap the screen or the play button to start and stop, and rewind to watch from the start |
| [Text flowing along a wave](../../web/text-motion/lucian-382-text-flowing-along-a-wave.html) | `DesignUI.mount(host, 'lucian-382')` | [base.css](../../web/base.css) | svg、input、script | Type your own line in the field, then change the wave height and speed with the sliders |
| [Word-by-word focus quote](../../web/text-motion/lucian-388-word-by-word-focus-quote.html) | `DesignUI.mount(host, 'lucian-388')` | [base.css](../../web/base.css) | button、svg、script | Use the arrows or dots to change quotes. Hovering pauses the rotation |
| [Hand-drawn annotations](../../web/text-motion/lucian-392-hand-drawn-annotations.html) | `DesignUI.mount(host, 'lucian-392')` | [base.css](../../web/base.css) | svg、button、script | Pick a mark style below. Press the same style again to redraw it |
| [Tap-to-reveal spoiler cover](../../web/text-motion/lucian-396-tap-to-reveal-spoiler-cover.html) | `DesignUI.mount(host, 'lucian-396')` | [base.css](../../web/base.css) | button、canvas、script | Tap the shimmering parts inside the bubbles |
| [Read aloud](../../web/text-motion/lucian-476-read-aloud.html) | `DesignUI.mount(host, 'lucian-476')` | [base.css](../../web/base.css) | button、svg、script | Press play, then pause and resume midway |
