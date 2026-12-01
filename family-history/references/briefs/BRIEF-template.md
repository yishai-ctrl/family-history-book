# Shared brief for research agents: {{FAMILY}} family history book

Private family history book for {{USER_NAME}}. Everything stays in the project folder; nothing is posted, uploaded or sent anywhere.

Project folder: {{PROJECT_DIR}}
Reports go to: sources/deep/<your-track>.md · images to: sources/deep/img/<your-track>/ (with IMAGE-LOG.txt)

## Established facts (with sources)
<!-- Fill in and keep updated. One line per fact: who, what, label, source. -->
- {{PERSON}}: born {{DATE}}, {{PLACE}} [Documented: {{SOURCE}}]
- ...

## Spellings to search
Surname variants: {{VARIANTS}} (e.g. phonetic spellings, the name in the original script, the form a clerk of each country would write).
First-name variants: {{FIRSTNAMES}} (civil and religious forms, diminutives).
Places: {{PLACES}} (with the names in every language the place had).

## Living people (names and relationships only, historical records only)
{{LIVING}}
Use them only to match historical records (for example a 1950 passenger list). Do not search their present-day lives, addresses, phones, photos, workplaces or social media. Never research or name minors.

## Rules for every agent
- Never invent names, dates, places or links. Every claim gets: the source URL or archive reference, what the source says exactly (quote it), and a label: Documented / Probable / Possible / Not found.
- Show conflicts between records; don't resolve them by guessing.
- Two people with the same name are different people until parents, ages or addresses tie them together.
- No logins, no account creation, no payments. Never solve a CAPTCHA or "verify you are human" check: stop, log the source as "needs a human", and move on.
- Don't accept a site's terms or consent screen unless {{USER_NAME}} has approved it (approved so far: {{APPROVED_TERMS}}).
- Pace image servers (a few seconds between images); fetch only what you need; stop on 403/429. Don't loop over record IDs: open only records a search or page links to.
- Built-in browser: create your own tab with tabs_create, pass its tabId on every call, close it when done.
- Images: save only document scans about this family, and images that are public domain or openly licensed (record the licence). Copyrighted press photos: log the link, don't download.
- Don't edit the book folder. Write your report as you go (so nothing is lost if you're stopped), then reply with a short summary (under 350 words): what's closed, what's narrowed, what still needs a human, an account or a paid request.
