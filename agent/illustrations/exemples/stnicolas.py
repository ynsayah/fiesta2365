import sys, random, math
sys.path.insert(0, './gen')
from lib import *

rng = random.Random(6)
S = SVG("snp", "Procession aux flambeaux dans la basilique de Saint-Nicolas-de-Port : une rivière de cierges guide le reliquaire d'argent entre les piliers gothiques plongés dans la nuit")
CX, CY, F, CAMH = 800, 300, 1300, 7.0
def P(x, y, z):
    return (CX + F * x / z, CY - F * (y - CAMH) / z)

night = S.lin("nuit", [(0, "#0A0D18"), (.5, "#151A2B"), (1, "#2A1E18")])
stone = S.lin("pierre", [(0, "#3A3230"), (.5, "#8A7556"), (1, "#3A2E24")], 0, 0, 1, 0)
glowfloor = S.rad("solglow", [(0, "#F6B94A", .55), (.5, "#C46A1E", .2), (1, "#151A2B", 0)], cx=.5, cy=.75, r=.6)
silver = S.lin("argent", [(0, "#FFFFFF"), (.4, "#C9C6BE"), (1, "#5A564E")], 0, 0, 1, 0)
gold = S.lin("or", [(0, "#FFE9A0"), (.5, "#D4A040"), (1, "#6A4A14")], 0, 0, 1, 1)

S.add(f'<rect width="1600" height="1000" fill="{night}"/>')

# ---------- chœur au fond : vitraux sombres ----------
z = 105
for k, xc in enumerate((-4.5, -1.5, 1.5, 4.5)):
    a = P(xc - .9, 6, z); b = P(xc + .9, 19, z)
    w = b[0] - a[0]; h = a[1] - b[1]
    d = f"M{f(a[0])} {f(a[1])}V{f(b[1]+w)}Q{f(a[0])} {f(b[1])} {f(a[0]+w/2)} {f(b[1]-w*.3)}Q{f(b[0])} {f(b[1])} {f(b[0])} {f(b[1]+w)}V{f(a[1])}Z"
    S.add(f'<path d="{d}" fill="{S.lin(f"vit{k}", [(0, "#2A3A7A"), (.4, "#5A2A5A"), (.7, "#7A3A2A"), (1, "#2A4A5A")])}" opacity=".85"/>')
    S.add(f'<path d="{d}" fill="none" stroke="#0A0D18" stroke-width="2"/>')
    for j in range(1, 6):
        yy = a[1] - h * j / 6
        S.add(f'<path d="M{f(a[0])} {f(yy)}h{f(w)}M{f(a[0]+w/2)} {f(a[1])}V{f(b[1])}" stroke="#0A0D18" stroke-width="1.5"/>')
S.add(f'<ellipse cx="800" cy="200" rx="200" ry="120" fill="#4A3A7A" opacity=".25" filter="{S.blur(30)}"/>')
# autel/chœur faiblement éclairé
a = P(-5, 0, z); b = P(5, 4, z)
S.add(f'<rect x="{f(a[0])}" y="{f(b[1])}" width="{f(b[0]-a[0])}" height="{f(a[1]-b[1])}" fill="#4A3A2A" opacity=".7"/>')

# ---------- voûtes et piliers ----------
zs = [14, 20, 27, 35, 45, 57, 72, 90]
# nervures de voûtes (arcs entre piliers opposés)
for z_ in zs[3:]:
    l = P(-7, 22, z_); r = P(7, 22, z_); t = P(0, 30, z_)
    S.add(f'<path d="M{f(l[0])} {f(l[1])}Q{f(t[0])} {f(t[1]-(r[0]-l[0])*.25)} {f(r[0])} {f(r[1])}" stroke="#5A4A3A" stroke-width="{f(max(1.5, 60/z_))}" fill="none" opacity=".6"/>')
for z0, z1 in zip(zs[3:], zs[4:]):
    l0 = P(-7, 22, z0); r1 = P(7, 22, z1); l1 = P(-7, 22, z1); r0 = P(7, 22, z0)
    S.add(f'<path d="M{f(l0[0])} {f(l0[1])}L{f(r1[0])} {f(r1[1]-20)}M{f(r0[0])} {f(r0[1])}L{f(l1[0])} {f(l1[1]-20)}" stroke="#4A3C30" stroke-width="{f(40/z0)}" opacity=".4"/>')
# arcades latérales (bas-côtés) entre les piliers
for side in (-1, 1):
    for z0, z1 in zip(zs, zs[1:]):
        a0 = P(side * 7, 12, z0); a1 = P(side * 7, 12, z1); top = P(side * 7, 16, (z0 + z1) / 2)
        S.add(f'<path d="M{f(a0[0])} {f(a0[1])}Q{f(top[0])} {f(top[1]-30*14/z0)} {f(a1[0])} {f(a1[1])}" stroke="#6A5A44" stroke-width="{f(max(1.5, 90/z0))}" fill="none" opacity=".55"/>')
# piliers légèrement torsadés, éclairés par le bas
pil = []
for side in (-1, 1):
    for z_ in reversed(zs):
        b0 = P(side * 7 - .7, 0, z_); b1 = P(side * 7 + .7, 0, z_)
        t0 = P(side * 7 - .7, 30, z_); t1 = P(side * 7 + .7, 30, z_)
        w = b1[0] - b0[0]
        g = S.lin(f"pil{side}{z_}", [(0, "#100C10"), (.45, "#8A7556" if side < 0 else "#4A3E30"), (.6, "#B89A6A" if side < 0 else "#6A5840"), (1, "#100C10")], 0, 0, 1, 0)
        S.add(f'<path d="M{f(b0[0])} {f(b0[1])}L{f(t0[0])} {f(t0[1])}H{f(t1[0])}L{f(b1[0])} {f(b1[1])}Z" fill="{g}"/>')
        # torsade : fines lignes obliques
        tw = []
        for k in range(14):
            y0 = b0[1] - (b0[1] - t0[1]) * k / 14
            tw.append(f"M{f(b0[0])} {f(y0)}l{f(w)} {f(-w*.8)}")
        S.add(f'<path d="{"".join(tw)}" stroke="#0A0806" stroke-width="{f(max(.6, w/30))}" opacity=".35"/>')
        # obscurité vers le haut
        S.add(f'<path d="M{f(b0[0])} {f(b0[1])}L{f(t0[0])} {f(t0[1])}H{f(t1[0])}L{f(b1[0])} {f(b1[1])}Z" fill="{S.lin("pilo", [(0, "#0A0D18", .95), (.5, "#0A0D18", .3), (1, "#0A0D18", 0)], user=False)}"/>')

# ---------- sol, lueur des cierges ----------
a = P(-7, 0, 12); b = P(7, 0, 12)
S.add(f'<path d="M{f(a[0])} 1000L{f(P(-7,0,110)[0])} {f(P(-7,0,110)[1])}H{f(P(7,0,110)[0])}L{f(b[0])} 1000Z" fill="#2A1E16"/>')
S.add(f'<rect width="1600" height="1000" fill="{glowfloor}"/>')

# ---------- la foule aux cierges ----------
people = []
for i in range(1150):
    z_ = 12 + (rng.random() ** 1.6) * 95
    side = rng.choice((-1, 1))
    x_ = side * rng.uniform(1.4, 6.6)
    people.append((z_, x_))
people.sort(key=lambda t: -t[0])
buckets = {}
halo = {}
bodies = []
for z_, x_ in people:
    px, py = P(x_, 0, z_)
    s = F / z_ / 100
    if z_ > 30:
        hw_ = 22 * s; hh_ = 150 * s; hr = 10 * s
        bodies.append(f"M{round(px-hw_)} {round(py)}V{round(py-hh_+20*s)}Q{round(px)} {round(py-hh_-4*s)} {round(px+hw_)} {round(py-hh_+20*s)}V{round(py)}Z"
                      f"M{round(px-hr)} {round(py-hh_-8*s)}a{f(hr)} {f(hr)} 0 1 1 {f(2*hr)} 0a{f(hr)} {f(hr)} 0 1 1 {f(-2*hr)} 0Z")
    else:
        p = person(rng, px, py, s * .98, rng.choice(["coat", "coat", "skirt", "man"]), "down", rng.choice(["none", "none", "cap", "bun"]))
        bodies.append(p["body"] + p["head"] + p["hw"])
    cx, cy = P(x_ + rng.uniform(-.25, .25), 1.25, z_ - .3)
    key = min(6, int(s * 4))
    buckets.setdefault(key, []).append(f"M{f(cx)} {f(cy)}v{f(-1.5*s-.5)}")
    halo.setdefault(key, []).append(f"M{f(cx)} {f(cy)}h0")
# dessiner par tranches de profondeur pour garder l'ordre (loin -> près)
chunk = 200
for k in range(0, len(bodies), chunk):
    S.add(f'<path d="{"".join(bodies[k:k+chunk])}" fill="#120E12"/>')
# halos de cierges (un seul flou par groupe)
hg = []
for key, ds in halo.items():
    w = 6 + key * 9
    hg.append(f'<path d="{"".join(ds)}" stroke="#F6B94A" stroke-width="{w}" stroke-linecap="round" opacity=".5"/>')
S.add(f'<g filter="{S.blur(6)}" style="mix-blend-mode:screen">{"".join(hg)}</g>')
for key, ds in buckets.items():
    w = 1.4 + key * 1.6
    S.add(f'<path d="{"".join(ds)}" stroke="#FFE9B0" stroke-width="{f(w)}" stroke-linecap="round"/>')
# collerettes de papier (petits cônes blancs) : effet sur les plus proches via lueur


# ---------- la procession dans l'allée centrale ----------
def banner(z_, x_, col, motif):
    a = P(x_ - .65, 4.6, z_); b = P(x_ + .65, 2.6, z_)
    w = b[0] - a[0]; h = b[1] - a[1]
    o = []
    pole0 = P(x_, 0, z_); pole1 = P(x_, 5.0, z_)
    o.append(f'<path d="M{f(pole0[0])} {f(pole0[1])}V{f(pole1[1])}" stroke="#C9A04A" stroke-width="{f(w*.04)}"/>')
    o.append(f'<path d="M{f(a[0]-w*.06)} {f(a[1])}h{f(w*1.12)}" stroke="#D4A040" stroke-width="{f(w*.05)}"/>')
    d = f"M{f(a[0])} {f(a[1])}H{f(b[0])}V{f(b[1]-h*.1)}L{f(a[0]+w*.5)} {f(b[1]+h*.08)}L{f(a[0])} {f(b[1]-h*.1)}Z"
    o.append(f'<path d="{d}" fill="{col}"/><path d="{d}" fill="none" stroke="#D4A040" stroke-width="{f(w*.04)}"/>')
    o.append(f'<path d="{d}" fill="{S.lin("banL", [(0, "#000", .4), (.5, "#000", 0), (1, "#000", .3)], 0, 0, 1, 0)}"/>')
    # motif brodé : croix fleuronnée / crosse
    mx, my = a[0] + w / 2, a[1] + h * .42
    if motif == "croix":
        o.append(f'<path d="M{f(mx)} {f(my-h*.25)}v{f(h*.5)}M{f(mx-w*.22)} {f(my-h*.05)}h{f(w*.44)}" stroke="#E8C060" stroke-width="{f(w*.07)}"/>'
                 f'<circle cx="{f(mx)}" cy="{f(my-h*.05)}" r="{f(w*.08)}" fill="none" stroke="#E8C060" stroke-width="{f(w*.03)}"/>')
    else:
        o.append(f'<path d="M{f(mx)} {f(my+h*.25)}V{f(my-h*.1)}a{f(w*.12)} {f(w*.12)} 0 1 1 {f(w*.2)} {f(-h*.05)}" stroke="#E8C060" stroke-width="{f(w*.06)}" fill="none"/>')
    # franges
    o.append(f'<path d="M{f(a[0])} {f(b[1]-h*.1)}L{f(a[0]+w*.5)} {f(b[1]+h*.08)}L{f(b[0])} {f(b[1]-h*.1)}" stroke="#E8C060" stroke-width="{f(w*.05)}" stroke-dasharray="{f(w*.02)} {f(w*.02)}" fill="none" transform="translate(0 {f(h*.04)})"/>')
    return "".join(o)

def walkers(z0, z1, n, col, hw="none", kind="coat"):
    o = []
    for k in range(n):
        z_ = z0 + (z1 - z0) * k / max(1, n - 1)
        for x_ in (-.55, .55):
            px, py = P(x_ + rng.uniform(-.1, .1), 0, z_)
            s = F / z_ / 100
            p = person(rng, px, py, s, kind, "down", hw)
            o.append(f'<path d="{p["body"]}" fill="{col}"/><path d="{p["head"]}{p["hw"]}" fill="#120E12"/>')
    return "".join(o)
# lointain : bannières et clergé
S.add(walkers(60, 46, 4, "#1A1416"))
S.add(banner(50, -.9, "#8C1C24", "croix"))
S.add(banner(44, .9, "#2A3A6A", "crosse"))
# statue de saint Nicolas en évêque sur brancard
z_ = 40
bx, by = P(0, 2.0, z_); s = F / z_ / 100
S.add(walkers(43, 38, 2, "#1A1416"))
S.add(f'<rect x="{f(bx-90*s)}" y="{f(by)}" width="{f(180*s)}" height="{f(14*s)}" fill="#6A4A1A"/>'
      f'<path d="M{f(bx-34*s)} {f(by)}L{f(bx-26*s)} {f(by-130*s)}Q{f(bx)} {f(by-146*s)} {f(bx+26*s)} {f(by-130*s)}L{f(bx+34*s)} {f(by)}Z" fill="{S.lin("chape", [(0, "#F4EEE0"), (1, "#B8A888")], 0, 0, 1, 0)}"/>'
      f'<path d="M{f(bx-30*s)} {f(by-60*s)}Q{f(bx)} {f(by-40*s)} {f(bx+30*s)} {f(by-60*s)}" stroke="{gold}" stroke-width="{f(6*s)}" fill="none"/>'
      f'<path d="M{f(bx)} {f(by-130*s)}V{f(by)}" stroke="{gold}" stroke-width="{f(8*s)}"/>'
      f'<ellipse cx="{f(bx)}" cy="{f(by-150*s)}" rx="{f(12*s)}" ry="{f(14*s)}" fill="#C8A080"/>'
      f'<path d="M{f(bx-13*s)} {f(by-158*s)}L{f(bx-10*s)} {f(by-196*s)}L{f(bx)} {f(by-206*s)}L{f(bx+10*s)} {f(by-196*s)}L{f(bx+13*s)} {f(by-158*s)}Z" fill="{gold}"/>'
      f'<path d="M{f(bx-12*s)} {f(by-160*s)}h{f(24*s)}" stroke="#8C1C24" stroke-width="{f(4*s)}"/>'
      f'<path d="M{f(bx+38*s)} {f(by-10*s)}V{f(by-190*s)}a{f(14*s)} {f(14*s)} 0 1 0 {f(-14*s)} {f(-14*s)}" stroke="{gold}" stroke-width="{f(4*s)}" fill="none"/>')
# porteurs de la statue
for x_ in (-.7, .7):
    for dz in (-1.2, 1.2):
        px, py = P(x_, 0, z_ + dz); ss = F / (z_ + dz) / 100
        p = person(rng, px, py, ss, "coat", "raise_r" if x_ < 0 else "raise_l", "none")
        S.add(f'<path d="{p["body"]}{p["head"]}" fill="#141014"/>')
S.add(banner(33, -1.0, "#8C1C24", "crosse"))
S.add(banner(31, 1.0, "#8C1C24", "croix"))
# clergé en chapes blanches et or
for k, z_ in enumerate((35, 34)):
    for x_ in (-.5, .5):
        px, py = P(x_, 0, z_); ss = F / z_ / 100
        p = person(rng, px, py, ss, "robe", "down", "none")
        S.add(f'<path d="{p["body"]}" fill="{S.lin("chape2", [(0, "#8A7A60"), (.5, "#F4EEE0"), (1, "#C8B890")], 0, 0, 1, 0)}"/><path d="{p["head"]}" fill="#141014"/>')
        sx, sy = p["shoulder"]
        S.add(f'<path d="M{f(sx-14*ss)} {f(sy+10*ss)}h{f(28*ss)}" stroke="{gold}" stroke-width="{f(8*ss)}"/><path d="M{f(sx)} {f(sy+10*ss)}V{f(py)}" stroke="{gold}" stroke-width="{f(6*ss)}"/>')

# ---------- le reliquaire-bras d'argent doré (point focal) ----------
z_ = 25
rx, ry = P(0, 2.1, z_); s = F / z_ / 100
S.add(f'<circle cx="{f(rx)}" cy="{f(ry-90*s)}" r="{f(170*s)}" fill="#FFD27A" opacity=".45" filter="{S.blur(28)}" style="mix-blend-mode:screen"/>')
# brancard drapé de velours rouge
S.add(f'<path d="M{f(rx-120*s)} {f(ry)}H{f(rx+120*s)}L{f(rx+110*s)} {f(ry+26*s)}H{f(rx-110*s)}Z" fill="#8C1C24"/>'
      f'<path d="M{f(rx-120*s)} {f(ry)}H{f(rx+120*s)}" stroke="{gold}" stroke-width="{f(5*s)}"/>'
      f'<path d="M{f(rx-150*s)} {f(ry+8*s)}H{f(rx+150*s)}" stroke="#4A3020" stroke-width="{f(7*s)}"/>')
# socle doré
S.add(f'<path d="M{f(rx-40*s)} {f(ry)}L{f(rx-30*s)} {f(ry-30*s)}H{f(rx+30*s)}L{f(rx+40*s)} {f(ry)}Z" fill="{gold}"/>')
# avant-bras d'argent doré, main bénissante (deux doigts levés)
arm = f"M{f(rx-22*s)} {f(ry-30*s)}L{f(rx-19*s)} {f(ry-104*s)}H{f(rx+19*s)}L{f(rx+22*s)} {f(ry-30*s)}Z"
S.add(f'<path d="{arm}" fill="{silver}"/>')
for k in range(3):
    yy = ry - 44 * s - k * 22 * s
    S.add(f'<path d="M{f(rx-21*s)} {f(yy)}h{f(42*s)}" stroke="{gold}" stroke-width="{f(6*s)}"/>')
    for j in (-12, 0, 12):
        S.add(f'<circle cx="{f(rx+j*s)}" cy="{f(yy-11*s)}" r="{f(3*s)}" fill="{"#8C1C24" if j else "#2A5AA8"}"/>')
# poignet doré et main
S.add(f'<path d="M{f(rx-21*s)} {f(ry-104*s)}h{f(42*s)}v{f(-10*s)}h{f(-42*s)}z" fill="{gold}"/>')
hand = f"M{f(rx-19*s)} {f(ry-114*s)}Q{f(rx-24*s)} {f(ry-140*s)} {f(rx-14*s)} {f(ry-150*s)}L{f(rx-10*s)} {f(ry-188*s)}Q{f(rx-5*s)} {f(ry-194*s)} {f(rx-1*s)} {f(ry-188*s)}L{f(rx)} {f(ry-158*s)}L{f(rx+3*s)} {f(ry-196*s)}Q{f(rx+8*s)} {f(ry-202*s)} {f(rx+12*s)} {f(ry-196*s)}L{f(rx+12*s)} {f(ry-150*s)}Q{f(rx+22*s)} {f(ry-146*s)} {f(rx+20*s)} {f(ry-130*s)}L{f(rx+19*s)} {f(ry-114*s)}Z"
S.add(f'<path d="{hand}" fill="{silver}"/>')
S.add(f'<path d="M{f(rx+12*s)} {f(ry-150*s)}Q{f(rx+24*s)} {f(ry-150*s)} {f(rx+26*s)} {f(ry-138*s)}" stroke="#B8B4AA" stroke-width="{f(6*s)}" fill="none" stroke-linecap="round"/>')
S.add(f'<path d="M{f(rx-15*s)} {f(ry-34*s)}V{f(ry-100*s)}M{f(rx-6*s)} {f(ry-158*s)}v{f(-26*s)}" stroke="#FFFFFF" stroke-width="{f(3*s)}" opacity=".85"/>')
S.add(f'<circle cx="{f(rx)}" cy="{f(ry-130*s)}" r="{f(40*s)}" fill="#FFF4D0" opacity=".35" filter="{S.blur(8)}" style="mix-blend-mode:screen"/>')
# porteurs du reliquaire
for x_ in (-1.0, 1.0):
    for dz in (-1.4, 1.4):
        px, py = P(x_, 0, z_ + dz); ss = F / (z_ + dz) / 100
        p = person(rng, px, py, ss, "coat", "raise_r" if x_ < 0 else "raise_l", "none")
        S.add(f'<path d="{p["body"]}{p["head"]}" fill="#141014"/>')
# cierges tenus par les accompagnateurs
S.add(walkers(22, 18, 3, "#141014"))

# premier plan : pèlerins de dos avec cierges à collerette (grand)
fg = []
x = -60
while x < 1680:
    s = rng.uniform(2.6, 3.1)
    p = person(rng, x, 1300 + rng.uniform(-20, 20), s, "coat", "down", rng.choice(["cap", "none", "cap"]))
    p["s"] = s
    fg.append(p)
    x += rng.uniform(95, 140)
fgd = crowd_d(fg)
S.add(f'<path d="{fgd}" fill="#F6B94A" opacity=".55" transform="translate(0 -4)"/><path d="{fgd}" fill="#0E0A0E"/>')
for p in fg[::2]:
    sx, sy = p["shoulder"]; s = p["s"]
    cx, cy = sx + rng.uniform(30, 50) * s * rng.choice((-1, 1)), min(sy + 40 * s, 900)
    S.add(f'<circle cx="{f(cx)}" cy="{f(cy-30)}" r="70" fill="#F6B94A" opacity=".45" filter="{S.blur(18)}" style="mix-blend-mode:screen"/>'
          f'<ellipse cx="{f(cx)}" cy="{f(cy-6)}" rx="22" ry="6" fill="#F4EEE0" opacity=".55"/>'
          f'<path d="M{f(cx)} {f(cy)}v-24" stroke="#F4EEE0" stroke-width="7"/>'
          f'<ellipse cx="{f(cx)}" cy="{f(cy-34)}" rx="5" ry="11" fill="#FFE9B0"/>')

S.finish(grain=.09, vignette=.6, vcol="#05060C", bottom=.55, bcol="#05060C")
print(S.save('./art/procession-saint-nicolas-de-port.svg'))
