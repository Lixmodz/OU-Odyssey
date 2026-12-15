# OU-Odyssey

Dedicated Android port project for Super Mario Odyssey, based on DroidPlay Core 0.8.14 and the title-specific nx2arm profile.

## Current status

- GitHub Actions validates the game profile, shell scripts, pinned DroidPlay Core source revision and CLI contract.
- A separate workflow now attempts to compile the real Android ARM64 native engine libraries for Odyssey from public source code.
- The Android engine artifact, if the workflow succeeds, is **not a complete game APK**: it does not contain the user's extracted game modules, translated shaders, RomFS or other game data.
- The repository does **not** yet contain a verified playable APK.
- The full upstream game-packing workflow still requires a desktop x86_64 build host. The phone-only plan is documented in [Phone-only build plan](docs/PHONE_ONLY_BUILD_PLAN.md).

## Target

- Title ID: `0100000000010000`
- Android target: ARM64 + Vulkan
- Orientation: landscape
- Profile: nx2arm Android profile for Super Mario Odyssey

## Android ARM64 engine build

The workflow [OU-Odyssey Android ARM64 engine](.github/workflows/android-engine.yml) fetches the pinned DroidPlay Core revision, stages the public Odyssey profile and compiles the native Android libraries with the Android NDK. It uploads the resulting shared libraries as a GitHub Actions artifact.

This is a real engine-component build, not a playable APK. The separate game-specific preparation pipeline still has to extract and rewrite the user's own game files and translate shaders locally.

## Existing desktop build path

On a compatible Windows 10/11 or Linux x86_64 build host, install the upstream build prerequisites, then run:

```bash
./scripts/fetch_droidplay_core.sh
./scripts/preflight_odyssey.sh
./scripts/build_odyssey_android.sh "/path/to/your/local/game-dump" "/path/to/local/prod.keys"
```

The preflight reports missing build dependencies. The build wrapper uses the game's own Title ID and writes output under `dist/` unless another output folder is supplied.

## Phone-only target

The goal is to manage the project and install builds from the Android phone, with GitHub Actions compiling public source components. The game dump, prod.keys, firmware and generated proprietary game data must stay on the user's device. GitHub Actions must never receive those files. Android-native extraction, patching, shader translation and complete local packaging are not implemented yet.

## Requirements

- Android 10+ ARM64 device with Vulkan support.
- For the current upstream full game-packing route: compatible Windows 10/11 or Linux x86_64 build host.
- Android SDK/NDK and all dependencies required by the pinned DroidPlay Core revision.
- The user's own legally obtained game data and keys, kept local.

## Legal and repository hygiene

Do not commit or distribute game dumps, title keys, firmware, proprietary binaries, generated APKs, or copyrighted game assets. Keep all personal game data and keys out of GitHub, CI, and chat.

## Validation

The static workflow validates profiles, shell syntax, the pinned upstream revision and the build wrapper's CLI contract. The Android engine workflow compiles native ARM64 components only. Neither is a game APK build or gameplay test. A successful APK build is not proof of gameplay compatibility; test boot, controls, audio, save/reload, graphics and stability on the target device.
