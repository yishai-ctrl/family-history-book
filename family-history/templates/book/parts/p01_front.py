# Front matter: cover, contents, "Before you begin", "How to read the labels".
# Text comes from data/book.json: title, subtitle, native_title, kicker, prepared_for, cover_image, cover_caption,
# intro_lead, intro_html, changes_html (what changed since the last edition), glossary [[term, definition]], spelling_html, privacy_html.
from lib import *

def build():
    B = BOOK; o = []
    src, n = use(B.get("cover_image", ""), B.get("cover_caption", "")) if B.get("cover_image") else (None, 0)
    img = (f'<div class="cover-img"><img src="{src}" alt=""></div><p class="cover-credit"><span class="fn">{n}</span> {B.get("cover_caption", "")}</p>') if src else ""
    native = f'<p class="native"{" dir=rtl" if B.get("native_rtl") else ""}>{B["native_title"]}</p>' if B.get("native_title") else ""
    o.append(f'''<section class="cover">{img}<div class="cover-text">
<p class="kicker">{B.get("kicker", "A family history")}</p><h1>{B.get("title_html", esc(B.get("title", "Family History")))}</h1>{native}
<p class="subtitle">{B.get("subtitle", "")}</p>
<p class="date">{B.get("prepared_for", "")}<br><em>Edition @@VERSION@@ · @@VERSION_DATE@@ · built from archive records and family memory</em></p>
</div></section>''')
    o.append('<section class="chapter"><h2 class="ch">Contents</h2><div class="toc">@@TOC@@</div></section>')

    toc.append((0, "Opening pages", "begin", ""))
    o.append(plain("begin", "Before you begin", lead=B.get("intro_lead", "")))
    o.append(B.get("intro_html", ""))
    if B.get("changes_html"):
        o.append(callout("What changed since the last edition.", B["changes_html"]))
    o.append(END)

    o.append(plain("labels", "How to read the labels", cls="nobreak",
                   lead="Every important statement in this book carries a small coloured label. It tells you where the statement comes from and how far to trust it."))
    o.append(f'''<table class="legend">
<tr><td>{D}</td><td>Written in a record we have seen, such as a register entry, an archive card, an official list or a printed book. The source is given in the evidence appendix.</td></tr>
<tr><td>{P}</td><td>The record very likely refers to our family, but doesn’t say so outright: for example the name, the age and the town all fit.</td></tr>
<tr><td>{X}</td><td>A record that might belong to our family. It fits, but other explanations are just as likely. Every suggested family link is Possible or Probable until the family confirms it.</td></tr>
<tr><td>{F}</td><td>What the family remembers and has passed down, in their own words.</td></tr>
<tr><td>{I}</td><td>Our reasoning from history and from the pattern of the records. It is not proof.</td></tr>
</table>''')
    if B.get("glossary"):
        o.append("<h3>A few words used often</h3><ul>" + "".join(f"<li><b>{t}.</b> {d}</li>" for t, d in B["glossary"]) + "</ul>")
    if B.get("spelling_html"):
        o.append("<h3>Names and spellings</h3>" + B["spelling_html"])
    o.append("<h3>Privacy</h3>" + B.get("privacy_html", "<p>Family members who are alive today appear by name and relationship only. No addresses, contact details or photographs of living people were looked up or printed.</p>"))
    o.append(END)
    return o
