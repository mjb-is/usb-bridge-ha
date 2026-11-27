#!/bin/sh
# Start the usb-bridge node with the app's options. State (node key, pairings,
# shares, attachments) lives in /data/usbbridge, which Home Assistant keeps
# across restarts, updates and backups.
set -e
opts=/data/options.json

# Home Assistant mounts /sys read-only in apps. Attaching (vhci_hcd attach)
# and sharing (usbip-host bind) write to it, so remount it writable. This
# needs SYS_ADMIN and no AppArmor profile, both set in config.yaml. Busybox
# mount only accepts the remount with the type and source given.
if ! grep -q ' /sys sysfs rw' /proc/mounts; then
  if err=$(mount -o remount,rw -t sysfs sysfs /sys 2>&1); then
    echo "made /sys writable for attaching and sharing devices"
  else
    echo "WARNING: /sys is read-only ($err): devices cannot be attached or shared"
  fi
fi

name=$(jq -r '.name // "homeassistant"' "$opts")
timeout=$(jq -r '.link_timeout // 120' "$opts")
debug=$(jq -r '.debug // false' "$opts")
set -- --dir /data/usbbridge daemon --name "$name" --listen ":3241" --link-timeout "$timeout" \
  --web ":8099" --web-allow 172.30.32.2
if [ "$debug" = true ]; then
  set -- "$@" --debug
fi
echo "usb-bridge $(/usr/bin/usbbridge version | cut -d' ' -f2) starting as $name"
exec /usr/bin/usbbridge "$@"
