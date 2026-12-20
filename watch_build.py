#!/usr/bin/env python3
"""Autobuild watcher: re-run build.sh whenever a source file changes.

Polling-based, so it needs no fswatch/inotifywait. Run it in a *persistent*
terminal (it stays in the foreground until you stop it):

    make watch                 # or:
    .pdfvenv/bin/python watch_build.py [poll_seconds]

Ctrl-C to stop."""
import hashlib, os, subprocess, sys, time

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)

def sources():
    files = ["README.md", "build_pdf.py", "build_poster.py", "digital_maps.py"]
    docs = os.path.join(ROOT, "docs")
    if os.path.isdir(docs):
        files += [os.path.join("docs", f) for f in sorted(os.listdir(docs)) if f.endswith(".md")]
    return [f for f in files if os.path.exists(f)]

def sig():
    h = hashlib.sha256()
    for f in sources():
        st = os.stat(f)
        h.update(f.encode()); h.update(str(st.st_mtime_ns).encode())
        with open(f, "rb") as fh:
            h.update(fh.read())
    return h.hexdigest()

def build():
    print(">> change detected -> rebuilding", flush=True)
    return subprocess.run(["bash", "build.sh"]).returncode

def main():
    interval = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
    srcs = sources()
    print(f"watching {len(srcs)} source files (poll every {interval:.1f}s). Ctrl-C to stop.", flush=True)
    for s in srcs:
        print("   ", s, flush=True)
    last = sig()
    while True:
        time.sleep(interval)
        cur = sig()
        if cur != last:
            last = cur
            build()

if __name__ == "__main__":
    main()
