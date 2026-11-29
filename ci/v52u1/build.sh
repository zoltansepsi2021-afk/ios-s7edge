#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
shasum -a 256 -c INPUTS.sha256
mkdir -p out
sdk=$(xcrun --sdk iphoneos --show-sdk-path)
xcrun --sdk iphoneos clang -arch arm64 -isysroot "$sdk" -miphoneos-version-min=16.0 -O2 -Wall -o out/autorun hero-run.c -L lib -ldrm.2 -lobjc -framework Foundation -Wl,-rpath,/private/var/herolte/lib
codesign -s - -f --entitlements hero-run.entitlements out/autorun
codesign --verify --strict out/autorun
lipo out/autorun -verify_arch arm64
git rev-parse HEAD > out/BUILD_COMMIT
cp INPUTS.sha256 out/INPUTS.sha256
(cd out && shasum -a 256 autorun BUILD_COMMIT INPUTS.sha256 > SHA256SUMS)
