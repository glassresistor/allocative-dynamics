#!/usr/bin/env python3
"""Stale-link gate for the SCAD corpus.

Checks every markdown link target in README.md, docs/*.md and the research paper:
skip external schemes (http/mailto), strip #anchors, then resolve relative to the
source file's directory first and repo root second — the same resolution order
scripts/build_site.py uses. A target that resolves under neither is a broken link.

Usage: python3 scripts/check_corpus.py   (exit 0 = clean, 1 = broken links found)
"""
import os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(REPO)

LINK_RE = re.compile(r'\[([^\]]*)\]\(([^)\s]+)(?:\s+"[^"]*")?\)')
SCHEME_RE = re.compile(r"^(https?:|mailto:|#)")

def sources():
    yield "README.md"
    for d in sorted(os.listdir("docs")):
        if d.endswith(".md"):
            yield f"docs/{d}"
    if os.path.exists("somatic-coupling-research-paper.md"):
        yield "somatic-coupling-research-paper.md"

FENCE_RE = re.compile(r"^\s*(```|~~~)")

def strip_fences(text):
    """Blank out fenced code blocks so their contents are never link-scanned."""
    out, infence = [], False
    for line in text.split("\n"):
        if FENCE_RE.match(line):
            infence = not infence
            out.append("")
        else:
            out.append("" if infence else line)
    return "\n".join(out)

broken = []
checked = 0
for srcfile in sources():
    base_dir = os.path.dirname(srcfile) or "."
    with open(srcfile, encoding="utf-8") as f:
        for lineno, line in enumerate(strip_fences(f.read()).split("\n"), 1):
            for m in LINK_RE.finditer(line):
                target = m.group(2)
                if SCHEME_RE.match(target) or not target:
                    continue
                base, _, _anchor = target.partition("#")
                if not base:
                    continue
                checked += 1
                ok = any(os.path.exists(os.path.normpath(os.path.join(d, base)))
                         for d in (base_dir, "."))
                if not ok:
                    broken.append(f"{srcfile}:{lineno}: [{m.group(1)[:40]}]({target})")

if broken:
    print(f"check_corpus: {len(broken)} BROKEN link(s) out of {checked} checked:\n")
    for b in broken:
        print("  " + b)
    sys.exit(1)
print(f"check_corpus: OK — all {checked} internal links resolve")
