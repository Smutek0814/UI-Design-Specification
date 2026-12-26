// Copyright 2026, mochi-compose contributors
// SPDX-License-Identifier: Apache-2.0

pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
plugins {
    id("org.gradle.toolchains.foojay-resolver-convention") version "1.0.0"
}
dependencyResolutionManagement {
    val web = providers.gradleProperty("mochi.web").isPresent
    // Kotlin 插件会给工程加下载 Node 等工具的仓库。网页版改用下面写明的同一批地址，忽略插件加的
    repositoriesMode.set(if (web) RepositoriesMode.PREFER_SETTINGS else RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
        if (web) {
            fun tool(url: String, layout: String, group: String, name: String) = ivy(url) {
                patternLayout { artifact(layout) }
                metadataSources { artifact() }
                content { includeModule(group, name) }
            }
            tool("https://nodejs.org/dist", "v[revision]/[artifact](-v[revision]-[classifier]).[ext]", "org.nodejs", "node")
            tool("https://github.com/yarnpkg/yarn/releases/download", "v[revision]/[artifact](-v[revision]).[ext]", "com.yarnpkg", "yarn")
            tool(
                "https://github.com/WebAssembly/binaryen/releases/download",
                "version_[revision]/[module]-version_[revision]-[classifier].[ext]",
                "com.github.webassembly",
                "binaryen",
            )
        }
    }
}
rootProject.name = "design-mochi"
include(":mochi-compose")
include(":mochi-nothing")
include(":mochi-ios")
include(":mochi-material3")
include(":mochi-navigation3")
include(":mochi-icons")
include(":mochi-nav-typed")
include(":mochi-markdown")
include(":mochi-lint")
// Windows 原生版只能在 Windows 上构建（要用 clang-cl 编 Skia 桥接、用 windres 编图标），其他系统不加载
if (System.getProperty("os.name").startsWith("Windows")) {
    include(
        ":native-win",
        ":native-win:skiko",
        ":native-win:compose-ui-geometry",
        ":native-win:compose-ui-unit",
        ":native-win:compose-ui-util",
        ":native-win:compose-ui-graphics",
        ":native-win:compose-ui-text",
        ":native-win:compose-animation-core",
        ":native-win:compose-animation",
        ":native-win:compose-ui",
        ":native-win:compose-ui-backhandler",
        ":native-win:compose-foundation-layout",
        ":native-win:compose-foundation",
        ":native-win:mochi-compose",
    )
}
// 网页版：加 -Pmochi.web 才参与构建，其他平台的构建与发布内容不变
if (providers.gradleProperty("mochi.web").isPresent) {
    include(":web:mochi-compose")
}
