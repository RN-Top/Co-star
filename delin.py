"""Planet-in-sign, decan and degree notes.

Decans: each sign splits into three 10° parts.
The 1st is pure, the 2nd and 3rd borrow from
the next signs of the same element
(the triplicity decan method).
"""
from chart import SIGNS
from texts_inner import INNER
from texts_outer import OUTER
from texts_signs import SIGN


def delin(name, sign):
    """Specific reading, or None."""
    if name in INNER:
        return INNER[name][sign]
    if name in OUTER:
        return OUTER[name][sign]
    return None


def decan(lon):
    """(number 1-3, sub-sign)."""
    x = lon % 360.0
    i = int(x // 30)
    n = int((x % 30) // 10)
    sub = SIGNS[(i + 4 * n) % 12]
    return n + 1, sub


def art(word):
    return "an" if word[0] in "AEIOU" else "a"


def decan_line(lon):
    n, sub = decan(lon)
    sign = SIGNS[int(lon % 360 // 30)]
    if n == 1:
        return (f"1st decan: pure {sign}, "
                f"{SIGN[sign]['style']}.")
    return (f"{n}{'nd' if n == 2 else 'rd'} decan:"
            f" {sign} with {art(sub)} {sub} accent, "
            f"{SIGN[sub]['style']}.")


def degree_note(lon):
    """Notes for special degrees."""
    d = int(lon % 30)
    if d == 29:
        return ("29° (the last degree): urgent, "
                "finishing energy; a lesson to "
                "complete.")
    if d == 0:
        return ("0° (the first degree): raw, "
                "fresh energy; this placement is "
                "brand new.")
    return None
