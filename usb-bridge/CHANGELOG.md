# Changelog

## 0.2.1

- Fixes the amd64 image failing to start with "/usr/bin/usbbridge: not found".
  The usb-bridge 0.2.1 Linux binaries are statically linked, so they run on
  Alpine. The aarch64 image was not affected.

## 0.2.0

- Ready-made images for amd64 and aarch64 on ghcr.io, so the app installs from
  the repository without building anything. Built from the usb-bridge 0.2.0
  release binaries.
- The Dockerfile still builds the app locally from binaries in
  usb-bridge/bin.

## 0.1.0

- First version: the usb-bridge node in Home Assistant OS, with its page in
  the sidebar. Attach devices from other machines (also over reverse
  connect) and share this machine's devices. Works with Protection mode on.
