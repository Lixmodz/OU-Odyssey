# DroidPlay Core source integration

- Upstream: https://github.com/enjoyerofslop/droidplay-core
- Release tag: `v0.8.14`
- Pinned commit: `f9c4792d9a86ba67381562739c069f40d037943f`
- License: MIT; preserve upstream LICENSE and notices.

The repository bootstraps the exact upstream source into `vendor/droidplay-core/` with `scripts/fetch_droidplay_core.sh`. The script verifies the full commit SHA and refuses to silently use a different revision. The source is fetched on the user's build host or CI runner; it is not copied into this repository as a second editable fork.

Run:
```bash
./scripts/fetch_droidplay_core.sh
./scripts/preflight_odyssey.sh
```

Do not commit game dumps, title keys, firmware, generated APKs, or proprietary game assets.
