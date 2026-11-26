"""Create images/preview.svg - a mini mock-up of every theme in light and dark."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
from build_themes import PALETTES, mode_vars  # noqa: E402

W, H, GAP = 230, 150, 18


def tile(x, y, name, mode, v):
    p, bg, card, text, text2, div = (v["primary-color"], v["primary-background-color"],
                                    v["card-background-color"], v["primary-text-color"],
                                    v["secondary-text-color"], v["divider-color"])
    acc = v["accent-color"]
    return f"""
  <g transform="translate({x},{y})">
    <rect width="{W}" height="{H}" rx="16" fill="{bg}" stroke="{div}"/>
    <text x="14" y="24" font-size="13" font-weight="600" fill="{text}">Calmora {name}</text>
    <text x="{W-14}" y="24" font-size="11" text-anchor="end" fill="{text2}">{mode}</text>
    <rect x="12" y="36" width="100" height="100" rx="12" fill="{card}" stroke="{div}"/>
    <circle cx="34" cy="58" r="12" fill="{p}" opacity="0.18"/>
    <circle cx="34" cy="58" r="6" fill="{p}"/>
    <rect x="24" y="80" width="70" height="7" rx="3.5" fill="{text}" opacity="0.8"/>
    <rect x="24" y="94" width="48" height="6" rx="3" fill="{text2}" opacity="0.7"/>
    <rect x="24" y="112" width="34" height="14" rx="7" fill="{p}"/>
    <rect x="118" y="36" width="100" height="46" rx="12" fill="{card}" stroke="{div}"/>
    <rect x="128" y="54" width="50" height="10" rx="5" fill="{div}"/>
    <rect x="128" y="54" width="32" height="10" rx="5" fill="{p}"/>
    <circle cx="200" cy="59" r="8" fill="{acc}"/>
    <rect x="118" y="90" width="100" height="46" rx="12" fill="{card}" stroke="{div}"/>
    <rect x="128" y="106" width="26" height="14" rx="7" fill="{p}"/>
    <circle cx="147" cy="113" r="5" fill="{card}"/>
    <rect x="162" y="109" width="46" height="7" rx="3.5" fill="{text2}" opacity="0.7"/>
  </g>"""


def main():
    cols = 4
    items = []
    for name, (lp, la, dp, da, _) in PALETTES.items():
        items.append((name, "hell", mode_vars(lp, la, False)))
        items.append((name, "dunkel", mode_vars(dp, da, True)))
    rows = (len(items) + cols - 1) // cols
    tw, th = cols * (W + GAP) + GAP, rows * (H + GAP) + GAP
    body = "".join(tile(GAP + (i % cols) * (W + GAP), GAP + (i // cols) * (H + GAP), *it)
                   for i, it in enumerate(items))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {tw} {th}" '
           f'font-family="Segoe UI, Roboto, sans-serif">'
           f'<rect width="{tw}" height="{th}" rx="20" fill="#F2F3F5"/>{body}\n</svg>\n')
    out = Path(__file__).resolve().parent.parent / "images" / "preview.svg"
    out.parent.mkdir(exist_ok=True)
    out.write_text(svg, encoding="utf-8")
    print("images/preview.svg geschrieben")


if __name__ == "__main__":
    main()
