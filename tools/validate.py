#!/usr/bin/env python3
"""Validate an installed or unpacked Viron Emerald Glass theme directory.

Checks structure, link integrity, Qt/KDE SVG safety, complete coverage of the Breeze icon
vocabulary, and a list of names Dolphin, Plasma and System Settings are known to request.
Exit status is non-zero if anything fails.
"""
import json, os, re, sys, xml.etree.ElementTree as ET

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
FORGE = os.path.join(ROOT, "tools", "forge")
fails, warns = [], []

def check(cond, msg, warn=False):
    if not cond:
        (warns if warn else fails).append(msg)

# --- structure -----------------------------------------------------------------------------
idx = os.path.join(ROOT, "index.theme")
check(os.path.isfile(idx), "index.theme missing")
dirs = []
if os.path.isfile(idx):
    txt = open(idx).read()
    m = re.search(r"^Directories=(.*)$", txt, re.M)
    dirs = m.group(1).split(",") if m else []
    check(bool(dirs), "index.theme lists no directories")
    for d in dirs:
        check(os.path.isdir(os.path.join(ROOT, d)), f"listed directory does not exist: {d}")
        check(f"[{d}]" in txt, f"no section for directory {d}")

# --- links and files -------------------------------------------------------------------------
dangling, svg_count, png_count = [], 0, 0
unsafe = []
for dp, dn, fn in os.walk(ROOT):
    if "/tools" in dp.replace(ROOT, ""):
        continue
    for f in fn:
        p = os.path.join(dp, f)
        if os.path.islink(p) and not os.path.exists(p):
            dangling.append(os.path.relpath(p, ROOT))
        if f.endswith(".svg") and not os.path.islink(p):
            svg_count += 1
            s = open(p, encoding="utf-8").read()
            if re.search(r"<(filter|mask|foreignObject|script)\b|clip-path=|href=\"(?!#)", s):
                unsafe.append(os.path.relpath(p, ROOT))
            try:
                ET.fromstring(s)
            except ET.ParseError as e:
                fails.append(f"invalid XML: {os.path.relpath(p, ROOT)}: {e}")
        if f.endswith(".png") and not os.path.islink(p):
            png_count += 1
check(not dangling, f"{len(dangling)} dangling symlinks, e.g. {dangling[:3]}")
check(not unsafe, f"{len(unsafe)} SVGs use features Qt's SVG renderer handles unreliably (filter/mask/clip-path): {unsafe[:3]}")

# --- coverage of the Breeze vocabulary ---------------------------------------------------------------
CTX_DIR = {"apps": "apps", "preferences": "apps", "categories": "categories", "places": "places", "mimetypes": "mimetypes",
           "devices": "devices", "emblems": "emblems", "status": "status", "actions": "actions", "applets": "applets",
           "emotes": "emotes", "animations": "animations"}
have = {}
for d in os.listdir(os.path.join(ROOT, "scalable")) if os.path.isdir(os.path.join(ROOT, "scalable")) else []:
    have[d] = {os.path.splitext(f)[0] for f in os.listdir(os.path.join(ROOT, "scalable", d)) if f.endswith(".svg")}
allnames = set().union(*have.values()) if have else set()
bn = os.path.join(FORGE, "breeze_names.json")
missing = []
total = 0
if os.path.isfile(bn):
    for ctx, d in json.load(open(bn)).items():
        for name in d:
            total += 1
            if name not in have.get(CTX_DIR[ctx], set()):
                missing.append(f"{CTX_DIR[ctx]}/{name}")
    check(not missing, f"{len(missing)} of {total} Breeze names are not themed, e.g. {missing[:5]}")
else:
    warns.append("tools/forge/breeze_names.json not found; skipped Breeze coverage check")

# --- names real applications are known to request ---------------------------------------------------
MUST = """
folder folder-open inode-directory go-up go-previous go-next go-home view-refresh view-list-details view-list-icons view-list-text
view-split-left-right view-preview view-sort view-hidden document-new folder-new edit-copy edit-cut edit-paste edit-delete edit-rename
edit-select-all edit-undo edit-redo edit-find document-properties utilities-terminal system-search bookmark-new bookmarks user-trash
user-trash-full user-home user-desktop folder-documents folder-download folder-music folder-pictures folder-videos folder-remote
network-workgroup drive-harddisk drive-removable-media drive-optical media-eject document-open-recent zoom-in zoom-out configure
configure-shortcuts help-contents help-about application-exit window-close preferences-system org.kde.dolphin system-file-manager
dialog-ok dialog-cancel dialog-information dialog-warning dialog-error dialog-question list-add list-remove text-plain text-x-generic
application-pdf image-x-generic audio-x-generic video-x-generic application-x-compressed-tar application-x-zip application-octet-stream
unknown audio-volume-high audio-volume-muted network-wireless network-wired battery-100 battery-040 bluetooth network-bluetooth
system-shutdown system-reboot system-suspend system-lock-screen system-log-out start-here-kde start-here view-fullscreen window-new
edit-clear media-playback-start media-playback-pause media-skip-forward media-skip-backward media-record
org.kde.konsole org.kde.kate org.kde.okular org.kde.gwenview org.kde.ark org.kde.spectacle org.kde.discover org.kde.kcalc
org.kde.elisa org.kde.krunner org.kde.systemsettings org.kde.plasma-systemmonitor org.kde.kwrite org.kde.kdenlive org.kde.krita
firefox org.mozilla.firefox chromium google-chrome vlc gimp inkscape libreoffice-writer thunderbird steam code
preferences-desktop-theme preferences-desktop-icons preferences-desktop-display preferences-desktop-wallpaper preferences-desktop-font
preferences-system-network preferences-system-power-management preferences-desktop-keyboard preferences-desktop-notification
preferences-desktop-locale preferences-desktop-accessibility preferences-system-bluetooth preferences-system-time
""".split()
nope = [n for n in MUST if n not in allnames]
check(not nope, f"{len(nope)} commonly requested names are missing: {nope[:8]}")

print(f"theme: {ROOT}")
print(f"  directories listed: {len(dirs)}   svg masters: {svg_count}   png files: {png_count}   distinct names: {len(allnames)}")
print(f"  Breeze vocabulary covered: {total - len(missing)}/{total}")
for w in warns: print("WARN ", w)
for f in fails: print("FAIL ", f)
print("RESULT:", "PASS" if not fails else f"FAIL ({len(fails)} problem(s))")
sys.exit(1 if fails else 0)
