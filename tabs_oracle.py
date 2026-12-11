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
from saver import save_buttons
import compat
import world
import style


def secret(st, name):
    try:
        val = st.secrets.get(name)
    except Exception:
        val = None
    if name == "ANTHROPIC_API_KEY" and not val:
        val = find_key(st)
    if isinstance(val, str):
        val = val.strip().strip('"').strip("'")
    return val or None


def find_key(st):
    """Find the API key even if it was saved
    under another name or inside a section."""
    try:
        items = list(st.secrets.items())
    except Exception:
        return None
    seen = []
    while items:
        k, v = items.pop()
        if hasattr(v, "items"):
            items.extend(v.items())
            continue
        if not isinstance(v, str):
            continue
        name = str(k).upper()
        v = v.strip().strip('"').strip("'")
        if v.startswith("sk-ant-"):
            return v
        if ("ANTHROPIC" in name
                or "CLAUDE" in name
                or "API_KEY" in name):
            seen.append(v)
    return seen[0] if seen else None


def key_hint(api):
    return f"…{api[-4:]}" if len(api) > 8 \
        else "(too short)"


def now_utc():
    return datetime.now(ZoneInfo("UTC"))


def say(st, parts, md):
    st.markdown(md)
    parts.append(md)


def card(st, parts, head, body):
    style.card(st, head, body)
    parts.append(f"{head}\n{body}")


def show_world(st, mode):
    parts = []
    sky = world.sky_now(now_utc())
    title = f"World sky · {datetime.now():%B %d, %Y}"
    st.subheader("The sky today, for everyone")
    ai_button(st, "AI world reading",
              "Give today's world astrology "
              "reading: the mood of the day for "
              "everyone, from this sky only.",
              world.world_summary(sky), mode,
              "aiworld")
    ph, text, lit, _ = world.moon_phase(sky)
    card(st, parts, f"{ph} · {lit:.0f}% lit",
         world.phase_text(ph, text, mode))
    nxt, hrs = world.moon_next_sign(sky)
    m = deg_text(
        [p for p in sky["points"]
         if p["name"] == "Moon"][0]["trop"])
    card(st, parts, f"Moon {m}",
         f"Moves into {nxt} in about "
         f"{hrs:.0f} hours.")
    rx = world.retrogrades(sky)
    card(st, parts, "Retrograde now",
         ", ".join(rx) if rx else "None")
    for f in world.sky_aspects(sky)[:8]:
        a = ASPECT[f["aspect"]]
        head = (f"{f['a']} {a['glyph']} "
                f"{f['b']} (orb {f['orb']:.1f}°)")
        card(st, parts, head, aspect_line(f) + " "
             + aspect_read(f["aspect"], mode))
    rows = [{"Planet": p["name"],
             "Tropical": deg_text(p["trop"]),
             "Sidereal": deg_text(p["sid"]),
             "R": "R" if p["retro"] else ""}
            for p in sky["points"]]
    st.dataframe(rows, hide_index=True,
                 use_container_width=True)
    parts.append("\n".join(
        f"{r['Planet']}: {r['Tropical']} "
        f"{r['R']}".strip() for r in rows))
    save_buttons(st, title, "\n\n".join(parts),
                 "world")


def show_today(st, res, zodiac, mode):
    parts = []
    title = f"Your day · {res['today']:%B %d, %Y}"
    st.subheader(title)
    sky = world.sky_now(now_utc())
    tr = transits(res["chart"], now_utc())
    summ = (chart_summary(res["chart"],
                          res["nums"], tr, zodiac,
                          res["data"]["name"])
            + "\n\nWorld sky today:\n"
            + world.world_summary(sky))
    ai_button(st, "AI daily reading",
              "Give my reading for today from my "
              "birth chart, today's transits and "
              "my day number. Name each transit "
              "you use.", summ, mode, "aitoday")
    for line in world.daily_lines(
            res["chart"], sky, tr, res["nums"],
            mode):
        say(st, parts, line)
    day = res["nums"].get("Personal Day")
    yr = res["nums"].get("Personal Year")
    if day:
        say(st, parts,
            f"**Day number {day} · "
            f"{NUMBER[day][0]}:** "
            f"{number_read(day, mode)}")
    if yr and mode != "Humor":
        say(st, parts, f"You are in {YEAR[yr]}")
    if not tr:
        say(st, parts, "No tight transits to "
            "your chart today. A quiet sky.")
    for t in tr[:10]:
        a = ASPECT[t["aspect"]]
        head = (f"{t['a']} {a['glyph']} your "
                f"{t['b']} (orb {t['orb']:.1f}°)")
        body = (aspect_line(t, "Transiting ",
                            "your ") + " "
                + aspect_read(t["aspect"], mode))
        card(st, parts, head, body)
    save_buttons(st, title, "\n\n".join(parts),
                 "today")


def ai_button(st, label, question, summary,
              mode, key):
    """AI reading in its own box. Stays on
    screen and shows any error plainly."""
    api = secret(st, "ANTHROPIC_API_KEY")
    if not api:
        st.caption("AI readings are off: add "
                   "ANTHROPIC_API_KEY in Streamlit "
                   "Settings → Secrets.")
        return
    store = "ai_" + key
    box = st.container(border=True)
    with box:
        st.caption(f"AI key found "
                   f"({key_hint(api)})")
        if st.button("✨ " + label,
                     key=key + "_btn",
                     use_container_width=True):
            with st.spinner("Claude is reading "
                            "the sky..."):
                text, err = ask_claude(
                    api, question, summary,
                    secret(st, "ANTHROPIC_MODEL"),
                    mode)
            st.session_state[store] = {
                "text": text, "err": err,
                "mode": mode}
        got = st.session_state.get(store)
        if not got:
            return
        if got["err"]:
            st.error(got["err"])
            return
        st.markdown(f"**{label}** "
                    f"({got['mode']})")
        st.markdown(got["text"])
        save_buttons(st, label, got["text"], key)


def show_ask(st, res, zodiac, mode):
    q = st.text_area("Ask the oracle",
                     key="ask_q")
    api = secret(st, "ANTHROPIC_API_KEY")
    if api:
        st.caption("Answers written by Claude "
                   "from your chart.")
    else:
        st.caption("Built-in oracle. Add an "
                   "API key for AI readings.")
    if st.button("Ask") and q.strip():
        c, n = res["chart"], res["nums"]
        t = transits(c, now_utc())
        text = None
        if api:
            summ = chart_summary(
                c, n, t, zodiac,
                res["data"]["name"])
            with st.spinner("Reading your "
                            "chart..."):
                text, err = ask_claude(
                    api, q, summ,
                    secret(st, "ANTHROPIC_MODEL"),
                    mode)
            if not text:
                st.warning(err + " Using the "
                           "built-in oracle.")
        if not text:
            text = builtin_answer(
                q, c, n, t, zodiac,
                res["today"], mode)
        st.session_state["ask_out"] = (q, text)
    got = st.session_state.get("ask_out")
    if got:
        question, text = got
        st.markdown(text)
        save_buttons(st, f"Oracle: {question}",
                     text, "ask")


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
    parts = []
    me_nm = res["data"]["name"].split(" ")[0] \
        or "You"
    th_nm = them["data"]["name"].split(" ")[0] \
        or "Them"
    found = compat.cross_aspects(
        res["chart"], them["chart"])
    harm, spark = compat.scores(found)
    title = f"{me_nm} + {th_nm}"
    st.subheader(title)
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
              summ, mode, "aimatch")
    st.progress(harm, text=f"Harmony {harm}")
    st.progress(spark, text=f"Spark {spark}")
    parts.append(f"Harmony {harm} · "
                 f"Spark {spark}")
    lp_a = res["nums"].get("Life Path")
    lp_b = them["nums"].get("Life Path")
    card(st, parts, f"Life Paths {lp_a} + {lp_b}",
         compat.number_match(lp_a, lp_b))
    for who, r in ((me_nm, res), (th_nm, them)):
        els = compat.elements(r["chart"], zodiac)
        txt = ", ".join(f"{n} {s} ({e})"
                        for n, s, e in els)
        card(st, parts, who, txt)
    for f in found[:12]:
        a = ASPECT[f["aspect"]]
        head = (f"{me_nm}'s {f['a']} {a['glyph']}"
                f" {th_nm}'s {f['b']} "
                f"(orb {f['orb']:.1f}°)")
        card(st, parts, head, compat.cross_line(
            f, me_nm, th_nm) + " "
            + aspect_read(f["aspect"], mode))
    save_buttons(st, title, "\n\n".join(parts),
                 "match")
    from chart_pics import match_charts
    match_charts(st, res, them, zodiac, mode,
                 me_nm, th_nm)
