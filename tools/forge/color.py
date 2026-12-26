"""Colour science helpers: every palette is derived from one hue so tiles stay harmonious."""
import colorsys

def hsl(h, s, l):
    r, g, b = colorsys.hls_to_rgb((h % 360) / 360.0, max(0, min(1, l)), max(0, min(1, s)))
    return "#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b * 255))

class Palette:
    """A glass tint. `h` is the hue; `h2` an optional second hue for diagonal duotone depth."""
    def __init__(self, h, s=0.78, h2=None, name=""):
        self.h, self.s, self.name = h, s, name
        self.h2 = h if h2 is None else h2
        s_ = s
        self.hi    = hsl(h, s_ * 0.95, 0.80)   # luminous top tone
        self.light = hsl(h, s_, 0.62)
        self.mid   = hsl(h, s_, 0.42)
        self.deep  = hsl(h, s_ * 0.95, 0.20)
        self.abyss = hsl(h, s_ * 0.9, 0.09)
        self.glow  = hsl(h, 1.0, 0.60)          # backlight colour
        self.glow2 = hsl(self.h2, 1.0, 0.58)    # secondary glow (top-left)
        self.ink   = hsl(h, s_, 0.14)           # glyph shadow colour

# Named identities. Emerald and turquoise are Viron's signature accents.
PALETTES = {
    "emerald":  Palette(158, 0.80, 172, "emerald"),
    "turquoise":Palette(180, 0.80, 200, "turquoise"),
    "azure":    Palette(212, 0.82, 232, "azure"),
    "sky":      Palette(198, 0.85, 215, "sky"),
    "indigo":   Palette(240, 0.62, 262, "indigo"),
    "violet":   Palette(268, 0.66, 290, "violet"),
    "magenta":  Palette(316, 0.68, 336, "magenta"),
    "rose":     Palette(344, 0.78, 8,   "rose"),
    "crimson":  Palette(358, 0.78, 14,  "crimson"),
    "orange":   Palette(24,  0.92, 44,  "orange"),
    "amber":    Palette(40,  0.92, 54,  "amber"),
    "gold":     Palette(48,  0.90, 36,  "gold"),
    "lime":     Palette(88,  0.70, 120, "lime"),
    "green":    Palette(130, 0.62, 150, "green"),
    "teal":     Palette(168, 0.74, 190, "teal"),
    "graphite": Palette(205, 0.16, 190, "graphite"),
    "pearl":    Palette(200, 0.10, 175, "pearl"),
}
