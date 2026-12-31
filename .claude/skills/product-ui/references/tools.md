# 从设计任务到交付

两份资料各有 17 项。[第一篇](https://x.com/double_burger_2/status/2127367679514394754)独有 Penpot、Radix UI、Floating UI。[第二篇](https://x.com/lwssfxhj/status/2135463881267110356)补充 Fontsource、Embla Carousel、axe-core，并要求沉淀可复用技能，在桌面和移动窗口复测。其余 14 项相同。下列布局、时间和阈值由项目制定。

## 设计前先写出两个方案

1. 用 UI UX Pro Max 搜索产品任务，选两组字体、色彩和布局，记录哪组更适合当前对象。例如在技能目录执行 `python scripts/search.py "portfolio showcase" --design-system`。
2. 用 Taste Skill 消去重复容器，选一幅能解释内容的主视觉。在 Penpot 固定相同数据，画宽窗、窄窗和键盘弹出三种状态。标出文字起点、焦点顺序和取消路径。
3. 用 Impeccable 的 critique 和 audit 审视首要动作、错误提示、边界与对比。用 Emil Skills 的 emil-design-eng 和 improve-animations 逐个检查触发、打断、停帧。记录修改前后操作次数与可见差异。
4. 用 product-ui 依据平台裁剪步骤。先核对本机运行环境、版本、外部服务与许可。缺工具时保留可复核的原生方案，记录未测项。

## 按任务找源码

| 仓库与本地入口 | 采用条件和复核动作 | 文件 | 条款 |
|---|---|---:|---|
| shadcn/ui | 从按钮和表单复制可编辑结构；提交中保留变体、cn 和依赖映射。 | 6,580 | 许可  · [提交](https://github.com/shadcn-ui/ui/tree/42c55c5e1be513ae0229df1a328816b6bd116e62) |
| Tailwind CSS | 将间距、容器查询和颜色角色映射为工具类，检查生产扫描路径。 | 569 | 许可  · [提交](https://github.com/tailwindlabs/tailwindcss/tree/4a74dde2ee972de7f58548ac6f8b626ffc19f002) |
| Radix UI | 对话框和菜单收拢键盘导航，Esc 退出后测试焦点回到触发器。 | 852 | 许可  · [提交](https://github.com/radix-ui/primitives/tree/908134eaca6e6c7cf2376b20729ae8a218c72600) |
| Lucide | 同尺寸使用同一线宽；装饰图标隐藏，纯图标按钮写出动作名称。 | 6,649 | 许可  · [提交](https://github.com/lucide-icons/lucide/tree/89204a69c8cfa63369fdf300cd89540144ec69be) |
| Motion | 跨布局转场从当前值接续，开启减少动效时直接定位。 | 2,253 | 许可  · [提交](https://github.com/motiondivision/motion/tree/95c12c662dafdc03a923567d930a132b33e585f4) |
| Magic UI | 首屏只保留一处光效，校验文字对比，离屏后停帧。 | 1,092 | 许可  · [提交](https://github.com/magicuidesign/magicui/tree/d5042d92418bbddde0cb4e89fa968b1927f10b84) |
| Floating UI | 锚点靠边时翻转并平移，滚动时跟随，关闭时清理监听。 | 1,707 | 许可  · [提交](https://github.com/floating-ui/floating-ui/tree/267c995f139f2beabf9d38a2e3c5fa2f02ddaddd) |
| Sonner | 复制成功轻提示，同一操作去重；保存失败在表单内持续显示。 | 33 | 许可  · [提交](https://github.com/emilkowalski/sonner/tree/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b) |
| dnd kit | 排序使用稳定 ID，提供上移下移，取消拖动时恢复原序。 | 1,060 | 许可  · [提交](https://github.com/clauderic/dnd-kit/tree/5fb553acf8c1b76812db82f595290903ebd56508) |
| Recharts | 金额轴标注单位，图形和文字共用一次聚合，允许逐项读数。 | 5,561 | 许可  · [提交](https://github.com/recharts/recharts/tree/ec1ec9948f67d49322214fbc22736fdd436aea84) |
| Fontsource | 选择所需字重和字符集；自托管字体与对应字体许可一起部署，缺字回退系统字体。 | 14,846 | 许可  · [提交](https://github.com/fontsource/fontsource/tree/fd51c21327fd71a31f4107f608eb6cc27f600e35) |
| Embla Carousel | 上一项、下一项与滑动切换共用索引；循环时回到首项，非循环时在边界禁用，焦点可退出。 | 3,678 | 许可  · [提交](https://github.com/davidjerleke/embla-carousel/tree/c543bb7d557d5b5ddc4d781e8d3f3d4785e602bd) |
| axe-core | 在每次打开浮层或切换主题后扫描，人工补查阅读顺序、手势和焦点。 | 2,088 | 许可  · [提交](https://github.com/dequelabs/axe-core/tree/a2d21d2becd4d3c6fe391b5b54f48b71119e744d) |

这 13 份源码独立于原有的 4,418 个索引条目。按清单的 repo 与 revision 定位 GitHub 提交。保留各上游目录、示例、配置、图标、样式、测试及授权。仅排除 Motion 的 Yarn 依赖缓存。Radix 的弹层音频、Magic UI 的视频样例、Floating UI 的指针示范和 axe-core 的三项测试媒体均已内置。axe-core 视频保留画面，使用 Radix 的测试音替换原音轨，保留音频检测与时长测试。9 张超长路径基准图按 renamed 映射缩短路径。Fontsource 仓库含字体包生成器；实际选用的字体二进制随使用方附带。上游工作区各有锁文件，分别在其根目录按包管理器构建。不要对子目录批量运行安装脚本。

## 快照和验收工具的边界

两篇文章的共同目标是把设计评审、选型、组件状态和验收串联起来。第一篇中 Penpot 是原型应用，第二篇中的 Muse 是技能执行环境。第一篇的 Claude Code、Codex、Antigravity 和第二篇的 Muse 各自是可选宿主。展厅开发以本地项目技能、Codex、npm 和各平台的构建工具为入口。技能仓库的星标和规则数量会变化，选型时记录仓库提交与实际调用的入口。

## 工具与技能的运行入口

| 场景 | 入口 | 输出 |
|---|---|---|
| 主题检索 | [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) 的 scripts/search.py | 候选排版、色彩和跨端限制。项目自行验证字体许可与中文覆盖 |
| 视觉选稿 | [Taste](https://github.com/Leonxlnx/taste-skill) 的 design-taste-frontend 与 taste-copywriting | 两版同数据构图、一组能直接执行的动作文案 |
| 质量审阅 | [Impeccable](https://github.com/pbakaus/impeccable) 的 critique 与 audit | 按任务影响排序的问题，标出具体控件和修复后的操作 |
| 交互动效 | [Emil Skills](https://github.com/emilkowalski/skills) 的 emil-design-eng、gestures、fix-layout-shift | 明确触发、打断、回退、减少动效与焦点结果 |
| 原型 | [Penpot](https://github.com/penpot/penpot)，本地连接器 penpot-mcp | 把原型控件命名映射到代码中的状态。连接编辑器前先选择设计文件和会话 |
| 状态用例 | [Storybook](https://github.com/storybookjs/storybook) 与 交互故事 | 组件可独立预览最小、默认、最大、常规与减少动效 |
| 浏览器回归 | [Playwright](https://github.com/microsoft/playwright) 与 展厅回归 | 各窗口的任务结果、焦点与 axe-core 检测结果 |

### 技能入口

四个上游仓库共提供 27 个顶层技能。Taste 内的子技能随父目录分发。先用技能文件头的 name 和 description 确认调用条件，再按当前平台选择入口。

| 仓库 | 数量 | 技能名 |
|---|---:|---|
| ui-ux-pro-max-skill | 7 | `banner-design`、`brand`、`design`、`design-system`、`slides`、`ui-styling`、`ui-ux-pro-max` |
| taste-skill | 2 | `taste-copywriting`、`design-taste-frontend` |
| impeccable | 1 | `impeccable` |
| skills | 17 | `animate-expo`、`animation-vocabulary`、`apple-design`、`ask-emil`、`ask-sonner`、`break-ui`、`choreograph`、`emil-design-eng`、`fix-layout-shift`、`gestures`、`improve-animations`、`learn-taste`、`mobile-native`、`pick-ui-library`、`prototype`、`ui-research`、`write-swift` |

### 在新的 Windows 工作站复现

先用 `node -v`、`python --version`、`git --version` 检查运行环境。在仓库根目录执行以下命令，展厅自身使用 lockfile 中的确定版本。全局 CLI 用来跨项目运行，避免批量安装上游 monorepo 的全部示例。

```powershell
npm.cmd install -g storybook @storybook/react-vite playwright @axe-core/cli axe-core @penpot/mcp @tailwindcss/cli tailwindcss shadcn impeccable uipro-cli
playwright.cmd install chromium
npm.cmd --prefix demos/web ci
npm.cmd --prefix demos/web run build
npm.cmd --prefix demos/web test
```

Penpot 设计端使用浏览器。Windows 上的 `@penpot/mcp` 2.15.4 会通过 Corepack 调用 pnpm，首次启动需联网安装依赖并编译插件。若系统没有 Corepack，先补装再启动。

```powershell
if (-not (Get-Command corepack.cmd -ErrorAction SilentlyContinue)) {
    npm.cmd install -g corepack
}
corepack.cmd pnpm --version
penpot-mcp.cmd
```

如果 pnpm 12 报 `ERR_PNPM_IGNORED_BUILDS`，进入 `Join-Path (npm.cmd root -g) "@penpot/mcp"` 指向的工作区，核对依赖版本并运行 `corepack.cmd pnpm approve-builds`。本次仅启用了 esbuild 和 sharp 的构建脚本。再次运行 `penpot-mcp.cmd`，等待编译结束。

在另一终端执行 `(Invoke-RestMethod http://localhost:4400/manifest.json).name` 验证插件可用。随后在 Penpot 的插件管理中载入 `http://localhost:4400/manifest.json`，由设计文件的使用者发起连接。MCP 本地端点为 `http://localhost:4401/mcp`。检查图层时先用空白画板验证选区和读写范围。自托管编辑服务的部署单独依赖容器与持久卷。见 [Penpot 连接指南](https://help.penpot.app/mcp/)。

本机技能安装以 SKILL.md 的 name 为准，已有同名目录时保留原目录，另装带 -upstream 后缀的快照。要调用具体版本可直接指定路径。项目技能的第二份副本由同步脚本维护。工具安装和项目接入分别验证，网页开发依赖以 demos/web/package-lock.json 为准。

## 验收顺序

| 环境 | 操作 | 判定与证据 |
|---|---|---|
| Storybook | 固定数据，为按钮、浮层、列表建立默认、禁用、等待、失败和长文案故事 | 打开独立故事重现错误，确认禁用项不提交且重试保留输入 |
| Playwright | 在 320、390、768、1440 宽度执行键盘和指针路径，分别截图初始、操作中、完成 | 无横向越界、控制台异常、失焦或被裁切的详情。刷新后核对存储 |
| axe-core | 在页面、弹窗、深浅主题和减少动效分支运行扫描 | 按节点记录影响、修复、复测及待人工项。读屏、触控和信息顺序单独测试 |
| Android / iOS | 使用模拟器或设备录制新增、重开、删除与取消 | 分币值、分类合计和余额可复算，重开保留已存记录，附平台、版本和录制范围 |

先执行 `python tests/upstream.py` 逐文件比对，再执行 `npm test`。更新时在独立目录解开固定提交，比较新增、删除、资源和许可；复核改动后一起更新源码、清单与校验表。若修改业务封装，将其放在快照之外，避免升级时覆盖。
