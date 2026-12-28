#!/usr/bin/env python3
"""tools/phone_cut.py -- make a chart quick to read on a phone, without changing what it shows.

    python tools/phone_cut.py          rewrite the charts named below, in static/figs
    python tools/phone_cut.py --check  exit 1 if one of them still carries its long note inside the drawing

Why (28 December 2026): the four charts of the Singapore dollar page carried 6 to 17 lines of "How to read" inside the
drawing. On a phone those lines were as tall as the evidence, and six labels of the first chart sat on its gridlines. Run it after the
research repository redraws a chart and tools/restyle_figs.py has set its colours; then restyle_figs.py --record.

  1. The long note leaves the drawing. Its words are kept in data/figure_notes.yaml (reading): two lines under the chart,
     the original note in full behind a tap. The <desc> that screen readers get stays whole.
  2. sgd_chart1_split.svg is drawn again: each bar is named in full above itself and its value stands at the end of that
     line, so nothing has to be looked up and no label can meet a line. Same six numbers.
  3. sgd_chart4_rolling.svg: the two lines are named where they run, not in a key above.
  4. One label in each of three other charts moves off the line it sat on (MOVES).
Every series, bar, point and axis of charts 2, 3 and 4 keeps its coordinates. Standard library only.
"""
import math
import pathlib
import re
import sys

FIGS = pathlib.Path(__file__).resolve().parent.parent / "static" / "figs"
INK, INK2, INK3, RULE = ("var(--fig-ink,#0f1d2e)", "var(--fig-ink-2,#33475c)", "var(--fig-ink-3,#55667a)", "var(--fig-rule,#cfd7e1)")
SUBJ, CTX, SURF = "var(--fig-subject,#0048b1)", "var(--fig-context,#667587)", "var(--fig-surface,#ffffff)"
# Natural-log changes, January-March 2021 to October-December 2025: coe-analysis, sgd/out/tests.csv, keys T2_s, T2_nx, T2_b, T3_s, T3_nx, T3_b.
SPLIT = (("The yen", "yen", (0.12337674, -0.29419585, 0.40183494)), ("The ringgit", "ringgit", (0.12337674, 0.082902229, 0.048599834)))


def txt(x, y, body, size=14, fill=INK, anchor="", weight=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}"' + (f' text-anchor="{anchor}"' if anchor else "") + f' font-size="{size}" fill="{fill}"'
            + (f' font-weight="{weight}"' if weight else "") + f">{body}</text>")


def split_chart(old):
    """Chart 1, drawn at 362 units wide: one unit is one pixel on a 390px phone."""
    head = old[:old.index("</style>") + 8]
    pct = [100 * (math.exp(v) - 1) for _, _, vs in SPLIT for v in vs]
    left, right, lo, hi = 0.0, 362.0, min(pct), max(pct)
    X = lambda v: left + (right - left) * (v - lo) / (hi - lo)
    s, y = [], 20
    for line in ("Yen: mostly the yen falling against its", "trading partners. Ringgit: mostly the",
                 "Singapore dollar rising against its trading", "partners."):
        s.append(txt(0, y, line, 16, weight="600"))
        y += 21
    y += 8
    for name, cur, logs in SPLIT:
        s.append(f'<line x1="0" x2="362" y1="{y}" y2="{y}" stroke="{RULE}" stroke-width="1"/>')
        y += 25
        s.append(txt(0, y, name, 16, weight="600"))
        y += 9
        for i, v in enumerate(logs):
            p = 100 * (math.exp(v) - 1)
            what = ("Singapore dollar, against all its partners", f"{cur.capitalize()}, against all its partners", f"Singapore dollar, against the {cur}")[i]
            mag = f"{abs(p):.1f}".removesuffix(".0") if i == 2 else f"{abs(p):.0f}"
            s.append(txt(0, y + 15, what, 14, INK2))
            s.append(txt(362, y + 15, f'{"up" if p >= 0 else "down"} {mag}%', 14, anchor="end", weight="600"))
            a, b = sorted((X(0), X(p)))
            if i < 2:
                s.append(f'<rect x="{a:.1f}" y="{y + 22}" width="{b - a:.1f}" height="12" fill="{(SUBJ, CTX)[i]}"/>')
            else:
                s.append(f'<rect x="{a + .75:.1f}" y="{y + 22.75}" width="{b - a - 1.5:.1f}" height="10.5" fill="{SURF}" stroke="{INK}" stroke-width="1.5"/>')
            s.append(f'<line x1="{X(0):.1f}" x2="{X(0):.1f}" y1="{y + 19}" y2="{y + 37}" stroke="{INK3}" stroke-width="1"/>')
            y += 43
        y += 9
    head = re.sub(r'viewBox="[^"]*"', f'viewBox="0 0 362 {y}"', head, count=1)
    head = head.replace('class="fig fig-blue"', 'class="fig fig-blue fig-1to1"')
    for a, b in ((' Blue, "Singapore dollar vs all": the', ' Blue: the'), (' Grey, "yen vs all" or "ringgit vs all": the', ' Grey: the'),
                 (' Outlined, "Singapore dollar vs yen" or "vs ringgit": the', ' Outlined: the'), ('neither "vs all" move explains', 'neither of the first two moves explains')):
        assert a in head or 'fig-1to1' in old, a
        head = head.replace(a, b)
    return head + f'\n<rect x="0" y="0" width="362" height="{y}" fill="{SURF}"/>\n' + "\n".join(s) + "\n</svg>\n"


def drop_note(s):
    """Cut the run of note lines that starts at "How to read" and shorten the drawing by their height."""
    lines, out, at = s.split("\n"), [], None
    for ln in lines:
        m = re.match(r'<text x="16\.0" y="([\d.]+)" font-size="14" fill="var\(--fig-ink-3,#[0-9a-f]{6}\)">', ln)
        if at is None and m and ">How to read" in ln:
            at = float(m.group(1))
        if at is None or not m:
            out.append(ln)
    if at is None:
        return s
    w, h = re.search(r'viewBox="0 0 (\d+) (\d+)"', s).groups()
    new = int(at - 14)
    return "\n".join(out).replace(f'viewBox="0 0 {w} {h}"', f'viewBox="0 0 {w} {new}"', 1).replace(f'width="{w}" height="{h}"', f'width="{w}" height="{new}"', 1)


def name_lines(s):
    """Chart 4: take away the key and name each line beside it."""
    key = [ln for ln in s.split("\n") if re.search(r'y1?="1(18|19|23)(\.\d)?"', ln) and ("<text" in ln or "<line" in ln)]
    for ln in key:
        s = s.replace(ln + "\n", "")
    return s.replace("</svg>", txt(16, 123, "Share of the Singapore dollar's rise against the yen, per cent", 14, INK3) + "\n" + txt(456, 189, "Yen's fall", 14, INK2, "end", "600") + "\n" + txt(456, 326, "Singapore dollar's rise", 14, SUBJ, "end", "600")
                     + "\n" + txt(96, 340, "no rise,", 14, INK, "middle") + "\n" + txt(96, 357, "no share", 14, INK, "middle") + "\n</svg>")


# Labels that sat on a line in three other charts: (file, the label as drawn, the label moved). Only x, y and the anchor change.
MOVES = (
    ("chart2_breakeven_by_start_year.svg", 'x="398.7" y="226.1" text-anchor="end"', 'x="398.7" y="219.1" text-anchor="end"'),
    ("chart2_breakeven_by_start_year.svg", 'x="398.7" y="242.1" text-anchor="end"', 'x="398.7" y="235.1" text-anchor="end"'),
    ("chart1_speed_vs_band.svg", 'x="241.0" y="363.6"', 'x="241.0" y="353.0"'),
    ("cdc_chart1_launches.svg", 'x="258.2" y="307.0" text-anchor="end"', 'x="272.2" y="324.0" text-anchor="middle"'),
)


def main():
    names = ("sgd_chart1_split.svg", "sgd_chart2_steady.svg", "sgd_chart3_path.svg", "sgd_chart4_rolling.svg")
    if "--check" in sys.argv:
        bad = [n for n in names if ">How to read" in (FIGS / n).read_text(encoding="utf-8").split("</desc>")[1]]
        print("FAIL: the long note is inside " + ", ".join(bad) if bad else "OK: no long note inside the drawings")
        return 1 if bad else 0
    for n in names:
        f = FIGS / n
        s = f.read_text(encoding="utf-8")
        had = ">How to read" in s.split("</desc>")[1]
        s = split_chart(s) if "chart1" in n else drop_note(s)
        if "chart4" in n and had:
            s = name_lines(s)
        f.write_text(s, encoding="utf-8", newline="\n")
        print("cut", n)
    for n, a, b in MOVES:
        f = FIGS / n
        s = f.read_text(encoding="utf-8")
        if s.count(a) + s.count(b) != 1:
            sys.exit(f"{n}: expected one label at {a}; the chart was redrawn, place the label again")
        f.write_text(s.replace(a, b), encoding="utf-8", newline="\n")
        print("moved a label in", n)
    return 0


if __name__ == "__main__":
    sys.exit(main())
