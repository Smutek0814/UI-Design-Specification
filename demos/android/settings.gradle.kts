pluginManagement {
    resolutionStrategy.eachPlugin {
        if (requested.id.id == "com.android.application") useModule("com.android.tools.build:gradle:9.5.3")
    }
    repositories { google(); mavenCentral(); gradlePluginPortal() }
}
dependencyResolutionManagement { repositories { google(); mavenCentral() } }
rootProject.name = "Ledger"
includeBuild("../../components/compose/miuix") {
    dependencySubstitution {
        substitute(module("gallery:miuix")).using(project(":miuix-ui"))
    }
}
