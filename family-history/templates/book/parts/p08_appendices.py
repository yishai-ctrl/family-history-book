# Appendices: evidence (data/evidence.json), open questions and what the family can add (data/questions.json),
# requests filed and records to request (data/requests.json), picture credits, colophon.
#   evidence.json:  [{"group": "Old-country registers", "rows": [{"record": "...", "ref": "URL or archive ref", "says": "...", "label": "doc"}]}]
#   questions.json: {"open": [{"q": "...", "detail": "...", "settle": "what would settle it"}], "family": [{"q": "...", "unlock": "..."}]}
#   requests.json:  {"filed": [{"date": "...", "to": "...", "what": "...", "status": "..."}],
#                    "to_request": [{"what": "...", "where": "...", "cost": "...", "settles": "..."}], "still_to_search": ["..."]}
from lib import *

def build():
    o = []
    ev = load("evidence.json", [])
    if ev:
        o.append(plain("evidence", "The evidence", label="Appendix A", lead="Every record this book rests on, with its source."))
        rows = []
        for g in ev:
            rows.append(f'<tr class="grp"><td colspan="2">{g["group"]}</td></tr>')
            for r in g["rows"]:
                rows.append(f'<tr><td><b>{r["record"]}</b><br><span class="url">{esc(r.get("ref", ""))}</span></td><td>{r["says"]} {lab(r.get("label"))}</td></tr>')
        o.append(f'<table class="evidence">{"".join(rows)}</table>' + END)
    q = load("questions.json", {})
    if q.get("open"):
        o.append(plain("open", "Open questions", label="Appendix B", lead="Where the records disagree or fall silent. Nothing here is settled by guessing."))
        for i, x in enumerate(q["open"], 1):
            o.append(f'<div class="q"><h4>{i}. {x["q"]}</h4><p>{x.get("detail", "")}</p>'
                     f'{"<p class=small>What would settle it: " + x["settle"] + "</p>" if x.get("settle") else ""}</div>')
        o.append(END)
    if q.get("family"):
        o.append(plain("family", "What the family can add", label="Appendix C", lead="Archives can only go so far. Many open questions can be answered at a kitchen table."))
        o.append("<ul>" + "".join(f'<li><b>{x["q"]}</b>{" " + x["unlock"] if x.get("unlock") else ""}</li>' for x in q["family"]) + "</ul>" + END)
    rq = load("requests.json", {})
    if rq:
        o.append(plain("requests", "Requests filed, and records to request", label="Appendix D"))
        if rq.get("filed"):
            o.append("<h3>Already filed</h3>" + '<table class="cards"><tr><th>Date</th><th>To</th><th>What</th><th>Status</th></tr>' +
                     "".join(f'<tr><td>{r["date"]}</td><td>{r["to"]}</td><td>{r["what"]}</td><td>{r.get("status", "")}</td></tr>' for r in rq["filed"]) + "</table>")
        if rq.get("to_request"):
            o.append("<h3>Records to request</h3><ol>" + "".join(
                f'<li><b>{r["what"]}</b> {r.get("where", "")}. {("Cost: " + r["cost"] + ". ") if r.get("cost") else ""}{r.get("settles", "")}</li>' for r in rq["to_request"]) + "</ol>")
        if rq.get("still_to_search"):
            o.append("<h3>Still to search</h3><ul>" + "".join(f"<li>{s}</li>" for s in rq["still_to_search"]) + "</ul>")
        o.append(END)
    o.append(plain("credits", "Picture credits", label="Appendix E", lead="Every image, with its source and licence. Images are reproduced for private family use."))
    o.append('<ol class="credits">' + "".join(
        f'<li><span class="fn">{i}</span> {cap}<br><span class="small">{cr}</span>{("<br><span class=url>" + esc(u) + "</span>") if u else ""}</li>'
        for i, (cap, cr, u) in enumerate(credits, 1)) + "</ol>")
    o.append(f'<div class="colophon"><p class="small">{esc(BOOK.get("title", ""))}<br>Edition @@VERSION@@ · @@VERSION_DATE@@<br>'
             f'{BOOK.get("colophon", "Prepared privately for the family. Not for publication.")}</p></div>' + END)
    return o
