"""Picks the most accurate engine available.

1. Swiss Ephemeris (pyswisseph): the standard
   used by professional astrology software.
   Sub-arcsecond planets, exact houses.
2. Built-in math: within ~2 arc minutes.
"""
from positions import all_bodies
from houses import house_cusps
from astro_time import obliquity, local_sidereal
from astro_time import ayanamsa, day_number

try:
    import swisseph as swe
    HAVE_SWE = True
except Exception:
    swe = None
    HAVE_SWE = False

SWE_IDS = {}
if HAVE_SWE:
    SWE_IDS = {
        "Sun": swe.SUN, "Moon": swe.MOON,
        "Mercury": swe.MERCURY,
        "Venus": swe.VENUS, "Mars": swe.MARS,
        "Jupiter": swe.JUPITER,
        "Saturn": swe.SATURN,
        "Uranus": swe.URANUS,
        "Neptune": swe.NEPTUNE,
        "Pluto": swe.PLUTO,
        "North Node": swe.MEAN_NODE,
    }


def name():
    if HAVE_SWE:
        return "Swiss Ephemeris"
    return "Built-in (about 2 arc minutes)"


def swe_bodies(jd):
    flags = swe.FLG_MOSEPH | swe.FLG_SPEED
    out = {}
    for nm, pid in SWE_IDS.items():
        res = swe.calc_ut(jd, pid, flags)
        xx = res[0]
        out[nm] = (xx[0] % 360.0, xx[3])
    return out


def swe_houses(jd, lat, lon):
    sysname = "Placidus"
    code = b"P"
    if abs(lat) > 66.0:
        sysname, code = "Equal", b"E"
    cusps, ascmc = swe.houses(jd, lat, lon, code)
    cusps = list(cusps)
    if len(cusps) == 13:
        cusps = cusps[1:]
    return cusps, ascmc[0], ascmc[1], sysname


def swe_ayanamsa(jd):
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    return swe.get_ayanamsa_ut(jd)


def bodies(jd):
    if HAVE_SWE:
        try:
            return swe_bodies(jd)
        except Exception:
            pass
    return all_bodies(day_number(jd))


def houses(jd, lat, lon):
    if HAVE_SWE:
        try:
            return swe_houses(jd, lat, lon)
        except Exception:
            pass
    d = day_number(jd)
    ramc = local_sidereal(jd, lon)
    return house_cusps(ramc, obliquity(d), lat)


def ayan(jd):
    if HAVE_SWE:
        try:
            return swe_ayanamsa(jd)
        except Exception:
            pass
    return ayanamsa(jd)