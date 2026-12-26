"""Lucide glyphs (ISC licence) as SVG fragments, plus helpers to place them."""
import json, os
_HERE = os.path.dirname(__file__)
_NODES = json.load(open(os.path.join(_HERE, "icon-nodes.json")))
_TAGS = json.load(open(os.path.join(_HERE, "tags.json")))

# This Lucide release renamed or dropped a few glyphs that Breeze's vocabulary needs.
_ALIASES = {
    "align-left": "text-align-start", "angry": "face-angry", "archive-restore": "archive-arrow-up",
    "arrow-up-circle": "circle-arrow-up", "battery-warning": "battery-exclamation-point",
    "bookmarks": "library", "box-select": "square-dashed-mouse-pointer", "building-2": "building",
    "circle-alert": "circle-exclamation-point", "flip-horizontal-2": "mirror-rectangular",
    "flip-vertical-2": "mirror-rectangular", "frown": "face-slightly-frowning", "heading": "heading-1",
    "indent-decrease": "list-indent-decrease", "indent-increase": "list-indent-increase",
    "laugh": "face-grinning", "mail-warning": "mail-exclamation-point", "meh": "face-neutral",
    "monitors": "monitor", "music-2": "eighth-note", "music": "eighth-notes", "phone-paused": "phone",
    "plasma": "orbit", "shield-alert": "shield-exclamation-point", "smile": "face-slightly-smiling",
    "smile-plus": "face-slightly-smiling-plus", "text-select": "lasso-select", "unlink": "link-off",
    "wrap-text": "text-wrap", "archive-insert": "archive-arrow-down", "filter": "funnel",
    "trash-2": "trash", "circle-help": "circle-question-mark", "triangle-alert": "triangle-exclamation-point",
    "file-audio": "file-music", "file-video": "file-video-camera", "file-question": "file-question-mark",
    "home": "house", "onion": "eye-off", "podcast": "mic-vocal", "sd-card": "memory-stick", "sim-card": "smartphone-nfc", "flip-horizontal": "mirror-rectangular",
}
# Hand-drawn replacements for glyphs Lucide no longer ships (24x24 grid, 2px stroke).
_CUSTOM = {
    "bold": '<path d="M6 4h8a4 4 0 0 1 0 8H6z"/><path d="M6 12h9a4 4 0 0 1 0 8H6z"/>',
    "history": '<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/><path d="M12 7v5l4 2"/>',
}

def names():
    return set(_NODES) | set(_ALIASES) | set(_CUSTOM)

def tags(name):
    return _TAGS.get(name, [])

def resolve(name):
    if name in _CUSTOM or name in _NODES:
        return name
    return _ALIASES.get(name, name)

def has(name):
    r = resolve(name)
    return r in _NODES or r in _CUSTOM

def elements(name):
    """The glyph's drawing elements, without any paint attributes on the group."""
    name = resolve(name)
    if name in _CUSTOM:
        return _CUSTOM[name]
    out = []
    for tag, attrs in _NODES[name]:
        a = " ".join(f'{k}="{v}"' for k, v in attrs.items() if k != "key")
        out.append(f"<{tag} {a}/>")
    return "".join(out)
