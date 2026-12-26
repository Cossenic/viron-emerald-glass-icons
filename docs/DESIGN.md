# Design notes

## The tile
256x256 canvas, 216 px superellipse (|x|^5 + |y|^5 = 1, continuous curvature into straight edges).
Layers, bottom to top: contact shadow (stacked radial gradients) -> ambient drop -> body gradient ->
upper-left secondary glow -> **backlight core** rising from the bottom edge -> edge vignette ->
glass pane -> floor reflection arc -> **gloss dome** (computed geometry, tinted by the palette) ->
engraved symbol (shadow, bloom, bright stroke, hot edge) -> bevel + rim light + hairline + specular.

## Why no filters / clip-paths
Qt's SVG engine (used by Plasma) does not apply `clip-path` to groups reliably and has limited filter
support. Every layer is therefore its own correctly shaped path filled with gradients, so the icon renders
identically in Qt, librsvg, Inkscape and browsers. `tools/validate.py` fails the build if one appears.

## Families
| family | construction |
|---|---|
| apps, preferences, categories | tile + curated or inferred glyph, palette by meaning |
| places | tile with a large glass folder; special folders add an inner badge |
| mimetypes | tile with a file glyph; colour by type, per-language colour for source code |
| devices | tile with a device glyph |
| emblems | circular glass orb |
| actions, status, applets, emotes | single-colour line glyphs using `ColorScheme-*` classes (recolour with the colour scheme) |
| 16-24 px | simplified tile: bolder, larger symbol, no floor arc or specular |

## Palettes
17 palettes derived from one hue each (`tools/forge/color.py`): emerald and turquoise are the Viron signature;
others carry meaning (rose = audio, crimson = video, amber = images, violet = development, ...).
Distinct applications that would share a glyph and colour are separated by walking the hue wheel.

## Changing things
Edit `tools/forge/apps.py` (application table), `actions.py` (toolbar vocabulary) or `catalog.py` (rules),
then run `tools/rebuild.sh`. PNG export needs Qt6 Svg development files; SVG output does not.
