"""Chart, Readings, Numbers and Bridge tabs."""
import streamlit.components.v1 as components
from chart import deg_text, sign_of, find_aspects
from wheel import svg_wheel
from oracle import title, placement, aspect_line
from oracle import MAIN, dignity_line
from oracle import aspect_read, number_read
from oracle import sect_line
from texts_signs import SIGN
from texts_planets import PLANET
from texts_houses import HOUSE
from texts_aspects import ASPECT
from texts_numbers import NUMBER, KIND, YEAR
import texts_humor as H
from bridge import bridge
import style


def show_chart(st, res, zodiac):
    c = res["chart"]
    d = res["data"]
    st.markdown(
        f"**{d['date']:%B %d, %Y}** · "
        f"{d['place']['label']}")
    if not c["time_known"]:
        st.warning("No birth time: houses and "
                   "rising sign are left out, "
                   "and the Moon may be off by "
                   "up to 7°.")
    components.html(svg_wheel(c, zodiac),
                    height=380)
    rows = []
    for p in c["points"]:
        rows.append({
            "Point": PLANET[p["name"]]["glyph"]
            + " " + p["name"],
            "Tropical": deg_text(p["trop"]),
            "Sidereal": deg_text(p["sid"]),
            "House": p["house"] or "",
            "R": "R" if p["retro"] else "",
        })
    st.dataframe(rows, hide_index=True,
                 use_container_width=True)
    st.caption(
        f"Engine: {c['engine']} · Houses: "
        f"{c['system'] or 'none'} · Lahiri "
        f"ayanamsa {c['ayanamsa']:.3f}° · "
        f"UTC {res['utc']:%Y-%m-%d %H:%M}")


def show_readings(st, res, zodiac, mode):
    c = res["chart"]
    st.subheader(f"Placements ({zodiac})")
    sl = sect_line(c)
    if sl and mode != "Humor":
        style.card(st, "Sect", sl)
    key = "trop" if zodiac == "Tropical" \
        else "sid"
    for p in c["points"]:
        sign = sign_of(p[key])
        with st.expander(title(p, zodiac)):