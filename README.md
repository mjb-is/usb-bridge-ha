# usb-bridge for Home Assistant

A Home Assistant app that runs [usb-bridge](https://github.com/mjb-is/usb-bridge)
in Home Assistant OS. Add this repository in the app store to install it (see
Install below).

## What it is

With this app, Home Assistant can use a USB device that is plugged into
another machine, such as a Zigbee or Z-Wave stick on a Raspberry Pi, or a
serial adapter at another site, as if it were plugged into Home Assistant.
The link is encrypted and paired. A Home Assistant VM then needs no USB
passthrough and can move between hosts.

Home Assistant can also share its own USB devices with other machines.

usb-bridge is a working name and may change before 1.0.

## Who it is for

Home Assistant OS users (a VM, a mini PC, a Raspberry Pi, Green or Yellow)
who want a radio stick or serial adapter somewhere other than the Home
Assistant machine. The app runs on 64 bit Intel/AMD and 64 bit ARM.

## Quick start

1. Install usb-bridge on the machine with the device and share the device
   there (see the [usb-bridge manual](https://github.com/mjb-is/usb-bridge/tree/main/docs/manual)).
2. Install this app (see Install below) and turn on Show in sidebar.
3. On the machine with the device run `sudo usbbridge pair-code`.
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

1. In Home Assistant open Settings > Apps > App store.
2. Choose the three dots at the top right, then Repositories.
3. Add `https://github.com/mjb-is/usb-bridge-ha` and choose Add, then Close.
4. Find usb-bridge in the store (reload the page if it is not there yet),
   choose Install, then turn on Show in sidebar and Start.

### Install as a local app instead

Use this to test your own build of usb-bridge, or if the images cannot be
downloaded:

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
`latest`. A repository secret `USB_BRIDGE_TOKEN` is only needed while the
usb-bridge repository is private.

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
