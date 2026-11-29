#!/usr/bin/env python3

import re
import sys
import subprocess
from pathlib import Path

here = Path(__file__).resolve().parent

# Finish ALL existing AIR patches first.
subprocess.run([
    sys.executable,
    str(here / "air-herolte-base.py"),
    *sys.argv[1:]
], check=True)

# Locate the Mesa checkout.
roots = set()

for arg in [str(Path.cwd()), *sys.argv[1:]]:
    p = Path(arg).resolve()

    for base in [p, *p.parents]:
        for candidate in [base, base / "mesa"]:
            if (
                candidate /
                "src/gallium/drivers/panfrost/pan_bo.c"
            ).is_file():
                roots.add(candidate.resolve())

assert len(roots) == 1, ("Mesa checkout", roots)

mesa = roots.pop()

bo = mesa / "src/gallium/drivers/panfrost/pan_bo.c"
s = bo.read_text()

# Modify only the existing eviction policy.
# No changes to panfrost_bo_create or AIR allocation logic.

pattern = (
    r"if\s*\(\s*time\.tv_sec\s*-\s*"
    r"entry->last_used\s*<=\s*2\s*\)"
)

matches = list(re.finditer(pattern, s))

assert len(matches) == 1, (
    "Expected upstream eviction policy",
    len(matches)
)

m = matches[0]

replacement = """
uint64_t hero_cached_bytes = 0;

      list_for_each_entry(struct panfrost_bo, cached,
                          &entry->dev->bo_cache.lru, lru_link) {
         hero_cached_bytes += panfrost_bo_size(cached);
         if (hero_cached_bytes > (32ull << 20))
            break;
      }

      if (time.tv_sec - entry->last_used <= 30 &&
          hero_cached_bytes <= (32ull << 20))"""

s = s[:m.start()] + replacement + s[m.end():]

bo.write_text(s)

print("V4 MESA: per-device 32 MiB buffer budget", flush=True)
print("V4 MESA: retention after AIR patches", flush=True)

cache = (
    mesa /
    "src/gallium/drivers/panfrost/pan_disk_cache.c"
).read_text()

assert "LC_UUID" in cache

print("V4 MESA: existing AIR shader cache preserved", flush=True)
