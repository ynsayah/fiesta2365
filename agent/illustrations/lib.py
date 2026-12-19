"""Petite boîte à outils SVG pour les illustrations Fiesta365."""
import math, random

def f(v):
    """arrondi 1 décimale, sans zéros inutiles"""
    s = f"{v:.1f}"
    if s.endswith(".0"):
        s = s[:-2]
    if s == "-0":
        s = "0"
    return s


def smooth(pts, closed=True, t=0.5):
    """Catmull-Rom -> Bézier. pts: [(x,y)]"""
    n = len(pts)
    if closed and n > 2:
        a = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
        if a < 0:
            pts = pts[::-1]
    if n < 3:
        return "M" + " L".join(f"{f(x)} {f(y)}" for x, y in pts)
    d = [f"M{f(pts[0][0])} {f(pts[0][1])}"]
    rng_ = range(n) if closed else range(n - 1)
    for i in rng_:
        p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[i]
        p1 = pts[i]
        p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) * t / 3, p1[1] + (p2[1] - p0[1]) * t / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * t / 3, p2[1] - (p3[1] - p1[1]) * t / 3)
        d.append(f"C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}")
    if closed:
        d.append("Z")
    return "".join(d)


def poly(pts, closed=True):
    s = "M" + " ".join(f"{f(x)} {f(y)}" for x, y in pts)
    return s + ("Z" if closed else "")


class SVG:
    def __init__(self, prefix, title):
        self.px = prefix
        self.title = title
        self.defs = []
        self.body = []
        self._blur = {}

    def id(self, n):
        return f"{self.px}-{n}"

    def url(self, n):
        return f"url(#{self.px}-{n})"

    def add(self, s):
        self.body.append(s)

    def d(self, s):
        self.defs.append(s)

    def lin(self, name, stops, x1=0, y1=0, x2=0, y2=1, user=False):
        st = "".join(
            f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{op}"' if op != 1 else "") + "/>"
            for o, c, *r in stops for op in [r[0] if r else 1])
        u = ' gradientUnits="userSpaceOnUse"' if user else ""
        self.d(f'<linearGradient id="{self.id(name)}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{u}>{st}</linearGradient>')
        return self.url(name)

    def rad(self, name, stops, cx=.5, cy=.5, r=.5, fx=None, fy=None, user=False):
        st = "".join(
            f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{op}"' if op != 1 else "") + "/>"
            for o, c, *r_ in stops for op in [r_[0] if r_ else 1])
        u = ' gradientUnits="userSpaceOnUse"' if user else ""
        fxy = (f' fx="{fx}"' if fx is not None else "") + (f' fy="{fy}"' if fy is not None else "")
        self.d(f'<radialGradient id="{self.id(name)}" cx="{cx}" cy="{cy}" r="{r}"{fxy}{u}>{st}</radialGradient>')
        return self.url(name)

    def blur(self, sd):
        if sd not in self._blur:
            n = f"b{str(sd).replace('.', '_')}"
            self.d(f'<filter id="{self.id(n)}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{sd}"/></filter>')
            self._blur[sd] = self.url(n)
        return self._blur[sd]

    def finish(self, grain=.08, vignette=.55, vcol="#0B0A1A", bottom=.0, bcol=None):
        if bottom:
            g = self.lin("basfonce", [(0, bcol or vcol, 0), (1, bcol or vcol, bottom)])
            self.add(f'<rect y="620" width="1600" height="380" fill="{g}"/>')
        if grain:
            self.d(f'<filter id="{self.id("grain")}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch" seed="7"/><feColorMatrix type="saturate" values="0"/></filter>')
            self.add(f'<rect width="1600" height="1000" fill="#fff" filter="{self.url("grain")}" opacity="{grain}" style="mix-blend-mode:overlay"/>')
        if vignette:
            v = self.rad("vign", [(.55, vcol, 0), (1, vcol, vignette)], cx=.5, cy=.45, r=.75)
            self.add(f'<rect width="1600" height="1000" fill="{v}"/>')

    def save(self, path):
        s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice">'
             f'<title>{self.title}</title><defs>' + "\n".join(self.defs) + "</defs>\n" + "\n".join(self.body) + "</svg>")
        open(path, "w", encoding="utf-8").write(s)
        return len(s)


# ---------- terrain ----------
def ridge_pts(rng, x0, x1, base, amp, rough=.55, levels=7, seedpts=None):
    pts = seedpts or [(x0, base + rng.uniform(-amp, amp) * .5), (x1, base + rng.uniform(-amp, amp) * .5)]
    a = amp
    for _ in range(levels):
        new = []
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            new.append((xa, ya))
            new.append(((xa + xb) / 2 + rng.uniform(-.1, .1) * (xb - xa), (ya + yb) / 2 + rng.uniform(-a, a)))
        new.append(pts[-1])
        pts = new
        a *= rough
    return pts


def ridge(rng, x0, x1, base, amp, bottom=1000, **kw):
    pts = ridge_pts(rng, x0, x1, base, amp, **kw)
    return poly([(x0, bottom)] + pts + [(x1, bottom)])


# ---------- personnages ----------
def person(rng, x, y, s=1.0, kind="man", arms="down", hw="none", w=None, lean=0.0, mirror=False):
    """Silhouette debout, pieds en (x,y), hauteur ~170*s. Renvoie dict de sous-chemins:
    body, head, hw (coiffe). kind: man|skirt|robe|poncho|coat|child"""
    w = w if w is not None else rng.uniform(.88, 1.15)
    hh = rng.uniform(.94, 1.06)
    if kind == "child":
        s *= .62; w *= 1.05
    if kind == "seated":
        hh *= .66; kind = "coat"
    def T(px, py):
        px *= w
        if mirror:
            px = -px
        px += -py * lean
        return (x + px * s, y + py * s * hh)
    r = 10 if kind != "child" else 12
    hy = -158
    J = lambda: rng.uniform(-1.2, 1.2)
    sh = rng.uniform(-2, 3)  # pente d'épaule
    if kind in ("man", "child"):
        R = [(4, -146), (14, -143 + sh), (21, -137 + sh), (23, -118), (22, -95), (20, -84), (15, -82),
             (14, -40), (13, -4), (15, 0), (4, 0), (2, -60)]
    elif kind == "coat":
        R = [(4, -146), (15, -143 + sh), (23, -136 + sh), (26, -104), (27, -60), (16, -54), (14, -4), (16, 0), (5, 0), (2, -50)]
    elif kind == "skirt":
        R = [(4, -146), (13, -143 + sh), (19, -137 + sh), (20, -112), (18, -94), (15, -88),
             (19, -50), (23, -6), (22, 0), (1, 1)]
    elif kind == "robe":
        R = [(4, -146), (14, -143 + sh), (21, -136 + sh), (23, -112), (22, -88), (19, -80),
             (20, -40), (21, -2), (1, 1)]
    elif kind == "poncho":
        R = [(4, -146), (16, -142), (28, -122), (35, -90), (28, -82), (15, -80), (14, -40), (13, -4), (15, 0), (4, 0), (2, -60)]
    else:
        raise ValueError(kind)
    R = [(px + (J() if 0 < i < len(R) - 2 else 0), py + (J() if 0 < i < len(R) - 2 else 0)) for i, (px, py) in enumerate(R)]
    def armup(side_pts):
        a = rng.uniform(-6, 14)
        ex, hx = 22 + a * .5, 24 + a
        arm = [(9, -145), (ex - 7, -170), (hx - 6, -200), (hx - 3, -206), (hx + 4, -204), (hx + 3, -197), (ex + 2, -170), (21, -137)]
        return side_pts[:1] + arm + [p for p in side_pts[3:]]
    if arms in ("raise_r", "raise_both"):
        R2 = armup(R)
    else:
        R2 = R
    L = [(-px, py) for px, py in R]
    if arms in ("raise_l", "raise_both"):
        L = [(-px, py) for px, py in armup(R)]
    pts = R2 + list(reversed(L))
    if s < 1.25:
        body = "M" + "L".join(f"{round(a)} {round(b)}" for a, b in (T(*p) for p in pts)) + "Z"
    else:
        body = smooth([T(*p) for p in pts], t=.35)
    # tête
    cx, cy = T(0, hy)
    rr = r * s * (w * .25 + .75)
    if s < .7:
        head = f"M{round(cx - rr)} {round(cy)}a{f(rr)} {f(rr * 1.12)} 0 1 1 {f(2 * rr)} 0a{f(rr)} {f(rr * 1.12)} 0 1 1 {f(-2 * rr)} 0Z"
    else:
        head = f"M{f(cx - rr)} {f(cy)}a{f(rr)} {f(rr * 1.12)} 0 1 1 {f(2 * rr)} 0a{f(rr)} {f(rr * 1.12)} 0 1 1 {f(-2 * rr)} 0Z"
    hwp = ""
    if hw == "hat":  # chapeau à bord
        bw = 24 * s
        hwp = (f"M{f(cx - bw)} {f(cy - 5 * s)}q{f(bw)} {f(-7 * s)} {f(2 * bw)} 0q{f(-bw)} {f(5 * s)} {f(-2 * bw)} 0Z"
               f"M{f(cx - 10 * s)} {f(cy - 7 * s)}c0 {f(-14 * s)} {f(20 * s)} {f(-14 * s)} {f(20 * s)} 0Z")
    elif hw == "turban":
        hwp = smooth([(cx - 13 * s, cy - 2 * s), (cx - 14 * s, cy - 12 * s), (cx - 4 * s, cy - 21 * s), (cx + 8 * s, cy - 19 * s), (cx + 14 * s, cy - 10 * s), (cx + 13 * s, cy - 2 * s)], t=.4)
    elif hw == "wrap":  # foulard noué haut (Ghana)
        hwp = smooth([(cx - 12 * s, cy + 1 * s), (cx - 15 * s, cy - 14 * s), (cx - 8 * s, cy - 27 * s), (cx + 6 * s, cy - 30 * s), (cx + 16 * s, cy - 18 * s), (cx + 12 * s, cy + 1 * s)], t=.4)
    elif hw == "veil":
        hwp = smooth([(cx - 13 * s, cy + 2 * s), (cx - 11 * s, cy - 11 * s), (cx, cy - 15 * s), (cx + 11 * s, cy - 11 * s), (cx + 13 * s, cy + 2 * s),
                      (cx + 19 * s, cy + 22 * s), (cx + 22 * s, cy + 30 * s), (cx - 22 * s, cy + 30 * s), (cx - 19 * s, cy + 22 * s)], t=.4)
    elif hw == "bun":
        hwp = f"M{f(cx - 6 * s)} {f(cy - 13 * s)}a{f(6 * s)} {f(5 * s)} 0 1 1 {f(12 * s)} 0a{f(6 * s)} {f(5 * s)} 0 1 1 {f(-12 * s)} 0Z"
    elif hw == "cap":
        hwp = f"M{f(cx - 11 * s)} {f(cy - 3 * s)}c0 {f(-17 * s)} {f(22 * s)} {f(-17 * s)} {f(22 * s)} 0Z"
    elif hw == "hani":  # coiffe haute à perles et pompons
        hwp = (smooth([(cx - 13 * s, cy - 1 * s), (cx - 15 * s, cy - 16 * s), (cx - 9 * s, cy - 26 * s), (cx + 9 * s, cy - 26 * s), (cx + 15 * s, cy - 16 * s), (cx + 13 * s, cy - 1 * s)], t=.4))
    return {"body": body, "head": head, "hw": hwp, "top": (cx, cy - rr), "shoulder": T(0, -140)}


def crowd_row(rng, x0, x1, y, s, gap=(26, 40), kinds=None, hws=None, arms_p=.08, child_p=.05, yj=6, sj=.1):
    """liste de personnes (dict) le long d'une rangée"""
    kinds = kinds or [("man", 1)]
    hws = hws or [("none", 1)]
    def pick(lst):
        tot = sum(w for _, w in lst); r = rng.uniform(0, tot)
        for k, w in lst:
            r -= w
            if r <= 0:
                return k
        return lst[-1][0]
    out = []
    x = x0
    while x < x1:
        sc = s * rng.uniform(1 - sj, 1 + sj)
        k = pick(kinds)
        a = "down"
        u = rng.random()
        if u < arms_p:
            a = rng.choice(["raise_r", "raise_l", "raise_both"])
        p = person(rng, x, y + rng.uniform(-yj, yj), sc, k, a, pick(hws), mirror=rng.random() < .5)
        p["x"] = x; p["s"] = sc
        out.append(p)
        if rng.random() < child_p:  # enfant sur les épaules
            sx, sy = p["shoulder"]
            c = person(rng, sx, sy + 70 * sc * .62, sc * .9, "child", rng.choice(["down", "raise_both"]), "none")
            c["x"] = x; c["s"] = sc; out.append(c)
        x += rng.uniform(*gap) * s
    return out


def crowd_d(people, parts=("body", "head", "hw")):
    return "".join(p[k] for p in people for k in parts if p.get(k))


def catenary(x0, y0, x1, y1, sag, n=24):
    pts = []
    for i in range(n + 1):
        t = i / n
        x = x0 + (x1 - x0) * t
        y = y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)
        pts.append((x, y))
    return pts


def stars(rng, n, x0, x1, y0, y1, col="#fff"):
    out = []
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1) ** 1
        r = rng.choice([.6, .8, 1, 1, 1.3, 1.8])
        out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{col}" opacity="{rng.uniform(.3, .95):.2f}"/>')
    return "".join(out)


def dressed(S, p, top, bottom, split, shade=None, head="#3A2216", hw=None, key=[0]):
    """corps en deux couleurs (haut/bas) via clipPath ; split = fraction de hauteur depuis le haut du corps"""
    key[0] += 1
    cid = S.id(f"c{key[0]}")
    S.d(f'<clipPath id="{cid}"><path id="{cid}p" d="{p["body"]}"/></clipPath>')
    x, y = p["shoulder"]
    s = p.get("s", 1)
    ys = y + split * 140 * s
    o = (f'<use href="#{cid}p" fill="{bottom}"/>'
         f'<rect x="{f(x-60*s)}" y="{f(y-80*s)}" width="{f(120*s)}" height="{f(ys-y+80*s)}" fill="{top}" clip-path="url(#{cid})"/>')
    if shade:
        o += f'<use href="#{cid}p" fill="{shade}"/>'
    o += f'<path d="{p["head"]}" fill="{head}"/>'
    if p.get("hw") and hw:
        o += f'<path d="{p["hw"]}" fill="{hw}"/>'
    return o
