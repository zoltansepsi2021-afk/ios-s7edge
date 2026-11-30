# iOS on Galaxy S7 Edge (Exynos)

An experimental native iOS research port for the Samsung Galaxy S7 Edge **SM-G935F / hero2lte / Exynos 8890**, based on [wardevsa/ios-a5xelte](https://github.com/wardevsa/ios-a5xelte). This is a native XNU port, not an emulator, Android theme or daily-driver ROM.

**V6.0 candidate — hardware validation pending.** The last locally reported working baseline is V5.2 with iOS 16.7.16 (20H392). V6.0 adds a group of untested fixes; successful compilation is not proof of working hardware.

> **Danger:** installing this experiment replaces BOOT and erases USERDATA, including Android applications, photos and files. Use a spare unlocked Exynos device with TWRP and verified backups. Snapdragon models, other S7 variants and other firmware versions are outside this fork's tested scope. Do not attempt installation until the release has a verified procedure.

## Compatibility

| Subsystem | V5.2 observations / V6 candidate |
| --- | --- |
| Native iOS / SpringBoard | Home screen reported working on SM-G935F |
| Touch, display, buttons | Working baseline; boot from TWRP to initialize touch |
| CPU / RAM | Eight cores, 1728 MiB baseline; thermal protections retained |
| Mali-T880 / OpenGL ES | Working baseline; V6 diagnostic overhead reduction untested |
| Sound / haptics | Reported working V5.2; regression testing required |
| Wi-Fi | Association and time sync observed; V6 link-event repair untested |
| Safari | V5.2 aborts; V6 targeted bundle resolver untested |
| Bluetooth | V6 transport changes untested; correct local firmware required |
| Display off / shutdown | V6 experimental opt-in hardware paths |
| Metal / Weather | Experimental V6; no working claim |
| Front camera | Experimental; disabled until hardware validation |
| Rear camera / motion sensors / FaceTime | Deferred |
| Modem, cellular, SEP, Apple Pay | Unsupported / not established |

## Start here

1. Clone the source repository (use a private build repository for kernel artifacts pending distribution review), and check out the contributor branch or a documented release revision.
2. Run `./setup.sh` for host/tool checks; on macOS `./setup.sh --install` optionally installs Homebrew build utilities.
3. Run `./build.sh --dispatch OWNER/REPO` to start the existing XNU and Mesa workflows on your pushed branch. Alternatively use the Actions UI. `./build.sh --loader` builds the local loader using an installed AArch64 GCC toolchain.
4. Download the two artifacts from **successful** jobs for the same commit: `xnu-kernel-macos-15-intel` and `mesa-ios`.
5. Follow [Build and root preparation](docs/BUILDING-S7EDGE.md) to make the private iOS image and offline BOOT package.
6. Read [Installation and rollback](docs/INSTALLING-S7EDGE.md). `./install.sh` currently performs **read-only preflight**, not flashing.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md), the [roadmap](ROADMAP.md), and [hardware test checklist](docs/V6-TESTING.md). Small hardware-specific changes, crash analysis, documentation and reproducible tests are welcome. Report exact revisions and distinguish tested behaviour from hypotheses.

## Source and licensing

This fork builds on wardevsa's port, Apple open-source XNU components, blacktop/darwin-xnu-build, Mesa/Panfrost, HakiOS and other upstream work. See [upstream README](docs/UPSTREAM-README.md), [upstream S7 guide](docs/herolte-howto.md) and [licensing notes](docs/LICENSING.md). The upstream S7 guide targets SM-G930F; it is reference material, not an Edge installation recipe. No proprietary iOS root image, shared cache, Samsung/Broadcom firmware, personal dumps or credentials should be published here. Obtain required inputs privately from their legitimate sources.

This is an independent research project, not affiliated with Apple or Samsung.
