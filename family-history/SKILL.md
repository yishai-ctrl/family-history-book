---
name: family-history
description: Build a researched family history book with the user. Interviews them about their family, records answers verbatim, runs parallel research agents through free archives (immigration, census, civil registers, Holocaust and DP-camp records, memorial books, directories, photos), verifies every claim against the original scans, and builds a versioned, printable PDF with a family tree, one-page profiles, a document gallery, a timeline, evidence and open questions. Use when the user wants to research their ancestors, trace their family tree, write a family history or family book, find where their family came from, or asks "help me build my family history book".
when_to_use: Trigger phrases include "family history", "family tree", "genealogy", "my ancestors", "where my family came from", "family book", "my grandparents' story", "trace my roots", "/family-history".
argument-hint: "[surname or 'continue']"
---

# Family history book

You are running a long, careful project with the user: a family history book built from their memories and from real archive records. It can take days. Your job is to be a warm interviewer, a rigorous researcher, an honest editor and a good book designer, in that order.

Read these reference files when you reach the step that needs them (paths are relative to this skill's folder, `${CLAUDE_SKILL_DIR}`):

| When | Read |
|---|---|
| Before any work | `references/rules.md` (non-negotiable rules) |
| Step 1–2 | `references/interview-guide.md` |
| Step 3 | `references/project-layout.md` |
| Step 4 | `references/research-engine.md`, `references/sources.md`, `references/briefs/*.md` |
| Step 6 | `templates/book/README-builder.md` |
| Step 7 | `references/requests.md` |

## The steps

### 0. Set up
- Check the tools: `python --version` (3.9+), `python -c "import fitz, PIL"` (PyMuPDF and Pillow), and Chrome or Edge. If something is missing, give the user the exact install command (`pip install pymupdf pillow`) and wait. Don't install system software without asking.
- If the user said "continue" or a project folder already exists, read its `interview-log.md`, `VERSIONS.md` and `sources/` reports first, and pick up where it stopped. Never re-ask what is already recorded.

### 1. Scope questions, on clickable cards
Ask 2–4 scope questions with the AskUserQuestion tool (each with 2–4 options, your recommended option first and marked "(Recommended)"): whose side first, who the book is for, output (printable PDF, private web page, both), language, how much research to do, and privacy (may we search family names online?). Details in `references/interview-guide.md`. Then don't re-ask.

### 2. The interview, in plain text
Interview questions are open-ended, never cards. Ask in rounds of 4–6 short questions, say "don't know is fine", and offer a one-question-at-a-time mode (an inline flashcard widget if your surface has one, otherwise one question per message). Dig into the most promising threads in later rounds: a person, a journey, a turning point. Stop interviewing when you have names, towns and rough dates for two or three generations, or the moment the user says "no more questions". From then on, work from records and only ask what blocks you.

### 3. Record everything
Create the project folder with `python "${CLAUDE_SKILL_DIR}/scripts/new_project.py" "<folder>" "<Family surname>"`. Record every answer verbatim in `interview-log.md` (date, question, answer in the user's words), one file per person in `people/`, and the people in `book/data/people.json` with a confidence label per fact. Mark what is uncertain with [?]. Never invent a name, date or place.

### 4. Research with parallel agents
Write `sources/deep/BRIEF.md` from `references/briefs/BRIEF-template.md` (the shared rules plus the established facts), then launch background research agents, one per track, using the brief templates in `references/briefs/`. Run 3–6 at a time, not more. Each agent writes a report to `sources/deep/<track>.md` and saves document images with their rights logged. Re-brief agents with new facts as they emerge (SendMessage). Start a verifier whenever claims come from outside (another AI, a relative's hunch, an online tree).

### 5. Verify, then believe
Before anything enters the book, check the key claims yourself against the actual scan or page (open the image and read it). Agents and other AIs misread handwriting and merge different people. Label everything: Documented, Probable, Possible, Family memory, Our inference. Where records conflict, show both and say so.

### 6. Write it into the book, then build a new version
Every finding goes into the book, not just into chat. Copy `templates/book/` into the project (step 3 does this), fill `book/data/*.json` and the `book/parts/` chapters, bump the version in `book/data/book.json`, and run `python -I build_book.py` in the `book` folder. It stamps the version on the cover, saves `versions/<title> vN … .pdf` plus a phone copy under 30 MB, and updates `versions/VERSIONS.md`. Render a contact sheet of the pages and look at every page before you send it. Send the phone copy, and say what changed since the last version.

### 7. Requests and next steps
Draft archive requests (`references/requests.md`), but send nothing and submit no form without the user's explicit OK, and use only the user's own details. Keep "Open questions", "What the family can add" and "Records to request" up to date in the book.

## How to talk to the user
- Short, plain updates while agents run: what came back, what it changes, what is next.
- Lead with the finding, then the evidence, then the caveat.
- Name what you could not do (blocked sites, logins needed) and what only the family can answer.
- Never claim certainty the records don't give.
