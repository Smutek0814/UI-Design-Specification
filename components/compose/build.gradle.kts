plugins { base }

tasks.register("compileComponents") {
    group = "build"
    dependsOn(gradle.includedBuild("design-mochi").task(":mochi-compose:compileKotlinDesktop"))
    dependsOn(gradle.includedBuild("design-miuix").task(":miuix-ui:compileKotlinDesktop"))
}
tasks.named("assemble") { dependsOn("compileComponents") }

