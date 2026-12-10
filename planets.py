"""Planet positions, Paul Schlyter's method.

About 1-2 arc minutes for planets and a few
arc minutes for the Moon: right for signs and
degrees. Longitudes are tropical (of date).
"""
import math
from mathx import norm, sind, cosd, atan2d

# name: (N, i, w, a, e, M), each (base, rate/day)
ELEM = {
    "Mercury": (
        (48.3313, 3.24587e-5), (7.0047, 5.00e-8),
        (29.1241, 1.01444e-5), (0.387098, 0),
        (0.205635, 5.59e-10),
        (168.6562, 4.0923344368)),
    "Venus": (
        (76.6799, 2.46590e-5), (3.3946, 2.75e-8),
        (54.8910, 1.38374e-5), (0.723330, 0),
        (0.006773, -1.302e-9),
        (48.0052, 1.6021302244)),
    "Mars": (
        (49.5574, 2.11081e-5), (1.8497, -1.78e-8),
        (286.5016, 2.92961e-5), (1.523688, 0),
        (0.093405, 2.516e-9),
        (18.6021, 0.5240207766)),
    "Jupiter": (
        (100.4542, 2.76854e-5), (1.3030, -1.557e-7),
        (273.8777, 1.64505e-5), (5.20256, 0),
        (0.048498, 4.469e-9),
        (19.8950, 0.0830853001)),
    "Saturn": (
        (113.6634, 2.38980e-5), (2.4886, -1.081e-7),
        (339.3939, 2.97661e-5), (9.55475, 0),
        (0.055546, -9.499e-9),
        (316.9670, 0.0334442282)),
    "Uranus": (
        (74.0005, 1.3978e-5), (0.7733, 1.9e-8),
        (96.6612, 3.0565e-5), (19.18171, -1.55e-8),
        (0.047318, 7.45e-9),
        (142.5905, 0.011725806)),
    "Neptune": (
        (131.7806, 3.0173e-5), (1.7700, -2.55e-7),
        (272.8461, -6.027e-6), (30.05826, 3.313e-8),
        (0.008606, 2.15e-9),
        (260.2471, 0.005995147)),
    "Moon": (
        (125.1228, -0.0529538083), (5.1454, 0),
        (318.0634, 0.1643573223), (60.2666, 0),
        (0.054900, 0),
        (115.3654, 13.0649929509)),
}


def elements(name, d):
    out = []
    for base, rate in ELEM[name]:
        out.append(base + rate * d)
    return out


def kepler(m_deg, e):
    """Solve Kepler's equation, radians out."""
    m = math.radians(m_deg)
    ecc = m + e * math.sin(m) * (1 + e * math.cos(m))
    for _ in range(30):
        top = ecc - e * math.sin(ecc) - m
        step = top / (1 - e * math.cos(ecc))
        ecc -= step
        if abs(step) < 1e-12:
            break
    return ecc


def orbit_xyz(n, i, w, a, e, m):
    ecc = kepler(m, e)
    xv = a * (math.cos(ecc) - e)
    yv = a * math.sqrt(1 - e * e) * math.sin(ecc)
    v = math.degrees(math.atan2(yv, xv))
    r = math.hypot(xv, yv)
    vw = v + w
    x = r * (cosd(n) * cosd(vw)
             - sind(n) * sind(vw) * cosd(i))
    y = r * (sind(n) * cosd(vw)
             + cosd(n) * sind(vw) * cosd(i))
    z = r * sind(vw) * sind(i)
    return x, y, z


def to_lonlat(x, y, z):
    lon = norm(atan2d(y, x))
    lat = atan2d(z, math.hypot(x, y))
    r = math.sqrt(x * x + y * y + z * z)
    return lon, lat, r


def from_lonlat(lon, lat, r):
    x = r * cosd(lon) * cosd(lat)
    y = r * sind(lon) * cosd(lat)
    z = r * sind(lat)
    return x, y, z