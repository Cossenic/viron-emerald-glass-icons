#!/usr/bin/env bash
# Install Viron Emerald Glass for the current user and theme every installed application.
#   tools/install-user.sh [--apply] [--no-sync] [--no-autosync]
set -euo pipefail
SRC="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="${XDG_DATA_HOME:-$HOME/.local/share}/icons/Viron-Emerald-Glass"
APPLY=0; SYNC=1; AUTOSYNC=1
for a in "$@"; do case "$a" in --apply) APPLY=1;; --no-sync) SYNC=0;; --no-autosync) AUTOSYNC=0;; -h|--help) sed -n '2,3p' "$0"; exit 0;; esac; done

mkdir -p "$(dirname "$DEST")"
if [[ -d "$DEST" ]]; then
  # Keep backups out of the icons directory: anything in there is offered as a separate theme.
  BK="${XDG_DATA_HOME:-$HOME/.local/share}/viron-flash-icon-backups"; mkdir -p "$BK"
  PREV="$BK/Viron-Emerald-Glass.$(date +%Y%m%d-%H%M%S)"
  mv "$DEST" "$PREV"; echo "Previous install moved to $BK"
fi
cp -a "$SRC" "$DEST"
rm -rf "$DEST/.git"
echo "Installed to $DEST"
# Carry over icons that viron-icon-sync generated for your applications.
if [[ -n "${PREV:-}" && -f "$PREV/.viron-generated" ]]; then
  while IFS= read -r f; do
    [[ -n "$f" && -f "$PREV/$f" && ! -e "$DEST/$f" ]] && { mkdir -p "$DEST/$(dirname "$f")"; cp -a "$PREV/$f" "$DEST/$f"; }
  done < "$PREV/.viron-generated"
  cp -a "$PREV/.viron-generated" "$DEST/.viron-generated"
  echo "Kept $(wc -l < "$DEST/.viron-generated") generated application icon(s)."
fi

if [[ $SYNC -eq 1 ]]; then
  echo "Theming installed applications..."
  python3 "$DEST/tools/viron-icon-sync" --theme-dir "$DEST" || echo "(sync skipped: python3 needed)"
fi
if [[ $AUTOSYNC -eq 1 ]]; then
  AS="${XDG_CONFIG_HOME:-$HOME/.config}/autostart"; mkdir -p "$AS"
  cat > "$AS/viron-icon-sync.desktop" <<DESK
[Desktop Entry]
Type=Application
Name=Viron icon sync
Comment=Give newly installed applications a Viron Emerald Glass icon
Exec=python3 $DEST/tools/viron-icon-sync --theme-dir $DEST
Icon=preferences-desktop-icons
NoDisplay=true
X-KDE-autostart-phase=2
DESK
  echo "Auto-sync enabled at login ($AS/viron-icon-sync.desktop)"
fi
command -v gtk-update-icon-cache >/dev/null && gtk-update-icon-cache -f -t "$DEST" >/dev/null 2>&1 || true
touch "$DEST"
dbus-send --session --type=signal /KGlobalSettings org.kde.KGlobalSettings.notifyChange int32:4 int32:0 >/dev/null 2>&1 || true
if [[ $APPLY -eq 1 ]]; then
  if command -v plasma-apply-icontheme >/dev/null; then plasma-apply-icontheme Viron-Emerald-Glass
  else echo "plasma-apply-icontheme not found; select the theme in System Settings."; fi
else
  echo "Select it in System Settings -> Appearance -> Icons (or re-run with --apply)."
fi
