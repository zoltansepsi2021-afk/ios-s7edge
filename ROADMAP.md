# Roadmap

## V6.0 — release gate
- [ ] Successful kernel and Mesa CI for identical revision.
- [ ] Test clean-device installation and rollback on SM-G935F.
- [ ] Verify V5.2 regressions: display, touch, audio, haptics, thermal stability.
- [ ] Test Safari, network reachability, Bluetooth, panel power and shutdown individually.
- [ ] Test selective Metal and front camera only after basic stability.

## Later milestones
- Rear camera: distinguish IMX260/S5K2L1 and implement the correct ISP/power sequencing.
- Motion sensors: Exynos 8890 SSP/BBD transport, firmware compatibility and HID bridge.
- FaceTime: camera, audio capture, media and communication-service integration.
- GPU: instrument frame time, resource lifetime and scheduling; avoid unmeasured clock changes.
- Improve first-time installation, log collection and clean-machine reproducibility.
