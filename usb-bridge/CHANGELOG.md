# Changelog

## 0.3.0

- Built from the usb-bridge 0.3.0 release. Two identical devices without a
  serial number (for example two of the same stick) are now told apart by
  their port, `vid:pid@busid`, so each can be shared and attached on its
  own. A device alone of its model keeps its usual `vid:pid` key.
- Can use devices shared by the new ESP32-P4 board (a high speed network USB
  hub with its own Ethernet port), as well as the ESP32-S3. Not yet tested
  with a real Zigbee coordinator in Zigbee2MQTT or ZHA.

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
