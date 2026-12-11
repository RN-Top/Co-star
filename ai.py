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
BACKUP_MODELS = ["claude-sonnet-5-5",
                 "claude-haiku-5-5"]
MODELS_URL = "https://api.anthropic.com/v1/models"

BASE = (
    "You are the oracle inside " + APP_NAME
    + ", a birthday astrology and numerology "
    "app. Read only from the chart, numbers "
    "and sky given; never invent placements. "
    "Name each placement you use with its "
    "degree, like 'your Moon at 18° Taurus in "
    "the 2nd house'. Make the reading specific "
    "to this exact chart: no generic sign "
    "descriptions. Offer reflection, not "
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


def friendly(code, msg):
    """Plain-language reason for an error."""
    low = msg.lower()
    if "credit" in low or "billing" in low:
        return ("Your Anthropic account is out of "
                "credit. Add credit at "
                "console.anthropic.com under "
                "Billing, then try again.")
    if code == 401:
        return ("The API key wasn't accepted. In "
                "Streamlit Settings → Secrets, check "
                "ANTHROPIC_API_KEY is the full key "
                "in quotes.")
    if code == 403:
        return ("This API key isn't allowed to do "
                "that. Make a new key in the "
                "Anthropic Console.")
    if code == 429:
        return ("Too many requests right now. Wait "
                "a minute and try again.")
    if code in (500, 529) or "overload" in low:
        return ("Claude is busy right now. Try "
                "again in a minute.")
    return f"API error {code}: {msg}"


def call(key, body, timeout):
    """Returns (data, code, message)."""
    req = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={
            "x-api-key": key.strip(),
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(
                req, timeout=timeout) as r:
            return json.load(r), 200, ""
    except urllib.error.HTTPError as e:
        try:
            msg = json.load(e)["error"]["message"]
        except Exception:
            msg = str(e)
        return None, e.code, msg
    except Exception as e:
        return None, 0, str(e)


def text_of(data):
    parts = [c.get("text", "")
             for c in data.get("content", [])
             if c.get("type") == "text"]
    return "\n".join(parts).strip()


def empty_reason(data):
    """Say what came back when there's no
    text, so the problem can be fixed."""
    kinds = [c.get("type", "?")
             for c in data.get("content", [])]
    stop = data.get("stop_reason")
    if stop == "refusal":
        return ("Claude declined this request. "
                "Try rewording the question.")
    return ("The API answered but sent no text "
            f"(stop: {stop}, blocks: "
            f"{', '.join(kinds) or 'none'}).")


def is_model_error(code, msg):
    low = msg.lower()
    return code in (400, 404) and "model" in low


def list_models(key, timeout=20):
    """Model IDs this key can use, best first:
    Sonnet, then Opus, then Haiku, newest
    first within each."""
    req = urllib.request.Request(
        MODELS_URL + "?limit=100",
        headers={
            "x-api-key": key.strip(),
            "anthropic-version": "2023-06-01",
        })
    try:
        with urllib.request.urlopen(
                req, timeout=timeout) as r:
            data = json.load(r)
    except Exception:
        return []
    ids = [m.get("id", "")
           for m in data.get("data", [])]
    ids = [i for i in ids if i]

    def rank(i):
        for n, fam in enumerate(
                ("sonnet", "opus", "haiku")):
            if fam in i:
                return n
        return 3
    return sorted(ids, key=rank)


def ask_claude(key, question, summary,
               model=None, mode="Serious",
               timeout=90):
    """Returns (text, error). If a model name
    is not found, asks the API which models
    this key can use and tries those."""
    if not key or not key.strip():
        return None, ("No API key found. Add "
                      "ANTHROPIC_API_KEY in "
                      "Streamlit Secrets.")
    models = []
    for m in [model, DEFAULT_MODEL] + \
            BACKUP_MODELS:
        if m and m not in models:
            models.append(m)
    first_err = None
    looked_up = False
    tried = []
    while models:
        m = models.pop(0)
        if m in tried:
            continue
        tried.append(m)
        body = {
            "model": m,
            "max_tokens": 3000,
            "thinking": {"type": "disabled"},
            "system": system_for(mode),
            "messages": [{
                "role": "user",
                "content": (
                    "Chart, numbers and sky:\n"
                    f"{summary}\n\n"
                    f"Request: {question}"),
            }],
        }
        data, code, msg = call(key, body,
                               timeout)
        if data is None and code == 400 and \
                "thinking" in msg.lower():
            body.pop("thinking", None)
            data, code, msg = call(key, body,
                                   timeout)
        if data is not None:
            text = text_of(data)
            if not text and data.get(
                    "stop_reason") == "max_tokens":
                body.pop("thinking", None)
                body["max_tokens"] = 8000
                more, _, _ = call(key, body,
                                  timeout)
                if more is not None:
                    data = more
                    text = text_of(data)
            if text:
                return text, None
            first_err = first_err or \
                empty_reason(data)
            continue
        if code == 0:
            return None, ("Could not reach the "
                          "API: " + msg)
        if not is_model_error(code, msg):
            return None, friendly(code, msg)
        first_err = first_err or \
            friendly(code, msg)
        if not looked_up:
            looked_up = True
            found = list_models(key)
            models = [i for i in found
                      if i not in tried][:4] \
                + models
        if len(tried) >= 7:
            break
    return None, (first_err or "No reply.") + \
        " (Tried: " + ", ".join(tried) + ")"
