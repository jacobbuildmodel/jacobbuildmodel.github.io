#!/usr/bin/env python3
"""
design_limits.py -- measures the built site against five limits that a source check cannot see.

Why (28 December 2026): scripts/design_ratchet.py reads the source, so it cannot tell that a chart label is 7px on a
phone or that a link is 19px tall. This opens every built page at 390px and counts what a reader gets. The counts may
fall, never rise. The full standard is office/design-system/ANTI_SLOP.md.

Usage:
    hugo --gc --minify -d /tmp/site --baseURL http://localhost:1316/
    python tools/design_limits.py --root /tmp/site            # check; exit 1 if any count rose
    python tools/design_limits.py --root /tmp/site --update   # lower the baseline after a fix
    python tools/design_limits.py --root /tmp/site --list     # also name what was counted

Needs Playwright with Chromium, like tools/screenshot.py. Not run in CI: run it before a layout pull request.
Requests to other hosts are blocked, so the analytics script is not counted.
"""
import argparse
import functools
import gzip
import http.server
import io
import json
import pathlib
import sys
import threading

BASELINE = pathlib.Path(__file__).resolve().parent.parent / "office" / "design-system" / "LIMITS.json"
NAMES = {
    "small_html_text": "text under 12px",
    "small_chart_text": "chart labels under 11px as drawn",
    "small_targets": "stand-alone links and buttons under 24px",
    "type_sizes_over": "pages with too many text sizes (landing 8, article 12)",
    "pages_over_200kb": "pages over 200 KB on first load, compressed as sent",
}
JS = r"""() => {
  const shown = e => { const r = e.getBoundingClientRect(), c = getComputedStyle(e);
    return r.width > 1 && r.height > 1 && c.visibility !== 'hidden' && c.display !== 'none' };
  const small = [], chart = [], tap = [], sizes = new Set(), seen = new Set();
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) { const t = w.currentNode.nodeValue.trim(), e = w.currentNode.parentElement;
    if (!t || !e || seen.has(e) || e.closest('svg,script,style,noscript') || !shown(e)) continue; seen.add(e);
    const f = Math.round(parseFloat(getComputedStyle(e).fontSize) * 10) / 10; sizes.add(f); if (f < 12) small.push(f + 'px ' + t.slice(0, 40)) }
  document.querySelectorAll('svg text').forEach(t => { if (!t.getBoundingClientRect().width) return; const s = t.ownerSVGElement, v = s.viewBox.baseVal;
    const px = parseFloat(getComputedStyle(t).fontSize) * (v && v.width ? s.getBoundingClientRect().width / v.width : 1);
    if (px < 11) chart.push(px.toFixed(1) + 'px ' + t.textContent.trim().slice(0, 40)) });
  document.querySelectorAll('a[href],button,summary').forEach(a => { if (!shown(a)) return; const r = a.getBoundingClientRect();
    if (getComputedStyle(a).display === 'inline' && a.closest('p,li,td,figcaption,blockquote')) return;
    if (r.height < 24 || r.width < 24) tap.push(Math.round(r.width) + 'x' + Math.round(r.height) + ' ' + a.textContent.trim().slice(0, 40)) });
  return { small, chart, tap, sizes: sizes.size, article: !!document.querySelector('article') } }"""


class Quiet(http.server.SimpleHTTPRequestHandler):
    """Sends text compressed, as GitHub Pages does, so page weight is what a reader downloads (28 December 2026).
    Counted uncompressed, the corrections log went over the limit for listing one more correction."""

    def send_head(self):
        f = pathlib.Path(self.translate_path(self.path))
        f = f / "index.html" if f.is_dir() else f
        if f.suffix not in (".html", ".css", ".js", ".svg", ".json", ".xml", ".txt") or not f.is_file():
            return super().send_head()
        body = gzip.compress(f.read_bytes(), 6)
        self.send_response(200)
        self.send_header("Content-Type", self.guess_type(str(f)))
        self.send_header("Content-Encoding", "gzip")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        return io.BytesIO(body)

    def log_message(self, *args):
        pass


def pages(root):
    for f in sorted(root.rglob("index.html")):
        if "http-equiv=refresh" in f.read_text(encoding="utf-8", errors="ignore")[:800]:
            continue
        rel = f.parent.relative_to(root).as_posix()
        yield "/" if rel == "." else f"/{rel}/"


def measure(root, port):
    from playwright.sync_api import sync_playwright
    server = http.server.ThreadingHTTPServer(("localhost", port), functools.partial(Quiet, directory=str(root)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    found, n, heaviest = {k: [] for k in NAMES}, 0, (0, "")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 390, "height": 844}, color_scheme="light")
        ctx.route("**/*", lambda r: r.continue_() if "localhost" in r.request.url else r.abort())
        for path in pages(root):
            n += 1
            page, sizes = ctx.new_page(), []
            page.on("requestfinished", lambda r, s=sizes: s.append(r.sizes()["responseBodySize"]))
            page.goto(f"http://localhost:{port}{path}", wait_until="load")
            m = page.evaluate(JS)
            page.wait_for_timeout(50)
            for key, items in (("small_html_text", m["small"]), ("small_chart_text", m["chart"]), ("small_targets", m["tap"])):
                found[key] += [f"{path} {i}" for i in items]
            if m["sizes"] > (12 if m["article"] else 8):
                found["type_sizes_over"].append(f"{path} {m['sizes']} sizes")
            heaviest = max(heaviest, (sum(sizes) // 1024, path))
            if sum(sizes) > 200 * 1024:
                found["pages_over_200kb"].append(f"{path} {sum(sizes) // 1024} KB")
            page.close()
        browser.close()
    server.shutdown()
    print(f"heaviest page: {heaviest[1]} {heaviest[0]} KB as sent")
    return found, n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", required=True, type=pathlib.Path)
    ap.add_argument("--port", type=int, default=1316)
    ap.add_argument("--update", action="store_true")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    if not (a.root / "index.html").is_file():
        sys.exit(f"no built site at {a.root}: build it first")
    found, n = measure(a.root, a.port)
    now = {k: len(v) for k, v in found.items()}
    base = json.loads(BASELINE.read_text(encoding="utf-8")) if BASELINE.is_file() else None
    if base is None and not a.update:
        sys.exit(f"{BASELINE} is missing: run with --update once")
    if base is not None and set(base) != set(NAMES) and not a.update:
        # A renamed limit once had no baseline here, so it was printed and never enforced (28 December 2026).
        sys.exit(f"{BASELINE.name} and this tool name different limits: {sorted(set(base) ^ set(NAMES))}. An unmatched limit is not checked.")
    rose = []
    print(f"{n} pages at 390px")
    for k, label in NAMES.items():
        was = base.get(k) if base else None
        print(f"  {now[k]:>4}  {label}" + (f"  (baseline {was})" if was is not None else ""))
        if was is not None and now[k] > was:
            rose.append(k)
        if a.list:
            for item in found[k]:
                print("        ", item)
    if rose:
        print("ROSE: " + ", ".join(rose) + ". Fix it, or name Jacob's approval in the pull request.")
        return 1
    if a.update:
        BASELINE.write_text(json.dumps(now, indent=2) + "\n", encoding="utf-8")
        print("baseline written")
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
