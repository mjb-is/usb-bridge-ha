#!/bin/bash
# Copy the app to a Home Assistant OS test machine as a local app, then
# install (or rebuild) and start it, and show its log.
#   scripts/deploy-test.sh HAOS_IP BUILD_HOST
# BUILD_HOST (for example 192.0.2.10) has ~/src/dist/ha/usbbridge-{amd64,arm64},
# built from the usb-bridge repository. Set BUILD_USER if your user name there
# differs from your local one.
# The test machine needs the Terminal & SSH app with key login as root.
set -euo pipefail
ha=${1:?HAOS address}; build=${2:?build host address}; user=${BUILD_USER:-$USER}
cd "$(dirname "$0")/.."
mkdir -p usb-bridge/bin
scp -q "$user@$build:src/dist/ha/usbbridge-amd64" "$user@$build:src/dist/ha/usbbridge-arm64" usb-bridge/bin/
sed -i 's/\r$//' usb-bridge/run.sh
tar -czf /tmp/usb-bridge-app.tgz -C usb-bridge .
scp -q /tmp/usb-bridge-app.tgz "root@$ha:/tmp/"
ssh -o BatchMode=yes "root@$ha" 'bash -s' <<'EOF'
set -e
rm -rf /local_apps/usb_bridge
mkdir -p /local_apps/usb_bridge
tar -xzf /tmp/usb-bridge-app.tgz -C /local_apps/usb_bridge
ha store reload >/dev/null
sleep 3
if ha apps info local_usb_bridge 2>/dev/null | grep -q '^state: \(started\|stopped\|error\)'; then
  ha apps rebuild local_usb_bridge || { ha apps uninstall local_usb_bridge; ha apps install local_usb_bridge; }
else
  ha apps install local_usb_bridge
fi
ha apps start local_usb_bridge || true
sleep 8
ha apps info local_usb_bridge | grep -E '^(state|version|ingress_url|ip_address):'
ha apps logs local_usb_bridge | tail -25
EOF
