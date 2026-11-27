#!/bin/bash
# Uninstall the local app (its data too) and install it again, as a new user
# would get it, then start it and show the start of its log.
#   scripts/fresh-install.sh HAOS_IP
set -euo pipefail
ha=${1:?HAOS address}
ssh -o BatchMode=yes "root@$ha" 'bash -s' <<'EOF'
ha apps uninstall local_usb_bridge >/dev/null 2>&1 || true
ha store reload >/dev/null
sleep 3
ha apps install local_usb_bridge
ha apps info local_usb_bridge --raw-json | jq -c '.data | {version, protected, full_access, apparmor, privileged, kernel_modules, boot, startup}'
ha apps start local_usb_bridge
sleep 8
ha apps logs local_usb_bridge | grep -v '^\(mounts:\|status:\|sysfs\|cgroup\|tmpfs\)' | tail -12
EOF
