# 余音

三首本地短曲可直接播放。点击播放，拖到中段，暂停，再切换下一首。检查封面、标题、时长与底色是否同时切换。播放到末尾自动进入下一首，第三首结束回到第一首。每次启动从首曲开始。

## Android

用 Android Studio 打开 [android](android)，配置本机 SDK 与 JDK 21。工程使用 Gradle 复合构建，将 [Miuix 本地实现](../components/compose/miuix) 的 miuix-ui 和 miuix-icons-symbol 直接接入播放器。请保留仓库目录关系。

在仓库根目录运行

```powershell
components/compose/gradlew.bat -p demos/android assembleDebug
adb install -r demos/android/build/outputs/apk/debug/FieldNotes-debug.apk
```

[播放页面](android/src/main/java/gallery/field/PlayerActivity.kt)用 DesignTheme 提供主题，Miuix 的 Slider 负责进度，IconButton 与 Symbol 负责操作，WindowBottomSheet 显示队列。MediaPlayer 每 150 毫秒同步一次时间。拖动期间以手势为准，松手后请求跳转。收藏保存在页面状态里。用模拟器检查播放时打开队列、点选第二首、返回、切换收藏和拖动。真机另测耳机、系统中断与读屏。

## iPhone 与 Mac

在 macOS 安装 Xcode 和 XcodeGen，打开终端进入仓库根目录。运行以下命令构建两个目标。

```sh
bash demos/apple/build.sh FieldNotes
bash demos/apple/build.sh FieldNotesMac
```

[SwiftUI 源码](apple/Sources/FieldNotes.swift)使用 AVAudioPlayer 读取内置曲目，按平台编译手机和桌面布局。iPhone 采用系统符号、进度滑杆、音量视图和可收起的队列。Mac 使用可调整的分栏和常驻队列。原生组件遵循 Apple 平台环境。真机验证要检查音量入口、辅助字号、安全区、拖动后的实际播放位置和手势关闭队列。

- iOS 17 及以上。构建脚本生成 `demos/apple/build/FieldNotes.ipa`，内含 arm64 设备应用。此包需要安装者自己的 Apple 开发签名才能在 iPhone 上运行。也可以在 Xcode 打开生成的 FieldNotes.xcodeproj，选择 FieldNotes、自己的 Team 和设备后运行。
- macOS 14 及以上。输出 `demos/apple/build/FieldNotesMac.zip`。脚本对本地应用做临时签名，开发构建未公证。使用 Xcode 可直接运行 FieldNotesMac。
- [GitHub Actions](../.github/workflows/gallery-apple.yml) 在两个 macOS 任务中分别检查并打包产物。下载 Actions 附件后先解开外层 ZIP。

## Windows

在 Windows 安装 .NET 10 桌面 SDK，在仓库根目录执行

```powershell
dotnet run -c Release --project demos/windows/FieldNotes.csproj
dotnet publish demos/windows/FieldNotes.csproj -c Release -o dist/Overtone
```

[WPF 界面](windows/MainWindow.xaml)通过 [WPF UI](https://github.com/lepoco/wpfui) 提供 FluentWindow、TitleBar 和 Button。[播放逻辑](windows/MainWindow.xaml.cs)由 WPF MediaPlayer 和 DispatcherTimer 驱动。保持 media 文件夹与程序同级。默认发布需要 .NET 10 Desktop Runtime。独立分发可在 publish 命令末尾加上 `-r win-x64 --self-contained true -p:PublishSingleFile=true -p:IncludeNativeLibrariesForSelfExtract=true -p:EnableCompressionInSingleFile=true`。按 Tab 聚焦进度条后用方向键调节，空格激活当前按钮或控制播放。

## 素材

三张封面由 ImageGen 生成为项目配图，三段配乐由 Sound 生成。曲名与分类为示例文案。四端共享[媒体目录](media)，每组 JPG 与 MP3 使用相同编号。

| 编号 | 曲目 | 风格 |
|---|---|---|
| 0 | 落日回声 | 电子 |
| 1 | 蓝色潮汐 | 梦幻流行 |
| 2 | 风吹过花园 | 爵士 |

替换素材时保留编号，更新各平台的曲目元数据、封面配色以及对应预览。时长由实际音频读取。

## 运行记录

- Android 模拟器安装 Debug APK 后，打开队列、切换曲目、暂停并跳到 19 秒，确认时间、滑杆和封面一致。
- Windows 本机通过 UI Automation 调用播放和暂停，观察到进度前进，定位到 15 秒后切到下一首，时长随之更新。
- iOS 已编译 iphoneos 目标，检查 Info.plist、arm64 与包内媒体。设备安装、真机截屏和读屏待验证。
- macOS 已编译 Apple Silicon 应用包，核对可执行文件与媒体。桌面交互待实机复核。
