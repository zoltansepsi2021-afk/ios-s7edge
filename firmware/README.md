# Private firmware inputs

No firmware binaries belong here. The upstream S7 guide describes read-only extraction of BCM4359 Wi-Fi firmware, CLM and board NVRAM from the device's own VENDOR partition. Verify the actual paths and board variant on your SM-G935F. Store network credentials and extracted files outside the repo. Bluetooth uses module-specific HCD firmware; the V6 packager accepts only the recovered known hashes below. A matching hash does not establish which module is fitted.

- Semco BCM4359C0: `4a9a07f69a0b56c9cacace2ac06705fa16c5973b3594005286afcb59b3610339`
- Murata BCM4359C0: `3151f883c2ccc61d2da38c92ef0a266d42754f626ea0579c7c7138265c52bf77`

Do not use a different phone's calibration files or publish extracted firmware. Keep Bluetooth disabled if the variant is unconfirmed.
