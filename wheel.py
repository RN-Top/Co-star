"""Draws the chart wheel as SVG (Matrix green)."""
from mathx import cosd, sind, norm
from texts_signs import SIGN
from texts_planets import PLANET
from chart import SIGNS

G = "#00ff41"
DIM = "#0a5c1f"


def xy(cx, cy, r, ang):
    return cx + r * cosd(ang), cy - r * sind(ang)


def svg_wheel(chart, zodiac, size=360):
    cx = cy = size / 2
    r_out = size / 2 - 6
    r_sign = r_out - 34
    r_pl = r_sign - 26
    key = "trop" if zodiac == "Tropical" else "sid"
    asc = 0.0
    for p in chart["points"]:
        if p["name"] == "Ascendant":
            asc = p[key]
    if not chart["time_known"]:
        sun = [p for p in chart["points"]
               if p["name"] == "Sun"][0]
        asc = sun[key] - sun[key] % 30

    def ang(lon):
        return 180.0 + (lon - asc)

    s = [f'<svg xmlns="http://www.w3.org/2000/svg"'
         f' viewBox="0 0 {size} {size}"'
         f' width="100%" style="max-width:'
         f'{size}px;background:#000">']
    for r in (r_out, r_sign, 22):
        s.append(f'<circle cx="{cx}" cy="{cy}" '
                 f'r="{r}" fill="none" '
                 f'stroke="{G}" stroke-width="1"/>')
    for k in range(12):
        a = ang(k * 30)
        x1, y1 = xy(cx, cy, r_sign, a)
        x2, y2 = xy(cx, cy, r_out, a)
        s.append(f'<line x1="{x1:.1f}" '
                 f'y1="{y1:.1f}" x2="{x2:.1f}" '
                 f'y2="{y2:.1f}" stroke="{G}"/>')
        gx, gy = xy(cx, cy, (r_out + r_sign) / 2,
                    ang(k * 30 + 15))
        s.append(f'<text x="{gx:.1f}" '
                 f'y="{gy + 6:.1f}" fill="{G}" '
                 f'font-size="18" '
                 f'text-anchor="middle">'
                 f'{SIGN[SIGNS[k]]["glyph"]}</text>')
    if chart["cusps"]:
        off = 0.0 if key == "trop" \
            else chart["ayanamsa"]
        for k, c in enumerate(chart["cusps"]):
            a = ang(norm(c - off))
            x1, y1 = xy(cx, cy, 22, a)
            x2, y2 = xy(cx, cy, r_sign, a)
            wide = "2" if k in (0, 3, 6, 9) \
                else "0.6"
            s.append(f'<line x1="{x1:.1f}" '
                     f'y1="{y1:.1f}" '
                     f'x2="{x2:.1f}" '
                     f'y2="{y2:.1f}" stroke="{G}" '
                     f'stroke-width="{wide}" '
                     f'opacity="0.7"/>')
    pts = [p for p in chart["points"]
           if p["name"] not in ("Ascendant",
                                "Midheaven")]
    pts.sort(key=lambda p: p[key])
    shown = []
    for p in pts:
        a = ang(p[key])
        for prev in shown:
            if abs((a - prev + 180) % 360
                   - 180) < 7:
                a = prev + 7
        shown.append(a)
        tx, ty = xy(cx, cy, r_pl, a)
        dx, dy = xy(cx, cy, r_sign, ang(p[key]))
        s.append(f'<circle cx="{dx:.1f}" '
                 f'cy="{dy:.1f}" r="2" '
                 f'fill="{G}"/>')
        s.append(f'<text x="{tx:.1f}" '
                 f'y="{ty + 6:.1f}" fill="{G}" '
                 f'font-size="17" '
                 f'text-anchor="middle">'
                 f'{PLANET[p["name"]]["glyph"]}'
                 f'</text>')
    s.append("</svg>")
    return "".join(s)