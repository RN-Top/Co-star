"""Chart, Readings, Numbers and Bridge tabs."""
import streamlit.components.v1 as components
from chart import deg_text, sign_of, find_aspects
from wheel import svg_wheel
from oracle import title, placement, aspect_line
from oracle import MAIN, dignity_line
from oracle import aspect_read, number_read
from oracle import sect_line, chart_summary
from texts_signs import SIGN
from texts_planets import PLANET
from texts_houses import HOUSE
from texts_aspects import ASPECT
from texts_numbers import NUMBER, KIND, YEAR
import texts_humor as H
from bridge import bridge
from saver import save_buttons
from tabs_oracle import ai_button
import style


def who(res):
    return res["data"]["name"] or "My"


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
    svg = svg_wheel(c, zodiac)
    components.html(svg, height=380)
    st.download_button(
        "Save wheel picture (SVG)",
        data=svg.encode("utf-8"),
        file_name="chart-wheel.svg",
        mime="image/svg+xml", key="wheel_svg")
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
    info = (f"Engine: {c['engine']} · Houses: "
            f"{c['system'] or 'none'} · Lahiri "
            f"ayanamsa {c['ayanamsa']:.3f}° · "
            f"UTC {res['utc']:%Y-%m-%d %H:%M}")
    st.caption(info)
    lines = [f"{d['date']:%B %d, %Y} · "
             f"{d['place']['label']}", ""]
    for r in rows:
        h = f" · house {r['House']}" \
            if r["House"] else ""
        lines.append(f"{r['Point']}: tropical "
                     f"{r['Tropical']}, sidereal "
                     f"{r['Sidereal']}{h} "
                     f"{r['R']}".rstrip())
    lines += ["", info]
    save_buttons(st, f"{who(res)} birth chart",
                 "\n".join(lines), "chart")


def show_readings(st, res, zodiac, mode):
    c = res["chart"]
    parts = []
    st.subheader(f"Placements ({zodiac})")
    ai_button(st, "AI full chart reading",
              "Give my full birth chart reading: "
              "who I am, how I love, work and "
              "grow. Use the tightest aspects and "
              "the strongest placements.",
              chart_summary(c, res["nums"], [],
                            zodiac,
                            res["data"]["name"]),
              mode, "aichart" + zodiac)
    sl = sect_line(c)
    if sl and mode != "Humor":
        style.card(st, "Sect", sl)
        parts.append(f"Sect\n{sl}")
    key = "trop" if zodiac == "Tropical" \
        else "sid"
    for p in c["points"]:
        sign = sign_of(p[key])
        lines = [placement(p, zodiac)]
        if mode == "Humor":
            lines.append(
                f"{p['name']}: "
                f"{H.PLANET_JOKE[p['name']]}. "
                f"{H.SIGN_JOKE[sign]}")
        else:
            s = SIGN[sign]
            lines.append(PLANET[p["name"]]["read"])
            lines.append(
                f"{s['glyph']} {sign}: "
                f"{s['element']}, {s['mode']}, "
                f"ruled by {s['ruler']}.")
        dl = dignity_line(p, zodiac, mode)
        if dl:
            lines.append(dl)
        if p["house"] and mode != "Humor":
            lines.append(HOUSE[p["house"]][1])
        head = title(p, zodiac)
        with st.expander(head):
            for ln in lines:
                st.write(ln)
        parts.append(head + "\n" + "\n".join(lines))
    st.subheader("Aspects")
    pts = [p for p in c["points"]
           if p["name"] in MAIN
           or p["name"] == "Ascendant"]
    for f in find_aspects(pts, pts)[:20]:
        a = ASPECT[f["aspect"]]
        head = (f"{f['a']} {a['glyph']} "
                f"{f['b']} · {f['aspect']} "
                f"(orb {f['orb']:.1f}°)")
        body = (aspect_line(f) + " "
                + aspect_read(f["aspect"], mode))
        style.card(st, head, body)
        parts.append(f"{head}\n{body}")
    save_buttons(st, f"{who(res)} readings "
                 f"({zodiac})",
                 "\n\n".join(parts), "readings")


def show_numbers(st, res, mode):
    nums = res["nums"]
    parts = []
    if "Expression" not in nums:
        st.info("Add your full birth name in "
                "the Birth tab for name numbers.")
    for kind, n in nums.items():
        nm = NUMBER[n][0]
        head = f"{kind}: {n} · {nm}"
        body = (f"<i>{KIND[kind]}</i><br>"
                f"{number_read(n, mode)}")
        if kind == "Personal Year" and \
                mode != "Humor":
            body += f"<br>This is {YEAR[n]}"
        style.card(st, head, body)
        parts.append(f"{head}\n{body}")
    save_buttons(st, f"{who(res)} numbers",
                 "\n\n".join(parts), "numbers")


def show_bridge(st, res, zodiac):
    parts = []
    st.caption("Where your numbers meet your "
               "chart. Number-planet links are "
               "Cheiro's (modern, 1920s).")
    for head, body in bridge(res["chart"],
                             res["nums"], zodiac):
        style.card(st, head, body)
        parts.append(f"{head}\n{body}")
    save_buttons(st, f"{who(res)} bridge",
                 "\n\n".join(parts), "bridge")
