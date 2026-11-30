# Installation and rollback — NOT a public flashing recipe yet

Use an expendable SM-G935F (Exynos) with an unlocked bootloader and working TWRP. Installing replaces BOOT and destroys Android USERDATA. Android encryption and backups are device-specific. Preserve a full stock BOOT, recovery, EFS/calibration and Android/user-data backups off the phone; validate they can be read and restored in TWRP, and retain the correct Samsung stock recovery firmware. Never share those backups. Keep recovery intact.

Run `./install.sh --serial YOUR_ADB_SERIAL` in TWRP for read-only identity and partition preflight. It requires hero2lte/SM-G935F identity, the tested BOOT and USERDATA geometry, and unmounted USERDATA. It does not back up or write anything. If any check fails, stop. Do not substitute device paths or assume the partition layout is universal.

A first installation still requires a verified userspace drop, correct board firmware and safe write/verify tooling. The upstream `herolte-flash-root.py` and `herolte-drop.py` perform destructive raw writes, and their transfer method has not been validated for this Edge release. Do not treat their upstream examples as an Edge installer. The V6 update package is not a complete clean installation. Public write instructions are gated on clean-install and rollback testing.

Rollback requires a verified matching Android BOOT and compatible original USERDATA / Android installation, not just an older iOS kernel. If iOS fails, enter recovery; do not overwrite recovery or calibration partitions. Restore via the verified device-specific backup procedure. Never restore another phone's partitions.
