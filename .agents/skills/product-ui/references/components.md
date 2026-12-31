# 组件选型与接入

从全部组件接入清单查分类。Web 每条记录附带挂载代码、样式依赖和源文件。Compose 每条记录指向对应 Kotlin 用法或分类说明。用 registry.json 中的 id 做稳定引用，禁止依赖数组顺序、文件序号或展示名。

## 先确定谁持有状态

| 意图 | 首选组件 | 传入 | 传出与失败处理 |
|---|---|---|---|
| 执行一次 | 文本按钮，紧凑工具栏可用有名称的图标按钮 | 标签、可用性、忙碌 | 单次命令，重复触发合并，失败允许重试 |
| 持续生效 | 开关 | 当前确认值、可用性 | 新值，失败回滚并说明原因 |
| 一批设置一起确认 | 复选框组 | 已选 ID 集合 | 草稿集合，保存后提交，取消还原 |
| 互斥选择 | 少量用单选组，多项用选择器 | 可选 ID、当前 ID | 只提交有效项，选项更新后检查原值 |
| 连续调节 | 滑块加数字输入 | 当前位置、上下限、步长、单位 | 拖动时预览，结束时提交，取消复原 |
| 搜索与录入 | 有标签的输入框 | 文本、约束、说明、错误 | 区分输入和提交，选字期间不发命令 |
| 切换位置 | 链接、导航栏或侧栏 | 路由、当前目的地 | 更新历史，返回时恢复来源 |
| 查看上下文操作 | 菜单或非模态浮层 | 锚点、命令、可用性 | 执行或取消，关闭恢复焦点 |
| 确认重要后果 | 对话框或独立确认页 | 对象、范围、后果 | 安全退出，执行中避免二次提交 |
| 查找与比较 | 列表、表格、图表 | 记录、排序、范围、单位 | 选择按 ID 保存，缺测留空并说明 |
| 表达过程 | 进度条、局部加载、状态文字 | 任务 ID、进度或阶段 | 成功、失败或取消立即停止，过期响应丢弃 |
| 解释与纠错 | 字段说明、行内错误、通知 | 目标、原因、可执行的下一步 | 错误与目标关联，操作后更新，必要信息持续可见 |

原生控件与已有组件能满足需求时先复用。需要自绘时，先写下替代入口、焦点顺序、读屏含义和退化形式。第三方片段允许只取结构或某个过渡。原始样式和演示数据均需经过产品适配。

## Web 从零挂载

在仓库根目录执行 `npm run build`。将整个 `dist/components/` 复制到页面旁，保留 catalog.js、modules、样式模块与许可文件的相对位置。以下页面可直接在本地打开。

```html
<!doctype html>
<html lang="zh-CN">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>收藏反馈</title>
<div id="preview" style="height:300px"></div>
<script src="components/index.js"></script>
<script>
  const host = document.querySelector('#preview')
  DesignUI.mount(host, 'lucian-022', {theme: 'light'}).catch(() => {
    host.textContent = '组件加载失败，请检查构建目录。'
  })
</script>
</html>
```

清单里每行的挂载表达式都能替换上面的调用。小型示例容器至少预留 240 px，整页、滚动和布局类按目标视口给高度。在窄窗重新测量固定宽度片段，检查内部滚动与焦点裁切。

| 公共入口 | 返回与边界 |
|---|---|
| `await DesignUI.ready` | 等待清单注册。加载失败检查脚本地址与同目录 catalog.js |
| `DesignUI.list()` | 返回记录副本，按 source、group、platform、tags 过滤 |
| `await DesignUI.read(id)` | 返回路径到源码的映射，支持两种平台，未知 ID 抛错 |
| `DesignUI.documentFor(id, files, options)` | 生成 Web 预览文档，主题为 light 或 dark |
| `await DesignUI.mount(host, id, options)` | 在容器中替换为隔离 iframe。并发时最后一次请求生效，过期调用返回 null |

### 迁入实际产品

```js
async function inspectComponent(id) {
  await DesignUI.ready
  const item = DesignUI.list().find(row => row.id === id)
  if (!item) throw new Error('组件不存在')
  const files = await DesignUI.read(id)
  return {item, source: files[item.path], style: files['theme.css'] ?? ''}
}
```

1. **取源码。** 用上面的函数找出结构、样式和脚本。在自己的模块中拆分三者。预览 iframe 限制网络、外部字体、表单提交和跨文档访问，业务事件放在宿主组件中实现。
2. **装样式。** Galaxy 的 base 为空时使用片段自带样式，为 utilities 时加工具样式。Lucian 使用基础主题，保留 ux 根类和变量。将通用选择器、动画名和资源 ID 限定在实例内。多次渲染不能共享同一表单 ID。
3. **接数据。** 把计数、倒计时、随机成功、示例链接换成真实输入和事件。调用方持有数据。内部只维护悬停、焦点和过渡。卸载时停止计时器、动画帧、观察器和外部监听。
4. **接主题。** 内嵌文档使用 `--ui-` 加变量键名。直接移植时在局部根节点提供同名变量，逐项替换固定色。深色、强制颜色、减少动效和字体放大分别复测。
5. **接异常。** 每个交互至少走正常、取消、失败、恢复四条路径。外部图片缺失时保留名称与位置。断网不能让用户误以为已保存。

### 两个 Web 示例

**Galaxy 分块加载**　使用 galaxy-3086 表达时长未知的小任务。原始片段只画循环。由内容区域设置 aria-busy，旁边用 role="status" 报告当前阶段。动画本身对读屏隐藏。请求结束或离屏即停止，减少动效时保留文字。

**Lucian 收藏反馈**　原始按钮内置计数与粒子。将按钮的 aria-pressed、图形与数值绑定到同一条记录。一次触发仅提交一次，失败恢复旧值。快速切到另一条记录后，旧请求只能更新原记录。账本按流水 ID 打开详情，删除前核对当前记录。

## Compose 从工程接入

完整工程说明 · Mochi 用法 · Miuix 用法

先确定目标平台和源码集。使用仓库内的两个独立构建时，同一编译目标只引入一种 design.ui 入口，两套库包含同名主题和按钮。以下假设业务目录与 components 同级。

```kotlin
// settings.gradle.kts
includeBuild("../components/compose/mochi") {
    dependencySubstitution {
        substitute(module("design.ui:controls")).using(project(":mochi-compose"))
    }
}
```

```kotlin
// build.gradle.kts
kotlin {
    sourceSets {
        commonMain.dependencies {
            implementation("design.ui:controls:local")
        }
    }
}
```

选择 Miuix 时，将目录改为 `../components/compose/miuix`，项目路径改为 `:miuix-ui`。可选模块在同一个 dependencySubstitution 中增加各自的替代坐标，并在对应 sourceSet 声明依赖。仅桌面实现放 desktopMain。版本目录、编译插件与目标平台以各模块构建脚本为准。

| 需要的能力 | 模块 | 接入前检查 |
|---|---|---|
| Mochi 通用控件 | mochi-compose | 主题、字体、事件回调、系统宿主替换 |
| Mochi Markdown、Material 适配、图标 | mochi-markdown、mochi-material3、mochi-icons | 按具体用法添加可选依赖，检查目标源码集 |
| Miuix 基础控件 | miuix-ui | 主题、窗口或 Overlay 宿主、返回行为 |
| Miuix 偏好设置 | miuix-preference | 行与尾部控件共享一次变更，避免双触发 |
| Miuix 玻璃组件 | miuix-glass | 确认背景来源和实底回退，检查滚动性能 |

### Mochi 开关

```kotlin
import androidx.compose.runtime.Composable
import design.ui.DesignTheme
import ui.feice.mochi.basic.MochiSwitch

@Composable
fun BackupSwitch(dark: Boolean, checked: Boolean, busy: Boolean, change: (Boolean) -> Unit) {
    DesignTheme(dark = dark) {
        MochiSwitch(checked = checked, enabled = !busy, onCheckedChange = change)
    }
}
```

在界面根部提供一次主题。调用方读取设置并持有 checked，持久化期间传入 busy。整行点击时将控件和可见标签合并为一个有名称的可操作目标。具体参数见开关示例。

### Miuix 三态复选框

```kotlin
import androidx.compose.runtime.Composable
import androidx.compose.ui.state.ToggleableState
import top.yukonga.miuix.kmp.basic.Checkbox

@Composable
fun SelectAll(visible: Set<Long>, selected: Set<Long>, update: (Set<Long>) -> Unit) {
    val count = visible.count { it in selected }
    val state = when (count) {
        0 -> ToggleableState.Off
        visible.size -> ToggleableState.On
        else -> ToggleableState.Indeterminate
    }
    Checkbox(state = state, enabled = visible.isNotEmpty(), onClick = {
        update(if (state == ToggleableState.On) selected - visible else selected + visible)
    })
}
```

在 Miuix 主题下调用。半选由当前可见集合推导。点击半选补齐本页，点击全选只清空本页。隐藏项单独计数，操作前显示范围。基础复选框 · 偏好设置行

两个生成的 DesignTheme 入口映射 primary、onPrimary、page、ink。其他主题角色按各库资源配置。在仓库根目录运行 `npm run build` 后，从 components/compose 运行 `./gradlew compileComponents`，Windows 使用 `.\gradlew.bat compileComponents`。此任务验证桌面编译。各移动平台和宿主需分别运行。

## 交付一条新记录

条目登记 id、source、platform、group、title、tags、path、base 和 description。路径相对 components，ID 唯一且长期稳定。Web 附带依赖与状态说明，Compose 用法注明模块、导入、参数、回调和适用平台。保留来源与许可，更新来源清单。

构建自动刷新分类清单。直接修改生成表格会在下次构建时被覆盖。新增类别先补充 tests/usage.py 中的选型和验收规则。检查两个实例并排、空值、最长文本、焦点叠加选中、禁用、网络失败、反复挂载和卸载。按实际复现记录测试范围。

## 接入整套外部源码

在上游目录按仓库选型。[按任务查实现](资源与验收.md)。现有 DesignUI.mount 面向单个 Web 片段。需要多个控件共享状态时，在应用层组合 React 控件，统一管理业务数据。动画卸载时取消计时，Sonner 只负责短反馈，错误保留在字段旁。

例如在 demos/web 下直接从内置 Embla 入口创建轮播。绑定真实裁切容器与前进按钮，页面卸载时调用返回的函数。

```ts
import EmblaCarousel from "../../components/upstream/embla-carousel/packages/embla-carousel/src/components/EmblaCarousel"

export function connect(viewport: HTMLElement, next: HTMLButtonElement) {
  const carousel = EmblaCarousel(viewport, { loop: false })
  const advance = () => carousel.goToNext()
  const update = () => { next.disabled = !carousel.canGoToNext() }
  carousel.on("select", update).on("reinit", update)
  update()
  next.addEventListener("click", advance)
  return () => {
    next.removeEventListener("click", advance)
    carousel.destroy()
  }
}
```

接入前按包内 package.json 区分开发依赖和运行依赖。Tailwind 限定扫描范围，避免把上游全部示例编进产品；Radix 管焦点时由业务层持有选中值；Floating UI 只负责坐标，禁止两个监听器同时控制关闭。原生端用 Compose 或 SwiftUI 表达同一行为契约。[页面与组件规划](页面与组件规划.md)给出了月度汇总的可复算样例。
