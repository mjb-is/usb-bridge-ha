# Changelog

## 0.4.3

- Built from the usb-bridge 0.4.3 release. With sharing turned off, the note
  no longer points to Windows Settings. The rest of 0.4.3 is in the ESP32
  board firmware: attaching a serial adapter in serial mode no longer
  restarts the board, and a board on Wi-Fi leaves an access point that gives
  it an address but passes no traffic.

## 0.4.2

- Built from the usb-bridge 0.4.2 release. Peers can be ticked (or all
  selected) and unpaired with one question. The rest of 0.4.2 is in the ESP32
  board firmware: forgetting unplugged devices and paired nodes, several at
  once; Retry on a P4 port whose device did not answer; the page following a
  rename; a clearer pairing box.

## 0.4.1

- Built from the usb-bridge 0.4.1 release. The fix is in the ESP32 board
  firmware (a crash on the first request after a start from power on, with a
  named device plugged in); nothing changes in this app apart from the
  version.

## 0.4.0

- Built from the usb-bridge 0.4.0 release.
- Attaching a serial adapter asks how: as a USB device (USB/IP, the
  `/dev/serial/by-id/...` path as before) or as a network serial port.
- Pairing is one way (Home Assistant uses the other machine's devices) or
  both ways, chosen when pairing; the Reverse switch is now "Both ways".
- The pairing dialog scrolls in a small window and no longer lists Home
  Assistant itself or machines already paired.
- ESP32 boards with the 0.4.0 firmware say they only share, and are shown
  that way.

## 0.3.4

- Built from the usb-bridge 0.3.4 release. The fixes are in the ESP32 board
  firmware (hubs and devices plugged in and out while the board runs);
  nothing changes in this app apart from the version.

## 0.3.3

- Built from the usb-bridge 0.3.3 release. The fix is in the ESP32 board
  firmware (devices behind a hub on an ESP32-S3 each get their own bus id);
  nothing changes in this app apart from the version.

## 0.3.2

- Built from the usb-bridge 0.3.2 release. The fixes are on the ESP32 boards'
  own web page (firmware Update button, name card); nothing changes in this
  app apart from the version.

## 0.3.1

- Built from the usb-bridge 0.3.1 release, mostly fixes for the ESP32
  boards. Boards set up fresh on 0.3.1 answer as `usb-bridge.local` and ask
  for a name of their own at the first login.
- Serial mode: a USB serial adapter plugged into Home Assistant can be shared
  as a network serial port instead of over USB/IP (a Serial port option in
  the share dialog, Change on a shared device).
- Quicker resends to ESP32 boards on the local network, so USB audio has
  fewer gaps (60 ms minimum resend time for those connections).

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
