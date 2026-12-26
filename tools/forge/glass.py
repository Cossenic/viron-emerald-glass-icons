"""The Viron glass tile.

Design rules (all Qt-SVG safe: gradients and opacity only; no filters, no
clip-path, no masks - every layer is its own correctly shaped path):
  * Superellipse body, 216/256 of the canvas, room below for a contact shadow.
  * Light comes from the upper left. Colour is "backlit": a glow rises from below.
  * A glass pane sits over the body with a gloss dome, a floor reflection and a thin bright rim.
  * Symbols are engraved light: shadow, coloured bloom, bright stroke, hot edge.
"""
from . import squircle, glyph
from .color import PALETTES, Palette

CX, CY, A = 128, 122, 108
N = 5.0

def _f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")

def _poly(points):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)

def _defs(p: Palette):
    return f"""<defs>
<linearGradient id="body" x1="0" y1="0" x2="0.3" y2="1">
 <stop offset="0" stop-color="{p.light}"/><stop offset=".40" stop-color="{p.mid}"/><stop offset="1" stop-color="{p.deep}"/></linearGradient>
<radialGradient id="core" cx=".5" cy="1" r=".72" fx=".5" fy="1">
 <stop offset="0" stop-color="{p.glow}" stop-opacity=".98"/><stop offset=".38" stop-color="{p.glow}" stop-opacity=".42"/>
 <stop offset="1" stop-color="{p.glow}" stop-opacity="0"/></radialGradient>
<radialGradient id="warm" cx=".1" cy=".05" r=".8">
 <stop offset="0" stop-color="{p.glow2}" stop-opacity=".70"/><stop offset="1" stop-color="{p.glow2}" stop-opacity="0"/></radialGradient>
<linearGradient id="vign" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="{p.abyss}" stop-opacity="0"/><stop offset=".66" stop-color="{p.abyss}" stop-opacity="0"/>
 <stop offset="1" stop-color="{p.abyss}" stop-opacity=".34"/></linearGradient>
<linearGradient id="pane" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#fff" stop-opacity=".26"/><stop offset=".55" stop-color="#fff" stop-opacity=".02"/>
 <stop offset="1" stop-color="#000" stop-opacity=".16"/></linearGradient>
<linearGradient id="gloss" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#fff" stop-opacity=".82"/><stop offset=".45" stop-color="{p.hi}" stop-opacity=".30"/>
 <stop offset="1" stop-color="{p.hi}" stop-opacity=".04"/></linearGradient>
<linearGradient id="bevel" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#fff" stop-opacity=".70"/><stop offset=".42" stop-color="#fff" stop-opacity="0"/>
 <stop offset=".78" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".30"/></linearGradient>
<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1">
 <stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset=".30" stop-color="#fff" stop-opacity=".30"/>
 <stop offset=".64" stop-color="{p.hi}" stop-opacity=".20"/><stop offset="1" stop-color="#fff" stop-opacity=".80"/></linearGradient>
<linearGradient id="floor" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="{p.hi}" stop-opacity="0"/><stop offset=".5" stop-color="{p.hi}" stop-opacity=".85"/>
 <stop offset="1" stop-color="{p.hi}" stop-opacity="0"/></linearGradient>
<radialGradient id="foot" cx=".5" cy=".5" r=".5">
 <stop offset="0" stop-color="{p.abyss}" stop-opacity=".60"/><stop offset=".55" stop-color="{p.abyss}" stop-opacity=".20"/>
 <stop offset="1" stop-color="{p.abyss}" stop-opacity="0"/></radialGradient>
<radialGradient id="spark" cx=".5" cy=".5" r=".5">
 <stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<linearGradient id="ink" gradientUnits="userSpaceOnUse" x1="0" y1="56" x2="0" y2="196">
 <stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="{p.hi}"/></linearGradient>
</defs>"""

def tile(p: Palette, glyph_svg: str, title: str = "", badge_svg: str = "", n: float = N, lite: bool = False) -> str:
    N_ = n
    outer = squircle.path(CX, CY, A, n=N_, count=56, ndigits=1)
    rim_p = squircle.path(CX, CY, A - 1.5, n=N_, count=56, ndigits=1)
    inner = squircle.path(CX, CY, A - 6.5, n=N_, count=56, ndigits=1)
    hair  = squircle.path(CX, CY, A + 0.8, n=N_, count=56, ndigits=1)
    edge  = squircle.path(CX, CY, A - 10, n=N_, count=56, ndigits=1)
    shapes = (f'<defs><path id="sO" d="{outer}"/><path id="sR" d="{rim_p}"/><path id="sI" d="{inner}"/>'
              f'<path id="sH" d="{hair}"/><path id="sE" d="{edge}"/></defs>')

    shadow = (
        f'<ellipse cx="{CX}" cy="{CY + A - 2}" rx="{A - 10}" ry="16" fill="url(#foot)"/>'
        f'<ellipse cx="{CX}" cy="{CY + A - 5}" rx="{A - 38}" ry="8" fill="url(#foot)"/>'
    )
    ambient = "".join(
        f'<path d="{squircle.path(CX, CY + 7 - i, A + 4 - i * 2.2, n=N_, count=40, ndigits=1)}" fill="{p.abyss}" opacity="{o}"/>'
        for i, o in enumerate((0.06, 0.09, 0.13))
    )

    body = (
        '<use xlink:href="#sO" fill="url(#body)"/>'
        '<use xlink:href="#sO" fill="url(#warm)"/>'
        '<use xlink:href="#sO" fill="url(#core)"/>'
        '<use xlink:href="#sE" fill="none" stroke="url(#vign)" stroke-width="20"/>'
        '<use xlink:href="#sI" fill="url(#pane)"/>'
    )

    dome_curve = lambda x: CY - 14 + 34 * (1 - ((x - CX) / A) ** 2) ** 0.9
    dome = squircle.cap(CX, CY, A - 6.5, dome_curve, n=N_)
    gloss = f'<path d="{dome}" fill="url(#gloss)" opacity=".74"/>' if dome else ""
    # crisp lower edge of the gloss dome
    xs = [CX - (A - 9) + 2 * (A - 9) * i / 40 for i in range(41)]
    edge_pts = [(x, dome_curve(x)) for x in xs if abs(x - CX) < A - 14]
    if not lite:
        gloss += f'<path d="{_poly(edge_pts)}" fill="none" stroke="#fff" stroke-opacity=".26" stroke-width="1.2" stroke-linecap="round"/>'

    # Floor reflection: thin bright arc hugging the lower inner edge.
    floor_pts = squircle.arc_points(CX, CY, A - 10.5, 38, 142, n=N_, count=48)
    floor = "" if lite else f'<path d="{_poly(floor_pts)}" fill="none" stroke="url(#floor)" stroke-width="3.2" stroke-linecap="round" opacity=".9"/>'

    rim = (
        '<use xlink:href="#sR" fill="none" stroke="url(#rim)" stroke-width="2.6"/>'
        '<use xlink:href="#sI" fill="none" stroke="url(#bevel)" stroke-width="1.7"/>'
        f'<use xlink:href="#sH" fill="none" stroke="{p.abyss}" stroke-opacity=".40" stroke-width="1.2"/>'
        + ("" if lite else f'<ellipse cx="60" cy="44" rx="14" ry="6.5" transform="rotate(-36 60 44)" fill="url(#spark)"/>')
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="256" height="256" viewBox="0 0 256 256">
<title>{title}</title>
{_defs(p)}
{shapes}
{shadow}{ambient}{body}{floor}
{gloss}
{glyph_svg}
{badge_svg}
{rim}
</svg>"""

def engrave(name_or_elements, p: Palette, size=118, cx=CX, cy=CY - 1, stroke=2.25, fill=False, dy=0.0):
    """Engraved-light symbol from a Lucide glyph name (24x24 grid) or raw elements."""
    els = glyph.elements(name_or_elements) if glyph.has(name_or_elements) else name_or_elements
    k = size / 24.0
    tx, ty = cx - 12 * k, cy - 12 * k + dy
    w = stroke
    common = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    ids = f"g{abs(hash(els)) % 10**7}"
    def at(dx=0.0, dy_=0.0):
        return f'transform="translate({_f(tx + dx)} {_f(ty + dy_)}) scale({_f(k)})"'
    solid = (f'<g {at()} fill="#fff" fill-opacity=".20" stroke="none"><use xlink:href="#{ids}"/></g>' if fill else "")
    return f"""
<defs><g id="{ids}">{els}</g></defs>
<g {common} stroke="{p.ink}" stroke-width="{_f(w + 1.8)}" stroke-opacity=".15" {at(0, 5.5)}><use xlink:href="#{ids}"/></g>
<g {common} stroke="{p.ink}" stroke-width="{_f(w + .5)}" stroke-opacity=".50" {at(0, 2.6)}><use xlink:href="#{ids}"/></g>
<g {common} stroke="{p.glow}" stroke-width="{_f(w + 2.8)}" stroke-opacity=".24" {at()}><use xlink:href="#{ids}"/></g>
{solid}
<g {common} stroke="url(#ink)" stroke-width="{_f(w)}" {at()}><use xlink:href="#{ids}"/></g>
<g {common} stroke="#fff" stroke-width="{_f(w * .34)}" stroke-opacity=".95" {at(-.35, -.6)}><use xlink:href="#{ids}"/></g>"""


def sym_svg(glyph_name_or_elements, tone: str = "") -> str:
    """Breeze-compatible recolourable symbolic icon: follows the panel/toolbar colour scheme."""
    els = glyph.elements(glyph_name_or_elements) if glyph.has(glyph_name_or_elements) else glyph_name_or_elements
    cls = {"pos": "ColorScheme-PositiveText", "neg": "ColorScheme-NegativeText",
           "neu": "ColorScheme-NeutralText", "hi": "ColorScheme-Highlight"}.get(tone, "ColorScheme-Text")
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24">'
        '<style type="text/css" id="current-color-scheme">'
        '.ColorScheme-Text{color:#232629}.ColorScheme-NegativeText{color:#da4453}'
        '.ColorScheme-NeutralText{color:#f67400}.ColorScheme-PositiveText{color:#27ae60}'
        '.ColorScheme-Highlight{color:#3daee9}</style>'
        f'<g class="{cls}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{els}</g>'
        '</svg>'
    )
