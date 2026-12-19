import sys, random, math
sys.path.insert(0, './gen')
from lib import *

rng = random.Random(17)
S = SVG("yal", "Nuit de Yalda : à la lueur des bougies, une grand-mère ouvre le Divan de Hafez au milieu des grenades, de la pastèque et des verres de thé, devant la fenêtre sur la nuit d'hiver")

wallg = S.rad("mur", [(0, "#6A2E22"), (.5, "#3A1A16"), (1, "#160A0C")], cx=.5, cy=.55, r=.7)
nightg = S.lin("nuit", [(0, "#0E1530"), (.6, "#1D2747"), (1, "#3A4A78")])
candle = S.rad("bougie", [(0, "#FFE9B0", .9), (.3, "#E0A84A", .45), (1, "#E0A84A", 0)])
flame = S.rad("flamme", [(0, "#FFFFFF"), (.35, "#FFE9A0"), (1, "#F08A2A")], cx=.5, cy=.7, r=.6)
gold = S.lin("or", [(0, "#FFF0B8"), (.5, "#E0A84A"), (1, "#7A4E14")], 0, 0, 1, 1)
pom = S.rad("grenade", [(0, "#E8475B"), (.55, "#9B1B30"), (1, "#4A0A14")], cx=.35, cy=.3, r=.75)
tea = S.lin("the", [(0, "#F2B04A"), (1, "#8A3A0E")])
glass = S.lin("verre", [(0, "#FFFFFF", .5), (.3, "#FFFFFF", .05), (1, "#FFFFFF", .25)], 0, 0, 1, 0)
S.d(f'<pattern id="{S.id("termeh")}" width="64" height="48" patternUnits="userSpaceOnUse" patternTransform="scale(.72)">'
    '<rect width="64" height="48" fill="#7A1424"/>'
    '<path d="M16 34c-8 0-10-10-4-16 5-5 12-6 14-14 3 8-2 14-2 20 0 6-3 10-8 10z" fill="#C88A2E"/><path d="M16 30c-4 0-5-6-2-9 3-3 7-4 8-8" fill="none" stroke="#2E3A6A" stroke-width="2"/>'
    '<path d="M48 10c8 0 10 10 4 16-5 5-12 6-14 14-3-8 2-14 2-20 0-6 3-10 8-10z" fill="#2E6A4A"/><circle cx="48" cy="18" r="3" fill="#E0A84A"/>'
    '<circle cx="16" cy="26" r="2.5" fill="#F2E6C8"/><path d="M0 46h64" stroke="#E0A84A" stroke-width="1.5"/></pattern>')
S.d(f'<pattern id="{S.id("tapis")}" width="80" height="80" patternUnits="userSpaceOnUse">'
    '<rect width="80" height="80" fill="#8A1A22"/><path d="M40 6L74 40 40 74 6 40Z" fill="#1D2747"/><path d="M40 18L62 40 40 62 18 40Z" fill="#B8802A"/>'
    '<circle cx="40" cy="40" r="7" fill="#8A1A22"/><path d="M0 0l10 10M80 0l-10 10M0 80l10-10M80 80l-10-10" stroke="#E8D4A8" stroke-width="3"/></pattern>')
S.d(f'<pattern id="{S.id("fleur")}" width="30" height="30" patternUnits="userSpaceOnUse">'
    '<rect width="30" height="30" fill="#E8E0D0"/><circle cx="8" cy="8" r="3" fill="#B84A5A" opacity=".6"/><circle cx="23" cy="22" r="2.5" fill="#5A7AA8" opacity=".6"/><path d="M20 6q3 3 0 6" stroke="#7A9A5A" stroke-width="1.5" fill="none"/></pattern>')

S.add(f'<rect width="1600" height="1000" fill="{wallg}"/>')

# ---------- fenêtre sur la nuit d'hiver (droite) ----------
wx0, wy0, wx1, wy1 = 1060, 70, 1460, 470
S.add(f'<rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}" fill="{nightg}"/>')
S.add(stars(rng, 50, wx0, wx1, wy0, wy0 + 180, "#DDE6FF"))
S.add(f'<path d="{ridge(rng, wx0, wx1, 300, 40, bottom=wy1, levels=6)}" fill="#3A4A70"/>')
S.add(f'<path d="{ridge(rng, wx0, wx1, 300, 40, bottom=wy1, levels=6)}" fill="none"/>')
# neige sur les crêtes d'Alborz
snow = ridge_pts(rng, wx0, wx1, 296, 36, levels=6)
S.add(f'<path d="{poly(snow, False)}" stroke="#C8D4F0" stroke-width="3" fill="none" opacity=".45"/>')
# lumières de la ville
city = []
for i in range(160):
    x = rng.uniform(wx0, wx1); y = rng.uniform(360, wy1)
    city.append(f"M{f(x)} {f(y)}h{rng.choice([1.5, 2, 3])}")
S.add(f'<path d="{"".join(city)}" stroke="#FFD27A" stroke-width="2" opacity=".85"/>')
S.add(f'<rect x="{wx0}" y="340" width="{wx1-wx0}" height="130" fill="#FFB060" opacity=".12" filter="{S.blur(10)}"/>')
# givre dans les coins
for cx, cy in ((wx0, wy1), (wx1, wy1), (wx0, wy0)):
    S.add(f'<circle cx="{cx}" cy="{cy}" r="90" fill="#E8F0FF" opacity=".22" filter="{S.blur(20)}"/>')
# croisillons
S.add(f'<path d="M{(wx0+wx1)//2} {wy0}V{wy1}M{wx0} {(wy0+wy1)//2}H{wx1}" stroke="#2A1A16" stroke-width="12"/>'
      f'<rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}" fill="none" stroke="#2A1A16" stroke-width="18"/>')
# rideaux
for side, x in ((-1, wx0 - 10), (1, wx1 + 10)):
    d = f"M{x - side*0} 40Q{x + side*60} 260 {x + side*20} 560L{x + side*110} 560Q{x + side*120} 260 {x + side*100} 40Z"
    S.add(f'<path d="{d}" fill="#5A1420"/><path d="{d}" fill="{S.lin("rid"+str(side), [(0, "#000", .1), (1, "#000", .5)], 0, 0, 1, 0)}"/>')
    S.add(f'<path d="M{x + side*40} 60Q{x + side*70} 300 {x + side*50} 550M{x + side*70} 60Q{x + side*95} 300 {x + side*80} 550" stroke="#2A0A10" stroke-width="4" fill="none" opacity=".5"/>')

# ---------- tapis suspendu (gauche) ----------
S.add(f'<rect x="90" y="60" width="420" height="500" fill="url(#yal-tapis)"/>'
      f'<rect x="90" y="60" width="420" height="500" fill="none" stroke="#E8D4A8" stroke-width="14"/><rect x="112" y="82" width="376" height="456" fill="none" stroke="#1D2747" stroke-width="10"/>'
      f'<ellipse cx="300" cy="310" rx="110" ry="150" fill="#1D2747"/><ellipse cx="300" cy="310" rx="80" ry="118" fill="#B8802A"/><ellipse cx="300" cy="310" rx="40" ry="60" fill="#8A1A22"/>')
S.add(f'<rect x="90" y="60" width="420" height="500" fill="{S.lin("tapsh", [(0, "#0A0406", .55), (1, "#0A0406", .2)], 0, 0, 1, 0)}"/>')

# lueur générale des bougies (une seule source chaude au centre)
S.add(f'<ellipse cx="800" cy="560" rx="620" ry="420" fill="#E0A84A" opacity=".28" filter="{S.blur(60)}" style="mix-blend-mode:screen"/>')

# ---------- la famille autour ----------
S.lin('sitsh', [(0, '#0A0406', .5), (1, '#0A0406', 0)])
def sitter(x, y, s, col, hw, hwcol, kind="seated", mirror=False, lit=1):
    p = person(rng, x, y, s, kind, "down", hw, mirror=mirror)
    p["s"] = s
    dx = 4 if x < 800 else -4
    o = f'<path d="{p["body"]}{p["head"]}{p["hw"]}" fill="#FFC870" opacity=".55" transform="translate({dx} -2)"/>'
    o += f'<path d="{p["body"]}" fill="{col}"/><path d="{p["head"]}" fill="#2A1812"/>' + (f'<path d="{p["hw"]}" fill="{hwcol}"/>' if p["hw"] else "")
    o += f'<path d="{p["body"]}" fill="{S.url("sitsh")}"/>'
    return o
S.add(sitter(250, 760, 2.7, "#2E2A3A", "none", "", mirror=False))
S.add(sitter(450, 740, 2.5, "#4A2030", "veil", "#3A3A5A"))
S.add(sitter(1210, 750, 2.5, "#1E3A4A", "none", ""))
S.add(sitter(1420, 770, 2.8, "#3A2A2A", "veil", "#6A3A4A"))
# enfant penché vers le livre (droite du centre)
S.add(f'<g transform="rotate(-16 1030 720)">{sitter(1040, 740, 2.3, "#2E5A8A", "none", "", kind="child")}</g>')
# coussins
for x, w, c in ((150, 260, "#7A1424"), (1340, 280, "#2E3A6A"), (560, 200, "#8A5A1E")):
    S.add(f'<ellipse cx="{x}" cy="690" rx="{w/2}" ry="40" fill="{c}"/><ellipse cx="{x-20}" cy="676" rx="{w/3}" ry="14" fill="#FFFFFF" opacity=".12"/>')

# grand-mère (au centre, derrière le livre), tête penchée vers les pages : châle fleuri clair
gx, gy = 800, 640
ch_ = f"M{gx-160} {gy+60}Q{gx-170} {gy-90} {gx-80} {gy-170}Q{gx-50} {gy-250} {gx} {gy-252}Q{gx+50} {gy-250} {gx+80} {gy-170}Q{gx+170} {gy-90} {gx+160} {gy+60}Z"
S.add(f'<path d="{ch_}" fill="url(#yal-fleur)"/>')
S.add(f'<path d="{ch_}" fill="{S.rad("gmsh", [(0, "#FFD27A", .15), (.6, "#1A0A0A", .3), (1, "#1A0A0A", .7)], cx=.5, cy=.95, r=.9)}"/>')
S.add(f'<path d="M{gx-60} {gy-170}Q{gx-40} {gy-120} {gx-90} {gy-40}M{gx+60} {gy-170}Q{gx+40} {gy-120} {gx+90} {gy-40}" stroke="#8A7A68" stroke-width="4" fill="none" opacity=".5"/>')
# visage incliné, à peine visible dans l'ombre du châle, éclairé par-dessous
S.add(f'<path d="M{gx-44} {gy-180}Q{gx} {gy-200} {gx+44} {gy-180}Q{gx+40} {gy-120} {gx} {gy-108}Q{gx-40} {gy-120} {gx-44} {gy-180}Z" fill="#4A2A1E"/>')
S.add(f'<path d="M{gx-36} {gy-140}Q{gx} {gy-106} {gx+36} {gy-140}Q{gx+26} {gy-116} {gx} {gy-112}Q{gx-26} {gy-116} {gx-36} {gy-140}Z" fill="#D8986A" opacity=".6"/>')
S.add(f'<path d="M{gx-50} {gy-176}Q{gx} {gy-212} {gx+50} {gy-176}" stroke="#F2EADC" stroke-width="6" fill="none" opacity=".8"/>')

# ---------- la table basse, nappe termeh ----------
S.add(f'<path d="M80 700Q800 670 1520 700L1600 760V1000H0V760Z" fill="url(#yal-termeh)"/>')
S.add(f'<path d="M80 700Q800 670 1520 700L1600 760V1000H0V760Z" fill="{S.lin("tabsh", [(0, "#FFD27A", .15), (.3, "#1A0A0A", .1), (1, "#0A0406", .75)])}"/>')
S.add(f'<path d="M0 760Q800 730 1600 760" stroke="#E0A84A" stroke-width="5" fill="none"/>')

# ---------- le Divan de Hafez ouvert (point focal) ----------
bx, by = 800, 590
book = f"M{bx-190} {by+20}Q{bx-100} {by-30} {bx} {by}Q{bx+100} {by-30} {bx+190} {by+20}L{bx+180} {by+110}Q{bx+90} {by+80} {bx} {by+108}Q{bx-90} {by+80} {bx-180} {by+110}Z"
S.add(f'<path d="M{bx-200} {by+30}L{bx-192} {by+122}Q{bx} {by+120} {bx+192} {by+122}L{bx+200} {by+30}Z" fill="#5A1420"/>')
S.add(f'<path d="{book}" fill="#F4E8CC"/>')
S.add(f'<path d="{book}" fill="{S.lin("pages", [(0, "#C8B088", .4), (.45, "#FFFFFF", 0), (.5, "#8A6A40", .35), (.55, "#FFFFFF", 0), (1, "#C8B088", .4)], 0, 0, 1, 0)}"/>')
# enluminures : cadres dorés, sarlowh, motifs floraux (aucune écriture lisible)
for side in (-1, 1):
    cx = bx + side * 95
    S.add(f'<path d="M{cx-70} {by+14}Q{cx} {by-6 if side<0 else by-6} {cx+70} {by+14}L{cx+66} {by+92}Q{cx} {by+76} {cx-66} {by+92}Z" fill="none" stroke="{gold}" stroke-width="3"/>')
    S.add(f'<path d="M{cx-56} {by+20}Q{cx} {by+6} {cx+56} {by+20}L{cx+54} {by+38}Q{cx} {by+24} {cx-54} {by+38}Z" fill="#2E4A8A"/>'
          f'<path d="M{cx-40} {by+24}Q{cx} {by+12} {cx+40} {by+24}" stroke="{gold}" stroke-width="4" fill="none"/>')
    for k in range(4):
        yy = by + 50 + k * 10
        S.add(f'<path d="M{cx-46} {yy}Q{cx} {yy-8} {cx+46} {yy}" stroke="#6A4A30" stroke-width="1.6" fill="none" stroke-dasharray="7 3 2 3" opacity=".7"/>')
    S.add(f'<circle cx="{cx}" cy="{by+62}" r="5" fill="#9B1B30"/>')
# mains âgées tenant le livre
for side in (-1, 1):
    hx = bx + side * 178
    S.add(f'<path d="M{hx + side*40} {by+60}Q{hx + side*10} {by+40} {hx - side*14} {by+56}Q{hx - side*22} {by+74} {hx - side*6} {by+86}Q{hx + side*20} {by+100} {hx + side*44} {by+96}Z" fill="#B07850"/>'
          f'<path d="M{hx - side*10} {by+60}q{-side*12} 8 {-side*14} 16M{hx} {by+66}q{-side*10} 8 {-side*12} 18" stroke="#7A4A30" stroke-width="2" fill="none"/>'
          f'<path d="M{hx + side*40} {by+60}L{hx + side*90} {by+40}L{hx + side*100} {by+100}L{hx + side*44} {by+96}Z" fill="url(#yal-fleur)"/>')
# halo sur les pages
S.add(f'<ellipse cx="{bx}" cy="{by+40}" rx="220" ry="90" fill="#FFF0C0" opacity=".35" filter="{S.blur(22)}" style="mix-blend-mode:screen"/>')

# ---------- objets sur la table ----------
def candle_at(x, y, h, r=11):
    return (f'<circle cx="{x}" cy="{y-h-14}" r="90" fill="{candle}"/>'
            f'<rect x="{x-r}" y="{y-h}" width="{2*r}" height="{h}" fill="{S.lin("cire", [(0, "#F6E8D0"), (1, "#B89870")], 0, 0, 1, 0)}"/>'
            f'<ellipse cx="{x}" cy="{y-h}" rx="{r}" ry="4" fill="#FFF4E0"/><ellipse cx="{x}" cy="{y-h-14}" rx="6" ry="14" fill="{flame}"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{r+10}" ry="6" fill="{gold}"/>')
for x, y, h in ((560, 720, 70), (610, 728, 46), (1020, 724, 60), (1080, 732, 90)):
    S.add(candle_at(x, y, h))
def tea_glass(x, y):
    return (f'<path d="M{x-16} {y-56}Q{x-20} {y-30} {x-12} {y}H{x+12}Q{x+20} {y-30} {x+16} {y-56}Z" fill="{tea}" opacity=".9"/>'
            f'<path d="M{x-16} {y-56}Q{x-20} {y-30} {x-12} {y}H{x+12}Q{x+20} {y-30} {x+16} {y-56}Z" fill="{glass}"/>'
            f'<ellipse cx="{x}" cy="{y-56}" rx="16" ry="4" fill="none" stroke="#FFFFFF" stroke-width="1.5" opacity=".6"/>'
            f'<ellipse cx="{x}" cy="{y+4}" rx="26" ry="7" fill="{gold}"/>')
for x, y in ((470, 750), (1150, 752), (690, 762)):
    S.add(tea_glass(x, y))
# coupe de fruits secs et pistaches
def nut_bowl(x, y, w, cols):
    o = [f'<path d="M{x-w} {y-20}Q{x} {y+40} {x+w} {y-20}Z" fill="{gold}"/><path d="M{x-w*.3} {y+14}h{w*.6}l-8 16h{-w*.6+16}z" fill="{gold}"/>']
    for i in range(int(w * .9)):
        xx = x + rng.uniform(-w * .85, w * .85); yy = y - 20 - rng.uniform(0, w * .35) * (1 - abs(xx - x) / w)
        c = rng.choice(cols)
        o.append(f'<ellipse cx="{f(xx)}" cy="{f(yy)}" rx="{rng.uniform(4,7):.1f}" ry="{rng.uniform(3,5):.1f}" fill="{c}" transform="rotate({rng.randint(0,180)} {f(xx)} {f(yy)})"/>')
    return "".join(o)
S.add(nut_bowl(920, 760, 64, ["#93C572", "#C8A878", "#7A5A3A", "#E8D8B0", "#A8C888"]))
S.add(nut_bowl(380, 770, 58, ["#C8A878", "#8A5A3A", "#F2E6C8", "#93C572"]))
# bol de grains de grenade
S.add(f'<path d="M1240 760Q1290 810 1340 760Z" fill="#E8E4DA"/><ellipse cx="1290" cy="760" rx="50" ry="12" fill="#9B1B30"/>'
      + "".join(f'<circle cx="{1290+rng.uniform(-42,42):.1f}" cy="{758+rng.uniform(-6,4):.1f}" r="3" fill="#E8475B"/>' for _ in range(40)))
# pastèque tranchée (gauche)
S.add(f'<path d="M150 860Q260 700 400 860Z" fill="#2E6A3A"/><path d="M162 856Q260 716 388 856Z" fill="#F2F0D8"/><path d="M174 852Q260 732 376 852Z" fill="#E8475B"/>'
      + "".join(f'<ellipse cx="{260+rng.uniform(-70,70):.1f}" cy="{830+rng.uniform(-50,10):.1f}" rx="3" ry="5" fill="#1A1A1A"/>' for _ in range(14)))
# grenades ouvertes au premier plan
def pomegranate(x, y, r, opened=True):
    o = [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{pom}"/>', f'<path d="M{x-8} {y-r+2}l4-14 4 8 4-8 4 14z" fill="#7A1424"/>']
    if opened:
        o.append(f'<path d="M{x-r*.75} {y-r*.15}Q{x} {y-r*.5} {x+r*.75} {y-r*.15}Q{x+r*.6} {y+r*.55} {x} {y+r*.6}Q{x-r*.6} {y+r*.55} {x-r*.75} {y-r*.15}Z" fill="#F2E0C8"/>')
        for i in range(int(r * 1.4)):
            xx = x + rng.uniform(-r * .6, r * .6); yy = y + rng.uniform(-r * .25, r * .5)
            o.append(f'<ellipse cx="{f(xx)}" cy="{f(yy)}" rx="{f(r*.07)}" ry="{f(r*.09)}" fill="{rng.choice(["#9B1B30","#C0273A","#E8475B"])}"/>')
        o.append(f'<circle cx="{x-r*.2:.0f}" cy="{y:.0f}" r="{r*.05:.1f}" fill="#FFFFFF" opacity=".8"/>')
    o.append(f'<path d="M{x-r*.6} {y-r*.6}A{r} {r} 0 0 1 {x+r*.2} {y-r*.95}" stroke="#FFB0B8" stroke-width="{r*.08:.1f}" fill="none" opacity=".5"/>')
    return "".join(o)
S.add(pomegranate(1320, 860, 90))
S.add(pomegranate(1470, 900, 70, False))
S.add(pomegranate(520, 880, 62))
S.add(pomegranate(640, 900, 50, False))
S.add(pomegranate(90, 930, 80))

S.finish(grain=.09, vignette=.55, vcol="#0A0406", bottom=.45, bcol="#0A0406")
print(S.save('./art/shab-e-yalda.svg'))
