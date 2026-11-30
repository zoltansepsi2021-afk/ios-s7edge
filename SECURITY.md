# Security and privacy

This port deliberately differs from production iOS security assumptions. Do not use it for sensitive accounts, financial activity or personal data. Do not disclose personal identifiers or proprietary firmware in public issues. Report a sensitive issue privately to the maintainer (use GitHub private vulnerability reporting if enabled; do not post secrets in an issue).

No installer should overwrite BOOT or USERDATA without verifying device identity, mount state, partition geometry, image sizes, checksums and a recovery plan. Preserve recovery and calibration partitions.
