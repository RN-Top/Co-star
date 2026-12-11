# Co-star

Birthday astrology + numerology oracle
(Streamlit).

## Tabs
- **Birth** – name, date, time, city
- **Today** – your daily reading: today's
  sky on your birth chart, Moon house,
  transits, day number (+ AI reading)
- **World** – today's sky for everyone:
  Moon phase, Moon sign, retrogrades,
  planet aspects (+ AI reading)
- **Horoscope** – all 12 signs for today,
  this week and this year, from today's
  real sky (whole-sign solar houses).
  Works without casting a chart
- **Chart** – wheel and table, tropical
  and sidereal side by side
- **Readings** – every placement and aspect
- **Numbers** – Life Path, Birthday,
  Expression, Soul Urge, Personality,
  Personal Year and Day
- **Bridge** – where your numbers meet
  your planets and degrees
- **Ask** – ask the oracle a question
- **Match** – compatibility with someone,
  plus two saveable charts: a bi-wheel
  (both charts together) and a composite
  (the relationship's own chart)

## Saving readings
Every reading has "Save as text" (.txt)
and "Save as picture" (.png) buttons. The
Chart and Match tabs save clear chart
pictures with aspect lines and a key.
Pictures use the DejaVu Sans font in
fonts/ (free license in that folder).

## Serious / Humor switch
Serious: traditional readings with
dignities (domicile, exaltation, detriment,
fall) and day/night sect. Humor: the same
exact chart, read with dry cosmic jokes
(all original writing).

## Accuracy
Uses the Swiss Ephemeris (pyswisseph) when
it installs. If not, built-in math checked
to within 2 arc minutes. Time zones and
daylight saving use the historical rules.
Sidereal uses the Lahiri ayanamsa. Houses
are Placidus (Equal above 66° latitude).

## AI readings
In Streamlit Cloud: app → Settings →
Secrets, paste:

    ANTHROPIC_API_KEY = "sk-ant-..."

Optional:

    ANTHROPIC_MODEL = "claude-sonnet-5-5"

Without a key the built-in oracle answers.

Readings are for reflection, not
prediction.
