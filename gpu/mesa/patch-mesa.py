#!/usr/bin/env python3

import subprocess
import sys
import re
from pathlib import Path

here = Path(__file__).resolve().parent

subprocess.run([
    sys.executable,
    str(here / "patch-mesa-base.py"),
    *sys.argv[1:]
], check=True)

candidates = []

for p in [Path.cwd(), *map(Path, sys.argv[1:])]:
    for candidate in [p, p / "mesa"]:
        if (candidate / "src/gallium/drivers/panfrost/pan_bo.c").is_file():
            candidates.append(candidate.resolve())

roots = list(dict.fromkeys(candidates))
assert len(roots) == 1, ("Cannot locate Mesa", roots)

mesa = roots[0]
pan = mesa / "src/gallium/drivers/panfrost"

for name in [
    "panfrost-disk-cache-darwin.patch",
    "panfrost-retain.patch"
]:
    patch = here / "v4" / name

    subprocess.run([
        "git", "-C", str(mesa),
        "apply", "--check", str(patch)
    ], check=True)

    subprocess.run([
        "git", "-C", str(mesa),
        "apply", str(patch)
    ], check=True)

    print("V4 MESA: applied", name, flush=True)

bo = pan / "pan_bo.c"
header = pan / "pan_device.h"
device = pan / "pan_device.c"

s = bo.read_text()
h = header.read_text()
d = device.read_text()

assert "#define REDWOOD_BO_BUDGET (64ull << 20)" in s

s = s.replace(
    "#define REDWOOD_BO_BUDGET (64ull << 20)",
    "#define REDWOOD_BO_BUDGET (32ull << 20)"
)

# Keep cache accounting isolated to each GPU device.
s = s.replace(
    "redwood_bo_cache_stats.",
    "dev->hero_bo_cache_stats."
)

s = s.replace(
    "struct redwood_bo_cache_stats redwood_bo_cache_stats;",
    ""
)

h, n = re.subn(
    r"(struct panfrost_device\s*\{)",
    r"""\1
   struct {
      uint64_t hits, misses, evicted, evicted_bytes;
      uint64_t cached_bytes, cached_bos;
   } hero_bo_cache_stats;""",
    h,
    count=1
)

assert n == 1

anchor = "pthread_mutex_init(&dev->bo_cache.lock,"
initialise = (
    "memset(&dev->hero_bo_cache_stats, 0, "
    "sizeof(dev->hero_bo_cache_stats));\n   "
)

if anchor in s:
    assert s.count(anchor) == 1
    s = s.replace(anchor, initialise + anchor)
elif anchor in d:
    assert d.count(anchor) == 1
    d = d.replace(anchor, initialise + anchor)
else:
    raise RuntimeError("Cache initialisation not located")

bo.write_text(s)
header.write_text(h)
device.write_text(d)

cache = pan / "pan_disk_cache.c"

s = cache.read_text()
s = s.replace("redwood-metal-cache", "herolte-shader-cache")
s = s.replace('"64M"', '"32M"')

assert "LC_UUID" in s
assert "MESA_SHADER_CACHE_DIR" in s

cache.write_text(s)

print("V4 MESA: per-device 32 MiB buffer budget", flush=True)
print("V4 MESA: persistent shader caching", flush=True)
