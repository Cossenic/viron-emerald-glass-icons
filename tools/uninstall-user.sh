#!/usr/bin/env bash
set -euo pipefail
D="${XDG_DATA_HOME:-$HOME/.local/share}/icons/Viron-Emerald-Glass"
rm -rf -- "$D" "${XDG_CONFIG_HOME:-$HOME/.config}/autostart/viron-icon-sync.desktop"
echo "Removed $D and the auto-sync entry."
