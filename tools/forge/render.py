"""Turn a catalog Spec into SVG text."""
from . import glass, glyph
from .color import PALETTES

def render(spec, small=False):
    if spec.kind == "sym":
        return glass.sym_svg(spec.glyph, spec.tone)
    p = PALETTES[spec.palette]
    stroke = 2.9 if small else 2.25
    if spec.kind == "orb":
        g = glass.engrave(spec.glyph, p, size=(130 if small else 112), stroke=(3.0 if small else 2.4), fill=spec.fill)
        return glass.tile(p, g, spec.glyph, n=2.0, lite=small)
    if spec.glyph == "folder":
        g = glass.engrave("folder", p, size=(150 if not small else 160), cy=glass.CY + 1, stroke=stroke, fill=True)
        if spec.inner and not small:
            g += glass.engrave(spec.inner, p, size=54, cy=glass.CY + 12, stroke=2.5)
        return glass.tile(p, g, spec.glyph, lite=small)
    size = 118
    if spec.glyph.startswith("file") or spec.glyph in ("presentation", "package", "disc-3", "database", "calendar-days", "contact", "mail", "book-open", "cuboid", "palette", "binary", "captions"):
        size = 128
    if small:
        size = int(size * 1.12)
    g = glass.engrave(spec.glyph, p, size=size, stroke=stroke, fill=spec.fill)
    return glass.tile(p, g, spec.glyph, lite=small)
