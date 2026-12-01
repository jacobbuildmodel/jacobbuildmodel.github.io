"""Design ratchet: no new font size, typeface, colour or uppercase rule outside the design system.

Why (1 Dec 2026): the redesign diagnosis found the stylesheets had drifted to 50 font sizes because every change
added a layer and nothing counted. The redesign itself (PR 81) loaded a new system last, on top of the old rules, so
the rendered pages are consistent but the source now holds more values than before (65 sizes, 70 colours at
29f208a). This check keeps the count from growing: a pull request may use the tokens in
assets/css/extended/00-tokens.css and anything already in office/design-system/BASELINE.json, and nothing new.
A pull request that removes old values lowers the baseline with --update, so the numbers only go down.

What it reads: every .css file under assets/css/, and style blocks and style="" attributes in layouts/**/*.html.
What it counts: font-size values, font-family values, hex and rgb() colours, and text-transform: uppercase.
A value written as a token, var(--name), is always allowed; so are inherit, initial, unset, 0, 1em and 100%.

Usage:
  python scripts/design_ratchet.py            # check; exit 1 on anything new, print the counts
  python scripts/design_ratchet.py --update   # rewrite the baseline (only when counts fell or Jacob approved)
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASELINE = ROOT / "office" / "design-system" / "BASELINE.json"
ALWAYS = {"inherit", "initial", "unset", "0", "1em", "100%"}
TOKEN = re.compile(r"^var\(--[a-z0-9-]+\)$")
PROP = {
    "font-size": re.compile(r"font-size\s*:\s*([^;}{\"]+)", re.I),
    "font-family": re.compile(r"font-family\s*:\s*([^;}{\"]+)", re.I),
}
HEX = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b")
RGB = re.compile(r"rgba?\(\s*[0-9.]+\s*,\s*[0-9.]+\s*,\s*[0-9.]+(?:\s*,\s*[0-9.]+)?\s*\)", re.I)
UPPER = re.compile(r"text-transform\s*:\s*uppercase", re.I)
STYLE_BLOCK = re.compile(r"<style[^>]*>(.*?)</style>|style=\"([^\"]*)\"", re.S | re.I)


def norm(v):
    v = re.sub(r"\s+", " ", v.lower().replace("!important", "")).strip()
    return v


def norm_hex(h):
    h = h.lower()
    if len(h) in (4, 5):  # #abc or #abcd -> #aabbcc(dd)
        h = "#" + "".join(c * 2 for c in h[1:])
    return h


def sources():
    for f in sorted((ROOT / "assets" / "css").rglob("*.css")):
        yield f, f.read_text(encoding="utf-8")
    for f in sorted((ROOT / "layouts").rglob("*.html")):
        text = f.read_text(encoding="utf-8")
        parts = [a or b for a, b in STYLE_BLOCK.findall(text)]
        if parts:
            yield f, "\n".join(parts)


def scan():
    found = {"font-size": {}, "font-family": {}, "colour": {}}
    upper = []
    for f, text in sources():
        rel = f.relative_to(ROOT).as_posix()
        text = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)  # comments out, lines kept
        for i, line in enumerate(text.splitlines(), 1):
            for key, rx in PROP.items():
                for m in rx.finditer(line):
                    v = norm(m.group(1))
                    if v and v not in ALWAYS and not TOKEN.match(v):
                        found[key].setdefault(v, f"{rel}:{i}")
            for m in HEX.finditer(line):
                found["colour"].setdefault(norm_hex(m.group(0)), f"{rel}:{i}")
            for m in RGB.finditer(line):
                found["colour"].setdefault(re.sub(r"\s+", "", m.group(0).lower()), f"{rel}:{i}")
            if UPPER.search(line):
                upper.append(f"{rel}:{i}")
    return found, upper


def main():
    found, upper = scan()
    counts = {k: len(v) for k, v in found.items()}
    counts["uppercase rules"] = len(upper)
    if "--update" in sys.argv:
        BASELINE.write_text(json.dumps({
            "note": "Values allowed by scripts/design_ratchet.py. Lower it with --update when a PR removes values; "
                    "a raise needs Jacob's approval named in the PR.",
            "counts": counts,
            "font-size": sorted(found["font-size"]), "font-family": sorted(found["font-family"]),
            "colour": sorted(found["colour"]), "uppercase rules": len(upper)}, indent=1) + "\n", encoding="utf-8", newline="\n")
        print("baseline written:", counts)
        return 0
    base = json.loads(BASELINE.read_text(encoding="utf-8"))
    new = []
    for key in ("font-size", "font-family", "colour"):
        allowed = set(base[key])
        for v, where in sorted(found[key].items()):
            if v not in allowed:
                new.append(f"  new {key}: {v}  ({where})")
    if len(upper) > base["uppercase rules"]:
        new.append(f"  uppercase rules: {len(upper)} (baseline {base['uppercase rules']}): " + ", ".join(upper))
    print("design counts now:", counts)
    print("baseline:         ", base["counts"])
    if new:
        print("\nNew values outside the design system (use a token from assets/css/extended/00-tokens.css,")
        print("or name Jacob's approval in the PR and run --update):")
        print("\n".join(new))
        return 1
    if any(counts[k] < base["counts"][k] for k in counts):
        print("\nCounts fell: run `python scripts/design_ratchet.py --update` in this PR to lower the baseline.")
    print("OK: nothing new outside the design system.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
