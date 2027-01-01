#!/usr/bin/env python3
"""Build the static GitHub Pages site into _site/.

Renders README + every corpus doc to HTML using the SAME
markdown/math pipeline as build_pdf.py (latex2mathml -> MathML, so math renders
self-contained with no JS or CDN). Rewrites internal .md links to page URLs and
other repo-relative file references to GitHub blob URLs. Copies root PDFs into
downloads/. Usage: python3 scripts/build_site.py   (or `make site`)."""
import html, os, re, shutil, sys, datetime

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repo root
sys.path.insert(0, REPO)
os.chdir(REPO)

from build_pdf import convert_file  # math tokens -> MathML; tables/fenced_code/sane_lists

SITE_DIR = "_site"
REPO_URL = "https://github.com/glassresistor/allocative-dynamics"
# Company-specific / personal docs now live in local archive/personal_docs/ (gitignored),
# outside docs/ entirely — no exclusion set needed here. Kept empty as a safety valve.
EXCLUDE_DOCS = set()


def first_h1(text, fallback):
    m = re.search(r"^#\s+(.+)$", text, flags=re.M)
    return html.escape(m.group(1).strip()) if m else html.escape(fallback)


def corpus_docs():
    """Ordered [(site_output_path, source_md)] — index first, docs sorted."""
    docs = sorted(d for d in os.listdir("docs")
                  if d.endswith(".md") and d not in EXCLUDE_DOCS)
    pages = [("index.html", "README.md")]
    for d in docs:
        pages.append((f"docs/{d[:-3]}.html", f"docs/{d}"))
    return pages


_ID_COUNTS = {}

def _slug(text):
    """GitHub-style heading slug: lowercase, keep alnum/-/_, spaces -> hyphens."""
    text = re.sub(r"<[^>]+>", "", text)          # strip inline html (code/math spans)
    text = re.sub(r"&amp;|&#x27;|&#39;|&quot;", " ", text)
    slug = re.sub(r"[^a-z0-9\u4e00-\u9fff _-]", "", text.lower().replace("_", "-"))
    slug = re.sub(r"[ -]+", "-", slug).strip("-")
    key = (slug, id(_ID_COUNTS))                  # never collide across pages
    n = _ID_COUNTS.get(key, 0)
    _ID_COUNTS[key] = n + 1
    return f"{slug}-{n}" if n else slug

HEADING_RE = re.compile(r"<h([1-6])([^>]*)>(.*?)</h\1>", flags=re.S)

def add_heading_ids(body_html):
    """Give every heading an id so in-page anchor links (#...) resolve."""
    def repl(m):
        attrs, inner = m.group(2), m.group(3)
        if "id=" in attrs:
            return m.group(0)
        return f'<h{m.group(1)}{attrs} id="{_slug(inner)}">{inner}</h{m.group(1)}>'
    return HEADING_RE.sub(repl, body_html)


def rewrite_links(body_html, md_path, page_dir):
    """Rewrite anchors in converted HTML.

    - internal corpus .md links  -> relative URL of the generated page
    - other existing repo files  -> GitHub blob URL (code, data, docs)
    - external / mailto / anchor-only links left untouched; unknown paths too.
    """
    lookup = {os.path.normpath(src): out for (out, src) in corpus_docs()}

    def repl(m):
        href = m.group(1)
        if re.match(r"^(https?:|mailto:|#)", href):
            return m.group(0)
        base, _, anchor = href.partition("#")
        frag = ("#" + anchor) if anchor else ""
        if not base:
            return f'href="{frag}"' if frag else m.group(0)
        # resolve relative to the source md's directory first, then repo root
        target = None
        for d in (os.path.dirname(md_path) or ".", "."):
            p = os.path.normpath(os.path.join(d, base))
            if os.path.exists(p):
                target = p
                break
        if target is None:
            return m.group(0)
        key = os.path.normpath(target)
        if key in lookup and os.path.basename(key) not in EXCLUDE_DOCS:
            url = os.path.relpath(os.path.join(SITE_DIR, lookup[key]),
                                  start=os.path.join(SITE_DIR, page_dir))
            return f'href="{url}{frag}"'
        blob_rel = os.path.relpath(os.path.abspath(target), REPO).replace(os.sep, "/")
        return f'href="{REPO_URL}/blob/main/{blob_rel}{frag}"'

    return re.sub(r'<a href="([^"]*)">(.*?)</a>', repl, body_html, flags=re.S)

IMG_TAG_RE = re.compile(r'(<img\b[^>]*?\bsrc=")([^"]*)("[^>]*>)', flags=re.S)

def rewrite_images(body_html, md_path, out_rel):
    """Copy referenced local images into _site/images/ (structure preserved) and
    point <img src> at the site copy so graphs render inline on Pages instead of
    bouncing to a GitHub blob viewer page. Returns (html, n_copied)."""
    copied = set()
    page_dir = os.path.dirname(out_rel)
    def repl(m):
        src = m.group(2)
        if re.match(r"^(https?:|data:)", src):
            return m.group(0)
        base = src.partition("#")[0]
        target = None
        for d in (os.path.dirname(md_path) or ".", "."):
            p = os.path.normpath(os.path.join(d, base))
            if os.path.exists(p):
                target = p
                break
        if target is None:
            return m.group(0)
        rel = os.path.relpath(os.path.abspath(target), REPO).replace(os.sep, "/")
        dest = os.path.join(SITE_DIR, "images", rel)
        if rel not in copied:
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.copy2(target, dest)
            copied.add(rel)
        url = os.path.relpath(dest, start=os.path.join(SITE_DIR, page_dir))
        return m.group(1) + url.replace(os.sep, "/") + m.group(3)
    new_html = IMG_TAG_RE.sub(repl, body_html)
    return new_html, len(copied)

def copy_image_tree():
    """Copy every result graph into _site/images/results/... (gallery source)."""
    n = 0
    for root, _dirs, files in os.walk(os.path.join(REPO, "results")):
        for f in sorted(files):
            if f.lower().endswith((".png", ".jpg", ".jpeg", ".gif", ".svg")):
                src = os.path.join(root, f)
                rel = os.path.relpath(src, REPO).replace(os.sep, "/")
                dest = os.path.join(SITE_DIR, "images", rel)
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                shutil.copy2(src, dest)
                n += 1
    return n

def build_gallery_html():
    """Gallery index of every result graph, grouped by directory; captions pulled
    from the sibling JSON's study/audit/title field when present."""
    import json as _json
    groups = {}
    for root, _dirs, files in os.walk(os.path.join(REPO, "results")):
        pngs = sorted(f for f in files if f.lower().endswith(".png"))
        if not pngs:
            continue
        rel_dir = os.path.relpath(root, REPO).replace(os.sep, "/")
        rows = []
        for f in pngs:
            stem = os.path.splitext(f)[0]
            cap = ""
            jp = os.path.join(root, stem + ".json")
            if os.path.exists(jp):
                try:
                    j = _json.load(open(jp))
                    if isinstance(j, dict):
                        for k in ("study", "audit", "title", "verdict"):
                            if k in j and isinstance(j[k], (str, int, float)):
                                cap = f"{k}: {j[k]}"
                                break
                except Exception:
                    pass
            url = "images/results/" + os.path.relpath(os.path.join(root, f),
                                                      os.path.join(REPO, "results")).replace(os.sep, "/")
            rows.append((f, cap, url))
        groups[rel_dir] = rows
    parts = ['<h1>Graph gallery</h1>',
             '<p>Every result figure in the corpus, grouped by output directory. '
             'Captions come from each graph\u2019s sibling JSON when one exists; '
             'the regression gate (<code>make verify</code>) keeps them reproducible.</p>']
    for gdir in sorted(groups):
        parts.append(f'<h2>{gdir}</h2>')
        for fname, cap, url in groups[gdir]:
            label = html.escape(cap) if cap else html.escape(os.path.splitext(fname)[0])
            parts.append(
                f'<figure style="margin:1.2em 0"><a href="{url}">'
                f'<img src="{url}" alt="{label}" loading="lazy" '
                f'style="max-width:100%;border:1px solid #d7dee8"></a>'
                f'<figcaption style="font-size:.85rem;color:#5b6b7f">{label}</figcaption></figure>')
    return "\n".join(parts)

SITE_CSS = r"""
:root { --ink:#1c2430; --accent:#2c5f8a; --deep:#16324f; --paper-bg:#fbfcfd; --line:#d7dee8; }
* { box-sizing:border-box; }
body { font-family:'DejaVu Serif',Georgia,serif; font-size:17px; line-height:1.6;
  color:var(--ink); background:var(--paper-bg); margin:0; }
.topbar { position:sticky; top:0; z-index:9; background:#102a43; color:#cfe3f2;
  font-family:'DejaVu Sans',system-ui,sans-serif; padding:10px 22px; display:flex;
  gap:18px; align-items:center; flex-wrap:wrap; box-shadow:0 1px 6px rgba(16,42,67,.35); }
.topbar a { color:#cfe3f2; text-decoration:none; font-size:.92rem; letter-spacing:.3px; }
.topbar a:hover { color:#fff; border-bottom:1px solid #7fb2d9; }
.topbar .brand { font-weight:bold; color:#fff; font-size:1.02rem; margin-right:auto; }
main { max-width:860px; margin:0 auto; padding:34px 22px 60px; }
h1,h2,h3,h4 { font-family:'DejaVu Sans',system-ui,sans-serif; color:var(--deep);
  line-height:1.3; }
h1 { font-size:1.9rem; border-bottom:2.5px solid var(--accent); padding-bottom:.3em; margin-top:.4em; }
h2 { font-size:1.45rem; color:#23507a; margin-top:1.6em; }
h3 { font-size:1.18rem; } h4 { font-size:1.02rem; }
p { margin:.7em 0; text-align:justify; }
a { color:var(--accent); }
ul,ol { padding-left:1.5em; } li{margin:.3em 0;}
hr { border:none; border-top:1px solid var(--line); margin:2em 0; }
blockquote { border-left:3px solid var(--accent); margin:1em 0; padding:.4em 1.1em;
  background:#f2f6fa; color:#33475e; }
table { border-collapse:collapse; width:100%; margin:1em 0; font-size:.86rem;
  font-family:'DejaVu Sans',system-ui,sans-serif; display:block; overflow-x:auto; }
th { background:var(--accent); color:#fff; text-align:left; padding:7px 9px; border:1px solid #24506f; }
td { border:1px solid var(--line); padding:6px 9px; vertical-align:top; }
tr:nth-child(even) td { background:#f4f7fa; }
pre { background:#f4f6f8; border:1px solid #dde4ec; border-left:3px solid var(--accent);
  font-family:'DejaVu Sans Mono',monospace; font-size:.8rem; line-height:1.5;
  padding:12px 14px; white-space:pre-wrap; word-break:break-word; color:#243b53; }
code { font-family:'DejaVu Sans Mono',monospace; font-size:.86em; background:#eef1f5;
  padding:1px 4px; border-radius:3px; color:#24435f; }
pre code { background:none; padding:0; }
.math-display { text-align:center; margin:1.1em 0; font-size:1.06em; overflow-x:auto; }
.math-inline { white-space:nowrap; } math { font-size:104%; }
.pagenav { font-family:'DejaVu Sans',system-ui,sans-serif; display:flex;
  justify-content:space-between; gap:12px; margin-top:3em; border-top:1px solid var(--line);
  padding-top:14px; font-size:.9rem; }
.pagenav a { text-decoration:none; color:var(--accent); }
.docmeta { color:#5b6b7f; font-family:'DejaVu Sans',system-ui,sans-serif; font-size:.82rem;
  margin-bottom:1.4em; }
footer.sitefoot { text-align:center; color:#8a94a6; font-size:.8rem;
  font-family:'DejaVu Sans',system-ui,sans-serif; padding:1.5em 0 2.5em; }
@media (max-width:640px){ main{padding:20px 14px 40px;} .topbar{gap:10px;padding:8px 12px;} }
"""

PAGE_TMPL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Allocative Dynamics</title>
<link rel="stylesheet" href="{css_rel}">
</head>
<body>
<nav class="topbar">
  <span class="brand">Allocative Dynamics (SCAD)</span>
  <a href="{idx_href}">Index</a>
  <a href="{dl}gallery.html">Graph gallery</a>
  <a href="{dl}downloads/Allocative_Dynamics_theory.pdf" download>Volume PDF</a>
  <a href="{dl}downloads/Allocative_Dynamics_MAPs_poster.pdf" download>Poster PDF</a>
  <a href="{repo}" rel="noopener">GitHub</a>
</nav>
<main>{body}
<div class="pagenav">
  {prev_next}
</div>
</main>
<footer class="sitefoot">Built {stamp} from the corpus at <a href="{repo}">glassresistor/allocative-dynamics</a> · regression gate: <code>make verify</code></footer>
</body>
</html>
"""


def main():
    if os.path.exists(SITE_DIR):
        shutil.rmtree(SITE_DIR)
    pages = corpus_docs()
    n_pages = len(pages)
    for sub in ("docs", "downloads", "assets"):
        os.makedirs(os.path.join(SITE_DIR, sub), exist_ok=True)

    built = []
    for i, (out_rel, src_md) in enumerate(pages):
        text = open(src_md, encoding="utf-8").read().strip()
        title = first_h1(text, os.path.splitext(os.path.basename(src_md))[0])
        _ID_COUNTS.clear()
        body = add_heading_ids(convert_file(text))

        page_dir = os.path.dirname(out_rel)          # "" for index.html, else "docs"
        in_docs = bool(page_dir)
        idx_href = "../index.html" if in_docs else "index.html"
        dl_prefix = "../" if in_docs else ""

        body_html = rewrite_links(body, src_md, page_dir)
        body_html, _n_img = rewrite_images(body_html, src_md, out_rel)

        nav_bits = []
        if i > 0:
            prev_url = os.path.relpath(os.path.join(SITE_DIR, pages[i - 1][0]),
                                       start=os.path.join(SITE_DIR, page_dir))
            nav_bits.append(f'<a href="{prev_url}">← previous</a>')
        if i < n_pages - 1:
            next_url = os.path.relpath(os.path.join(SITE_DIR, pages[i + 1][0]),
                                       start=os.path.join(SITE_DIR, page_dir))
            nav_bits.append(f'<a href="{next_url}">next →</a>')
        if not nav_bits:
            nav_bits = ["<span></span>", "<span></span>"]
        while len(nav_bits) < 2:
            nav_bits.insert(0, "<span></span>")
        prev_next = f'<span>{nav_bits[0]}</span><span>{nav_bits[-1]}</span>'

        docmeta = (f'<div class="docmeta">Part {i} of {n_pages - 1} · source: <code>{src_md}</code></div>'
                   if i > 0 else "")

        page_html = PAGE_TMPL.format(
            title=title,
            css_rel=("../assets/site.css" if in_docs else "assets/site.css"),
            idx_href=idx_href, dl=dl_prefix, repo=REPO_URL,
            body=docmeta + body_html,
            prev_next=prev_next,
            stamp=datetime.datetime.now().strftime("%Y-%m-%d %H:%M"))
        open(os.path.join(SITE_DIR, out_rel), "w", encoding="utf-8").write(page_html)
        built.append(out_rel)

    with open(os.path.join(SITE_DIR, "assets", "site.css"), "w", encoding="utf-8") as f:
        f.write(SITE_CSS)

    # ---- graph gallery + full image tree (Pages integration) --------------
    n_imgs = copy_image_tree()
    gallery_html = PAGE_TMPL.format(
        title="Graph gallery", css_rel="assets/site.css", idx_href="index.html",
        dl="", repo=REPO_URL, body=build_gallery_html(),
        prev_next='<span></span><span></span>',
        stamp=datetime.datetime.now().strftime("%Y-%m-%d %H:%M"))
    open(os.path.join(SITE_DIR, "gallery.html"), "w", encoding="utf-8").write(gallery_html)

    pdfs = sorted(f for f in os.listdir(".") if f.endswith(".pdf"))
    for fname in pdfs:
        shutil.copy2(fname, os.path.join(SITE_DIR, "downloads", fname))

    print(f"site built: {len(built)} pages + gallery -> _site/ (+{n_imgs} images, +{len(pdfs)} PDF downloads)")
    return 0


if __name__ == "__main__":
    sys.exit(main())