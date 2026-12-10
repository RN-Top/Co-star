"""Builds a full chart from a UTC birth time."""
import engine
from astro_time import julian_day
from houses import house_of
from mathx import norm, diff

SIGNS = [
    "Aries", "Taurus", "Gemini", "Cancer",
    "Leo", "Virgo", "Libra", "Scorpio",
    "Sagittarius", "Capricorn", "Aquarius",
    "Pisces",
]

ASPECTS = [
    ("Conjunction", 0, 8),
    ("Sextile", 60, 5),
    ("Square", 90, 7),
    ("Trine", 120, 7),
    ("Opposition", 180, 8),
]


def sign_of(lon):
    return SIGNS[int(norm(lon) // 30)]


def deg_text(lon):
    """Like 26°41' Scorpio (rounded down,
    so a planet never jumps a sign)."""
    x = norm(lon)
    total = int(x * 60)
    sign = SIGNS[total // 1800]
    within = total % 1800
    return f"{within // 60}°{within % 60:02d}' {sign}"


def build(dt_utc, lat, lon, time_known=True):
    jd = julian_day(dt_utc)
    ay = engine.ayan(jd)
    chart = {
        "jd": jd, "ayanamsa": ay,
        "time_known": time_known,
        "points": [], "cusps": None,
        "system": None,
        "engine": engine.name(),
    }
    asc = mc = None
    if time_known:
        cusps, asc, mc, sysname = engine.houses(
            jd, lat, lon)
        chart["cusps"] = cusps
        chart["system"] = sysname
    for nm, (lon_t, speed) in \
            engine.bodies(jd).items():
        chart["points"].append(
            make_point(nm, lon_t, speed, ay, chart))
    if time_known:
        for nm, lon_t in (("Ascendant", asc),
                          ("Midheaven", mc)):
            chart["points"].append(
                make_point(nm, lon_t, 0.0, ay, chart))
    return chart


def make_point(nm, lon_t, speed, ay, chart):
    lon_s = norm(lon_t - ay)
    house = None
    if chart["cusps"]:
        house = house_of(lon_t, chart["cusps"])
    retro = speed < 0 and nm != "North Node"
    return {
        "name": nm, "trop": norm(lon_t),
        "sid": lon_s, "speed": speed,
        "retro": retro, "house": house,
    }


def point(chart, nm):
    for p in chart["points"]:
        if p["name"] == nm:
            return p
    return None


def find_aspects(list_a, list_b, scale=1.0,
                 same=True):
    """Aspects between two lists of points."""
    found = []
    for i, a in enumerate(list_a):
        for j, b in enumerate(list_b):
            if same and j <= i:
                continue
            gap = abs(diff(a["trop"], b["trop"]))
            for asp, angle, orb in ASPECTS:
                off = abs(gap - angle)
                if off <= orb * scale:
                    found.append({
                        "a": a["name"],
                        "b": b["name"],
                        "aspect": asp, "orb": off,
                    })
    found.sort(key=lambda f: f["orb"])
    return found


def transits(natal, now_utc):
    """Today's planets aspecting natal ones,
    tight orbs only (2 degrees)."""
    sky = build(now_utc, 0.0, 0.0, False)
    moving = [p for p in sky["points"]
              if p["name"] != "North Node"]
    fixed = [p for p in natal["points"]
             if p["name"] != "North Node"]
    return find_aspects(moving, fixed,
                        scale=0.25, same=False)