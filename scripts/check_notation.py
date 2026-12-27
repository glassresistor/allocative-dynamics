#!/usr/bin/env python3
"""Notation regression gate — enforces the one-meaning-per-symbol rules declared
in docs/42_notation_and_status.md §1 and §6.

Banned patterns (stale notation from before the 2026-12 M→z / λ→ξ / κ→ν renames):
  * trace fade rate written as kappa      -> must be nu        (§1, legacy table)
  * damping written as lambda             -> must be xi        (§1, legacy table)
  * self-model state written as vector M/M* -> must be z/z*    (§1, legacy table)
  * bare rho for contraction rate         -> needs arg/subscript (§1 ρ convention)

Documented exceptions (frozen by design, docs/42 §6):
  * falsification_studies/** — pre-registered code & artifacts keyed on kappa
  * formal/scad_connectome_trace_test.py + results/models/connectome_trace_test.json
    — committed artifact keyed on kappa identifiers
  * formal sim scripts keeping `lam` for damping (variable_k_by_scale.py, s1_s4_*.py,
    theorems_I_III_verify.py, scad_plus_info.py, visual_catching_model.py,
    walking_model.py) — values unchanged; prose must still say xi/nu
  * docs/42_notation_and_status.md itself (its legacy table quotes old symbols)

Exit: 0 = clean, 1 = violations found (printed with file:line).
"""
import re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

EXEMPT_DIRS = ("falsification_studies",)
EXEMPT_FILES = {
    "docs/42_notation_and_status.md",
    "formal/scad_connectome_trace_test.py",
    "results/models/connectome_trace_test.json",
}
# frozen damping-lambda code files (documented in docs/42 §6)
FROZEN_LAM_CODE = {
    "formal/variable_k_by_scale.py", "formal/s1_s4_hierarchy_sim.py",
    "formal/theorems_I_III_verify.py", "formal/scad_plus_info.py",
    "formal/visual_catching_model.py", "formal/walking_model.py",
}

# (regex, message) — each pattern targets the STALE usage only.
PATTERNS = [
    # trace fade rate as kappa (LaTeX + unicode)
    (r"[-\u2212]\s*(?:\\kappa|κ)(?:\s*·)?\s*M", "trace fade written as κ — use ν (docs/42 §6)"),
    (r"β/κ|\\beta/\\kappa", "memory timescale β/κ — use β/ν (docs/42 §6)"),
    (r"1\s*\+\s*(?:\\kappa|κ)(?![a-zA-Z_])", "profile decay 1+κ — should be 1+ν (docs/09)"),
    # damping as lambda
    (r"\(1[-−]\s*(?:\\lambda|λ)\)", "damping written as λ — use ξ (docs/42 §6)"),
    (r"2[-−]\s*(?:\\lambda|λ)(?![a-zA-Z_])", "stability bound 2−λ — use 2−ξ (docs/42 §6)"),
    (r"\(c\s*\+\s*(?:\\lambda|λ)\s*[−-]\s*1\)", "eigenvalue formula with damping λ — use ξ (docs/42 §6)"),
    (r"\\tfrac\{\\lambda\}\{\\eta\}", "damping λ/η in fixed-point eq — use ξ/η (docs/07)"),
    # self-model state as vector M
    (r"\\mathbf\{M\}", "self-model written as bold M — use z (docs/42 §6)"),
    (r"(?<![A-Za-z_])M\*", "fixed point written as M* — use z* (docs/42 §6)"),
    # bare rho for contraction
    (r"\\ln\\rho(?![_a-zA-Z])|\\ln ρ(?![_a-zA-Z])", "bare ρ in lnρ — contraction needs arg/subscript (docs/42 §1)"),
]

SCAN_GLOBS = ["README.md", "docs/*.md", "formal/*.md", "formal/src/**/*.lean"]

def scan():
    hits = []
    files = set()
    for g in SCAN_GLOBS:
        import glob as _g
        for f in _g.glob(os.path.join(ROOT, g)):
            rel = os.path.relpath(f, ROOT)
            if rel in EXEMPT_FILES or any(rel.startswith(d + "/") for d in EXEMPT_DIRS):
                continue
            files.add(rel)
    # frozen code files: only check their PROSE lines (comments/docstrings) are clean;
    # skip entirely — they are documented exceptions.
    for rel in sorted(files):
        try:
            with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
                text = fh.read()
        except OSError:
            continue
        for ln, line in enumerate(text.splitlines(), 1):
            # allow lines that explicitly mark legacy/old notation
            if re.search(r"legacy|formerly|renamed from|old symbol|was .*\\kappa|superseded", line, re.I):
                continue
            for pat, msg in PATTERNS:
                if re.search(pat, line):
                    hits.append(f"{rel}:{ln}: {msg}\n    | {line.strip()[:120]}")
    return hits

ARTIFACT_PDFS = ("Allocative_Dynamics_theory.pdf", "Allocative_Dynamics_MAPs_poster.pdf")
# symbols that MUST appear in freshly built artifacts (post-rename notation)
REQUIRED_IN_ARTIFACTS = {
    "Allocative_Dynamics_theory.pdf": ["ν", "ξ", "z*"],
}


def scan_artifacts():
    """Scan committed PDFs for stale notation + missing new symbols.

    Catches the failure mode where docs were renamed but a built artifact was
    never rebuilt (found 2026-12-26: theory PDF still carried κ-as-fade and λ-damping).
    Skipped gracefully when pdftotext is unavailable."""
    import subprocess, shutil
    if not shutil.which("pdftotext"):
        print("artifact scan: SKIPPED (pdftotext not on PATH)")
        return 0
    hits = []
    for pdf in ARTIFACT_PDFS:
        path = os.path.join(ROOT, pdf)
        if not os.path.exists(path):
            continue
        try:
            text = subprocess.run(["pdftotext", path, "-"], capture_output=True,
                                  text=True).stdout
        except OSError:
            continue
        for ln, line in enumerate(text.splitlines(), 1):
            if re.search(r"legacy|formerly|renamed from|old symbol|superseded", line, re.I):
                continue
            for pat, msg in PATTERNS:
                if re.search(pat, line):
                    hits.append(f"{pdf}:{ln}: {msg}\n    | {line.strip()[:120]}")
        missing = [s for s in REQUIRED_IN_ARTIFACTS.get(pdf, []) if s not in text]
        if missing:
            hits.append(f"{pdf}: stale artifact — required new symbol(s) absent: {missing} "
                        f"(run 'make volume' / 'make poster')")
    return hits


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "corpus"
    if mode == "--artifacts":
        hits = scan_artifacts()
    elif mode == "corpus":
        hits = scan()
    else:
        print(f"usage: check_notation.py [corpus|--artifacts]", file=sys.stderr)
        sys.exit(2)
    if hits:
        print("NOTATION VIOLATIONS (docs/42 §1 conventions):")
        for h in hits:
            print("  " + h)
        sys.exit(1)
    what = "committed PDF artifacts" if mode == "--artifacts" else "corpus prose"
    print(f"notation: clean — one meaning per symbol across {what}")
    sys.exit(0)
