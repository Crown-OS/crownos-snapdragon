# CrownOS for Snapdragon Linux

This repository supplies ARM64 build profiles for the
[CrownOS workspace](https://github.com/Crown-OS/crownos).
Start with a working Linux kernel, firmware and GPU drivers for your laptop.
Use `snapdragon-arm64` for a supported board or `snapdragon-x` for the
X1E80100 and X1P42100 SoCs. The assistant checks the Linux device tree.
Phones and Windows on ARM are outside this profile.

`platform.toml` lists supported SoCs. `config/build.patch` enables outlined
atomics and keeps leaf frame pointers. `config/exclude-packages.list`
omits x86 GPU packages and rEFInd.

`media.toml` and `media.lock` describe a live image for the listed laptops.
`crownos-iso/scripts/build-arm-image.sh` builds it with
`CROWNOS_PLATFORM=snapdragon`. The
[media guide](https://github.com/Crown-OS/crownos-arm/blob/main/docs/media.md)
has the commands and the limits. No laptop is tested yet, and no image is
published. `config/media.list` names the firmware packages that the image adds.

Windows can check the exact product names `83ED`, `XPS 13 9345` and
`Snapdragon-Devkit` on test systems. Only Linux can select the LCD and OLED
variants of the ThinkPad T14s Gen 6 from the device tree. Keep both variants
off the Windows list until each has a tested, unique product name.

The [base releases](https://github.com/Crown-OS/crownos/releases) contain
the optional profile tools for existing Linux installations.
See the [user guide](https://github.com/Crown-OS/crownos/blob/main/platforms/README.md)
and [build and release instructions](https://github.com/Crown-OS/crownos/blob/main/docs/platforms.md).

Licensed under [Apache 2.0](LICENSE-APACHE) or [MIT](LICENSE-MIT).
