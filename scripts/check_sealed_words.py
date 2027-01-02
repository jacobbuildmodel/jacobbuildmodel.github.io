#!/usr/bin/env python3
"""
check_sealed_words.py -- every word printed as sealed is in the sealed file.

Usage:
    python scripts/check_sealed_words.py            # run from the repo root; reads GitHub
    python scripts/check_sealed_words.py --local DIR  # DIR/<repo> holds a clone; reads git

Why (28 December 2026): the build compares sealed words with an md5 in
data/sealed_words.yaml, but one pull request could change both. This reads the
sealed file at the commit the entry names, which no pull request here can change.

For each use of the sealed shortcode:
1. it has an entry, and its text gives the entry's md5;
2. with blanks ([[...]]): each sentence, blanks emptied, is in the sealed
   wording with its blanks emptied, and the filled text is in the file the
   sealed code printed;
3. without blanks: the text is in the sealed wording as it stands.

Exits 1 on any failure. No dependencies. Python 3.8+.
"""
import argparse
import hashlib
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

USE = re.compile(r'\{\{<\s*sealed\s+id="([^"]+)"\s*>\}\}(.*?)\{\{<\s*/sealed\s*>\}\}', re.S)


def flat(text):
    return re.sub(r"\s+", " ", text).strip()


def filled(raw):
    return re.sub(r"\[\[(.+?)\]\]", r"\1", raw)


def registry(text):
    out, key = {}, None
    for line in text.splitlines():
        top = re.match(r"^([\w-]+):\s*$", line)
        sub = re.match(r'^  (\w+):\s*"(.*)"\s*$', line)
        if top:
            key = out.setdefault(top.group(1), {})
        elif sub and key is not None:
            key[sub.group(1)] = sub.group(2)
    return out


def problems(name, raw, entry, read):
    """raw: the text inside the shortcode. read: 'repo/sha/path' -> file text."""
    if entry is None:
        return [f"{name}: no entry in data/sealed_words.yaml"]
    raw, out = flat(raw), []
    if hashlib.md5(filled(raw).encode("utf-8")).hexdigest() != entry["md5"]:
        out.append(f"{name}: the text does not give the md5 in data/sealed_words.yaml")
    wording = flat(read(entry["wording"]))
    if "[[" not in raw:
        if raw not in wording:
            out.append(f"{name}: the text is not in {entry['wording']}")
        return out
    form = re.sub(r"\[[^\]]*\]", "[]", wording)
    for sentence in re.split(r"(?<=[.]) (?=[A-Z])", re.sub(r"\[\[.+?\]\]", "[]", raw)):
        if sentence not in form:
            out.append(f"{name}: not in the sealed wording: {sentence[:90]}")
    printed = flat(re.sub(r"(?m)^[A-Z0-9]+: ", "", read(entry["filled"])))
    if filled(raw) not in printed:
        out.append(f"{name}: the filled text is not in {entry['filled']}")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--local", type=Path)
    a = ap.parse_args()
    cache = {}

    def read(ref):
        if ref not in cache:
            repo, sha, path = ref.split("/", 2)
            if a.local:
                cache[ref] = subprocess.check_output(["git", "-C", str(a.local / repo), "show", f"{sha}:{path}"]).decode("utf-8")
            else:
                url = f"https://raw.githubusercontent.com/jacobbuildmodel/{repo}/{sha}/{path}"
                with urllib.request.urlopen(url, timeout=30) as r:
                    cache[ref] = r.read().decode("utf-8")
        return cache[ref]

    entries = registry(Path("data/sealed_words.yaml").read_text(encoding="utf-8"))
    bad, used = [], set()
    for page in sorted(Path("content").rglob("*.md")):
        for m in USE.finditer(page.read_text(encoding="utf-8")):
            used.add(m.group(1))
            bad += problems(f"{page.as_posix()} {m.group(1)}", m.group(2), entries.get(m.group(1)), read)
    bad += [f"data/sealed_words.yaml: {k} is not used on any page" for k in entries if k not in used]
    for line in bad:
        print("FAIL", line)
    print(f"sealed words check: {len(used)} passages, " + (f"{len(bad)} failure(s)" if bad else "passed"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
