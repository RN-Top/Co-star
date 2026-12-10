"""Sign readings, written for this app."""
V = "\ufe0e"  # keeps glyphs as text, not emoji

SIGN = {
    "Aries": {
        "glyph": "♈" + V, "element": "Fire",
        "mode": "Cardinal", "ruler": "Mars",
        "style": "boldly and first",
        "read": "Aries starts things. It moves "
                "before it is sure and learns by "
                "doing. Its gift is courage; its "
                "lesson is patience with what it "
                "has begun.",
    },
    "Taurus": {
        "glyph": "♉" + V, "element": "Earth",
        "mode": "Fixed", "ruler": "Venus",
        "style": "slowly and for keeps",
        "read": "Taurus builds what lasts. It "
                "trusts the senses, the body and "
                "the ground. Its gift is "
                "steadiness; its lesson is letting "
                "change in when change is due.",
    },
    "Gemini": {
        "glyph": "♊" + V, "element": "Air",
        "mode": "Mutable", "ruler": "Mercury",
        "style": "curiously, in many directions",
        "read": "Gemini asks the next question. "
                "It connects ideas, people and "
                "words. Its gift is a quick mind; "
                "its lesson is staying with one "
                "thread long enough to finish.",
    },
    "Cancer": {
        "glyph": "♋" + V, "element": "Water",
        "mode": "Cardinal", "ruler": "Moon",
        "style": "protectively, from the heart",
        "read": "Cancer makes a home wherever it "
                "goes. It remembers, guards and "
                "feeds. Its gift is care; its "
                "lesson is opening the shell to "
                "let others care for it too.",
    },
    "Leo": {
        "glyph": "♌" + V, "element": "Fire",
        "mode": "Fixed", "ruler": "Sun",
        "style": "warmly and out loud",
        "read": "Leo shines so others can see. It "
                "creates, leads and plays. Its "
                "gift is a generous heart; its "
                "lesson is shining without needing "
                "the applause.",
    },
    "Virgo": {
        "glyph": "♍" + V, "element": "Earth",
        "mode": "Mutable", "ruler": "Mercury",
        "style": "carefully, by refining",
        "read": "Virgo notices what others miss. "
                "It sorts, mends and improves. "
                "Its gift is skill and service; "
                "its lesson is accepting what is "
                "good enough.",
    },
    "Libra": {
        "glyph": "♎" + V, "element": "Air",
        "mode": "Cardinal", "ruler": "Venus",
        "style": "gracefully, seeking balance",
        "read": "Libra weighs both sides. It "
                "looks for fairness, beauty and "
                "partnership. Its gift is harmony; "
                "its lesson is choosing even when "
                "the scales won't settle.",
    },
    "Scorpio": {
        "glyph": "♏" + V, "element": "Water",
        "mode": "Fixed", "ruler": "Mars / Pluto",
        "style": "intensely, all the way down",
        "read": "Scorpio goes beneath the surface. "
                "It seeks what is hidden and "
                "true. Its gift is depth and "
                "renewal; its lesson is trust.",
    },
    "Sagittarius": {
        "glyph": "♐" + V, "element": "Fire",
        "mode": "Mutable", "ruler": "Jupiter",
        "style": "freely, aiming far",
        "read": "Sagittarius aims at the horizon. "
                "It travels, teaches and looks "
                "for meaning. Its gift is faith "
                "and humor; its lesson is minding "
                "the ground under its feet.",
    },
    "Capricorn": {
        "glyph": "♑" + V, "element": "Earth",
        "mode": "Cardinal", "ruler": "Saturn",
        "style": "patiently, step by step",
        "read": "Capricorn climbs. It plans, "
                "endures and takes responsibility. "
                "Its gift is mastery over time; "
                "its lesson is resting before the "
                "summit.",
    },
    "Aquarius": {
        "glyph": "♒" + V, "element": "Air",
        "mode": "Fixed", "ruler": "Saturn / Uranus",
        "style": "originally, for the many",
        "read": "Aquarius sees the pattern ahead "
                "of its time. It invents, frees "
                "and gathers kindred minds. Its "
                "gift is vision; its lesson is "
                "warmth up close.",
    },
    "Pisces": {
        "glyph": "♓" + V, "element": "Water",
        "mode": "Mutable", "ruler": "Jupiter / Neptune",
        "style": "dreamily, without walls",
        "read": "Pisces dissolves the borders. It "
                "feels, imagines and forgives. "
                "Its gift is compassion; its "
                "lesson is keeping a shore to "
                "come back to.",
    },
}