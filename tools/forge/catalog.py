"""Resolve any (context, icon-name) to a visual spec."""
import re, hashlib, json, os
from dataclasses import dataclass
from . import glyph, apps as appsmod, actions as actmod
from .color import PALETTES

@dataclass
class Spec:
    kind: str                  # tile | orb | sym
    glyph: str
    palette: str = "emerald"
    fill: bool = False
    inner: str = ""            # badge glyph drawn on a folder / file body
    tone: str = ""             # sym only: pos | neg | neu | hi
    how: str = ""              # which rule produced it (for the coverage report)

# ---------------------------------------------------------------- tables
WHEEL = ["emerald", "green", "lime", "gold", "amber", "orange", "crimson", "rose", "magenta", "violet", "indigo",
         "azure", "sky", "turquoise", "teal"]

def _parse_apps():
    table = {}
    taken = set()
    for line in appsmod.APPS_TABLE.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|")]
        names, g, pal = parts[0].split(), parts[1], parts[2]
        flags = parts[3].split() if len(parts) > 3 else []
        fill = "fill" in flags
        # Different applications must not share an identical face: if another row already
        # uses this glyph in this colour, step around the colour wheel to the nearest free hue.
        if pal in WHEEL:
            i = WHEEL.index(pal)
            for step in (0, 1, -1, 2, -2, 3, -3, 4, -4):
                cand = WHEEL[(i + step) % len(WHEEL)]
                if (g, cand) not in taken:
                    pal = cand
                    break
        taken.add((g, pal))
        for n in names:
            table.setdefault(n.lower(), (g, pal, fill))
    return table

def _parse_actions():
    table = {}
    for line in actmod.ACTIONS_TABLE.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p = line.split()
        table.setdefault(p[0], p[1])
    return table

APPS = _parse_apps()
ACTIONS = _parse_actions()
from . import std_names as _std
ACTIONS.update({k: v for k, v in _std.ACTIONS_EXTRA.items() if k not in ACTIONS})
for _k, _v in _std.APPS_EXTRA.items():
    APPS.setdefault(_k, _v)
# Family prefixes (single words work as prefixes in table_lookup).
for _k, _v in {
    "fcitx": "languages", "ime": "languages", "ibus": "languages", "input-method": "languages", "kimpanel": "languages",
    "face": "face-slightly-smiling", "food": "utensils", "drink": "cup-soda", "emoji": "face-slightly-smiling",
    "osd": "monitor", "osd-rotate": "rotate-cw", "osd-shutd": "monitor-off", "osd-duplicate": "copy",
    "rotation-locked": "rotate-ccw-key", "rotation-allowed": "rotate-cw", "redshift": "sun-moon", "redshift-status": "sun-moon",
    "dropboxstatus": "box", "dropbox": "box", "nextcloud": "cloud", "telegram": "send", "konv": "message-square",
    "preferences-system-windows-effect": "sparkles", "preferences-system-windows": "app-window", "kwin": "app-window",
    "temperature": "thermometer", "touchpad": "touchpad", "mic": "mic", "waveform": "audio-waveform", "hands-free": "headset",
    "user-ada-lovelace": "user-round", "user-mahatma-gandhi": "user-round", "user-man": "user-round", "user-mowgli": "user-round",
    "user-woman": "user-round", "user-boy": "user-round", "user-girl": "user-round", "user-idle": "user-round-clock",
    "applets-template": "layout-template", "portable": "usb", "empty": "circle", "hifi": "speaker", "car": "car",
    "apport": "bug", "akonadi": "database", "akonadiconsole": "database", "cantata": "music", "hotspot": "wifi", "korgac": "calendar-clock",
    "kup": "database-backup", "quassel": "messages-square", "kde": "orbit", "krfb": "monitor-up",
}.items():
    ACTIONS.setdefault(_k, _v)

# ---------------------------------------------------------------- helpers
SUFFIX = re.compile(r"(-symbolic)?(-(rtl|ltr))?$")
def base(name):
    return SUFFIX.sub("", name)

def table_lookup(table, name):
    n = base(name)
    for cand in (name, n):
        if cand in table:
            return table[cand], cand
    parts = n.split("-")
    while len(parts) > 1:
        parts.pop()
        k = "-".join(parts)
        if k in table:
            return table[k], k
    return None, None

NOISE = {"symbolic", "kde", "org", "plasma", "status", "applet", "icon", "indicator", "kt", "kde", "gtk",
         "ime", "x", "generic", "stock", "new", "default", "the", "and", "of", "to", "in", "on", "a",
         "applications", "application", "preferences", "preference", "system", "desktop", "kcm", "tray",
         "app", "apps", "mode", "state", "available", "full", "dark", "light", "black", "white", "small", "big"}
DENY = ('space', 'mars', 'venus', 'mouth', 'door', 'train', 'hands', 'scan-face', 'layout-panel', 'calendar-day', 'line-dot', 'step-', 'panel-top-bottom', 'mouse-pointer-ban', 'rotate-3d', 'cross', 'rotate-ccw-key', 'waves-', 'cake-slice')
_PARTS = {}
_TAGIDX = {}
def _index():
    if _PARTS:
        return
    for nm in glyph.names():
        _PARTS[nm] = nm.split("-")
    for nm in glyph.names():
        for t in glyph.tags(nm):
            for w in re.split(r"[\s-]+", t.lower()):
                _TAGIDX.setdefault(w, set()).add(nm)

def tokens(name):
    return [t for t in re.split(r"[-_.+ ]+", base(name).lower()) if t and not t.isdigit()]

def token_search(name, extra_noise=(), with_score=False):
    _index()
    toks = [t for t in tokens(name) if t not in NOISE and t not in extra_noise and len(t) > 1]
    if not toks:
        return (None, 0.0) if with_score else None
    best, best_s = None, 0.0
    cand = set()
    for t in toks:
        cand |= {n for n, ps in _PARTS.items() if t in ps}
        cand |= _TAGIDX.get(t, set())
    for n in cand:
        if n.startswith(DENY):
            continue
        ps = _PARTS[n]
        s = 0.0
        for i, t in enumerate(toks):
            w = 1.0 + 0.25 * i           # later tokens are usually the noun
            if t == n:
                s += 4 * w
            elif t in ps:
                s += 2.4 * w
            elif t in _TAGIDX and n in _TAGIDX[t]:
                s += 1.0 * w
        s -= 0.35 * max(0, len(ps) - len(toks))
        if s > best_s:
            best, best_s = n, s
    if with_score:
        return (best, best_s) if best_s >= 2.0 else (None, 0.0)
    return best if best_s >= 2.0 else None

# ---------------------------------------------------------------- palettes by meaning
KEYWORDS = [
    (r"audio|music|sound|song|media-optical-audio|mic|voice|radio|podcast|speaker|headphone|volume|midi|amarok|juk|elisa", "rose"),
    (r"video|film|movie|clapper|tv|camera-video|webcam|stream|dvd|blu-ray|record", "crimson"),
    (r"image|photo|picture|gallery|camera|paint|draw|graphics|krita|gimp|scan", "amber"),
    (r"calc|sheet|spreadsheet|chart|plot|finance|money|account|bank|wallet|budget|stock", "green"),
    (r"present|slide|stage|impress", "orange"),
    (r"mail|message|chat|im-|irc|sms|messenger|contact|address|conversation|telegram|signal", "magenta"),
    (r"web|browser|internet|globe|network|cloud|wifi|wireless|online|server|vpn|dns|ftp|ssh|remote|share|download", "sky"),
    (r"secur|privacy|lock|key|encrypt|firewall|wallet|password|fingerprint|certificate|sign|vault", "teal"),
    (r"code|develop|terminal|console|script|debug|git|svn|vcs|build|compile|cmake|api|sdk|program|ide", "violet"),
    (r"game|puzzle|chess|card|dice|play|arcade|steam", "indigo"),
    (r"archive|package|install|software|update|zip|tar|compress|deb|rpm|flatpak|snap|appimage|discover", "orange"),
    (r"calendar|clock|time|alarm|timer|schedule|appointment|task|todo|history|date", "indigo"),
    (r"edu|learn|school|science|math|chem|physics|astro|lang|dictionary|translate|book|read|library|study|atom", "lime"),
    (r"map|geo|gps|location|navigation|compass|travel|route|weather", "green"),
    (r"power|battery|energy|charge|plug|ups|performance|monitor|system-monitor|cpu|memory|gauge", "lime"),
    (r"file|folder|document|dolphin|manager|browse", "emerald"),
    (r"setting|config|prefer|tool|system|admin|control|hardware|device|drive|disk|usb|input|mouse|keyboard|display|printer", "graphite"),
    (r"access|a11y|magnif|screen-reader|cursor", "azure"),
    (r"theme|color|colour|font|icon|wallpaper|appearance|style|look|effect|animation", "magenta"),
    (r"notif|bell|alert|warn", "amber"),
]
HASHED = ["emerald", "turquoise", "azure", "indigo", "violet", "magenta", "rose", "orange", "amber", "lime", "teal", "sky", "crimson", "green"]

def pick_palette(name, glyph_name=""):
    s = (name + " " + glyph_name).lower()
    for rx, pal in KEYWORDS:
        if re.search(rx, s):
            return pal
    h = int(hashlib.md5(base(name).encode()).hexdigest(), 16)
    return HASHED[h % len(HASHED)]

# ---------------------------------------------------------------- tones for symbolic
NEG_WORDS = {"error", "critical", "danger", "fail", "failed", "failure", "blocked", "crash", "conflict", "conflicting",
             "unavailable", "negative", "dead", "denied", "invalid", "broken"}
NEU_WORDS = {"warning", "caution", "alert", "low", "attention", "important", "outdated", "urgent", "weak", "overamplified"}
POS_WORDS = {"success", "ok", "checked", "connected", "online", "done", "complete", "completed", "positive", "good",
             "charged", "secure", "verified", "ready", "installed", "synchronized"}

def tone_for(name, glyph_name=""):
    words = set(re.split(r"[-_. ]+", base(name).lower()))
    if words & NEG_WORDS: return "neg"
    if words & NEU_WORDS: return "neu"
    if words & POS_WORDS: return "pos"
    return ""

# ---------------------------------------------------------------- parametric families
def parametric(name):
    n = base(name)
    m = re.match(r"battery-(\d{3})(-charging)?(-profile-(powersave|performance|balanced))?$", n)
    if m:
        lvl = int(m.group(1)); ch = bool(m.group(2))
        g = "battery-charging" if ch else ("battery-full" if lvl > 80 else "battery-medium" if lvl > 40 else "battery-low" if lvl > 10 else "battery-exclamation-point")
        return g, ("neg" if lvl <= 10 and not ch else "pos" if ch else "")
    m = re.match(r"network-wireless-(connected-)?(\d{2,3})(-locked)?$", n)
    if m:
        lvl = int(m.group(2))
        g = "wifi-lock" if m.group(3) else ("wifi-zero" if lvl < 15 else "wifi-low" if lvl < 45 else "wifi-high" if lvl < 80 else "wifi")
        return g, ""
    m = re.match(r"network-mobile-(\d{1,3})(-[a-z0-9]+)?(-locked)?$", n)
    if m:
        lvl = int(m.group(1))
        g = "signal-zero" if lvl < 10 else "signal-low" if lvl < 40 else "signal-medium" if lvl < 75 else "signal-high"
        return g, ""
    m = re.match(r"audio-volume-(high|medium|low|muted|off)", n)
    if m:
        return {"high": "volume-2", "medium": "volume-1", "low": "volume", "muted": "volume-x", "off": "volume-off"}[m.group(1)], ("neu" if "danger" in n else "")
    m = re.match(r"(?:microphone-sensitivity|audio-input-microphone)-(high|medium|low|muted)", n)
    if m:
        return ("mic-off" if m.group(1) == "muted" else "mic"), ""
    m = re.match(r"(display-brightness|keyboard-brightness|video-display-brightness)-(high|medium|low|off)", n)
    if m:
        return {"high": "sun", "medium": "sun-medium", "low": "sun-dim", "off": "moon"}[m.group(2)], ""
    m = re.match(r"(?:osd-)?(rotate|flip)-(cw|ccw|flip|horizontal|vertical)?", n)
    return None

# ---------------------------------------------------------------- mime types
MIME_RULES = [
    (r"^inode-directory$|^folder$", "folder", "emerald", True),
    (r"pdf|postscript|dvi|djvu|xps|oxps|x-pdf", "file-text", "crimson", True),
    (r"image-(svg|x-eps|x-xcf|x-krita|vnd\.adobe|x-psd|x-kra|x-ora|x-inkscape)|krita|xcf|psd|inkscape|vector|drawing", "file-image", "magenta", True),
    (r"^image|^x-office-drawing", "file-image", "amber", True),
    (r"^audio|midi|x-mp3|ogg(?!-video)|flac|playlist|mpegurl|x-scpls", "file-music", "rose", True),
    (r"^video|x-matroska|x-flv|x-mpeg|vnd\.rn-realmedia|x-ms-wmv|x-avi|x-ogm|x-theora", "file-video-camera", "crimson", True),
    (r"subrip|subtitle|x-sub|vtt|x-ssa|x-ass|x-srt", "captions", "sky", False),
    (r"spreadsheet|ms-excel|x-gnumeric|csv|tab-separated|openxmlformats-officedocument\.spreadsheet|x-kspread|ods|xls|sheets", "file-spreadsheet", "green", True),
    (r"presentation|powerpoint|odp|ppt|x-kpresenter|slides|stage", "presentation", "orange", True),
    (r"x-database|sqlite|sql|x-dbf|mdb|vnd\.oasis\.opendocument\.database|x-kexi|x-akonadi", "database", "azure", True),
    (r"msword|wordprocessing|opendocument\.text|rtf|x-abiword|x-kword|x-lyx|x-tex|x-latex|x-dvi|docx|odt|writer", "file-text", "azure", True),
    (r"markdown|x-rst|x-asciidoc", "file-text", "emerald", True),
    (r"html|xhtml|x-php|x-asp", "file-code", "sky", True),
    (r"json|xml|yaml|toml|ini|x-desktop|x-config|x-properties|x-bibtex|x-ruby-gem|ld-json|x-wine|x-cmake|x-makefile|x-meson|x-gettext|x-po|x-ts", "file-braces", "violet", True),
    (r"x-(c|cpp|csrc|chdr|c\+\+|objc|java|python|perl|ruby|php|rust|go|haskell|lua|scheme|tcl|csharp|vala|dart|swift|kotlin|scala|clojure|lisp|erlang|pascal|fortran|cobol|asm|ada|qml|js|javascript|typescript|diff|patch|sql|makefile|shellscript|sh|csh|zsh|fish|bat|powershell|cmake|cuda|glsl|hlsl|nim|zig|julia|r|matlab|octave)|^text-x-|text-(css|javascript|vnd)|application-(javascript|x-sh|x-shellscript|x-perl|x-php|x-python|x-ruby|x-java|ecmascript|typescript|wasm)", "file-code", "violet", True),
    (r"zip|tar|gzip|bzip|xz|7z|rar|cab|x-lha|x-lzh|arj|x-compress|x-archive|x-cpio|zstd|lzma|x-ace|x-stuffit|x-zoo|compressed|lrzip|lzop|x-rpm|x-deb|debian|x-bzip|jar|war|ear|cpio|ar$|cbz|cbr|x-iso|archive", "file-archive", "orange", True),
    (r"rpm|deb|flatpak|snap|appimage|android-package|apk|vnd\.android|ipa|msi|x-package|vnd\.debian|x-redhat|x-pacman|x-xbps|x-installer", "package", "orange", True),
    (r"cd-image|iso|raw-disk|disk-image|x-cue|x-nrg|x-bin|x-img|x-vhd|vmdk|vdi|qcow|ova|ovf|x-virtualbox|x-qemu|x-vmdk|wim|x-raw-disk|x-ms-dos-executable-disk|floppy", "disc-3", "graphite", True),
    (r"font|x-ttf|opentype|truetype|woff|x-pfb|x-afm|x-pcf|x-type1|x-bdf|vnd\.ms-fontobject|x-fontforge|x-sfd|x-glyphs|x-ufo", "file-type", "indigo", True),
    (r"executable|x-msdos|x-ms-dos|x-sharedlib|x-pie|x-object|x-elf|x-mach|x-ms-installer|x-appimage|x-bat|dosexec|vnd\.microsoft\.portable", "file-terminal", "violet", True),
    (r"pkcs|x509|x-pem|x-cert|pgp|gpg|x-pgp|keys|certificate|x-ssh|x-pkcs12|signature|x-gnupg|x-x509|x-keepass|keepass|openssh", "file-key", "teal", True),
    (r"calendar|ics|x-vcalendar|ical", "calendar-days", "indigo", True),
    (r"vcard|contact|x-vcard|address-book|x-ldif|ldif", "contact", "magenta", True),
    (r"message|rfc822|mbox|x-eml|mail|outlook|x-ms-msg|ms-tnef|x-msg|x-news", "mail", "magenta", True),
    (r"torrent|x-bittorrent|magnet|x-metalink|metalink", "arrow-down-up", "green", True),
    (r"epub|mobi|ebook|x-fictionbook|fb2|kindle|x-cbz|x-cbr|x-cb7|x-cbt|comic|x-azw|x-ibooks", "book-open", "lime", True),
    (r"3d|x-blender|stl|x-3ds|x-collada|vnd\.collada|x-obj|x-fbx|gltf|x-wavefront|x-freecad|x-openscad|x-step|x-iges|x-dwg|dwg|dxf|x-cad|x-sketchup|model", "cuboid", "azure", True),
    (r"x-theme|x-icon-theme|x-plasma|x-kde-theme|x-gtk-theme|x-colorscheme|x-wallpaper|x-kwin", "palette", "magenta", True),
    (r"x-kde|x-kdenlive|x-kwallet|x-kconfig|x-kdevelop|x-krita-|kcfg|x-kate|x-konsole|x-qt|vnd\.kde|x-ktheme", "file-cog", "emerald", True),
    (r"x-trash|x-backup|x-tmp|x-temp|x-swap|x-lock|x-core|x-log", "file-clock", "graphite", False),
    (r"x-certificate|x-license|license|x-copying|text-x-copying|x-authors|x-readme|text-x-readme|text-x-changelog|x-install|x-todo|x-maintainers|x-credits", "file-text", "emerald", True),
    (r"x-office-document|^text-|x-text|plain|x-generic|rtf|document", "file-text", "azure", True),
    (r"octet-stream|x-binary|x-hex|x-raw|application-x-data|x-dat|bin", "binary", "graphite", True),
    (r"unknown|x-missing", "file-question-mark", "graphite", True),
]

CODE_COLORS = [
    (r"python", "azure"), (r"javascript|ecmascript|x-js|node|typescript", "gold"), (r"x-c$|x-csrc|x-chdr|objc", "sky"),
    (r"c\+\+|cpp|x-c\+|cxx", "indigo"), (r"java|kotlin|scala|clojure|groovy", "orange"), (r"rust", "amber"),
    (r"x-go|golang", "turquoise"), (r"php", "violet"), (r"ruby|rake|gem", "crimson"), (r"shell|x-sh|bash|zsh|fish|csh|bat|powershell", "graphite"),
    (r"html|xhtml", "orange"), (r"css|scss|sass|less", "sky"), (r"sql", "azure"), (r"perl|lua|tcl|r$|julia|matlab|octave", "teal"),
    (r"haskell|erlang|elixir|lisp|scheme|ocaml|fsharp|nim|zig", "magenta"), (r"swift|dart|csharp|vala|qml", "rose"),
    (r"diff|patch|cmake|makefile|meson|ninja", "green"), (r"markdown|rst|asciidoc", "emerald"), (r"json|yaml|toml|xml|ini", "lime"),
]

def mime_spec(name):
    n = base(name).lower()
    if re.search(r"^text-x-|^application-(x-)?(javascript|python|perl|php|ruby|sh|shellscript|x-java|ecmascript|typescript)|text-(css|javascript|html)|json|yaml|toml|xml", n):
        for rx, pal in CODE_COLORS:
            if re.search(rx, n):
                g = "file-braces" if re.search(r"json|yaml|toml|xml|ini", n) else "file-code"
                return Spec("tile", g, pal, True, how="mime")
    for rx, g, pal, fill in MIME_RULES:
        if re.search(rx, n):
            return Spec("tile", g, pal, fill, how="mime")
    return Spec("tile", "file", pick_palette(n), True, how="mime-fallback")

# ---------------------------------------------------------------- places
FOLDER_COLORS = {"red": "crimson", "blue": "azure", "green": "green", "yellow": "gold", "orange": "orange", "violet": "violet",
                 "magenta": "magenta", "cyan": "turquoise", "brown": "amber", "grey": "graphite", "gray": "graphite", "black": "graphite",
                 "white": "pearl"}
FOLDER_TOPICS = {  # keyword -> (inner glyph, palette)
    "documents": ("file-text", "azure"), "text": ("file-text", "azure"), "notes": ("sticky-note", "amber"),
    "download": ("download", "azure"), "downloads": ("download", "azure"),
    "music": ("eighth-notes", "rose"), "sound": ("audio-lines", "rose"), "podcast": ("podcast", "rose"),
    "pictures": ("image", "amber"), "photos": ("image", "amber"), "images": ("image", "amber"), "drawing": ("pencil-ruler", "amber"),
    "paint": ("paintbrush", "magenta"), "design": ("pen-tool", "magenta"),
    "videos": ("clapperboard", "crimson"), "video": ("clapperboard", "crimson"),
    "desktop": ("monitor", "indigo"), "home": ("house", "emerald"), "user": ("user", "emerald"),
    "public": ("share-2", "turquoise"), "publicshare": ("share-2", "turquoise"), "templates": ("layout-template", "graphite"),
    "trash": ("trash", "graphite"), "temp": ("clock", "graphite"), "log": ("scroll-text", "graphite"),
    "cloud": ("cloud", "sky"), "gdrive": ("cloud", "sky"), "network": ("network", "sky"), "mail": ("mail", "magenta"),
    "git": ("git-branch", "orange"), "build": ("hammer", "graphite"), "docker": ("container", "azure"),
    "games": ("gamepad-2", "indigo"), "table": ("table", "green"), "calculate": ("calculator", "green"), "chart": ("chart-column", "green"),
    "presentation": ("presentation", "orange"), "database": ("database", "azure"), "locked": ("lock", "teal"),
    "important": ("star", "amber"), "favorites": ("star", "amber"), "activities": ("activity", "turquoise"),
    "android": ("smartphone", "green"), "java": ("coffee", "orange"), "windows": ("layout-grid", "azure"), "mac": ("apple", "graphite"),
    "tar": ("archive", "orange"), "deb": ("package", "orange"), "rpm": ("package", "crimson"), "appimage": ("package", "azure"),
    "flatpak": ("package", "azure"), "snap": ("package", "orange"), "extension": ("puzzle", "violet"), "crash": ("bug", "crimson"),
    "root": ("shield", "crimson"), "sign": ("signature", "teal"), "sync": ("refresh-cw", "azure"), "edit": ("pencil", "azure"),
    "blender": ("box", "orange"), "godot": ("gamepad-2", "azure"), "mime": ("file", "azure"), "script": ("file-terminal", "violet"),
    "scripts": ("file-terminal", "violet"), "recent": ("clock", "indigo"), "bookmarks": ("bookmark", "amber"), "open": ("", "emerald"),
    "workgroup": ("network", "sky"), "server": ("server", "azure"), "remote": ("cloud", "sky"),
}
PLACE_TILES = {  # non-folder place names that are real "places"
    "user-trash": ("trash", "graphite", False), "user-trash-full": ("trash", "graphite", False),
    "user-home": ("house", "emerald", True), "user-desktop": ("monitor", "indigo", False),
    "network-workgroup": ("network", "sky", False), "network-server": ("server", "azure", False),
    "network-server-database": ("database", "azure", False), "go-home": ("house", "emerald", True),
    "globe": ("globe", "azure", False), "view-institution": ("landmark", "amber", False),
}

def place_spec(name):
    n = base(name)
    if n in PLACE_TILES:
        g, pal, fill = PLACE_TILES[n]
        return Spec("tile", g, pal, fill, how="place-tile")
    if n == "folder" or n.startswith("folder"):
        parts = [p for p in n.split("-")[1:] if p not in ("symbolic",)]
        pal, inner = "emerald", ""
        for p in parts:
            if p in FOLDER_COLORS:
                pal = FOLDER_COLORS[p]
            elif p in FOLDER_TOPICS:
                inner, pal = FOLDER_TOPICS[p]
        full = "trash" in parts and "full" in parts
        return Spec("tile", "folder", pal, True, inner=inner, how="folder")
    return None

# ---------------------------------------------------------------- devices
DEVICE_TILE = re.compile(r"^(drive-|computer|camera-|audio-(card|headphones|headset|speakers|radio|input)|input-(keyboard|mouse|tablet|touchpad|touchscreen|gaming|dialpad|tvremote)|media-(flash|optical)|printer|scanner|phone|tablet|smartphone|cpu$|memory$|video-(display|television)|network-(card|modem|rj|bluetooth$|vpn$|nfc$)|uav-|multimedia-player|auth-sim|battery(-ups)?$|office-chart|tools-(media|rip))")
DEVICE_GLYPH = [
    (r"drive-removable|media-flash-memory|usb", "usb", "turquoise"), (r"drive-optical|media-optical|disc|dvd|cd", "disc-3", "crimson"),
    (r"media-flash-sd", "sd-card", "azure"), (r"drive-multidisk", "server", "indigo"), (r"drive-harddisk-encrypted", "hard-drive", "teal"),
    (r"drive-", "hard-drive", "graphite"), (r"computer-laptop", "laptop", "azure"), (r"computer", "monitor", "azure"),
    (r"camera-photo", "camera", "amber"), (r"camera-video", "video", "crimson"), (r"camera-web", "webcam", "azure"),
    (r"audio-card", "audio-lines", "rose"), (r"headphones", "headphones", "rose"), (r"headset", "headset", "rose"),
    (r"speakers", "speaker", "rose"), (r"audio-radio", "radio", "rose"), (r"microphone", "mic", "rose"),
    (r"keyboard", "keyboard", "graphite"), (r"mouse", "mouse", "graphite"), (r"tablet", "tablet", "azure"),
    (r"touchpad", "touchpad", "graphite"), (r"touchscreen", "monitor-smartphone", "graphite"), (r"gaming", "gamepad-2", "indigo"),
    (r"dialpad", "grid-3x3", "graphite"), (r"tvremote", "tv-minimal", "graphite"),
    (r"printer", "printer", "graphite"), (r"scanner", "scan", "graphite"), (r"phone|smartphone", "smartphone", "azure"),
    (r"cpu", "cpu", "violet"), (r"memory", "memory-stick", "violet"), (r"video-display", "monitor", "azure"), (r"television", "tv", "azure"),
    (r"network-card", "network", "sky"), (r"modem", "radio-tower", "sky"), (r"rj", "cable", "sky"), (r"bluetooth", "bluetooth", "azure"),
    (r"vpn", "shield", "teal"), (r"nfc", "nfc", "azure"), (r"uav", "drone", "azure"), (r"multimedia-player", "music", "rose"),
    (r"auth-sim", "sim-card", "graphite"), (r"battery", "battery-charging", "lime"), (r"office-chart", "chart-pie", "green"),
    (r"tools-media", "disc-3", "crimson"), (r"tools-rip", "disc-3", "rose"),
]

def device_spec(name):
    n = base(name)
    if not DEVICE_TILE.search(n):
        return None
    for rx, g, pal in DEVICE_GLYPH:
        if re.search(rx, n):
            return Spec("tile", g, pal, False, how="device")
    return None

# ---------------------------------------------------------------- categories & preferences
CATEGORIES = {
    "applications-all": ("layout-grid", "graphite"), "applications-development": ("code-xml", "violet"),
    "applications-education": ("graduation-cap", "lime"), "applications-education-language": ("languages", "indigo"),
    "applications-education-mathematics": ("sigma", "orange"), "applications-education-science": ("flask-conical", "lime"),
    "applications-engineering": ("cuboid", "azure"), "applications-games": ("gamepad-2", "indigo"),
    "applications-graphics": ("palette", "magenta"), "applications-internet": ("globe", "sky"),
    "applications-multimedia": ("audio-lines", "rose"), "applications-office": ("briefcase-business", "azure"),
    "applications-science": ("atom", "turquoise"), "applications-system": ("settings", "graphite"),
    "applications-utilities": ("wrench", "emerald"), "applications-accessories": ("wrench", "emerald"),
    "applications-other": ("ellipsis", "graphite"), "preferences-other": ("ellipsis", "graphite"),
    "applications-science-math": ("sigma", "orange"), "applications-network": ("network", "sky"),
}
PREF_PALETTE = [
    (r"network|wifi|wireless|bluetooth|internet|proxy|web|server|share|remote|connect|vpn|online|samba|nfs|nis|ldap|dns", "sky"),
    (r"secur|privacy|lock|key|encrypt|firewall|wallet|password|fingerprint|certificate|sudo|sign", "teal"),
    (r"theme|color|colour|font|icon|wallpaper|appearance|style|look|effect|cursor|splash|login|boot|emoticon|screensaver|lock-screen", "magenta"),
    (r"sound|audio|volume|speech|multimedia|media|player", "rose"),
    (r"keyboard|shortcut|input|mouse|touchpad|gestures|touch|gaming|tablet|pen|joystick|remote", "graphite"),
    (r"display|monitor|screen|graphic|video|brightness|resolution|night|color-management|gamma", "azure"),
    (r"power|battery|energy|performance|suspend|hibernate", "lime"),
    (r"time|locale|language|region|calendar|date|format|clock|input-method", "indigo"),
    (r"notif|alert|bell|activities|activity|workspace|desktop-behavior|window|task|virtual|session|startup|autostart|screen-edge|hot-corner", "amber"),
    (r"accessib|a11y|magnif|reader|bell", "azure"),
    (r"user|account|accounts|identity|people", "emerald"),
    (r"plasma|workspace|kde|kwin|panel|taskbar|launcher|widgets|folder", "emerald"),
    (r"device|drive|disk|usb|printer|scanner|hardware|storage|partition|info|bios|firmware|backup", "turquoise"),
    (r"software|package|update|install|flatpak|snap|apps|application", "orange"),
    (r"file|baloo|search|index|association|default", "emerald"),
]
def pref_palette(n):
    for rx, pal in PREF_PALETTE:
        if re.search(rx, n):
            return pal
    return "turquoise"

# ---------------------------------------------------------------- main entry
SYM_FALLBACKS = ["shapes"]

def _sym(name):
    p = parametric(name)
    if p:
        return Spec("sym", p[0], tone=p[1], how="param")
    hit, key = table_lookup(ACTIONS, name)
    if hit:
        return Spec("sym", hit, tone=tone_for(name), how="table")
    # reverse-DNS or app-prefixed: try the final component
    for tok_name in (name.split(".")[-1],):
        if tok_name != name:
            hit, key = table_lookup(ACTIONS, tok_name)
            if hit:
                return Spec("sym", hit, tone=tone_for(name), how="table")
    g = token_search(name)
    if g:
        return Spec("sym", g, tone=tone_for(name), how="tokens")
    return Spec("sym", "shapes", how="FALLBACK")

def _app(name, ctx):
    n = base(name).lower()
    # reverse DNS -> last component(s)
    cands = [n]
    if "." in n:
        last = n.split(".")[-1]
        cands += [last, n.replace("org.kde.", "").replace("org.gnome.", "").replace("org.", "")]
    for c in cands:
        if c in APPS:
            g, pal, fill = APPS[c]
            return Spec("tile", g, pal, fill, how="app")
    if ctx == "categories" or n in CATEGORIES:
        if n in CATEGORIES:
            g, pal = CATEGORIES[n]
            return Spec("tile", g, pal, False, how="category")
    if n.startswith("preferences-") or ctx == "preferences":
        hit, key = table_lookup(ACTIONS, n)
        g = hit or token_search(n, extra_noise=("preferences",)) or "settings"
        return Spec("tile", g, pref_palette(n), False, how="pref")
    hit, key = table_lookup(ACTIONS, n)
    if hit:
        return Spec("tile", hit, pick_palette(n, hit), False, how="app-table")
    g = token_search(n)
    if g:
        return Spec("tile", g, pick_palette(n, g), False, how="app-tokens")
    return Spec("tile", "app-window", pick_palette(n), False, how="FALLBACK")

def resolve(ctx, name):
    n = base(name)
    if ctx in ("apps", "categories", "preferences"):
        return _app(name, ctx)
    if ctx == "places":
        s = place_spec(name)
        return s or _sym(name)
    if ctx == "mimetypes":
        return mime_spec(name)
    if ctx == "devices":
        s = device_spec(name)
        return s or _sym(name)
    if ctx == "emblems":
        s = _sym(name)
        pal = {"pos": "green", "neg": "crimson", "neu": "amber"}.get(s.tone) or pick_palette(name, s.glyph)
        return Spec("orb", s.glyph, pal, how=s.how)
    return _sym(name)


# ---------------------------------------------------------------- installed applications (.desktop)
CATEGORY_MAP = [   # first match wins, most specific first
    ("TerminalEmulator", "terminal", "violet"), ("FileManager", "folder-open", "emerald"), ("WebBrowser", "globe", "azure"),
    ("Email", "mail", "magenta"), ("InstantMessaging", "message-circle", "sky"), ("Chat", "messages-square", "sky"),
    ("IRCClient", "messages-square", "green"), ("VideoConference", "video", "azure"), ("FileTransfer", "arrow-down-up", "green"),
    ("P2P", "arrow-down-up", "green"), ("RemoteAccess", "monitor-smartphone", "azure"), ("Calculator", "calculator", "graphite"),
    ("Spreadsheet", "file-spreadsheet", "green"), ("Presentation", "presentation", "orange"), ("WordProcessor", "file-text", "azure"),
    ("Calendar", "calendar-days", "indigo"), ("ContactManagement", "contact", "magenta"), ("Dictionary", "book-a", "indigo"),
    ("Finance", "wallet", "green"), ("Photography", "camera", "amber"), ("RasterGraphics", "paintbrush", "magenta"),
    ("VectorGraphics", "pen-tool", "violet"), ("3DGraphics", "box", "orange"), ("Viewer", "images", "amber"), ("Scanning", "scan-text", "graphite"),
    ("Recorder", "mic", "rose"), ("Music", "music", "rose"), ("Player", "circle-play", "rose"), ("Midi", "piano", "rose"),
    ("Mixer", "sliders-vertical", "rose"), ("Audio", "audio-lines", "rose"), ("Video", "clapperboard", "crimson"), ("TV", "tv", "azure"),
    ("AudioVideoEditing", "film", "crimson"), ("DiscBurning", "disc-3", "crimson"), ("AudioVideo", "audio-lines", "rose"),
    ("IDE", "code-xml", "violet"), ("TextEditor", "file-pen", "azure"), ("Debugger", "bug", "violet"), ("RevisionControl", "git-branch", "orange"),
    ("GUIDesigner", "layout-template", "green"), ("Development", "code-xml", "violet"), ("Emulator", "joystick", "graphite"),
    ("BoardGame", "dices", "amber"), ("CardGame", "spade", "green"), ("PuzzleGame", "puzzle", "indigo"), ("RolePlaying", "swords", "violet"),
    ("StrategyGame", "crown", "amber"), ("Simulation", "joystick", "turquoise"), ("ArcadeGame", "gamepad-2", "indigo"), ("Game", "gamepad-2", "indigo"),
    ("Chemistry", "flask-conical", "lime"), ("Astronomy", "telescope", "indigo"), ("Math", "sigma", "orange"), ("Physics", "atom", "turquoise"),
    ("Biology", "dna", "green"), ("Geography", "globe", "green"), ("Maps", "map", "green"), ("Electronics", "cpu", "turquoise"),
    ("Engineering", "cuboid", "azure"), ("Science", "atom", "turquoise"), ("Languages", "languages", "indigo"), ("Education", "graduation-cap", "lime"),
    ("Security", "shield", "teal"), ("PackageManager", "package-open", "orange"), ("Monitor", "activity", "turquoise"),
    ("Archiving", "archive", "orange"), ("Compression", "archive", "orange"), ("Accessibility", "accessibility", "azure"),
    ("HardwareSettings", "cpu", "graphite"), ("DesktopSettings", "settings", "graphite"), ("Settings", "settings", "graphite"),
    ("Documentation", "book-open", "azure"), ("Network", "globe", "sky"), ("Office", "briefcase-business", "azure"),
    ("Graphics", "image", "amber"), ("System", "settings", "graphite"), ("Utility", "wrench", "emerald"), ("Core", "app-window", "emerald"),
]
def resolve_desktop(icon, name="", generic="", keywords="", categories=()):
    """Design for an application we have no curated entry for."""
    n = icon.lower()
    s = _app(icon, "apps")
    if s.how == "app":
        return s
    cats = [c for c in categories if c]
    cat_glyph = cat_pal = cat_key = None
    for key, g, pal in CATEGORY_MAP:
        if key in cats:
            cat_glyph, cat_pal, cat_key = g, pal, key
            break
    broad = cat_key in (None, "Utility", "System", "Office", "Graphics", "Network", "AudioVideo", "Audio", "Video",
                        "Development", "Core", "Education", "Science", "Settings", "Viewer")
    # strong evidence in the icon name itself wins over a broad category
    g, score = token_search(icon, with_score=True)
    if g and score >= 4.0 and broad:
        pal = cat_pal or pick_palette(n, g)
        return Spec("tile", g, pal, False, how="desktop-name")
    if cat_glyph:
        # vary the tint inside a category so neighbouring apps are told apart
        pal = cat_pal
        if pal in WHEEL:
            h = int(hashlib.md5(n.encode()).hexdigest(), 16)
            pal = WHEEL[(WHEEL.index(pal) + (h % 3) - 1) % len(WHEEL)]
        return Spec("tile", cat_glyph, pal, False, how="desktop-category")
    for text in (generic, keywords, name):
        g, score = token_search(text.replace(";", " "), with_score=True) if text else (None, 0)
        if g:
            return Spec("tile", g, pick_palette(n, g), False, how="desktop-text")
    return Spec("tile", "app-window", pick_palette(n), False, how="desktop-fallback")
