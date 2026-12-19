import sys, random, math
sys.path.insert(0, './gen')
from lib import *

rng = random.Random(21)
S = SVG("zha", "Banquet des longues rues du Zhalete hani : une table unique serpente dans le village au-dessus des rizières en terrasses noyées de brume")
MIST = "#DCE6EC"
haze = lambda o, c=MIST: f'<rect width="1600" height="1000" fill="{c}" opacity="{o}"/>'

sky = S.lin("ciel", [(0, "#9DB8CC"), (.6, "#D6E2EA"), (1, "#EEF2F2")])
sun = S.rad("soleil", [(0, "#FFF8E8", .95), (.3, "#FFF1D0", .4), (1, "#FFF1D0", 0)], cx=.75, cy=.05, r=.6)
water = S.lin("eau", [(0, "#E6EEF4"), (1, "#B9CFE0")], 0, 0, 1, 0)
wood = S.lin("bois", [(0, "#8A5A34"), (1, "#5A3820")], 0, 0, 1, 0)
thatch = S.lin("chaume", [(0, "#C9A46A"), (.6, "#9A7444"), (1, "#5E4426")])
earth = S.lin("terre", [(0, "#C98E5E"), (1, "#8E5A36")], 0, 0, 1, 0)
shade = S.lin("ombre", [(0, "#FFF4DA", .3), (.4, "#10101A", 0), (1, "#10101A", .5)], 0, 0, 1, 0)

S.add(f'<rect width="1600" height="1000" fill="{sky}"/><rect width="1600" height="1000" fill="{sun}"/>')
# crêtes lointaines dans la brume
for k, (base, amp, col, op) in enumerate([(150, 40, "#8EA4B4", .6), (210, 50, "#7A94A4", .7), (280, 40, "#6A8696", .8)]):
    S.add(f'<path d="{ridge(rng, -20, 1620, base, amp, bottom=700, levels=7)}" fill="{col}" opacity="{op}"/>')
    S.add(f'<rect y="{base-20}" width="1600" height="120" fill="{S.lin(f"m{k}", [(0, MIST, 0), (.6, MIST, .7), (1, MIST, 0)])}"/>')

# ---------- rizières en terrasses inondées (vallée) ----------
terr = []
y = 300
k = 0
while y < 600:
    pts = []
    ph = rng.uniform(0, 6)
    for x in range(-20, 1660, 40):
        pts.append((x, y + math.sin(x / 140 + ph) * 18 + math.sin(x / 57 + ph * 2) * 6))
    terr.append(pts)
    y += 12 + (y - 300) * .09
    k += 1
for i in range(len(terr) - 1):
    a, b = terr[i], terr[i + 1]
    t = i / len(terr)
    col = ["#C9D9E6", "#B9CFE0", "#DDE8EE", "#A9C2D4", "#C2D6E4"][i % 5] if i % 6 else "#9DBA84"
    S.add(f'<path d="{poly(a + b[::-1])}" fill="{col}"/>')
    S.add(f'<path d="{poly(b, False)}" stroke="#6A5A44" stroke-width="{f(1+t*3)}" fill="none" opacity=".45" transform="translate(0 {f(1+t*2)})"/>')
    # liseré vert (diguette)
    S.add(f'<path d="{poly(b, False)}" stroke="#5E8A4A" stroke-width="{f(1.5+t*4)}" fill="none" opacity=".85"/>')
    # reflet du soleil
    if i % 2 == 0:
        S.add(f'<path d="{poly(a[25:34], False)}" stroke="#FFFFFF" stroke-width="{f(1+t*2)}" fill="none" opacity=".55" transform="translate(0 4)"/>')
S.add(f'<rect y="280" width="1600" height="120" fill="{S.lin("m9", [(0, MIST, .6), (1, MIST, 0)])}"/>')
# bosquets sacrés au-dessus du village
bq = []
for i in range(50):
    x = rng.uniform(0, 1600); y = rng.uniform(560, 600); r = rng.uniform(14, 30)
    bq.append(f"M{f(x-r)} {f(y)}a{f(r)} {f(r*.8)} 0 1 1 {f(2*r)} 0a{f(r)} {f(r*.8)} 0 1 1 {f(-2*r)} 0Z")
S.add(f'<path d="{"".join(bq)}" fill="#4E6E44" opacity=".85"/>')
S.add(haze(.12))

# ---------- la table : courbe en S (projection simple) ----------
def center(t):
    # t=0 premier plan, 1 fond
    pts = [(330, 1080), (700, 860), (1020, 720), (1010, 630), (800, 585), (620, 560)]
    n = len(pts) - 1
    i = min(int(t * n), n - 1); u = t * n - i
    p0 = pts[max(i - 1, 0)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(i + 2, n)]
    def cr(a, b, c, d, u):
        return .5 * ((2 * b) + (-a + c) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (-a + 3 * b - 3 * c + d) * u ** 3)
    return (cr(p0[0], p1[0], p2[0], p3[0], u), cr(p0[1], p1[1], p2[1], p3[1], u))
def width(t):
    return 300 * (1 - t) ** 1.5 + 8
N = 120
cl = [center(i / N) for i in range(N + 1)]
L, R = [], []
for i, (x, y) in enumerate(cl):
    j = min(i + 1, N); h = max(i - 1, 0)
    dx = cl[j][0] - cl[h][0]; dy = cl[j][1] - cl[h][1]; d = math.hypot(dx, dy) or 1
    nx, ny = -dy / d, dx / d
    w = width(i / N) / 2
    L.append((x + nx * w, y + ny * w * .45)); R.append((x - nx * w, y - ny * w * .45))

# ruelle pavée (plus large que la table)
SL, SR = [], []
for i, (x, y) in enumerate(cl):
    j = min(i + 1, N); h = max(i - 1, 0)
    dx = cl[j][0] - cl[h][0]; dy = cl[j][1] - cl[h][1]; d = math.hypot(dx, dy) or 1
    nx, ny = -dy / d, dx / d
    w = width(i / N) * 2.6
    SL.append((x + nx * w, y + ny * w * .45)); SR.append((x - nx * w, y - ny * w * .45))
S.add(f'<path d="{poly(SL + SR[::-1])}" fill="{S.lin("pave", [(0, "#8A8478"), (1, "#5A544C")])}"/>')

# maisons-champignons hani (murs de terre, grands toits de chaume)
def house(x, y, s, side):
    w = 120 * s; h = 70 * s
    o = [f'<path d="M{f(x-w/2)} {f(y)}V{f(y-h)}H{f(x+w/2)}V{f(y)}Z" fill="{earth}"/>',
         f'<path d="M{f(x-w/2)} {f(y)}V{f(y-h)}H{f(x-w/2+w*.3)}V{f(y)}Z" fill="#5A3A24" opacity=".25"/>',
         f'<rect x="{f(x-8*s)}" y="{f(y-40*s)}" width="{f(16*s)}" height="{f(40*s)}" fill="#3A2416"/>']
    roof = f"M{f(x-w*.72)} {f(y-h+12*s)}C{f(x-w*.7)} {f(y-h-60*s)} {f(x+w*.7)} {f(y-h-60*s)} {f(x+w*.72)} {f(y-h+12*s)}Q{f(x)} {f(y-h+20*s)} {f(x-w*.72)} {f(y-h+12*s)}Z"
    o.append(f'<path d="{roof}" fill="{thatch}"/>')
    o.append(f'<path d="M{f(x-w*.72)} {f(y-h+12*s)}Q{f(x)} {f(y-h+20*s)} {f(x+w*.72)} {f(y-h+12*s)}" stroke="#4A3418" stroke-width="{f(3*s)}" fill="none"/>')
    # rayures de chaume
    o.append(f'<path d="' + "".join(f"M{f(x + (k-5)*w*.12)} {f(y-h-34*s)}l{f((k-5)*4*s)} {f(44*s)}" for k in range(11)) + f'" stroke="#7A5A30" stroke-width="{f(1.2*s)}" opacity=".5"/>')
    return "".join(o)
hs = []
for i in range(14, N - 4, 6):
    t = i / N
    x, y = cl[i]
    s = .4 + (1 - t) * 1.4
    off = width(t) * 2.8 + 60 * s
    hs.append((y, house(x - off, y + 10 * s, s, -1)))
    hs.append((y, house(x + off, y + 10 * s, s, 1)))
for y, h in sorted(hs):
    pass
for y, h in sorted(hs, key=lambda t: t[0]):
    S.add(h)

# guirlandes de lanternes rouges au-dessus de la ruelle
for i in range(10, N - 10, 12):
    t = i / N
    x, y = cl[i]
    s = .4 + (1 - t) * 1.3
    off = width(t) * 2.6 + 40 * s
    pts = catenary(x - off, y - 150 * s, x + off, y - 150 * s, 30 * s, 6)
    S.add(f'<path d="{poly(pts, False)}" stroke="#3A2A20" stroke-width="{f(1.2*s)}" fill="none"/>')
    for (px, py) in pts[1:-1]:
        S.add(f'<ellipse cx="{f(px)}" cy="{f(py+12*s)}" rx="{f(9*s)}" ry="{f(11*s)}" fill="#C0272D"/><path d="M{f(px-9*s)} {f(py+12*s)}h{f(18*s)}" stroke="#F2C14E" stroke-width="{f(1.2*s)}"/>'
              f'<circle cx="{f(px)}" cy="{f(py+12*s)}" r="{f(18*s)}" fill="#FF7A50" opacity=".25" filter="{S.blur(6)}"/>')

# convives assis le long de la table (deux côtés), du fond vers l'avant
dn = []
for i in range(N, 6, -1):
    t = i / N
    if rng.random() < .4: continue
    for side, E in ((-1, L), (1, R)):
        x, y = E[i]
        cx, cy = cl[i]
        ox, oy = (x - cx), (y - cy)
        s = .1 + (1 - t) ** 1.3 * .8
        p = person(rng, x + ox * .55, y + oy * .55 + 6 * s, s, "seated", "down" if rng.random() > .12 else "raise_r",
                   rng.choice(["hani", "hani", "none", "cap", "wrap"]))
        p["s"] = s
        dn.append((y, p, rng.random(), oy > 0))
def draw_diners(lst):
  for y, p, r, near in sorted(lst, key=lambda q: q[0]):
      top = "#1C1C22" if r < .65 else rng.choice(["#2E4E7A", "#9E1B32", "#5A6A3A", "#3A3A44"])
      S.add(f'<path d="{p["body"]}" fill="{top}"/><path d="{p["head"]}" fill="#3A2A20"/>' + (f'<path d="{p["hw"]}" fill="{"#C8CCD2" if r < .2 else "#26262E"}"/>' if p["hw"] else ""))
      if p["s"] > .35:
          S.add(f'<path d="{p["body"]}" fill="{shade}"/>')
          # broderies : bande colorée
          sx, sy = p["shoulder"]
          S.add(f'<path d="M{f(sx-16*p["s"])} {f(sy+44*p["s"])}h{f(32*p["s"])}" stroke="{rng.choice(["#E8475B","#3FA7D6","#F2C14E","#7FA35B"])}" stroke-width="{f(5*p["s"])}"/>')

draw_diners([d for d in dn if not d[3]])
# la table elle-même par-dessus
S.add(f'<path d="{poly(L + R[::-1])}" fill="{wood}"/>')
S.add(f'<path d="{poly(L, False)}" stroke="#C49A6A" stroke-width="2" fill="none" opacity=".7"/>')
# bols sur la table
bowls = {"#F6F1E1": [], "#9E1B32": [], "#7A3A8A": [], "#E8B530": [], "#7FA35B": [], "#C86A3A": [], "#5A3A2A": []}
for i in range(2, N - 2):
    t = i / N
    w = width(t)
    for k in range(int(w / 16) + 1):
        u = rng.uniform(-.38, .38)
        x = cl[i][0] + (R[i][0] - L[i][0]) * u * -1
        y = cl[i][1] + (R[i][1] - L[i][1]) * u * -1
        r = max(1.2, w / 16)
        c = rng.choice(list(bowls))
        bowls[c].append(f"M{f(x-r)} {f(y)}a{f(r)} {f(r*.55)} 0 1 1 {f(2*r)} 0a{f(r)} {f(r*.55)} 0 1 1 {f(-2*r)} 0Z")
for c, d in bowls.items():
    S.add(f'<path d="{"".join(d)}" fill="{c}"/>')
draw_diners([d for d in dn if d[3]])
S.add(haze(.05))

# ---------- premier plan : bout de table chargé + deux femmes hani de dos ----------
# plateau de premier plan
S.add(f'<path d="M0 900Q500 820 980 960L960 1000H0Z" fill="{wood}"/><path d="M0 900Q500 820 980 960" stroke="#D8B080" stroke-width="3" fill="none"/>')
def bowl(x, y, r, food, rim="#E8E4DA"):
    return (f'<ellipse cx="{f(x)}" cy="{f(y+r*.35)}" rx="{f(r)}" ry="{f(r*.45)}" fill="#3A2416" opacity=".4"/>'
            f'<path d="M{f(x-r)} {f(y)}Q{f(x-r*.9)} {f(y+r*.7)} {f(x)} {f(y+r*.75)}Q{f(x+r*.9)} {f(y+r*.7)} {f(x+r)} {f(y)}Z" fill="{rim}"/>'
            f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(r)}" ry="{f(r*.34)}" fill="{food}"/>'
            f'<ellipse cx="{f(x-r*.3)}" cy="{f(y-r*.08)}" rx="{f(r*.35)}" ry="{f(r*.1)}" fill="#FFFFFF" opacity=".35"/>')
for x, y, r, c in ((120, 880, 42, "#7A3A8A"), (230, 870, 38, "#E8B530"), (340, 868, 40, "#9E1B32"), (450, 875, 36, "#C86A3A"),
                   (560, 888, 40, "#F6F1E1"), (670, 900, 34, "#7FA35B"), (770, 918, 36, "#9E1B32"), (180, 940, 46, "#C86A3A"),
                   (320, 935, 44, "#F6F1E1"), (470, 940, 42, "#7A3A8A"), (620, 955, 40, "#E8B530"), (860, 950, 32, "#5A3A2A")):
    S.add(bowl(x, y, r, c))
# petits bols d'alcool de riz rouge
for x, y in ((280, 905), (520, 915), (720, 945)):
    S.add(bowl(x, y, 18, "#9E1B32", "#F0EEE8"))

# femmes hani de dos (vestes noires brodées, coiffe à perles d'argent et pompons)
def hani_woman(x, y, s, flip=1):
    o = []
    body = smooth([(x-70*s, y), (x-74*s, y-120*s), (x-62*s, y-210*s), (x-34*s, y-240*s), (x+34*s, y-240*s), (x+62*s, y-210*s), (x+74*s, y-120*s), (x+70*s, y)], t=.35)
    o.append(f'<path d="{body}" fill="#1C1C22"/><path d="{body}" fill="{shade}"/>')
    o.append(f'<path d="M{f(x-62*s)} {f(y-200*s)}Q{f(x-80*s)} {f(y-120*s)} {f(x-66*s)} {f(y-60*s)}M{f(x+62*s)} {f(y-200*s)}Q{f(x+80*s)} {f(y-120*s)} {f(x+66*s)} {f(y-60*s)}" stroke="#0E0E12" stroke-width="{f(4*s)}" fill="none" opacity=".7"/>')
    o.append(f'<path d="M{f(x+40*s)} {f(y-236*s)}Q{f(x+66*s)} {f(y-220*s)} {f(x+72*s)} {f(y-150*s)}" stroke="#E8ECF0" stroke-width="{f(2.5*s)}" fill="none" opacity=".35"/>')
    # bandes brodées (dos, bas de veste)
    for k, c in enumerate(["#E8475B", "#3FA7D6", "#F2C14E", "#7FA35B"]):
        yy = y - 40 * s - k * 9 * s
        o.append(f'<path d="M{f(x-72*s)} {f(yy)}H{f(x+72*s)}" stroke="{c}" stroke-width="{f(5*s)}"/>')
    o.append(f'<path d="M{f(x-50*s)} {f(y-200*s)}Q{f(x)} {f(y-170*s)} {f(x+50*s)} {f(y-200*s)}" stroke="#C8CCD2" stroke-width="{f(4*s)}" fill="none" stroke-dasharray="{f(4*s)} {f(3*s)}"/>')
    # nuque, tête, coiffe
    o.append(f'<path d="M{f(x-16*s)} {f(y-240*s)}V{f(y-262*s)}H{f(x+16*s)}V{f(y-240*s)}Z" fill="#6A4630"/>')
    o.append(f'<ellipse cx="{f(x)}" cy="{f(y-290*s)}" rx="{f(30*s)}" ry="{f(34*s)}" fill="#1A1416"/>')
    o.append(f'<path d="M{f(x-36*s)} {f(y-292*s)}Q{f(x-40*s)} {f(y-350*s)} {f(x)} {f(y-356*s)}Q{f(x+40*s)} {f(y-350*s)} {f(x+36*s)} {f(y-292*s)}Z" fill="#26262E"/>')
    # perles d'argent
    beads = []
    for row in range(3):
        yy = y - 300 * s - row * 10 * s
        for k in range(-6, 7):
            xx = x + k * 5.6 * s * (1 - row * .1)
            beads.append(f"M{f(xx-2.4*s)} {f(yy)}a{f(2.4*s)} {f(2.4*s)} 0 1 1 {f(4.8*s)} 0a{f(2.4*s)} {f(2.4*s)} 0 1 1 {f(-4.8*s)} 0Z")
    o.append(f'<path d="{"".join(beads)}" fill="#C8CCD2"/>')
    # franges de perles qui pendent
    o.append(f'<path d="' + "".join(f"M{f(x + k*6*s)} {f(y-296*s)}v{f(34*s)}" for k in (-6, -5, 5, 6)) + f'" stroke="#DADDE2" stroke-width="{f(1.6*s)}"/>')
    # pompons colorés
    for k, c in ((-1, "#E8475B"), (1, "#F2C14E"), (0, "#3FA7D6")):
        o.append(f'<circle cx="{f(x + k*30*s)}" cy="{f(y-340*s + abs(k)*14*s)}" r="{f(9*s)}" fill="{c}"/>')
    o.append(f'<path d="M{f(x+30*s)} {f(y-350*s)}Q{f(x+42*s)} {f(y-310*s)} {f(x+36*s)} {f(y-290*s)}" stroke="#FFF6E0" stroke-width="{f(2*s)}" fill="none" opacity=".6"/>')
    return "".join(o)
S.add(hani_woman(1120, 1040, 1.55))
S.add(hani_woman(1390, 1060, 1.7))
# convive assis au bord gauche (amorce)
S.add(hani_woman(-20, 1080, 1.8))

S.finish(grain=.07, vignette=.45, vcol="#1A1A24", bottom=.5, bcol="#1A1A24")
print(S.save('./art/zhalete-hani.svg'))
