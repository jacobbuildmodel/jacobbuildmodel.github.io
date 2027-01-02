#!/usr/bin/env python3
"""tools/restyle_figs.py -- give every chart in static/figs/ the site's colours and face.

    python tools/restyle_figs.py            rewrite static/figs/*.svg in place
    python tools/restyle_figs.py --check    change nothing; exit 1 if a file is not in step,
                                            paints with anything but a --fig- variable, or is
                                            not the drawing recorded in tools/figs_drawings.json
    python tools/restyle_figs.py --record   after a chart was redrawn by its own script on
                                            purpose: record the drawings as they now stand
    python tools/restyle_figs.py --same-drawing OLD.svg NEW.svg
                                            exit 1 unless the two files are the same drawing
                                            (every element, number, coordinate and word equal)
                                            once colours and the style block are set aside

Why (look pass, 26 December 2026): the 24 charts were drawn by ten scripts in three
analysis repositories, each carrying its own copy of a palette that was never the site's
(a blue #2873ce, an orange #c44613, warm greys, the reader's system typeface). The scripts
already paint through CSS variables (--fig-ink, --fig-subject, ...) with a hex fallback, so
the colours can be changed without touching a coordinate. This tool does only that:

  1. the palette rules in each file's <style> are replaced by one block, the same in every
     file: the site's ink, rule and page colours (assets/css/extended/00-tokens.css) and,
     for the series the chart is about, the colour of the project's theme
     (data/projects.yaml: the theme of the page whose text names the figure);
  2. every "var(--fig-x, #old)" fallback takes the new value, and a bare old hex becomes the
     variable it stood for;
  3. the older variable names of two charts (--series-1, --grid, ...) become the --fig- names;
  4. a page whose charts name their own colour in words keeps it (see SAYS_BLUE below);
  5. the root <svg> gets class "fig", and the file's own class rules are scoped under it,
     so the file can be set inline in a page (layouts/partials/inline_figs.html). Inline, the
     page's own tokens take over (zz-system.css): the chart follows the theme toggle and is
     set in the site's Inter. As a separate file it carries the same values as hex.

No number, label, coordinate or axis is read or changed; --same-drawing proves it for a
pair of files. The colours are read from 00-tokens.css, so there is one copy of each.
A hex this tool does not know stops it: a new chart's colours are mapped here, not guessed.
So does any paint that is not a --fig- variable: a colour by name ("red"), a short hex, rgb().

The check also guards the drawings (checker's ruling, 27 December 2026: a changed number passed).
tools/figs_drawings.json holds, for each chart, the SHA-256 of its drawing: the file with
colours, the style block and the root's class set aside, so every number, coordinate, word,
description and the role of every paint is in it. --check fails when a chart's drawing is not
the recorded one. A chart that was meant to change is recorded again with --record, and the
changed line in that file shows in the pull request for Jacob to see.
Pure standard library.
"""
import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIGS = ROOT / "static" / "figs"
RECORD = ROOT / "tools" / "figs_drawings.json"
# every place a colour can be given, as an attribute or a declaration, and what may stand there
PAINT = re.compile(r"(?<![\w-])(fill|stroke|color|stop-color|flood-color|lighting-color)\s*(?:=\s*\"([^\"]*)\"|:\s*([^;}\"]+))")
PAINT_OK = re.compile(r"(none|currentColor|transparent|inherit|url\(#[\w-]+\)|var\(--fig-[a-z0-9-]+,#[0-9a-f]{6}\))$")
TOKENS = ROOT / "assets" / "css" / "extended" / "00-tokens.css"
THEMES = {"Transport": "transport", "Housing": "housing", "Prices and tax": "prices",
          "Work and pay": "work", "Exchange rate": "fx"}   # as layouts/partials/topic_of.html

# variable -> the site token it takes (light, dark are read from 00-tokens.css)
ROLE = {"--fig-ink": "--ink", "--fig-ink-2": "--ink-2", "--fig-ink-3": "--ink-3", "--fig-rule": "--line",
        "--fig-surface": "--paper", "--fig-subject-2": "--ink-2"}
# --fig-subject is the theme's colour; --fig-context is --ink-3 mixed 90:10 with the page
# (three charts set labels in it, so it keeps 4.7:1 on the page; a little lighter than the muted text).
CONTEXT_MIX = 0.90
ORDER = ["--fig-ink", "--fig-ink-2", "--fig-ink-3", "--fig-rule", "--fig-surface", "--fig-subject",
         "--fig-subject-2", "--fig-context"]
RENAME = {"--surface-1": "--fig-surface", "--text-primary": "--fig-ink", "--text-secondary": "--fig-ink-2",
          "--grid": "--fig-rule", "--series-1": "--fig-subject", "--series-2": "--fig-subject-2"}
# bare hex values the old scripts wrote beside their classes -> the variable they stood for
OLD_HEX = {"#0b0b0b": "--fig-ink", "#52514e": "--fig-ink-2", "#717171": "--fig-ink-3",
           "#e2e1dd": "--fig-rule", "#e4e3df": "--fig-rule", "#fcfcfa": "--fig-surface", "#fcfcfb": "--fig-surface",
           "#2873ce": "--fig-subject", "#2a78d6": "--fig-subject", "#c44613": "--fig-subject-2",
           "#eb6834": "--fig-subject-2", "#707379": "--fig-context"}
# Four charts name their own colour in their words ("Blue line: pay at ...", "the Singapore dollar
# is in blue"). A chart's words are not this tool's to change, so every chart of a page where one
# chart says "blue" keeps a blue subject: the blue of the Transport theme, the site's one data blue.
# Their root carries class "fig-blue" so the page's stylesheet does the same when they are inline.
# When those sentences are reworded in the analysis repositories, this rule finds nothing and the
# two projects' charts take their themes' colours.
SAYS_BLUE = "transport"
FONT = "Inter,ui-sans-serif,system-ui,-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif"
HEX = re.compile(r"#[0-9a-fA-F]{6}\b")
STYLE = re.compile(r"<style>(.*?)</style>", re.S)


def tokens():
    """{'light': {name: hex}, 'dark': {name: hex}} from 00-tokens.css."""
    css = re.sub(r"/\*.*?\*/", "", TOKENS.read_text(encoding="utf-8"), flags=re.S)
    light = dict(re.findall(r"(--[a-z0-9-]+):\s*(#[0-9a-fA-F]{6})\b", re.search(r":root\s*\{(.*?)\}", css, re.S).group(1)))
    dark = dict(re.findall(r"(--[a-z0-9-]+):\s*(#[0-9a-fA-F]{6})\b",
                           re.search(r':root\[data-theme="dark"\]\s*\{(.*?)\}', css, re.S).group(1)))
    return {"light": light, "dark": {**light, **dark}}


def mix(a, b, share):
    """share of a, the rest b, in sRGB bytes (a flat tint; close enough for a context grey)."""
    pa, pb = [int(a[i:i + 2], 16) for i in (1, 3, 5)], [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(x * share + y * (1 - share)) for x, y in zip(pa, pb))


def palette(topic, blue=False):
    tk, out = tokens(), {}
    for mode in ("light", "dark"):
        t = tk[mode]
        p = {var: t[tok].lower() for var, tok in ROLE.items()}
        p["--fig-subject"] = t[f"--topic-{SAYS_BLUE if blue else topic}"].lower()
        p["--fig-context"] = mix(t["--ink-3"], t["--paper"], CONTEXT_MIX)
        out[mode] = p
    return out


def topics():
    """{figure file name: (theme's short name, page)}: the page whose text names the figure."""
    rows = re.findall(r"^  - path:\s*(\S+)\s*\n(?:\s*#.*\n)*\s+theme:\s*(.+?)\s*$",
                      (ROOT / "data" / "projects.yaml").read_text(encoding="utf-8"), re.M)
    theme = {path.rstrip("/"): THEMES[name] for path, name in rows}
    if len(theme) != len(re.findall(r"^  - path:", (ROOT / "data" / "projects.yaml").read_text(encoding="utf-8"), re.M)):
        raise SystemExit("data/projects.yaml: a row's theme could not be read")
    out = {}
    for md in sorted((ROOT / "content").glob("*/*.md")):
        page = f"/{md.parent.name}/{md.stem}"
        for name in re.findall(r"/figs/([A-Za-z0-9_.-]+\.svg)", md.read_text(encoding="utf-8")):
            if page not in theme:
                continue                                # a draft or lab page: not a project
            if out.setdefault(name, (theme[page], page)) != (theme[page], page):
                raise SystemExit(f"{name}: used by two pages")
    # a chart behind a tap is named in data/figure_notes.yaml (chart:), under its page, not in the page's text
    section = page = ""
    for ln in (ROOT / "data" / "figure_notes.yaml").read_text(encoding="utf-8").splitlines():
        if m := re.match(r"([a-z]+):\s*$", ln):
            section = m.group(1)
        elif m := re.match(r'  "([\w-]+)":\s*$', ln):
            page = f"/{section}/{m.group(1)}"
        elif m := re.match(r'\s+chart: "/figs/([A-Za-z0-9_.-]+\.svg)"', ln):
            out[m.group(1)] = (theme[page], page)
    return out


def block(pal):
    decl = lambda p: "".join(f"{k}:{p[k]};" for k in ORDER)
    return (f".fig{{{decl(pal['light'])}}}"
            f"@media (prefers-color-scheme: dark){{.fig{{{decl(pal['dark'])}}}}}"
            f".fig text{{font-family:{FONT};}}")


def rules(css):
    """Top-level rules of a small stylesheet: [(prelude, body)], bodies may hold nested rules."""
    out, i, n = [], 0, len(css)
    while i < n:
        j = css.find("{", i)
        if j < 0:
            break
        depth, k = 1, j + 1
        while depth and k < n:
            depth += {"{": 1, "}": -1}.get(css[k], 0)
            k += 1
        out.append((css[i:j].strip(), css[j + 1:k - 1].strip()))
        i = k
    return out


def restyle(text, pal, blue=False):
    for old, new in RENAME.items():
        text = re.sub(re.escape(old) + r"\b", new, text)
    m = STYLE.search(text)
    if not m or len(STYLE.findall(text)) != 1:
        raise SystemExit("expected exactly one <style> block")
    kept = []
    for prelude, body in rules(m.group(1)):
        if prelude.startswith("@media"):
            continue                                    # the old dark palette
        decls = [d.strip() for d in body.split(";") if d.strip()]
        if all(d.startswith("--") for d in decls) or all(d.startswith("font-family") for d in decls):
            continue                                    # the old light palette, the old face
        sels = [s.strip() for s in prelude.split(",")]
        kept.append(",".join(s if s.startswith(".fig") else ".fig " + s for s in sels) + "{" + ";".join(decls) + "}")
    text = text[:m.start()] + "<style>" + block(pal) + "".join(kept) + "</style>" + text[m.end():]
    light = pal["light"]
    text = re.sub(r"var\(\s*(--fig-[a-z0-9-]+)\s*,\s*#[0-9a-fA-F]{3,6}\s*\)",
                  lambda g: f"var({g.group(1)},{light[g.group(1)]})", text)

    def bare(g):
        h = g.group(0).lower()
        return f"var({OLD_HEX[h]},{light[OLD_HEX[h]]})" if h in OLD_HEX else g.group(0)
    # a bare hex becomes the variable with its fallback, so a later change of palette finds it by name
    head, body = text[:text.index("</style>")], text[text.index("</style>"):]
    text = head + re.sub(r"(?<![,(])#[0-9a-fA-F]{6}\b", bare, body)
    known = set(pal["light"].values()) | set(pal["dark"].values())
    stray = sorted({h.lower() for h in HEX.findall(text)} - known)
    if stray:
        raise SystemExit(f"colours this tool does not know: {stray}")
    after = text[text.index("</style>"):] + "".join(kept)
    odd = sorted({f"{g.group(1)}: {(g.group(2) if g.group(2) is not None else g.group(3)).strip()}" for g in PAINT.finditer(after)
                  if not PAINT_OK.match((g.group(2) if g.group(2) is not None else g.group(3)).strip())})
    if odd:
        raise SystemExit(f"paints that are not a --fig- variable: {odd}")
    tag = re.search(r"<svg\b[^>]*>", text)
    root = tag.group(0)
    m = re.search(r'\sclass="([^"]*)"', root)
    names = [c for c in (m.group(1).split() if m else []) if c not in ("fig", "fig-blue")]
    names = ["fig"] + (["fig-blue"] if blue else []) + names
    root = (root[:m.start()] + root[m.end():]) if m else root
    root = root[:-1] + ' class="%s">' % " ".join(names)
    return text[:tag.start()] + root + text[tag.end():]


def drawing(text):
    """A file with colours, the style block and the root's class set aside: what is left is the
    drawing. Each paint keeps the name of its variable, so a swapped role would still show."""
    for old, new in RENAME.items():
        text = re.sub(re.escape(old) + r"\b", new, text)
    text = STYLE.sub("<style/>", text)
    text = re.sub(r"var\(\s*(--fig-[a-z0-9-]+)\s*,\s*#[0-9a-fA-F]{3,6}\s*\)", r"var(\1)", text)
    text = HEX.sub(lambda g: f"var({OLD_HEX[g.group(0).lower()]})" if g.group(0).lower() in OLD_HEX else "#", text)
    text = re.sub(r'(<svg\b[^>]*?)\s+class="[^"]*"', r"\1", text, count=1)
    return text


def main(argv):
    if argv[:1] == ["--same-drawing"]:
        a, b = (pathlib.Path(p).read_text(encoding="utf-8") for p in argv[1:3])
        same = drawing(a) == drawing(b)
        print("same drawing" if same else "DIFFERENT drawing", argv[1], argv[2])
        return 0 if same else 1
    check, record, topic, bad = "--check" in argv, "--record" in argv, topics(), 0
    recorded = json.loads(RECORD.read_text(encoding="utf-8")) if RECORD.exists() else {}
    now, changed = {}, 0
    files = sorted(FIGS.glob("*.svg"))
    for f in files:
        if f.name not in topic:
            raise SystemExit(f"{f.name}: no project page names this figure")
    words = lambda f: re.sub(r"<style>.*?</style>", "", f.read_text(encoding="utf-8"), flags=re.S)
    blue_pages = {topic[f.name][1] for f in files if re.search(r"\bblue\b", words(f), re.I)}
    for f in files:
        theme, page = topic[f.name]
        blue = page in blue_pages
        old = f.read_text(encoding="utf-8")
        new = restyle(old, palette(theme, blue), blue)
        if drawing(old) != drawing(new):
            raise SystemExit(f"{f.name}: the drawing itself would change; stopped")
        if new != old:
            bad += 1
            if not check:
                f.write_text(new, encoding="utf-8", newline="\n")
        now[f.name] = hashlib.sha256(drawing(new).encode("utf-8")).hexdigest()
        moved = (not record) and recorded.get(f.name) != now[f.name]
        changed += moved
        print(f"{f.name}: {theme}{' (blue: its page names the colour)' if blue else ''}"
              f"{'' if new == old else (' NOT IN STEP' if check else ' rewritten')}"
              f"{' DRAWING IS NOT THE RECORDED ONE' if moved else ''}")
    gone = sorted(set(recorded) - set(now)) if not record else []
    for name in gone:
        print(f"{name}: recorded in {RECORD.name}, not in static/figs")
    if record:
        RECORD.write_text(json.dumps(now, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
        print(f"recorded {len(now)} drawings in {RECORD.name}")
        return 0
    return 1 if ((check and bad) or changed or gone) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
