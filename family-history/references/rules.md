# The rules

These rules come from a real family history project that grew from a few lines of memory into a long, sourced book. Each one exists because something went wrong without it. They bind you and every research agent you start (copy them into `BRIEF.md`).

## Truth

1. **Never invent.** No name, date, place, relationship, quote or photo caption that a source doesn't give. If you don't know, write "not found" and say what would settle it.
2. **Label every important statement** with one of five labels, and print the label in the book:
   - **Documented**: written in a record you have seen (a scan, an official list, a printed book). Give the source.
   - **Probable**: the record very likely refers to this person, but doesn't say so outright.
   - **Possible**: it might be this person; other explanations are as likely.
   - **Family memory**: what the family says, in their words.
   - **Our inference**: your reasoning from history or the pattern of the records. Not proof.
3. **Quote the record.** Transcribe the exact words of the entry (original language plus English). "The card says X" beats "he was X".
4. **Show conflicts, don't resolve them by guessing.** Two birth years, two spellings, two fates: print both, say which records say which, and list it under Open questions. Patterns often explain conflicts later (for example, one set of papers gives one year and another set a different year).
5. **Correct the book when evidence overturns it**, and say so in the next version ("What changed since the last edition").

## Verification

6. **Check key claims against the original scan yourself** before they go in the book. Open the image and read it.
7. **Treat claims from other AI tools, online trees and relatives' hunches as leads, not facts.** Outside AI tools misread formulas in old registers (for example a maiden-name formula such as "née X" read as a house name) and draft requests for records that are in fact already online. Run a verifier on every batch of outside claims.
8. **Agents merge different people with the same name.** Two shopkeepers with the same name in the same small town, a namesake in the next district: check parents, ages and addresses before linking.
9. **Don't claim a link because the name matches.** Same surname plus same town is a lead. A link needs a record that names the relationship, or several independent facts that line up (dates, places, parents' names). Say which.

## Living people and privacy

10. **Living people: names and relationships only**, and only from historical or public genealogical records (for example a marriage index or a 1950 passenger list). Never look up or print their current addresses, phone numbers, emails, workplaces, photos or social media. Never research or name minors.
11. **People who filed records recently** (for example a 2012 memorial page filed by a young relative) are living: describe the record, don't print their name or their contact stamp, and don't reproduce the scan if it shows their details.
12. **Keep the project local.** Don't publish pages, upload family documents or post anything unless the user asks. Don't put family names into web searches until the user has agreed to online research (ask in the scope questions).

## Acting on the user's behalf

13. **Forms and emails need the user's explicit OK**, given in chat for that specific request, and use only the user's own name and contact details. Fill nothing with invented data. Show the draft first; say who it goes to.
14. **No accounts, no logins, no payments** unless the user does them. List what a free account would unlock and let them decide.
15. **Accepting a site's terms** (for example the Arolsen Archives consent screen) also needs the user's OK first.

## Polite machines

16. **Never solve a CAPTCHA or "verify you are human" check.** Note the blocked source and give the user the manual route. A proof-of-work page that clears itself in a normal browser is fine to wait through.
17. **Pace archive image servers**: a few seconds between image requests, only the scans you need, stop at the first 403 or 429.
18. **Don't enumerate record IDs** (for example looping over neighbouring document numbers). Open only records that a search result or a page links to.
19. **Shared browser**: when several agents use the built-in browser, each must create its own tab (`tabs_create`) and pass that `tabId` on every call, then close it. Otherwise agents overwrite each other's pages and half-filled forms.

## The book

20. **Every finding goes into the book**, not only into chat or a report. After each report lands, update the book's text, tree, timeline, evidence, open questions and requests, then rebuild.
21. **Every release has a version number** on the cover and colophon, a full PDF and a phone copy under 30 MB in `versions/`, and a row in `versions/VERSIONS.md` saying what changed.
22. **Look at every page before you send a version** (render a contact sheet). Watch for: one wide element shrinking the whole book, cut-off images, half-empty pages, broken right-to-left text.
23. **Credit every image** with its source and licence. Use only public-domain, openly licensed, or the family's own images and archive copies for private family use. Don't print copyrighted press photos; cite them.
24. **Don't generate fake historical images** of real people or places. Decorative illustrations, if the user wants them, must be labelled as illustrations.
