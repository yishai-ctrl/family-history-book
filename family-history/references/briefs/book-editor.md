# Track: book editor (build the next version)

You are the editor and typesetter. Read book/README-builder.md and the builder files (build_book.py, lib.py, trees.py, book.css, data/*.json, parts/*.py), sources/deep/BRIEF.md, and these new reports: {{REPORTS}}.

1. Bump the version in book/data/book.json (version, version_date, version_note).
2. Write every new finding into the book: the relevant chapter text, people.json (and so the tree and profiles), timeline.json, evidence.json, places.json, gallery.json, questions.json, requests.json. Keep the labels. Correct statements the new evidence overturns, and say so in the "What changed" box of the front matter.
3. Add new images through data/images.json (source path, credit, licence) and run prepare_images.py.
4. Build: python -I build_book.py. Then render a contact sheet of every page (python -I build_book.py --sheets) and look at every page. Fix: whole-book shrinking (a too-wide element), cut-off images, half-empty pages, broken right-to-left text, orphaned headings. Repeat until clean.
5. Writing rules: plain, warm language for a general family reader; define terms on first use; never invent; every fact keeps its label or source; living people by name and relationship only.
Report: page count, what changed, what you couldn't fit, and any conflicts you couldn't resolve.
