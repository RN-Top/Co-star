"""Pythagorean numerology.

Letters: A=1 ... I=9, J=1 ... R=9, S=1 ... Z=8.
Master numbers 11, 22 and 33 are kept.
Y counts as a consonant here.
"""
MASTERS = (11, 22, 33)
VOWELS = set("AEIOU")


def reduce(n, keep_master=True):
    while n > 9:
        if keep_master and n in MASTERS:
            break
        n = sum(int(c) for c in str(n))
    return n


def letter_value(ch):
    return (ord(ch) - ord("A")) % 9 + 1


def letters(name):
    return [c for c in name.upper() if "A" <= c <= "Z"]


def name_number(name, part="all"):
    total = 0
    for c in letters(name):
        if part == "vowels" and c not in VOWELS:
            continue
        if part == "consonants" and c in VOWELS:
            continue
        total += letter_value(c)
    if total == 0:
        return None
    return reduce(total)


def life_path(y, m, d):
    total = reduce(m) + reduce(d) + reduce(y)
    return reduce(total)


def personal_year(m, d, year_now):
    total = reduce(m) + reduce(d) + reduce(year_now)
    return reduce(total, keep_master=False)


def personal_day(m, d, today):
    py = personal_year(m, d, today.year)
    total = py + reduce(today.month) + today.day
    return reduce(total, keep_master=False)


# Cheiro's planet numbers (1920s, modern)
NUMBER_PLANET = {
    1: "Sun", 2: "Moon", 3: "Jupiter",
    4: "Uranus", 5: "Mercury", 6: "Venus",
    7: "Neptune", 8: "Saturn", 9: "Mars",
}


def planet_for(n):
    return NUMBER_PLANET.get(reduce(n, False))


def all_numbers(name, y, m, d, today):
    out = {
        "Life Path": life_path(y, m, d),
        "Birthday": reduce(d),
        "Personal Year": personal_year(
            m, d, today.year),
        "Personal Day": personal_day(m, d, today),
    }
    if name and letters(name):
        out["Expression"] = name_number(name)
        out["Soul Urge"] = name_number(
            name, "vowels")
        out["Personality"] = name_number(
            name, "consonants")
    return {k: v for k, v in out.items()
            if v is not None}