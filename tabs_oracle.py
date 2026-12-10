"""Today, World, Ask and Match tabs."""
from datetime import datetime
from zoneinfo import ZoneInfo
from oracle import builtin_answer, chart_summary
from oracle import aspect_line, aspect_read
from oracle import number_read
from texts_aspects import ASPECT
from texts_numbers import NUMBER, YEAR
from inputs import birth_form
from ai import ask_claude
from chart import transits, deg_text
import compat
import world
import style


def secret(st, name):
    try:
        return st.secrets.get(name)
    except Exception:
        return None


def now_utc():
    return datetime.now(ZoneInfo("UTC"))


def show_world(st, mode):
    sky = world.sky_now(now_utc())
    st.subheader("The sky today, for everyone")
    ph, text, lit, _ = world.moon_phase(sky)
    style.card(st, f"{ph} · {lit:.0f}% lit",
               world.phase_text(ph, text, mode))
    nxt, hrs = world.moon_next_sign(sky)
    m = deg_text(
        [p for p in sky["points"]
         if p["name"] == "Moon"][0]["trop"])
    style.card(st, f"Moon {m}",
               f"Moves into {nxt} in about "
               f"{hrs:.0f} hours.")
    rx = world.retrogrades(sky)
    style.card(st, "Retrograde now",
               ", ".join(rx) if rx else "None")
    for f in world.sky_aspects(sky)[:8]:
        a = ASPECT[f["aspect"]]
        head = (f"{f['a']} {a['glyph']} "
                f"{f['b']} (orb {f['orb']:.1f}°)")
        style.card(st, head, aspect_line(f) + " "
                   + aspect_read(f["aspect"], mode))
    rows = [{"Planet": p["name"],
             "Tropical": deg_text(p["trop"]),
             "Sidereal": deg_text(p["sid"]),
             "R": "R" if p["retro"] else ""}
            for p in sky["points"]]
    st.dataframe(rows, hide_index=True,
                 use_container_width=True)
    ai_button(st, "AI world reading",
              "Give today's world astrology "
              "reading: the mood of the day for "
              "everyone, from this sky only.",
              world.world_summary(sky), mode)


def show_today(st, res, zodiac, mode):
    st.subheader(f"Your day · {res['today']:%B %d}")
    sky = world.sky_now(now_utc())
    tr = transits(res["chart"], now_utc())
    for line in world.daily_lines(
            res["chart"], sky, tr, res["nums"],
            mode):
        st.markdown(line)
    day = res["nums"].get("Personal Day")
    yr = res["nums"].get("Personal Year")
    if day:
        st.markdown(f"**Day number {day} · "
                    f"{NUMBER[day][0]}:** "
                    f"{number_read(day, mode)}")
    if yr and mode != "Humor":
        st.markdown(f"You are in {YEAR[yr]}")
    if not tr:
        st.write("No tight transits to your "
                 "chart today. A quiet sky.")
    for t in tr[:10]:
        a = ASPECT[t["aspect"]]
        head = (f"{t['a']} {a['glyph']} your "
                f"{t['b']} (orb {t['orb']:.1f}°)")
        body = (aspect_line(t, "Transiting ",
                            "your ") + " "
                + aspect_read(t["aspect"], mode))
        style.card(st, head, body)
    summ = (chart_summary(res["chart"],
                          res["nums"], tr, zodiac,
                          res["data"]["name"])
            + "\n\nWorld sky today:\n"
            + world.world_summary(sky))
    ai_button(st, "AI daily reading",
              "Give my reading for today from my "
              "birth chart, today's transits and "
              "my day number. Name each transit "
              "you use.", summ, mode)


def ai_button(st, label, question, summary,
              mode):
    key = secret(st, "ANTHROPIC_API_KEY")
    if not key:
        return
    if not st.button(label):
        return
    with st.spinner("Reading the sky..."):
        text, err = ask_claude(
            key, question, summary,
            secret(st, "ANTHROPIC_MODEL"), mode)
    st.markdown(text or err)


def show_ask(st, res, zodiac, mode):
    q = st.text_area("Ask the oracle",
                     key="ask_q")
    key = secret(st, "ANTHROPIC_API_KEY")
    if key:
        st.caption("Answers written by Claude "
                   "from your chart.")
    else:
        st.caption("Built-in oracle. Add an "
                   "API key for AI readings.")
    if not st.button("Ask") or not q.strip():
        return
    c, n = res["chart"], res["nums"]
    t = transits(c, now_utc())
    if key:
        summ = chart_summary(
            c, n, t, zodiac, res["data"]["name"])
        with st.spinner("Reading your chart..."):
            text, err = ask_claude(
                key, q, summ,
                secret(st, "ANTHROPIC_MODEL"),
                mode)
        if text:
            st.markdown(text)
            return
        st.warning(err + " Using the built-in "
                   "oracle instead.")
    st.markdown(builtin_answer(
        q, c, n, t, zodiac, res["today"], mode))


def show_match(st, res, zodiac, cast, mode):
    if not res:
        st.info("Cast your chart in the Birth "
                "tab first.")
        return
    other = birth_form(st, "them",
                       "Their birth")
    if st.button("Compare"):
        if not other["place"]:
            st.error("Add their birth place.")
            return
        st.session_state["them"] = cast(other)
    them = st.session_state.get("them")
    if not them:
        return
    me_nm = res["data"]["name"].split(" ")[0] \
        or "You"
    th_nm = them["data"]["name"].split(" ")[0] \
        or "Them"
    found = compat.cross_aspects(
        res["chart"], them["chart"])
    harm, spark = compat.scores(found)
    st.subheader(f"{me_nm} + {th_nm}")
    st.progress(harm, text=f"Harmony {harm}")
    st.progress(spark, text=f"Spark {spark}")
    lp_a = res["nums"].get("Life Path")
    lp_b = them["nums"].get("Life Path")
    style.card(st, f"Life Paths {lp_a} + {lp_b}",
               compat.number_match(lp_a, lp_b))
    for who, r in ((me_nm, res), (th_nm, them)):
        els = compat.elements(r["chart"], zodiac)
        txt = ", ".join(f"{n} {s} ({e})"
                        for n, s, e in els)
        style.card(st, who, txt)
    for f in found[:12]:
        a = ASPECT[f["aspect"]]
        head = (f"{me_nm}'s {f['a']} {a['glyph']}"
                f" {th_nm}'s {f['b']} "
                f"(orb {f['orb']:.1f}°)")
        style.card(st, head, compat.cross_line(
            f, me_nm, th_nm) + " "
            + aspect_read(f["aspect"], mode))
    summ = (f"PERSON A ({me_nm}):\n"
            + chart_summary(res["chart"],
                            res["nums"], [], zodiac)
            + f"\n\nPERSON B ({th_nm}):\n"
            + chart_summary(them["chart"],
                            them["nums"], [], zodiac)
            + "\n\nCross aspects:\n"
            + "\n".join(
                f"- A {f['a']} {f['aspect']} "
                f"B {f['b']} ({f['orb']:.1f}°)"
                for f in found[:15]))
    ai_button(st, "AI compatibility reading",
              "Give a compatibility reading for "
              "A and B: strengths, friction, and "
              "how they can meet each other.",
              summ, mode)
