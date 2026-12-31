# 实例工程与复测

| 目标 | 运行入口 | 实际验证 |
|---|---|---|
| Web | [After Hours](web/src/main.jsx)，React 与 Vite | Edge 的 320、390、768、1440 四种宽度，交互和 axe 自动检查。预览录自真实浏览器 |
| Windows | [Kinetic](windows/Kinetic.csproj)，WPF 与 WebView2 | 发布 win-x64 自包含程序，运行宿主并通过 WebView2 捕获四幕交互 |
| Android | [小账](android/src/main/java/design/ledger/LedgerActivity.kt)，Kotlin、Compose、Miuix | Android 模拟器安装 APK，新增、切月、错误处理、重启、取消和确认删除 |
| iOS | [小账](apple/Sources/Ledger.swift)，SwiftUI | [macOS 构建与交互测试](https://github.com/Smutek0814/UI-Design-Specification/actions/runs/52961896508)，iPhone 模拟器录屏和 arm64 设备编译 |

## 打开展厅

在仓库根目录安装 Node、Python 及 npm 依赖。开发时用 `npm --prefix demos/web run dev`，静态发布走下面的命令。生产目录为 dist/showroom，保持该目录结构，通过 HTTP 打开。组件目录在首次打开时读取，使用本地脚本和沙箱 iframe。

```sh
npm --prefix demos/web ci
npm --prefix demos/web run build
python -m http.server 4173 --bind 127.0.0.1 --directory dist/showroom
```

- **序幕**　点击自动巡览每幕约 5.8 秒，点暂停能停留操作。滚轮、导航、方向键和左右滑动可以手动切换。系统减少动效时保留章节导航。
- **组件库**　切换光线开关，按 End 将亮度调至上限。滑动至收藏再刷新，检查收藏状态。打开摄影信息，按 Esc 返回原按钮。打开「浏览全部组件」，搜索 galaxy-0001，检查预览和源码，再搜索 miuix 查看 Compose 示例。
- **动效实验**　用舒缓、匀速、回弹各重播一次。按 Home 把时间调至 100 ms，再拖动到 1500 ms。点击复制 CSS，剪贴板被拒绝时手动选中返回文本。
- **设计规范**　复制色值，核对页面样式中的四个 CSS 变量。切回序幕，检查进度、构图和导航选中项。

在已安装 Edge 的主机运行 `npm --prefix demos/web test`。启动 [Storybook](web/.storybook/main.js) 用 `npm --prefix demos/web run storybook`，构建独立预览用 `npm --prefix demos/web run build-storybook`。[测试路径](web/tests/showroom.spec.js)包含键盘、浮层、减少动效、源码检索、错误监测和无障碍自动扫描。读屏、Windows 高对比、物理触屏及 200% 字号待验证。

网页直接编译仓库内的 shadcn/ui Switch、Embla Carousel 与 Sonner，Lucide 图标从本地图标目录读取。Tailwind 负责样式编译，Radix 处理对话框、滑块、焦点与选择，Motion 负责曲线演示。界面用 Fontsource 的本地字形。见[许可与照片出处](web/public/CREDITS.txt)、[源文件清单](../components/upstream/manifest.json)与[组件挂载器](web/src/Library.jsx)。

## 实录如何产生

| 文件 | 输入和取帧 |
|---|---|
| [Web](previews/web.gif) 和 [目录](previews/library.gif) | Playwright 驱动 Edge，记录鼠标、键盘操作和浏览器绘制的连续帧 |
| [Windows](previews/windows.gif) | 本机 WPF 测试宿主通过 WebView2 捕获画面，在连续帧之间触发与键盘相同的章节切换 |
| [Android](previews/android.gif) | 模拟器录屏，使用 adb 操作表单，金额通过键盘输入 |
| [iOS](previews/ios.gif) | iPhone 模拟器用 simctl 录制 XCUITest 流程，节选浮动操作栏打开表单、切月及删除确认两段 |

## Windows

需要 .NET 10 SDK 和 WebView2 Runtime。先完成上面的静态构建，再运行下列命令。发布目录中的 Site 和运行文件要放在一起。应用启动时从本地目录映射虚拟站点，核心巡览和搜索支持离线使用。

```powershell
dotnet publish demos/windows/Kinetic.csproj -c Release -r win-x64 --self-contained true -o dist/Windows
.\dist\Windows\Kinetic.exe
```

## Android

使用 JDK 21 和 Android SDK，编译平台与扩展级别在 [Gradle 配置](android/build.gradle.kts) 中。Windows 在仓库根目录执行以下命令。模拟器或 USB 调试设备供 adb 安装，应用 ID 为 design.ledger。

```powershell
components/compose/gradlew.bat -p demos/android assembleDebug
adb install -r demos/android/build/outputs/apk/debug/Ledger-debug.apk
adb shell am start -n design.ledger/.LedgerActivity
```

账本用 SharedPreferences 存储 JSON，持久化操作移到 IO 线程。金额以整数分计算。按月汇总，未保存的输入可取消。仓库内的 Compose 主题和主按钮由本地复合构建提供。

## iOS

用 macOS、Xcode 26 或更新版本、XcodeGen 和 iOS 26 模拟器构建。最低部署目标为 iOS 17。执行 `bash demos/apple/build.sh simulator` 生成工程、启动 iPhone 模拟器并运行 [UI 测试](apple/UITests/LedgerTests.swift)。在新测试模拟器运行，保持初始账本为空。录屏和截图输出到 demos/apple/build。录屏从系统启动开始，README 节选两段实际操作。测试会查找原生液态玻璃操作栏，运行前保持系统默认透明度。

在 iOS 26 上检查月份胶囊、记账和保存按钮的触控反馈，再用系统设置检查深色、大字号、降低透明度与减弱动态效果。大字号应让操作栏上下排列，切月和打开最后一条流水都不应被遮挡。旧系统与上述辅助功能分支仍需单独验收。

`bash demos/apple/build.sh device` 创建用于后续签名的 Ledger.ipa。该包未签名。要在 iPhone 上安装，运行 `xcodegen generate --spec demos/apple/project.yml`，在 Xcode 打开 Ledger 工程，选择自己的开发团队、唯一 Bundle ID 和目标设备，完成签名后运行。模拟器与设备包分别保存在[构建记录](https://github.com/Smutek0814/UI-Design-Specification/actions/runs/52961896508)的 Ledger-simulator 和 Ledger-device。真机签名、安装与 VoiceOver 待验证。

## 用三笔记录复算

在空白月份记录工资收入 3,200、餐饮支出 26.50、交通支出 42。预期收入为 3,200.00，支出 68.50，结余 3,131.50。切换月份再切回，重启后复查。删除 42 元交通前先取消一次，再确认删除，结余应为 3,173.50。Android 用模拟器完成新增、切月、重启和删除验证，iOS 自动测试的第三笔同为 42 元，使用餐饮分类。录制环境中实际月份由各系统时钟决定。
