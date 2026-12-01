# Creates a new family history project folder from the templates.
#
#   python new_project.py "<project folder>" "<Family surname>"           a real project (empty data)
#   python new_project.py "<project folder>" "<Family surname>" --demo    a project with the invented demo family, to test the builder
import os, sys, json, shutil, datetime

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TPL = os.path.join(SKILL, "templates")

def main():
    if len(sys.argv) < 3:
        sys.exit('usage: python new_project.py "<project folder>" "<Family surname>" [--demo]')
    root, surname, demo = os.path.abspath(sys.argv[1]), sys.argv[2], "--demo" in sys.argv
    if os.path.exists(os.path.join(root, "book", "build_book.py")):
        sys.exit(f"{root} already has a book: not overwriting. Continue the existing project instead.")
    for d in ["people", "sources/deep/img", "sources/external", "book"]:
        os.makedirs(os.path.join(root, d), exist_ok=True)
    shutil.copytree(os.path.join(TPL, "book"), os.path.join(root, "book"), dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pdf", "pages.json", "book.html", "proof", "versions", "local.json"))
    today = datetime.date.today().strftime("%d %B %Y")
    files = {
        "README.md": f"# {surname} family history\n\nInterview notes, research reports and the book.\n\n- `interview-log.md`: every question and answer, verbatim\n- `people/`: one file per person\n- `sources/deep/`: research reports and document images (BRIEF.md has the rules for research agents)\n- `sources/external/`: material from outside, unverified until checked\n- `sources/requests.md`: archive requests and replies\n- `book/`: the book. Rebuild with `python -I build_book.py` in that folder; every version is kept in `book/versions/`\n",
        "interview-log.md": f"# Interview log: {surname} family\n\nAnswers recorded in the family's own words. Uncertain items marked [?]. Nothing invented.\n",
        "sources/requests.md": "# Archive requests\n\n| Date | Archive | Reference | What | Sent how | Expected | Reply |\n|---|---|---|---|---|---|---|\n",
    }
    for rel, text in files.items():
        p = os.path.join(root, rel)
        if not os.path.exists(p):
            open(p, "w", encoding="utf-8").write(text)
    brief = os.path.join(root, "sources", "deep", "BRIEF.md")
    if not os.path.exists(brief):
        t = open(os.path.join(SKILL, "references", "briefs", "BRIEF-template.md"), encoding="utf-8").read()
        open(brief, "w", encoding="utf-8").write(t.replace("{{FAMILY}}", surname).replace("{{PROJECT_DIR}}", root))
    if not demo:
        data = os.path.join(root, "book", "data")
        book = {"title": f"The {surname} Family", "title_html": f"The {surname}<br>Family", "file_name": f"{surname} Family Book",
                "kicker": "A family history", "subtitle": "", "prepared_for": "", "footer": f"The {surname} family",
                "lang": "en", "version": "v1", "version_date": today, "version_note": "First draft",
                "intro_lead": "", "intro_html": "", "glossary": [], "style": {"no_em_dash": False}}
        starters = {"book.json": book, "people.json": {"people": []}, "timeline.json": [], "places.json": [], "gallery.json": [],
                    "evidence.json": [], "questions.json": {"open": [], "family": []},
                    "requests.json": {"filed": [], "to_request": [], "still_to_search": []}, "images.json": {}}
        for name, obj in starters.items():
            json.dump(obj, open(os.path.join(data, name), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        open(os.path.join(root, "book", "parts", "p03_chapters.py"), "w", encoding="utf-8").write(
            "# The story chapters: one per person, place or turning point. See the template's demo chapters for the pattern.\n"
            "from lib import *\n\ndef build():\n    o = [part(\"p2\", \"Part two\", \"The story\", \"\")]\n"
            "    o.append(chapter(\"ch-1\", \"Where the family came from\", lead=\"(First chapter to be written.)\"))\n"
            "    o.append(\"<p>(Text to come.)</p>\" + END)\n    return o\n")
    print(f"project ready: {root}")
    print("next: record the interview in interview-log.md and people/, fill book/data/*.json, then in book/: python -I prepare_images.py && python -I build_book.py")

if __name__ == "__main__":
    main()
