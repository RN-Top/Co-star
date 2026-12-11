"""Planet-in-sign readings: Jupiter to Pluto,
plus the Ascendant. Written for this app.
Uranus, Neptune and Pluto stay in a sign for
years, so they describe your generation."""

OUTER = {
    "Jupiter": {
        "Aries": "Luck comes through courage and "
                 "going first.",
        "Taurus": "Growth comes through patience, "
                  "money sense and the senses.",
        "Gemini": "Growth comes through learning, "
                  "writing and connections.",
        "Cancer": "Jupiter exalted: a generous "
                  "heart; growth through family and "
                  "care.",
        "Leo": "Growth comes through creativity, "
               "confidence and generosity.",
        "Virgo": "Growth comes through skill, "
                 "service and careful work.",
        "Libra": "Growth comes through partners, "
                 "art and fairness.",
        "Scorpio": "Growth comes through depth, "
                   "research and shared resources.",
        "Sagittarius": "Jupiter at home: faith, "
                       "wisdom, teaching and travel "
                       "bless you.",
        "Capricorn": "Growth comes slowly, through "
                     "structure and earned "
                     "authority.",
        "Aquarius": "Growth comes through community, "
                    "ideas and invention.",
        "Pisces": "Jupiter at home: compassion, "
                  "spirit and imagination expand "
                  "you.",
    },
    "Saturn": {
        "Aries": "Your lesson is patience with your "
                 "own fire, and learning to stand "
                 "alone.",
        "Taurus": "Your lesson is security: building "
                  "worth slowly, without fear of "
                  "lack.",
        "Gemini": "Your lesson is speech and "
                  "learning: trusting your own "
                  "mind.",
        "Cancer": "Your lesson is family and "
                  "feeling: making a safe home for "
                  "yourself.",
        "Leo": "Your lesson is self-expression: "
               "daring to be seen and to create.",
        "Virgo": "Your lesson is work and health: "
                 "doing well without perfectionism.",
        "Libra": "Saturn exalted: your lesson is "
                 "fairness, commitment and mature "
                 "love.",
        "Scorpio": "Your lesson is trust and power: "
                   "facing what scares you.",
        "Sagittarius": "Your lesson is belief: "
                       "earning your own truth, not "
                       "borrowing it.",
        "Capricorn": "Saturn at home: discipline is "
                     "your power; you build what "
                     "lasts.",
        "Aquarius": "Saturn at home: your lesson is "
                    "giving ideals a real "
                    "structure.",
        "Pisces": "Your lesson is faith and "
                  "boundaries: giving without "
                  "dissolving.",
    },
    "Uranus": {
        "Aries": "A generation of pioneers breaking "
                 "new ground.",
        "Taurus": "A generation changing money, "
                  "food and the earth.",
        "Gemini": "A generation rewiring how we talk "
                  "and learn.",
        "Cancer": "A generation reinventing home and "
                  "family.",
        "Leo": "A generation freeing "
               "self-expression.",
        "Virgo": "A generation remaking work and "
                 "health.",
        "Libra": "A generation rewriting the rules "
                 "of relationships.",
        "Scorpio": "A generation exposing hidden "
                   "power and taboos.",
        "Sagittarius": "A generation shaking up "
                       "belief and travel.",
        "Capricorn": "A generation breaking old "
                     "structures and institutions.",
        "Aquarius": "A generation networking the "
                    "world.",
        "Pisces": "A generation awakening spirit "
                  "and imagination.",
    },
    "Neptune": {
        "Aries": "A generation dreaming of new "
                 "beginnings and heroes.",
        "Taurus": "A generation idealizing nature "
                  "and value.",
        "Gemini": "A generation dreaming through "
                  "words and media.",
        "Cancer": "A generation idealizing home and "
                  "homeland.",
        "Leo": "A generation in love with the stage "
               "and the screen.",
        "Virgo": "A generation dreaming of service "
                 "and healing.",
        "Libra": "A generation idealizing love and "
                 "peace.",
        "Scorpio": "A generation seeking the mystic "
                   "in intimacy and death.",
        "Sagittarius": "A generation dreaming of "
                       "faith and far places.",
        "Capricorn": "A generation dissolving old "
                     "structures and chasing "
                     "achievement.",
        "Aquarius": "A generation dreaming of "
                    "shared, connected futures.",
        "Pisces": "Neptune at home: a generation "
                  "flooded with spirit, art and "
                  "compassion.",
    },
    "Pluto": {
        "Aries": "A generation transformed through "
                 "raw will and new beginnings.",
        "Taurus": "A generation transformed through "
                  "money, land and values.",
        "Gemini": "A generation transformed through "
                  "information.",
        "Cancer": "A generation transformed through "
                  "home and nation.",
        "Leo": "A generation transformed through "
               "self and personal power.",
        "Virgo": "A generation transformed through "
                 "work, health and technology.",
        "Libra": "A generation transformed through "
                 "relationships and justice.",
        "Scorpio": "Pluto at home: a generation "
                   "transformed through intimacy, "
                   "death and rebirth.",
        "Sagittarius": "A generation transformed "
                       "through belief and a "
                       "shrinking world.",
        "Capricorn": "A generation transformed "
                     "through institutions and "
                     "authority.",
        "Aquarius": "A generation transformed "
                    "through technology and the "
                    "collective.",
        "Pisces": "A generation transformed through "
                  "spirit and surrender.",
    },
    "Ascendant": {
        "Aries": "You come across bold, quick and "
                 "direct; first impressions are "
                 "fiery.",
        "Taurus": "You come across calm, grounded "
                  "and pleasant; people find you "
                  "steady.",
        "Gemini": "You come across lively, chatty "
                  "and curious; quick to connect.",
        "Cancer": "You come across gentle and "
                  "protective; people feel cared "
                  "for.",
        "Leo": "You come across warm, confident and "
               "striking; you get noticed.",
        "Virgo": "You come across modest, sharp and "
                 "helpful; you notice everything.",
        "Libra": "You come across charming, polished "
                 "and diplomatic.",
        "Scorpio": "You come across magnetic, private "
                   "and intense; hard to read.",
        "Sagittarius": "You come across open, funny "
                       "and restless; ready for "
                       "adventure.",
        "Capricorn": "You come across serious, "
                     "capable and reserved.",
        "Aquarius": "You come across friendly but "
                    "different; independent and "
                    "original.",
        "Pisces": "You come across soft, dreamy and "
                  "kind; people confide in you.",
    },
}
