# 文档与编辑

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

由宿主持有版本、选区和撤销记录。取消编辑后还原原值。

先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。

| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |
|---|---|---|---|---|
| [Markdown twin note](../../web/document-data-editing/lucian-126-markdown-twin-note.html) | `DesignUI.mount(host, 'lucian-126')` | [base.css](../../web/base.css) | textarea、button、script | Press Edit, change the source, then go back to the preview |
| [Change hunk review](../../web/document-data-editing/lucian-127-change-hunk-review.html) | `DesignUI.mount(host, 'lucian-127')` | [base.css](../../web/base.css) | button、script | Press “Accept” or “Keep original” |
| [Find and replace](../../web/document-data-editing/lucian-128-find-and-replace.html) | `DesignUI.mount(host, 'lucian-128')` | [base.css](../../web/base.css) | input、button、script | Type what to find and what to replace it with, then press “Replace all” |
| [Foldable code blocks](../../web/document-data-editing/lucian-129-foldable-code-blocks.html) | `DesignUI.mount(host, 'lucian-129')` | [base.css](../../web/base.css) | button、script | Press the arrow beside a line number to fold a function |
| [CSV field mapper](../../web/document-data-editing/lucian-130-csv-field-mapper.html) | `DesignUI.mount(host, 'lucian-130')` | [base.css](../../web/base.css) | button、script | Press a field button on the right and choose a different field |
| [Companion entries](../../web/document-data-editing/lucian-131-companion-entries.html) | `DesignUI.mount(host, 'lucian-131')` | [base.css](../../web/base.css) | button、script、input | Press “＋ Companion” to add rows and × to remove them |
| [Condition branch builder](../../web/document-data-editing/lucian-132-condition-branch-builder.html) | `DesignUI.mount(host, 'lucian-132')` | [base.css](../../web/base.css) | label、input、select、button、script | Press AND to switch it to OR, or change a condition’s value |
| [Two-way unit converter](../../web/document-data-editing/lucian-133-two-way-unit-converter.html) | `DesignUI.mount(host, 'lucian-133')` | [base.css](../../web/base.css) | label、input、select、script | Edit the number on the left or switch a unit |
| [Weighted bill split](../../web/document-data-editing/lucian-134-weighted-bill-split.html) | `DesignUI.mount(host, 'lucian-134')` | [base.css](../../web/base.css) | label、input、script | Change the share number next to a name |
| [Recipe scaler](../../web/document-data-editing/lucian-135-recipe-scaler.html) | `DesignUI.mount(host, 'lucian-135')` | [base.css](../../web/base.css) | button、script | Press + and − to change the servings |
| [Envelope address layout](../../web/document-data-editing/lucian-136-envelope-address-layout.html) | `DesignUI.mount(host, 'lucian-136')` | [base.css](../../web/base.css) | input、script | Edit the name or address on the envelope directly |
| [Card number formatter](../../web/document-data-editing/lucian-137-card-number-formatter.html) | `DesignUI.mount(host, 'lucian-137')` | [base.css](../../web/base.css) | input、script | Type a practice number into the card number field |
| [Document redaction](../../web/document-data-editing/lucian-138-document-redaction.html) | `DesignUI.mount(host, 'lucian-138')` | [base.css](../../web/base.css) | button、script | Press the highlighted name or email |
| [Margin notes](../../web/document-data-editing/lucian-139-margin-notes.html) | `DesignUI.mount(host, 'lucian-139')` | [base.css](../../web/base.css) | button、textarea、script | Press the + mark after a sentence to open its note and write something |
| [Selection formatting](../../web/document-data-editing/lucian-140-selection-formatting.html) | `DesignUI.mount(host, 'lucian-140')` | [base.css](../../web/base.css) | button、script | Select some text, then press Bold or Center |
| [Shortcut recorder](../../web/document-data-editing/lucian-141-shortcut-recorder.html) | `DesignUI.mount(host, 'lucian-141')` | [base.css](../../web/base.css) | button、script | Press the keycaps, then press another key with ⌘ or Ctrl. Esc cancels |
| [Translation phrase pairing](../../web/document-data-editing/lucian-142-translation-phrase-pairing.html) | `DesignUI.mount(host, 'lucian-142')` | [base.css](../../web/base.css) | button、script | Pick a source phrase on the left, then press the matching translation on the right |
| [Calculating cells](../../web/document-data-editing/lucian-143-calculating-cells.html) | `DesignUI.mount(host, 'lucian-143')` | [base.css](../../web/base.css) | input、script | Click a number cell and change its value |
| [Column order editor](../../web/document-data-editing/lucian-144-column-order-editor.html) | `DesignUI.mount(host, 'lucian-144')` | [base.css](../../web/base.css) | button、script | Press a column header to hide it or move it forward |
| [Word-level transcript fix](../../web/document-data-editing/lucian-145-word-level-transcript-fix.html) | `DesignUI.mount(host, 'lucian-145')` | [base.css](../../web/base.css) | input、script | Click a word in the sentence under the waveform and correct it |
| [JSON value tree](../../web/document-data-editing/lucian-146-json-value-tree.html) | `DesignUI.mount(host, 'lucian-146')` | [base.css](../../web/base.css) | button、label、input、script | Edit the name value or press live to toggle it |
| [Regex playground](../../web/document-data-editing/lucian-147-regex-playground.html) | `DesignUI.mount(host, 'lucian-147')` | [base.css](../../web/base.css) | label、input、textarea、script | Change the pattern to something like B34 or [a-z]+ |
| [Citation formatter](../../web/document-data-editing/lucian-148-citation-formatter.html) | `DesignUI.mount(host, 'lucian-148')` | [base.css](../../web/base.css) | input、button、script | Edit text inside the citation or press the APA button |
| [Conflict sentence merge](../../web/document-data-editing/lucian-149-conflict-sentence-merge.html) | `DesignUI.mount(host, 'lucian-149')` | [base.css](../../web/base.css) | button、script | Choose which sentence to keep on each line |
| [Line tidier](../../web/document-data-editing/lucian-150-line-tidier.html) | `DesignUI.mount(host, 'lucian-150')` | [base.css](../../web/base.css) | textarea、button、script | Press Trim, Dedupe and Sort in turn |
