#!/usr/bin/env python3
"""Link audit — every path-like reference in corpus markdown must resolve.

Retargeted Dec 31, 2026 for the merged layout: the timescale-coupling program's
markdown now lives flat in docs/ and its verification machinery under
formal/timescale_coupling/. This gate scans README.md + docs/*.md from the repo
root (same source set as scripts/check_corpus.py) so a reader following any
backticked pointer lands somewhere real.

Resolution rules (mirrors check_corpus.py):
  * candidates are resolved relative to the source file's directory first, then
    the repo root; refs starting '../' therefore land on the corpus root from
    within docs/ exactly as before.
Reproduce: python3 formal/timescale_coupling/scripts/link_audit.py   (exit 0 = clean)
"""
import os, re, sys, glob

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))
os.chdir(REPO)

PAT = re.compile(r'`((?:\.\./)?(?:docs|scripts|data|results|falsification_studies'
                 r'|formal|archive)/[A-Za-z0-9_\-\./]+)`')

def main():
    broken, ok = [], 0
    for md in ["README.md"] + sorted(glob.glob("docs/*.md")):
        text = open(md).read()
        for m in PAT.finditer(text):
            ref = m.group(1)
            if '--' in ref:  # CLI-flag fragments, not paths
                continue
            base_dir = os.path.dirname(md) or "."
            cands = [os.path.normpath(os.path.join(base_dir, ref)),
                     os.path.normpath(ref)]
            if any(os.path.exists(c) for c in cands):
                ok += 1
                continue
            # Unresolved: audit it only if it looks like a real path (file with an
            # extension or trailing slash); skip placeholders like `docs/x`.
            leaf = ref.rstrip('/').split('/')[-1]
            if '.' in leaf or ref.endswith('/'):
                broken.append((md, ref))
    print(f"resolved: {ok}, broken: {len(broken)}")
    for md, ref in broken:
        print(f"  BROKEN  {md}: {ref}")
    sys.exit(1 if broken else 0)

if __name__ == "__main__":
    main()
