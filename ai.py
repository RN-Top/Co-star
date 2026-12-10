"""Readings written by Claude (Anthropic API).

Put your key in Streamlit secrets:
  ANTHROPIC_API_KEY = "sk-ant-..."
Optional:
  ANTHROPIC_MODEL = "claude-sonnet-5-5"
"""
import json
import urllib.request
import urllib.error
from style import APP_NAME

URL = "https://api.anthropic.com/v1/messages"
DEFAULT_MODEL = "claude-sonnet-5-5"

BASE = (
    "You are the oracle inside " + APP_NAME
    + ", a birthday astrology and numerology "
    "app. Read only from the chart, numbers "
    "and sky given; never invent placements. "
    "Name each placement you use with its "
    "degree, like 'your Moon at 18° Taurus in "
    "the 2nd house'. Offer reflection, not "
    "prediction: no certainty about the "
    "future, and no medical, legal or money "
    "instructions. If asked about health, law "
    "or money, add one line suggesting a "
    "qualified person. "
)

SERIOUS = (
    "Voice: a careful, traditional astrologer. "
    "Weigh essential dignity (domicile, "
    "exaltation, detriment, fall), sect, house "
    "placement, aspects and their orbs; "
    "tighter orbs matter more. Be precise and "
    "grounded, warm but not gushing. Write 3 "
    "to 5 short paragraphs."
)

HUMOR = (
    "Voice: dry, absurd, cosmic humor: the "
    "universe as a vast, slightly baffled "
    "bureaucracy that is still rooting for the "
    "reader. Warm, never mean, nothing crude. "
    "Write only original jokes: do not quote "
    "or imitate any book, author, character or "
    "catchphrase. Every astrology fact must "
    "still be exact. End with one real, kind, "
    "useful line. Write 2 to 4 short "
    "paragraphs."
)


def system_for(mode):
    voice = HUMOR if mode == "Humor" \
        else SERIOUS
    return BASE + voice


def ask_claude(key, question, summary,
               model=None, mode="Serious",
               timeout=60):
    """Returns (text, error)."""
    body = {
        "model": model or DEFAULT_MODEL,
        "max_tokens": 900,
        "system": system_for(mode),
        "messages": [{
            "role": "user",
            "content": (
                "Chart, numbers and sky:\n"
                f"{summary}\n\n"
                f"Request: {question}"),
        }],
    }
    req = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={
            "x-api-key": key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(
                req, timeout=timeout) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        try:
            msg = json.load(e)["error"]["message"]
        except Exception:
            msg = str(e)
        return None, f"API error {e.code}: {msg}"
    except Exception as e:
        return None, f"Could not reach API: {e}"
    parts = [c.get("text", "")
             for c in data.get("content", [])
             if c.get("type") == "text"]
    return "\n".join(parts).strip(), None
