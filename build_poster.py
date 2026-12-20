#!/usr/bin/env python3
"""Generate a single-page poster (A3 landscape) showing the full MAPs process
in a simple cell (one neuron) and in a collection of neurons (nesting).
Renders to Allocative_Dynamics_MAPs_poster.pdf via WeasyPrint."""
import math, os

INK="#16324f"; INK2="#23507a"; BLUE="#2c5f8a"
AMBER="#ffb703"; AMBER_D="#e0a800"; GREEN="#2d6a4f"
CORAL="#e76f51"; IDLE="#c3d0de"; GREY="#9fb0c2"
PANELBG="#f4f8fc"; LINE="#dbe4ee"; WHITE="#ffffff"

def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def gauss(n,c,sigma=1.3):
    v=[math.exp(-((i-c)**2)/(2*sigma**2)) for i in range(n)]
    mx=max(v) or 1; return [x/mx for x in v]

def node(x,y,r,fill=AMBER,op=1.0,ring=AMBER_D,ringw=2.0):
    o=f' opacity="{op:.2f}"' if op<1 else ''
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"{o}/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{ring}" stroke-width="{ringw}"/>')

def label(x,y,txt,size=16,anchor='middle',color=INK,weight='normal',italic=False):
    st=f' font-style="italic"' if italic else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'fill="{color}" font-weight="{weight}"{st}>{esc(txt)}</text>')

def sub(base,s):  # base + subscript, resets baseline after
    return f'{base}<tspan dy="4" font-size="68%">{esc(s)}</tspan><tspan dy="-4"></tspan>'

def arrow(x1,y1,x2,y2,color=GREY,w=3,head=10,dash=None):
    ang=math.atan2(y2-y1,x2-x1)
    a1=(x2-head*math.cos(ang-math.pi/7), y2-head*math.sin(ang-math.pi/7))
    a2=(x2-head*math.cos(ang+math.pi/7), y2-head*math.sin(ang+math.pi/7))
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{color}" stroke-width="{w}"{d} stroke-linecap="round"/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {a1[0]:.1f},{a1[1]:.1f} {a2[0]:.1f},{a2[1]:.1f}" fill="{color}"/>')

def trace_wave(pts,M,y0,h):
    base=y0+50
    top=[(x, y0-h*max(0,min(1,m))) for (x,y),m in zip(pts,M)]
    d=(f"M {pts[0][0]-10:.1f} {base:.1f} "
       + " ".join(f"L {x:.1f} {ty:.1f}" for x,ty in top)
       + f" L {pts[-1][0]+10:.1f} {base:.1f} Z")
    return (f'<path d="{d}" fill="{AMBER}" opacity="0.26"/>'
            f'<path d="{d}" fill="none" stroke="{AMBER_D}" stroke-width="1.5" opacity="0.7"/>')

def lattice(x0,y0,n,gap,r,M,update_edges=(),wave=True,h=95):
    pts=[(x0+i*gap,y0) for i in range(n)]
    s=[]
    if wave: s.append(trace_wave(pts,M,y0,h))
    for i in range(n-1):
        up=(i,i+1) in update_edges
        x1,y1=pts[i]; x2,y2=pts[i+1]
        s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                 f'stroke="{GREEN if up else IDLE}" stroke-width="{6.5 if up else 3.0}" stroke-linecap="round"/>')
    for i,(x,y) in enumerate(pts):
        m=M[i] if i<len(M) else 0
        s.append(node(x,y,r,AMBER,0.15+0.85*max(0,min(1,m)), GREY if m<0.06 else AMBER_D))
    return ''.join(s), pts

def chip(x,y,w,h,txt,fill=WHITE,stroke=LINE,tcolor=INK2,size=13,weight='bold'):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
            f'{label(x+w/2,y+h/2+size*0.36,txt,size=size,color=tcolor,weight=weight)}')

# ================= PANEL A : ONE NEURON =================
def panel_a():
    s=[]
    s.append(f'<rect x="14" y="14" width="692" height="520" rx="18" fill="{WHITE}" stroke="{LINE}" stroke-width="2"/>')
    # region label
    s.append(label(34,46,"ONE NEURON",size=20,color=INK2,anchor='start',weight='bold'))
    s.append(label(196,46,"· microtubule lattice  (~10 µm)",size=15,color=GREY,anchor='start',italic=True))
    M=gauss(8,2)
    lat,pts=lattice(95,250,8,74,17,M,update_edges={(1,2),(2,3),(3,4)},h=100)
    s.append(lat)
    # entry arrow (sampled candidate)
    s.append(arrow(34,250,74,250,color=BLUE,w=4,head=11))
    s.append(label(30,232,"sampled",size=13,color=BLUE,anchor='start'))
    s.append(label(30,246,"candidate",size=13,color=BLUE,anchor='start'))
    # outcome marker at right
    x7=pts[7][0]
    s.append(f'<circle cx="{x7+26}" cy="250" r="9" fill="none" stroke="{CORAL}" stroke-width="3"/>')
    s.append(f'<circle cx="{x7+26}" cy="250" r="3.5" fill="{CORAL}"/>')
    s.append(label(x7+26,286,"actual outcome",size=13,color=CORAL))
    # "just used" tag above node2 (peak)
    x2=pts[2][0]
    s.append(f'<line x1="{x2}" y1="150" x2="{x2}" y2="132" stroke="{AMBER_D}" stroke-width="1.5"/>')
    s.append(label(x2,124,"just used",size=14,color="#8a6d00",weight='bold'))
    s.append(label(x2,109,f'Mᵢ = 1',size=13,color="#8a6d00"))
    # propagation arrow along nodes 1->3 (above wave)
    x1,x3=pts[1][0],pts[3][0]
    s.append(arrow(x1,205,x3,205,color=AMBER_D,w=3.5,head=9))
    s.append(f'<text x="{(x1+x3)/2:.1f}" y="196" font-size="14" text-anchor="middle" fill="#8a6d00" font-weight="bold">'
             f'β · {sub("M","i−1")} travels forward</text>')
    # decay note near node5 (low M)
    x5=pts[5][0]
    s.append(f'<line x1="{x5}" y1="276" x2="{x5}" y2="300" stroke="{GREY}" stroke-width="1.5"/>')
    s.append(label(x5,318,"−κ · Mᵢ",size=14,color=INK))
    s.append(label(x5,334,"fades it out",size=12.5,color=GREY))
    # locality badge -> untouched nodes 6/7
    bx,by,bw,bh=470,352,214,44
    s.append(chip(bx,by,bw,bh,"untouched sites: Mᵢ ≈ 0 → no change",fill="#eef3f8",stroke=LINE,tcolor=INK2,size=13.5))
    x6=pts[6][0]
    s.append(arrow(bx+bw/2,by,x6+6,268,color=GREY,w=2.5,head=8,dash="5 4"))
    # formula box (bottom)
    fy=432
    s.append(f'<rect x="60" y="{fy}" width="600" height="74" rx="12" fill="#f2f6fa" stroke="{LINE}" stroke-width="1.5"/>')
    s.append(label(360,fy+28,"the MAP-gated learning step",size=13,color=GREY,italic=True))
    s.append(f'<text x="250" y="{fy+58}" font-size="20" text-anchor="middle" fill="{INK}" font-weight="bold">'
             f'{sub("w","i")} ← {sub("w","i")} + η · G · {sub("M","i")} · {sub("∇","i")}G</text>')
    s.append(f'<text x="530" y="{fy+58}" font-size="20" text-anchor="middle" fill="{INK}" font-weight="bold">'
             f'{sub("M","i")} ← β · {sub("M","i−1")} − κ · {sub("M","i")}</text>')
    return s

# ================= PANEL B : COLLECTION OF NEURONS =================
def level_chip(x,y,txt):
    w=len(txt)*8.2+22
    return (f'<rect x="{x}" y="{y-13}" width="{w:.0f}" height="26" rx="13" fill="#eaf1f8" stroke="#cfe0ef" stroke-width="1.4"/>'
            f'{label(x+w/2,y+5,txt,size=14,color=INK2,weight="bold")}')

def panel_b():
    s=[]
    s.append(f'<rect x="14" y="14" width="692" height="520" rx="18" fill="{WHITE}" stroke="{LINE}" stroke-width="2"/>')
    s.append(label(34,48,"A COLLECTION OF NEURONS",size=20,color=INK2,anchor='start',weight='bold'))
    s.append(label(706,48,"nesting composes intelligence — it does not create it",size=13.5,
                   color=GREEN,anchor='end',italic=True))

    # LEVEL 2 (organ) top — y=135, wave 63..185
    y2=135; M2=gauss(6,2.4,sigma=1.7); lat2,_=lattice(215,y2,6,90,15,M2,h=72)
    s.append(level_chip(18,y2,"LEVEL 2 · lobe / organ"))
    s.append(lat2)

    # LEVEL 1 (column) mid — y=290, wave 218..340
    y1=290; M1=gauss(5,2,sigma=1.4); lat1,_=lattice(215,y1,5,92,14,M1,h=72)
    s.append(level_chip(18,y1,"LEVEL 1 · cortical column"))
    s.append(lat1)

    # LEVEL 0 (three single neurons) bottom — y=420, wave 374..470
    y0=420; M0=gauss(4,1.5,sigma=1.0); centers=[]
    for x0 in (205,380,555):
        l,p=lattice(x0,y0,4,46,11,M0,h=46)
        s.append(l); centers.append(p[1][0])
    s.append(level_chip(18,y0,"LEVEL 0 · single neurons"))

    # upward nesting arrows (level0 -> level1 -> level2), in the gaps
    for xc in centers:
        s.append(arrow(xc,368,xc,346,color=GREY,w=3,head=9,dash="6 5"))
    s.append(arrow(399,212,399,190,color=GREY,w=3.5,head=10,dash="6 5"))

    # bottom band: the scale-invariance result + message
    s.append(label(360,506,"loop time and environment time both grow by kⁿ  →  they cancel",
                   size=12.5,color=GREY,italic=True))
    s.append(f'<text x="360" y="528" font-size="17" text-anchor="middle" fill="{INK}" font-weight="bold">'
             f'{sub("τ","n")} = k · {sub("τ","n−1")}      ⇒      α{sub("n","")} = α{sub("0","")}</text>')
    return s

# ================= HTML / CSS =================
STEPS=[
 ("APPLY","commit the sampled candidate to the lattice; a pathway activates"),
 ("TRACE","Mᵢ > 0 on the used path — it propagates forward (β·Mᵢ₋₁)"),
 ("EVALUATE","retrospective gap G = intention vs actual outcome (not a prediction)"),
 ("UPDATE","MAP-gated & local: wᵢ ← wᵢ + η·G·Mᵢ·∇ᵢG — only used sites move"),
 ("DECAY","Mᵢ fades (−κ·Mᵢ); memory timescale = β/κ; loop repeats"),
]

def step_card(i,title,cap):
    return f'''<div class="step">
      <div class="num">{i}</div>
      <div class="stitle">{title}</div>
      <div class="scap">{cap}</div>
    </div>'''

CSS=r"""
@page { size: 420mm 297mm; margin: 0; }
* { box-sizing: border-box; margin:0; padding:0; }
html,body { width:420mm; height:297mm; }
body { font-family:'DejaVu Sans',sans-serif; color:#1c2430; background:#eef2f7;
  -weasy-hyphens:none; }
.page { width:420mm; height:297mm; padding:6mm 8mm; display:flex; flex-direction:column;
  background:linear-gradient(160deg,#ffffff 0%,#f3f7fb 100%); overflow:hidden; }

.banner { height:44mm; display:flex; flex-direction:column; justify-content:center;
  border-bottom:2.5px solid #2c5f8a; padding-bottom:4mm; }
.kicker { font-size:9pt; letter-spacing:3px; text-transform:uppercase; color:#7fb2d9; font-weight:bold; }
h1 { font-size:30pt; color:#16324f; line-height:1.05; margin:1mm 0 1.5mm; }
.sub { font-family:'DejaVu Serif',serif; font-size:11.5pt; color:#33475e; max-width:360mm; line-height:1.35; }
.chips { margin-top:2.5mm; display:flex; gap:3mm; }
.chip { font-size:8.5pt; font-weight:bold; padding:1.2mm 3mm; border-radius:4mm;
  background:#eaf1f8; color:#23507a; border:1px solid #cfe0ef; }
.chip b { color:#16324f; }

.main { flex:1; display:flex; gap:5mm; margin-top:4mm; min-height:0; }
.panel { flex:1; display:flex; flex-direction:column; min-width:0; }
.panel svg { width:100%; height:auto; flex:1; }

.process { height:52mm; margin-top:4mm; background:#fbfdff; border:1.5px solid #dbe4ee;
  border-radius:6mm; padding:3.5mm 5mm; display:flex; gap:4mm; align-items:stretch; }
.steps { flex:1; display:flex; gap:2.5mm; align-items:center; }
.step { flex:1; background:#f2f6fa; border:1px solid #dbe4ee; border-radius:4mm;
  padding:2.5mm 3mm; position:relative; }
.step .num { width:7mm; height:7mm; border-radius:50%; background:#2c5f8a; color:#fff;
  font-size:11pt; font-weight:bold; text-align:center; line-height:7mm; margin-bottom:1.5mm; }
.step .stitle { font-size:9.5pt; font-weight:bold; color:#16324f; letter-spacing:.3px; }
.step .scap { font-size:7.4pt; color:#4a5b6e; line-height:1.28; margin-top:1mm; }
.arrow-between { font-size:15pt; color:#9fb0c2; text-align:center; flex:0 0 auto; width:5mm; }
.legend { flex:0 0 74mm; background:#f4f8fc; border:1px solid #dbe4ee; border-radius:4mm;
  padding:3mm 4mm; display:flex; flex-direction:column; justify-content:center; gap:2.2mm; }
.legend h3 { font-size:9pt; color:#23507a; text-transform:uppercase; letter-spacing:1px; margin-bottom:1mm; }
.lrow { display:flex; align-items:center; gap:3mm; font-size:8.2pt; color:#33475e; }
.sw { width:9mm; height:4mm; border-radius:1mm; flex:0 0 auto; }
.credit { position:absolute; bottom:2mm; right:6mm; font-size:7pt; color:#9fb0c2; }
"""

def build():
    pa=panel_a(); pb=panel_b()
    steps_html=""
    for i,(t,c) in enumerate(STEPS,1):
        steps_html+=step_card(i,t,c)
        if i<len(STEPS): steps_html+='<div class="arrow-between">→</div>'
    legend=f'''<div class="legend"><h3>Legend</h3>
      <div class="lrow"><span class="sw" style="background:#ffb703"></span> Mᵢ — eligibility trace (path just used)</div>
      <div class="lrow"><span class="sw" style="background:#2d6a4f"></span> wᵢ — updated weight (reinforced where G&gt;0)</div>
      <div class="lrow"><span class="sw" style="background:#e76f51"></span> G — retrospective gap (intention vs actual)</div>
      <div class="lrow"><span class="sw" style="background:#c3d0de"></span> untouched site (Mᵢ≈0 → no change)</div>
    </div>'''
    svgA=f'<svg viewBox="0 0 720 548" xmlns="http://www.w3.org/2000/svg">{"".join(pa)}</svg>'
    svgB=f'<svg viewBox="0 0 720 548" xmlns="http://www.w3.org/2000/svg">{"".join(pb)}</svg>'
    html=("<!DOCTYPE html><html><head><meta charset='utf-8'><style>"+CSS+"</style></head><body>"
      '<div class="page">'
      '<header class="banner">'
        '<div class="kicker">Allocative Dynamics · Poster</div>'
        '<h1>The MAPs Process</h1>'
        '<div class="sub">How path-dependent memory — the eligibility trace — makes a single cell intelligent, '
        'and how that very process composes across a collection of neurons. A neuron is already a complete '
        'intelligent unit; nesting scales its scope without degrading its quality.</div>'
        '<div class="chips">'
          '<span class="chip"><b>lattice</b> = the where</span>'
          '<span class="chip"><b>MAPs</b> = which pathway was used</span>'
          '<span class="chip"><b>retrospective loop</b> = the how</span>'
        '</div>'
      '</header>'
      '<div class="main">'
        f'<section class="panel">{svgA}</section>'
        f'<section class="panel">{svgB}</section>'
      '</div>'
      '<footer class="process"><div class="steps">'+steps_html+'</div>'+legend+'</footer>'
      '<div class="credit">Allocative Dynamics — MAPs poster · single page</div>'
      '</div></body></html>')
    open("poster_maps.html","w",encoding="utf-8").write(html)
    print("wrote poster_maps.html", len(html), "chars")
    from weasyprint import HTML
    out="Allocative_Dynamics_MAPs_poster.pdf"
    HTML(string=html, base_url=os.getcwd()).write_pdf(out)
    print("WROTE", out, os.path.getsize(out), "bytes")

if __name__=="__main__":
    build()
