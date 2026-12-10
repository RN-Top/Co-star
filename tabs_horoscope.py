"""Horoscope tab: all 12 signs, real sky."""
from datetime import datetime
from zoneinfo import ZoneInfo
from chart import SIGNS, sign_of, point
from texts_signs import SIGN
from saver import save_buttons
from tabs_oracle import ai_button
import horoscope as hz
import world


def my_sign(res, zodiac):
    if not res:
        return None
    sun = point(res["chart"], "Sun")
    lon = sun["trop"] if zodiac == "Tropical" \
        else sun["sid"]
    return sign_of(lon)


def show_horoscope(st, res, zodiac, mode):
    sky = world.sky_now(
        datetime.now(ZoneInfo("UTC")))
    mine = my_sign(res, zodiac)
    start = SIGNS.index(mine) if mine else 0
    labels = [f"{SIGN[s]['glyph']} {s}"
              for s in SIGNS]
    pick = st.selectbox("Sign", labels,
                        index=start,
                        key="horo_sign")
    sign = SIGNS[labels.index(pick)]
    if mine:
        st.caption(f"Your Sun sign ({zodiac}) "
                   f"is {mine}.")
    when = st.radio("Horoscope for",
                    ["Today", "This week",
                     "This year"],
                    horizontal=True,
                    key="horo_when")
    if when == "Today":
        lines = hz.daily(sky, sign, zodiac, mode)
    elif when == "This week":
        lines = hz.weekly(sky, sign, zodiac, mode)
    else:
        lines = hz.yearly(sky, sign, zodiac, mode)
    day = datetime.now(
        ZoneInfo("America/New_York"))
    title = (f"{sign} horoscope · {when} · "
             f"{day:%B %d, %Y}")
    st.subheader(title)
    for ln in lines:
        st.markdown(ln)
    st.caption("Whole-sign solar houses from "
               "today's real planet positions. "
               "For reflection, not prediction.")
    save_buttons(st, title, "\n\n".join(lines),
                 "horo")
    ai_button(st, "AI horoscope",
              f"Write the {when.lower()} "
              f"horoscope for {sign} from this "
              f"sky. Name the planets and "
              f"houses you use.",
              hz.summary(sky, sign, zodiac),
              mode, "aihoro" + sign
              + when.replace(" ", ""))
