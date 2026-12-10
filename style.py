"""Matrix look: black, green, falling code."""
import random

APP_NAME = "Co-star"

CHARS = ("♈♉♊♋♌♍♎♏♐♑♒♓☉☽☿♀♂♃♄"
         "0123456789")

CSS = """
<style>
.stApp { background:#000; color:#00ff41; }
html, body, [class*="css"], .stMarkdown,
p, li, label, span, div {
  font-family: 'Courier New', monospace;
}
h1, h2, h3, h4 { color:#00ff41 !important;
  text-shadow:0 0 6px #00ff41; }
p, li, label { color:#b8ffc8 !important; }
.stButton button, .stFormSubmitButton button {
  background:#001a07; color:#00ff41;
  border:1px solid #00ff41; }
.stTabs [data-baseweb="tab"] { color:#00ff41; }
input, textarea, [data-baseweb="select"] div {
  background:#001a07 !important;
  color:#00ff41 !important; }
.rain { position:fixed; top:-60%; z-index:0;
  pointer-events:none; color:#00ff41;
  opacity:0.16; font-size:15px;
  line-height:17px; white-space:pre;
  animation:fall linear infinite;
  font-family:monospace; }
@keyframes fall { to { transform:
  translateY(170vh); } }
.block-container { position:relative;
  z-index:1; }
.card { border:1px solid #00ff41;
  padding:10px 12px; margin:8px 0;
  background:rgba(0,20,6,0.85); }
</style>
"""


def rain_html(cols=18, seed=7):
    rnd = random.Random(seed)
    out = []
    for k in range(cols):
        text = "\n".join(
            rnd.choice(CHARS) + "︎"
            for _ in range(28))
        left = k * 100 / cols + rnd.random() * 3
        dur = 9 + rnd.random() * 12
        delay = -rnd.random() * dur
        out.append(
            f'<div class="rain" style="left:'
            f'{left:.1f}vw;animation-duration:'
            f'{dur:.1f}s;animation-delay:'
            f'{delay:.1f}s">{text}</div>')
    return "".join(out)


def apply(st):
    st.markdown(CSS + rain_html(),
                unsafe_allow_html=True)


def card(st, head, body):
    st.markdown(
        f'<div class="card"><b>{head}</b>'
        f'<br>{body}</div>',
        unsafe_allow_html=True)
