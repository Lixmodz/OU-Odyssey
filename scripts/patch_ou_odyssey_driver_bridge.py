#!/usr/bin/env python3
"""Forward the launcher-selected Vulkan driver through nx2ARM's existing port API."""
from pathlib import Path
import sys

root = Path(sys.argv[1])
service = root / "java/com/nx/android/PortService.kt"
runner = root / "java/com/nx/android/data/PortRunner.kt"
s = service.read_text(encoding="utf-8")
r = runner.read_text(encoding="utf-8")

if 'const val DRIVER = "driver"' not in s:
    pairs = [
        ('        const val BUILD_CORE = "buildcore"\n',
         '        const val BUILD_CORE = "buildcore"\n        const val DRIVER = "driver"\n'),
        ('            buildCore: String = "",\n',
         '            buildCore: String = "",\n            vulkanDriver: String = "",\n'),
        ('            if (buildCore.isNotBlank()) i.putExtra(BUILD_CORE, buildCore)\n',
         '            if (buildCore.isNotBlank()) i.putExtra(BUILD_CORE, buildCore)\n            if (vulkanDriver.isNotBlank()) i.putExtra(DRIVER, vulkanDriver)\n'),
    ]
    for old, new in pairs:
        if old not in s:
            raise SystemExit(f"PortService driver bridge anchor missing: {old!r}")
        s = s.replace(old, new, 1)
    old_call = 'intent.getStringExtra(BUILD_CORE) ?: "",\n'
    if old_call not in s:
        raise SystemExit("PortService runner call anchor missing")
    s = s.replace(old_call, old_call + '                intent.getStringExtra(DRIVER) ?: "",\n', 1)
    service.write_text(s, encoding="utf-8")

if 'vulkanDriver: String = ""' not in r:
    pairs = [
        ('        buildCore: String = "",\n        onEnd: () -> Unit,\n',
         '        buildCore: String = "",\n        vulkanDriver: String = "",\n        onEnd: () -> Unit,\n'),
        ('            sharedFont, firmware, mtReplay, lowMem, buildCore)\n',
         '            sharedFont, firmware, mtReplay, lowMem, buildCore, vulkanDriver)\n'),
        ('                     lowMem: Boolean = false, buildCore: String = ""): List<String> {\n',
         '                     lowMem: Boolean = false, buildCore: String = "", vulkanDriver: String = ""): List<String> {\n'),
        ('            if (buildCore.isNotBlank()) args += listOf("--config", buildCore.trim())\n',
         '            if (buildCore.isNotBlank()) args += listOf("--config", buildCore.trim())\n            if (vulkanDriver.isNotBlank()) args += listOf("--vulkan-driver", vulkanDriver.trim())\n'),
    ]
    for old, new in pairs:
        if old not in r:
            raise SystemExit(f"PortRunner driver bridge anchor missing: {old!r}")
        r = r.replace(old, new, 1)
    runner.write_text(r, encoding="utf-8")

print("PASS: selected Vulkan driver is forwarded to nx2ARM.")
