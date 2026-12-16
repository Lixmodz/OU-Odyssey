# Build trigger: revalidate integration after aligning Kotlin Compose plugin to 2.4.21.
#!/usr/bin/env bash
set -Eeuo pipefail

REV="ac679f3aa1a3d6b41d590e409c692a04e8734bf5"
ROOT="${1:-vendor/nx2arm}"

fail() { echo "ERROR: $*" >&2; exit 1; }

[[ -d "$ROOT/.git" ]] || fail "nx2ARM source checkout missing at $ROOT"
ACTUAL="$(git -C "$ROOT" rev-parse HEAD)"
[[ "$ACTUAL" == "$REV" ]] || fail "wrong nx2ARM revision: $ACTUAL (expected $REV)"

ANDROID="$ROOT/android"
APP="$ANDROID/app"
[[ -s "$ANDROID/settings.gradle.kts" ]] || fail "Android Gradle settings missing"
[[ -s "$APP/build.gradle.kts" ]] || fail "nx2ARM Android app Gradle file missing"
[[ -s "$APP/src/main/AndroidManifest.xml" ]] || fail "Android manifest missing"

for path in \
  "$APP/src/main/java/com/nx/android/MainActivity.kt" \
  "$APP/src/main/java/com/nx/android/PortService.kt" \
  "$APP/src/main/java/com/nx/android/data/PortRunner.kt" \
  "$APP/src/main/java/com/nx/android/domain/environment/EnvironmentSetup.kt"; do
  [[ -s "$path" ]] || fail "required runtime source missing: $path"
done

grep -q 'porter.phone_cli' "$APP/src/main/java/com/nx/android/data/PortRunner.kt" \
  || fail "phone porter entry point not found"
grep -q 'applicationId = "com.nx.arm"' "$APP/build.gradle.kts" \
  || fail "unexpected upstream Android application identity"

echo "PASS: pinned nx2ARM Android source tree and phone porter contract are present."
echo "This is Stage 1 source validation only; it does not build an OU-Odyssey APK."
