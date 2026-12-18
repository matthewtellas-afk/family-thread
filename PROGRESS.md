# Progress: collateral merge

## Done (all pushed)
- Staged 165 collateral people from the book data already in app.js (calendar, CLAIMS, STORIES, CLIPPINGS, CENSUS) in `collateral/people.json`.
- One fact-check note per person in `collateral/notes.json`, plus a log of 8 duplicates matched to existing tree people.
- 32 spouse links and 17 unconfirmed parent suggestions in `collateral/relationships.json`.
- `collateral/build.py` regenerates the files from app.js. `collateral/validate.py` checks them and passes.
- Summary, conflicts and privacy notes in `COLLATERAL_MERGE.md`.
- Merged to `main` as `4b16949` and pushed. app.js is still untouched.

## Done (18 Dec 2026, branch `claude/conflict-rulings`)
- **All 12 conflicts ruled on**, from the book's genealogy section. See `COLLATERAL_RULINGS.md`.
- Staged data rebuilt: **159 people** (5 invented "infant" records deleted, 1 duplicate merged),
  27 confirmed (was 5), **0 open conflicts** (was 10), 32 stated parent links, 38 spouse links.
- The biggest correction: the calendar's "Marjorie Williams" (b. 1927) is **Clyde's** daughter
  Marjorie Helen, not William McKinley and Allie's child. Allie's eldest is Margie Marie (b. 1922).
- Second: the 16 calendar entries beginning "n." / "in." are marriages ("m."), not infants ("inf.").
- Fixed `build.py` writing JSON without an encoding (corrupted curly quotes when run on Windows).
- Fixed `validate.py` not enforcing the privacy rule for possibly-living people.

## The old blocker is gone
The sources the first pass called missing were never missing — they are under `~/ancestry/`, outside this repo:
- `ancestry/evidence/books/tellas-about-ourselves-1991.pdf` — the 209-page scan
- `ancestry/book/genealogy.txt` — the genealogy section, transcribed (this is what settled the 12 conflicts)
- `ancestry/book/book-people.json` — **395 people already parsed**, with dates, parents and marriages
- `ancestry/evidence/obituaries/*.txt` — the Bill, Carole, Doug and Mae captures

## Next (needs Matthew's go-ahead)
- Rebuild `collateral/` from `book-people.json` (395 people) rather than from the calendar in `app.js`.
  That is the full merge the original task described, and it would replace year-only guesses with stated
  dates and place most of the people now listed as "unplaced".
- Decide whether `elizabeth-ray` and `elizabeth-hall` are one woman (almost certainly yes: Ray's wife,
  Elizabeth "Libby" Mildred Hall, b. 15 July 1914).
- Have the site build load `collateral/people.json` into `EXTRA`, keeping possibly-living people off public pages.
