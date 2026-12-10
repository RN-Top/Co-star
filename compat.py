"""Compatibility (synastry + numerology)."""
from chart import find_aspects, sign_of
from oracle import aspect_line
from texts_aspects import ASPECT
from texts_signs import SIGN

KEY = ["Sun", "Moon", "Mercury", "Venus",
       "Mars", "Jupiter", "Saturn",
       "Ascendant"]

SOFT = ("Trine", "Sextile")
HARD = ("Square", "Opposition")
WARM = ("Sun", "Moon", "Venus", "Jupiter")

# Traditional number families
FAMILY = [(1, 5, 7), (2, 4, 8), (3, 6, 9)]


def cross_aspects(chart_a, chart_b):
    a = [p for p in chart_a["points"]
         if p["name"] in KEY]
    b = [p for p in chart_b["points"]
         if p["name"] in KEY]
    return find_aspects(a, b, scale=0.75,
                        same=False)


def scores(found):
    """Harmony and spark, 0-100 each."""
    harm = spark = 0.0
    for f in found:
        w = 1.0 - f["orb"] / 8.0
        if f["aspect"] in SOFT:
            harm += 2 * w
        elif f["aspect"] in HARD:
            spark += 2 * w
        else:
            if f["a"] in WARM or f["b"] in WARM:
                harm += 1.5 * w
            spark += 1.0 * w
    return (min(100, int(harm * 6)),
            min(100, int(spark * 6)))


def cross_line(f, name_a, name_b):
    return aspect_line(f, f"{name_a}'s ",
                       f"{name_b}'s ")


def elements(chart, zodiac):
    out = []
    for p in chart["points"]:
        if p["name"] in ("Sun", "Moon",
                         "Ascendant"):
            lon = p["trop"] if zodiac == \
                "Tropical" else p["sid"]
            s = sign_of(lon)
            out.append((p["name"], s,
                        SIGN[s]["element"]))
    return out


def number_match(a, b):
    if a is None or b is None:
        return "Unknown"
    ra = a if a < 10 else sum(map(int, str(a)))
    rb = b if b < 10 else sum(map(int, str(b)))
    if ra == rb:
        return "Mirror: the same number"
    for fam in FAMILY:
        if ra in fam and rb in fam:
            return "Same family: natural ease"
    return "Different families: growth " \
           "through difference"