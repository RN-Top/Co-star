"""Show a chart picture with a save button,
plus the Match tab's chart section."""
from wheel_png import wheel_png
from composite import build_composite
from chart import deg_text
from texts_planets import PLANET
from saver import save_buttons, slug


def show_png(st, png, name, key):
    try:
        st.image(png, use_container_width=True)
    except TypeError:
        st.image(png)
    st.download_button(
        "Save chart picture",
        data=png, file_name=f"{slug(name)}.png",
        mime="image/png", key=key)


def table_text(chart):
    lines = []
    for p in chart["points"]:
        h = f" · house {p['house']}" \
            if p["house"] else ""
        r = " ℞" if p["retro"] else ""
        lines.append(
            f"{p['name']}: tropical "
            f"{deg_text(p['trop'])}, sidereal "
            f"{deg_text(p['sid'])}{h}{r}")
    return "\n".join(lines)


def match_charts(st, res, them, zodiac, mode,
                 me_nm, th_nm):
    from oracle import title, placement
    from oracle import chart_summary
    from tabs_oracle import ai_button
    st.subheader("Charts for the two of you")
    kind = st.radio(
        "Chart", ["Together (bi-wheel)",
                  "Composite (your relationship)"],
        horizontal=True, key="match_chart")
    ca, cb = res["chart"], them["chart"]
    if kind.startswith("Together"):
        name = f"{me_nm} + {th_nm}"
        png = wheel_png(ca, zodiac, cb,
                        title=name,
                        names=(me_nm, th_nm))
        show_png(st, png, name, "bi_pic")
        st.caption("Inner ring (green): "
                   f"{me_nm}. Outer ring (gold): "
                   f"{th_nm}. Lines in the middle "
                   "connect planets that aspect "
                   "each other.")
        return
    comp = build_composite(ca, cb)
    name = f"Composite · {me_nm} + {th_nm}"
    png = wheel_png(comp, zodiac, title=name)
    show_png(st, png, name, "comp_pic")
    st.caption("A composite chart is the "
               "relationship's own chart: each "
               "planet sits at the midpoint of "
               "yours and theirs. Read 'you' as "
               "'the two of you'.")
    if not comp["time_known"]:
        st.info("Both birth times are needed "
                "for composite houses.")
    ai_button(st, "AI composite reading",
              "This is the composite chart of a "
              "relationship (midpoints of two "
              "charts). Read it as the "
              "relationship itself: its purpose, "
              "strengths and challenges.",
              chart_summary(comp, {}, [], zodiac),
              mode, "aicomp" + zodiac)
    parts = []
    for p in comp["points"]:
        head = title(p, zodiac)
        body = placement(p, zodiac)
        with st.expander(head):
            st.write(body)
        parts.append(f"{head}\n{body}")
    save_buttons(st, name, table_text(comp)
                 + "\n\n" + "\n\n".join(parts),
                 "comp")
