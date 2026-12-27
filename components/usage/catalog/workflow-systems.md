# 工作流

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

每一步映射到真实业务状态。验证中断恢复、重复操作与过期响应。

先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。

| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |
|---|---|---|---|---|
| [Version filmstrip](../../web/workflow-systems/lucian-176-version-filmstrip.html) | `DesignUI.mount(host, 'lucian-176')` | [base.css](../../web/base.css) | button、script | Press v1 or v2 below, then press “Restore this version” |
| [Branching edit history](../../web/workflow-systems/lucian-177-branching-edit-history.html) | `DesignUI.mount(host, 'lucian-177')` | [base.css](../../web/base.css) | svg、button、script | Use a few edit tools, undo with ↶, then make a different edit. Press a node to jump to it |
| [Bulk selection dock](../../web/workflow-systems/lucian-178-bulk-selection-dock.html) | `DesignUI.mount(host, 'lucian-178')` | [base.css](../../web/base.css) | button、script | Select two or so file cards, then press “Archive” |
| [Clipboard shelf](../../web/workflow-systems/lucian-179-clipboard-shelf.html) | `DesignUI.mount(host, 'lucian-179')` | [base.css](../../web/base.css) | button、script | Press the notes on the shelf in turn to build a sentence |
| [Approval sign-off line](../../web/workflow-systems/lucian-180-approval-sign-off-line.html) | `DesignUI.mount(host, 'lucian-180')` | [base.css](../../web/base.css) | button、script | Press the approve button step by step |
| [Workload dispatcher](../../web/workflow-systems/lucian-181-workload-dispatcher.html) | `DesignUI.mount(host, 'lucian-181')` | [base.css](../../web/base.css) | button、script | Press someone with spare capacity to assign the task |
| [Queue caller](../../web/workflow-systems/lucian-182-queue-caller.html) | `DesignUI.mount(host, 'lucian-182')` | [base.css](../../web/base.css) | button、script | Alternate between “Ticket +” and “Call next” |
| [Ranked ballot](../../web/workflow-systems/lucian-183-ranked-ballot.html) | `DesignUI.mount(host, 'lucian-183')` | [base.css](../../web/base.css) | button、script | Reorder with ↑, then press “Vote” |
| [Role permission matrix](../../web/workflow-systems/lucian-184-role-permission-matrix.html) | `DesignUI.mount(host, 'lucian-184')` | [base.css](../../web/base.css) | button、script | Press a cell in the Editor or Guest row to change a permission |
| [Key rotation vault](../../web/workflow-systems/lucian-185-key-rotation-vault.html) | `DesignUI.mount(host, 'lucian-185')` | [base.css](../../web/base.css) | button、script | Press the rotate button step by step. The keys are demo values, not real ones |
| [Device pairing radar](../../web/workflow-systems/lucian-186-device-pairing-radar.html) | `DesignUI.mount(host, 'lucian-186')` | [base.css](../../web/base.css) | svg、button、script | Press ‘Find devices’, then press a device that appears to connect |
| [Ticket check-in](../../web/workflow-systems/lucian-187-ticket-check-in.html) | `DesignUI.mount(host, 'lucian-187')` | [base.css](../../web/base.css) | button、script | Press the ticket to check in |
| [Canary rollout](../../web/workflow-systems/lucian-188-canary-rollout.html) | `DesignUI.mount(host, 'lucian-188')` | [base.css](../../web/base.css) | button、script | Press the release button step by step to raise the share |
| [Release promotion gate](../../web/workflow-systems/lucian-189-release-promotion-gate.html) | `DesignUI.mount(host, 'lucian-189')` | [base.css](../../web/base.css) | button、script | Press the promote button step by step |
| [Scheduled outbox](../../web/workflow-systems/lucian-190-scheduled-outbox.html) | `DesignUI.mount(host, 'lucian-190')` | [base.css](../../web/base.css) | input、button、script | Press “Today · 14:30” to change the time |
| [Event replay tape](../../web/workflow-systems/lucian-191-event-replay-tape.html) | `DesignUI.mount(host, 'lucian-191')` | [base.css](../../web/base.css) | svg、button、script | Press play, or drag along the tape to jump to any moment |
| [Three-channel mixer](../../web/workflow-systems/lucian-192-three-channel-mixer.html) | `DesignUI.mount(host, 'lucian-192')` | [base.css](../../web/base.css) | button、input、script | Press a channel name to mute it, or move a fader |
| [Breathing pacer](../../web/workflow-systems/lucian-193-breathing-pacer.html) | `DesignUI.mount(host, 'lucian-193')` | [base.css](../../web/base.css) | button、script | Press the circle in the middle to start |
| [Audio loop region](../../web/workflow-systems/lucian-194-audio-loop-region.html) | `DesignUI.mount(host, 'lucian-194')` | [base.css](../../web/base.css) | input、button、script | Move the region handles or press the loop button |
| [Video chapter rail](../../web/workflow-systems/lucian-195-video-chapter-rail.html) | `DesignUI.mount(host, 'lucian-195')` | [base.css](../../web/base.css) | svg、button、script | Press the chapters below one at a time |
| [Shared control handoff](../../web/workflow-systems/lucian-196-shared-control-handoff.html) | `DesignUI.mount(host, 'lucian-196')` | [base.css](../../web/base.css) | button、script | Press Seoyeon’s or Minho’s cursor to hand over control |
| [Guided spotlight tour](../../web/workflow-systems/lucian-197-guided-spotlight-tour.html) | `DesignUI.mount(host, 'lucian-197')` | [base.css](../../web/base.css) | button、svg、script | Press ‘Take the tour’ and follow ‘Next’. Esc ends it any time |
| [Network path diagnosis](../../web/workflow-systems/lucian-198-network-path-diagnosis.html) | `DesignUI.mount(host, 'lucian-198')` | [base.css](../../web/base.css) | svg、button、script | Press “Diagnose”, then “Reroute” |
| [Checksum verifier](../../web/workflow-systems/lucian-199-checksum-verifier.html) | `DesignUI.mount(host, 'lucian-199')` | [base.css](../../web/base.css) | textarea、script | Edit the sentence a little and watch the checksum change |
| [Folding receipt](../../web/workflow-systems/lucian-200-folding-receipt.html) | `DesignUI.mount(host, 'lucian-200')` | [base.css](../../web/base.css) | button、script | Press “Details” to unfold the receipt |
