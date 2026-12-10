"""Bridge: where your numbers meet your chart.

Uses Cheiro's number-planet links (modern,
1920s) and degree numbers. 26°41' is the 27th
degree, so its number is 2+7 = 9.
"""
from numerology import reduce, NUMBER_PLANET
from chart import point
from texts_numbers import NUMBER
from oracle import title, placement


def degree_number(lon):
    nth = int(lon % 30) + 1
    return nth, reduce(nth)


def bridge(chart, nums, zodiac):
    rows = []
    for kind in ("Life Path", "Birthday",
                 "Expression"):
        n = nums.get(kind)
        if not n:
            continue
        pl = NUMBER_PLANET[reduce(n, False)]
        p = point(chart, pl)
        if not p:
            continue
        head = (f"{kind} {n} → {pl}: "
                f"{title(p, zodiac)}")
        rows.append((head, placement(p, zodiac)))
    for nm in ("Sun", "Moon", "Ascendant"):
        p = point(chart, nm)
        if not p:
            continue
        lon = p["trop"] if zodiac == "Tropical" \
            else p["sid"]
        nth, n = degree_number(lon)
        head = (f"{nm} in the {nth}th degree "
                f"→ number {n}")
        if nth in (1, 21, 31):
            head = head.replace("th deg", "st deg")
        elif nth in (2, 22):
            head = head.replace("th deg", "nd deg")
        elif nth in (3, 23):
            head = head.replace("th deg", "rd deg")
        rows.append((head, f"{NUMBER[n][0]}: "
                     f"{NUMBER[n][1]}"))
    return rows