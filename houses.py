"""Ascendant, Midheaven and Placidus houses.

Placidus fails near the poles, so above 66
degrees latitude it falls back to Equal houses.
"""
from mathx import norm, sind, cosd, tand
from mathx import asind, atan2d


def ra_to_lon(ra, eps):
    return norm(atan2d(sind(ra), cosd(ra) * cosd(eps)))


def angles(ramc, eps, lat):
    mc = ra_to_lon(ramc, eps)
    y = cosd(ramc)
    x = -(sind(ramc) * cosd(eps)
          + tand(lat) * sind(eps))
    asc = norm(atan2d(y, x))
    return asc, mc


def placidus_cusp(ramc, eps, lat, frac, above):
    if above:
        ra = ramc + frac * 90.0
    else:
        ra = ramc + 180.0 - frac * 90.0
    for _ in range(60):
        lon = ra_to_lon(ra, eps)
        dec = asind(sind(eps) * sind(lon))
        ad = asind(tand(lat) * tand(dec))
        if above:
            new = ramc + frac * (90.0 + ad)
        else:
            new = ramc + 180.0 - frac * (90.0 - ad)
        if abs(new - ra) < 1e-7:
            ra = new
            break
        ra = new
    return ra_to_lon(ra, eps)


def house_cusps(ramc, eps, lat):
    """12 cusps (house 1 first) and system name."""
    asc, mc = angles(ramc, eps, lat)
    if abs(lat) > 66.0:
        cusps = [norm(asc + 30 * k) for k in range(12)]
        return cusps, asc, mc, "Equal"
    c11 = placidus_cusp(ramc, eps, lat, 1 / 3, True)
    c12 = placidus_cusp(ramc, eps, lat, 2 / 3, True)
    c2 = placidus_cusp(ramc, eps, lat, 2 / 3, False)
    c3 = placidus_cusp(ramc, eps, lat, 1 / 3, False)
    cusps = [
        asc, c2, c3, norm(mc + 180),
        norm(c11 + 180), norm(c12 + 180),
        norm(asc + 180), norm(c2 + 180),
        norm(c3 + 180), mc, c11, c12,
    ]
    return cusps, asc, mc, "Placidus"


def house_of(lon, cusps):
    """Which house (1-12) a longitude falls in."""
    for k in range(12):
        start = cusps[k]
        end = cusps[(k + 1) % 12]
        span = (end - start) % 360.0
        if (lon - start) % 360.0 < span:
            return k + 1
    return 1