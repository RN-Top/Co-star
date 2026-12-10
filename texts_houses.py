"""House readings."""
HOUSE = {
    1: ("self and body",
        "The 1st house is you: body, look, "
        "temperament and fresh starts."),
    2: ("money and worth",
        "The 2nd house is what you own and "
        "value, and how you earn."),
    3: ("words and neighbors",
        "The 3rd house is daily talk, "
        "learning, siblings and short trips."),
    4: ("home and roots",
        "The 4th house is home, family, "
        "ancestry and your private ground."),
    5: ("joy and creation",
        "The 5th house is play, romance, "
        "children and creative work."),
    6: ("work and health",
        "The 6th house is daily work, "
        "habits, service and the body's care."),
    7: ("partners",
        "The 7th house is marriage, close "
        "partners, contracts and open rivals."),
    8: ("depth and shared power",
        "The 8th house is intimacy, shared "
        "money, loss and rebirth."),
    9: ("faith and far journeys",
        "The 9th house is higher learning, "
        "belief, travel and the big picture."),
    10: ("calling and standing",
         "The 10th house is career, reputation "
         "and what you are known for."),
    11: ("friends and hopes",
         "The 11th house is friends, groups, "
         "causes and wishes for the future."),
    12: ("the hidden and the soul",
         "The 12th house is solitude, dreams, "
         "endings and what works unseen."),
}


def ordinal(n):
    if 10 <= n % 100 <= 20:
        end = "th"
    else:
        end = {1: "st", 2: "nd", 3: "rd"}.get(
            n % 10, "th")
    return f"{n}{end}"