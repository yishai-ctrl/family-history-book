# One page per person, generated from data/people.json. A person gets a profile page when they have a "profile" entry:
#   "profile": {"role": "Great-grandmother", "dates": "1880 Oldtown – 1950 New City",
#               "rows": [["Born", "4 March 1880, Oldtown <tag>"], ...],     (use the label words in brackets, see below)
#               "story": "<p>...</p>", "docs": [["image-key", "caption"], ...], "portrait": ["image-key", "caption"]}
# In rows and story you can write [doc] [prob] [poss] [fam] [inf]: they become labels.
# Living people get no profile page: they appear on "The living generations" page by name and relationship only.
import re
from lib import *

def _labels(s):
    return re.sub(r"\[(doc|prob|poss|fam|inf)\]", lambda m: tag(m.group(1)), s or "")

def build():
    data = load("people.json", {"people": []})
    o = [part("p3", "Part three", "The people", "One page for each person: what the records say, a short life story, and the documents that name them.")]
    for p in data["people"]:
        pr = p.get("profile")
        if p.get("living") or not pr: continue
        rows = [[k, _labels(v)] for k, v in pr.get("rows", [])]
        o.append(profile(f"pr-{p['id']}", pr.get("role", ""), esc(p["name"]), p.get("native", ""), pr.get("dates", ""),
                         rows, _labels(pr.get("story", "")), [tuple(d) for d in pr.get("docs", [])],
                         portrait=tuple(pr["portrait"]) if pr.get("portrait") else None))
    living = [p for p in data["people"] if p.get("living")]
    if living:
        o.append(plain("living", "The living generations", lead="Names and relationships only."))
        o.append('<div class="living">' + "".join(
            f'<div class="lv"><p class="rl">{esc(p.get("relation", ""))}</p><h4>{esc(p["name"])}</h4>'
            f'<p>{_labels(p.get("note", ""))}</p></div>' for p in living) + "</div>" + END)
    return o
