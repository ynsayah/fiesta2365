import sys, random, math
sys.path.insert(0, './gen')
from lib import *

rng = random.Random(3)
S = SVG("ann", "Annakut à Dakor : la montagne de riz et de douceurs couronnée d'un laddoo brille devant le sanctuaire pendant l'aarti, la foule massée derrière la grille de laiton")

bg = S.lin("fond", [(0, "#140B07"), (.5, "#2B1B12"), (1, "#1A0F09")])
warm = S.rad("chaud", [(0, "#F6B54A", .75), (.35, "#C46A1E", .35), (1, "#2B1B12", 0)], cx=.5, cy=.55, r=.55)
gold = S.lin("or", [(0, "#FFE9A0"), (.45, "#C99A2E"), (1, "#5A3A0C")], 0, 0, 1, 1)
silver = S.lin("argent", [(0, "#F4F1E8"), (.5, "#A9A49A"), (1, "#4A4640")], 0, 0, 1, 1)
rice = S.rad("riz", [(0, "#FFFDF4"), (.55, "#F6F1E1"), (1, "#B8A888")], cx=.4, cy=.3, r=.8)
boondi = S.rad("boondi", [(0, "#FFE08A"), (.6, "#F2A12A"), (1, "#A8561A")], cx=.4, cy=.3, r=.8)
flame = S.rad("flamme", [(0, "#FFFBEA"), (.4, "#FFD36A"), (1, "#E8641C")], cx=.5, cy=.7, r=.6)
copper = S.lin("cuivre", [(0, "#F0A872"), (.5, "#B8642E"), (1, "#5A2A10")], 0, 0, 1, 0)
shaft = S.lin("rai", [(0, "#FFFFFF", .55), (1, "#FFF6E0", 0)])

S.add(f'<rect width="1600" height="1000" fill="{bg}"/>')

# ---------- sanctuaire au fond ----------
# niche argentée à arc polylobé
S.add(f'<path d="M560 640V300Q560 160 800 120Q1040 160 1040 300V640Z" fill="{silver}"/>')
S.add(f'<path d="M600 640V310Q600 200 800 168Q1000 200 1000 310V640Z" fill="#2A170C"/>')
# lueur intérieure dorée
S.add(f'<path d="M600 640V310Q600 200 800 168Q1000 200 1000 310V640Z" fill="{S.rad("niche", [(0, "#E8B040", .85), (.6, "#8A5A18", .4), (1, "#2A170C", 0)], cx=.5, cy=.55, r=.6)}"/>')
# cadre doré ciselé
lobes = []
for k in range(9):
    a = math.pi * (k + .5) / 9
    x = 800 - math.cos(a) * 210; y = 300 - math.sin(a) * 150
    lobes.append(f"M{f(x-16)} {f(y)}a16 16 0 1 1 32 0a16 16 0 1 1 -32 0Z")
S.add(f'<path d="{"".join(lobes)}" fill="none" stroke="{gold}" stroke-width="6"/>')
# pilastres argent
for x in (548, 1018):
    S.add(f'<rect x="{x}" y="250" width="34" height="390" fill="{silver}"/>' + "".join(f'<rect x="{x}" y="{y}" width="34" height="6" fill="#5A564E"/>' for y in range(270, 640, 28)))
# présence suggérée (forme sombre parée, sans détail) derrière les guirlandes
S.add(f'<path d="M760 560Q752 420 800 360Q848 420 840 560Z" fill="#120A08" opacity=".85"/>')
S.add(f'<path d="M772 470Q800 500 828 470" stroke="{gold}" stroke-width="5" fill="none"/><path d="M780 430Q800 446 820 430" stroke="{gold}" stroke-width="4" fill="none"/>')
S.add(f'<path d="M786 360L800 320L814 360Z" fill="{gold}"/>')
# rideaux brodés
for side in (-1, 1):
    x0 = 800 + side * 205
    d = f"M{x0} 200Q{x0 - side*80} 420 {x0 - side*40} 640H{x0 + side*30}V200Z"
    S.add(f'<path d="{d}" fill="#8A1C24"/><path d="{d}" fill="{S.lin("rid"+str(side), [(0, "#000", .35), (1, "#000", 0)], 0, 0, 1, 0)}"/>')
    S.add(f'<path d="M{x0} 200Q{x0 - side*80} 420 {x0 - side*40} 640" stroke="{gold}" stroke-width="6" fill="none"/>')
# guirlandes d'œillets d'Inde (cordons pendants)
def garland(x0, y0, x1, y1, sag, col, r=7):
    pts = catenary(x0, y0, x1, y1, sag, int(abs(x1 - x0) / (r * 1.4)) + 2)
    return "".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{col if i%5 else "#FFF2C0"}"/>' for i, (x, y) in enumerate(pts))
for k in range(3):
    S.add(garland(590, 230 + k * 22, 1010, 230 + k * 22, 90 + k * 20, ["#F28C28", "#F6C02A", "#E86A1A"][k], 7))
for x in range(610, 1000, 48):
    pts = [(x, 250 + j * 13) for j in range(16)]
    S.add("".join(f'<circle cx="{x + math.sin(j*.6)*2:.1f}" cy="{y}" r="6" fill="{"#F28C28" if j%2 else "#F6C02A"}"/>' for j, (_, y) in enumerate(pts)))
S.add(f'<path d="M610 460H1000" stroke="#2E6B2A" stroke-width="3" opacity=".5"/>')

# piliers sculptés du mandapa (sombres) à gauche et à droite
for x in (180, 1360):
    S.add(f'<rect x="{x}" y="0" width="90" height="1000" fill="#24150C"/><rect x="{x+60}" y="0" width="30" height="1000" fill="#160C06"/>'
          + "".join(f'<rect x="{x-8}" y="{y}" width="106" height="14" fill="#3A2414"/><path d="M{x} {y+20}h90" stroke="#5A3A20" stroke-width="2"/>' for y in (120, 300, 520, 760)))
S.add(f'<path d="M0 0H1600V80Q800 40 0 80Z" fill="#1A0E06"/>')
# lampes suspendues
for x in (420, 1180):
    S.add(f'<path d="M{x} 0V150" stroke="#8A6A2A" stroke-width="2"/><path d="M{x-24} 150h48l-10 16h-28z" fill="{gold}"/>'
          f'<circle cx="{x}" cy="140" r="44" fill="#F6B54A" opacity=".45" filter="{S.blur(14)}"/><ellipse cx="{x}" cy="144" rx="5" ry="9" fill="{flame}"/>')

# rai de lumière du jour (ouverture en haut à gauche)
S.add(f'<path d="M330 0H470L940 1000H620Z" fill="{shaft}" opacity=".35" filter="{S.blur(14)}" style="mix-blend-mode:screen"/>')
# fumée de camphre/encens
for i in range(10):
    S.add(f'<ellipse cx="{rng.randint(450,1150)}" cy="{rng.randint(200,520)}" rx="{rng.randint(80,180)}" ry="{rng.randint(20,40)}" fill="#F6E2C0" opacity=".12" filter="{S.blur(20)}"/>')
S.add(f'<rect width="1600" height="1000" fill="{warm}"/>')

S.add(f'<path d="M0 860H1600V1000H0Z" fill="{S.lin("sol", [(0, "#3A2414"), (1, "#120804")])}"/>')
# ---------- grille de laiton et foule (droite) ----------
crowd = crowd_row(rng, 1130, 1660, 800, 1.15, gap=(26, 34), kinds=[("man", 2), ("skirt", 3)], hws=[("turban", 2), ("veil", 3), ("none", 1)], arms_p=.2, child_p=.05)
cols = ["#C0272D", "#F28C28", "#E8C42A", "#2E6BA8", "#8E2A6E", "#F6F1E1", "#2E7D4F"]
for i, p in enumerate(crowd):
    S.add(f'<path d="{p["body"]}" fill="{cols[i%7]}" opacity=".55"/><path d="{p["head"]}" fill="#3A2416" opacity=".8"/>' + (f'<path d="{p["hw"]}" fill="{cols[(i+3)%7]}" opacity=".6"/>' if p["hw"] else ""))
crowd2 = crowd_row(rng, 1130, 1660, 930, 1.6, gap=(34, 44), kinds=[("man", 2), ("skirt", 3)], hws=[("turban", 2), ("veil", 3)], arms_p=.15)
for i, p in enumerate(crowd2):
    S.add(f'<path d="{p["body"]}" fill="{cols[(i*3)%7]}"/><path d="{p["body"]}" fill="{S.url("sh")}"/><path d="{p["head"]}" fill="#2A1A10"/>' + (f'<path d="{p["hw"]}" fill="{cols[(i+2)%7]}"/>' if p["hw"] else ""))
S.lin("sh", [(0, "#120804", .75), (.7, "#120804", .35), (1, "#F6B54A", .2)], 0, 0, 1, 0)
S.add(f'<rect x="1100" y="430" width="500" height="570" fill="{S.lin("crsh", [(0, "#1A0C04", .35), (1, "#1A0C04", .7)], 0, 0, 1, 0)}"/>')
# barreaux de laiton
bars = "".join(f"M{x} 430V1000" for x in range(1110, 1600, 36))
S.add(f'<path d="{bars}" stroke="#2A1608" stroke-width="12"/><path d="{bars}" stroke="#C99A2E" stroke-width="7"/><path d="{bars}" stroke="#FFE9A0" stroke-width="1.5" opacity=".7" transform="translate(-2 0)"/>')
S.add(f'<path d="M1100 430H1600M1100 700H1600" stroke="#C99A2E" stroke-width="12"/><path d="M1100 426H1600" stroke="#FFE9A0" stroke-width="2"/>')
for x in range(1128, 1600, 72):
    S.add(f'<circle cx="{x}" cy="418" r="10" fill="{gold}"/>')
# mains tendues à travers la grille
hands = []
for i in range(9):
    x = 1120 + i * 52 + rng.uniform(-10, 10); y = rng.uniform(560, 680)
    L = rng.uniform(40, 80)
    hands.append(f'<path d="M{f(x+L)} {f(y+10)}L{f(x)} {f(y)}" stroke="#7A4A2A" stroke-width="10" stroke-linecap="round"/><path d="M{f(x+L*.6)} {f(y+6)}l12 3" stroke="{rng.choice(["#C0272D","#F28C28","#E8C42A"])}" stroke-width="4"/>')
S.add("".join(hands))

# ---------- la montagne d'Annakut ----------
mx, my = 800, 700
# plateaux de cuivre en gradins
for k, (w, y) in enumerate([(560, 770), (470, 735), (380, 705)]):
    S.add(f'<ellipse cx="{mx}" cy="{y+10}" rx="{w/2}" ry="{24-k*3}" fill="#3A1A08"/><ellipse cx="{mx}" cy="{y}" rx="{w/2}" ry="{22-k*3}" fill="{copper}"/>'
          f'<ellipse cx="{mx}" cy="{y-3}" rx="{w/2-12}" ry="{15-k*3}" fill="none" stroke="#FFD0A0" stroke-width="2" opacity=".6"/>')
# cône : moitié riz blanc, couronne de boondi doré
cone = f"M{mx-170} 700C{mx-130} 600 {mx-60} 420 {mx} 360C{mx+60} 420 {mx+130} 600 {mx+170} 700Z"
S.add(f'<path d="{cone}" fill="{rice}"/>')
band = f"M{mx-118} 560C{mx-70} 470 {mx-36} 410 {mx} 380C{mx+36} 410 {mx+70} 470 {mx+118} 560Q{mx} 590 {mx-118} 560Z"
S.add(f'<path d="{band}" fill="{boondi}"/>')
# grains de boondi
gr = []
for i in range(260):
    t = rng.random(); y = 390 + t * 165; half = (y - 380) * .66
    x = mx + rng.uniform(-half, half)
    gr.append(f"M{f(x-2.5)} {f(y)}a2.5 2.5 0 1 1 5 0a2.5 2.5 0 1 1 -5 0Z")
S.add(f'<path d="{"".join(gr[::2])}" fill="#FFD36A"/><path d="{"".join(gr[1::2])}" fill="#B8641A" opacity=".7"/>')
# texture de riz
rg = []
for i in range(300):
    y = rng.uniform(570, 700); half = 118 + (y - 560) * .38
    x = mx + rng.uniform(-half, half)
    rg.append(f"M{f(x)} {f(y)}l3 -1")
S.add(f'<path d="{"".join(rg)}" stroke="#C8BCA0" stroke-width="1.4"/>')
# ombre du cône côté droit (lumière principale = lampe d'aarti à gauche)
S.add(f'<path d="M{mx} 360C{mx+60} 420 {mx+130} 600 {mx+170} 700H{mx+40}C{mx+40} 560 {mx+20} 440 {mx} 360Z" fill="#5A2A10" opacity=".35"/>')
# laddoo au sommet
S.add(f'<circle cx="{mx}" cy="345" r="34" fill="{boondi}"/><circle cx="{mx-10}" cy="334" r="10" fill="#FFF4C0" opacity=".85"/>'
      f'<path d="M{mx-34} 345a34 34 0 0 0 68 0" fill="#9A4A14" opacity=".3"/>')
S.add(f'<circle cx="{mx-12}" cy="330" r="5" fill="#FFFFFF"/>')
# feuilles de tulsi et œillets autour
S.add(garland(mx - 175, 700, mx + 175, 700, -30, "#F28C28", 9))
S.add(garland(mx - 120, 560, mx + 120, 560, -18, "#E86A1A", 6))
# plateaux de douceurs safran, fruits
def sweets(cx, cy, w, cols):
    o = [f'<ellipse cx="{cx}" cy="{cy+6}" rx="{w}" ry="{w*.28}" fill="#3A1A08"/><ellipse cx="{cx}" cy="{cy}" rx="{w}" ry="{w*.28}" fill="{copper}"/>']
    for i in range(int(w / 5)):
        x = cx + rng.uniform(-w * .7, w * .7); y = cy - rng.uniform(4, w * .35)
        r = rng.uniform(5, 9)
        c = rng.choice(cols)
        o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"/><circle cx="{f(x-r*.3)}" cy="{f(y-r*.3)}" r="{f(r*.3)}" fill="#FFF6D8" opacity=".6"/>')
    return "".join(o)
for cx, cy, w in ((520, 800, 70), (650, 830, 80), (950, 830, 80), (1080, 800, 70), (420, 850, 66), (1180, 852, 62)):
    S.add(sweets(cx, cy, w, ["#F28C28", "#E8C42A", "#8A4A1A", "#C0272D", "#F6F1E1", "#6A9A2A"]))
# lampes à ghee
for x, y in ((460, 760), (560, 740), (1040, 740), (1140, 760), (700, 720), (900, 720)):
    S.add(f'<circle cx="{x}" cy="{y-14}" r="30" fill="#FFC45A" opacity=".55" filter="{S.blur(10)}" style="mix-blend-mode:screen"/>'
          f'<path d="M{x-12} {y}q12 10 24 0z" fill="{gold}"/><ellipse cx="{x}" cy="{y-10}" rx="4" ry="9" fill="{flame}"/>')

# ---------- le prêtre de dos, aarti levée ----------
px, py = 520, 1000
# dhoti blanc et châle
body = smooth([(px-80, py+20), (px-74, py-120), (px-66, py-250), (px-50, py-330), (px-20, py-350), (px+30, py-352), (px+66, py-334), (px+82, py-260), (px+86, py-120), (px+92, py+20)], t=.35)
S.add(f'<path d="{body}" fill="{S.lin("dhoti", [(0, "#2A1E14"), (.6, "#8A7A62"), (1, "#E8DCC4")], 0, 0, 1, 0)}"/>')
S.add(f'<path d="M{px+30} {py-352}Q{px+66} {py-334} {px+82} {py-260}" stroke="#FFD890" stroke-width="6" fill="none"/>')
S.add(f'<path d="M{px-60} {py-300}Q{px+10} {py-200} {px+80} {py-280}" stroke="#C0272D" stroke-width="10" fill="none" opacity=".85"/>')
# bras droit levé vers la lampe
S.add(f'<path d="M{px+60} {py-320}Q{px+110} {py-380} {px+150} {py-460}" stroke="#5A3420" stroke-width="30" stroke-linecap="round" fill="none"/>'
      f'<path d="M{px+64} {py-326}Q{px+112} {py-384} {px+150} {py-460}" stroke="#E8A060" stroke-width="5" fill="none" opacity=".8"/>')
# tête (de dos) : crâne rasé avec shikha, nuque
S.add(f'<ellipse cx="{px+8}" cy="{py-385}" rx="40" ry="46" fill="#5A3420"/><path d="M{px+40} {py-410}Q{px+52} {py-380} {px+40} {py-350}" stroke="#E8A060" stroke-width="5" fill="none" opacity=".8"/>'
      f'<path d="M{px+2} {py-430}q8-8 12 4" stroke="#1A0E08" stroke-width="5" fill="none"/>')
# lampe d'aarti à plusieurs flammes
lx, ly = px + 160, py - 490
S.add(f'<circle cx="{lx}" cy="{ly-20}" r="130" fill="#FFD27A" opacity=".55" filter="{S.blur(36)}" style="mix-blend-mode:screen"/>')
S.add(f'<path d="M{lx-6} {ly+40}V{ly}" stroke="{gold}" stroke-width="8"/><path d="M{lx-50} {ly}Q{lx} {ly+24} {lx+50} {ly}Z" fill="{gold}"/>'
      f'<path d="M{lx-34} {ly-26}Q{lx} {ly-12} {lx+34} {ly-26}L{lx+28} {ly-16}Q{lx} {ly-4} {lx-28} {ly-16}Z" fill="{gold}"/>')
for dx, dy in ((-40, -4), (-20, 0), (0, 2), (20, 0), (40, -4), (-24, -30), (0, -28), (24, -30), (0, -52)):
    S.add(f'<ellipse cx="{lx+dx}" cy="{ly+dy-12}" rx="6" ry="14" fill="{flame}"/><ellipse cx="{lx+dx}" cy="{ly+dy-10}" rx="2.5" ry="6" fill="#FFFFFF"/>')
S.add(f'<circle cx="{lx}" cy="{ly-20}" r="50" fill="#FFF0C0" opacity=".55" filter="{S.blur(14)}" style="mix-blend-mode:screen"/>')
# reflets sur cuivre/or
S.add(f'<circle cx="{mx}" cy="350" r="70" fill="#FFE6A0" opacity=".25" filter="{S.blur(20)}" style="mix-blend-mode:screen"/>')

# premier plan : sol de marbre sombre, bord de plateau
S.add(sweets(820, 930, 140, ["#F28C28", "#E8C42A", "#C0272D", "#8A4A1A"]))
S.add(sweets(1020, 960, 110, ["#F6F1E1", "#E8C42A", "#6A9A2A"]))
S.add(f'<path d="{body}" fill="none"/>')
S.finish(grain=.09, vignette=.6, vcol="#0A0503", bottom=.6, bcol="#0A0503")
print(S.save('./art/annakut-dakor.svg'))
