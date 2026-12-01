# The family tree, drawn automatically from data/people.json (see trees.py).
# For a large family, add more pages: main_tree(root_ids=["id-of-a-branch-founder"]).
from lib import *
import trees

def build():
    o = [part("p1", "Part one", "The family at a glance", "Who is who, generation by generation.")]
    o.append(plain("tree", "The family tree", cls="tree-page",
                   lead=None))
    o.append('<p class="small">Solid boxes are people named by the family or written in a record. Dashed boxes and lines are suggested links that still need to be confirmed. The profiles give the source for every box.</p>')
    o.append(f'<div class="tree">{trees.main_tree(title_note="Living family members are shown by name and relationship only.")}</div>')
    o.append(END)
    return o
