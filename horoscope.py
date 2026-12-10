"""Sun-sign horoscopes from the real sky.

Whole-sign solar houses: your sign is the
1st house, the next sign the 2nd, and so on.
Each planet's house is counted from there.
"""
from chart import SIGNS, sign_of, deg_text, point
from texts_signs import SIGN
from texts_houses import HOUSE, ordinal
from texts_aspects import ASPECT
from oracle import aspect_line, aspect_read
import texts_humor as H
import world

VERB = {
    "Sun": "the spotlight is on",
    "Mercury": "thoughts and talks turn to",
    "Venus": "love and pleasure find you in",
    "Mars": "your energy goes into",
    "Jupiter": "growth and luck open in",
    "Saturn": "the long lesson is in",
    "Uranus": "surprises shake up",
    "Neptune": "dreams blur the lines around",
    "Pluto": "deep change works through",
}


def ruler_of(sign):
    """Traditional ruler (first listed)."""
    return SIGN[sign]["ruler"].split(" / ")[0]


def solar_house(lon, sign):
    i = SIGNS.index(sign)
    j = SIGNS.index(sign_of(lon))
    return (j - i) % 12 + 1


def lon_of(p, zodiac):
    return p["trop"] if zodiac == "Tropical" \
        else p["sid"]


def house_line(name, sky, sign, zodiac):
    p = point(sky, name)
    h = solar_house(lon_of(p, zodiac), sign)
    r = " (retrograde: review, don't rush)" \
        if p["retro"] else ""
    return (f"{name} in your {ordinal(h)} house: "
            f"{VERB[name]} {HOUSE[h][0]}{r}.")


def joke_line(name, sky, sign, zodiac):
    p = point(sky, name)
    h = solar_house(lon_of(p, zodiac), sign)
    return (f"{name}, {H.PLANET_JOKE[name]}, has "
            f"wandered into your {ordinal(h)} "
            f"house of {HOUSE[h][0]}.")


def daily(sky, sign, zodiac, mode):
    out = []
    ph, ptext, lit, _ = world.moon_phase(sky)
    moon = point(sky, "Moon")
    mh = solar_house(lon_of(moon, zodiac), sign)
    if mode == "Humor":
        out.append(f"{H.SIGN_JOKE[sign]}")
        out.append(
            f"{ph}: {H.PHASE_JOKE[ph]} The Moon is "
            f"in your {ordinal(mh)} house, so your "
            f"feelings are camping out in "
            f"{HOUSE[mh][0]}.")
    else:
        out.append(
            f"{ph} ({lit:.0f}% lit). {ptext}")
        out.append(
            f"The Moon is in your {ordinal(mh)} "
            f"house today: feelings and needs "
            f"gather around {HOUSE[mh][0]}.")
    asp = world.sky_aspects(sky)
    if asp:
        f = asp[0]
        ha = solar_house(lon_of(
            point(sky, f["a"]), zodiac), sign)
        hb = solar_house(lon_of(
            point(sky, f["b"]), zodiac), sign)
        a = ASPECT[f["aspect"]]
        out.append(
            f"Sky highlight, {f['a']} "
            f"{a['glyph']} {f['b']} (orb "
            f"{f['orb']:.1f}°): {aspect_line(f)} "
            f"For you it links {HOUSE[ha][0]} "
            f"({ordinal(ha)}) with "
            f"{HOUSE[hb][0]} ({ordinal(hb)}). "
            f"{aspect_read(f['aspect'], mode)}")
    ru = ruler_of(sign)
    rp = point(sky, ru)
    rh = solar_house(lon_of(rp, zodiac), sign)
    rx = ", retrograde," if rp["retro"] else ""
    out.append(
        f"Your ruler {ru} is in your "
        f"{ordinal(rh)} house{rx} at "
        f"{deg_text(lon_of(rp, zodiac))}: what "
        f"you need most today lives in "
        f"{HOUSE[rh][0]}.")
    if mode == "Humor":
        n = (SIGNS.index(sign) + mh) % \
            len(H.CLOSERS)
        out.append(H.CLOSERS[n])
    return out


def weekly(sky, sign, zodiac, mode):
    names = ["Sun", "Mercury", "Venus", "Mars"]
    fn = joke_line if mode == "Humor" \
        else house_line
    return [fn(n, sky, sign, zodiac)
            for n in names]


def yearly(sky, sign, zodiac, mode):
    names = ["Jupiter", "Saturn", "Uranus",
             "Neptune", "Pluto"]
    fn = joke_line if mode == "Humor" \
        else house_line
    return [fn(n, sky, sign, zodiac)
            for n in names]


def summary(sky, sign, zodiac):
    """Plain text for the AI."""
    lines = [f"Sign: {sign} ({zodiac}), "
             f"whole-sign solar houses."]
    ph, _, lit, _ = world.moon_phase(sky)
    lines.append(f"Moon phase: {ph} "
                 f"({lit:.0f}% lit)")
    for p in sky["points"]:
        h = solar_house(lon_of(p, zodiac), sign)
        r = " retrograde" if p["retro"] else ""
        lines.append(
            f"- {p['name']} "
            f"{deg_text(lon_of(p, zodiac))}, "
            f"{ordinal(h)} house{r}")
    for f in world.sky_aspects(sky)[:6]:
        lines.append(f"- {f['a']} {f['aspect']} "
                     f"{f['b']} ({f['orb']:.1f}°)")
    lines.append(f"Ruler: {ruler_of(sign)}")
    return "\n".join(lines)
