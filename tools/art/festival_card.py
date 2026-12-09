import math, random
random.seed(7)
W,H=1200,480; VP=(600,228)
C=["#ef4444","#2563eb","#f59e0b","#16a34a","#ec4899","#f97316","#06b6d4","#8b5cf6","#eab308","#14b8a6"]
def dark(h,f=0.82):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16) for i in (0,2,4)]
    return "#%02x%02x%02x"%(int(r*f),int(g*f),int(b*f))
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
'''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5cc8ff"/><stop offset=".55" stop-color="#bfe9ff"/><stop offset="1" stop-color="#fff1c9"/></linearGradient>
<radialGradient id="sun" cx="1010" cy="40" r="420" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fffbe6" stop-opacity="1"/><stop offset=".25" stop-color="#ffe9a3" stop-opacity=".8"/><stop offset="1" stop-color="#ffe9a3" stop-opacity="0"/></radialGradient>
<linearGradient id="grass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7ccf5a"/><stop offset="1" stop-color="#3f9a3a"/></linearGradient>
<linearGradient id="path" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3e3c3"/><stop offset="1" stop-color="#e2c79a"/></linearGradient>
<filter id="blur"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="1.2"/></filter>
<linearGradient id="warm" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff8a3d" stop-opacity=".0"/><stop offset="1" stop-color="#ffb347" stop-opacity=".18"/></linearGradient>
</defs>''',
f'<rect width="{W}" height="{H}" fill="url(#sky)"/><rect width="{W}" height="{H}" fill="url(#sun)"/>']
# distant trees
g=['<g filter="url(#blur)">']
for i in range(60):
    x=random.uniform(-40,W+40); y=random.uniform(170,225); r=random.uniform(28,60)
    g.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{random.choice(["#2f8f46","#3aa655","#4cb862","#2a7d3f","#5cc26b"])}"/>')
g.append('</g>'); o+=g
# far tents band (tiny colorful canopies)
for i in range(40):
    x=random.uniform(380,820); s=random.uniform(.10,.16); w=330*s; h=260*s; y=VP[1]+random.uniform(-4,10)
    c=random.choice(C); o.append(f'<polygon points="{x-w/2:.1f},{y-h*.55:.1f} {x:.1f},{y-h*.8:.1f} {x+w/2:.1f},{y-h*.55:.1f}" fill="{c}" opacity=".9"/><rect x="{x-w/2:.1f}" y="{y-h*.55:.1f}" width="{w:.1f}" height="{h*.1:.1f}" fill="{dark(c)}"/>')
# ground
o.append(f'<rect y="{VP[1]}" width="{W}" height="{H-VP[1]}" fill="url(#grass)"/>')
o.append(f'<polygon points="{VP[0]-18},{VP[1]} {VP[0]+18},{VP[1]} 1010,{H} 190,{H}" fill="url(#path)"/>')
def tent(cx,gy,s,c,goods=True):
    w,h=330*s,265*s; top=gy-h; eave=top+h*.30; val=h*.10
    p=[]
    # inner shade
    p.append(f'<rect x="{cx-w*.47:.1f}" y="{eave:.1f}" width="{w*.94:.1f}" height="{gy-eave:.1f}" fill="{c}" opacity=".16"/>')
    # legs
    for lx in (cx-w*.47,cx+w*.47-4*s):
        p.append(f'<rect x="{lx:.1f}" y="{eave:.1f}" width="{max(1.5,5*s):.1f}" height="{gy-eave:.1f}" fill="#9aa3ad"/>')
    # table + goods
    if goods:
        ty=gy-h*.30
        p.append(f'<rect x="{cx-w*.38:.1f}" y="{ty:.1f}" width="{w*.76:.1f}" height="{h*.30:.1f}" fill="#ffffff"/><rect x="{cx-w*.38:.1f}" y="{ty:.1f}" width="{w*.76:.1f}" height="{h*.05:.1f}" fill="{c}" opacity=".35"/>')
        n=6
        for k in range(n):
            gx=cx-w*.34+k*(w*.68/(n-1)); gc=random.choice(C); r=h*random.uniform(.035,.06)
            if random.random()<.5: p.append(f'<circle cx="{gx:.1f}" cy="{ty-r:.1f}" r="{r:.1f}" fill="{gc}"/>')
            else: p.append(f'<rect x="{gx-r:.1f}" y="{ty-2.2*r:.1f}" width="{2*r:.1f}" height="{2.2*r:.1f}" rx="{r*.3:.1f}" fill="{gc}"/>')
    # roof: two halves for shading
    p.append(f'<polygon points="{cx-w/2:.1f},{eave:.1f} {cx:.1f},{top:.1f} {cx:.1f},{eave:.1f}" fill="{dark(c,.88)}"/>')
    p.append(f'<polygon points="{cx:.1f},{top:.1f} {cx+w/2:.1f},{eave:.1f} {cx:.1f},{eave:.1f}" fill="{c}"/>')
    # stripes on roof
    p.append(f'<polygon points="{cx-w*.17:.1f},{eave:.1f} {cx:.1f},{top:.1f} {cx+w*.17:.1f},{eave:.1f}" fill="#ffffff" opacity=".28"/>')
    # valance with scallops
    p.append(f'<rect x="{cx-w/2:.1f}" y="{eave:.1f}" width="{w:.1f}" height="{val:.1f}" fill="{dark(c,.9)}"/>')
    n=8; sw=w/n
    for k in range(n):
        p.append(f'<circle cx="{cx-w/2+sw*(k+.5):.1f}" cy="{eave+val:.1f}" r="{sw/2:.1f}" fill="{dark(c,.9)}"/>')
    # finial flag
    p.append(f'<line x1="{cx:.1f}" y1="{top:.1f}" x2="{cx:.1f}" y2="{top-h*.12:.1f}" stroke="#6b7280" stroke-width="{max(1,2*s):.1f}"/><polygon points="{cx:.1f},{top-h*.12:.1f} {cx+w*.09:.1f},{top-h*.09:.1f} {cx:.1f},{top-h*.06:.1f}" fill="{random.choice(C)}"/>')
    return "".join(p)
def at(X0,s,yb=H+40): return VP[0]+(X0-VP[0])*s, VP[1]+(yb-VP[1])*s
items=[]
ci=0
for side,X0 in (("L",-60),("R",1260)):
    for k,s in enumerate([.22,.30,.40,.53,.70,.92,1.2]):
        x,y=at(X0,s); items.append((s,tent(x,y,s,C[(ci)%len(C)]))); ci+=3
# people seen from behind, on the path
def person(x,gy,s,c,hat=None):
    h=150*s; r=h*.11
    q=f'<g><rect x="{x-h*.07:.1f}" y="{gy-h*.42:.1f}" width="{h*.06:.1f}" height="{h*.42:.1f}" rx="{h*.02:.1f}" fill="#334155"/><rect x="{x+h*.01:.1f}" y="{gy-h*.42:.1f}" width="{h*.06:.1f}" height="{h*.42:.1f}" rx="{h*.02:.1f}" fill="#334155"/>'
    q+=f'<rect x="{x-h*.13:.1f}" y="{gy-h*.80:.1f}" width="{h*.26:.1f}" height="{h*.44:.1f}" rx="{h*.1:.1f}" fill="{c}"/>'
    q+=f'<circle cx="{x:.1f}" cy="{gy-h*.80-r*.9:.1f}" r="{r:.1f}" fill="{random.choice(["#3b2416","#6b4423","#1f1a17","#a0522d","#d9a066"])}"/>'
    if hat: q+=f'<ellipse cx="{x:.1f}" cy="{gy-h*.80-r*1.5:.1f}" rx="{r*1.5:.1f}" ry="{r*.45:.1f}" fill="{hat}"/><ellipse cx="{x:.1f}" cy="{gy-h*.80-r*1.75:.1f}" rx="{r*.9:.1f}" ry="{r*.6:.1f}" fill="{hat}"/>'
    return q+'</g>'
for k in range(26):
    s=random.uniform(.18,.75); lat=random.uniform(-.35,.35)
    x=VP[0]+lat*(820*s); gy=VP[1]+(H+40-VP[1])*s
    items.append((s+.001,person(x,gy,s,random.choice(C),random.choice([None,None,"#f5deb3","#fde68a"]))))
for s,svg in sorted(items,key=lambda t:t[0]): o.append(svg)
# balloons
def balloons(x,y,sc):
    q=''
    for k,(dx,dy) in enumerate([(0,0),(-26,14),(24,10),(-8,-28),(16,-22),(-30,-14)]):
        c=C[(k*3)%len(C)]; bx,by=x+dx*sc,y+dy*sc
        q+=f'<path d="M{bx:.1f},{by+22*sc:.1f} Q{x+4*sc:.1f},{y+90*sc:.1f} {x:.1f},{y+150*sc:.1f}" stroke="#ffffff" stroke-opacity=".8" stroke-width="1.2" fill="none"/>'
        q+=f'<ellipse cx="{bx:.1f}" cy="{by:.1f}" rx="{17*sc:.1f}" ry="{21*sc:.1f}" fill="{c}"/><ellipse cx="{bx-5*sc:.1f}" cy="{by-7*sc:.1f}" rx="{4*sc:.1f}" ry="{6*sc:.1f}" fill="#fff" opacity=".45"/>'
    return q
o.append(balloons(250,120,1.25)); o.append(balloons(960,150,1.0))
# bunting
def bunting(y0,sag,phase):
    q=''; pts=[]
    for i in range(0,W+81,4):
        x=i-40; t=(x+40)/(W+80); y=y0+sag*4*t*(1-t); pts.append((x,y))
    q+='<polyline points="'+" ".join(f"{x:.0f},{y:.1f}" for x,y in pts)+'" fill="none" stroke="#ffffff" stroke-width="2"/>'
    k=0
    for i in range(0,len(pts)-12,12):
        (x1,y1),(x2,y2)=pts[i],pts[i+9]; mx=(x1+x2)/2; my=(y1+y2)/2+30
        q+=f'<polygon points="{x1:.0f},{y1:.1f} {x2:.0f},{y2:.1f} {mx:.0f},{my:.1f}" fill="{C[(k+phase)%len(C)]}"/>'; k+=1
    return q
o.append(bunting(-6,70,0)); o.append(bunting(18,110,4))
# warm light + bokeh
o.append(f'<rect width="{W}" height="{H}" fill="url(#warm)"/>')
for i in range(22):
    o.append(f'<circle cx="{random.uniform(0,W):.0f}" cy="{random.uniform(0,H*.6):.0f}" r="{random.uniform(6,22):.0f}" fill="#fff6d5" opacity="{random.uniform(.12,.3):.2f}" filter="url(#soft)"/>')
o.append('</svg>')
open('/tmp/fest/festival.svg','w').write("\n".join(o))
