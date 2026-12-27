# 页面工具

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

绑定文档、选区与命令，拖动有键盘替代，取消后恢复布局。

先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。

| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |
|---|---|---|---|---|
| [Self-typing terminal demo](../../web/site-builder-tools/lucian-229-self-typing-terminal-demo.html) | `DesignUI.mount(host, 'lucian-229')` | [base.css](../../web/base.css) | button、svg、script | Watch to the end, then click the address on the last line |
| [Try-it API example](../../web/site-builder-tools/lucian-239-try-it-api-example.html) | `DesignUI.mount(host, 'lucian-239')` | [base.css](../../web/base.css) | button、svg、script | Switch language tabs, then press Send request |
| [Live search result preview](../../web/site-builder-tools/lucian-249-live-search-result-preview.html) | `DesignUI.mount(host, 'lucian-249')` | [base.css](../../web/base.css) | input、textarea、script | Add more text to the title, then switch to the Link share tab |
| [Drag-to-resize responsive preview](../../web/site-builder-tools/lucian-257-drag-to-resize-responsive-preview.html) | `DesignUI.mount(host, 'lucian-257')` | [base.css](../../web/base.css) | script、svg | Switch the device buttons or drag the handle on the right of the preview |
| [Shuffle-to-generate color palette](../../web/site-builder-tools/lucian-266-shuffle-to-generate-color-palette.html) | `DesignUI.mount(host, 'lucian-266')` | [base.css](../../web/base.css) | button、svg、script | Press Shuffle, lock a stripe you like, then shuffle again |
| [Install command tabs by package manager](../../web/site-builder-tools/lucian-272-install-command-tabs-by-package-manager.html) | `DesignUI.mount(host, 'lucian-272')` | [base.css](../../web/base.css) | button、script、svg | Switch package manager tabs, then press the copy button |
| [Step-by-step domain connection](../../web/site-builder-tools/lucian-284-step-by-step-domain-connection.html) | `DesignUI.mount(host, 'lucian-284')` | [base.css](../../web/base.css) | svg、button、script | Press a value's copy button, then press Verify |
| [Filmstrip page speed audit](../../web/site-builder-tools/lucian-287-filmstrip-page-speed-audit.html) | `DesignUI.mount(host, 'lucian-287')` | [base.css](../../web/base.css) | button、script、svg | Press Run again to watch the filmstrip and score rings fill |
| [Link shortener that folds long URLs](../../web/site-builder-tools/lucian-291-link-shortener-that-folds-long-urls.html) | `DesignUI.mount(host, 'lucian-291')` | [base.css](../../web/base.css) | input、button、svg、script | Press Shorten, then copy the short link |
| [Stack-the-blocks page builder](../../web/site-builder-tools/lucian-297-stack-the-blocks-page-builder.html) | `DesignUI.mount(host, 'lucian-297')` | [base.css](../../web/base.css) | script、svg、button | Press blocks on the left to stack them, then rest the pointer on a block to reorder |
| [Domain search with live availability](../../web/site-builder-tools/lucian-300-domain-search-with-live-availability.html) | `DesignUI.mount(host, 'lucian-300')` | [base.css](../../web/base.css) | svg、label、input、script | Type a name to search, then add an available domain |
| [Image optimizer with shrinking size](../../web/site-builder-tools/lucian-301-image-optimizer-with-shrinking-size.html) | `DesignUI.mount(host, 'lucian-301')` | [base.css](../../web/base.css) | script、svg | Switch formats, then drag the quality bar and the divider in the middle |
| [Feedback pins on the page](../../web/site-builder-tools/lucian-302-feedback-pins-on-the-page.html) | `DesignUI.mount(host, 'lucian-302')` | [base.css](../../web/base.css) | button、svg、script、textarea | Turn on comment mode and click anywhere in the preview to leave feedback |
| [Font pairing and type scale](../../web/site-builder-tools/lucian-303-font-pairing-and-type-scale.html) | `DesignUI.mount(host, 'lucian-303')` | [base.css](../../web/base.css) | button、script | Switch font pairings, then change the size ratio |
| [Spring tuning bench](../../web/site-builder-tools/lucian-316-spring-tuning-bench.html) | `DesignUI.mount(host, 'lucian-316')` | [base.css](../../web/base.css) | svg、button、canvas、label、input、script | Drag the block sideways and let go, or change presets and sliders |
| [Code-revealing x-ray lens](../../web/site-builder-tools/lucian-325-code-revealing-x-ray-lens.html) | `DesignUI.mount(host, 'lucian-325')` | [base.css](../../web/base.css) | script | Move the cursor over the card, and press to x-ray the whole thing |
