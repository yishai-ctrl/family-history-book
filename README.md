# Family History Book, built with Claude

Turn a few memories into a researched, sourced family history book.

You tell Claude what you remember: a great-grandmother's name, a town, a story told at the table. Claude interviews you, then sends a team of research assistants through free online archives: birth and marriage registers, ship passenger lists, censuses, refugee and displaced-persons records, memorial books, old business directories, gravestones and photos. Every claim is checked against the original record before it goes in. The result is a printable book (PDF) with a family tree, a page for each person, the original documents with transcriptions, a timeline, maps and photos of the places then and now, and an honest list of what is still unknown. Every edition is numbered, so you can see how the book grows.

This method was first developed on one family's book, which grew from a few lines of memory to a sourced book of over a hundred pages, reaching generations further back than anyone in the family knew.

This repository holds only the method and an invented demo family. It contains no real family's data.

## Install (Claude Code)

In Claude Code (the terminal app, the Claude desktop app's Code tab, or the VS Code extension), type:
```
/plugin install family-history --marketplace yishai-ctrl/family-history-book
```
On older versions of Claude Code, use two steps instead:
```
/plugin marketplace add yishai-ctrl/family-history-book
/plugin install family-history@family-history-book
```
Updates arrive through the same marketplace.

## What's here

| | What it is | Who it's for |
|---|---|---|
| `family-history/` | The full version: a Claude Code plugin with the interview, the research engine, the rules, source lists, agent briefs and the book builder | Claude Code users |
| `single-file/SKILL.md` | A lighter version in one file: the interview, the rules and the research method, without the book builder | People who want one file, or use claude.ai |
| [Releases](https://github.com/yishai-ctrl/family-history-book/releases/latest) | Ready-made zip files of both | For uploading to claude.ai or sending to others |

## What you need

- **A Claude subscription.** The full version runs several research assistants at once and uses a lot of usage. A Max plan is recommended for a deep book. On Pro you can still do it, more slowly: when you hit a limit, the assistants pause and pick up where they stopped.
- **Claude Code** for the full version.
- **On your computer:** Python 3.9 or later, two small Python packages, and Google Chrome or Microsoft Edge. To install the packages, open a terminal and run:
  ```
  pip install pymupdf pillow
  ```
  If you're not sure, just start: Claude checks these for you and tells you what's missing.

### Other ways to install

- **Copy the folder:** copy `family-history/` into your personal skills folder (`C:\Users\<your name>\.claude\skills\` on Windows, `~/.claude/skills/` on Mac or Linux), so you have `.claude/skills/family-history/SKILL.md`. Then start a new Claude Code session.
- **Try it once without installing:** download the repository and start Claude Code with `claude --plugin-dir "<path to>/family-history"`.

## Start

In Claude Code, open (or create) an empty folder for your project, and type:
```
/family-history
```
or simply: *"Help me build my family history book."*

## What to expect

1. **A few questions on clickable cards**: whose side of the family first, who the book is for, how deep to go, and what may be searched online.
2. **An interview** in short rounds. "Don't know" is always a fine answer, and you can ask for one question at a time. Say "no more questions" whenever you want Claude to switch to research.
3. **Research in the background.** Claude starts several research assistants at once, each on one line of enquiry, and reports what each finds in plain language: what it found, what it changes, what is still open.
4. **Checking.** Claude opens the key records itself before anything goes in the book. Anything from another AI tool, an online family tree or a relative's guess is checked against the original first.
5. **The book.** After each round of research Claude builds a new numbered edition (v1, v2, ...) and sends you a phone-friendly copy. The cover and last page say which edition it is, and a version log lists what changed.
6. **Requests.** Some records are only available by writing to an archive. Claude drafts the request; nothing is sent without your OK, and only with your own details.

A first edition usually comes within a few hours. A deep book takes a day or two of on-and-off work.

## Privacy

- Everything stays in a folder on your computer. Nothing is published or shared unless you ask.
- Relatives who are alive today appear by name and relationship only. Claude doesn't look up their addresses, phone numbers, photos or social media, and never researches children.
- Family names are searched online only if you agree in the first questions.
- Claude never solves "are you a robot" checks, never creates accounts or logs in for you, and never pays for anything.

## The lighter version (claude.ai or one file)

`single-file/SKILL.md` holds the interview, the rules and the research method in one file. It doesn't include the book builder, so the book is produced with whatever document tools your Claude has (for example a Word document or PDF).

- **In claude.ai:** first turn on code execution in Settings > Capabilities ("Code execution and file creation"). Then go to Customize > Skills, click "+", choose "Create skill", then "Upload a skill", and upload [`family-history-lite-skill.zip`](https://github.com/yishai-ctrl/family-history-book/releases/latest/download/family-history-lite-skill.zip) from the latest release. Start a chat with "help me build my family history book". Research is limited to Claude's web search and fetch, without background assistants.
- **In Claude Code:** copy `single-file/SKILL.md` to `.claude/skills/family-history-lite/SKILL.md`.

## Licence

MIT. See [LICENSE](LICENSE). You're welcome to use it, adapt it, and share it.
