"""Reproduce the profile's retrieval example using Python 3.9+.

From the root of github.com/cnu1812/cnu1812, try these two cases.

    python3 lab/retrieval.py 503   # high-scoring title with the wrong code
    python3 lab/retrieval.py 504   # no exact match

The alert supplies the status as a structured field. The baseline compares
word counts in titles alone. Compare a score cutoff with a metadata filter.

Run the regression tests with python3 -m doctest lab/retrieval.py.

>>> [r.status for score, r in rank(503) if score >= 0.8]
[502]
>>> [r.status for score, r in rank(503, exact=True)]
[503]
>>> rank(504, exact=True)
[]
>>> [r.status for score, r in rank(502, exact=True)]
[502]
"""

import argparse
import math
import re
from collections import Counter
from dataclasses import dataclass
from html import escape
from pathlib import Path


@dataclass(frozen=True)
class Runbook:
    status: int
    title: str


RUNBOOKS = (
    Runbook(502, "Checkout API returns HTTP 502 after deploy"),
    Runbook(503, "HTTP 503 · Checkout service unavailable"),
)


def cosine(query: str, title: str) -> float:
    """Compare term frequencies, keeping numeric tokens intact."""
    a, b = (Counter(re.findall(r"\w+", text.lower())) for text in (query, title))
    dot = sum(count * b[word] for word, count in a.items())
    norm = math.hypot(*a.values()) * math.hypot(*b.values())
    return dot / norm if norm else 0.0


def rank(status: int, exact: bool = False) -> list[tuple[float, Runbook]]:
    query = f"Checkout API returns HTTP {status} after deploy"
    candidates = [book for book in RUNBOOKS if not exact or book.status == status]
    scores = [(cosine(query, book.title), book) for book in candidates]
    return sorted(scores, key=lambda pair: pair[0], reverse=True)


def render_card() -> str:
    """Draw the unfiltered ranking for the example in the profile."""
    rows = []
    for i, (score, book) in enumerate(rank(503)):
        color = ("#8be8ff", "#c6b7ff")[i]
        rows.append(f'''  <g transform="translate(28 {86 + 59 * i})">
    <rect width="36" height="36" rx="8" y="-18" fill="{color}" fill-opacity=".13"/>
    <text class="mono" x="11" y="7" fill="{color}">{i + 1}</text>
    <text x="54" y="7" fill="#eef5ff">{escape(book.title)}</text>
    <rect x="530" y="-7" width="155" height="14" rx="3" fill="#25334a"/>
    <rect x="530" y="-7" width="{155 * score:.2f}" height="14" rx="3" fill="{color}"/>
    <text class="mono" x="764" y="7" text-anchor="end" fill="{color}">{score:.3f}</text>
  </g>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="820" height="192" viewBox="0 0 820 192" role="img" aria-labelledby="title">
  <title id="title">Runbooks ranked by cosine similarity of word counts for HTTP 503</title>
  <style>
    text {{font: 21px Arial, Helvetica, sans-serif}}
    .mono {{font: bold 21px 'SFMono-Regular', Consolas, 'Liberation Mono', monospace}}
    .label {{font: bold 16px 'SFMono-Regular', Consolas, 'Liberation Mono', monospace; letter-spacing: 2px}}
  </style>
  <rect width="820" height="192" rx="14" fill="#0c1525"/>
  <path d="M28 54H792M28 116H792" stroke="#26364e"/>
  <g fill="#9aafc9">
    <path d="M29 24l7 6-7 6m11 0h9" fill="none" stroke="#7dffdf" stroke-width="2.5"/>
    <text x="67" y="36" class="label">RUNBOOK TITLE</text>
    <text x="558" y="36" class="label">COSINE SIMILARITY</text>
  </g>
{chr(10).join(rows)}
</svg>
'''


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("status", type=int, default=503, nargs="?", help="HTTP status to look up")
    parser.add_argument("--render", action="store_true", help="rebuild the profile SVG for HTTP 503")
    args = parser.parse_args()
    if not 100 <= args.status <= 599:
        parser.error("expected an HTTP status code from 100 to 599")
    scores = rank(args.status)
    comparisons = (
        ("Word counts only", scores),
        ("Minimum score of 0.80", [pair for pair in scores if pair[0] >= 0.8]),
        ("Exact status required", rank(args.status, exact=True)),
    )
    for label, results in comparisons:
        print(label)
        for similarity, runbook in results:
            print(f"  {similarity:.3f}  {runbook.title}")
        if not results:
            print(f"  No match for HTTP {args.status}. Ask for more evidence.")
    if args.render:
        output = Path(__file__).resolve().parents[1] / "assets" / "retrieval.svg"
        output.write_text(render_card(), encoding="utf-8")
