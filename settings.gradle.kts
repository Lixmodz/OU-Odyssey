pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
plugins {
    id("com.android.application") version "9.4.1" apply false
    // 2.4.21 is published and resolves from the Gradle Plugin Portal.
    id("org.jetbrains.kotlin.plugin.compose") version "2.4.21" apply false
    id("com.google.devtools.ksp") version "2.3.15" apply false
    id("com.google.dagger.hilt.android") version "2.60.1" apply false
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "OU-Odyssey"

// Keep the repository root as the Gradle root. The nx2ARM Android wrapper
// supplies the Gradle distribution; the OU Android module lives in ./app.
include(":app")
project(":app").projectDir = file("app")
