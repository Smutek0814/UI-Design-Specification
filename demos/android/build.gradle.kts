plugins {
    id("com.android.application") version "9.5.3"
    id("org.jetbrains.kotlin.plugin.compose") version "2.5.0"
}
android {
    namespace = "gallery.field"
    compileSdk { version = release(37) { minorApiLevel = 2 } }
    defaultConfig {
        applicationId = "gallery.field"
        minSdk = 26
        targetSdk = 37
        versionCode = 1
        versionName = "1.0"
    }
    buildFeatures { compose = true }
    androidResources { noCompress += "mp3" }
    sourceSets["main"].assets.srcDir("../media")
}
dependencies {
    implementation("gallery:miuix:local")
    implementation("gallery:symbols:local")
    implementation("androidx.activity:activity-compose:1.13.1")
    implementation("org.jetbrains.compose.foundation:foundation:1.13.0")
}
