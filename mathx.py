"""Small degree-based math helpers."""
import math

RAD = math.pi / 180.0


def norm(x):
    """Wrap an angle into 0..360."""
    return x % 360.0


def sind(x):
    return math.sin(x * RAD)


def cosd(x):
    return math.cos(x * RAD)


def tand(x):
    return math.tan(x * RAD)


def asind(x):
    x = max(-1.0, min(1.0, x))
    return math.asin(x) / RAD


def atan2d(y, x):
    return math.atan2(y, x) / RAD


def diff(a, b):
    """Signed gap b - a, in -180..180."""
    g = (b - a) % 360.0
    if g > 180.0:
        g -= 360.0
    return g