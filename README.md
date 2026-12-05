# usb-bridge for Home Assistant

A Home Assistant app that runs [usb-bridge](https://github.com/mjb-is/usb-bridge)
in Home Assistant OS.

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

The app is not yet published as ready-made images, so it installs as a local
app:

1. Build the binaries from the usb-bridge repository (`GOOS=linux`,
   `GOARCH=amd64` and `arm64`, `CGO_ENABLED=0`) and put them in
   `usb-bridge/bin/usbbridge-amd64` and `usb-bridge/bin/usbbridge-arm64`.
2. Copy the `usb-bridge` folder to `/local_apps/usb_bridge` on Home Assistant
   (with the Samba or Terminal & SSH app).
3. Settings > Apps > App store > ⋮ > Check for updates, then install
   usb-bridge.

`scripts/deploy-test.sh HAOS_IP BUILD_HOST` does these steps for a test
machine with the Terminal & SSH app. `scripts/ingress.py` and
`scripts/supervisor.py` drive the app and the Supervisor from a script, the
way the sidebar page does. They are for testing.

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
| `usb-bridge/config.yaml` | the app: ingress page on 8099, port 3241, kernel modules, permissions |
| `usb-bridge/Dockerfile` | Alpine with `kmod` and `jq`, plus the usbbridge binary for the build's architecture |
| `usb-bridge/run.sh` | remounts `/sys` writable, then starts `usbbridge daemon --web` with the options |
| `scripts` | test helpers |

## Licence

GPL-3.0-or-later, like usb-bridge. See [LICENSE](LICENSE).
