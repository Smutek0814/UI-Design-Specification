# 日程布局

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

给事件绑定稳定 ID、时区和起止时间，检查重叠、跨日与键盘改期。

先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。

| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |
|---|---|---|---|---|
| [Split workspace](../../web/layout-schedule-design/lucian-101-split-workspace.html) | `DesignUI.mount(host, 'lucian-101')` | [base.css](../../web/base.css) | button、script | Drag the divider left and right. With it focused, ←/→ adjust it too, and Esc restores the original width |
| [Nested file tree](../../web/layout-schedule-design/lucian-102-nested-file-tree.html) | `DesignUI.mount(host, 'lucian-102')` | [base.css](../../web/base.css) | button、script | Press a folder to open or close it, then pick a file |
| [Breadcrumb path](../../web/layout-schedule-design/lucian-103-breadcrumb-path.html) | `DesignUI.mount(host, 'lucian-103')` | [base.css](../../web/base.css) | script、button | Press “Projects” in the path, then pick a folder below |
| [Canvas minimap](../../web/layout-schedule-design/lucian-104-canvas-minimap.html) | `DesignUI.mount(host, 'lucian-104')` | [base.css](../../web/base.css) | button、svg、script | Drag the frame in the minimap. With it focused, the arrow keys move it too, and Esc returns it |
| [Studio floor plan](../../web/layout-schedule-design/lucian-105-studio-floor-plan.html) | `DesignUI.mount(host, 'lucian-105')` | [base.css](../../web/base.css) | button、script | Press the rooms one by one |
| [Theater seat map](../../web/layout-schedule-design/lucian-106-theater-seat-map.html) | `DesignUI.mount(host, 'lucian-106')` | [base.css](../../web/base.css) | script、button | Press open seats to pick them, and press again to release them. Booked seats (×) can’t be chosen |
| [Transit route picker](../../web/layout-schedule-design/lucian-107-transit-route-picker.html) | `DesignUI.mount(host, 'lucian-107')` | [base.css](../../web/base.css) | svg、button、script | Switch between the two route buttons below |
| [Time zone overlap](../../web/layout-schedule-design/lucian-108-time-zone-overlap.html) | `DesignUI.mount(host, 'lucian-108')` | [base.css](../../web/base.css) | label、input、script | Move the UTC slider to find a time when all three cities are at work |
| [Weekly availability painter](../../web/layout-schedule-design/lucian-109-weekly-availability-painter.html) | `DesignUI.mount(host, 'lucian-109')` | [base.css](../../web/base.css) | script、button | Press or drag across the hour cells to paint them. Esc clears them all |
| [Schedule conflict fixer](../../web/layout-schedule-design/lucian-110-schedule-conflict-fixer.html) | `DesignUI.mount(host, 'lucian-110')` | [base.css](../../web/base.css) | button、script | Press “Move to 15:00” |
| [Task duration editor](../../web/layout-schedule-design/lucian-111-task-duration-editor.html) | `DesignUI.mount(host, 'lucian-111')` | [base.css](../../web/base.css) | button、script | Drag the purple bar or its end handle. The arrow keys work too |
| [Rhythm step sequencer](../../web/layout-schedule-design/lucian-112-rhythm-step-sequencer.html) | `DesignUI.mount(host, 'lucian-112')` | [base.css](../../web/base.css) | button、script | Turn on a few pads, then press play |
| [Pixel icon workbench](../../web/layout-schedule-design/lucian-113-pixel-icon-workbench.html) | `DesignUI.mount(host, 'lucian-113')` | [base.css](../../web/base.css) | script、button | Press or drag across cells to paint. Esc restores the original drawing |
| [Vector pen path](../../web/layout-schedule-design/lucian-114-vector-pen-path.html) | `DesignUI.mount(host, 'lucian-114')` | [base.css](../../web/base.css) | svg、button、script | Drag a round control point. With it focused, ↑/↓ move it too, and Esc resets |
| [Gradient stops](../../web/layout-schedule-design/lucian-115-gradient-stops.html) | `DesignUI.mount(host, 'lucian-115')` | [base.css](../../web/base.css) | button、script | Drag the round middle stop left and right. ←/→ and Esc work too |
| [Bezier easing curve](../../web/layout-schedule-design/lucian-116-bezier-easing-curve.html) | `DesignUI.mount(host, 'lucian-116')` | [base.css](../../web/base.css) | button、svg、script | Drag a control point or press a preset. Focus a point and move it with the arrow keys; Esc resets |
| [Spacing ruler](../../web/layout-schedule-design/lucian-117-spacing-ruler.html) | `DesignUI.mount(host, 'lucian-117')` | [base.css](../../web/base.css) | label、input、script | Move the gap slider |
| [Type specimen](../../web/layout-schedule-design/lucian-118-type-specimen.html) | `DesignUI.mount(host, 'lucian-118')` | [base.css](../../web/base.css) | label、input、script | Move the weight slider |
| [Layered shadows](../../web/layout-schedule-design/lucian-119-layered-shadows.html) | `DesignUI.mount(host, 'lucian-119')` | [base.css](../../web/base.css) | label、input、script | Move the elevation slider |
| [Linked corner radius](../../web/layout-schedule-design/lucian-120-linked-corner-radius.html) | `DesignUI.mount(host, 'lucian-120')` | [base.css](../../web/base.css) | button、script | Drag the top-left handle or move it with the arrow keys. Esc resets |
| [Grid layout builder](../../web/layout-schedule-design/lucian-121-grid-layout-builder.html) | `DesignUI.mount(host, 'lucian-121')` | [base.css](../../web/base.css) | label、input、script | Move the columns slider |
| [Layer stacking order](../../web/layout-schedule-design/lucian-122-layer-stacking-order.html) | `DesignUI.mount(host, 'lucian-122')` | [base.css](../../web/base.css) | button、script | Press a layer underneath to bring it forward. ↓ sends the focused layer to the back |
| [Blend modes](../../web/layout-schedule-design/lucian-123-blend-modes.html) | `DesignUI.mount(host, 'lucian-123')` | [base.css](../../web/base.css) | button、script | Press the button below a few times. Esc returns to normal |
| [Contrast checker](../../web/layout-schedule-design/lucian-124-contrast-checker.html) | `DesignUI.mount(host, 'lucian-124')` | [base.css](../../web/base.css) | label、input、script | Change the text color to another HEX value |
| [Snap guides](../../web/layout-schedule-design/lucian-125-snap-guides.html) | `DesignUI.mount(host, 'lucian-125')` | [base.css](../../web/base.css) | button、script | Drag the shape toward the middle. Arrow keys move it and Enter centers it |
