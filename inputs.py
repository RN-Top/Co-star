"""Birth data form, used for you and for a
second person in Compatibility."""
from datetime import date, time, datetime
from zoneinfo import ZoneInfo, available_timezones
from place import find_places


def birth_form(st, key, title):
    st.subheader(title)
    nm = st.text_input("Full birth name "
                       "(for numerology)",
                       key=key + "_name")
    bday = st.date_input(
        "Birth date", value=date(1990, 1, 1),
        min_value=date(1900, 1, 1),
        max_value=date(2099, 12, 31),
        key=key + "_date")
    known = st.checkbox("I know my birth time",
                        value=True,
                        key=key + "_known")
    btime = time(12, 0)
    if known:
        btime = st.time_input(
            "Birth time (local clock)",
            value=time(12, 0), step=60,
            key=key + "_time")
    place = choose_place(st, key)
    return {
        "name": nm.strip(), "date": bday,
        "time": btime, "known": known,
        "place": place,
    }


def choose_place(st, key):
    text = st.text_input(
        "Birth city (e.g. Naples, Florida)",
        key=key + "_city")
    if not text.strip():
        return None
    found = cached_find(st, text)
    if found is None:
        st.warning("Place search is offline. "
                   "Enter it by hand below.")
        return manual_place(st, key)
    if not found:
        st.warning("No match. Try just the "
                   "city name, or enter by hand.")
        return manual_place(st, key)
    labels = [f["label"] for f in found]
    labels.append("Enter by hand")
    pick = st.selectbox("Pick the match", labels,
                        key=key + "_pick")
    if pick == "Enter by hand":
        return manual_place(st, key)
    return found[labels.index(pick)]


def cached_find(st, text):
    @st.cache_data(ttl=86400)
    def run(t):
        return find_places(t)
    return run(text)


def manual_place(st, key):
    lat = st.number_input(
        "Latitude (north +)", -90.0, 90.0,
        0.0, format="%.4f", key=key + "_lat")
    lon = st.number_input(
        "Longitude (east +, west -)", -180.0,
        180.0, 0.0, format="%.4f",
        key=key + "_lon")
    zones = sorted(available_timezones())
    start = zones.index("America/New_York") \
        if "America/New_York" in zones else 0
    tz = st.selectbox("Time zone", zones,
                      index=start,
                      key=key + "_tz")
    return {"label": "Custom place", "lat": lat,
            "lon": lon, "tz": tz}


def to_utc(data):
    """Local birth time -> UTC, with the
    historical daylight-saving rules."""
    tz = ZoneInfo(data["place"]["tz"])
    local = datetime.combine(
        data["date"], data["time"]).replace(
        tzinfo=tz)
    return local.astimezone(ZoneInfo("UTC"))