#!/usr/bin/env python3
"""Automated claims ledger for the SCAD corpus.

Extracts machine-readable claim statuses from the two structured sources and
writes /claims.yaml (repo root):

  * hypotheses        — docs/45_bookkeeping.md hypothesis ledger (N1–N6, glyph + label)
  * external_verdicts — docs/37_external_evidence_log.md verdict tables
                        (per entry: claim → SUPPORTED / INCONCLUSIVE / PASS …)

Modes:
  python3 scripts/build_claims.py           regenerate claims.yaml
  python3 scripts/build_claims.py --check   rebuild in memory, diff against the
                                            committed file; exit 1 on drift or an
                                            unknown status glyph. Also prints a
                                            non-failing adjudication queue: lines
                                            elsewhere in the corpus whose glyph for
                                            an N-id disagrees with the canonical
                                            bookkeeping-page ledger status (human decision needed;
                                            core claim statuses are frozen outside
                                            review cycles — this tool never edits them).
"""
import os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(REPO)

GLYPHS = {"✅": "proven_or_verified",
          "🧭": "explored_not_confirmed",
          "❌": "falsified_or_undemonstrated",
          "🆕": "mathematically_clean_untested"}

ROW_SPLIT = re.compile(r"^\s*\|(.+)\|\s*$")

def cells(line):
    m = ROW_SPLIT.match(line)
    return [c.strip() for c in m.group(1).split("|")] if m else None

def first_glyph(text):
    for ch, key in GLYPHS.items():
        if ch in text:
            return ch, key
    return None, None

def corpus_files():
    yield "README.md"
    for d in sorted(os.listdir("docs")):
        if d.endswith(".md") and not d.startswith("41_"):  # doc 41 quotes glyphs verbatim
            yield f"docs/{d}"

# ---------------------------------------------------------------- extraction
def extract_hypotheses():
    """Bookkeeping-page ledger: | **N#** | hypothesis | extends prior → delta | status |."""
    out = []
    in_table = False
    for line in open("docs/45_bookkeeping.md", encoding="utf-8"):
        if line.startswith("## Hypothesis ledger") or line.startswith("## 2. Hypotheses") or line.startswith("## The hypothesis ledger"):
            in_table = True; continue
        if in_table and line.startswith("## "):
            break
        c = cells(line)
        if not c or len(c) < 4:
            continue
        m = re.match(r"^\*\*(N\d+)\*\*$", c[0])
        if not m:
            continue
        glyph, key = first_glyph(c[-1])
        if glyph is None:
            raise SystemExit(f"build_claims: {m.group(1)} status cell has no known glyph: {c[-1][:60]!r}")
        out.append({"id": m.group(1), "name": c[1], "extends_prior": c[2],
                    "glyph": glyph, "status_key": key,
                    "raw_status": re.sub(rf"^{re.escape(glyph)}\s*", "", c[-1]),
                    "source": "docs/45_bookkeeping.md (hypothesis ledger)"})
    if not out:
        raise SystemExit("build_claims: no hypothesis rows found in docs/45_bookkeeping.md")
    return out

def extract_verdicts():
    """docs/37 entries: '## Entry N — title' then tables whose header has Verdict."""
    path = "docs/37_external_evidence_log.md"
    out, entry, target, in_vtable = [], None, None, False
    for line in open(path, encoding="utf-8"):
        m = re.match(r"^##\s+Entry\s+(\d+)\s*[—–-]\s*(.+)$", line)
        if m:
            entry, target, in_vtable = int(m.group(1)), m.group(2).strip(), False
            continue
        c = cells(line)
        if not c:                      # any non-table line closes the current table
            in_vtable = False
            continue
        if any(x.strip() == "Verdict" for x in c):
            in_vtable = True           # header row of a verdict table
            continue
        if not in_vtable:
            continue
        # separator row?
        if all(set(x) <= set(":--- ") for x in c):
            continue
        claim, verdict = c[0], re.sub(r"\*\*(.+?)\*\*", r"\1", c[1])
        detail = c[2] if len(c) > 2 else ""
        out.append({"entry": entry, "dataset_target": target,
                    "claim": claim, "verdict": verdict.strip(),
                    "detail": detail[:300], "source": path})
    return out

# ------------------------------------------------------- adjudication queue
def adjudication_queue(canonical):
    """Lines in the corpus that pair an N-id with a glyph disagreeing with README §2."""
    flags = []
    canon = {h["id"]: h for h in canonical}
    id_re = re.compile(r"\b(N\d+)\b")
    for srcfile in corpus_files():
        for lineno, line in enumerate(open(srcfile, encoding="utf-8"), 1):
            glyph, _ = first_glyph(line)
            if glyph is None:
                continue
            ids = set(id_re.findall(line)) & canon.keys()
            if not ids and "N1/N2" not in line:
                continue
            for nid in (ids or {"N1", "N2"}):
                h = canon.get(nid)
                if h is None:
                    continue
                # README §2 rows are the canonical source itself — skip them there
                if srcfile == "README.md" and line.lstrip().startswith("| **"):
                    continue
                if glyph != h["glyph"]:
                    flags.append((srcfile, lineno, nid, glyph, h["glyph"], line.strip()[:140]))
    return flags

# ------------------------------------------------------------------- output
def render(hyps, verdicts):
    lines = ["# Generated by scripts/build_claims.py — do not hand-edit.",
             "# Regenerate after any claim-status edit:  make claims   (gate: make verify)",
             "",
             "status_glyphs:"]
    for g, k in GLYPHS.items():
        lines.append(f'  "{g}": {k}')
    import json
    def q(s): return json.dumps(s, ensure_ascii=False)
    lines += ["", "hypotheses:"]
    for h in hyps:
        lines.append(f"  - id: {h['id']}")
        for f in ("name", "extends_prior", "raw_status"):
            lines.append(f"    {f}: {q(h[f])}")
        lines += [f'    glyph: "{h["glyph"]}"', f"    status_key: {h['status_key']}",
                  f"    source: {q(h['source'])}"]
    lines.append("")
    if verdicts:
        lines.append("external_verdicts:")
        for v in sorted(verdicts, key=lambda x: (x["entry"], x["claim"])):
            lines.append(f'  - entry: {v["entry"]}')
            for f in ("dataset_target", "claim", "verdict", "detail"):
                lines.append(f"    {f}: {q(v[f])}")
            lines.append(f"    source: {q(v['source'])}")
    else:
        lines.append("external_verdicts: []")
    return "\n".join(lines) + "\n"

if __name__ == "__main__":
    hyps = extract_hypotheses()
    verdicts = extract_verdicts()
    text = render(hyps, verdicts)
    # round-trip validation: the emitted file must parse as YAML
    import yaml
    try:
        parsed = yaml.safe_load(text)
        assert len(parsed["hypotheses"]) == len(hyps) and isinstance(parsed["external_verdicts"], list)
    except Exception as e:
        raise SystemExit(f"build_claims: generated YAML failed validation: {e}")
    check = "--check" in sys.argv
    if not check:
        open("claims.yaml", "w", encoding="utf-8").write(text)
        print(f"build_claims: wrote claims.yaml ({len(hyps)} hypotheses, {len(verdicts)} external verdicts)")
    else:
        committed = open("claims.yaml", encoding="utf-8").read() if os.path.exists("claims.yaml") else ""
        if committed != text:
            print("build_claims: DRIFT — claims.yaml does not match its sources.", file=sys.stderr)
            print("  regenerate with: make claims   (then commit both together)", file=sys.stderr)
            sys.exit(1)
        print(f"build_claims: OK — claims.yaml matches sources ({len(hyps)} hypotheses, {len(verdicts)} verdicts)")
    flags = adjudication_queue(hyps)
    if flags:
        print("\nAdjudication queue (glyph-vs-canonical disagreements; NOT a gate failure):")
        for srcfile, lineno, nid, glyph, canon_glyph, snippet in sorted(set(flags)):
            print(f"  {srcfile}:{lineno} [{nid}] uses {glyph}, canonical is {canon_glyph}: {snippet}")
        print("  → decide per corpus discipline (docs/25 §3.4 freeze rule); then update README §2 and run `make claims`.")
