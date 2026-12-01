# The research engine

The research is done by background agents (the Agent tool with `run_in_background: true`), one per track, all reading the same `sources/deep/BRIEF.md`. You stay the editor: you brief them, read their reports, check the key items yourself, re-brief them with new facts, and write the results into the book.

## How to run it

1. **Write BRIEF.md first** from `briefs/BRIEF-template.md`: the rules plus every established fact (names, dates, places, record numbers), and the list of living people.
2. **Pick 3–6 tracks** for the first wave from the table below. Don't start more than about six at once: each costs a lot of usage, and they compete for the same websites.
3. **Launch each** with its brief template from `briefs/`, filled in with the family's specifics. Tell each where to write (`sources/deep/<track>.md`, `sources/deep/img/<track>/`).
4. **While they run**, give the user short updates. When a report lands: read it, open the 2–3 most important images yourself and check them, then tell the user what it found, what it changes, and what is still open.
5. **Feed findings across agents**: if one agent finds a new name or place, send it to the agents still running (SendMessage) so they search for it too.
6. **Second wave**: a gap auditor (`briefs/gap-audit.md`) reads everything and the current book, lists what is thin, conflicting or outdated, and does the deeper work. Then a targeted wave on what it found.
7. **Outside claims** (another AI tool, an online tree, a cousin's notes): save them to `sources/external/`, then run `briefs/verifier.md` before any of it goes in the book.
8. **The editor**: when a wave is done, an editor agent (or you) writes everything into the book and builds a new version (`briefs/book-editor.md`). Give it the list of reports and the specific changes; it must look at every changed page.
9. **If agents stop** (usage limit, crash), their work so far is saved. Resume them with SendMessage instead of starting new ones.

## Tracks

| Track | Brief | When to run |
|---|---|---|
| Records and genealogy indexes (births, marriages, deaths in the old country) | `records.md` | Always, once towns are known |
| Place history and surname origin | `place-and-surname.md` | Always |
| Ship, immigration, naturalization | `voyage.md` | Any migration |
| War years: military, Holocaust, deportations, refugee and DP camps | `war-years.md` | Anyone in Europe 1914–1950, or other conflicts |
| Native-language sources (memorial books, newspapers, religious books) | `native-language.md` | Always for non-English-speaking origins |
| Records in the new country (census, directories, phone books, death indexes, graves, tax photos of houses) | `new-country.md` | Always |
| Recent generations from public indexes (names and relationships only) | `recent-generations.md` | When the user wants the tree filled in toward today |
| Photos of the people, their streets and houses | `photos.md` | After the first wave, when names and addresses are known |
| Going further back (1700s–1800s: cadastres, censuses, tax lists, parish registers) | `further-back.md` | After the first wave |
| Gap audit and deeper research | `gap-audit.md` | After each wave |
| Verifier for outside claims | `verifier.md` | Whenever outside claims arrive |
| Book editor | `book-editor.md` | After each wave |

## Realistic expectations to share with the user

- **Most of the breakthroughs come from a few big databases** that are free and name-searchable (for example refugee and displaced-persons registration cards, aid organisations' index cards, national archives' citizenship files, city memorial biographies). The sources reference lists the big ones by region.
- **Many sites block automated visitors.** Agents will report them; the user can search those by hand in minutes. List them in the book's "still to search".
- **Some records need a written request** (an archive's case file, an immigration file, a civil certificate). Draft it; the user sends it or approves it. Replies take a week to a year.
- **How far back you can go** depends on the country. Jewish families in the Austrian and Russian empires took fixed surnames around 1787–1830, so lines rarely go further than that by surname; property and tax records sometimes go a generation further. Catholic and Protestant parish registers often reach the 1600s–1700s. Say plainly where each line stops and why.
