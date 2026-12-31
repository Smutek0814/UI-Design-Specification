plugins {
    id("com.android.application") version "9.5.3"
    id("org.jetbrains.kotlin.plugin.compose") version "2.5.0"
}
android {
    namespace = "design.ledger"
    compileSdk { version = release(37) { minorApiLevel = 2 } }
    defaultConfig {
        applicationId = "design.ledger"
        minSdk = 26
        targetSdk = 37
        versionCode = 1
        versionName = "1.0"
    }
    buildFeatures { compose = true }
}
dependencies {
    implementation("gallery:miuix:local")

    implementation("androidx.activity:activity-compose:1.13.1")
    implementation("org.jetbrains.compose.foundation:foundation:1.13.0")
}
