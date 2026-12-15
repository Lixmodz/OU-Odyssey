# OU-Odyssey

Dedicated Android port project for Super Mario Odyssey, based on DroidPlay Core 0.8.14 and the title-specific nx2arm profile.

## Current status

The repository now has a reproducible bootstrap for the exact DroidPlay Core upstream commit. The source is fetched into `vendor/droidplay-core/` by the build scripts and its full commit SHA is checked. This repository does **not** yet contain a verified playable APK; compilation and device validation remain pending.

## Target

- Title ID: `0100000000010000`
- Android target: ARM64 + Vulkan
- Orientation: landscape
- Profile: nx2arm Android profile for Super Mario Odyssey

## Build

On a compatible Windows 10/11 or Linux x86_64 build host, install the upstream build prerequisites, then run:

```bash
./scripts/fetch_droidplay_core.sh
./scripts/preflight_odyssey.sh
./scripts/build_odyssey_android.sh "/path/to/your/local/game-dump" "/path/to/local/prod.keys"
```

The preflight reports missing build dependencies. The build wrapper uses the game's own Title ID and writes output under `dist/` unless another output folder is supplied.

## Requirements

- Android 10+ ARM64 device with Vulkan support.
- Compatible Windows 10/11 or Linux x86_64 build host.
- Android SDK/NDK and all dependencies required by the pinned DroidPlay Core revision.
- The user's own legally obtained game data and keys, kept local.

## Legal and repository hygiene

Do not commit or distribute game dumps, title keys, firmware, proprietary binaries, generated APKs, or copyrighted game assets. Keep all personal game data and keys out of GitHub, CI, and chat.

## Validation

GitHub Actions validates profiles, shell syntax, and the pinned upstream revision string. It does not build a game APK. A successful APK build is not proof of gameplay compatibility; test boot, Cap Kingdom, controls, audio, save/reload, graphics, and stability on the target device.
