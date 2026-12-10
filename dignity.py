"""Traditional essential dignities and sect.

Domicile, exaltation, detriment and fall for
the seven classical planets (Ptolemy's
scheme). Sect: day chart if the Sun is above
the horizon (houses 7-12).
"""
from chart import SIGNS, sign_of, point

HOME = {
    "Sun": ["Leo"],
    "Moon": ["Cancer"],
    "Mercury": ["Gemini", "Virgo"],
    "Venus": ["Taurus", "Libra"],
    "Mars": ["Aries", "Scorpio"],
    "Jupiter": ["Sagittarius", "Pisces"],
    "Saturn": ["Capricorn", "Aquarius"],
}

EXALT = {
    "Sun": "Aries", "Moon": "Taurus",
    "Mercury": "Virgo", "Venus": "Pisces",
    "Mars": "Capricorn", "Jupiter": "Cancer",
    "Saturn": "Libra",
}

MEANING = {
    "Domicile": "at home: strong, clear, "
                "acts on its own terms.",
    "Exaltation": "an honored guest: at its "
                  "best, sometimes proud.",
    "Detriment": "in the house opposite home: "
                 "works the hard way, but "
                 "learns range.",
    "Fall": "humbled: its gifts come through "
            "effort, not ease.",
    "Peregrine": "a wanderer: no strong "
                 "dignity, takes its cues from "
                 "the planets it touches.",
}


def opposite(sign):
    return SIGNS[(SIGNS.index(sign) + 6) % 12]


def dignity(name, lon):
    if name not in HOME:
        return None
    s = sign_of(lon)
    if s in HOME[name]:
        return "Domicile"
    if s == EXALT[name]:
        return "Exaltation"
    if s in [opposite(h) for h in HOME[name]]:
        return "Detriment"
    if s == opposite(EXALT[name]):
        return "Fall"
    return "Peregrine"


def sect(chart):
    """'Day', 'Night' or None (no birth time)."""
    sun = point(chart, "Sun")
    if not sun or not sun["house"]:
        return None
    return "Day" if sun["house"] >= 7 \
        else "Night"


SECT_TEXT = {
    "Day": "A day chart: the Sun leads. Jupiter "
           "helps most, Mars tests most.",
    "Night": "A night chart: the Moon leads. "
             "Venus helps most, Saturn tests "
             "most.",
}
