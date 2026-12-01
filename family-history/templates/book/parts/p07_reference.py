# Reference pages: timeline (data/timeline.json), places then and now (data/places.json), document gallery (data/gallery.json).
#   timeline.json: [{"era": "In the old country"}, {"when": "1880", "what": "Anna born in Oldtown.", "label": "doc"}, ...]
#   places.json:   [{"title": "Oldtown", "items": [["image-key", "caption"], ["image-key", "caption"]]}, ...]
#   gallery.json:  [{"key": "image-key", "title": "...", "caption": "...", "summary": "...", "rows": [["Name", "..."]], "shape": "side"}, ...]
from lib import *

def build():
    o = [part("p4", "Part four", "Reference", "The timeline, the places then and now, and every family document with a transcription.")]
    tl = load("timeline.json", [])
    if tl:
        rows = []
        for r in tl:
            if "era" in r: rows.append(f'<tr class="era"><td colspan="2">{r["era"]}</td></tr>')
            else: rows.append(f'<tr><td class="yr">{r["when"]}</td><td>{r["what"]} {lab(r.get("label"))}</td></tr>')
        o.append(plain("timeline", "Timeline") + f'<table class="timeline">{"".join(rows)}</table>' + END)
    places = load("places.json", [])
    if places:
        o.append(plain("places", "Places, then and now", cls="places"))
        for pl in places:
            o.append(f"<h3>{pl['title']}</h3>")
            items = [fig(k, c) for k, c in pl.get("items", [])]
            for i in range(0, len(items), 2):
                o.append(pair(*items[i:i + 2]) if i + 1 < len(items) else items[i])
        o.append(END)
    gal = load("gallery.json", [])
    if gal:
        o.append(plain("gallery", "Document gallery", lead="Every family document found so far, with a plain transcription."))
        for g in gal:
            o.append(gdoc(g["key"], g["title"], g.get("caption", g["title"]), g.get("rows"), g.get("summary", ""), g.get("shape", "side")))
        o.append(END)
    return o
