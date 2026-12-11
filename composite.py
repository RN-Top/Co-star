"""Composite chart: the relationship's own
chart, from the midpoints of two charts.

Each composite planet sits at the near
midpoint of the two people's planets.
Houses use the midpoints of the two sets of
house cusps (needs both birth times).
"""
from mathx import norm, diff
from houses import house_of


def midpoint(a, b):
    return norm(a + diff(a, b) / 2.0)


def build_composite(ca, cb):
    both = ca["time_known"] and cb["time_known"]
    ay = (ca["ayanamsa"] + cb["ayanamsa"]) / 2
    comp = {
        "jd": (ca["jd"] + cb["jd"]) / 2,
        "ayanamsa": ay,
        "time_known": both,
        "points": [], "cusps": None,
        "system": None,
        "engine": ca["engine"],
    }
    if both:
        cusps = [midpoint(x, y) for x, y in
                 zip(ca["cusps"], cb["cusps"])]
        comp["cusps"] = cusps
        comp["system"] = "Composite midpoints"
    b_pts = {p["name"]: p for p in cb["points"]}
    for pa in ca["points"]:
        pb = b_pts.get(pa["name"])
        if not pb:
            continue
        lon = midpoint(pa["trop"], pb["trop"])
        house = None
        if comp["cusps"] and pa["name"] not in (
                "Ascendant", "Midheaven"):
            house = house_of(lon, comp["cusps"])
        comp["points"].append({
            "name": pa["name"], "trop": lon,
            "sid": norm(lon - ay), "speed": 0.0,
            "retro": False, "house": house,
        })
    return comp
