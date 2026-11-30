#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ ${1:-} == --install ]]; then
  [[ $(uname -s) == Darwin ]] || { echo 'Use your Linux package manager for git, python3, adb, gh and aarch64 GNU cross tools.'; exit 1; }
  command -v brew >/dev/null || { echo 'Install Homebrew from brew.sh first.'; exit 1; }
  brew install git python gh jq cmake ninja meson bison pkg-config android-platform-tools
elif [[ $# != 0 ]]; then echo 'Usage: ./setup.sh [--install]'; exit 2; fi
python3 tools/community.py check
for tool in git python3 gh adb "${CROSS:-aarch64-none-elf-}gcc"; do command -v "$tool" || echo "Optional/missing: $tool"; done
if [[ $(uname -s) == Darwin ]]; then xcodebuild -version || true; fi
