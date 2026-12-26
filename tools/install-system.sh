#!/usr/bin/env bash
# System-wide install (run as root): /usr/share/icons/Viron-Emerald-Glass
set -euo pipefail
[[ $EUID -eq 0 ]] || { echo "Run as root."; exit 1; }
SRC="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="${DEST:-/usr/share/icons/Viron-Emerald-Glass}"
rm -rf "$DEST"; mkdir -p "$(dirname "$DEST")"; cp -a "$SRC" "$DEST"; rm -rf "$DEST/.git"
python3 "$DEST/tools/viron-icon-sync" --system --theme-dir "$DEST" || true
command -v gtk-update-icon-cache >/dev/null && gtk-update-icon-cache -f -t "$DEST" || true
echo "Installed to $DEST. Users can run tools/viron-icon-sync to theme apps they install later."
