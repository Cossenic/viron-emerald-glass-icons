#!/usr/bin/env bash
# Regenerate the whole theme from the generator in tools/forge (SVGs always; PNGs if Qt6 Svg is available).
set -euo pipefail
T="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
OUT="${1:-$T/../.rebuilt}"
if [[ ! -x "$T/svgrender" ]] && pkg-config --exists Qt6Svg Qt6Gui 2>/dev/null; then
  g++ -std=c++17 -O2 -fPIC "$T/qt/svgrender.cpp" -o "$T/svgrender" $(pkg-config --cflags --libs Qt6Svg Qt6Gui Qt6Core)
fi
[[ -x "$T/svgrender" ]] || echo "Qt6 Svg dev files not found: building SVG only (no PNG exports)." >&2
( cd "$T" && python3 -m forge.build "$OUT" $([[ -x "$T/svgrender" ]] || echo --no-png) )
python3 -c "import sys; sys.path.insert(0,'$T'); from forge import theme; theme.write_index('$OUT')"
echo "Rebuilt theme in $OUT"
