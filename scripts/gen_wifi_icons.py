#!/usr/bin/env python3
"""Generate Cyberpunk-style wifi/network SVG icons for ~/.icons/Cyberpunk."""
import os

OUT = os.path.expanduser("~/.icons/Cyberpunk/scalable/status")
os.makedirs(OUT, exist_ok=True)

PRIMARY = "#fcee0a"   # Cyberpunk 2077 classic yellow
ACCENT = "#00f0ff"    # Cyberpunk 2077 cyan (tech accent)
GLITCH = "#ff003c"    # Cyberpunk 2077 red (glitch/shadow layer)
DARK = "#3a3608"      # dim / inactive (dark olive)

# Four sheared signal bars, from short to tall.
BAR_X = [8, 22, 36, 50]
BAR_W = 9
BAR_H = [14, 25, 36, 47]
SHEAR = 4
BASE_Y = 55


def _bar(x, h, color, cap=None):
    """Sheared bar with its bottom at BASE_Y."""
    y0 = BASE_Y - h
    body = (
        f'<polygon points="{x},{BASE_Y} {x + BAR_W},{BASE_Y} '
        f'{x + BAR_W + SHEAR},{y0} {x + SHEAR},{y0}" fill="{color}"/>'
    )
    if cap:
        cap_h = 5
        body += (
            f'<polygon points="{x + SHEAR},{y0} '
            f'{x + BAR_W + SHEAR},{y0} '
            f'{x + BAR_W + SHEAR - 2},{y0 + cap_h} '
            f'{x + SHEAR - 2},{y0 + cap_h}" fill="{cap}"/>'
        )
    return body


def wifi(level, secure=False):
    """level: 0-4 bars lit (0 = none, 4 = excellent)."""
    parts = []
    # red glitch shadow layer, offset
    parts.append('<g transform="translate(-2,2)" opacity="0.6">')
    for i, x in enumerate(BAR_X):
        if i < level:
            parts.append(_bar(x, BAR_H[i], GLITCH))
    parts.append("</g>")
    # main layer
    for i, x in enumerate(BAR_X):
        if i < level:
            parts.append(_bar(x, BAR_H[i], PRIMARY, cap=ACCENT))
        else:
            parts.append(_bar(x, BAR_H[i], DARK))
    # thin cyan scanline across the bars
    parts.append(
        f'<polygon points="2,{BASE_Y - 4} 62,{BASE_Y - 12} '
        f'62,{BASE_Y - 10} 2,{BASE_Y - 2}" fill="{ACCENT}" opacity="0.45"/>'
    )
    if secure:
        # small lock chip in the corner
        parts.append(
            f'<g><rect x="44" y="4" width="16" height="14" rx="2" '
            f'fill="{ACCENT}"/><path d="M 48,4 v -3 a 4,4 0 0 1 8,0 v 3" '
            f'fill="none" stroke="{ACCENT}" stroke-width="3"/>'
            f'<rect x="50" y="9" width="4" height="5" fill="#0a0a05"/></g>'
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" '
        'width="64" height="64">' + "".join(parts) + "</svg>\n"
    )


LEVELS = {
    "none": 0,
    "weak": 1,
    "ok": 2,
    "good": 3,
    "excellent": 4,
}

files = {}
# nm-applet names
for pct, lvl in [("00", 0), ("0", 0), ("25", 1), ("50", 2), ("75", 3), ("100", 4)]:
    files[f"nm-signal-{pct}.svg"] = wifi(lvl)
    files[f"nm-signal-{pct}-secure.svg"] = wifi(lvl, secure=True)
# generic network-manager / status names
for name, lvl in LEVELS.items():
    files[f"network-wireless-signal-{name}.svg"] = wifi(lvl)
    files[f"network-wireless-signal-{name}-secure.svg"] = wifi(lvl, secure=True)
# misc states
files["nm-no-connection.svg"] = wifi(0)
files["network-wireless-offline.svg"] = wifi(0)
files["network-wireless-acquiring.svg"] = wifi(2)
files["network-wireless-encrypted.svg"] = wifi(4, secure=True)
files["network-wireless-connected.svg"] = wifi(4)
files["network-wireless.svg"] = wifi(4)

for name, svg in files.items():
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write(svg)
print(f"wrote {len(files)} icons to {OUT}")
