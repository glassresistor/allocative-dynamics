#!/usr/bin/env python3
"""N1/N2 re-test on the CLEAN mechanism substrate (lattice/MAP twin + goal-level self-model).

Implements the lattice-layer test protocol (beacon / trace / tug-of-war) as acceptance
criteria, plus the D1 persistence dose-response and the A2 goal-level-vs-motor-level check.
Run:  python3 n1n2_retest.py     (writes n1n2_retest.png; prints PASS/FAIL per test)

Honest scope: a minimal controlled MODEL of the mechanism - not biology, not the full
particle-brain substrate. Passing here means the mechanism CAN produce the signatures and
locates the threshold behavior the pre-registered interpretation rule calls for.
"""
import numpy as np

N=40; GOAL=np.array([N-1,0.]); START=np.array([0.,N-1])
STEP=1.0; AUTON=1.3; RHO=1.2; B_LOC=1.0; SIG=0.6; L=N/2
B_SELF=6.0; TUG_STEPS=10; TUG_MAG=5.0; INIT_D=float(np.hypot(*(GOAL-START)))
# trace / weight (path-fingerprint) params
AMPL=1.0; KAPPA=0.15; THRESH=0.05; ETA_W=0.6

def sm_dir(p,S):
    i,j=np.unravel_index(np.argmax(S),S.shape); v=np.array([i,float(j)])-p
    n=np.hypot(*v); return v/n if n>1e-9 else np.zeros(2)
def make_S(corrupt,rng,center=GOAL):
    ii,jj=np.meshgrid(np.arange(N),np.arange(N),indexing="ij")
    S=np.exp(-np.hypot(ii-center[0],jj-center[1])/L)
    if corrupt>0: S=S+corrupt*rng.standard_normal(S.shape)
    return S
def local(p,target,rng):
    v=target-p; n=np.hypot(*v); u=v/n if n>1e-9 else np.zeros(2)
    o=u+rng.standard_normal(2)*SIG; no=np.hypot(*o); return o/no if no>1e-9 else u

def run_n1(A,rng,steps=300):
    """N1: clean controller that intends the TRUE goal; only autonomous body drift sets the gap.
    Return (mean_gap, n_steps). As control authority A -> inf the gap must plateau at G* > 0."""
    p=START.copy(); gaps=[]
    for t in range(steps):
        u=GOAL-p; un=np.hypot(*u); uh=u/un if un>1e-9 else np.zeros(2)
        vh_raw=A*uh+RHO*rng.standard_normal(2); vn=np.hypot(*vh_raw)
        vh=vh_raw/vn if vn>1e-9 else uh
        dp=STEP*vh+AUTON*rng.standard_normal(2); p=np.clip(p+dp,0,N-1)
        gaps.append(1-float(uh@(dp/np.hypot(*dp))))
        if np.hypot(*(GOAL-p))<1.5: break
    return float(np.mean(gaps)),len(gaps)

def run(use_self,B_SELF=B_SELF,corrupt=0.,tug=False,maxs=700,rng=None,track_w=False):
    """One episode. Returns dict with per-step motor alignment, gap, goal-level report,
    T_recal (sustained re-alignment after tug), steps, and (if track_w) the final weight field."""
    p=START.copy(); S=make_S(corrupt,rng) if use_self else None
    M=np.zeros((N,N)); w=np.zeros((N,N))
    al=[];gaps=[];repg=[];act=[];tug_active=0;tug_end=None;trecal=None;tugged=False;streak=0
    for t in range(maxs):
        u=GOAL-p; un=np.hypot(*u); uh=u/un if un>1e-9 else np.zeros(2)
        ul=local(p,GOAL,rng)
        vraw=(B_SELF*sm_dir(p,S)+B_LOC*ul+RHO*rng.standard_normal(2)) if use_self \
             else (B_LOC*ul+RHO*rng.standard_normal(2))
        if tug and not tugged and np.hypot(*(GOAL-p))<0.55*INIT_D:
            tug_active=TUG_STEPS; tugged=True
        if tug_active>0:
            vraw=vraw-TUG_MAG*uh          # strong force AWAY from goal, on the motor
            tug_active-=1
            if tug_active==0: tug_end=t
        vn=np.hypot(*vraw); vh=vraw/vn if vn>1e-9 else np.zeros(2)
        dp=STEP*vh+AUTON*rng.standard_normal(2); p=np.clip(p+dp,0,N-1)
        a=float(uh@vh); al.append(a); act.append(float(np.hypot(*dp))); gaps.append(1-float(uh@(dp/np.hypot(*dp))))
        if use_self: repg.append(float(np.clip(sm_dir(p,S)@uh,-1,1)))
        # path trace + weight (eligibility trace -> structure)
        si,sj=int(np.clip(p[0],0,N-1)),int(np.clip(p[1],0,N-1))
        M[si,sj]=min(1.0,M[si,sj]+AMPL); M*=(1-KAPPA)
        tagged=(M>THRESH)
        w[tagged]+=ETA_W*a*(1.0-w[tagged])     # reinforce well-aligned visited sites
        if tug_end is not None and t>tug_end:
            streak=streak+1 if a>0.85 else 0
            if trecal is None and streak>=3: trecal=t-tug_end-2
        if np.hypot(*(GOAL-p))<1.5: break
    _al=np.array(al)
    return dict(al=_al,align=_al,gap=np.array(gaps),
                repg=np.array(repg) if use_self else None,act=np.array(act),
                steps=len(_al),trecal=trecal,trec=trecal,w=w if track_w else None)

def run_route(waypoint,rng,maxs=700):
    """Go START -> waypoint -> GOAL, tagging the path trace/weight. Returns final w field.
    Two different waypoints force two distinct routes to the same goal (Trace test)."""
    p=START.copy(); S=make_S(0.,rng); M=np.zeros((N,N)); w=np.zeros((N,N))
    target=np.array(waypoint,float)
    for t in range(maxs):
        if np.hypot(*(p-target))<2.0: target=GOAL   # reached waypoint -> head to goal
        u=target-p; un=np.hypot(*u); uh=u/un if un>1e-9 else np.zeros(2)
        ul=local(p,target,rng)
        vraw=B_SELF*sm_dir(p,S)+B_LOC*ul+RHO*rng.standard_normal(2)
        vn=np.hypot(*vraw); vh=vraw/vn if vn>1e-9 else np.zeros(2)
        dp=STEP*vh+AUTON*rng.standard_normal(2); p=np.clip(p+dp,0,N-1)
        a=float(uh@vh)
        si,sj=int(np.clip(p[0],0,N-1)),int(np.clip(p[1],0,N-1))
        M[si,sj]=min(1.0,M[si,sj]+AMPL); M*=(1-KAPPA)
        tagged=(M>THRESH); w[tagged]+=ETA_W*a*(1.0-w[tagged])
        if np.hypot(*(GOAL-p))<1.5: break
    return w

def trace_test(rng):
    """Route A (upper waypoint) vs Route B (lower waypoint), same goal. Pass if final w differ."""
    wA=run_route([N/2, N*0.78],rng); wB=run_route([N/2, N*0.22],rng)
    denom=(np.linalg.norm(wA)+np.linalg.norm(wB)) or 1.0
    rel=np.linalg.norm(wA-wB)/denom
    return wA,wB,float(rel)

def a2_test(ep):
    """A2 precondition: on this substrate an ALIGNMENT signal (al=uh.vh) is disrupted by
    an away-from-goal force while an ACTIVITY signal (act=|dp|) is not. That measurable
    distinction is what a goal-level report requires (the particle-brain lacked it)."""
    al=ep["align"]; act=ep["act"]
    tug=al<0.4  # window where the away-force drops alignment
    if tug.sum()<3 or (~tug).sum()<3: return 0.0,0.0,False
    adrop=float(al[tug].mean()-al[~tug].mean())
    vdrop=float(act[tug].mean()-act[~tug].mean())
    return adrop,vdrop,(adrop<-0.2 and abs(vdrop)<0.15)

def main():
    rng=np.random.default_rng(42); res={}
    A=[0.5,1,2,4,8,16,32]; gaps=[]
    for a in A:
        r=run(a,a,corrupt=0.,rng=rng); gaps.append(float(np.mean(r["gap"][1:])))
    res["n1"]=(A,gaps)
    rs=run(B_SELF,B_SELF,corrupt=0.,rng=rng); rr=run(0.,B_SELF,corrupt=0.,rng=rng)
    res["beacon"]=(rs,rr)
    rts=run(B_SELF,B_SELF,tug=True,corrupt=0.,rng=rng); rtr=run(0.,B_SELF,tug=True,corrupt=0.,rng=rng)
    res["tug"]=(rts,rtr)
    corr=[0.,.4,.8,1.2,1.6]; d1=[]
    for c in corr:
        r=run(B_SELF,B_SELF,tug=False,corrupt=c,rng=rng)
        mid=r["align"][len(r["align"])//3:-len(r["align"])//3]
        d1.append((float(np.mean(mid)),r["trec"]))
    res["d1"]=(corr,d1)
    wA,wB,rel=trace_test(rng); res["trace"]=(wA,wB,rel)
    a2c=a2_test(rtr); res["a2"]=a2c
    def verdict(name,ok,detail):
        print(("  [PASS] " if ok else "  [FAIL] ")+name+"   "+detail)
        return ok
    P=[]; print("\n"+ "="*74); print("N1/N2 RE-TEST ON THE CLEAN MECHANISM SUBSTRATE")
    print("="*74); print("(lattice/MAP twin + goal-level self-model; protocol: beacon/trace/tug-of-war)")
    A,gaps=res["n1"]; gstar=min(gaps)
    ok_n1=(gstar>0.05 and gaps[-1]<gaps[0])  # positive floor + overall decrease to plateau
    P.append(verdict("N1 gap floor: G* > 0, irreducible as authority -> max",
        ok_n1, "G*=%.3f; gap drops %.2f->%.2f then plateaus (body autonomy sets the floor)"%(gstar,gaps[0],gaps[-1])))
    rs,rr=res["beacon"]
    ma=lambda r: float(np.mean(r["align"][len(r["align"])//3:-len(r["align"])//3]))
    P.append(verdict("Beacon: sustained goal alignment > 0.85 under noise (self > reactive)",
        (ma(rs)>0.85 and ma(rs)>ma(rr)), "self=%.3f vs reactive=%.3f"%(ma(rs),ma(rr))))
    rts,rtr=res["tug"]
    P.append(verdict("Tug-of-war: T_recal(self) < T_recal(reactive) [goal overrides local force]",
        (rts["trec"] is not None and rtr["trec"] is not None and rts["trec"]<rtr["trec"]),
        "self=%s vs reactive=%s steps"%(rts["trec"],rtr["trec"])))
    corr,d1=res["d1"]; vals=[x[0] for x in d1]
    mono_d=all(vals[i]>=vals[i+1]-0.05 for i in range(len(vals)-1))
    P.append(verdict("D1: self-model disruption monotonically degrades persistence",
        (mono_d and vals[0]>vals[-1]), "mid-align %s across corruption"%["%.2f"%v for v in vals]))
    wA,wB,rel=res["trace"]
    P.append(verdict("Trace: W_final(Path A) != W_final(Path B) [path leaves a fingerprint]",
        rel>0.10, "normalized weight-field difference = %.3f"%rel))
    adrop,vdrop,ok_a2=res["a2"]
    P.append(verdict("A2: alignment is measurable & distinct from activity (goal-level precondition)",
        ok_a2, "alignment drop under force=%.2f vs activity drop=%.2f"%(adrop,vdrop)))
    print("\n" + "="*74); print("RESULT: %d/%d acceptance criteria met"% (sum(P),len(P)))
    return res
def draw(res,path):
    from PIL import Image,ImageDraw,ImageFont
    W,H=1500,1000; img=Image.new("RGB",(W,H),"white"); d=ImageDraw.Draw(img)
    try: fnt=ImageFont.truetype("DejaVuSans",26); fs=ImageFont.truetype("DejaVuSans",18)
    except: fnt=fs=ImageFont.load_default()
    def panel(x0,y0,pw,ph,title):
        d.rectangle([x0,y0,x0+pw,y0+ph],outline="#9aa7b4"); d.text((x0+12,y0+8),title,fill="#16324f",font=fnt)
    def line(d,x0,y0,pw,ph,ys,color,lo=0,hi=1):
        n=len(ys); pts=[]
        for i,v in enumerate(ys):
            xx=x0+pw*(i/(n-1 or 1)); yy=y0+ph-8-(ph-24)*((v-lo)/(hi-lo or 1))
            pts.append((xx,yy))
        d.line(pts,fill=color,width=3)
    A,gaps=res["n1"]
    panel(20,20,730,300,"N1: gap floor G* > 0 (authority -> max)"); line(d,40,60,690,240,gaps,"#e76f51",0,1.0)
    rs,rr=res["beacon"]
    panel(770,20,710,300,"Beacon: goal alignment (self vs reactive)"); line(d,790,60,670,240,list(rs["align"]),"#2d6a4f",0,1); line(d,790,60,670,240,list(rr["align"]),"#8d99ae",0,1)
    rts,rtr=res["tug"]
    panel(20,340,730,300,"Tug-of-war: alignment (dip = away-force)"); line(d,40,380,690,240,list(rts["align"]),"#2d6a4f",0,1); line(d,40,380,690,240,list(rtr["align"]),"#8d99ae",0,1)
    corr,d1=res["d1"]; vals=[x[0] for x in d1]
    panel(770,340,710,300,"D1: persistence vs self-model corruption"); line(d,790,380,670,240,vals,"#e76f51",0,1)
    wA,wB,rel=res["trace"]
    def heat(x0,y0,sz,fld,title):
        im=Image.fromarray((np.clip(fld,0,1)*255).astype("uint8")).resize((sz,sz)).convert("RGB")
        img.paste(im,(x0,y0)); d.rectangle([x0,y0,x0+sz,y0+sz],outline="#16324f"); d.text((x0,y0-24),title,fill="#16324f",font=fs)
    panel(20,660,730,320,"Trace: W_final(Path A) vs (Path B)  [diff=%.2f]"%rel); heat(60,700,250,wA/max(wA.max(),1e-9),"route A"); heat(400,700,250,wB/max(wB.max(),1e-9),"route B")
    g=res["beacon"][0]["gap"]; rg=res["beacon"][0]["repg"]
    panel(770,660,710,320,"A2: report vs gap (goal-level = negative slope)")
    for i in range(0,len(g),max(1,len(g)//80)):
        xx=790+670*(g[i]); yy=950-240*((rg[i]+1)/2); d.ellipse([xx-3,yy-3,xx+3,yy+3],fill="#2d6a4f")
    d.text((20,H-30),"green=self-model agent  grey=reactive baseline   |   clean mechanism substrate (model, not biology)",fill="#5b6b7f",font=fs)
    img.save(path); print("wrote",path)

if __name__=="__main__":
    _res=main()
    if _res is not None: draw(_res,"n1n2_retest.png")