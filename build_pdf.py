#!/usr/bin/env python3
"""Combine the Allocative Dynamics docs into one PDF via WeasyPrint.
Pipeline: protect math as tokens -> markdown->HTML (tables, fenced code) ->
restore math as MathML (latex2mathml) -> styled CSS -> WeasyPrint PDF."""
import re, os, html
import markdown
import latex2mathml.converter as l2m

FILES = [
    ("README.md", "Overview & Honest Scoreboard"),
    ("docs/01_public_story.md", "Why Cells Keep Trying \u2014 the story, no math"),
    ("docs/02_executive_pitch.md", "Intelligence Is a Conditional Strategy \u2014 executive view"),
    ("docs/03_academic_theory.md", "Full Theory: 14 Hypotheses with Status + Revision Program"),
    ("docs/04_ml_engineering.md", "Implementation Blueprint: JEPA Corollary + Test Protocol"),
    ("docs/05_pitch_general.md", "Shareable Research Pitch — what I built, what it found (as measured), and the ask"),
    ("docs/07_scaling_and_nn_failure.md", "The Math: Scaling Theorem & Where Neural Networks Fail"),
    ("docs/08_microtubules_maps_retrospective.md", "Microtubules, MAPs & the Retrospective Loop"),
    ("docs/09_trace_propagation.md", "The Traveling Trace: what β·Mᵢ₋₁ actually does"),
    ("docs/10_biological_story_and_digital_version.md", "The Cell's Loop, Told Twice: biology + a runnable digital twin"),
    ("docs/41_misc_complaints.md", "Misc Complaints — Prior Work, Refutations & Comparisons (defensive material)"),
    ("docs/12_lattice_against_collapse_and_sleep.md", "The Lattice Against Collapse: no catastrophic forgetting, no model collapse, no sleep — and why"),
    ("docs/15_challenge_task_pilot.md", "The Challenge-Task Pilot — turning internal model into external fact"),
    ("docs/16_n1_n2_clean_substrate_retest.md", "N1 & N2 Re-Test on the Clean Mechanism Substrate (beacon / trace / tug-of-war)"),
    ("docs/17_variable_k_and_kappa_by_scale.md", "Scaling with Variable k and κ by Scale: the two hidden uniformity assumptions, real-world estimates & test protocols"),
    ("docs/18_visual_catching_model.md", "Hand-Eye Coordination from the Scaling Walls: ball catching in the human visual system"),
    ("docs/19_walking_model.md", "Walking, Predicted Forward From the Scaling Walls: birth-to-walking and trauma relearning, with the learning curve held out as a test"),
    ("docs/20_scad_theory.md", "SCAD — Scaled Cellular Allocative Dynamics: the biological theory, named and unified"),
    ("docs/21_scad_plus_neural.md", "SCAD+ — Neural Extension: information-rate walls and the Nested Self-Modeling Network architecture"),
    ("docs/22_scad_applied_three_tasks.md", "SCAD Applied Blindly: eating, whale swim-and-breathe, and the bow & arrow — three structures, forward-predicted with learning curves held out"),
]
FILES = [(f, d) for f, d in FILES if os.path.exists(f)]

# strip decorative emoji from headings/text (keep status glyphs in tables)
DECOR = set("\U0001f3db\U0001f4c4\U0001f5c2\U0001f9ea\U0001f9ed\ufe0f")
def clean(s):
    for ch in DECOR: s = s.replace(ch, "")
    return s.strip()

def math_to_html(expr, display):
    try:
        mml = l2m.convert(expr)
    except Exception:
        # fallback: show raw TeX in a monospace span so nothing is lost
        mml = "<code class='tex-fallback'>" + html.escape(expr) + "</code>"
    if display:
        return '<div class="math-display">' + mml + "</div>"
    return '<span class="math-inline">' + mml + "</span>"

def convert_file(md):
    store_d, store_i = [], []
    # protect display math first, then inline (tokens are markdown-safe)
    md = re.sub(r"\$\$(.+?)\$\$",
                lambda m: (store_d.append(m.group(1).strip()) or f"@@DM{len(store_d)-1}@@"),
                md, flags=re.S)
    md = re.sub(r"(?<!\$)\$([^$\n]+?)\$(?!\$)",
                lambda m: (store_i.append(m.group(1).strip()) or f"@@IM{len(store_i)-1}@@"),
                md)
    body = markdown.markdown(md, extensions=["tables", "fenced_code", "sane_lists"])
    # restore math
    body = re.sub(r"@@DM(\d+)@@",
                  lambda m: math_to_html(store_d[int(m.group(1))], True), body)
    body = re.sub(r"@@IM(\d+)@@",
                  lambda m: math_to_html(store_i[int(m.group(1))], False), body)
    # clean decorative emoji
    body = clean(body)
    return body

CSS = r"""
@page {
  size: A4; margin: 20mm 17mm 20mm 17mm;
  @bottom-center { content: counter(page) " / " counter(pages);
    font-family: 'DejaVu Sans', sans-serif; font-size: 8pt; color: #8a94a6; }
  @top-right { content: string(doctitle); font-family: 'DejaVu Sans', sans-serif;
    font-size: 8pt; color: #b0b8c6; }
}
@page cover { margin: 0; @bottom-center { content: none; } @top-right { content: none; } }
* { box-sizing: border-box; }
body { font-family: 'DejaVu Serif', serif; font-size: 10pt; line-height: 1.55;
  color: #1c2430; margin: 0; }
h1, h2, h3, h4 { font-family: 'DejaVu Sans', sans-serif; color: #16324f;
  page-break-after: avoid; }
h1 { string-set: doctitle content(); font-size: 20pt; margin: 0 0 10pt;
  border-bottom: 2.5px solid #2c5f8a; padding-bottom: 6pt; }
h2 { font-size: 14pt; color: #23507a; margin: 18pt 0 7pt; }
h3 { font-size: 11.5pt; color: #2d5f8f; margin: 14pt 0 5pt; }
h4 { font-size: 10.5pt; margin: 12pt 0 4pt; }
p { margin: 6pt 0; text-align: justify; }
strong { color: #10293f; }
a { color: #2c5f8a; text-decoration: none; }
ul, ol { margin: 6pt 0; padding-left: 20pt; }
li { margin: 2.5pt 0; }
hr { border: none; border-top: 1px solid #c9d3e0; margin: 14pt 0; }
blockquote { border-left: 3px solid #2c5f8a; margin: 8pt 0; padding: 4pt 12pt;
  background: #f2f6fa; color: #33475e; }
table { border-collapse: collapse; width: 100%; margin: 10pt 0;
  font-family: 'DejaVu Sans', sans-serif; font-size: 8.2pt; page-break-inside: auto; }
th { background: #2c5f8a; color: #fff; text-align: left; padding: 5pt 7pt;
  border: 1px solid #24506f; }
td { border: 1px solid #ccd6e2; padding: 4.5pt 7pt; vertical-align: top; }
tr:nth-child(even) td { background: #f4f7fa; }
td strong, th strong { color: inherit; }
pre { background: #f4f6f8; border: 1px solid #dde4ec; border-left: 3px solid #2c5f8a;
  font-family: 'DejaVu Sans Mono', monospace; font-size: 7.8pt; line-height: 1.45;
  padding: 8pt 10pt; white-space: pre-wrap; word-break: break-word;
  page-break-inside: avoid; color: #243b53; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.6pt;
  background: #eef1f5; padding: 0.5pt 3pt; border-radius: 2.5pt; color: #24435f; }
pre code { background: none; padding: 0; font-size: inherit; color: inherit; }
.math-display { text-align: center; margin: 10pt 0; font-size: 11pt;
  page-break-inside: avoid; overflow-x: auto; }
.math-inline { white-space: nowrap; }
math { font-size: 105%; }
.cover { page: cover; width: 210mm; height: 297mm; background: linear-gradient(160deg, #102a43 0%, #1c4567 55%, #2c5f8a 100%);
  color: #fff; padding: 42mm 26mm; page-break-after: always; position: relative; }
.cover .kicker { font-family: 'DejaVu Sans', sans-serif; letter-spacing: 3pt;
  font-size: 9pt; text-transform: uppercase; color: #9fc1de; margin-bottom: 18mm; }
.cover h1.title { string-set: doctitle "Allocative Dynamics"; font-size: 34pt; line-height: 1.15;
  border: none; color: #fff; margin: 0 0 8mm; padding: 0; }
.cover .subtitle { font-family: 'DejaVu Sans', sans-serif; font-size: 15pt;
  color: #cfe3f2; margin-bottom: 14mm; line-height: 1.4; }
.cover .rule { width: 60mm; border-top: 2px solid #7fb2d9; margin: 0 0 14mm; }
.cover .desc { font-family: 'DejaVu Serif', serif; font-size: 11pt; color: #b9d2e6;
  line-height: 1.7; max-width: 130mm; }
.cover .foot { position: absolute; bottom: 24mm; left: 26mm; right: 26mm;
  font-family: 'DejaVu Sans', sans-serif; font-size: 9pt; color: #8fb4d4;
  border-top: 1px solid #3d6a92; padding-top: 5mm; }
.tocpage { page-break-after: always; }
.tocpage h1 { string-set: doctitle "Contents"; }
.toc-item { display: block; margin: 7pt 0; font-family: 'DejaVu Sans', sans-serif;
  font-size: 10.5pt; border-bottom: 1px dotted #c9d3e0; padding-bottom: 4pt; }
.toc-item .num { display: inline-block; width: 7mm; color: #2c5f8a; font-weight: bold; }
.toc-item .pg::after { content: target-counter(attr(href url), page); float: right;
  color: #5b6b7f; }
.doc { page-break-before: always; }
.doc > h1:first-child { margin-top: 0; }
.small-note { font-size: 8.5pt; color: #5b6b7f; font-family: 'DejaVu Sans', sans-serif; }
"""

def build():
    toc = []
    sections = []
    for idx, (f, desc) in enumerate(FILES):
        md = open(f, encoding="utf-8").read().strip()
        body = convert_file(md)
        # drop the file's own H1 if it duplicates our section title? keep it.
        sections.append(f'<section class="doc" id="doc{idx}">{body}</section>')
        toc.append(f'<a class="toc-item" href="#doc{idx}">' 
                   f'<span class="num">{idx:02d}</span>{html.escape(desc)}</a>')
    cover = """
<div class="cover">
  <div class="kicker">Sandbox Research Corpus \u00b7 Compiled December 2026</div>
  <h1 class="title">Allocative Dynamics</h1>
  <div class="subtitle">A Structural Theory of Cellular Intelligence<br/>The gap, the lattice, and where neural networks fail</div>
  <div class="rule"></div>
  <div class="desc">Drive is not computed \u2014 it is generated in the gap between intention
  and execution. This volume presents the formal core (Lean-proven theorems),
  the experimental record (74 multi-seed tasks, ~300 replications, honest pass/fail
  scoreboard), the scaling mathematics of nested cellular intelligence, and a
  blueprint for predictive architectures.</div>
  <div class="foot">Thirteen documents \u00b7 general public \u00b7 executive \u00b7 academic \u00b7 ML engineering \u00b7 scaling math \u00b7 the traveling trace \u00b7 biology + digital twin \u00b7 prior work & refutations \u00b7 collapse & sleep</div>
</div>"""
    tocpage = ('<section class="tocpage"><h1>Contents</h1>' + "\n".join(toc) +
               '<p class="small-note">Page numbers refer to this compiled volume.</p></section>')
    html_doc = ("<!DOCTYPE html><html><head><meta charset='utf-8'>"
                "<style>" + CSS + "</style></head><body>"
                + cover + tocpage + "\n".join(sections) + "</body></html>")
    open("combined.html", "w", encoding="utf-8").write(html_doc)
    print("wrote combined.html", len(html_doc), "chars")
    from weasyprint import HTML
    out = "Allocative_Dynamics_theory.pdf"
    HTML(string=html_doc, base_url=os.getcwd()).write_pdf(out)
    print("WROTE", out, os.path.getsize(out), "bytes")

if __name__ == "__main__":
    build()
