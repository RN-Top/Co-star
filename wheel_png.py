"""Chart wheels as clear PNG pictures.

One chart: a single wheel with aspect lines.
Two charts: a bi-wheel, first person inside
(green), second person outside (gold), with
the aspect lines between them.
"""
import io
import math
import random
from datetime import date
from PIL import Image, ImageDraw
from PIL import ImageFilter, ImageChops
from saver import get_font
from chart import SIGNS, find_aspects
from mathx import norm, diff
from texts_signs import SIGN
from texts_planets import PLANET
from style import APP_NAME

GREEN = (0, 255, 65)
DIM = (0, 120, 40)
GOLD = (255, 200, 40)
SOFT = (200, 255, 215)
RED = (255, 70, 90)
BLACK = (0, 0, 0)
RAIN = (0, 40, 14)
SCALE = 2
BODIES = ["Sun", "Moon", "Mercury", "Venus",
          "Mars", "Jupiter", "Saturn",
          "Uranus", "Neptune", "Pluto",
          "North Node"]


def glyph(text):
    return text.replace("︎", "")


def key_of(zodiac):
    return "trop" if zodiac == "Tropical" \
        else "sid"


def asc_of(chart, key):
    for p in chart["points"]:
        if p["name"] == "Ascendant":
            return p[key]
    sun = [p for p in chart["points"]
           if p["name"] == "Sun"][0]
    return sun[key] - sun[key] % 30


def dm(lon):
    """26°28' style."""
    x = lon % 30
    d = int(x)
    m = int((x - d) * 60)
    return f"{d}°{m:02d}'"


def spread(angles, gap):
    """Fan out labels that crowd together.
    Each crowded group is centered on its real
    position, so labels stay near their planets.
    Angles must be in order."""
    groups = [[a] for a in angles]
    moved = True
    while moved and len(groups) > 1:
        moved = False
        pos = [place(g, gap) for g in groups]
        for i in range(len(groups) - 1):
            last = pos[i][-1]
            first = pos[i + 1][0]
            if first - last < gap:
                groups[i] = groups[i] + \
                    groups.pop(i + 1)
                moved = True
                break
    out = []
    for g in groups:
        out.extend(place(g, gap))
    return out


def place(group, gap):
    """Evenly spaced, centered on the group."""
    mid = sum(group) / len(group)
    start = mid - gap * (len(group) - 1) / 2
    return [start + i * gap
            for i in range(len(group))]


def rain(d, S, H, font):
    """Faint falling code in the background."""
    rnd = random.Random(7)
    chars = "0123456789♈♉♊♋♌♍♎♏♐♑♒♓"
    step = S // 26
    for col in range(26):
        x = col * step + step // 2
        y = rnd.randint(-H // 3, H // 2)
        for _ in range(rnd.randint(8, 20)):
            d.text((x, y), rnd.choice(chars),
                   font=font, fill=RAIN)
            y += step


def glow(img):
    """Neon glow: blur a small copy and
    lighten the picture with it."""
    w, h = img.size
    small = img.resize((w // 4, h // 4))
    small = small.filter(
        ImageFilter.GaussianBlur(4))
    halo = small.resize((w, h))
    return ImageChops.screen(img, halo)


class Pen:
    def __init__(self, d, cx, cy, asc):
        self.d, self.cx, self.cy = d, cx, cy
        self.asc = asc

    def ang(self, lon):
        return 180.0 + (lon - self.asc)

    def xy(self, r, a):
        t = math.radians(a)
        return (self.cx + r * math.cos(t),
                self.cy - r * math.sin(t))

    def circle(self, r, color, w, fill=None):
        self.d.ellipse(
            [self.cx - r, self.cy - r,
             self.cx + r, self.cy + r],
            outline=color, width=w, fill=fill)

    def text(self, x, y, s, font, color):
        try:
            self.d.text((x, y), s, font=font,
                        fill=color, anchor="mm")
        except Exception:
            self.d.text((x, y), s, font=font,
                        fill=color)


def draw_planets(pen, chart, key, r_tick,
                 r_glyph, r_deg, color, fonts):
    big, small = fonts
    pts = [p for p in chart["points"]
           if p["name"] in BODIES]
    pts.sort(key=lambda p: pen.ang(p[key]) % 360)
    real = [pen.ang(p[key]) % 360 for p in pts]
    # room for a label like 27° on this ring
    gap = max(5.5, math.degrees(
        62 * SCALE / r_deg))
    shown = spread(real, gap)
    for p, a0, a in zip(pts, real, shown):
        tx, ty = pen.xy(r_tick, a0)
        dot = 6 * SCALE
        pen.d.ellipse([tx - dot, ty - dot,
                       tx + dot, ty + dot],
                      fill=color)
        lx, ly = pen.xy(r_glyph + 14 * SCALE, a)
        pen.d.line([(tx, ty), (lx, ly)],
                   fill=color, width=SCALE)
        gx, gy = pen.xy(r_glyph, a)
        pen.text(gx, gy, glyph(
            PLANET[p["name"]]["glyph"]), big, color)
        lab = f"{int(p[key] % 30)}°"
        if p.get("retro"):
            lab += "℞"
        dx, dy = pen.xy(r_deg, a)
        pen.text(dx, dy, lab, small, color)


def aspect_lines(pen, a_pts, b_pts, key,
                 r_core, same):
    pen.circle(r_core, DIM, SCALE)
    scale = 1.0 if same else 0.6
    found = find_aspects(a_pts, b_pts, scale,
                         same=same)
    la = {p["name"]: p for p in a_pts}
    lb = {p["name"]: p for p in b_pts}
    for f in found:
        if f["aspect"] == "Conjunction":
            continue
        soft = f["aspect"] in ("Trine",
                               "Sextile")
        col = GREEN if soft else RED
        p1 = pen.xy(r_core,
                    pen.ang(la[f["a"]][key]))
        p2 = pen.xy(r_core,
                    pen.ang(lb[f["b"]][key]))
        w = 3 * SCALE if f["orb"] < 2 \
            else 2 * SCALE if f["orb"] < 4 \
            else SCALE
        pen.d.line([p1, p2], fill=col, width=w)


def legend(d, S, y, fonts):
    big, small = fonts
    names = BODIES
    per = 6
    colw = S // per
    for i, nm in enumerate(names):
        x = (i % per) * colw + 30 * SCALE
        yy = y + (i // per) * 44 * SCALE
        g = glyph(PLANET[nm]["glyph"])
        d.text((x, yy), f"{g} {nm}", font=small,
               fill=SOFT)


def wheel_png(inner, zodiac, outer=None,
              title="", names=("", ""),
              size=1080):
    S = size * SCALE
    head = 130 * SCALE
    foot = 200 * SCALE
    H = S + head + foot
    img = Image.new("RGB", (S, H), BLACK)
    d = ImageDraw.Draw(img)
    cx, cy = S / 2, head + S / 2
    key = key_of(zodiac)
    pen = Pen(d, cx, cy, asc_of(inner, key))
    rain(d, S, H, get_font(26 * SCALE)[0])
    sign_f = get_font(34 * SCALE)[0]
    big = get_font(32 * SCALE)[0]
    small = get_font(17 * SCALE)[0]
    tiny = get_font(15 * SCALE)[0]
    r_out = S * 0.47
    r_sign = r_out - 64 * SCALE
    w = 2 * SCALE
    pen.circle(r_out + 6 * SCALE, BLACK, 1,
               fill=BLACK)
    pen.circle(r_out, GREEN, w)
    pen.circle(r_sign, GREEN, w)
    for k in range(12):
        a = pen.ang(k * 30)
        pen.d.line([pen.xy(r_sign, a),
                    pen.xy(r_out, a)],
                   fill=GREEN, width=w)
        for t in range(1, 6):
            ta = pen.ang(k * 30 + t * 5)
            pen.d.line([pen.xy(r_sign, ta),
                        pen.xy(r_sign + 10 * SCALE,
                               ta)],
                       fill=DIM, width=SCALE)
        gx, gy = pen.xy((r_out + r_sign) / 2,
                        pen.ang(k * 30 + 15))
        pen.text(gx, gy, glyph(
            SIGN[SIGNS[k]]["glyph"]), sign_f, GREEN)
    if outer:
        r_ring = r_sign - 125 * SCALE
        r_core = S * 0.2
        pen.circle(r_ring, GREEN, SCALE)
    else:
        r_ring = r_sign
        r_core = S * 0.24
    pen.circle(r_core, GREEN, w)
    if inner["cusps"]:
        off = 0.0 if key == "trop" \
            else inner["ayanamsa"]
        cs = [norm(c - off) for c in inner["cusps"]]
        for k, c in enumerate(cs):
            a = pen.ang(c)
            axis = k in (0, 3, 6, 9)
            pen.d.line(
                [pen.xy(r_core, a),
                 pen.xy(r_ring, a)],
                fill=GREEN if axis else DIM,
                width=3 * SCALE if axis
                else SCALE)
            nxt = cs[(k + 1) % 12]
            mid = c + diff(c, nxt) / 2
            hx, hy = pen.xy(r_core + 16 * SCALE,
                            pen.ang(mid))
            pen.text(hx, hy, str(k + 1), tiny,
                     DIM)
        for k, lab in ((0, "AC"), (3, "IC"),
                       (6, "DC"), (9, "MC")):
            lx, ly = pen.xy(r_core - 26 * SCALE,
                            pen.ang(cs[k]))
            pen.text(lx, ly, lab, small, GREEN)
    a_pts = [p for p in inner["points"]
             if p["name"] in BODIES]
    if outer:
        b_pts = [p for p in outer["points"]
                 if p["name"] in BODIES]
        aspect_lines(pen, a_pts, b_pts, key,
                     r_core - 50 * SCALE, False)
        draw_planets(pen, outer, key, r_sign,
                     r_sign - 40 * SCALE,
                     r_sign - 88 * SCALE, GOLD,
                     (big, small))
        draw_planets(pen, inner, key, r_ring,
                     r_ring - 38 * SCALE,
                     r_ring - 78 * SCALE, GREEN,
                     (big, small))
    else:
        aspect_lines(pen, a_pts, a_pts, key,
                     r_core - 50 * SCALE, True)
        draw_planets(pen, inner, key, r_sign,
                     r_sign - 48 * SCALE,
                     r_sign - 100 * SCALE, GREEN,
                     (big, small))
    d.text((30 * SCALE, 22 * SCALE), title,
           font=get_font(38 * SCALE)[0],
           fill=GREEN)
    lf = get_font(22 * SCALE)[0]
    if outer:
        d.text((30 * SCALE, 80 * SCALE),
               f"● inner: {names[0]}", font=lf,
               fill=GREEN)
        d.text((S / 2, 80 * SCALE),
               f"● outer: {names[1]}", font=lf,
               fill=GOLD)
    else:
        d.text((30 * SCALE, 80 * SCALE),
               zodiac, font=lf, fill=SOFT)
    fy = S + head + 10 * SCALE
    legend(d, S, fy, (big, small))
    ly = fy + 100 * SCALE
    d.text((30 * SCALE, ly), "━ easy (trine, "
           "sextile)", font=small, fill=GREEN)
    d.text((S * 0.4, ly), "━ tension (square, "
           "opposition)", font=small, fill=RED)
    stamp = f"{APP_NAME} · {date.today():%b %d, %Y}"
    d.text((30 * SCALE, ly + 44 * SCALE), stamp,
           font=small, fill=SOFT)
    img = glow(img)
    img = img.resize((size, H // SCALE),
                     Image.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()
