# Shared helpers for the family history book: data loading, figures and credits, confidence labels, layout blocks.
import json, os, html, re

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "images")
DATA = os.path.join(HERE, "data")

def load(name, default=None):
    """Load book/data/<name> (JSON). Returns default if the file doesn't exist."""
    p = os.path.join(DATA, name)
    if not os.path.exists(p):
        return {} if default is None else default
    return json.load(open(p, encoding="utf-8"))

def _img(name):
    p = os.path.join(IMG, name)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}

BOOK = load("book.json")
local = _img("local.json")          # written by prepare_images.py: key -> {file, credit, url}

credits = []        # (caption, credit, url) in order of first use
_seen = {}          # key -> figure number, so a reused image keeps one number
toc = []            # (level, title, anchor id, label)
pages = {}          # anchor id -> page number (filled by the driver from the previous PDF pass)
_ch = [0]           # chapter counter

def esc(s): return html.escape(s or "")

# ---------- confidence labels ----------
LABELS = {"doc": "Documented", "prob": "Probable", "poss": "Possible", "fam": "Family memory", "inf": "Our inference"}
def tag(kind):
    return f'<span class="tag {kind}">{LABELS[kind]}</span>'
D, P, X, F, I = tag("doc"), tag("prob"), tag("poss"), tag("fam"), tag("inf")

def lab(kinds):
    """'doc prob' -> two tags. Accepts None or ''."""
    return " ".join(tag(k) for k in (kinds or "").split() if k in LABELS)

def orig(text, rtl=None, cls="orig"):
    """A name or phrase in its original script. rtl=None guesses from the characters (Hebrew, Arabic)."""
    if rtl is None:
        rtl = bool(re.search(r"[֐-ۿ]", text or ""))
    d = ' dir="rtl"' if rtl else ""
    return f'<span class="{cls}{" rtl" if rtl else ""}"{d}>{text}</span>'

# ---------- images ----------
def use(key, caption):
    """Register an image for the credits list; return (src, figure number)."""
    r = local.get(key)
    if not r: return None, 0
    if key not in _seen:
        credits.append((re.sub(r"<[^>]+>", "", caption), esc(r.get("credit", "")), r.get("url", "")))
        _seen[key] = len(credits)
    return f"images/{r['file']}", _seen[key]

def fig(key, caption, cls="", note=None):
    src, n = use(key, caption)
    if not src: return f'<p class="missing">[image “{esc(key)}” not available: add it to data/images.json and run prepare_images.py]</p>'
    return (f'<figure class="{cls}"><img src="{src}" alt="">'
            f'<figcaption><span class="fn">{n}</span> {caption}'
            f'{"<br><span class=fnote>" + note + "</span>" if note else ""}</figcaption></figure>')

def pair(a, b, cls=""):
    """Two figures side by side that stay together on a page."""
    return f'<div class="pair {cls}">{a}{b}</div>'

# ---------- structure ----------
def mark(aid):
    """An invisible marker the driver finds in the PDF to number the contents page."""
    return f'<span class="mk">@@{aid}@@</span>'

def pg(aid):
    return str(pages.get(aid, "")) or "·"

def part(aid, kicker, title, blurb, key=None, caption=""):
    """A full-page part divider."""
    toc.append((0, title, aid, kicker))
    bg = ""
    if key:
        src, n = use(key, caption)
        if src:
            bg = f'<img class="part-bg" src="{src}" alt=""><p class="part-credit"><span class="fn">{n}</span> {caption}</p>'
    return (f'<section class="part">{bg}<div class="part-text">{mark(aid)}<p class="kicker">{kicker}</p>'
            f'<h1>{title}</h1><p class="blurb">{blurb}</p></div></section>')

NUMS = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
        "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen", "twenty"]

def chapter(aid, title, key=None, caption="", lead="", sub=None, numbered=True, label=None, pos="center"):
    """Chapter opener: banner image, chapter number, title, optional subtitle (e.g. a name in the original script), lead paragraph."""
    if numbered:
        _ch[0] += 1; label = f"Chapter {NUMS[_ch[0]] if _ch[0] < len(NUMS) else _ch[0]}"
    toc.append((1, re.sub(r"<[^>]+>", "", title), aid, label or ""))
    src, n = use(key, caption) if key else (None, 0)
    banner = (f'<div class="banner"><img src="{src}" alt="" style="object-position:{pos}"><p class="bcap"><span class="fn">{n}</span> {caption}</p></div>') if src else ""
    return (f'<section class="chapter">{banner}{mark(aid)}'
            f'{"<p class=chnum>" + label + "</p>" if label else ""}<h2 class="ch">{title}</h2>'
            f'{"<p class=sub>" + sub + "</p>" if sub else ""}'
            f'{"<p class=lead>" + lead + "</p>" if lead else ""}')

def plain(aid, title, label=None, lead=None, cls="", level=1):
    """A section that starts on a new page without a banner image."""
    toc.append((level, re.sub(r"<[^>]+>", "", title), aid, label or ""))
    return (f'<section class="chapter {cls}">{mark(aid)}{"<p class=chnum>" + label + "</p>" if label else ""}'
            f'<h2 class="ch">{title}</h2>{"<p class=lead>" + lead + "</p>" if lead else ""}')

END = "</section>"

def pull(text, source=""):
    return f'<blockquote class="pull"><p>{text}</p>{"<cite>" + source + "</cite>" if source else ""}</blockquote>'

def callout(title, body):
    return f'<div class="callout"><b>{title}</b> {body}</div>'

def facts(rows):
    return '<table class="facts">' + "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows if v) + "</table>"

def profile(aid, role, name, native, dates, rows, story, docs, portrait=None):
    """One person's one-page profile: header band, facts table (with an optional real photograph), life story, document thumbnails."""
    toc.append((2, re.sub(r"<[^>]+>", "", name), aid, role))
    nat = ""
    if native:
        rtl = bool(re.search(r"[֐-ۿ]", native))
        nat = f'<p class="pnative{" rtl" if rtl else ""}"{" dir=rtl" if rtl else ""}>{native}</p>'
    band = (f'<div class="pband">{mark(aid)}<p class="prole">{role}</p><h2>{name}</h2>{nat}<p class="pdates">{dates}</p></div>')
    d = ""
    if docs:
        d = f'<div class="docs"><h3>The documents</h3><div class="thumbs n{len(docs)}">' + "".join(fig(k, c, "thumb") for k, c in docs) + "</div></div>"
    ft = facts(rows)
    if portrait:
        ft = f'<div class="pwrap"><div class="pfacts">{ft}</div>{fig(portrait[0], portrait[1], "portrait")}</div>'
    return f'<section class="chapter profile">{band}{ft}<h3>Life story</h3>{story}{d}</section>'

def gdoc(key, title, caption, rows=None, summary="", shape="side"):
    """Document gallery entry: the scan at readable size with a plain transcription beside or below it.
    shape: side (scan left, text right), wide (scan full width, text below), card (narrow centred scan)."""
    src, n = use(key, caption)
    if not src: return fig(key, caption)
    t = ""
    if rows:
        t = '<table class="trans">' + "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows) + "</table>"
    body = f'<div class="gtext"><h4><span class="fn">{n}</span> {title}</h4>{"<p>" + summary + "</p>" if summary else ""}{t}</div>'
    return f'<div class="gdoc {shape}"><div class="gimg"><img src="{src}" alt=""></div>{body}</div>'
