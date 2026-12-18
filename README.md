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

This repository has no installation image or release workflow. The
[base releases](https://github.com/Crown-OS/crownos/releases) contain
the optional profile tools for existing Linux installations.
See the [user guide](https://github.com/Crown-OS/crownos/blob/main/platforms/README.md)
and [build and release instructions](https://github.com/Crown-OS/crownos/blob/main/docs/platforms.md).

Licensed under [Apache 2.0](LICENSE-APACHE) or [MIT](LICENSE-MIT).
