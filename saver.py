"""Save readings as a text file or a picture."""
import io
import os
import re
import textwrap
from datetime import date
from PIL import Image, ImageDraw, ImageFont
from style import APP_NAME

GREEN = (0, 255, 65)
SOFT = (184, 255, 200)
BLACK = (0, 0, 0)
WIDTH = 1080
PAD = 60

HERE = os.path.dirname(os.path.abspath(__file__))

FONTS = [
    os.path.join(HERE, "fonts", "DejaVuSans.ttf"),
    "/usr/share/fonts/truetype/dejavu/"
    "DejaVuSans.ttf",
    "/usr/share/fonts/dejavu/DejaVuSans.ttf",
]

# Words for symbols, if no font can draw them
WORDS = {
    "☌": "conjunct", "⚹": "sextile",
    "□": "square", "△": "trine",
    "☍": "opposite",
}


def plain(text):
    """Strip HTML and markdown marks."""
    t = re.sub(r"<br\s*/?>", "\n", text)
    t = re.sub(r"<[^>]+>", "", t)
    t = t.replace("**", "").replace("*", "")
    t = t.replace("︎", "")
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


def get_font(size):
    """(font, has_symbols)."""
    for path in FONTS:
        try:
            return ImageFont.truetype(path, size), True
        except Exception:
            pass
    try:
        return ImageFont.load_default(size=size), False
    except Exception:
        return ImageFont.load_default(), False


def safe(text, has_symbols):
    """Drop symbols a basic font can't draw."""
    if has_symbols:
        return text
    for sym, word in WORDS.items():
        text = text.replace(sym, word)
    keep = "°·→'’"
    return "".join(c for c in text
                   if ord(c) < 0x2000 or c in keep)


def wrap(text, width):
    lines = []
    for para in text.split("\n"):
        if not para.strip():
            lines.append("")
            continue
        lines.extend(textwrap.wrap(para, width))
    return lines


def picture(title, text):
    """PNG bytes, Matrix style."""
    head, sym = get_font(44)
    body, _ = get_font(30)
    small, _ = get_font(24)
    title = safe(plain(title), sym)
    lines = wrap(safe(plain(text), sym), 52)
    line_h = 42
    height = PAD * 2 + 80 + 60
    height += line_h * len(lines)
    img = Image.new("RGB", (WIDTH, height), BLACK)
    d = ImageDraw.Draw(img)
    d.rectangle([20, 20, WIDTH - 20, height - 20],
                outline=GREEN, width=3)
    d.text((PAD, PAD), title, font=head,
           fill=GREEN)
    y = PAD + 80
    for ln in lines:
        d.text((PAD, y), ln, font=body, fill=SOFT)
        y += line_h
    foot = f"{APP_NAME} · {date.today():%B %d, %Y}"
    d.text((PAD, height - PAD - 10), foot,
           font=small, fill=GREEN)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


def text_file(title, text):
    foot = f"{APP_NAME} · {date.today():%B %d, %Y}"
    out = f"{plain(title)}\n\n{plain(text)}\n\n{foot}\n"
    return out.encode("utf-8")


def slug(title):
    s = re.sub(r"[^A-Za-z0-9]+", "-", plain(title))
    return (s.strip("-").lower() or "reading")[:40]


def save_buttons(st, title, text, key):
    """Two download buttons under a reading."""
    name = slug(title)
    a, b = st.columns(2)
    with a:
        st.download_button(
            "Save as text",
            data=text_file(title, text),
            file_name=f"{name}.txt",
            mime="text/plain",
            key=key + "_txt")
    with b:
        st.download_button(
            "Save as picture",
            data=picture(title, text),
            file_name=f"{name}.png",
            mime="image/png",
            key=key + "_png")
