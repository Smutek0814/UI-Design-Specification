rootProject.name = "design-components"

// 两个编译器版本分别解析，共用本项目的设计变量与组件接口。
includeBuild("mochi") {
    name = "design-mochi"
    dependencySubstitution {
        substitute(module("design.ui:mochi")).using(project(":mochi-compose"))
    }
}
includeBuild("miuix") {
    name = "design-miuix"
    dependencySubstitution {
        substitute(module("design.ui:miuix")).using(project(":miuix-ui"))
    }
}
