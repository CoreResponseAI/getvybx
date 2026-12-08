# Homepage hero motion: aurora + clustered connection networks. Imported by build.py.
# Each cluster fades its nodes in, draws its links one after another (some curved),
# holds as a complete small network, then fades out; a partner cluster in the same
# region forms half a cycle later, so the region "reforms" rather than flickering.
CYCLE = 14.0  # seconds per cluster lifecycle

def _cluster(nodes, edges, start, curve_every=3):
    out = [f'<g class="fx-cl">']
    for i, (a, b) in enumerate(edges):
        x1, y1 = nodes[a]; x2, y2 = nodes[b]
        d = start + 0.9 + i * 0.55
        if i % curve_every == curve_every - 1:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            dx, dy = x2 - x1, y2 - y1
            cx, cy = mx - dy * 0.25, my + dx * 0.25
            path = f"M{x1} {y1}Q{cx:.0f} {cy:.0f} {x2} {y2}"
        else:
            path = f"M{x1} {y1}L{x2} {y2}"
        out.append(f'<path class="fx-line" pathLength="1" style="--d:{d:.2f}s" d="{path}"/>')
    for j, (x, y) in enumerate(nodes):
        r = 4.5 if j == 0 else 3
        out.append(f'<g class="fx-node" style="--d:{start + j*0.25:.2f}s"><circle cx="{x}" cy="{y}" r="{r*6}" class="fx-glow"/><circle cx="{x}" cy="{y}" r="{r*0.5:.1f}" fill="#fff"/></g>')
    out.append('</g>')
    return "".join(out)

def _net(vb_w, vb_h, clusters, cls):
    defs = ('<defs><linearGradient id="fxl-'+cls+'" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="'+str(vb_w)+'" y2="0">'
            '<stop offset="0" stop-color="#C084FC"/><stop offset=".5" stop-color="#D8B4FE"/><stop offset="1" stop-color="#F472B6"/></linearGradient>'
            '<radialGradient id="fxg-'+cls+'"><stop offset="0" stop-color="#F0ABFC" stop-opacity=".9"/><stop offset=".35" stop-color="#C084FC" stop-opacity=".35"/><stop offset="1" stop-color="#A855F7" stop-opacity="0"/></radialGradient></defs>')
    body = "".join(_cluster(n, e, s) for n, e, s in clusters)
    return (f'<svg class="fx-net {cls}" viewBox="0 0 {vb_w} {vb_h}" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false" '
            f'style="--stroke:url(#fxl-{cls});--glow:url(#fxg-{cls})">{defs}<g class="fx-drift">{body}</g></svg>')

def _mirror(nodes, w): return [(w - x, y) for x, y in nodes]
H = CYCLE / 2

# ---- Desktop 1440x760: upper corners, top band, outer edges; nothing behind the CTAs ----
ULA = ([(90,170),(230,100),(320,240),(170,320)], [(0,1),(1,2),(0,3),(3,2)])
ULB = ([(140,120),(290,170),(210,280),(330,330),(80,260)], [(0,1),(1,2),(2,3),(2,4)])
TPA = ([(520,64),(660,30),(800,72),(940,36)], [(0,1),(1,2),(2,3)])
TPB = ([(580,40),(720,88),(880,46)], [(0,1),(1,2),(0,2)])
LMA = ([(70,430),(200,470),(120,580),(250,630)], [(0,1),(1,2),(2,3),(1,3)])
LMB = ([(160,400),(60,520),(220,560)], [(0,1),(1,2),(0,2)])
DESK = [
  (*ULA, 0.0), (*ULB, H),
  (_mirror(ULA[0],1440), ULA[1], 3.5), (_mirror(ULB[0],1440), ULB[1], 3.5 + H),
  (*TPA, 1.8), (*TPB, 1.8 + H),
  (*LMA, 5.2), (*LMB, 5.2 + H),
  (_mirror(LMA[0],1440), LMA[1], 2.6), (_mirror(LMB[0],1440), LMB[1], 2.6 + H),
]
# ---- Mobile 390x682 (matches the phone hero): top band and right edge, nothing near the buttons ----
MOB = [
  ([(30,30),(120,14),(215,46),(300,20)], [(0,1),(1,2),(2,3)], 0.0),
  ([(70,52),(170,22),(262,60),(362,30)], [(0,1),(1,2),(2,3),(0,3)], H),
  ([(372,58),(268,98),(362,170),(334,252)], [(0,1),(0,2),(2,3),(1,2)], 2.4),
  ([(300,72),(378,130),(344,212),(250,94)], [(0,1),(1,2),(0,3)], 2.4 + H),
  ([(14,98),(10,214),(18,322)], [(0,1),(1,2)], 4.6),
  ([(346,300),(380,370),(354,444)], [(0,1),(1,2)], 4.6 + H),
]

def hero_fx():
    return ('<div class="hero-fx" aria-hidden="true">'
            '<div class="fx-aura a1"></div><div class="fx-aura a2"></div><div class="fx-aura a3"></div>'
            + _net(1440, 760, DESK, "fx-d") + _net(390, 682, MOB, "fx-m") +
            '<div class="fx-halo"></div></div>')

FX_JS = """<script>(function(){var h=document.querySelector('.hero-fx');if(!h||!('IntersectionObserver' in window))return;new IntersectionObserver(function(e){h.classList.toggle('fx-paused',!e[0].isIntersecting)}).observe(h);})();</script>"""
