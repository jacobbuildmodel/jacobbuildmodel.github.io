#!/usr/bin/env python3
"""tools/phone_cut.py -- make a chart quick to read on a phone, without changing what it shows.

    python tools/phone_cut.py          rewrite the charts named below, in static/figs
    python tools/phone_cut.py --check  exit 1 if one of them still carries its long note inside the drawing

Why (28 December 2026): the four charts of the Singapore dollar page carried 6 to 17 lines of "How to read" inside the
drawing. On a phone those lines were as tall as the evidence, and six labels of the first chart sat on its gridlines. Run it after the
research repository redraws a chart and tools/restyle_figs.py has set its colours; then restyle_figs.py --record.

  1. The long note leaves the drawing. Its words are kept in data/figure_notes.yaml (reading): two lines under the chart,
     the original note in full behind a tap. The <desc> that screen readers get stays whole.
  2. sgd_chart1_split.svg is drawn again as three columns from one zero line, to Jacob's mock-up of 28 December 2026: the
     yen, the ringgit and the Singapore dollar, each against its trading partners. It had six bars, and drew the Singapore
     dollar's 13% twice. The two rates against the Singapore dollar, 49.5% and 5%, are words under the chart (data/figure_notes.yaml).
     sgd_chart1b_monthly.svg, behind the tap, draws the same three indices month by month.
  3. sgd_chart4_rolling.svg: the two lines are named where they run, not in a key above.
  4. One label in each of three other charts moves off the line it sat on (MOVES).
  5. The other charts, for the same faults (30 December 2026): the notes leave four more drawings (NOTES), a key that repeated
     the names beside the lines goes (KEYS), labels start with a capital and a direction is an arrow (WORDS), and on the
     voucher chart the average, which is the answer, is the largest mark.
Except on chart 1, every series, bar, point and axis keeps its coordinates. Standard library only.
"""
import math
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIGS = ROOT / "static" / "figs"
INK, INK2, INK3, RULE = ("var(--fig-ink,#0f1d2e)", "var(--fig-ink-2,#33475c)", "var(--fig-ink-3,#55667a)", "var(--fig-rule,#cfd7e1)")
SUBJ, CTX, SURF = "var(--fig-subject,#0048b1)", "var(--fig-context,#667587)", "var(--fig-surface,#ffffff)"
# Natural-log changes against each currency's own trading partners, January-March 2021 to October-December 2025:
# coe-analysis, sgd/out/tests.csv, keys T2_nx, T3_nx and T2_s.
COLUMNS = (("JPY", "Yen", -0.29419585), ("MYR", "Ringgit", 0.082902229), ("SGD", "Singapore dollar", 0.12337674))


def txt(x, y, body, size=14, fill=INK, anchor="", weight=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}"' + (f' text-anchor="{anchor}"' if anchor else "") + f' font-size="{size}" fill="{fill}"'
            + (f' font-weight="{weight}"' if weight else "") + f">{body}</text>")


def lines_of(x, y, step, size, fill, rows, weight=""):
    return [txt(x, y + step * i, r, size, fill, weight=weight) for i, r in enumerate(rows)]


def split_chart(old):
    """Chart 1, 362 units wide: one unit is one pixel on a 390px phone. Three columns from one zero line, five units to a per cent."""
    style = re.search(r"<style>.*?</style>", old, re.S).group(0)
    pct = {c: 100 * (math.exp(v) - 1) for c, _, v in COLUMNS}
    title = f'The yen fell {-pct["JPY"]:.0f}%. The ringgit rose {pct["MYR"]:.0f}%.'
    desc = "Three columns from one zero line, " + "; ".join(f'{n} {"up" if pct[c] > 0 else "down"} {abs(pct[c]):.0f} per cent' for c, n, _ in COLUMNS) + ". Each is that currency against its trading partners' currencies, BIS broad nominal index, from the average of January to March 2021 to the average of October to December 2025."
    zero, k, w = 180, 5, 76
    s = lines_of(0, 20, 20, 17, INK, [title], "600") + lines_of(0, 44, 19, 14, INK2, ["Each currency against its trading partners\u2019 currencies,", "early 2021 to late 2025"])
    for i, (code, name, _) in enumerate(COLUMNS):
        x, h, up = 24 + 119 * i, abs(pct[code]) * k, pct[code] > 0
        mid = x + w / 2
        s.append(f'<rect x="{x}" y="{zero - h if up else zero:.1f}" width="{w}" height="{h:.1f}" fill="{SUBJ if code == "SGD" else CTX}"/>')
        s.append(txt(mid, zero - h - 10 if up else zero + h + 24, f'{"\u25b2" if up else "\u25bc"} {abs(pct[code]):.0f}%', 20, INK, "middle", "600"))
        a = zero + 22 if up else zero - 28          # the name stands on the side the column does not use
        s += [txt(mid, a, code, 15, INK, "middle", "600"), txt(mid, a + 18, name, 13, INK2, "middle")]
    s.append(f'<line x1="0" x2="362" y1="{zero}" y2="{zero}" stroke="{INK}" stroke-width="1.5"/>')
    h = int(zero - pct["JPY"] * k + 34)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 362 {h}" role="img" aria-labelledby="sgd-chart1-title sgd-chart1-desc" class="fig fig-blue fig-1to1">\n'
            f'<title id="sgd-chart1-title">{title}</title>\n<desc id="sgd-chart1-desc">{desc}</desc>\n{style}\n'
            f'<rect x="0" y="0" width="362" height="{h}" fill="{SURF}"/>\n' + "\n".join(s) + "\n</svg>\n")


def monthly_chart(style):
    """The same three indices month by month. A label is the average of October to December 2025, the end point of the columns."""
    rows = [r.split(",") for r in (ROOT / "tools/figs_data/sgd_neer_monthly.csv").read_text(encoding="utf-8").splitlines()[2:]]
    x0, x1, X = 0, 296, lambda i: 296 * i / (len(rows) - 1)
    Y = lambda v: 78 + (118 - v) * 3.4
    s = lines_of(0, 20, 20, 16, INK, ["Month by month"], "600") + lines_of(0, 42, 19, 14, INK2, ["Early 2021 = 100"])
    s.append(f'<line x1="{x0}" x2="{x1}" y1="{Y(100):.1f}" y2="{Y(100):.1f}" stroke="{RULE}" stroke-width="1"/>')
    for col, code, paint in ((3, "SGD", SUBJ), (2, "MYR", INK2), (1, "JPY", CTX)):
        v = [float(r[col]) for r in rows]
        base = sum(v[:3]) / 3
        ix = [100 * a / base for a in v]
        end = sum(ix[-3:]) / 3
        s.append(f'<polyline fill="none" stroke="{paint}" stroke-width="{3 if code == "SGD" else 2}" stroke-linejoin="round" points="' + " ".join(f"{X(i):.1f},{Y(a):.1f}" for i, a in enumerate(ix)) + '"/>')
        s.append(txt(304, Y(end) + {"SGD": -1, "MYR": 4, "JPY": 5}[code], f"{code} {end:.0f}", 14, paint if code == "SGD" else INK2, weight="600"))
    b = Y(72)
    s.append(txt(0, b + 20, "2021", 13, INK3))
    s.append(txt(x1, b + 20, "2025", 13, INK3, "end"))
    h = int(b + 30)
    title = "The Singapore dollar, the ringgit and the yen against their trading partners' currencies, month by month"
    desc = "Three lines, January 2021 to December 2025, each index set to 100 at the average of January to March 2021. At the average of October to December 2025 the Singapore dollar is at 113, the ringgit at 109 and the yen at 75."
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 362 {h}" role="img" aria-labelledby="sgd-chart1b-title sgd-chart1b-desc" class="fig fig-blue fig-1to1">\n'
            f'<title id="sgd-chart1b-title">{title}</title>\n<desc id="sgd-chart1b-desc">{desc}</desc>\n{style}\n'
            f'<rect x="0" y="0" width="362" height="{h}" fill="{SURF}"/>\n' + "\n".join(s) + "\n</svg>\n")


def drop_note(s, first="How to read"):
    """Cut the run of note lines that starts with these words and shorten the drawing by their height."""
    lines, out, at = s.split("\n"), [], None
    for ln in lines:
        m = re.match(r'<text x="16\.0" y="([\d.]+)" font-size="14" fill="var\(--fig-ink-3,#[0-9a-f]{6}\)">', ln)
        if at is None and m and f">{first}" in ln:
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
                     + "\n" + txt(96, 340, "No rise,", 14, INK, "middle") + "\n" + txt(96, 357, "no share", 14, INK, "middle") + "\n</svg>")


# Labels that sat on a line in three other charts: (file, the label as drawn, the label moved). Only x, y and the anchor change.
MOVES = (
    ("chart2_breakeven_by_start_year.svg", 'x="398.7" y="226.1" text-anchor="end"', 'x="398.7" y="219.1" text-anchor="end"'),
    ("chart2_breakeven_by_start_year.svg", 'x="398.7" y="242.1" text-anchor="end"', 'x="398.7" y="235.1" text-anchor="end"'),
    ("chart1_speed_vs_band.svg", 'x="241.0" y="363.6"', 'x="241.0" y="353.0"'),
    ("cdc_chart1_launches.svg", 'x="258.2" y="307.0" text-anchor="end"', 'x="272.2" y="324.0" text-anchor="middle"'),
)


# Notes of 5 to 12 lines inside four more drawings: (file, the note's first words). They stand under the chart now.
NOTES = (("pwm_chart1_gap.svg", "Each panel is"), ("pwm_chart2_pace.svg", "Blue line:"), ("pwm_chart3_rung.svg", "Each panel is"), ("cdc_chart1_launches.svg", "Filled dots:"))

# Six charts named each line twice, in a key above and again beside the line: (file, the key's drawing, what stays). The key goes.
KEY = '<rect x="8.0" y="{}" width="10" height="10" rx="2"'
KEYS = ("fig3_binding_constraint.svg", "fig2_ehg_crossing.svg", "chart1_hdb_vs_sora.svg")

# Labels (30 December 2026, Jacob's rules: a label starts with a capital; a direction is an arrow; zero has no sign).
WORDS = {
    "indexed.svg": (("premium 387", "Premium 387"), ("quota 162", "Quota 162"), ("up 287%", "\u25b2 287%"), ("up 62%", "\u25b2 62%")),
    "mechanism.svg": (("price", "Price"), ("certificates issued", "Certificates issued"), ("supply 2010", "Supply 2010"), ("supply 2026", "Supply 2026"), ("quota +62%", "Quota +62%"),
                      ("demand 2010", "Demand 2010"), ("demand 2026", "Demand 2026"), ("where the extra certificates", "Where the extra certificates")),
    "decomposition.svg": (("what the extra certificates predict", "What the extra certificates predict"), ("what happened", "What happened"), ("+0%", "0%")),
    "gap_distribution.svg": (("mean +0.61%", "Mean +0.61%"), ("one standard deviation, 7.2% either side", "One standard deviation, 7.2% either side"), ("+0%", "0%")),
    "sgd_chart4_rolling.svg": (("no rise,", "No rise,"),),
    "winrate.svg": (("every year sits inside this band", "Yearly averages sit inside this band"),),
    "fig2-water-supply.svg": (("what the tax alone should add, 0.93%", "What the tax alone should add, 0.93%"), ("water supply price, change into each January", "Water supply price, change into each January")),
    "fig1-signal-vs-noise.svg": (("the whole 2023 tax rise, 0.93%", "The whole 2023 tax rise, 0.93%"), ("each dot is one January, All Items index, 2010 to 2026", "Each dot is one January, All Items index, 2010 to 2026"),
                                 ("month-on-month change into January", "Month-on-month change into January"), ("+0.0%", "0.0%")),
    "fig3-still-prices.svg": (("median excess January move in log points,", "Median excess January move in log points,"), ("+0.0", "0.0")),
    "moto_vs_car.svg": (("motorcycle premiums peak", "Motorcycle premiums peak"), ("cars 155", "Smaller cars 155"), ("bikes 86", "Motorcycles 86"), ("both = 100 in 2022", "Both = 100 in 2022")),
    "fig3_binding_constraint.svg": (("price - grants", "Price less grants"), ("LTV cap", "Loan-to-value cap")),
    "fig2_ehg_crossing.svg": (("9,000 ceiling", "Grant ceiling 9,000"), ("frozen since 2019", "Frozen since 2019"), ("median income", "Median income"), ("crosses 2022.1", "Crosses 2022.1")),
    "chart2_breakeven_by_start_year.svg": (("widest", "Widest"), ("first below zero, every reset", "First below zero, every reset"), ("R2 realised", "Realised"), ("threshold 1.0", "Threshold 1.0")),
    "chart1_hdb_vs_sora.svg": (("flat since 1999", "Flat since 1999"), ("Monthly, 2010-01 to 2026-07.", "Compounded SORA, monthly, 2010-01 to 2026-07.")),
    "chart1_speed_vs_band.svg": (("expressways", "Expressways"), ("arterial roads", "Arterial roads"), ("arterial above the band in 2016", "Arterial above the band in 2016")),
    "chart2_door_fee.svg": (("cheapest 7:", "Cheapest 7:"), ("dearest 7:", "Dearest 7:")),
    "pwm_chart1_gap.svg": (("before", "Before"), ("transition", "Transition"), ("after", "After")),
    "pwm_chart2_pace.svg": (("start", "Start"), ("end", "End")),
    "cdc_chart1_launches.svg": (("usual", "Usual"), ("percentage points above or below usual", "Percentage points above or below usual"),
                                ("Five launches averaged 0.24 points above", "The average stayed under the 0.5 line;"), ("usual, under the 0.5 line", "one launch of five passed it")),
}


def drop_key(n, s):
    """Take the key off a chart whose lines are named where they end."""
    if n in ("indexed.svg", "moto_vs_car.svg"):
        s = re.sub(r'<g font-size="14"><rect x="44" y="14".*?</g>', txt(44, 23, "Both = 100 in 2010", 14, INK3) if n == "indexed.svg" else "", s, count=1, flags=re.S)
    elif n in KEYS and KEY.format("8.0") in s or KEY.format("10.0") in s:
        s = re.sub(r'<rect x="8\.0" y="(?:8|10|28|30)\.0" width="10" height="10" rx="2"[^>]*/>\n<text class="ax" x="24\.0"[^>]*>[^<]*</text>\n?', "", s)
        s = s.replace('viewBox="0 0 480 340"', 'viewBox="0 30 480 310"', 1)
    return s


def average_first(s):
    """The voucher chart: its answer, the average, was one of its smallest marks. Same place, about twice the size; its figure leads the row."""
    old = '<rect x="265.2" y="295.0" width="14" height="14"'
    s = s.replace(old, '<rect x="261.2" y="291.0" width="22" height="22"')
    return re.sub(r'x="272\.2" y="324\.0" text-anchor="middle" font-size="14"', 'x="84.0" y="309.0" font-size="20"', s)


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
        if "chart1" in n:
            (FIGS / "sgd_chart1b_monthly.svg").write_text(monthly_chart(re.search(r"<style>.*?</style>", s, re.S).group(0)), encoding="utf-8", newline="\n")
        print("cut", n)
    for n, a, b in MOVES:
        f = FIGS / n
        s = f.read_text(encoding="utf-8")
        if s.count(a) + s.count(b) != 1 and 'y="309.0" font-size="20"' not in s:
            sys.exit(f"{n}: expected one label at {a}; the chart was redrawn, place the label again")
        f.write_text(s.replace(a, b), encoding="utf-8", newline="\n")
        print("moved a label in", n)
    for n, first in NOTES:
        f = FIGS / n
        f.write_text(drop_note(f.read_text(encoding="utf-8"), first), encoding="utf-8", newline="\n")
    for n, pairs in WORDS.items():
        f = FIGS / n
        s = drop_key(n, f.read_text(encoding="utf-8"))
        for old, new in pairs:
            if f">{old}<" not in s and f">{new}<" not in s:
                sys.exit(f"{n}: no label {old!r}; the chart was redrawn, read its labels again")
            s = s.replace(f">{old}<", f">{new}<")
        f.write_text(average_first(s) if n.startswith("cdc") else s, encoding="utf-8", newline="\n")
        print("labels in", n)
    return 0


if __name__ == "__main__":
    sys.exit(main())
