# OU-Odyssey

Dedicated Android port project for Super Mario Odyssey, based on DroidPlay Core 0.8.14 and the title-specific nx2arm profile.

## Current status

- GitHub Actions successfully validates the profile, shell scripts, pinned DroidPlay Core source revision and CLI contract.
- The repository does **not** yet contain a verified playable APK.
- The current upstream game-packing workflow still requires a desktop x86_64 build host. A true phone-only workflow needs an Android-native build pipeline; see [Phone-only build plan](docs/PHONE_ONLY_BUILD_PLAN.md).

## Target

- Title ID: `0100000000010000`
- Android target: ARM64 + Vulkan
- Orientation: landscape
- Profile: nx2arm Android profile for Super Mario Odyssey

## Existing desktop build path

On a compatible Windows 10/11 or Linux x86_64 build host, install the upstream build prerequisites, then run:

```bash
./scripts/fetch_droidplay_core.sh
./scripts/preflight_odyssey.sh
./scripts/build_odyssey_android.sh "/path/to/your/local/game-dump" "/path/to/local/prod.keys"
```

The preflight reports missing build dependencies. The build wrapper uses the game's own Title ID and writes output under `dist/` unless another output folder is supplied.

## Phone-only target

The goal is to manage the project and install builds from the Android phone, with GitHub Actions compiling public source components. The game dump, prod.keys, firmware and generated proprietary game data must stay on the user's device. GitHub Actions must never receive those files. The Android-native extraction and host-build stages are not implemented yet.

## Requirements

- Android 10+ ARM64 device with Vulkan support.
- For the current upstream full game-packing route: compatible Windows 10/11 or Linux x86_64 build host.
- Android SDK/NDK and all dependencies required by the pinned DroidPlay Core revision.
- The user's own legally obtained game data and keys, kept local.

## Legal and repository hygiene

Do not commit or distribute game dumps, title keys, firmware, proprietary binaries, generated APKs, or copyrighted game assets. Keep all personal game data and keys out of GitHub, CI, and chat.

## Validation

The current GitHub Actions workflow validates profiles, shell syntax, the pinned upstream revision and the build wrapper's CLI contract. It does not build a game APK. A successful APK build is not proof of gameplay compatibility; test boot, Cap Kingdom, controls, audio, save/reload, graphics, and stability on the target device.
