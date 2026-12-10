"""Birth place lookup (Open-Meteo, free, no key).

Returns latitude, longitude and time zone.
"""
import json
import urllib.parse
import urllib.request

URL = "https://geocoding-api.open-meteo.com/v1/search"


def find_places(text, count=10):
    """List of places, or None if offline."""
    name = text.split(",")[0].strip()
    if not name:
        return []
    q = urllib.parse.urlencode({
        "name": name, "count": count,
        "language": "en", "format": "json",
    })
    try:
        with urllib.request.urlopen(
                URL + "?" + q, timeout=10) as r:
            data = json.load(r)
    except Exception:
        return None
    out = []
    for p in data.get("results") or []:
        bits = [p.get("name"), p.get("admin1"),
                p.get("country")]
        label = ", ".join(b for b in bits if b)
        out.append({
            "label": label,
            "lat": p["latitude"],
            "lon": p["longitude"],
            "tz": p.get("timezone") or "UTC",
        })
    hint = text.split(",", 1)
    if len(hint) == 2 and hint[1].strip():
        h = hint[1].strip().lower()
        out.sort(key=lambda o: h not in
                 o["label"].lower())
    return out