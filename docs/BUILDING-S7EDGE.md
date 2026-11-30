# Building on a clean machine

Kernel and userspace: existing GitHub Actions use macos-15-intel, XNU-era macOS 13.5 inputs, HEROLTE DEVELOPMENT configuration and pinned darwin-xnu-build revision. Runner availability and Apple tooling may change. Use a private source checkout/repository for artifact builds until distribution review is complete. Public source forks can run CI but kernel artifacts are intentionally private-only. Enable Actions, push your chosen branch, then run `./build.sh --dispatch OWNER/REPO` from that branch. GitHub CLI must be authenticated with permission to dispatch workflows. Both jobs must succeed; the kernel workflow can upload partial artifacts even when a later check fails. Download and extract both artifacts. `python3 tools/community.py verify KERNEL_DIR MESA_DIR` checks their manifests and commit identity against your checkout.

The loader uses AArch64 GNU GCC/binutils; install the Arm GNU Toolchain (aarch64-none-elf prefix) or Linux aarch64-linux-gnu cross toolchain from a trusted source. Run `CROSS=aarch64-none-elf- ./build.sh --loader`. Full local XNU compilation is not wrapped: the CI workflow is the reference build recipe.

## Private iOS input

Obtain your own iPhone10,3 iOS 16.7.16 (20H392) IPSW from a legitimate source. Keep it outside the repository. On macOS, with Python 3.10+, full Xcode tools, sudo and sufficient space (allow at least 80 GB), run:

```
./prepare-ios.sh /absolute/path/iPhoneX.ipsw /absolute/private/output-directory
```

The tool selects the D22AP Erase BuildIdentity, extracts the OS/SystemOS/AppOS/DeviceTree members, uses the existing staging scripts to create a 20 GiB HFSX image, and writes compressed raw root plus hashes and the donor ADT. It never uploads files. Install `pyimg4` in a local virtual environment and put its executable on PATH; use the same environment to invoke the script. This path is newly integrated and not yet clean-machine tested. The upstream private `ios-root` workflow is an alternative only in a separate private repo; never make such a repo public.

## Offline BOOT preparation

Supply your own full stock BOOT backup, a generated D22AP ADT, verified kernel artifact and an explicitly reviewed boot-argument text file from a validated Edge release. A V5.2 profile is included for reference in `docs/v52-reference.args`; V6 switches must be selected and tested separately. Do not add RAM banks or copy another phone's stock BOOT.

```
python3 tools/community.py boot KERNEL_DIR /private/stock-boot.img /private/d22ap.adt /private/boot.args /private/new-boot-output
```

This builds the ADT with 1728 MiB and iPhone 8 logical canvas, packages the XNU payload and loader with the original Samsung header, and records hashes. It requires the local loader from the preceding step and refuses boot arguments of 608 bytes or longer. It does not write to the device. New first-install userspace assembly (including stock firmware, audio and local configuration) still needs validation; `tools/v6-prepare-userspace.py` is an existing **update** packager, not a complete fresh-install recipe. See the upstream guide for context only.
