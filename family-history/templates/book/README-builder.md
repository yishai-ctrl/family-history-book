# The book builder

Builds a printable family history book (US Letter PDF) from data files and short Python page files, and keeps every version.

## Requirements
- Python 3.9 or later
- `pip install pymupdf pillow`
- Google Chrome or Microsoft Edge (used headless to print the PDF). If it's in an unusual place, set `CHROME_PATH`.
- An internet connection at build time loads the book fonts (EB Garamond, Frank Ruhl Libre); without it the book falls back to Georgia.

## Build
```
python -I prepare_images.py     # after adding images to data/images.json
python -I build_book.py         # add --sheets to render page contact sheets into proof/
```
Each build saves `versions/<name> vN - <date> - <pages>pp.pdf`, a phone copy under 30 MB, and a row in `versions/VERSIONS.md`. Bump `version`, `version_date` and `version_note` in `data/book.json` for each release.

## Where things go
| What | Where |
|---|---|
| Title, cover, introduction, "what changed", glossary, footer, version | `data/book.json` |
| People (the tree and the profile pages) | `data/people.json` |
| Timeline | `data/timeline.json` |
| Places then and now | `data/places.json` |
| Document gallery with transcriptions | `data/gallery.json` |
| Evidence appendix | `data/evidence.json` |
| Open questions, what the family can add | `data/questions.json` |
| Requests filed, records to request, still to search | `data/requests.json` |
| Images (source path, credit, licence) | `data/images.json`, then `prepare_images.py` |
| Story chapters | `parts/p03_chapters.py` (add `p04_...`, `p05_...` for more) |

## people.json fields
`id`, `name`, `gen` (1 = oldest generation shown) are required. Optional: `native` (name in the original script), `lines` (up to four short facts for the tree box), `conf` (`doc`, `prob`, `poss`, `fam`), `side` (`main`, `other` for an in-law family, `direct` for the reader's own line), `living` (true: no profile page; shown by name and relationship only, with `relation` and `note`), `parents`, `parent_conf` (`prob` or `poss` draws a dashed line), `spouses`, `profile` (role, dates, rows, story, docs, portrait). In profile rows and stories, `[doc] [prob] [poss] [fam] [inf]` become labels.

## Writing helpers (lib.py)
`chapter()`, `plain()`, `part()`, `fig()`, `pair()`, `pull()`, `callout()`, `profile()`, `gdoc()`, `orig()` for names in their original script, and the labels `D P X F I` (Documented, Probable, Possible, Family memory, Our inference).

## Checks before you send a version
- The build warns if the whole book was shrunk because one element is wider than the page. Fix it.
- Run with `--sheets` and look at every page: cut-off images, half-empty pages, broken right-to-left text, headings alone at the bottom of a page.
