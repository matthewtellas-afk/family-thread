# Rulings on the 12 conflicts

Companion to `COLLATERAL_MERGE.md`. All twelve are **resolved**, and the staged files now carry the
rulings. Nothing here is a guess from me: each ruling cites the family book itself.

## The thing that changed since the first pass

The first pass said the real sources "are not in this repo" and listed them as blocked. **They exist.**
They are on Matthew's machine, outside this repo, under `~/ancestry/`:

| What the first pass wanted | Where it actually is |
|---|---|
| the 209-page book scan | `~/ancestry/evidence/books/tellas-about-ourselves-1991.pdf` |
| the book's **genealogy section**, transcribed | `~/ancestry/book/genealogy.txt` (542 lines) |
| the whole book as text | `~/ancestry/book/book.txt` (10,634 lines) |
| the book's people, already parsed | `~/ancestry/book/book-people.json` (**395 people**) |
| the four obituary captures | `~/ancestry/evidence/obituaries/*.txt` |

The genealogy section is the numbered "ISSUES OF THE … GENERATION" list, where each person gets an entry
number (11, 124, 1241 …) with full dates, places, parents and marriages. That is the authority, and it
answered every one of the twelve questions. The 395 people in `book-people.json` are the "~395 collateral
people" the original task described, so **the full merge is no longer blocked** — see "What's next".

Because the book is not committed here, citations in the staged notes name the entry number and quote the
passage, so each can be checked against the PDF.

---

## 1. Ray Tellas's death — **11 August 1940**

The calendar's 3 August is wrong. Three independent statements in the book agree on 11 August:

- genealogy entry **114** (second generation): "d. Indianapolis, Indiana, 11 August 1940"
- the same entry repeated at the head of the third generation
- the racing article's own arithmetic: *"On August 11, 1970, exactly thirty years after his father's
  death, Don Tellas drove in a stock car race at Putnamville."*

The article also says Ray was hurt at the track, taken to Methodist Hospital and "died later that day",
so the death is same-day, not a lingering one. Full dates now used: b. 26 January 1911, d. 11 August 1940.

The first pass's hunch about the "suspicious cluster of 3 August dates" was right, and conflict 11 explains it.

## 2. George F. Tellas — **John II's son**

Genealogy entry **131** puts it beyond doubt: *"GEORGE FRANK, b. Indianapolis, Indiana, 5 October 1896,
d. Indianapolis, Indiana, 14 August 1959"*, listed as the first of the six children of **13. John Thomas
Tellas II** and Sophia Link, who married 25 March 1896. Not Jerry's.

That also closes the original objection: he could not be Charlie and Sarah's, because William McKinley was
born to them on 1 January 1897. His death was 14 August 1959 — the calendar's "3 August 1959" is another
victim of the fault in conflict 11.

## 3. Allie's children — all three sub-questions answered

Genealogy entry **124** gives William McKinley Tellas and Allie Mae Thackery "(Issues-6)", in birth order:

| # | Entry | Child | Born |
|---|---|---|---|
| 1 | 1241 | Margie Marie | 22 March 1922, Batesville, IN |
| 2 | 1242 | Mildred Lamoyne | 4 March 1924, Pontiac, MI |
| 3 | 1243 | Shirley Mae | 19 April 1926, Pontiac, MI |
| 4 | 1244 | Betty Jean | 2 March 1931, near Letts, IN |
| 5 | 1245 | William Alfred | 25 November 1935, Berkley, MI |
| 6 | 1246 | Douglas Russell | 24 June 1943, Charlotte, MI |

- **The story is right to list Marjorie first.** The eldest is *Margie Marie*, born March 1922 — the
  calendar's "Margie M Maurer", listed under her married name. The first pass matched the story's
  "Marjorie" to the calendar's **"Marjorie Williams" born 1927**, and that is **a different woman**:
  Marjorie Helen Tellas, genealogy entry **1271**, daughter of **Clyde** Tellas (William McKinley's
  youngest brother) and Catherine Lucille Sittings, born 3 July 1927 in Detroit. She is Allie's niece.
  *This was the one substantive error in the staged data, and it is now corrected.*
- **Shirley really is the third child** (1922, 1924, 1926), so `CLIPPINGS[wmck]` needs no extra infant.
- **There was no June 1921 infant.** That calendar entry is the couple's **marriage**, 22 June 1921 — see
  conflict 12.

Bonus: the book names every husband outright, so four records stop being surname guesses — Francis "Bug"
William Maurer (m. 25 Oct 1941), Vernon D. Boyles, Clare Austin Ash II (m. 1 Jan 1946), Charles "Dick"
Richard Buell, and Clarence "Earl" Williams for Marjorie Helen (m. 25 May 1947).

## 4. John I and Margaret's children — **eight, and "Ida F." is not one of them**

Genealogy entry **I** lists "(Issues-8)" by name: 11 Jeremiah, 12 Charles Lewis, 13 John Thomas II,
14 Dora Elizabeth, 15 Anna Helena (I), 16 Alice Emma, 17 Margaret "Maggie" May, 18 William Thomas.
Exactly eight, matching `STORIES[margodert]`.

The ninth candidate, the calendar's "Ida F Tellas" born 1884, is **Ida Florence (Henderson) Sothard** —
genealogy entry **121** names her as the *third wife* of **John Louis Tellas** (Charles Lewis's son),
married at Newport, Kentucky in 1938, b. 28 January 1884 in Bracken co., Kentucky, d. 8 June 1966. She is
a Tellas by marriage, which is why the calendar lists her under that surname. No issue from the marriage.

Consequences applied to the data:

- The two separate records `ida-f-tellas` (b. 1884) and `ida-henderson` (d. 1966) are **one woman**, now merged.
- **Dora, Alice, Margaret May and William T. are confirmed** and promoted from "parent-suggested" to real
  parent links (entries 14, 16, 17, 18). That is four of the five suggestions the first pass held back.

## 5. Alice Tellas Swango — **both dates stand; she married at 14**

Not an error to fix. Genealogy entry **16** states both: born 12 May 1878, married at Lawrenceburg
**22 November 1892** to Henry Edward Swango I (b. 18 March 1875, so 17). She was 14 years 6 months. The
calendar and the book agree on November 1892, and her first child Roy was born 8 April 1894, when she was
15 — so the sequence is internally consistent. Indiana in 1892 permitted marriage at 14 for a woman with
parental consent, and the ceremony was at the county seat. Recorded as an unusual but sourced fact.

## 6. Annie Tellas's marriages — **yes, she is the bride in both**

Genealogy entry **15** gives Anna Helena Tellas (I) two marriages outright: **(1)** Charles Bailey,
Dillsboro, 1 January 1893, later divorced; **(2)** Frank G. Falderman, Martinsville, 14 July 1901. That is
precisely why her death was recorded as "Anna (Tellas) Bailey/Falderman". One woman, twenty years apart —
not two brides. Her two sons were Bailey children (entries 151–152); the Falderman marriage had no issue.

Entry 15 also confirms her as John I and Margaret's fifth child, so her mother link is now stated rather
than inferred from dates. (It also names Frank's father as **Barnet** Falderman, settling the
"Barnet fl"/"Barnet H" OCR variants.)

## 7. Fred Godert's death — **31 December 1862**

Two passages in the book agree against the calendar's 28 December:

- the narrative: *"John Frederich Godert was killed during the Battle of Stone River, on December 31, 1862."*
- the regimental history reprinted in the same book: the 37th Indiana "was engaged in the battle of Stone
  River on the 31st of December", total loss 131.

He enrolled 18 September 1861 at Lawrenceburg, served as a nurse at Bacon Creek, Kentucky in early 1862,
returned to Company F that March, and was killed at Stones River. Burial place unknown. Never married.

## 8. William E. Teke's death — **20 June 1898**

The book gives 20 June, and the *Lawrenceburgh Register* of 23 June 1898, reprinted beside it, reports he
"died suddenly at one o'clock Monday morning" after being taken ill "shortly before 11 o'clock Sunday
night". **Monday was 20 June 1898; 18 June was a Saturday**, so the calendar's day cannot be right. He died
in office, of heart disease, at his home in Lawrenceburg, having begun his term as sheriff 18 November 1896.

## 9. Mary Godert Johnson — **the 1849 entry is her birth**

Exactly as the first pass suspected, and the book explains why it was confusing. The narrative says she was
**born 7 July 1849** and **married William P. Johnson on 7 July 1869** — the same month and day, twenty
years apart. Two entries landing on one calendar day read as two marriages.

She is confirmed as the **sixth child** of Johann and Louisa Margaretha Godert, so her parent links are now
stated. Widowed in 1881, she raised three sons alone; her daughters Flora and Daisy died young. She died
8 January 1921 at her son Charles's home in Middletown, Ohio.

## 10. Dorothy M. Tellas — **the 1918 entry is her death**

Genealogy entry **136**: *"DOROTHY MAY(E), b. Indianapolis, Indiana, 29 June 1915, d. Indianapolis,
Indiana, 15 July 1918, bur. Crown Hill Cemetery."* She was the sixth and last child of John Thomas Tellas II
and Sophia Link, and she died at three years old. A three-year-old cannot marry; the extraction mislabelled
the event type, which it does elsewhere too (conflict 12). The year was never the problem.

This also **places her**, where the first pass left her among the unattached Tellas names.

## 11. Calendar day errors — **the extracted days are not usable as a source**

This is the one that explains several of the others, so it is worth stating as a rule rather than a list.

I compared every birth/death entry in `app.js EVENTS` that matches a person in the book's genealogy by name
and year — 61 events:

| calendar vs book | count |
|---|---|
| same day | 17 |
| **1 day early** | **22** |
| 2 days early | 8 |
| 3 days early | 5 |
| 6, 8, 30, 31 days early | 1 each |
| 1 day late | 4 |

The skew is systematic, not random noise. Two extraction faults explain it:

1. **Runs of day headings are lost**, so entries pile onto the last heading that was read. **14 entries sit
   on 3 August**, at consecutive indices 144–157, and the book shows they belong to **4–14 August, in that
   order** — including Margaret May's birth (5 Aug), Paul Swango's (9 Aug), Ray's death (11 Aug) and George
   Frank's (14 Aug). The same shape appears on **5 June**: indices 97–103, another unbroken run, which the
   book spreads across 5–12 June (Ida Henderson d. 8 June, Clare Ash II b. 12 June, Walter Thackery d.
   12 June). A ninth 5-June entry, Dora's birth at index 116, is a separate fault — a month misread of 5 July.
2. **Only 121 of 366 days are used at all** by 228 events, which no real calendar would do.

**Ruling:** where the book states a date, the book wins; the calendar is cited only as evidence that the
person exists. The first pass's decision to keep year-only was correct and stands for everyone the book
does not cover. I changed nothing in the existing tree — the disagreements for Charles, Sarah, Lena,
Margaret Godert and Johann Godert are recorded in `dedupe`, and the book's dates for them are:
Charles Lewis b. 24 Jan 1868 / d. 28 Sep 1942; Sarah Isabella Chillas b. 25 Sep 1868 / d. 10 Nov 1955;
Margaret Godert b. 2 Nov 1846 / d. 31 Mar 1905; Johann E. Godert b. 10 Oct 1806 / d. 14 June 1879 — the
last cross-checks against his own German funeral record ("Age 72 years, eight months, 4 days"), which is
exactly right.

## 12. The "n." entries — **"n." is a garbled "m." (married), not "inf."**

The first pass read these as a garbled "inf." and created five infant people. That reading is wrong, and
this was the costliest of the twelve to get wrong. The evidence:

1. **All 16** such entries name a **couple** ("n. William & Wilhelmina Teke"), yet the extraction typed 14
   of them as a **birth** and 2 as a **death**. Two people cannot share a birth date; a couple sharing one
   date is an anniversary.
2. **Four check against the book, and every one is that couple's marriage, one day early** — the same skew
   measured in conflict 11:

   | index | entry | calendar | book |
   |---|---|---|---|
   | 75 | William & Wilhelmina Teke | 21 Apr 1879 | **22 April 1879** |
   | 107 | William & Allie (Thackery) Tellas | 21 Jun 1921 | **22 June 1921** |
   | — | Francis W & Margie Maurer | 24 Oct 1941 | **25 October 1941** |
   | — | Desmond & D Eileen Thackery | 29 Sep 1951 | **30 September 1951** |

3. **The first pass contradicted itself**: indices 75, 82, 69 and 165 were each used as a *spouse link*
   **and** as an infant's birth or death — the same entry read two incompatible ways.
4. **Where the book does record infants it writes them out** ("infant", entries 112, 122, 132, 134), and the
   calendar renders those legibly as "inf of John & Sophia Tellas II". That is why the two `inf-john2`
   records are **kept** — entries 132 and 134 confirm them. Nothing in the book gives William McKinley and
   Allie a 1921 infant: entry 124 gives them six children, the eldest born March 1922.

**Deleted:** `inf-wmck-1921`, `inf-edward-florence`, `inf-chitwood-1938`, `inf-teke-1879`,
`inf-herrold-1984`. Each is replaced by a marriage link with the book's date where the book gives one.
Also corrected: Wilhelmina Teke is **Wilhelmina "Minnie" Nebrugge**, daughter of John and Henrietta
Nebrugge, married 22 April 1879.

---

## What changed in the staged files

| | before | after |
|---|---|---|
| people | 165 | **159** (−5 invented infants, −1 Ida merged) |
| confidence: confirmed | 5 | **27** |
| open conflicts | 10 | **0** |
| stated parent links | 29 | **32** |
| parent-suggested (unproven) | 17 | **12** |
| spouse links | 32 | **38** |

`python3 collateral/validate.py` → `OK: 159 people, 50 relationships, 159 notes, 8 dedupe matches; all
checks passed`. `app.js` is still untouched and `node --check app.js` passes.

**Two bugs fixed along the way, both in `collateral/`, not in the data:**

- `build.py` wrote its JSON with no encoding argument, so running it **on Windows** silently replaced every
  curly quote with a `?`. Matthew would have corrupted all three files the first time he ran it. Now pinned
  to UTF-8, and the rebuild is byte-identical to what is committed.
- `validate.py` never actually checked the privacy rule that `COLLATERAL_MERGE.md` promised. It now fails if
  a possibly-living person carries a full date, a place, a story or a death place. I verified it by planting
  a violation and watching it fail, then pass again once reverted. (It caught a real one of mine.)

## Still open — not mine to decide

- **`elizabeth-ray` and `elizabeth-hall` are very probably the same woman**: Ray's wife, Elizabeth "Libby"
  Mildred Hall, b. near Carmel 15 July 1914, married 7 November 1930 (entry 114). I left them unmerged
  because merging people is the kind of call you should make, not me. Say the word and it's a two-line change.
- `anna-godert` is still only *suggested* as Johann's daughter. The narrative names a daughter "Anna F.",
  but nothing ties her to the 1871 Tholke marriage in the calendar.
- The book gives **Grace M.** (entry 133, b. 11 April 1900, d. 3 June 1938) and **Clara Opal** (entry 135) as
  two more children of John II and Sophia. Both sit in the staged set as unplaced names. I did not place them
  because they are outside the twelve, but the evidence is the same quality as conflict 2's.

## What's next

The blocker in `PROGRESS.md` is gone. `~/ancestry/book/book-people.json` already holds **395 parsed people**
with full dates, parents and marriage data — the full merge the original task asked for. The honest next
step is to rebuild `collateral/` from *that* file instead of from the calendar in `app.js`, which would:

- replace year-only guesses with the book's stated dates for everyone it covers,
- place most of the people now sitting in "unplaced",
- and let the 08-03 and 06-05 pile-ups be repaired rather than merely flagged.

That is a bigger change than ruling on twelve conflicts, so I have not started it. It needs Matthew's go-ahead,
and it should keep the same privacy rules: possibly-living people get a name and a year, and nothing else.
