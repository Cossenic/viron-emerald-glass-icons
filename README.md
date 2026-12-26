# Viron Emerald Glass 2.0

A translucent glass squircle icon theme for Viron OS and KDE Plasma. See `preview.png`.

## Install
```sh
tools/install-user.sh --apply      # current user; themes your installed apps; Plasma 6 applies it
# or system-wide:
sudo tools/install-system.sh
```
Then, if icons look stale: `kbuildsycoca6 --noincremental` and log out/in.
Select it manually at System Settings -> Appearance -> Icons.

## What changed from 1.0
The 1.0 theme named 239 icons and inherited everything else from Breeze, which is why Dolphin and most
system and third-party apps were not themed. 2.0 names **9,400+ icons**: the entire Breeze vocabulary
(7,195 names), KDE reverse-DNS ids (`org.kde.dolphin`), the freedesktop standard names, and ~850 popular
applications. Details: `CHANGELOG.md`, `docs/COVERAGE.md`, `docs/DESIGN.md`.

## Applications the theme has never heard of
A theme can only restyle names it contains. `tools/viron-icon-sync` closes that gap: it reads every
installed `.desktop` file and generates a matching icon for any `Icon=` name not yet themed, using the
app's name, categories and keywords. The installer runs it and registers an autostart entry (works on
runit/OpenRC/systemd); `tools/systemd/` has optional path units that run it as soon as an app is installed.
```sh
tools/check-installed-coverage.sh    # preview what would be generated
tools/viron-icon-sync --report       # also lists apps that hard-code an absolute icon path
```
Applications that hard-code an absolute icon *path* in their `.desktop` file bypass every icon theme.

## Verify
```sh
tools/validate.sh                    # structure, links, Qt-safe SVG, full Breeze coverage, commonly requested names
```

## Requirements
Plasma 5.2x/6 or any freedesktop-compliant desktop. Optional: `python3` (sync tool, validator), Qt6 Svg dev
files (only to re-export PNGs).

## Verified and not verified
Verified in a headless Qt 6.4 environment: all 9,444 names resolve through Qt's icon-theme engine to visible
pixels at 16/22/48/256 px; every SVG renders in Qt's SVG renderer; the sync tool generates and Qt resolves
icons for apps the theme did not know; the validator passes.
**Not** verified: an actual Plasma session (KIconLoader recolouring, Dolphin, the task manager at HiDPI),
GTK applications, or Plasma 5. If anything looks off in a real session, please report the icon name.
Roughly 1,000 application-internal toolbar names (brush/filter tools of GIMP, Kdenlive, Krita...) use a
neutral glyph, and ~1,300 names are inferred from words rather than curated; see `docs/COVERAGE.md`.
