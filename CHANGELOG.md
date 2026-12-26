# Changelog

## 2.0
**Why 1.0 left apps unthemed.** It named 239 icons and inherited the rest from Breeze, so Dolphin's
window icon (`org.kde.dolphin`), most places, file types, devices and every third-party app fell
through to flat Breeze or to the colourful icon the app ships.

- **Complete coverage.** All 7,195 names in the Breeze vocabulary, plus KDE reverse-DNS app ids,
  freedesktop standard names, common MIME names and ~850 popular third-party apps (browsers, media,
  creative tools, IDEs, chat, games, Flatpak ids).
- **New glass design.** True superellipse squircle; backlit colour core, glass pane, gloss dome,
  floor reflection, bevel and rim light; engraved-light symbols. Separate bolder variants for 16-24 px.
- **`tools/viron-icon-sync`** reads every installed `.desktop` file (system, user, Flatpak, Snap)
  and generates a matching icon for any `Icon=` the theme does not name; runs at login.
- **Recolourable toolbar/status icons** that follow the colour scheme (Breeze `ColorScheme-*`
  classes) instead of fixed gradient strokes, so they work on light and dark panels.
- **Folders, file types and devices** carry meaningful badges and per-language colours.
- Qt-SVG-safe construction (no filters, masks or clip-paths); `tools/validate.py` enforces it.
- GTK `-symbolic` aliases for all symbolic names.
- Installer keeps backups outside the icon directory (1.0 left a second "theme" in the list).
