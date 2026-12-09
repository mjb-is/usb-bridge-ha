# usb-bridge for Home Assistant

[![Add the usb-bridge repository to my Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fmjb-is%2Fusb-bridge-ha)

A Home Assistant app that runs [usb-bridge](https://github.com/mjb-is/usb-bridge)
in Home Assistant OS. Add this repository in the app store to install it (see
Install below).

## What it is

With this app, Home Assistant can use a USB device that is plugged into
another machine, such as a Zigbee or Z-Wave stick on a Raspberry Pi, or a
serial adapter at another site, as if it were plugged into Home Assistant.
The link is encrypted and paired. A Home Assistant VM then needs no USB
passthrough and can move between hosts.

The device can be plugged into any machine running usb-bridge, in the same
house or at another site:

* a Linux PC or server, or a Raspberry Pi, with usb-bridge installed
* a Windows PC with usb-bridge installed
* an ESP32-S3 or ESP32-P4 board running the usb-bridge firmware, a small low
  power box that only shares its devices (see
  [suitable boards](https://github.com/mjb-is/usb-bridge/tree/main/firmware/esp32);
  the ESP32-P4 firmware files are in the usb-bridge 0.3.0 release)
* another Home Assistant with this app

Home Assistant can also share its own USB devices with any of these.

usb-bridge is a working name and may change before 1.0.

## Who it is for

Home Assistant OS users (a VM, a mini PC, a Raspberry Pi, Green or Yellow)
who want a radio stick or serial adapter somewhere other than the Home
Assistant machine. The app runs on 64 bit Intel/AMD and 64 bit ARM.

## Quick start

1. Install usb-bridge on the machine with the device and share the device
   there (see the [usb-bridge manual](https://github.com/mjb-is/usb-bridge/tree/main/docs/manual)),
   or flash the usb-bridge firmware on an ESP32 board.
2. Install this app (see Install below) and turn on Show in sidebar.
3. On the machine with the device run `sudo usbbridge pair-code`. On an ESP32
   board, log in to its web page and open Pairing for the code.
4. In Home Assistant open USB bridge in the sidebar, choose Pair with a
   machine, and enter that machine's address and the code.
5. Under Peers, choose the machine and Attach the device.
6. Point Zigbee2MQTT, ZHA or Z-Wave JS at the device's `/dev/serial/by-id/...`
   path.

[usb-bridge/DOCS.md](usb-bridge/DOCS.md) has the full guide, including reverse
connect for machines that cannot accept connections.

## Install

Add this repository to Home Assistant and install the app from it. Ready-made
images for 64 bit Intel/AMD and 64 bit ARM are downloaded automatically.

The quickest way is this link, which opens your own Home Assistant (through
my.home-assistant.io) with the repository address filled in:

[![Add the usb-bridge repository to my Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fmjb-is%2Fusb-bridge-ha)

Or do it by hand. These steps use the labels of Home Assistant 2026.11:

1. In Home Assistant go to Settings, Apps, and select Install app at the
   bottom right. This opens the App store.
2. Open the menu with the three dots at the top right and choose Repositories.
3. Select Add, enter `https://github.com/mjb-is/usb-bridge-ha` and select Add.
4. Back in the App store, usb-bridge appears under usb-bridge apps. Select it,
   then Install, then Start, and turn on Show in sidebar.

Home Assistant looks for new versions of the app every few hours. To look
straight away, open the App store, then the three dots menu, and choose Check
for updates; the app's page then offers the update.

On Home Assistant before 2026.2, apps were called add-ons: the same steps
start from Settings, Add-ons, Add-on store. usb-bridge is an app, not an
integration, so HACS and the Marketplace do not install it.

### Install as a local app instead (for developers)

Most people should use the repository above. This route is for testing your
own build of usb-bridge, or if the images cannot be downloaded:

1. Build the binaries from the usb-bridge repository (`GOOS=linux`,
   `GOARCH=amd64` and `arm64`, `CGO_ENABLED=0`) and put them in
   `usb-bridge/bin/usbbridge-amd64` and `usb-bridge/bin/usbbridge-arm64`.
2. Delete the `image:` line from `usb-bridge/config.yaml`, so that Home
   Assistant builds the app from the Dockerfile.
3. Copy the `usb-bridge` folder to `/local_apps/usb_bridge` on Home Assistant
   (with the Samba or Terminal & SSH app).
4. Settings > Apps > App store > ⋮ > Check for updates, then install
   usb-bridge.

`scripts/deploy-test.sh HAOS_IP BUILD_HOST` does these steps for a test
machine with the Terminal & SSH app. `scripts/ingress.py` and
`scripts/supervisor.py` drive the app and the Supervisor from a script, the
way the sidebar page does. They are for testing.

### Images

`.github/workflows/build.yml` builds `ghcr.io/mjb-is/usb-bridge-ha-amd64` and
`ghcr.io/mjb-is/usb-bridge-ha-aarch64` when a `v*` tag is pushed (the tag must
match `version` in `usb-bridge/config.yaml`) or when it is run by hand. It
downloads the `usbbridge` binaries from the usb-bridge GitHub release, checks
them against that release's `SHA256SUMS.txt`, and pushes the version tag and
`latest`. Both repositories are public, so no access token is needed.

## Limits

* The device stays on the other machine. Stopping or updating the app
  detaches its devices for a few seconds.
* One machine uses a shared device at a time.
* Webcams, audio and fast storage do not suit a network link. Zigbee, Z-Wave,
  serial adapters and similar dongles do.
* The app needs more access than most apps, so Home Assistant shows a lower
  security rating for it (see Security).
* The app is tested on a Home Assistant OS 18.5 VM with virtual USB devices
  (attach, share, reverse connect, reboot). A test with a real Zigbee
  coordinator in Zigbee2MQTT or ZHA through the app is still to do.

## Security

* Machines connect only after pairing with a one-time code, and every
  connection is TLS 1.3 with pinned keys. By default only paired machines may
  connect to port 3241.
* The sidebar page is reachable only through Home Assistant (ingress), which
  logs users in. The app refuses it from anywhere else.
* The app needs `SYS_ADMIN` and no AppArmor profile, because it must write to
  `/sys`. It does not need full access, and Protection mode can stay on.

## Troubleshooting

* The page says it cannot reach the service: the app has stopped. Check the
  app's log.
* Attaching fails and the log says `/sys` is read-only: the app was started
  with an AppArmor profile or without `SYS_ADMIN`. Reinstall it and keep the
  defaults.
* A paired machine cannot connect: port 3241/tcp must be open on Home
  Assistant (it is by default), or use reverse connect from the other machine.

More in the [usb-bridge troubleshooting guide](https://github.com/mjb-is/usb-bridge/blob/main/docs/manual/troubleshooting.md).

## Layout

| Path | What |
|---|---|
| `repository.yaml` | makes this repository addable as an app repository |
| `usb-bridge/config.yaml` | the app: ingress page on 8099, port 3241, kernel modules, permissions, image name |
| `usb-bridge/Dockerfile` | Alpine with `kmod` and `jq`, plus the usbbridge binary for the build's architecture |
| `.github/workflows/build.yml` | builds and pushes the images to ghcr.io |
| `usb-bridge/run.sh` | remounts `/sys` writable, then starts `usbbridge daemon --web` with the options |
| `scripts` | test helpers |

## Licence

GPL-3.0-or-later, like usb-bridge. See [LICENSE](LICENSE).
