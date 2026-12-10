"""Geocentric longitudes for every body."""
import math
from mathx import norm, sind, cosd
from planets import elements, kepler
from planets import orbit_xyz, to_lonlat
from planets import from_lonlat

BODIES = [
    "Sun", "Moon", "Mercury", "Venus", "Mars",
    "Jupiter", "Saturn", "Uranus", "Neptune",
    "Pluto", "North Node",
]


def sun(d):
    w = 282.9404 + 4.70935e-5 * d
    e = 0.016709 - 1.151e-9 * d
    m = norm(356.0470 + 0.9856002585 * d)
    ecc = kepler(m, e)
    xv = math.cos(ecc) - e
    yv = math.sqrt(1 - e * e) * math.sin(ecc)
    v = math.degrees(math.atan2(yv, xv))
    r = math.hypot(xv, yv)
    return norm(v + w), r, m


def moon(d):
    n, i, w, a, e, m = elements("Moon", d)
    x, y, z = orbit_xyz(n, i, w, a, e, m)
    lon, lat, r = to_lonlat(x, y, z)
    ls_, _, ms = sun(d)
    sw = 282.9404 + 4.70935e-5 * d
    sl = ms + sw
    ml = m + w + n
    dd = ml - sl
    f = ml - n
    lon += (-1.274 * sind(m - 2 * dd)
            + 0.658 * sind(2 * dd)
            - 0.186 * sind(ms)
            - 0.059 * sind(2 * m - 2 * dd)
            - 0.057 * sind(m - 2 * dd + ms)
            + 0.053 * sind(m + 2 * dd)
            + 0.046 * sind(2 * dd - ms)
            + 0.041 * sind(m - ms)
            - 0.035 * sind(dd)
            - 0.031 * sind(m + ms)
            - 0.015 * sind(2 * f - 2 * dd)
            + 0.011 * sind(m - 4 * dd))
    return norm(lon)


def helio(name, d):
    n, i, w, a, e, m = elements(name, d)
    x, y, z = orbit_xyz(n, i, w, a, e, m)
    lon, lat, r = to_lonlat(x, y, z)
    mj = elements("Jupiter", d)[5]
    ms = elements("Saturn", d)[5]
    mu = elements("Uranus", d)[5]
    if name == "Jupiter":
        lon += (-0.332 * sind(2 * mj - 5 * ms - 67.6)
                - 0.056 * sind(2 * mj - 2 * ms + 21)
                + 0.042 * sind(3 * mj - 5 * ms + 21)
                - 0.036 * sind(mj - 2 * ms)
                + 0.022 * cosd(mj - ms)
                + 0.023 * sind(2 * mj - 3 * ms + 52)
                - 0.016 * sind(mj - 5 * ms - 69))
    elif name == "Saturn":
        lon += (0.812 * sind(2 * mj - 5 * ms - 67.6)
                - 0.229 * cosd(2 * mj - 4 * ms - 2)
                + 0.119 * sind(mj - 2 * ms - 3)
                + 0.046 * sind(2 * mj - 6 * ms - 69)
                + 0.014 * sind(mj - 3 * ms + 32))
        lat += (-0.020 * cosd(2 * mj - 4 * ms - 2)
                + 0.018 * sind(2 * mj - 6 * ms - 49))
    elif name == "Uranus":
        lon += (0.040 * sind(ms - 2 * mu + 6)
                + 0.035 * sind(ms - 3 * mu + 33)
                - 0.015 * sind(mj - mu + 20))
    return lon, lat, r


def pluto_helio(d):
    s = 50.03 + 0.033459652 * d
    p = 238.95 + 0.003968789 * d
    lon = (238.9508 + 0.00400703 * d
           - 19.799 * sind(p) + 19.848 * cosd(p)
           + 0.897 * sind(2 * p) - 4.956 * cosd(2 * p)
           + 0.610 * sind(3 * p) + 1.211 * cosd(3 * p)
           - 0.341 * sind(4 * p) - 0.190 * cosd(4 * p)
           + 0.128 * sind(5 * p) - 0.034 * cosd(5 * p)
           - 0.038 * sind(6 * p) + 0.031 * cosd(6 * p)
           + 0.020 * sind(s - p) - 0.010 * cosd(s - p))
    lat = (-3.9082 - 5.453 * sind(p) - 14.975 * cosd(p)
           + 3.527 * sind(2 * p) + 1.673 * cosd(2 * p)
           - 1.051 * sind(3 * p) + 0.328 * cosd(3 * p)
           + 0.179 * sind(4 * p) - 0.292 * cosd(4 * p)
           + 0.019 * sind(5 * p) + 0.100 * cosd(5 * p)
           - 0.031 * sind(6 * p) - 0.026 * cosd(6 * p)
           + 0.011 * cosd(s - p))
    r = (40.72 + 6.68 * sind(p) + 6.90 * cosd(p)
         - 1.18 * sind(2 * p) - 0.03 * cosd(2 * p)
         + 0.15 * sind(3 * p) - 0.14 * cosd(3 * p))
    # J2000 frame -> equinox of date
    lon += 3.82394e-5 * (d - 1.5)
    return lon, lat, r


def geo_lon(name, d):
    """Tropical geocentric longitude."""
    if name == "Sun":
        return sun(d)[0]
    if name == "Moon":
        return moon(d)
    if name == "North Node":
        return norm(125.1228 - 0.0529538083 * d)
    if name == "Pluto":
        hl = pluto_helio(d)
    else:
        hl = helio(name, d)
    x, y, z = from_lonlat(*hl)
    slon, sr, _ = sun(d)
    x += sr * cosd(slon)
    y += sr * sind(slon)
    return to_lonlat(x, y, z)[0]


def all_bodies(d):
    """name -> (longitude, daily speed)."""
    out = {}
    for name in BODIES:
        now = geo_lon(name, d)
        a = geo_lon(name, d - 0.5)
        b = geo_lon(name, d + 0.5)
        speed = (b - a + 540.0) % 360.0 - 180.0
        out[name] = (now, speed)
    return out