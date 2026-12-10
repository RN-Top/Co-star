"""World sky: the astrology of the day for
everyone, and the daily reading for you."""
from mathx import norm, cosd
from chart import build, find_aspects
from chart import sign_of, deg_text, point
from houses import house_of
from texts_signs import SIGN
from texts_houses import HOUSE, ordinal
import texts_humor as H

PHASES = [
    ("New Moon", "Seeds and intentions. "
     "Begin quietly."),
    ("Waxing Crescent", "First effort. Keep "
     "the promise you just made."),
    ("First Quarter", "A test of will. Act "
     "through the resistance."),
    ("Waxing Gibbous", "Refine and adjust. "
     "Almost there."),
    ("Full Moon", "Things come to light. "
     "Feelings peak; see clearly."),
    ("Waning Gibbous", "Share what you "
     "learned. Gratitude."),
    ("Last Quarter", "Release what no longer "
     "fits. Clear the table."),
    ("Waning Crescent", "Rest and surrender "
     "before the next cycle."),
]


def sky_now(now_utc):
    return build(now_utc, 0.0, 0.0, False)


def moon_phase(sky):
    sun = point(sky, "Sun")["trop"]
    moon = point(sky, "Moon")["trop"]
    elong = norm(moon - sun)
    idx = int(((elong + 22.5) % 360) // 45)
    lit = (1 - cosd(elong)) / 2 * 100
    name, text = PHASES[idx]
    return name, text, lit, elong


def moon_next_sign(sky):
    m = point(sky, "Moon")
    left = 30 - m["trop"] % 30
    hours = left / max(m["speed"], 0.1) * 24
    nxt = sign_of(m["trop"] + left + 0.01)
    return nxt, hours


def retrogrades(sky):
    return [p["name"] for p in sky["points"]
            if p["retro"]]


def sky_aspects(sky):
    pts = [p for p in sky["points"]
           if p["name"] not in ("Moon",
                                "North Node")]
    return find_aspects(pts, pts, scale=0.4)


def moon_house(natal, sky):
    """Natal house today's Moon is passing."""
    if not natal["cusps"]:
        return None
    m = point(sky, "Moon")["trop"]
    return house_of(m, natal["cusps"])


def world_summary(sky):
    """Plain text of the world sky, for AI."""
    ph, _, lit, _ = moon_phase(sky)
    lines = [f"Moon phase: {ph} "
             f"({lit:.0f}% lit)"]
    for p in sky["points"]:
        r = " retrograde" if p["retro"] else ""
        lines.append(f"- {p['name']} "
                     f"{deg_text(p['trop'])}{r}")
    for f in sky_aspects(sky)[:8]:
        lines.append(f"- {f['a']} {f['aspect']} "
                     f"{f['b']} "
                     f"({f['orb']:.1f}°)")
    return "\n".join(lines)


def phase_text(name, text, mode):
    if mode == "Humor":
        return H.PHASE_JOKE[name]
    return text


def daily_lines(natal, sky, transits, nums,
                mode="Serious"):
    """Built-in personal reading for today."""
    out = []
    ph, ptext, lit, _ = moon_phase(sky)
    ms = sign_of(point(sky, "Moon")["trop"])
    if mode == "Humor":
        out.append(f"**{ph}, Moon in {ms}.** "
                   f"{H.PHASE_JOKE[ph]} "
                   f"{H.SIGN_JOKE[ms]}")
    else:
        out.append(f"**{ph}, Moon in {ms}.** "
                   f"{ptext} The day moves "
                   f"{SIGN[ms]['style']}.")
    h = moon_house(natal, sky)
    if h:
        out.append(
            f"**Moon in your {ordinal(h)} "
            f"house:** today's feelings gather "
            f"around {HOUSE[h][0]}.")
    return out
