#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
case ${1:-} in
  --loader) [[ $# == 1 ]]; CROSS=${CROSS:-aarch64-none-elf-} sh shim/herolte/build.sh ;;
  --dispatch)
    [[ $# == 2 && $2 =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] || { echo 'Usage: ./build.sh --dispatch OWNER/REPO'; exit 2; }
    [[ -z $(git status --porcelain) ]] || { echo 'Commit or remove local changes first.'; exit 1; }
    ref=$(git branch --show-current); [[ -n $ref ]]
    remote=$(gh api "repos/$2/git/ref/heads/$ref" --jq .object.sha)
    [[ $remote == $(git rev-parse HEAD) ]] || { echo 'Remote branch does not match HEAD.'; exit 1; }
    gh workflow run xnu.yml -R "$2" --ref "$ref" -f machine_config=HEROLTE -f macos_version=13.5 -f kernel_config=DEVELOPMENT
    gh workflow run mesa-ios.yml -R "$2" --ref "$ref"
    echo 'Check both job conclusions and download matching artifacts.' ;;
  *) echo 'Use --dispatch OWNER/REPO for CI or --loader for the local ARM64 loader.'; exit 2 ;;
esac
