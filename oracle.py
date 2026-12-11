"""Built-in readings, Serious or Humor."""
import hashlib
from chart import sign_of, deg_text
from texts_signs import SIGN
from texts_planets import PLANET
from texts_houses import HOUSE, ordinal
from texts_aspects import ASPECT
from texts_numbers import NUMBER, YEAR
from dignity import dignity, MEANING
from dignity import sect, SECT_TEXT
import texts_humor as H
from delin import delin, decan_line
from delin import degree_note

MAIN = ["Sun", "Moon", "Mercury", "Venus",
        "Mars", "Jupiter", "Saturn", "Uranus",
        "Neptune", "Pluto", "North Node"]


def lon_of(p, zodiac):
    return p["trop"] if zodiac == "Tropical" \
        else p["sid"]


def placement(p, zodiac):
    """The reading for one placement: its own
    planet-in-sign text, house and decan."""
    lon = lon_of(p, zodiac)
    sign = sign_of(lon)
    parts = []
    own = delin(p["name"], sign)
    if own:
        parts.append(f"{p['name']} in {sign}: "
                     f"{own}")
    line = (f"You express "
            f"{PLANET[p['name']]['drive']} "
            f"{SIGN[sign]['style']}")
    if p["house"]:
        area = HOUSE[p["house"]][0]
        line += f", in matters of {area}"
    if p["retro"]:
        line += ", turned inward (retrograde)"
    parts.append(line + ".")
    parts.append(decan_line(lon))
    note = degree_note(lon)
    if note:
        parts.append(note)
    return " ".join(parts)


def dignity_line(p, zodiac, mode="Serious"):
    d = dignity(p["name"], lon_of(p, zodiac))
    if not d:
        return ""
    if mode == "Humor":
        return (f"{p['name']} is "
                f"{H.DIGNITY_JOKE[d]}.")
    return f"{d}: {p['name']} is {MEANING[d]}"


def title(p, zodiac):
    lon = lon_of(p, zodiac)
    t = f"{PLANET[p['name']]['glyph']} " \
        f"{p['name']} {deg_text(lon)}"
    if p["house"] and p["name"] not in (
            "Ascendant", "Midheaven"):
        t += f" · {ordinal(p['house'])} house"
    if p["retro"]:
        t += " · R"
    return t


def short(nm):
    """'your mind and voice' -> 'mind and voice'"""
    return PLANET[nm]["drive"].replace("your ", "")


def aspect_line(f, who_a="", who_b=""):
    """Venus (love and values) flows with
    Mars (drive and courage)."""
    verb = ASPECT[f["aspect"]]["verb"]
    return (f"{who_a}{f['a']} ({short(f['a'])}) "
            f"{verb} {who_b}{f['b']} "
            f"({short(f['b'])}).")


def aspect_read(asp, mode="Serious"):
    if mode == "Humor":
        return H.ASPECT_JOKE[asp]
    return ASPECT[asp]["read"]


def number_read(n, mode="Serious"):
    if mode == "Humor":
        return H.NUMBER_JOKE[n]
    return NUMBER[n][1]


def seed(*parts):
    raw = "|".join(str(p) for p in parts)
    h = hashlib.sha256(raw.encode()).hexdigest()
    return int(h, 16)


def builtin_answer(question, chart, nums,
                   transits, zodiac, today,
                   mode="Serious"):
    """A reading without AI. Same question,
    same day, same answer."""
    s = seed(question.strip().lower(),
             round(chart["jd"], 4), today)
    pts = [p for p in chart["points"]
           if p["name"] in MAIN]
    p = pts[s % len(pts)]
    sign = sign_of(lon_of(p, zodiac))
    out = [f"**{title(p, zodiac)}**",
           placement(p, zodiac)]
    if mode == "Humor":
        out.append(f"Your {p['name']}, "
                   f"{H.PLANET_JOKE[p['name']]}, "
                   f"is on the case. "
                   f"{H.SIGN_JOKE[sign]}")
    else:
        out.append(SIGN[sign]["read"])
    dl = dignity_line(p, zodiac, mode)
    if dl:
        out.append(dl)
    if transits:
        t = transits[0]
        out.append(
            f"**Today:** {t['a']} "
            f"{ASPECT[t['aspect']]['glyph']} "
            f"your {t['b']}. "
            f"{aspect_read(t['aspect'], mode)}")
    day = nums.get("Personal Day")
    if day:
        out.append(f"**Day number {day}:** "
                   f"{number_read(day, mode)}")
    yr = nums.get("Personal Year")
    if yr and mode != "Humor":
        out.append(f"You are in {YEAR[yr]}")
    if mode == "Humor":
        out.append("*" + H.CLOSERS[
            (s // 7) % len(H.CLOSERS)] + "*")
    return "\n\n".join(out)


def chart_summary(chart, nums, transits,
                  zodiac, name=""):
    """Plain text of the chart for the AI."""
    lines = []
    if name:
        lines.append(f"Name: {name}")
    lines.append(f"Zodiac used: {zodiac}")
    sc = sect(chart)
    if sc:
        lines.append(f"Sect: {sc} chart")
    else:
        lines.append("Birth time unknown: no "
                     "houses, rising sign or sect.")
    for p in chart["points"]:
        line = "- " + title(p, zodiac)
        d = dignity(p["name"], lon_of(p, zodiac))
        if d:
            line += f" ({d})"
        lines.append(line)
    for k, v in nums.items():
        lines.append(f"{k} number: {v}")
    if transits:
        lines.append("Transits today:")
        for t in transits[:6]:
            lines.append(
                f"- {t['a']} {t['aspect']} natal "
                f"{t['b']} (orb {t['orb']:.1f}°)")
    return "\n".join(lines)


def sect_line(chart):
    sc = sect(chart)
    return SECT_TEXT[sc] if sc else ""
