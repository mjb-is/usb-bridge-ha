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

## Getting started

1. Install usb-bridge on the machine with the device and share the device
   there (`sudo usbbridge share 10c4:ea60`). See the usb-bridge manual.
2. On that machine run `sudo usbbridge pair-code`.
3. Open **USB bridge** in the sidebar, choose **Pair with a machine**, enter
   the machine's address and the code.
4. Under **Peers**, choose the machine and **Attach** the device.
5. Point Zigbee2MQTT or ZHA at the device's `/dev/serial/by-id/...` path.

If the machine with the device cannot accept connections (4G, CGNAT, no
port forward), use reverse connect instead: choose **Show pairing code** here,
and on the other machine run `sudo usbbridge pair HOME-ADDRESS CODE --reverse`.
Home Assistant must be reachable from there on TCP 3241.

## Options

- **Node name**: the name other machines see. Used the first time the app
  starts; after that the saved name is kept.
- **Link timeout**: seconds a stalled connection is kept before reconnecting
  (20 to 900). Raise it for mobile links with long outages.
- **Debug logging**: more detail in the log.

Port 3241/tcp is where other machines connect. Clear it if every other
machine uses reverse connect.

## Permissions

The app loads the kernel's USB/IP drivers and needs to write to `/sys`, which
Home Assistant mounts read-only in apps, so it remounts it when it starts.
That needs SYS_ADMIN and no AppArmor profile, which lowers the security
rating Home Assistant shows. It does not need full access, and Protection
mode can stay on. The sidebar page is only reachable through Home Assistant.

## Things to know

- Stopping or updating the app detaches its devices until it starts again;
  Zigbee2MQTT or ZHA see the device disappear for a few seconds and
  reconnect. The app starts before Home Assistant when the machine boots.
- Use the device's `/dev/serial/by-id/...` path, not `/dev/ttyUSB0`.
