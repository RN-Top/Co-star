"""Co-star: birthday astrology + numerology
oracle. Run: streamlit run app.py"""
from datetime import datetime
from zoneinfo import ZoneInfo
import streamlit as st

import style
import chart as ch
import numerology as nu
from inputs import birth_form, to_utc
import tabs_chart
import tabs_oracle
import tabs_horoscope

st.set_page_config(page_title=style.APP_NAME,
                   page_icon="✨",
                   layout="centered")
style.apply(st)
st.title(style.APP_NAME)
st.caption("Birthday astrology & numerology "
           "oracle. For reflection, not "
           "prediction.")


def cast(data):
    utc = to_utc(data)
    pl = data["place"]
    chart = ch.build(utc, pl["lat"], pl["lon"],
                     data["known"])
    today = datetime.now(ZoneInfo(pl["tz"])).date()
    d = data["date"]
    nums = nu.all_numbers(data["name"], d.year,
                          d.month, d.day, today)
    return {"data": data, "chart": chart,
            "nums": nums, "today": today,
            "utc": utc}


zodiac = st.radio("Zodiac for readings",
                  ["Tropical", "Sidereal"],
                  horizontal=True)
funny = st.toggle("Humor mode", value=False,
                  help="Same exact chart, "
                       "funnier readings.")
mode = "Humor" if funny else "Serious"

tabs = st.tabs(["Birth", "Today", "World",
                "Horoscope", "Chart",
                "Readings", "Numbers",
                "Bridge", "Ask", "Match"])

with tabs[0]:
    me = birth_form(st, "me", "Your birth")
    if st.button("Cast my chart"):
        if not me["place"]:
            st.error("Add a birth place first.")
        else:
            st.session_state["me"] = cast(me)
            st.success("Chart cast. Open the "
                       "other tabs.")

with tabs[2]:
    tabs_oracle.show_world(st, mode)

res = st.session_state.get("me")

with tabs[3]:
    tabs_horoscope.show_horoscope(
        st, res, zodiac, mode)

NEED = [1, 4, 5, 6, 7, 8]
if not res:
    for k in NEED:
        with tabs[k]:
            st.info("Cast your chart in the "
                    "Birth tab first.")
else:
    with tabs[1]:
        tabs_oracle.show_today(
            st, res, zodiac, mode)
    with tabs[4]:
        tabs_chart.show_chart(st, res, zodiac)
    with tabs[5]:
        tabs_chart.show_readings(
            st, res, zodiac, mode)
    with tabs[6]:
        tabs_chart.show_numbers(st, res, mode)
    with tabs[7]:
        tabs_chart.show_bridge(st, res, zodiac)
    with tabs[8]:
        tabs_oracle.show_ask(
            st, res, zodiac, mode)

with tabs[9]:
    tabs_oracle.show_match(
        st, res, zodiac, cast, mode)
