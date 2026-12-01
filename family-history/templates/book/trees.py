# Family tree drawn automatically from data/people.json, as SVG so it prints sharply.
#
# Each person needs: id, name, gen (1 = oldest generation shown). Optional: native (name in the original
# script), lines (up to 4 short lines of facts), conf (doc/prob/poss/fam: how sure the person is),
# side ("main", "other" for an in-law family, "direct" for the reader's own line), living (true/false),
# parents ([ids]), parent_conf (doc/prob/poss: how sure the link to the parents is), spouses ([ids]).
#
# Layout: couples sit side by side; children are centred under their parents. A couple's spouse who has
# parents of their own (an in-law family) gets a second, dashed or solid line from those parents.
# For families of more than about 30 people, draw several trees: main_tree(root_ids=[...]) for each branch.
import re, textwrap
from lib import load, esc

BOXW, GAPC, GAPU, ROWGAP = 150, 22, 26, 40
STYLE = """
.b{fill:#fbf7ee;stroke:#7a2e1f;stroke-width:1.3}
.p{fill:#fffdf8;stroke:#a08f74;stroke-width:1.1;stroke-dasharray:5 4}
.y{fill:#f3e6cf;stroke:#7a2e1f;stroke-width:1.9}
.s{fill:#f1f4ee;stroke:#4f6b4a;stroke-width:1.3}
.n{font-size:12.6px;font-weight:600;fill:#2b2118;text-anchor:middle}
.h{font-family:'Frank Ruhl Libre','Noto Serif',serif;font-size:12px;fill:#5a2216;text-anchor:middle}
.d{font-size:9.9px;fill:#5e5246;text-anchor:middle;font-style:italic}
.l{stroke:#7a2e1f;stroke-width:1.2;fill:none}
.lp{stroke:#a08f74;stroke-width:1.1;stroke-dasharray:5 4;fill:none}
.g{font-size:8.6px;fill:#9a8b77;letter-spacing:1.4px}
.m{font-size:13px;fill:#7a2e1f;text-anchor:middle}
.k{font-size:9.6px;fill:#5e5246}
"""

def _cls(p):
    if p.get("conf") in ("prob", "poss"): return "p"
    if p.get("side") == "direct": return "y"
    if p.get("side") == "other": return "s"
    return "b"

def _lines(p):
    out = []
    for ln in p.get("lines", [])[:4]:
        out.extend(textwrap.wrap(ln, 30) or [""])
    return out[:5]

def _box_h(p):
    return 22 + (14 if p.get("native") else 0) + 11.6 * len(_lines(p)) + 6

def _box(x, y, h, p):
    cx = x + BOXW / 2
    o = [f'<rect class="{_cls(p)}" x="{x:.1f}" y="{y:.1f}" width="{BOXW}" height="{h:.1f}" rx="5"/>']
    ty = y + 16
    o.append(f'<text class="n" x="{cx:.1f}" y="{ty:.1f}">{esc(p["name"])}</text>')
    if p.get("native"):
        ty += 14
        rtl = ' direction="rtl" unicode-bidi="embed"' if re.search(r"[֐-ۿ]", p["native"]) else ""
        o.append(f'<text class="h" x="{cx:.1f}" y="{ty:.1f}"{rtl}>{esc(p["native"])}</text>')
    for ln in _lines(p):
        ty += 11.6
        o.append(f'<text class="d" x="{cx:.1f}" y="{ty:.1f}">{esc(ln)}</text>')
    return "".join(o)

def main_tree(root_ids=None, title_note=""):
    data = load("people.json", {"people": []})
    people = {p["id"]: p for p in data["people"]}
    if not people:
        return '<p class="missing">[No people yet: add them to data/people.json]</p>'

    # 1. Units: a person and their spouses in the same generation, kept in data order.
    unit_of, units = {}, []
    for p in data["people"]:
        if p["id"] in unit_of: continue
        members = [p["id"]] + [s for s in p.get("spouses", []) if s in people and s not in unit_of
                               and people[s]["gen"] == p["gen"]]
        u = {"members": members, "gen": p["gen"], "children": [], "parent": None}
        for m in members: unit_of[m] = len(units)
        units.append(u)

    # 2. Each unit hangs under the unit of the first member who has parents in the data.
    extra_links = []   # (parent unit, child id, conf) for in-law parents drawn as a second line
    for i, u in enumerate(units):
        for m in u["members"]:
            par = [q for q in people[m].get("parents", []) if q in unit_of]
            if not par: continue
            pu = unit_of[par[0]]
            if u["parent"] is None:
                u["parent"] = pu; units[pu]["children"].append(i)
            elif pu != u["parent"]:
                extra_links.append((pu, m, people[m].get("parent_conf", "doc")))

    # 3. Which subtrees to draw.
    if root_ids:
        roots = list(dict.fromkeys(unit_of[r] for r in root_ids if r in unit_of))
    else:
        roots = [i for i, u in enumerate(units) if u["parent"] is None]

    def uw(i): return len(units[i]["members"]) * BOXW + (len(units[i]["members"]) - 1) * GAPC
    width = {}
    def sub_w(i):
        kids = units[i]["children"]
        w = max(uw(i), sum(sub_w(k) for k in kids) + GAPU * (len(kids) - 1) if kids else 0)
        width[i] = w; return w
    total = sum(sub_w(r) for r in roots) + GAPU * (len(roots) - 1)

    # 4. Row heights per generation.
    gens = sorted({units[i]["gen"] for i in width})
    rowh = {g: max(_box_h(people[m]) for i in width if units[i]["gen"] == g for m in units[i]["members"]) for g in gens}
    y_of, y = {}, 14
    for g in gens:
        y_of[g] = y; y += rowh[g] + ROWGAP

    # 5. Place units: each subtree centred in its span.
    x_of = {}
    def place(i, left):
        x_of[i] = left + (width[i] - uw(i)) / 2
        kids = units[i]["children"]
        if kids:
            kw = sum(width[k] for k in kids) + GAPU * (len(kids) - 1)
            cx = left + (width[i] - kw) / 2
            for k in kids:
                place(k, cx); cx += width[k] + GAPU
    left = 60
    for r in roots:
        place(r, left); left += width[r] + GAPU

    # 6. Draw.
    o = []
    box_pos = {}
    for i in x_of:
        u = units[i]; yy = y_of[u["gen"]]
        for j, m in enumerate(u["members"]):
            bx = x_of[i] + j * (BOXW + GAPC)
            box_pos[m] = (bx, yy)
            o.append(_box(bx, yy, rowh[u["gen"]], people[m]))
            if j:
                o.append(f'<text class="m" x="{bx - GAPC / 2:.1f}" y="{yy + rowh[u["gen"]] / 2 + 4:.1f}">∞</text>')
    for i in x_of:
        u = units[i]
        kids = [k for k in u["children"] if k in x_of]
        if not kids: continue
        g = u["gen"]; top = y_of[g] + rowh[g]; px = x_of[i] + uw(i) / 2
        bar = top + ROWGAP / 2
        for k in kids:
            child = next(m for m in units[k]["members"] if any(q in u["members"] for q in people[m].get("parents", [])))
            cx = box_pos[child][0] + BOXW / 2
            cls = "lp" if people[child].get("parent_conf") in ("prob", "poss") else "l"
            o.append(f'<path class="{cls}" d="M{px:.1f} {top:.1f} V{bar:.1f} H{cx:.1f} V{box_pos[child][1]:.1f}"/>')
    for pu, child, conf in extra_links:
        if pu not in x_of or child not in box_pos: continue
        g = units[pu]["gen"]; top = y_of[g] + rowh[g]; px = x_of[pu] + uw(pu) / 2
        cx = box_pos[child][0] + BOXW / 2; bar = top + ROWGAP / 2 + 6
        cls = "lp" if conf in ("prob", "poss") else "l"
        o.append(f'<path class="{cls}" d="M{px:.1f} {top:.1f} V{bar:.1f} H{cx:.1f} V{box_pos[child][1]:.1f}"/>')
    for g in gens:
        o.append(f'<text class="g" x="2" y="{y_of[g] + 12}">GEN. {g}</text>')

    # key
    ky = y + 4
    o.append(f'<rect class="b" x="60" y="{ky}" width="26" height="14" rx="3"/><text class="k" x="92" y="{ky + 11}">documented or family memory</text>')
    o.append(f'<rect class="s" x="270" y="{ky}" width="26" height="14" rx="3"/><text class="k" x="302" y="{ky + 11}">in-law family</text>')
    o.append(f'<rect class="y" x="410" y="{ky}" width="26" height="14" rx="3"/><text class="k" x="442" y="{ky + 11}">direct line today</text>')
    o.append(f'<rect class="p" x="60" y="{ky + 22}" width="26" height="14" rx="3"/><text class="k" x="92" y="{ky + 33}">dashed: a probable or possible link, not yet proven</text>')
    if title_note:
        o.append(f'<text class="k" x="60" y="{ky + 54}" style="font-style:italic">{esc(title_note)}</text>')
    W = max(total + 120, 600); H = ky + 64
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" font-family="EB Garamond, Georgia, serif">'
            f'<style>{STYLE}</style>{"".join(o)}</svg>')
