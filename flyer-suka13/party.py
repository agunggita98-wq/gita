import math
def P(x,y): return f'{x:.1f},{y:.1f}'
def circ(x,y,rx,ry=None):
    ry=ry or rx; return f'M{P(x-rx,y)} a{rx:.1f},{ry:.1f} 0 1,0 {2*rx:.1f},0 a{rx:.1f},{ry:.1f} 0 1,0 {-2*rx:.1f},0 Z'
def capsule(a,b,w1,w2):
    (x1,y1),(x2,y2)=a,b; dx,dy=x2-x1,y2-y1; L=math.hypot(dx,dy) or 1; nx,ny=-dy/L,dx/L
    r1,r2=w1/2,w2/2
    return (f'M{P(x1+nx*r1,y1+ny*r1)} L{P(x2+nx*r2,y2+ny*r2)} L{P(x2-nx*r2,y2-ny*r2)} L{P(x1-nx*r1,y1-ny*r1)} Z '
            + circ(x1,y1,r1)+' '+circ(x2,y2,r2))
def pt(o,ang,l):
    a=math.radians(ang); return (o[0]+l*math.sin(a), o[1]+l*math.cos(a))
class Fig:
    def __init__(s,x,H=300,sex='f'):
        s.x=x;s.H=H;s.sex=sex;s.paths=[]
    def build(s,lean=0,arms=((20,10),(-20,-10)),legs=((4,4),(-4,-4)),dress='gown',hair='bun',hairswing=0,headtilt=0,flare=1.0,sway=0,extras=None,lift=0):
        H=s.H;x=s.x;f=s.sex=='f'
        hip=(x,-H*0.50-lift)
        T=H*0.31  # hip->shoulder
        sh=pt(hip,180+lean,T)
        sw=H*(0.10 if f else 0.115); hw=H*(0.085 if f else 0.08); ww=H*(0.055 if f else 0.075)
        la=math.radians(lean); ux,uy=math.cos(la),-math.sin(la)  # shoulder axis
        # hmm rotate axis by lean (lean positive tilts top to right)
        ux,uy=math.cos(math.radians(-lean)),math.sin(math.radians(-lean))
        ux,uy=math.cos(math.radians(lean)),-math.sin(math.radians(lean))*-1
        Ls=(sh[0]-sw*ux,sh[1]-sw*uy);Rs=(sh[0]+sw*ux,sh[1]+sw*uy)
        wst=((hip[0]+sh[0])/2+0,(hip[1]*0.62+sh[1]*0.38))
        Lw=(wst[0]-ww,wst[1]);Rw=(wst[0]+ww,wst[1]);Lh=(hip[0]-hw,hip[1]);Rh=(hip[0]+hw,hip[1])
        # legs
        ul=H*0.25;ll=H*0.235
        for side,(a1,a2) in zip((-1,1),legs):
            h0=(hip[0]+side*hw*0.5,hip[1]); k=pt(h0,a1,ul); an=pt(k,a2,ll)
            tw=H*(0.085 if f else 0.1)
            s.paths.append(capsule(h0,k,tw,H*(0.058 if f else 0.075))); s.paths.append(capsule(k,an,H*(0.056 if f else 0.07),H*(0.032 if f else 0.05)))
            fd=1 if a2<=0 else 1
            toe=(an[0]+H*0.055*(1 if side>0 or a2>0 else 1)*(1 if s.x<9999 else 1),an[1]+H*(0.02 if f else 0.012))
            s.paths.append(capsule(an,(an[0]+H*0.05,an[1]+H*(0.025 if f else 0.008)),H*0.03,H*0.022))
        # torso
        neck=(sh[0],sh[1]-H*0.035)
        s.paths.append(f'M{P(*Ls)} C{P(Ls[0]-2,Ls[1]+H*0.06)} {P(Lw[0]-H*0.01,Lw[1]-H*0.05)} {P(*Lw)} '
                       f'C{P(Lw[0]-1,Lw[1]+H*0.04)} {P(Lh[0],Lh[1]-H*0.04)} {P(*Lh)} L{P(*Rh)} '
                       f'C{P(Rh[0],Rh[1]-H*0.04)} {P(Rw[0]+1,Rw[1]+H*0.04)} {P(*Rw)} '
                       f'C{P(Rw[0]+H*0.01,Rw[1]-H*0.05)} {P(Rs[0]+2,Rs[1]+H*0.06)} {P(*Rs)} '
                       f'Q{P(sh[0]+sw*0.3,sh[1]-H*0.01)} {P(neck[0]+H*0.02,neck[1])} L{P(neck[0]-H*0.02,neck[1])} Q{P(sh[0]-sw*0.3,sh[1]-H*0.01)} {P(*Ls)} Z')
        # head
        hr=H*0.062; hc=pt(neck,180+lean*1.2+headtilt,hr*1.15)
        s.paths.append(capsule(neck,(sh[0],sh[1]+H*0.01),H*0.04,H*0.045))
        s.paths.append(circ(hc[0],hc[1],hr*0.86,hr))
        if f:
            if hair=='bun': s.paths.append(circ(hc[0]-hr*0.25,hc[1]-hr*0.95,hr*0.48))
            if hair=='long':
                tip=(hc[0]+hairswing*H*0.05,sh[1]+H*0.09)
                s.paths.append(f'M{P(hc[0]-hr*0.95,hc[1]-hr*0.2)} C{P(hc[0]-hr*1.1,hc[1]+hr*1.3)} {P(tip[0]-hr*1.1,tip[1]-hr)} {P(tip[0]-hr*0.6,tip[1])} '
                               f'Q{P(tip[0],tip[1]+hr*0.4)} {P(tip[0]+hr*0.7,tip[1])} C{P(tip[0]+hr*1.1,tip[1]-hr)} {P(hc[0]+hr*1.1,hc[1]+hr*1.3)} {P(hc[0]+hr*0.95,hc[1]-hr*0.2)} Z')
            if hair=='pony':
                base=(hc[0]-hr*0.7,hc[1]-hr*0.5); tip=(base[0]-hr*1.4+hairswing*hr,base[1]+hr*2.4)
                s.paths.append(f'M{P(base[0]-hr*0.2,base[1]-hr*0.3)} Q{P(base[0]-hr*1.6,base[1])} {P(*tip)} Q{P(base[0]-hr*0.4,base[1]+hr*0.8)} {P(base[0]+hr*0.3,base[1]+hr*0.2)} Z')
            if hair=='bob':
                s.paths.append(f'M{P(hc[0],hc[1]-hr*1.08)} C{P(hc[0]+hr*1.25,hc[1]-hr*1.08)} {P(hc[0]+hr*1.2,hc[1]+hr*0.7)} {P(hc[0]+hr*1.05,hc[1]+hr*1.1)} L{P(hc[0]-hr*1.05,hc[1]+hr*1.1)} C{P(hc[0]-hr*1.2,hc[1]+hr*0.7)} {P(hc[0]-hr*1.25,hc[1]-hr*1.08)} {P(hc[0],hc[1]-hr*1.08)} Z')
        # dress
        if f and dress:
            hemY = 0 if dress=='gown' else -H*0.27
            fl=H*(0.20 if dress=='gown' else 0.13)*flare
            sx=sway*H*0.06
            s.paths.append(f'M{P(Lw[0]-1,Lw[1])} C{P(Lh[0]-H*0.03,Lh[1])} {P(hip[0]-fl*0.8+sx,hemY-H*0.12)} {P(hip[0]-fl+sx,hemY)} '
                           f'Q{P(hip[0]+sx,hemY+H*0.025)} {P(hip[0]+fl+sx,hemY)} C{P(hip[0]+fl*0.8+sx,hemY-H*0.12)} {P(Rh[0]+H*0.03,Rh[1])} {P(Rw[0]+1,Rw[1])} Z')
        if not f:  # jacket hem
            s.paths.append(f'M{P(Lw[0]-2,Lw[1])} L{P(Lh[0]-H*0.012,Lh[1]+H*0.06)} L{P(Rh[0]+H*0.012,Rh[1]+H*0.06)} L{P(Rw[0]+2,Rw[1])} Z')
        # arms
        ua=H*0.17;fa=H*0.155
        s.hands=[]
        for S,(a1,a2) in zip((Ls,Rs),arms):
            e=pt(S,a1,ua); w=pt(e,a2,fa); hnd=pt(w,a2,H*0.035)
            s.paths.append(capsule(S,e,H*(0.05 if f else 0.06),H*0.04)); s.paths.append(capsule(e,w,H*0.04,H*0.028))
            s.paths.append(capsule(w,hnd,H*0.032,H*0.022)); s.hands.append(hnd)
        if extras: extras(s)
        return s
def glass(s,i,up=True):
    x,y=s.hands[i];H=s.H
    s.paths.append(f'M{P(x-1.2,y)} L{P(x-1.2,y-H*0.05)} L{P(x-H*0.022,y-H*0.052)} L{P(x+H*0.022,y-H*0.052)} L{P(x+1.2,y-H*0.05)} L{P(x+1.2,y)} Z')
    s.paths.append(f'M{P(x-H*0.022,y-H*0.055)} C{P(x-H*0.026,y-H*0.09)} {P(x-H*0.02,y-H*0.115)} {P(x-H*0.019,y-H*0.12)} L{P(x+H*0.019,y-H*0.12)} C{P(x+H*0.02,y-H*0.115)} {P(x+H*0.026,y-H*0.09)} {P(x+H*0.022,y-H*0.055)} Z')
def handmic(s,i):
    x,y=s.hands[i];H=s.H
    s.paths.append(capsule((x,y+H*0.01),(x+H*0.012,y-H*0.05),H*0.018,H*0.026)); s.paths.append(circ(x+H*0.013,y-H*0.058,H*0.02))
def stand(s):
    H=s.H; x=s.x-H*0.17; top=-H*0.83
    s.paths.append(capsule((x-H*0.07,0),(x+H*0.07,0),H*0.014,H*0.014))
    s.paths.append(capsule((x,0),(x,top),H*0.013,H*0.011))
    s.paths.append(capsule((x,top),(x+H*0.09,top-H*0.035),H*0.011,H*0.011))
    s.paths.append(capsule((x+H*0.09,top-H*0.035),(x+H*0.13,top-H*0.05),H*0.022,H*0.03))
def mic(s,i):
    x,y=s.hands[i];H=s.H
    s.paths.append(capsule((x,y),(x+H*0.03,y-H*0.03),H*0.02,H*0.03))
    # stand
    s.paths.append(capsule((x+H*0.04,y-H*0.02),(x+H*0.09,0),H*0.012,H*0.012))
    s.paths.append(capsule((x+H*0.02,0),(x+H*0.16,0),H*0.012,H*0.012))
figs=[]
figs.append(Fig(100,300,'m').build(lean=-5,headtilt=-10,arms=((-18,172),(125,150)),legs=((8,-2),(-10,-4)),extras=stand))
for x,hr,h in [(215,'pony',285),(320,'bun',292),(425,'long',282)]:
    figs.append(Fig(x,h,'f').build(lean=-3,arms=((-32,75),(32,-75)),legs=((-24,-24),(3,3)),dress='cocktail',hair=hr,hairswing=1,flare=1.1,sway=0.3))
figs.append(Fig(565,330,'f').build(lean=2,arms=((-40,70),(8,4)),legs=((7,7),(-7,-7)),dress='gown',hair='long',flare=0.75,sway=-0.2))
figs.append(Fig(730,310,'m').build(lean=5,arms=((160,175),(-25,-20)),legs=((8,2),(-10,-4))))
figs.append(Fig(793,288,'f').build(lean=-8,headtilt=-10,arms=((-160,-178),(40,20)),legs=((8,4),(-4,-2)),dress='gown',hair='pony',hairswing=-2,flare=1.5,sway=0.8))
figs.append(Fig(922,295,'f').build(lean=4,headtilt=8,arms=((-12,-8),(45,150)),legs=((3,3),(-3,-3)),dress='gown',hair='bun',extras=lambda s:glass(s,1)))
figs.append(Fig(1012,305,'m').build(lean=-4,headtilt=-6,arms=((-45,-150),(12,6)),legs=((4,2),(-3,-3)),extras=lambda s:glass(s,0)))
W=1080;H=380
body=''.join('<g>'+''.join(f'<path d="{d}"/>' for d in f.paths)+'</g>' for f in figs)
svg=f'''<svg width="{W}" height="{H}" viewBox="0 -{H-10} {W} {H}" xmlns="http://www.w3.org/2000/svg">
<defs><filter id="rim" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5"/></filter>
<linearGradient id="fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#030806"/><stop offset="1" stop-color="#030806" stop-opacity="0"/></linearGradient></defs>
<g fill="#ffe5bd" opacity=".55" filter="url(#rim)">{body}</g><g fill="#030806">{body}</g>
<rect x="0" y="0" width="{W}" height="12" fill="#030806"/>
</svg>'''
open('/home/user/gita/flyer-suka13/party.svg','w').write(svg)
