"""Draw the profile skyline from the 104 stacks in cnu1812/eBPF.

Save final.folded from the source linked in the README, then run
    python3 lab/skyline.py final.folded
    python3 lab/skyline.py final.folded --check

Only the buildings change. The sky, typography, and train live in the SVG.
The horizontal layout is artistic. Only the window counts encode measurements.
"""

import argparse
from pathlib import Path

ART = Path(__file__).resolve().parents[1] / "assets" / "skyline.svg"
START = "<!-- BEGIN STACKS -->"
END = "<!-- END STACKS -->"


def parse_stacks(text):
    """Keep the source line numbers so a building can be traced to a sample."""
    seen = set()
    rows = []
    for line, record in enumerate(text.splitlines(), 1):
        stack, count = record.rsplit(maxsplit=1)
        if stack in seen or not 1 <= int(count) <= 48:
            raise ValueError(f"Unexpected stack or count on line {line}")
        rows.append((line, int(count)))
        seen.add(stack)
    if len(rows) != 104:
        raise ValueError("This composition needs the 104 distinct stacks in final.folded")
    return rows


def height_target(i):
    # Leave space for the name on the left. Cluster the towers around the sun.
    peaks = [(3, 8), (14, 3), (25, 6), (38, 3), (47, 8), (53, 17),
             (60, 24), (65, 41), (67, 36), (76, 16), (87, 26), (94, 31), (103, 12)]
    return max(h / (1 + abs(x - i) ** 1.5) for x, h in peaks) + (i * 29 % 11) / 4


def buildings(rows):
    lots = sorted(range(len(rows)), key=height_target, reverse=True)
    placement = dict(zip(lots, sorted(rows, key=lambda row: -row[1])))
    for lot in range(len(rows)):
        line, count = placement[lot]
        x, h = lot * 12, count * 6
        color = ("#ffe4a0", "#77e4ef", "#ff9985", "#b5acff", "#ffcd88")[line % 5]
        face = ("#112043", "#101632", "#1e2252")[line % 3]
        # A single SVG subpath for each observation, six units per floor.
        windows = "".join(f"M{2 + (line + k) % 2} {-6*k - 5}h6v3h-6Z" for k in range(count))
        antenna = '<use xlink:href="#mast"/>' if count >= 21 else ""
        yield (f'    <g transform="translate({x} 342)" data-line="{line}" data-count="{count}">'
               f'<path fill="{face}" d="M0 0v-{h}h12V0Z"/>'
               f'<path fill="{color}" d="{windows}"/>'
               f'<g transform="translate(0 -{h})"><use xlink:href="#roof"/>{antenna}</g></g>')


def render(art, rows):
    before, middle = art.split(START)
    _, after = middle.split(END)
    return "\n".join([before + START, *buildings(rows), "  " + END + after])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folded", type=Path)
    parser.add_argument("--check", action="store_true", help="check without writing")
    args = parser.parse_args()
    stacks = parse_stacks(args.folded.read_text(encoding="utf-8"))
    original = ART.read_text(encoding="utf-8")
    generated = render(original, stacks)
    if args.check and original != generated:
        raise SystemExit("The skyline does not match the capture.")
    if not args.check:
        ART.write_text(generated, encoding="utf-8")
    print(f"{len(stacks)} stacks, {sum(n for _, n in stacks)} windows")
