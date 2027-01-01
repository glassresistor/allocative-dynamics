#!/usr/bin/env python3
"""Link audit — every path-like reference in tet/ markdown must resolve.

Why this exists: TETC's rollback promise ('delete this directory, nothing else
changes') is only credible if a reader following its pointers lands somewhere
real. Broken references into the corpus would silently mislead; broken internal
ones would erode trust in the doc graph itself.

Resolution rules:
  * refs starting '../' are corpus-relative (sandbox root = parent of tet/);
  * bare 'docs/x', 'scripts/x', 'data/x' resolve from tet/ root, and — for files
    inside docs/ — also from within docs/ (refs were written root-relatively).
Reproduce: python3 scripts/link_audit.py   (exit code 0 = clean)
"""
import os, re, sys, glob

PAT = re.compile(r'`((?:\.\./)?(?:docs|scripts|data|results|falsification_studies)/[A-Za-z0-9_\-\.]+)`')

def main():
    broken, ok = [], 0
    for md in glob.glob("*.md") + glob.glob("docs/*.md"):
        text = open(md).read()
        for m in PAT.finditer(text):
            ref = m.group(1)
            if ref.startswith("../"):
                cands = [os.path.normpath(os.path.join("..", ref[3:])), os.path.normpath(ref)]
            elif md.startswith("docs/"):
                cands = [ref, os.path.normpath(os.path.join("docs", ref))]
            else:
                cands = [ref]
            if any(os.path.exists(c) for c in cands):
                ok += 1
            else:
                broken.append((md, ref))
    print(f"resolved: {ok}, broken: {len(broken)}")
    for md, ref in broken:
        print(f"  BROKEN  {md}: {ref}")
    sys.exit(1 if broken else 0)

if __name__ == "__main__":
    main()
