"""Julian day, sidereal time, obliquity."""
import math
from mathx import norm


def julian_day(dt):
    """Julian day for a UTC datetime."""
    y = dt.year
    m = dt.month
    h = dt.hour + dt.minute / 60.0
    h += dt.second / 3600.0
    if m <= 2:
        y -= 1
        m += 12
    a = y // 100
    b = 2 - a + a // 4
    jd = math.floor(365.25 * (y + 4716))
    jd += math.floor(30.6001 * (m + 1))
    jd += dt.day + b - 1524.5
    return jd + h / 24.0


def day_number(jd):
    """Days since 1999 Dec 31, 0h UT."""
    return jd - 2451543.5


def obliquity(d):
    """Tilt of Earth's axis, degrees."""
    return 23.4393 - 3.563e-7 * d


def local_sidereal(jd, east_lon):
    """Local sidereal time in degrees."""
    t = jd - 2451545.0
    gmst = 280.46061837
    gmst += 360.98564736629 * t
    return norm(gmst + east_lon)


def ayanamsa(jd):
    """Lahiri ayanamsa, degrees (approx)."""
    years = (jd - 2451545.0) / 365.25
    return 23.857 + years * 50.2788 / 3600.0