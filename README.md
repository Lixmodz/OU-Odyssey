# OU-Odyssey

Dedicated Android port project for Super Mario Odyssey, using DroidPlay Core 0.8.14 and the title-specific nx2arm profile.

## Current status

Foundation and profile integration are prepared. This repository does not yet contain a verified playable APK. Build and device validation remain required.

## Target

- Title ID: `0100000000010000`
- Android target: ARM64 + Vulkan
- Orientation: landscape
- Profile: nx2arm Android profile for Super Mario Odyssey

## Requirements

- Android 10+ ARM64 device with Vulkan support.
- Linux x86_64 or Windows 10/11 build host/CI runner.
- Android SDK/NDK and the dependencies required by the pinned DroidPlay Core revision.
- A legally created dump of the user's own game and required update/keys, kept local.

## Legal and repository hygiene

Do not commit or distribute game dumps, title keys, firmware, proprietary binaries, or copyrighted game assets. The project repository should contain source code, build scripts, profile metadata, and documentation only.

## Validation

Run the profile validator and CI workflow before attempting a device build. A successful APK build is not proof of gameplay compatibility; test boot, Cap Kingdom, save/reload, graphics, audio, and stability on the target device.
