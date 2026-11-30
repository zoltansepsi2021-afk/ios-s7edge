# V6 release testing

Record model/variant, source commit, artifact hashes and boot arguments privately. Start with a known-good V5.2 rollback; test one opt-in feature at a time. A successful kernel build and marker scan do not validate hardware.

- Boot from TWRP; verify touch, Home/Power, UI, idle and temperatures.
- Confirm audio output and haptics remain unchanged.
- Wi-Fi: DHCP, DNS, TCP and HTTPS separately; verify app reachability.
- Safari: launch, WebKit process, local page and ordinary HTTPS page.
- Bluetooth: correct board firmware, toggle, scan, pair; distinguish audio from transport.
- Panel: display off/on and resume; normal shutdown/restart only with rollback ready.
- Metal: selective Weather test; do not switch the compositor without validation.
- Front camera: keep disabled until sensor/rails and buffers verified.
- Repeat cold boot and recovery rollback. Redact logs before filing an issue.
