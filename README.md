# usb-bridge for Home Assistant

A Home Assistant app that runs [usb-bridge](https://github.com/mjb-is/usb-bridge)
in Home Assistant OS, so Home Assistant can use a USB device plugged into
another machine (a Zigbee or Z-Wave stick on a Raspberry Pi, a serial
adapter at another site) as if it were plugged in locally, over an
encrypted, paired link. A Home Assistant VM then needs no USB passthrough
and can move between hosts.

See [usb-bridge/DOCS.md](usb-bridge/DOCS.md) for how to use it.

## Status

Early (0.1.0). Tested on a Home Assistant OS 18.5 VM: attach, share, reverse
connect, reboot. Not yet published as images, so it installs as a local app:

1. Build the binaries from the usb-bridge repository
   (`GOOS=linux GOARCH=amd64` and `arm64`, `CGO_ENABLED=0`) and put them in
   `usb-bridge/bin/usbbridge-amd64` and `usb-bridge/bin/usbbridge-arm64`.
2. Copy the `usb-bridge` folder to `/local_apps/usb_bridge` on Home Assistant.
3. Settings > Apps > App store > ⋮ > Check for updates, install **usb-bridge**.

`scripts/deploy-test.sh` does this for a test machine with the Terminal &
SSH app; `scripts/ingress.py` and `scripts/supervisor.py` drive the app and
Supervisor from a script, the way the sidebar page does.

## Layout

| Path | What |
|---|---|
| `repository.yaml` | makes this repository addable as an app repository |
| `usb-bridge/config.yaml` | the app: ingress page on 8099, port 3241, kernel modules, permissions |
| `usb-bridge/Dockerfile` | Alpine with `kmod` and `jq`, plus the usbbridge binary for the build's architecture |
| `usb-bridge/run.sh` | remounts `/sys` writable, then starts `usbbridge daemon --web` with the options |

## Licence

GPL-3.0-or-later, like usb-bridge.
