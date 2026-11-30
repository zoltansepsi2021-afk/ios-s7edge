# Contributing

Use a topic branch from the relevant iOS 16 revision. Keep patches small, document the original source/commit and applicable license, and explain the hardware evidence. Do not copy closed firmware or private Apple binaries into patches. Preserve upstream notices. Do not mix iOS 18/26 patches into the iOS 16 series without checking ABI and kernel version.

Run `python3 tools/community.py check` and the upstream `python3 tools/validate-repo.py` (the latter may report inherited patch-number gaps). Submit a PR with the kernel/userspace commit, build results, device variant, boot arguments, test outcomes, and rollback plan. For register writes include the matching hardware reference and failure path. Never claim a working feature on the basis of a successful build alone.

Redact identifiers, serials, IMEI, MAC/BSSID, network credentials, Apple account data, personal paths and user data before sharing logs. Do not attach raw dumps, IPSWs, dyld caches or unredacted crash reports. Keep firmware extraction local. Test only on hardware you own or are authorized to modify.
