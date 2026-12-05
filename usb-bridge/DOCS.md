# usb-bridge

Use a USB device plugged into another machine, such as a Zigbee or Z-Wave
stick on a Raspberry Pi elsewhere in the house or at another site, as if it
were plugged into Home Assistant. It appears under Settings > System >
Hardware with its usual `/dev/serial/by-id/...` name, so Zigbee2MQTT, ZHA and
Z-Wave JS use it unchanged. Home Assistant can also share its own USB
devices with other machines.

The link is encrypted (TLS 1.3) and paired: machines only talk to machines
they were paired with using a one-time code. Devices come back by themselves
after outages and restarts.

usb-bridge is a working name and may change before 1.0.

## Getting started

1. Install the app. In Settings > Apps > App store choose the three dots,
   then Repositories, add `https://github.com/mjb-is/usb-bridge-ha`, and close
   the dialog. Open usb-bridge in the store, choose Install, then turn on Show
   in sidebar and Start. (To use your own build instead, see Install as a
   local app in the repository README.)
2. Install usb-bridge on the machine with the device and share the device
   there (`sudo usbbridge share 10c4:ea60`). See the
   [usb-bridge manual](https://github.com/mjb-is/usb-bridge/tree/main/docs/manual).
3. On that machine run `sudo usbbridge pair-code`. The code is valid for 10
   minutes.
4. Open USB bridge in the sidebar, choose Pair with a machine, and enter the
   machine's address and the code.
5. Under Peers, choose the machine and Attach the device.
6. Point Zigbee2MQTT or ZHA at the device's `/dev/serial/by-id/...` path.

If the machine with the device cannot accept connections (4G, CGNAT, no
port forward), use reverse connect instead: choose Show pairing code here,
and on the other machine run `sudo usbbridge pair HOME-ADDRESS CODE --reverse`.
Home Assistant must be reachable from there on TCP 3241 (a port forward or a
VPN).

## Options

* Node name: the name other machines see. Used the first time the app
  starts; after that the saved name is kept. The default is `homeassistant`.
* Link timeout: seconds a stalled connection is kept before reconnecting (20
  to 900, default 120). Raise it for mobile links with long outages.
* Debug logging: more detail in the log.

Port 3241/tcp is where other machines connect. Clear it under Network if every
other machine uses reverse connect.

## Security and permissions

* Only paired machines can use this node's devices. By default only paired
  machines can connect to port 3241, and a new machine only while a pairing
  code is shown.
* The sidebar page is only reachable through Home Assistant, which logs users
  in. The app refuses it from anywhere else.
* The app loads the kernel's USB/IP drivers and needs to write to `/sys`,
  which Home Assistant mounts read-only in apps, so it remounts it when it
  starts. That needs SYS_ADMIN and no AppArmor profile, which lowers the
  security rating Home Assistant shows. It does not need full access, and
  Protection mode can stay on.

## Things to know

- Stopping or updating the app detaches its devices until it starts again;
  Zigbee2MQTT or ZHA see the device disappear for a few seconds and
  reconnect. The app starts before Home Assistant when the machine boots.
- Use the device's `/dev/serial/by-id/...` path, not `/dev/ttyUSB0`.
- One machine uses a shared device at a time.
- Webcams, audio and fast storage do not suit a network link. Dongles and
  serial adapters do.
- The usb-bridge command line is not available inside Home Assistant. Use
  the sidebar page.

## Troubleshooting

- The page says the service has stopped or is starting: check the app's log.
- The log says `/sys` is read-only, so devices cannot be attached or shared:
  the app is running with an AppArmor profile or without SYS_ADMIN. Reinstall
  it and keep the default settings.
- Pairing fails with "no active pairing code": the code expired or was used.
  Make a new one.
- An attachment stays "waiting": the page shows the reason. The usb-bridge
  [troubleshooting guide](https://github.com/mjb-is/usb-bridge/blob/main/docs/manual/troubleshooting.md)
  explains the messages.
