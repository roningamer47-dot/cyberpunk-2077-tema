#!/usr/bin/env python3
"""Generate Cyberpunk-style audio volume SVG icons (matching wifi style)."""
import os

OUT = os.path.expanduser("~/.icons/Cyberpunk/scalable/status")
os.makedirs(OUT, exist_ok=True)

PRIMARY = "#fcee0a"   # Cyberpunk 2077 classic yellow
ACCENT = "#00f0ff"    # Cyberpunk 2077 cyan (tech accent)
GLITCH = "#ff003c"    # Cyberpunk 2077 red (glitch/shadow layer)
DARK = "#3a3608"      # dim / inactive (dark olive)

SPEAKER = "M 10,26 h 10 l 12,-10 v 32 l -12,-10 h -10 z"

WAVES = [
    ("M 38,26 a 8,8 0 0 1 0,12", 4.5),
    ("M 43,21 a 14,14 0 0 1 0,22", 4.5),
    ("M 48,16 a 20,20 0 0 1 0,32", 4.5),
]


def volume(level, muted=False):
    parts = []
    # glitch shadow
    parts.append('<g transform="translate(-2,2)" opacity="0.6">')
    parts.append(f'<path d="{SPEAKER}" fill="{GLITCH}"/>')
    for i in range(level):
        parts.append(
            f'<path d="{WAVES[i][0]}" fill="none" stroke="{GLITCH}" '
            f'stroke-width="{WAVES[i][1]}" stroke-linecap="round"/>'
        )
    parts.append("</g>")
    # main speaker
    parts.append(f'<path d="{SPEAKER}" fill="{PRIMARY}"/>')
    if muted:
        parts.append(
            f'<path d="M 36,22 l 16,20 M 52,22 l -16,20" fill="none" '
            f'stroke="{ACCENT}" stroke-width="5" stroke-linecap="round"/>'
        )
    else:
        for i in range(level):
            parts.append(
                f'<path d="{WAVES[i][0]}" fill="none" stroke="{PRIMARY}" '
                f'stroke-width="{WAVES[i][1]}" stroke-linecap="round"/>'
            )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" '
        'width="64" height="64">' + "".join(parts) + "</svg>\n"
    )


files = {
    "audio-volume-muted.svg": volume(0, muted=True),
    "audio-volume-low.svg": volume(1),
    "audio-volume-medium.svg": volume(2),
    "audio-volume-high.svg": volume(3),
}
for name, svg in files.items():
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write(svg)
print(f"wrote {len(files)} volume icons to {OUT}")
