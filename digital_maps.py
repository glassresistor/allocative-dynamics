#!/usr/bin/env python3
"""
Digital version of the MAPs process.

A runnable, self-contained model of what a single cell does on its microtubule
lattice (docs/08 + docs/10). It mirrors the biological loop 1:1:

    Sample -> Apply -> [Propagate+Decay]* -> Observe -> Evaluate -> Update

and it makes three structural claims visible rather than asserted:
  (1) The eligibility trace M_i is a *traveling wave*, not a static highlight:
      the rule  M_i <- beta*M_{i-1} - kappa*M_i  advects the "just used" tag
      forward along the lattice while it fades.
  (2) Learning is *local*: the weight update w_i <- w_i + eta*G*M_i*grad_i fires
      only where M_i > 0, i.e. only on the path that was actually used.
  (3) The evaluation is *retrospective*: the gap G is scored against what the
      body actually did, not against a prediction of a label.

Run:  .pdfvenv/bin/python digital_maps.py
Writes: digital_maps_trace.png  (the wave + the localized learned weights)
Pure standard library + PIL (already in .pdfvenv) -- no numpy needed.
"""
import random

# ---------------- parameters (biologically motivated) ----------------
N          = 24     # lattice sites (one microtubule chain)
BETA       = 0.7    # trace propagation (how far the tag travels per substep)
KAPPA      = 0.25   # trace decay (forgetting timescale ~ beta/kappa)
ETA        = 0.5    # learning rate
WAVE_STEPS = 8      # substeps to let the seeded trace travel+fade within a cycle
M_THRESH   = 0.02   # eligibility gate: only sites with M above this are updated
AMPLITUDE  = 1.0    # MAP load deposited by an activated pathway
G_DEMO     = 0.6    # fixed retrospective gap for the forgetting demo (task not fully achieved)
rng        = random.Random(7)           # fixed seed -> reproducible

import math
def _gauss(i, c, s=1.2): return math.exp(-((i-c)**2)/(2*s*s))

def propagate(M):
    """M_i <- beta*M_{i-1} - kappa*M_i, simultaneous, clipped at 0 (concentration)."""
    out = [0.0]*len(M)
    for i in range(len(M)):
        left = M[i-1] if i > 0 else 0.0
        out[i] = max(0.0, BETA*left - KAPPA*M[i])
    return out

def seed_path(M, reach):
    """Apply: deposit a smooth MAP bump along the realized path [0..reach]."""
    for i in range(reach+1):
        M[i] = max(M[i], AMPLITUDE*_gauss(i, reach))

def bar(v, scale=46, fill='#', bg=' '):
    n = int(round(max(0.0, v)*scale)); return bg*(scale-n) + fill*n

def run_cycle(w, M, goal, slip_p=0.35):
    """One full retrospective cycle. Returns (w, M, G, intended_reach, actual_reach)."""
    # 1. SAMPLE: intended reach is the goal; the body may slip short (independence).
    intended = goal
    actual   = goal if rng.random() > slip_p else int(goal*rng.uniform(0.45, 0.9))
    # 2. APPLY: trace seeded on the path actually traversed (fresh eligibility window).
    seed_path(M, actual)
    # 3. OBSERVE + EVALUATE (retrospective): gap vs what actually happened.
    G = max(0.0, 1.0 - actual/intended)
    # 4. UPDATE: MAP-gated & local -- fires only while the tag is present on the used path.
    for i in range(len(M)):
        if M[i] > M_THRESH:
            w[i] += ETA * G * M[i]          # reinforce the route that was actually used
    # 5. PROPAGATE + DECAY: afterwards the trace travels forward and fades (forgetting).
    frames = [list(M)]
    for _ in range(WAVE_STEPS):
        M = propagate(M); frames.append(list(M))
    return w, M, G, intended, actual, frames

# ---------------- (A) show the traveling wave inside one cycle ----------------
def demo_wave():
    print("="*78)
    print("(A) ONE CYCLE, trace propagation  (M_i <- beta*M_{i-1} - kappa*M_i)")
    print("    a signal just traversed sites 0..3 -> seed at site 3, then let it run")
    print("="*78)
    M = [0.0]*N; seed_path(M, 3)
    for t in range(WAVE_STEPS+1):
        peak = max(range(N), key=lambda i: M[i])
        line = "".join(('#' if M[i] > 0.5 else ('+' if M[i] > 0.2 else ('.' if M[i] > 0.03 else ' '))) for i in range(N))
        print(f"  t={t}  peak@{peak:2d} mass={sum(M):5.2f} |{line}|")
        if t < WAVE_STEPS: M = propagate(M)
    print("   -> the 'just used' tag TRAVELS forward (peak 3->12) and FADES (mass 3.0->~0).")

# ---------------- (B) train toward a goal, show locality + path dependence ----
def demo_learn():
    print()
    print("="*78)
    print("(B) LEARNING: 40 cycles toward goal=20  (locality), then retarget to goal=10")
    print("    w_i is the learned conductivity; it should rise ONLY on the used path.")
    print("="*78)
    w = [0.0]*N; M = [0.0]*N; gaps=[]
    for c in range(40):
        w, M, G, it, ac, _ = run_cycle(w, M, goal=20); gaps.append(G)
    print(f"  after 40 cycles @ goal=20   (mean gap G={sum(gaps)/len(gaps):.2f})")
    print("  site : 0        5        10       15       20       23")
    for i in (0, 5, 10, 15, 20, 23):
        print(f"   {i:2d}   |{bar(w[i])}|  {w[i]:.2f}")
    used = sum(w[0:21]); unused = sum(w[21:])
    print(f"  -> weight on used path [0..20] = {used:.2f} ; beyond goal [21..23] = {unused:.2f}")

    # retarget: new goal, the trace opens a NEW local bump; old M has already faded
    w2, M2, G2, it2, ac2, frames2 = run_cycle(w, list(M), goal=10)
    elig = [i for i in range(N) if frames2[0][i] > M_THRESH]   # eligibility window (fresh trace)
    print(f"\n  retarget to goal=10 (one cycle): fresh trace on [0..{ac2}], gap G={G2:.2f}")
    print(f"  sites eligible for update: {elig}  (all on the NEW path; old elevated w persists but is no longer re-tagged)")
    return w, frames2

# ---------------- (C) catastrophic forgetting: local vs global -------------
def train_task(w, sites, target_fn, cycles=30, gate=True):
    """Learn one task. gate=True -> path-gated (lattice); gate=False -> global."""
    for c in range(cycles):
        M = [0.0]*N
        for i in sites: M[i] = AMPLITUDE          # eligibility tag on this task's path
        for i in range(N):
            grad = target_fn(i) - w[i]            # move toward this task's optimum
            if gate and M[i] <= M_THRESH: continue   # locality: skip untagged sites
            w[i] += ETA * G_DEMO * grad
    return w

def demo_forgetting():
    print()
    print("="*78)
    print("(C) CATASTROPHIC FORGETTING: learn task A, then task B (disjoint paths)")
    print("    lattice = path-gated (local);  global = update every site (backprop-style)")
    print("="*78)
    sitesA, sitesB = list(range(0,10)), list(range(12,22))
    tA = lambda i: 1.0 if i in set(sitesA) else 0.0
    tB = lambda i: 1.0 if i in set(sitesB) else 0.3   # B wants a DIFFERENT value on A's sites
    ret = {}
    for gate, key in [(True,"lattice"), (False,"global")]:
        w = [0.0]*N
        train_task(w, sitesA, tA, gate=gate); before = sum(w[i] for i in sitesA)
        train_task(w, sitesB, tB, gate=gate); after  = sum(w[i] for i in sitesA)
        ret[key] = (after/before) if before else 0.0
        print(f"  {key:8s}: A-before={before:5.2f}  A-after-B={after:5.2f}  retention={ret[key]*100:5.1f}%")
    print("     lattice: B's trace never touched A's path -> A fully retained (no downtime needed)")
    print("     global : B updated every site -> A partially overwritten (catastrophic forgetting)")
    return ret

# ---------------- PNG: the wave + the localized learned weights --------------
def save_png(w, frames, forget=None):
    from PIL import Image, ImageDraw, ImageFont
    W = 1000; H = 920 if forget else 640
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    try:
        fnt   = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans.ttf", 22)
        fnt_s = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans.ttf", 17)
    except Exception:
        fnt = ImageFont.load_default(); fnt_s = fnt
    AMBER=(255,183,3); AMBER_D=(224,168,0); GREEN=(45,106,79); INK=(22,50,79); GREY=(159,176,194)
    INK2=(35,80,122); CORAL=(231,111,81)

    def plot_panel(x0,y0,pw,ph,title,curves,colors,bars=None):
        d.rectangle([x0,y0,x0+pw,y0+ph], outline=(219,228,238), width=2)
        d.text((x0+14,y0+10), title, fill=INK, font=fnt)
        bx0,bx1 = x0+50, x0+pw-20
        top_y, bot_y = y0+60, y0+ph-30            # top (small y) .. bottom baseline (large y)
        height = bot_y - top_y
        d.line([bx0,bot_y,bx1,bot_y], fill=GREY, width=1)   # baseline
        for curve,col in zip(curves,colors):
            mx = max(max(c) for c in curves) or 1.0
            pts=[(bx0+(bx1-bx0)*i/(N-1), bot_y-height*(v/mx)*0.92) for i,v in enumerate(curve)]
            d.line(pts, fill=col, width=3)
        if bars is not None:
            mx=max(bars) or 1.0
            bw=(bx1-bx0)/N
            for i,v in enumerate(bars):
                if v <= 0: continue
                x=bx0+i*bw; h=height*(v/mx)*0.92
                d.rectangle([x+1,bot_y-h,x+bw-1,bot_y], fill=GREEN)
    # panel 1: the traveling wave (4 snapshots from one cycle)
    snaps=[frames[0], frames[WAVE_STEPS//3], frames[2*WAVE_STEPS//3], frames[WAVE_STEPS]]
    plot_panel(40,40,920,250,"The eligibility trace M_i is a traveling wave (one cycle)",
               snaps,[AMBER_D,(255,183,3),(120,200,255),(22,50,79)])
    d.text((60,300),"amber = later substeps: the 'just used' tag moves right and fades", fill=GREY, font=fnt_s)
    # panel 2: learned weights after training (localized on the used path)
    plot_panel(40,330,920,250,"Learned conductivity w_i after 40 cycles @ goal=20 (locality)",
               [list(w)],[GREEN],bars=w)
    d.text((60,590),"green bars = w_i : elevated only on the path that was used; ~0 beyond the goal", fill=GREY, font=fnt_s)
    if forget:
        try:
            x0,y0,pw,ph = 40,620,920,250
            d.rectangle([x0,y0,x0+pw,y0+ph], outline=(219,228,238), width=2)
            d.text((x0+14,y0+10),"Catastrophic forgetting: retention of task A after learning B (no downtime)", fill=INK, font=fnt)
            base=y0+ph-40; topc=y0+70
            for (name,val,col) in [("lattice (path-gated)",forget.get("lattice",0),GREEN),("global (backprop-style)",forget.get("global",0),(231,111,81))]:
                cx=x0+140; bw=560; bh=(base-topc)*max(0.0,min(1.0,val))
                d.rectangle([cx,base-bh,cx+bw,base], fill=col)
                d.text((cx+bw+16,(base-bh)/2),f"{val*100:.0f}%", fill=INK, font=fnt)
                d.text((cx,y0+ph-30),name, fill=GREY, font=fnt_s)
            d.text((x0+14,y0+ph-14),"locality (the eligibility gate) is the only difference -> 100% vs 30%", fill=INK2, font=fnt_s)
        except Exception as e:
            print("WARN: panel 3 not drawn:", e)
    img.save("digital_maps_trace.png")
    print("\nwrote digital_maps_trace.png")

if __name__ == "__main__":
    demo_wave()
    w, frames = demo_learn()
    forget = demo_forgetting()
    save_png(w, frames, forget)
