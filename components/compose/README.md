# Compose 组件调用

构建入口为当前目录的 `settings.gradle.kts`。根任务 `compileComponents` 编译两套桌面实现。各平台依赖、源码集、编译器与版本目录分开解析，业务代码可以在自己的源集内直接导入各组件。

| 用途 | 模块 | 项目入口 |
|---|---|---|
| 主题和通用控件 | mochi-compose | [DesignUI.kt](mochi/mochi-compose/src/commonMain/kotlin/design/ui/DesignUI.kt) |
| 基础、扩展和玻璃控件 | miuix-ui、miuix-preference、miuix-glass | [DesignUI.kt](miuix/miuix-ui/src/commonMain/kotlin/design/ui/DesignUI.kt) |

### 引用本地实现

在业务工程的 `settings.gradle.kts` 中引用所选模块的构建目录。下例假定业务工程与 components 平级。

```kotlin
includeBuild("../components/compose/miuix") {
    dependencySubstitution {
        substitute(module("design.ui:controls")).using(project(":miuix-ui"))
    }
}
```

使用 Mochi 时将目录末尾换成 `mochi`，项目路径改为 `:mochi-compose`。在业务工程的 `build.gradle.kts` 中加入以下声明。

```kotlin
kotlin {
    sourceSets {
        commonMain.dependencies {
            implementation("design.ui:controls:local")
        }
    }
}
```

如果直接在本目录内开发，使用项目构建中声明的 `design.ui:mochi` 或 `design.ui:miuix` 替代坐标。每个目标只选择一套 `design.ui` 实现，避免同名定义。主题层处理 `colors`，业务层持有点击处理、禁用和失败状态。可从[选型规则](../../docs/组件选型.md)复制 Kotlin 用法。

### 维护

- 统一颜色改 [tokens.json](../tokens.json)，回到项目根目录执行 `npm run build`。构建脚本会更新两个模块的主题入口。
- 调整控件行为时直接编辑相应模块的 Kotlin 文件。多平台共用部分放在 commonMain，平台差异在各目标的源码集中实现。
- 调用其他模块前，先查当前模块的 `build.gradle.kts` 和目标平台。主题、按钮以外的原生 API 保留各自的包名和签名。
- 本项目移除了演示应用、商店发布入口、演示基线生成依赖。Windows 原生扩展需另备工具链。依赖下载、Android 编译和本地 SDK 仍由 Gradle 管理。

## 移动端接入

在 [账本规划](../../docs/页面与组件规划.md) 中，金额由业务层解析为分，主题由宿主传入。逐个核对输入法、焦点、返回取消和缩放。组件编译与 App 安装分别验收。
