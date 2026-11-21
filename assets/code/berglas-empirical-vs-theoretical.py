"""Empirical vs theoretical probability for a fixed-deck "any card at any number" effect.

Model: one deck is shuffled once and never touched again. In every performance a
spectator names a card c (uniform) and another a number k in 1..52 (uniform,
independent of the card). The performance succeeds when the named card really sits
at the named number, i.e. pos[c] == k.

Theory:  P(success) = 52 * (1/52 * 1/52) = 1/52.
Also tracked: one pair fixed in advance (the card that sits at position 25, named
together with the number 25), whose theoretical probability is 1/2704.

Standard library only (Python 3.8+). Prints the table used in the article and writes
the SVG figure.

Usage:  python berglas-empirical-vs-theoretical.py [output.svg]
"""
from __future__ import annotations

import math
import random
import sys
from pathlib import Path

SEED = 2026
N_MAX = 1_000_000
P = 1 / 52                      # theoretical probability of success
P_PAIR = 1 / 2704               # theoretical probability of ONE pair fixed in advance
TABLE_N = [100, 1_000, 10_000, 100_000, 1_000_000]

# Colors: series #2aa898 on surface #1e1e2e (checked for lightness band, chroma and contrast).
SURFACE = "#1e1e2e"
GRID = "#2e2e44"
AXIS = "#3a3a5c"
TXT_MAIN = "#d4d4d4"
TXT_BRIGHT = "#e8e8e8"
TXT_MUTED = "#888899"
SERIES = "#2aa898"
THEORY = "#e8e8e8"
FONT = "'Cascadia Code','Fira Code','JetBrains Mono','Consolas',monospace"


def simulate() -> dict[int, tuple[int, int]]:
    """Return {N: (hits, pair_hits)} at log-spaced checkpoints and at the table rows."""
    rng = random.Random(SEED)
    deck = list(range(52))
    rng.shuffle(deck)
    pos = {c: i + 1 for i, c in enumerate(deck)}
    c0, k0 = deck[24], 25                       # the pair fixed in advance: card at position 25
    checkpoints = sorted({int(round(10 ** (1 + i / 12))) for i in range(61)} | set(TABLE_N))
    hits = pair_hits = 0
    out = {}
    nxt = 0
    for n in range(1, N_MAX + 1):
        c = rng.randrange(52)
        k = rng.randint(1, 52)
        if pos[c] == k:
            hits += 1
        if c == c0 and k == k0:
            pair_hits += 1
        if n == checkpoints[nxt]:
            out[n] = (hits, pair_hits)
            nxt += 1
    return out


def fmt_int(n: int) -> str:
    return f"{n:,}"


def build_svg(data: dict[int, tuple[int, int]], ymax: float) -> str:
    W, H = 720, 400
    x0, x1 = 78, 662
    ytop, ybot = 108, 330

    def X(n: float) -> float:                   # log scale: N = 10 .. 1,000,000
        return x0 + (math.log10(n) - 1) / 5 * (x1 - x0)

    def Y(v: float) -> float:
        return ybot - min(v, ymax) / ymax * (ybot - ytop)

    ns = sorted(data)
    emp = [(n, data[n][0] / n) for n in ns]
    s = []
    a = s.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
      f'aria-labelledby="t d" font-family="{FONT}">')
    a('  <title id="t">Empirical vs theoretical probability of success</title>')
    a('  <desc id="d">Line chart, log scale on the horizontal axis. The share of simulated performances '
      'in which the named card sits at the named number moves widely for small N and settles on the '
      'theoretical value 1/52, about 1.92 percent, as N grows to one million. A band marks three '
      'standard errors around the theoretical value.</desc>')
    a(f'  <rect width="{W}" height="{H}" rx="6" fill="{SURFACE}"/>')
    a(f'  <text x="{x0}" y="30" fill="{TXT_BRIGHT}" font-size="14" font-weight="bold">'
      'Empirical vs theoretical probability of success</text>')
    a(f'  <text x="{x0}" y="48" fill="{TXT_MUTED}" font-size="11">'
      'Share of performances in which the named card sits at the named number</text>')

    # legend (always present for two or more series); text uses text colors, never the data color
    ly = 78
    a(f'  <line x1="{x0}" y1="{ly - 4}" x2="{x0 + 22}" y2="{ly - 4}" stroke="{SERIES}" stroke-width="2" stroke-linecap="round"/>')
    a(f'  <text x="{x0 + 28}" y="{ly}" fill="{TXT_MAIN}" font-size="11">Empirical frequency, one run</text>')
    a(f'  <line x1="312" y1="{ly - 4}" x2="334" y2="{ly - 4}" stroke="{THEORY}" stroke-width="2" stroke-linecap="round"/>')
    a(f'  <text x="340" y="{ly}" fill="{TXT_MAIN}" font-size="11">Theory: 1/52 = 1.92%</text>')
    a(f'  <rect x="498" y="{ly - 9}" width="22" height="10" fill="{TXT_MUTED}" fill-opacity="0.35"/>')
    a(f'  <text x="526" y="{ly}" fill="{TXT_MAIN}" font-size="11">±3 standard errors</text>')

    # horizontal grid (solid hairlines) and y ticks
    step = 2
    t = 0
    while t <= ymax * 100 + 1e-9:
        y = Y(t / 100)
        a(f'  <line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="{GRID if t else AXIS}" stroke-width="1"/>')
        a(f'  <text x="{x0 - 8}" y="{y + 4:.1f}" text-anchor="end" fill="{TXT_MUTED}" font-size="11">{t}%</text>')
        t += step

    # x ticks (powers of ten)
    for e in range(1, 7):
        n = 10 ** e
        x = X(n)
        a(f'  <line x1="{x:.1f}" y1="{ybot}" x2="{x:.1f}" y2="{ybot + 5}" stroke="{TXT_MUTED}" stroke-width="1"/>')
        a(f'  <text x="{x:.1f}" y="{ybot + 20}" text-anchor="middle" fill="{TXT_MUTED}" font-size="11">{fmt_int(n)}</text>')
    a(f'  <text x="{(x0 + x1) / 2:.0f}" y="{ybot + 46}" text-anchor="middle" fill="{TXT_MUTED}" font-size="11">'
      'Number of simulated performances N (log scale)</text>')

    # band of +-3 standard errors around the theory (a wash, neutral color)
    grid_n = [10 ** (1 + 5 * i / 120) for i in range(121)]
    up = [(n, min(P + 3 * math.sqrt(P * (1 - P) / n), ymax)) for n in grid_n]
    lo = [(n, max(P - 3 * math.sqrt(P * (1 - P) / n), 0.0)) for n in grid_n]
    pts = [f"{X(n):.1f},{Y(v):.1f}" for n, v in up] + [f"{X(n):.1f},{Y(v):.1f}" for n, v in reversed(lo)]
    a(f'  <polygon points="{" ".join(pts)}" fill="{TXT_MUTED}" fill-opacity="0.22"/>')

    # theoretical line
    a(f'  <line x1="{x0}" y1="{Y(P):.1f}" x2="{x1}" y2="{Y(P):.1f}" stroke="{THEORY}" stroke-width="2" stroke-linecap="round"/>')

    # empirical series
    line = " ".join(f"{X(n):.1f},{Y(v):.1f}" for n, v in emp)
    a(f'  <polyline points="{line}" fill="none" stroke="{SERIES}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
    ln, lv = emp[-1]
    a(f'  <circle cx="{X(ln):.1f}" cy="{Y(lv):.1f}" r="4.5" fill="{SERIES}" stroke="{SURFACE}" stroke-width="2"/>')

    # direct labels, only on the end point and on the reference
    a(f'  <text x="{x1 - 2}" y="{Y(P) - 10:.1f}" text-anchor="end" fill="{TXT_BRIGHT}" font-size="11">1/52 = 1.923%</text>')
    a(f'  <text x="{x1 - 2}" y="{Y(P) + 22:.1f}" text-anchor="end" fill="{TXT_BRIGHT}" font-size="11">'
      f'N = 1,000,000: {lv * 100:.3f}%</text>')
    a('</svg>')
    return "\n".join(s) + "\n"


def main() -> None:
    out_path = Path(sys.argv[1] if len(sys.argv) > 1 else "berglas-empirical-vs-theoretical.svg")
    data = simulate()
    emp = {n: h / n for n, (h, _) in data.items()}
    ymax = max(6, math.ceil(max(v for n, v in emp.items() if n >= 10) * 100 / 2) * 2)

    svg = build_svg(data, ymax / 100)
    with out_path.open("w", encoding="utf-8", newline="\n") as f:
        f.write(svg)

    outside = [n for n in sorted(data)
               if abs(emp[n] - P) > 3 * math.sqrt(P * (1 - P) / n)]
    print(f"seed={SEED}  ymax={ymax}%  points in the figure={len(data)}  "
          f"outside the 3-standard-error band: {len(outside)} {outside}")
    print("| Performances N | Successes | Observed frequency | Theory (1/52) | Gap (points) | Typical error (points) |")
    for n in TABLE_N:
        h, _ = data[n]
        se = math.sqrt(P * (1 - P) / n) * 100
        print(f"| {fmt_int(n)} | {fmt_int(h)} | {h / n * 100:.3f}% | {P * 100:.3f}% | "
              f"{(h / n - P) * 100:+.3f} | {se:.3f} |")
    hp = data[N_MAX][1]
    print(f"pair fixed in advance at N={fmt_int(N_MAX)}: {hp} hits -> "
          f"{hp / N_MAX * 100:.4f}% (theory {P_PAIR * 100:.4f}%)")


if __name__ == "__main__":
    main()
