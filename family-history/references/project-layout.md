# Project layout

`scripts/new_project.py "<folder>" "<Surname>"` creates this:

```
<Family History - Surname>/
  README.md                 what this folder is, how to rebuild
  interview-log.md          every question and answer, dated, verbatim
  people/                   one Markdown file per person (facts with labels, sources, updates)
  sources/
    deep/
      BRIEF.md              shared rules + established facts for research agents
      <track>.md            one report per research track
      img/<track>/          document images and photos, with IMAGE-LOG.txt
    external/               material from outside (other AI tools, relatives' notes): unverified until checked
    requests.md             what was requested from which archive, when, and the reply
  book/                     the book builder (copied from templates/book)
    build_book.py, lib.py, trees.py, prepare_images.py, book.css
    data/                   the book's facts as JSON (see book/README-builder.md)
    parts/                  chapters and pages, one Python file per group
    images/                 prepared images + images/local.json (credits)
    versions/               every released PDF + phone copy + VERSIONS.md
```

## people/<id>.md

```
# Full name (other names; name in original script)

- Born: <date>, <place> [label, source]
- Parents: ...
- Spouse: ...
- Children: ...
- Occupation(s): ...
- Places lived: ...
- Died: ...
- Buried: ...

## Sources
- <record>, <URL or archive reference>: "<exact words>"

## Updates
- <date>: <what changed and why>
```

## interview-log.md

```
### Round 2 (dates and places), asked <date>, answered <date>, user's words
> <answer pasted exactly>

Note: "<odd word>" is probably a dictation slip for "<guess>" [? confirm]
```

## Memory

If your environment has persistent memory, save one short note: the project folder path, the current version, and what is pending (requests filed, agents running). Don't save family details in memory: they belong in the project folder.
