# Builds collateral/people.json, relationships.json, notes.json from the book data already embedded in app.js.
# Usage (from the repo root): python3 collateral/build.py
import json, re, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'collateral')
d = {}
for line in open(os.path.join(ROOT, 'app.js'), encoding='utf-8'):
    m = re.match(r'const (DATA|EXTRA|EVENTS|CLAIMS|STORIES|CLIPPINGS|CENSUS) = (.*);\s*$', line)
    if m: d[m.group(1)] = json.loads(m.group(2))
E = d['EVENTS']; TREE = {p['id']: p for p in d['DATA'] + d['EXTRA']}
CL = {c['id']: c for c in d['CLAIMS']['claims']}
TYPE = {'b': 'born', 'd': 'died', 'm': 'married'}
def ev(i):
    e = E[i]; return f"{TYPE[e['type']]} {e['year']}-{e['month']:02d}-{e['day']:02d} (“{e['who']}”)"
def cal(*ix): return {'t': 'Family book calendar (Hillman 1991), as embedded in app.js EVENTS: ' + '; '.join(ev(i) for i in ix)}
def claim(cid): c = CL[cid]; return {'t': f"Family book p.{c['page']}, claim '{cid}' in app.js CLAIMS: “{c['claim']}”"}
def story(pid, txt): return {'t': f"app.js STORIES[{pid}] (retold from records/obituary): “{txt}”"}
def clip(pid, txt): return {'t': f"app.js CLIPPINGS[{pid}] (retold, not a real article): “{txt}”"}
# The book's genealogy section ("ISSUES OF THE ... GENERATION", numbered entries) is the authority for
# dates and parentage. It is NOT in this repo: it is transcribed at ancestry/book/genealogy.txt on
# Matthew's machine, from books/tellas-about-ourselves-1991.pdf. Entries cited below were read there.
def gen(entry, txt): return {'t': f"Family book (Hillman 1991), genealogy section entry {entry}: “{txt}”"}
def narr(page, txt): return {'t': f"Family book (Hillman 1991), narrative p.{page}: “{txt}”"}
def yr(i): return str(E[i]['year'])

people, notes, rels = [], [], []
SRC = {'janice-fratzke': '1950 census; obituary (as retold in repo)', 'george-anglin': 'obituary (as retold in repo)', 'johnny-chillas': 'family book (Hillman 1991); obituary-based story'}
def person(id, name, line, born='', died='', ev_ix=(), sex='', father=None, mother=None, src=(), conf='uncertain', verdict='book', note='', living=False, topic='Collateral', conflict=''):
    assert id not in TREE, id
    p = {'id': id, 'gen': None, 'name': name, 'born': born, 'place': '', 'died': '(living)' if living == 'yes' else died,
         'line': line, 'source': SRC.get(id) or ('family book (Hillman 1991), calendar' if ev_ix else 'family book (Hillman 1991)'), 'father': father, 'mother': mother}
    if sex: p['sex'] = sex
    people.append(p)
    srcs = ([cal(*ev_ix)] if ev_ix else []) + list(src)
    n = {'id': 'add-' + id, 'people': [id], 'topic': topic, 'page': None, 'claim': f"Add {name} to the tree" + (f" (b. {born})" if born else '') + (f" (d. {died})" if died and died != '(living)' else '') + '.',
         'verdict': verdict, 'confidence': conf, 'note': note, 'sources': srcs}
    if conflict: n['conflict'] = conflict
    if living: n['possiblyLiving'] = True
    notes.append(n)
def rel(kind, a, b, conf, note, src, date='', stated=True, verdict='book', conflict=''):
    r = {'id': f"rel-{kind}-{a}-{b}", 'type': kind, 'a': a, 'b': b, 'date': date, 'confidence': conf, 'statedInSource': stated, 'verdict': verdict, 'note': note, 'sources': src}
    if conflict: r['conflict'] = conflict
    rels.append(r)

C4 = 'RULING (conflict 4, resolved): the book’s genealogy settles the eight-versus-nine question. Entry I lists John Thomas Tellas I and Margaret Godert’s “(Issues-8)” by name and in order: 11 Jeremiah, 12 Charles Lewis, 13 John Thomas II, 14 Dora Elizabeth, 15 Anna Helena (I), 16 Alice Emma, 17 Margaret “Maggie” May, 18 William Thomas — exactly eight, matching STORIES[margodert]. The ninth candidate, “Ida F Tellas” (b. 1884), is not a child at all: she is Ida Florence Henderson, who married their grandson John Louis Tellas in 1938 and appears under that married surname. So this person is confirmed as their child and no longer left unlinked. '
DAYNOTE = ('Only the year is used where the book’s genealogy does not give a full date. RULING (conflict 11, resolved): the calendar’s DAYS as extracted into '
           'app.js EVENTS are not a usable source. Checking all 61 birth/death entries that match a person in the book’s genealogy by name and year: only 17 agree to the day, '
           '22 are one day early, 8 are two days early, 5 are three days early, and the rest are further out, with just 4 a day late. The skew is systematic, not random. '
           'Two extraction failures explain it: (a) runs of day headings are lost, so entries pile onto the last heading read — 14 entries sit on 3 August at consecutive '
           'indices 144–157, and the book shows they belong to 4–14 August in that order; (b) only 121 of 366 days are used at all. '
           'So where the book states a date, the book is used; the calendar is cited only as the source that the person exists.')
POSS = 'No death date in the sources and born recently enough to be living, so treat as possibly living: name and year only, nothing else.'
NPREFIX = ('RULING (conflict 12): the calendar entry behind this link begins “n.” or “in.”, which is a garbled “m.” (married), '
           'not “inf.” (infant). It records this couple’s marriage. The first pass also created an infant person from the same entry; that record is deleted.')

# ---------------- Tellas: children of John Thomas Tellas I & Margaret Godert ----------------
person('jerry', 'Jeremiah "Jerry" Tellas', 'Tellas', yr(5), yr(227), (5, 227), 'M', 'john1', 'margodert',
       [claim('racer'), claim('kansas'), clip('charles', 'Jerry Tellas has returned home from Kansas, where he and his brother Charles spent several seasons')],
       'likely', 'book', 'The book calls Ray Tellas the son of “John’s son Jerry,” and the Kansas story makes Jerry and Charlie brothers. Margaret Godert as mother is inferred from the 1864 marriage and his 1866 birth; no passage names her.')
person('rosa-spangler', 'Rosa E. Spangler Tellas', 'Spangler', yr(141), '', (141, 217), 'F', src=[], conf='likely', note='The calendar lists a Rosa E. (Spangler) Tellas born 1868 and a marriage of “Jeremiah & Rosa Tellas” in 1889. They are taken to be the same Rosa. No death date. ' + DAYNOTE)
person('ray-tellas', 'Raymond J. "Ray" Tellas', 'Tellas', '1911-01-26', '1940-08-11', (21, 155, 198), 'M', 'jerry', 'rosa-spangler',
       [claim('racer'),
        gen('114', 'RAYMOND "RAY" JEREMIAH/JERRY I, b. near Nora (Indianapolis), Indiana, 26 January 1911, d. Indianapolis, Indiana, 11 August 1940'),
        gen('114 (third generation)', 'son of Jeremiah Tellas and of Rosa E. Spangler, m. Indianapolis, Indiana, 7 November 1930, ELIZABETH "LIBBY" MILDRED HALL'),
        narr('racing article', 'On August 11, 1970, exactly thirty years after his father’s death, Don Tellas drove in a stock car race at Putnamville, Indiana')],
       'confirmed', 'confirmed',
       'RULING (conflict 1, resolved): died 11 August 1940, not 3 August. Three independent statements in the book agree: '
       'genealogy entry 114 in the second-generation list, the same entry repeated at the head of the third generation, and the racing article’s own arithmetic '
       '(“August 11, 1970, exactly thirty years after his father’s death”). The calendar’s “3 August” is an extraction artifact: 14 entries sit on 3 August at '
       'consecutive indices 144–157, and the book shows they belong to 4–14 August in that order, so a run of day headings was lost. '
       'Full dates are used here because the book states them. Mother Rosa E. Spangler is named in entry 114.')
person('elizabeth-ray', 'Elizabeth Tellas (wife of Raymond J.)', 'Tellas', '', '', (198,), 'F', conf='uncertain', note='Known only from the calendar’s 1930 marriage of “Raymond J & Elizabeth Tellas.” No maiden name or dates. She could be the Elizabeth V. Tellas born 1909, but nothing ties them together.')
person('john2', 'John Thomas Tellas II', 'Tellas', yr(73), yr(112), (73, 112), 'M', 'john1', 'margodert', [claim('birth-1836'), claim('farm')], 'likely', 'book',
       'The book claims call him John I’s son: he wrote the family Bible note and trained race horses at the Indiana State Fairgrounds. Margaret as mother is inferred from the dates, not stated.')
person('sophia-link', 'Sophia Link Tellas', 'Link', '', yr(200), (200, 3, 205), 'F', conf='likely', note='Wife of John Thomas Tellas II. The calendar names “John & Sophia Tellas II” as parents of two infants and lists Sophia (Link) Tellas’s death in 1925.')
person('inf-john2-1898', 'Infant of John & Sophia Tellas II (1898)', 'Tellas', yr(205), yr(205), (205,), '', 'john2', 'sophia-link', conf='likely', note='The calendar entry reads “& d. inf of John & Sophia Tellas II,” i.e. born and died 1898. The parents are named in the entry itself.')
person('inf-john2-1903', 'Infant of John & Sophia Tellas II (1903)', 'Tellas', yr(3), yr(8), (3, 8), '', 'john2', 'sophia-link', conf='likely', note='Born and died January 1903, per the calendar. The parents are named in the entry.')
person('dora-tellas', 'Dora Elizabeth Tellas Christie', 'Tellas', '1872-07-05', '1916-11-09', (116, 201), 'F', 'john1', 'margodert',
       src=[gen('14', 'DORA ELIZABETH, b. Clay twp., Dearborn co., Indiana, 5 July 1872, d. Smiths Crossing, Decatur co., Indiana, 9 November 1916'),
            gen('14 (second generation)', 'm. Aurora, Indiana, 11 April 1895, OTTO E. CHRISTIE, b. Center twp., Dearborn co., Indiana, February 1869/70 ... (No Issue)')],
       conf='confirmed', verdict='confirmed',
       note=C4 + 'She is the fourth child, born 5 July 1872, died 9 November 1916 at Smiths Crossing, buried at Rossburg. '
       'Her husband, whose first name the calendar did not give, was Otto E. Christie, married at Aurora on 11 April 1895; they had no children. '
       'The calendar’s “6 May 1872” for her birth is a month misread of 5 July.')
person('annie-tellas', 'Anna Helena Tellas (I)', 'Tellas', '1875-05-01', '1940-09-22', (83, 177, 132, 1), 'F', 'john1', 'margodert',
       [claim('annie'),
        gen('15', 'ANNA HELENA TELLAS (I), b. Clay twp., Dearborn co., Indiana, 1 May 1875, d. near Twentynine Palms, California, 22 September 1940 ... dau of John Thomas Tellas I and of Margaret Godert, m.(1) Dillsboro, Indiana, 1 January 1893, div., CHARLES BAILEY ... m.(2) parsonage of First Presbyterian Church, Martinsville, Indiana, 14 July 1901, FRANK G. FALDERMAN')],
       'confirmed', 'confirmed',
       'RULING (conflict 6, resolved): yes, she is the bride in both calendar entries. The book’s entry 15 gives her two marriages outright — '
       '(1) Charles Bailey, 1 January 1893, later divorced, and (2) Frank G. Falderman, 14 July 1901 — which is exactly why her death was recorded as '
       '“Anna (Tellas) Bailey/Falderman.” The two calendar entries are the same woman twenty years apart, not two brides. '
       'Entry 15 also confirms her as John I and Margaret’s fifth child, so the mother link is now stated rather than inferred from dates. '
       'Her two sons were Bailey children (entries 151–152); the Falderman marriage produced no issue.')
person('alice-tellas', 'Alice Emma Tellas Swango', 'Tellas', '1878-05-12', '1921-02-15', (90, 33, 207), 'F', 'john1', 'margodert',
       src=[gen('16', 'ALICE EMMA TELLAS, b. Clay twp., Dearborn co., Indiana, 12 May 1878, d. near New Point, Saltcreek twp., Decatur co., Indiana, 15 February 1921 ... dau of John Thomas Tellas I and of Margaret Godert, m. Lawrenceburg, Indiana, 22 November 1892, HENRY EDWARD SWANGO I, b. near Dillsboro, Indiana, 18 March 1875')],
       conf='confirmed', verdict='confirmed',
       note='RULING (conflict 5, resolved — both dates stand, she really did marry at 14). The book’s entry 16 states both: born 12 May 1878, married at Lawrenceburg '
       '22 November 1892, which makes her 14 years and 6 months on her wedding day, to a groom of 17. This is not an extraction error — the calendar and the book agree on '
       'November 1892, and her first child Roy was born 8 April 1894, when she was 15. Indiana in 1892 permitted marriage at 14 for a woman with parental consent, '
       'and the ceremony was at the county seat, so treat it as an unusual but sourced fact rather than a contradiction to fix. '
       'Entry 16 also confirms her as John I and Margaret’s sixth child, so she is no longer left unlinked — one of the four “parent-suggested” links the first pass held back.',
       )
person('margaret-may-tellas', 'Margaret “Maggie” May Tellas', 'Tellas', '1880-08-05', '1881-06-27', (145, 111), 'F', 'john1', 'margodert',
       src=[gen('17', 'MARGARET "MAGGIE" MAY, b. Clay twp., Dearborn co., Indiana, 5 August 1880, d. Clay twp., Dearborn co., Indiana, 27 June 1881, bur. Oakdale Cemetery, Dillsboro, Indiana. (No Issue)')],
       conf='confirmed', verdict='confirmed',
       note=C4 + 'She is the seventh child and she is the baby who died: born 5 August 1880, died 27 June 1881 at ten months, buried at Oakdale. '
       'That confirms both the merge of the calendar’s two “Margaret” entries into one infant and the “died as a baby” line in STORIES[margodert]. '
       'Her birth is one of the 14 entries wrongly stacked on 3 August (conflict 11).')
person('william-t-tellas', 'William Thomas Tellas', 'Tellas', '1883-02-11', '1942-03-03', (29, 44, 71), 'M', 'john1', 'margodert',
       src=[gen('18', 'WILLIAM THOMAS, b. Clay twp., Dearborn co., Indiana, 11 February 1883, d. Batesville, Indiana, 3 March 1942, bur. Oakdale Cemetery, Dillsboro, Indiana'),
            gen('18 (second generation)', 'farmer ... m.(1) Dillsboro, Indiana, 17 April 1902, ANNA LOUISE PIEPER ... m.(2) Indiana, 1935, div., PEARL (JOYCE) GRAY. (m.1 Issue-4)(m.2 No Issue)')],
       conf='confirmed', verdict='confirmed',
       note=C4 + 'He is the eighth and youngest child, born 11 February 1883, died 3 March 1942 at Batesville. A farmer. '
       'The book gives him two marriages: Anna Louise Pieper (17 April 1902, four children) and Pearl (Joyce) Gray in 1935, divorced, no children.')
person('anna-pieper', 'Anna L. Pieper Tellas', 'Pieper', '', yr(139), (139, 71), 'F', conf='likely', note='The calendar lists the 1902 marriage of “William & Anna (Pieper) Tellas” and her death in 1934.')
person('ida-f-tellas', 'Ida Florence (Henderson) Sothard Tellas', 'Henderson', '1884-01-28', '1966-06-08', (23, 100), 'F',
       src=[gen('121', 'JOHN LOUIS TELLAS ... m.(3) Newport, Kentucky, 1938, IDA FLORENCE (HENDERSON) SOTHARD, b. Bracken co., Kentucky, 28 January 1884, d. Greensburg, Indiana, 8 June 1966, bur. Highland Cemetery, Fort Mitchell, Kentucky, dau of John Henderson and of Rebecca Parker')],
       conf='confirmed', verdict='confirmed',
       note='RULING (conflict 4, resolved): she is NOT a ninth child of John I and Margaret. She is Ida Florence Henderson, who became a Tellas by marrying '
       'John Louis Tellas (Charles Lewis’s son) at Newport, Kentucky in 1938 as his third wife — the calendar listed her under that married surname. '
       'This record also merges the former separate ‘ida-henderson’ entry: the calendar’s “Ida F Tellas” born 1884 and “Ida (Henderson) Tellas” who died 1966 '
       'are one woman, born 28 January 1884 in Bracken co., Kentucky and died 8 June 1966 at Greensburg. The marriage produced no issue. '
       'With Ida removed, John I and Margaret’s children number exactly eight, as the story says.',
       )
person('benjamin-tellas', 'Benjamin F. Tellas', 'Tellas', yr(110), yr(43), (110, 43), 'M', conf='uncertain', note='Two entries: “Benjamin F Tellas” born 1893 and “Benjamin Tellas” died 1906. They are merged here as one boy who died at about 12. That merge is uncertain. Unplaced.')

# ---------------- Tellas: children of Charles Lewis Tellas & Sarah Chillas ----------------
person('john-louis-tellas', 'John Louis Tellas', 'Tellas', yr(46), yr(81), (46, 81, 92, 181), 'M', 'charles', 'sarah', [claim('charlie-sarah')], 'likely', 'book',
       'The book names “John L.” as one of Charlie and Sarah’s three World War I sons. Married Anna in 1920 and Mabel in 1930, per the calendar.')
person('anna-herbert', 'Anna F. Herbert Tellas', 'Herbert', '', yr(68), (68, 92), 'F', conf='uncertain', note='Died 1928. Possibly the Anna who married John Louis Tellas in 1920, but the calendar gives that bride no maiden name.')
person('mabel-black', 'Mabel Black Tellas', 'Black', yr(56), yr(196), (56, 196, 181), 'F', conf='uncertain', note='“Mabel Tellas” born 1904 and “Mabel (Black) Tellas” died 1985 are merged as one person, the Mabel who married John Louis Tellas in 1930. The calendar lists women under their married names, which is what supports the merge. Both the merge and the marriage link are uncertain.')
person('thomas-f-tellas', 'Thomas F. Tellas', 'Tellas', yr(218), '', (218, 121), 'M', 'charles', 'sarah', [claim('charlie-sarah')], 'likely', 'book',
       'One of Charlie and Sarah’s three World War I sons, per the book. The calendar entry “Thomas F & Clara E Tellas” (1921) is marked as a death, but a couple’s name points to a marriage. No death date found.')
person('clara-koebbe', 'Clara E. Koebbe Tellas', 'Koebbe', yr(98), yr(62), (98, 62, 121), 'F', conf='likely', note='Probably the Clara E. of “Thomas F & Clara E Tellas” (1921). Born 1900, died 1983.')
person('frank-garrett-tellas', 'Frank Garrett Tellas', 'Tellas', yr(74), '', (74, 148), 'M', 'charles', 'sarah', [claim('other-matthew')], 'likely', 'book',
       'The book names Frank Garrett Tellas as Charlie and Sarah’s son and the grandfather of the other Matthew Tellas. The calendar lists “Frank G Tellas” born 1903 and “Frank & Elizabeth Tellas” married 1925.')
person('elizabeth-frank', 'Elizabeth Tellas (wife of Frank G.)', 'Tellas', '', '', (148,), 'F', conf='uncertain', note='Known only from the 1925 marriage entry. No maiden name or dates.')
person('anna-tellas-thackery', 'Anna Tellas Thackery', 'Tellas', yr(48), yr(34), (48, 34, 80), 'F', 'charles', 'sarah', [claim('wmck'), story('wmck', 'In 1921 he married Allie Mae Thackery, two months after his sister Anna married Allie’s brother Walter.')],
       'likely', 'consistent', 'William McKinley’s sister Anna, who married Walter Thackery in April 1921. The calendar’s “Anna Thackery” born 1900 (listed under her married name) and “Anna (Tellas) Thackery” died 1982 are merged.')
person('walter-thackery', 'Walter L. Thackery', 'Thackery', yr(220), yr(103), (220, 103, 80), 'M', 'jfrank', 'ida', [claim('wmck')], 'likely', 'consistent',
       'The book claim’s note says Allie and Walter are both children of John Franklin Thackery and Ida Mae Price. That makes the Tellas and Thackery families related twice over.')
# RULING (conflict 12, resolved): the former 'inf-wmck-1921' record is deleted. The calendar entry
# "n. William & Allie (Thackery) Tellas" (index 107) is the couple's MARRIAGE, 22 June 1921, not an
# infant's birth. See the NPREFIX block below for the evidence; a spouse link replaces the person.

# ---------------- William McKinley & Allie's children (obituary + story + calendar) ----------------
# RULING (conflict 3, resolved). The book's genealogy entry 124 gives William McKinley Tellas and Allie
# Mae Thackery exactly six children, in birth order: 1241 Margie Marie (22 Mar 1922), 1242 Mildred
# Lamoyne (4 Mar 1924), 1243 Shirley Mae (19 Apr 1926), 1244 Betty Jean (2 Mar 1931), 1245 William
# Alfred (25 Nov 1935), 1246 Douglas Russell (24 Jun 1943). That settles all three sub-questions:
#  - The story is right to list Marjorie first. The eldest is MARGIE MARIE (1922), the calendar's
#    "Margie M Maurer" (b 03-21 1922) under her married name. The "Marjorie Williams" born 1927 that
#    the first pass used here is a DIFFERENT WOMAN: Marjorie Helen Tellas, entry 1271, daughter of
#    CLYDE Tellas (William McKinley's youngest brother) — Allie's niece, not her daughter.
#  - Shirley is genuinely the third child (1922, 1924, 1926), so CLIPPINGS[wmck] needs no 1921 infant.
#  - There was no June 1921 infant at all: that calendar entry is the couple's MARRIAGE, 22 June 1921
#    (see the "n." = "m." ruling, conflict 12).
ALLIE_KIDS = [
    ('margie-maurer', 'Margie Marie Tellas Maurer', 57, '1922-03-22', '1241', 'MARGIE MARIE, b. Batesville, Indiana, 22 March 1922', True),
    ('mildred-boyles', 'Mildred Lamoyne Tellas Boyles', 45, '1924-03-04', '1242', 'MILDRED LAMOYNE, b. Pontiac, Michigan, 4 March 1924', True),
    ('shirley-ash', 'Shirley Mae Tellas Ash', 72, '1926-04-19', '1243', 'SHIRLEY MAE, b. Pontiac, Michigan, 19 April 1926', True),
    ('betty-buell', 'Betty Jean Tellas Buell', 42, '1931-03-02', '1244', 'BETTY JEAN, b. near Letts, Decatur co., Indiana, 2 March 1931', True),
    ('william-a-tellas', 'William Alfred Tellas', 211, '1935-11-25', '1245', 'WILLIAM ALFRED, b. Berkley, Michigan, 25 November 1935', True)]
for pid, nm, ix, bdate, entry, quote, living in ALLIE_KIDS:
    first = nm.split()[0]
    extra = [clip('wmck', 'Of their six children Shirley was the third… Shirley Tellas Ash farmed, rose from teller to bank branch manager')] if pid == 'shirley-ash' else []
    # Living people keep name and year only; Margie Marie (b. 1922) would be 104 and is treated the same way.
    person(pid, nm, 'Tellas', bdate[:4] if living else bdate, '', (ix,), 'M' if first == 'William' else 'F', 'wmck', 'allie',
           [story('allie', 'raised six children: Marjorie, Mildred, Shirley, Betty, William and Douglas'), claim('doug'),
            gen('124', 'WILLIAM McKINLEY TELLAS ... m. Greensburg, Indiana, 22 June 1921, ALLIE MAE THACKERY ... (Issues-6)'),
            gen(entry, quote)] + extra,
           'confirmed', 'confirmed',
           f'RULING (conflict 3): the book’s genealogy entry {entry} names {first} as a child of William McKinley and Allie and gives the full birth date. '
           f'Birth order is Margie Marie 1922, Mildred 1924, Shirley Mae 1926, Betty Jean 1931, William Alfred 1935, Douglas Russell 1943. '
           + (POSS if living else 'Born 1922 and with no death date in the sources, so treated as possibly living: name and year only.'),
           living=True, topic='Doug’s siblings')
# Marjorie Helen Tellas — Clyde's daughter, moved out of Allie's children by the ruling above.
person('marjorie-williams', 'Marjorie Helen Tellas Williams', 'Tellas', '1927', '', (114,), 'F', 'clyde-tellas', None,
       [gen('1271', 'MARJORIE HELEN, b. Detroit, Michigan, 3 July 1927'),
        gen('1271 (third generation)', 'MARJORIE HELEN TELLAS, b. Detroit, Michigan, 3 July 1927, dau of Clyde Tellas and of Catherine Lucille Sittings, m. Thompsonville, Michigan, 25 May 1947, CLARENCE "EARL" EARL WILLIAMS')],
       'confirmed', 'confirmed',
       'RULING (conflict 3): NOT a daughter of William McKinley and Allie. The book’s entry 1271 makes her Marjorie Helen Tellas, daughter of Clyde Tellas '
       '(William McKinley’s youngest brother, entry 127) and Catherine Lucille Sittings, born 3 July 1927 in Detroit, married Clarence "Earl" Williams on 25 May 1947. '
       'The first pass read the story’s "Marjorie" and the calendar’s 1927 "Marjorie Williams" as the same person; the story’s Marjorie is her cousin Margie Marie (1922). '
       'Her mother Catherine Lucille Sittings is named in the book but is not staged here, so mother is left unset. ' + POSS,
       living=True, topic='Collateral')
# The book names each husband outright, so these stop being surname guesses (ruling, conflict 3).
for pid, nm, ix, ln, sp, entry, quote in [
    ('vernon-boyles', 'Vernon D. Boyles', 41, 'Boyles', 'Mildred Lamoyne', '1242',
     'MILDRED LAMOYNE TELLAS ... m., div., VERNON D. BOYLES, b. Eaton co., Michigan, 1 March 1921, son of Albert and Bethel Boyles'),
    ('clare-ash', 'Clare Austin Ash II', 102, 'Ash', 'Shirley Mae', '1243',
     'SHIRLEY MAE TELLAS ... m. near Letts, Indiana, 1 January 1946, CLARE AUSTIN ASH II, b. Lansing, Michigan, 12 June 1925, son of Clare Austin Ash I and of Thelma Maybelle Root'),
    ('richard-buell', 'Charles "Dick" Richard Buell', 213, 'Buell', 'Betty Jean', '1244',
     'BETTY JEAN TELLAS ... m. Decatur co., Indiana, CHARLES "DICK" RICHARD BUELL, b. Greensburg, Indiana, 1 December 1928'),
    ('francis-maurer', 'Francis "Bug" William Maurer', 143, 'Maurer', 'Margie Marie', '1241',
     'MARGIE MARIE TELLAS ... m. Marshall, Michigan, 25 October 1941, FRANCIS "BUG" WILLIAM MAURER, World War II veteran U.S. Army, b. Nashville, Michigan, 31 July 1919, son of Lawrence Henry Maurer and of Gertrude Lennon')]:
    person(pid, nm, ln, yr(ix), '', (ix,), 'M', src=[gen(entry, quote)], conf='confirmed', verdict='confirmed',
           note=f'RULING (conflict 3): the book’s entry {entry} names him as {sp}’s husband, so this is no longer an inference from a shared surname. ' + POSS, living=True)
person('earl-williams', 'Clarence "Earl" Earl Williams', 'Williams', '1922-11-19', '1990-04-25', (204, 78), 'M',
       src=[gen('1271', 'MARJORIE HELEN TELLAS ... m. Thompsonville, Michigan, 25 May 1947, CLARENCE "EARL" EARL WILLIAMS, World War II veteran U.S. Army, b. Jonesboro, Indiana, 19 November 1922, d. South Haven, Michigan, 25 April 1990, son of Clarence M. Williams and of Pearl E. Greely')],
       conf='confirmed', verdict='confirmed',
       note='RULING (conflict 3): husband of Marjorie Helen Tellas (Clyde’s daughter), married 25 May 1947, per the book’s entry 1271. Full dates are stated there.')

# ---------------- Tellas-surnamed people the calendar does not place ----------------
for pid, nm, b, dd, sex, ln in [
    ('harry-w-tellas', 'Harry W. Tellas', 10, None, 'M', 'Tellas'), ('donald-l-tellas', 'Donald L. Tellas', 11, None, 'M', 'Tellas'),
    ('clyde-tellas', 'Clyde Tellas', None, 22, 'M', 'Tellas'), ('c-arthur-tellas', 'C. Arthur Tellas', 24, 191, 'M', 'Tellas'),
    ('wanda-hicks', 'Wanda Hicks Tellas', 30, None, 'F', 'Hicks'), ('virginia-bernabe', 'Virginia Bernabe Tellas', 35, None, 'F', 'Bernabe'),
    ('martha-h-tellas', 'Martha H. Tellas', 37, None, 'F', 'Tellas'), ('elizabeth-v-tellas', 'Elizabeth V. Tellas', 64, None, 'F', 'Tellas'),
    ('marie-tellas', 'Marie Tellas', 99, None, 'F', 'Tellas'),  # 'dorothy-m-tellas' declared separately (conflict 10)
    ('grace-tellas', 'Grace Tellas', None, 95, 'F', 'Tellas'),  # 'ida-henderson' merged into 'ida-f-tellas' (conflict 4)
    ('elmer-j-tellas', 'Elmer J. Tellas', 222, 122, 'M', 'Tellas'), ('catherine-l-tellas', 'Catherine L. Tellas', 154, None, 'F', 'Tellas'),
    ('robert-f-tellas', 'Robert F. Tellas', 167, None, 'M', 'Tellas'), ('robert-g-tellas', 'Robert G. Tellas', None, 140, 'M', 'Tellas'),
    ('myrna-m-tellas', 'Myrna M. Tellas', 190, None, 'F', 'Tellas'), ('edward-f-tellas', 'Edward F. Tellas', None, 173, 'M', 'Tellas'),
    ('florence-tellas', 'Florence Tellas', None, 93, 'F', 'Tellas'), ('zella-ewell', 'Zella Ewell Tellas Jordan', 164, None, 'F', 'Ewell'),
    ('naomi-tellas-jones', 'Naomi Tellas Jones', 129, None, 'F', 'Tellas')]:
    ix = tuple(i for i in (b, dd) if i is not None)
    by = yr(b) if b is not None else ''
    living = dd is None and b is not None and E[b]['year'] >= 1920
    extra = ''
    if pid == 'zella-ewell': extra = ' The “Tellas/Jordan” form suggests she married twice.'
    person(pid, nm, ln, by, yr(dd) if dd is not None else '', ix, sex, conf='uncertain',
           note='A Tellas name in the book’s calendar with no parents or spouse given in the repo’s copy of the book data. Unplaced until the book’s genealogy section is checked.' + extra + (' ' + POSS if living else ''), living=living)
# RULING (conflict 12): 'inf-edward-florence' deleted — calendar index 165 is Edward and Florence's marriage.
person('dorothy-m-tellas', 'Dorothy May(e) Tellas', 'Tellas', '1915-06-29', '1918-07-15', (113, 135), 'F', 'john2', 'sophia-link',
       src=[gen('136', 'DOROTHY MAY(E), b. Indianapolis, Indiana, 29 June 1915, d. Indianapolis, Indiana, 15 July 1918, bur. Crown Hill Cemetery, Indianapolis, Indiana. (No Issue)')],
       conf='confirmed', verdict='confirmed',
       note='RULING (conflict 10, resolved): the 1918 entry is her DEATH, not a marriage. The book’s entry 136 makes her the sixth and last child of '
       'John Thomas Tellas II and Sophia Link, born 29 June 1915 and died 15 July 1918 at three years old, buried at Crown Hill. '
       'A three-year-old cannot marry, and the extraction mislabels entry types elsewhere too (see the “n.” ruling, conflict 12), so the type is what is wrong, not the year. '
       'This also places her, where the first pass left her unplaced among the unattached Tellas names.')
person('elizabeth-hall', 'Elizabeth “Libby” Mildred Hall Tellas', 'Hall', '1914-07-15', '', (133,), 'F',
       src=[gen('114', 'RAYMOND "RAY" JEREMIAH/JERRY TELLAS I ... m. Indianapolis, Indiana, 7 November 1930, ELIZABETH "LIBBY" MILDRED HALL, b. near Carmel, Indiana, 15 July 1914, dau of Charles Moffett Hall and of Bertha Elnora Moulton')],
       conf='confirmed', verdict='confirmed',
       note='The book names Ray Tellas’s wife as Elizabeth “Libby” Mildred Hall, born near Carmel 15 July 1914. '
       'The calendar entry behind this record is her birth, not a marriage. She is very probably the same person as the separately staged '
       '‘elizabeth-ray’ (known only from the 1930 marriage of “Raymond J & Elizabeth Tellas”); the two are left unmerged pending Matthew’s say-so. '
       'Born 1914, so below the 1920 cut-off this build uses for possibly-living people; the book states the full birth date and gives no death date.')
person('george-f-tellas', 'George Frank Tellas', 'Tellas', '1896-10-05', '1959-08-14', (184, 157, 84), 'M', 'john2', 'sophia-link',
       src=[gen('131', 'GEORGE FRANK, b. Indianapolis, Indiana, 5 October 1896, d. Indianapolis, Indiana, 14 August 1959'),
            gen('13', 'JOHN THOMAS TELLAS II ... m. Indianapolis, Indiana, 25 March 1896, SOPHIA LINK ... (Issues-6) Issue: (surname TELLAS) 131 a. GEORGE FRANK')],
       conf='confirmed', verdict='confirmed',
       note='RULING (conflict 2, resolved): he is John Thomas Tellas II’s son, not Jerry’s. The book’s genealogy lists him as 131, the first of John II and Sophia Link’s six children, '
       'born 5 October 1896 in Indianapolis — six months after their 25 March 1896 marriage. That also settles why he could not be Charlie and Sarah’s: William McKinley was born to them 1 January 1897. '
       'His death was 14 August 1959; the calendar’s “3 August 1959” is part of the same lost-day-heading run as Ray’s (indices 144–157).')
person('clara-wolsiffer', 'Clara P. Wolsiffer Tellas', 'Wolsiffer', yr(156), yr(183), (156, 183, 84), 'F', conf='uncertain', note='Probably the Clara of “George & Clara Tellas” (1920). The calendar gives that bride no maiden name.')
person('matthew-tellas-other', 'Matthew Tellas (son of Charles Frank)', 'Tellas', '', '', (), 'M', 'charles-frank-tellas', None, [claim('other-matthew')], 'likely', 'book', 'The “other Matthew Tellas” of book entry 1263 is Matt’s second cousin once removed. He is living, so his name only.', living='yes')
person('charles-frank-tellas', 'Charles Frank Tellas', 'Tellas', '', '', (), 'M', 'frank-garrett-tellas', None, [claim('other-matthew')], 'likely', 'book', 'Son of Frank Garrett Tellas, per book entry 1263. Presumed living, so his name only. The CLAIMS note links him only tentatively (“probably”) to a 1990 patent. That is not repeated here.', living='yes')

# ---------------- Chillas ----------------
person('johnny-chillas', 'John "Johnny" Chillas', 'Chillas', '', '1884', (), 'M', 'david', 'anna',
       [story('sarah', 'Her brother Johnny was killed in 1884 by a gun accident her future husband witnessed.'), claim('kansas')], 'likely', 'book',
       'Sarah’s brother, killed in 1884 when a gun he was loading went off. Charlie Tellas witnessed it and wrote an account for the sheriff. His parents are taken from Sarah’s record, since he is called her brother. His birth year is not given.')

# ---------------- Godert ----------------
person('fred-godert', 'John Frederich "Fred" Godert', 'Godert', '', '1862-12-31', (226,), 'M', 'w26999715', 'weurigh', [claim('godert-brothers'), clip('Godert-3', 'Fred Godert, the family records say, was killed at Stones River on the last day of 1862')],
       'confirmed', 'confirmed',
       'RULING (conflict 7, resolved): died 31 December 1862, not 28 December. The book states it plainly — “John Frederich Godert was killed during the '
       'Battle of Stone River, on December 31, 1862” — and the regimental history reprinted in the same book puts the 37th Indiana in that battle “on the 31st of December,” '
       'with a total loss of 131. Two independent passages inside the book agree against one calendar day drawn from a demonstrably unreliable extraction. '
       'Margaret Godert’s brother, Co. F, 37th Indiana, a farmer, never married; he served as a nurse at Bacon Creek, Kentucky, early in 1862. Burial place unknown.')
person('george-godert', 'John George Godert', 'Godert', '', '1864-05-27', (), 'M', 'w26999715', 'weurigh', [claim('godert-brothers')], 'confirmed', 'confirmed',
       'Margaret’s brother George, Co. F, 37th Indiana. He was killed near Dallas, Georgia (Pumpkinvine Creek), on 27 May 1864. The full date is used because the Indiana Adjutant General report confirms it independently. That report lists him as “John G. Godert, recruit.”')
person('anna-godert', 'Anna Godert Tholke', 'Godert', '', yr(26), (26, 51), 'F', conf='uncertain', note='Born a Godert; married Henry Tholke in 1871 (the entry adds “or June 21”); died 1875. Probably one of Johann and Margaret’s nine children, but not stated.')
person('henry-tholke', 'Henry Tholke', 'Tholke', '', '', (51,), 'M', conf='uncertain', note='Husband of Anna Godert, married 1871 per the calendar.')
person('mary-godert', 'Mary E. Godert Johnson', 'Godert', '1849-07-07', '1921-01-08', (9, 117, 118), 'F', 'w26999715', 'weurigh',
       src=[narr('12', 'Mary E. Godert was born on July 7, 1849, near Dillsboro, in Clay township, Dearborn county, Indiana. Mary was the sixth child of John and Margaret Godert'),
            narr('12', 'Mary married William P. Johnson on July 7, 1869. They were married at the home of John and Margaret Godert, parents of Mary, near Dillsboro'),
            narr('12', 'Mary E. (Godert) Johnson died at the home of her son, Charles Johnson, in Middletown, Ohio. Mary died on January 8, 1921, at the age of seventy-one years')],
       conf='confirmed', verdict='confirmed',
       note='RULING (conflict 9, resolved): the 1849 entry is her BIRTH and the 1869 entry the marriage — as the first pass suspected. '
       'The book settles it and explains the confusion: she was born 7 July 1849 and married William P. Johnson on 7 July 1869, the same month and day twenty years apart, '
       'so two entries sharing one calendar day read as two marriages. She is confirmed as the sixth child of Johann and Louisa Margaretha Godert, so both parent links are now stated. '
       'Widowed in 1881, she raised three sons alone; her daughters Flora and Daisy died young.')
person('william-p-johnson', 'William P. Johnson', 'Johnson', '', '', (118,), 'M', conf='likely', note='Husband of Mary Godert, married 1869.')
person('william-h-godert-1840', 'William H. Godert (d. 1840)', 'Godert', '', yr(123), (123,), 'M', conf='uncertain', note='A William H. Godert who died in 1840, probably a child of Johann and Margaret, who married in 1835. Not stated. A second William H. Godert died in 1888, which fits a family reusing a dead child’s name.')
person('william-h-godert-1888', 'William H. Godert (d. 1888)', 'Godert', '', yr(162), (162, 152), 'M', conf='uncertain', note='Died 1888. Probably the William of “William & Mary Godert,” married 1862. Probably a son of Johann and Margaret, but not stated.')
person('mary-wife-godert', 'Mary Godert (wife of William)', 'Godert', '', '', (152,), 'F', conf='uncertain', note='Known only from the 1862 marriage entry “William & Mary Godert.”')
person('garrett-falderman', 'Garrett Falderman', 'Falderman', '', '', (), 'M', src=[claim('weurigh-origin'), story('weurigh', 'She first married Garrett Falderman, and they had a son, Barnet, in 1831… never saw Garrett again.')], conf='likely', note='Margaret Weurigh’s first husband. His fate is unknown.')
person('barnet-falderman', 'Barnet H. Falderman', 'Falderman', yr(161), yr(212), (161, 212, 85), 'M', 'garrett-falderman', 'weurigh', [claim('weurigh-origin')], 'likely', 'book',
       'Margaret Weurigh’s son by Garrett Falderman, born 1831, per the book. The calendar’s “Barnet fl Falderman” (born 1831, OCR noise) and “Barnet H Falderman” (died 1901) are merged. He married Nancy in 1860.')
person('nancy-falderman', 'Nancy Falderman', 'Falderman', '', '', (85,), 'F', conf='likely', note='Wife of Barnet Falderman, married 1860. No maiden name.')
person('frank-g-falderman', 'Frank G. Falderman', 'Falderman', yr(192), yr(225), (192, 225, 132), 'M', conf='uncertain',
       note='Born 1868, died 1915. Probably Annie Tellas’s husband: the calendar’s “Frank & Anna Falderman” (1901) entry is marked as a death but is a couple, so most likely a marriage. Possibly Barnet’s son, but not stated.')
person('charles-bailey', 'Charles Bailey', 'Bailey', '', '', (1,), 'M', conf='uncertain', note='From the 1893 marriage “Charles & Anna Bailey.” The bride may be Annie Tellas, whose death is recorded as “Anna (Tellas) Bailey/Falderman,” but she would have been 17. Unconfirmed.')
person('samuel-bailey-1', 'Samuel T. Bailey I', 'Bailey', yr(53), yr(142), (53, 142, 158, 168), 'M', conf='uncertain',
       note='Born 1894, died 1963. Married Anne Ward in 1917 and Alma in 1934. Probably a son of Charles and Anna Bailey (and so possibly the soldier son for whom Annie Tellas was barred from Army nursing), but not stated.')
person('anne-ward', 'Anne Ward Bailey', 'Ward', yr(2), yr(187), (2, 187, 158), 'F', conf='likely', note='Wife of Samuel T. Bailey I, married 1917.')
person('alma-bailey', 'Alma Bailey', 'Bailey', '', '', (168,), 'F', conf='uncertain', note='Second wife of Samuel T. Bailey I, married 1934. No maiden name or dates.')
person('samuel-bailey-2', 'Samuel T. Bailey II', 'Bailey', '', '', (115,), 'M', conf='uncertain', note='Only a 1935 marriage entry. By the name, a son of Samuel T. I, but not stated.')
person('john-w-bailey', 'John W. Bailey', 'Bailey', yr(14), yr(55), (14, 55), 'M', conf='uncertain', note='Born 1896, died 1897. Probably a child of Charles and Anna Bailey, but not stated.')

# ---------------- Swango ----------------
person('henry-swango-1', 'Henry E. Swango I', 'Swango', yr(52), yr(88), (52, 88, 207), 'M', conf='likely', note='Husband of Alice Tellas, married November 1892 per the calendar.')
person('henry-swango-2', 'Henry E. Swango II', 'Swango', yr(63), yr(170), (63, 170), 'M', conf='uncertain', note='Born 1906, died 1908. By the name, probably a son of Henry I and Alice, but not stated.')
for pid, nm, b, dd, sex in [('roy-t-swango', 'Roy T. Swango', None, 96, 'M'), ('roy-c-swango', 'Roy C. Swango', 38, 109, 'M'), ('andrew-swango', 'Andrew I. Swango', None, 61, 'M'),
                            ('paul-swango', 'Paul C. Swango', 149, 138, 'M'), ('phyllis-swango', 'Phyllis Swango', None, 119, 'F'),
                            ('dolores-swango', 'Dolores F. Swango', 175, None, 'F'), ('vivian-swango', 'Vivian Swango', 193, None, 'F'), ('charles-i-swango', 'Charles I. Swango', 219, None, 'M')]:
    ix = tuple(i for i in (b, dd) if i is not None); living = dd is None
    person(pid, nm, 'Swango', yr(b) if b is not None else '', yr(dd) if dd is not None else '', ix + ((159,) if pid == 'roy-t-swango' else ()), sex, conf='uncertain',
           note='A Swango in the book’s calendar, most likely a descendant of Henry E. Swango I and Alice Tellas. No parents are given.' + (' Married “F Ethel” in 1915.' if pid == 'roy-t-swango' else '') + (' ' + POSS if living else ''), living=living)
person('ethel-thackery', 'F. Ethel Thackery Swango', 'Thackery', yr(47), '', (47, 159), 'F', conf='uncertain', note='Born a Thackery in 1897; probably the “F Ethel” who married Roy T. Swango in 1915. She may be one of John Franklin Thackery and Ida Price’s six or more children, but that is not stated.')
person('charles-h-swango', 'Charles H. Swango', 'Swango', '', '', (87,), 'M', conf='uncertain', note='Only a 1933 marriage entry, “Charles H & Ethel Swango.” That Ethel need not be Ethel Thackery.')
person('margaret-swango', 'Margaret Swango McDermott', 'Swango', yr(174), '', (174, 166), 'F', conf='uncertain', note='Born a Swango in 1899, so probably a daughter of Henry I and Alice, but not stated. Married Elmer J. McDermott in 1921; the entry reads “Elmer S. Margaret McDermott,” OCR for “&”.')
person('elmer-mcdermott', 'Elmer J. McDermott', 'McDermott', yr(79), yr(40), (79, 40, 166), 'M', conf='likely', note='Husband of Margaret Swango, married 1921.')
person('betty-mcdermott', 'Betty McDermott', 'McDermott', yr(27), yr(50), (27, 50), 'F', conf='uncertain', note='Born 1925, died 1927. Probably a child of Elmer and Margaret, but not stated.')
person('faye-chitwood', 'Faye E. Swango Chitwood', 'Swango', yr(58), '', (58, 82), 'F', conf='likely', note='Wife of Allen Chitwood. The entry “Allen & Faye (Swango) Chitwood” gives her maiden name. Born 1918; no death date found.')
person('allen-chitwood', 'Allen Chitwood', 'Chitwood', yr(197), yr(76), (197, 76, 82), 'M', conf='likely', note='Husband of Faye Swango.')
# RULING (conflict 12): 'inf-chitwood-1938' deleted — calendar index 82 is Allen and Faye's marriage.
# Note the first pass already used index 82 as their spouse link as well, which was self-contradictory.

# ---------------- Teke / Veit ----------------
person('lewis-teke', 'Lewis Teake (Teke)', 'Teke', '', '', (), 'M', src=[claim('name-origin'), claim('lena')], conf='likely', note='Lena Hunterman’s first husband, married 1842. John I took his surname as a boy. What became of him after about 1853 is unknown.')
person('william-e-teke', 'William Everett Teke', 'Teke', '', '1898-06-20', (106, 75), 'M', 'lewis-teke', 'helena', [claim('sheriff'), story('helena', 'They had three more children, including William Teke, who became sheriff of Dearborn County.')],
       'confirmed', 'confirmed',
       'RULING (conflict 8, resolved): died 20 June 1898, not 18 June. The book gives 20 June, and the Lawrenceburgh Register of 23 June 1898, reprinted beside it, '
       'reports he “died suddenly at one o’clock Monday morning” after being taken ill “shortly before 11 o’clock Sunday night.” Monday was 20 June 1898; '
       '18 June 1898 was a Saturday, so the calendar’s day cannot be right. He died in office, of heart disease, at his home in Lawrenceburg. '
       'John I’s half-brother, Dearborn County sheriff 1896–98, saloon and ice-house owner and corn merchant.')
person('wilhelmina-teke', 'Wilhelmina “Minnie” Nebrugge Teke', 'Nebrugge', '', '', (75,), 'F',
       src=[narr('3', 'On April 22, 1879, William married Wilhelmina “Minnie” Nebrugge at the home of her parents, John and Henrietta Nebrugge, near Dillsboro')],
       conf='confirmed', verdict='confirmed',
       note='RULING (conflict 12): wife of William E. Teke, married 22 April 1879. The book narrative names her parents and maiden name. '
       'The calendar entry behind this (index 75) is that marriage, not an infant birth.')
# RULING (conflict 12): 'inf-teke-1879' deleted — calendar index 75 is William and Wilhelmina's marriage,
# 22 April 1879 per the book narrative. Index 75 was also used as their spouse link, which was contradictory.
person('louis-h-teke', 'Louis H. Teke', 'Teke', yr(104), yr(186), (104, 186), 'M', conf='uncertain', note='Born 1847, after Lena married Lewis Teake in 1842, so he may be one of their three children, but not stated.')
person('margaret-luker', 'Margaret M. Luker Teke', 'Luker', '', yr(208), (208,), 'F', conf='uncertain', note='Died 1909. Married into the Teke family; her husband is not named.')
person('louis-veit', 'Louis Veit', 'Veit', yr(91), yr(216), (91, 216, 89), 'M', src=[story('helena', 'she married Louis Veit, a Hanover-born hotel and saloon keeper')], conf='likely', note='Lena’s second husband, a Hanover-born hotel and saloon keeper. After her death in 1876 he married Margaret Transier (1877).')
person('margaret-transier', 'Margaret Transier Veit', 'Transier', '', yr(176), (176, 89), 'F', conf='likely', note='Second wife of Louis Veit, married 1877.')
person('george-veit', 'George Veit', 'Veit', yr(66), yr(172), (66, 172), 'M', conf='uncertain', note='Born 1864, died 1866. Probably a child of Louis Veit, but not stated. Lena would have been 45.')

# ---------------- Thackery ----------------
person('eileen-anderson', 'D. Eileen Anderson Thackery', 'Anderson', yr(18), yr(20), (18, 20), 'F', conf='uncertain', note='Born 1929, died 1990. Married into the Thackery family; her husband is not named.')

# ---------------- Fratzke / Heick (obituaries and census, retold in the repo) ----------------
person('janice-fratzke', 'Janice Fratzke', 'Fratzke', '', '', (), 'F', 'wma', 'mae',
       [story('wma', 'Father of Bill and Janice.'), {'t': 'app.js CENSUS[fratzke]: 1950 U.S. Census, Ross Township, ED 45-89, sheet 48, lines 25–28 (William A., Mae, Bill 10, Janice 7)'}],
       'confirmed', 'confirmed', 'Bill’s sister, listed with her parents in the 1950 census. Her age then (7) implies a birth around 1942–43, but no birth date is entered. Her married name is not in the repo. ' + POSS, living=True, topic='Obituary relatives')
person('george-anglin', 'George Anglin', 'Anglin', '', '', (), 'M', src=[story('mae', 'Widowed in 1982, she remarried George Anglin')], conf='likely', verdict='book',
       note='Mae Heick Fratzke’s second husband, from her obituary as retold in STORIES and CLIPPINGS. Whether he is living is unknown.', topic='Obituary relatives')

# ---------------- People in the calendar with no stated tie to any branch ----------------
UNPLACED = [('luanna-newkirk', 'Luanna Newkirk', 4, None), ('benjamin-newkirk', 'Benjamin D. Newkirk', None, 36), ('marlin-newkirk', 'Marlin Newkirk', 189, None),
            ('donald-hadler', 'Donald Hadler', None, 6), ('earl-hadler', 'Earl C. Hadler', 77, None), ('frances-hadler', 'Frances Hadler', 150, None),
            ('daniel-zylov', 'Daniel E. Zylov', None, 7), ('pauline-holtkamp', 'Pauline Holtkamp', 12, None),
            ('loyd-carmichael', 'Loyd Carmichael', 13, None), ('marie-carmichael', 'Marie Carmichael', 17, None),
            ('ruth-guthrie', 'Ruth Guthrie', 15, None), ('ray-guthrie', 'Ray Guthrie', 151, None),
            ('william-redmon', 'William F. Redmon', None, 16), ('frieda-redmon', 'Frieda K. Redmon', 108, None), ('joseph-redmon', 'Joseph Redmon', 146, None),
            ('joseph-e-redmon', 'Joseph E. Redmon', None, 188), ('james-redmon', 'James R. Redmon', None, 210), ('misty-redmon', 'Misty Redmon', None, 131),
            ('donald-griffin', 'Donald L. Griffin', 25, None), ('alice-griffin', 'Alice M. Griffin', 54, None),
            ('donna-ketchum', 'Donna Ketchum', 28, None), ('charles-ketchum', 'Charles H. Ketchum', 215, None),
            ('margaret-jordan', 'Margaret M. Jordan', 39, None), ('clarence-jordan', 'Clarence G. Jordan', 60, 223),
            # 'margie-maurer' and 'francis-maurer' are no longer unplaced: the book's entry 1241 makes her
            # William McKinley and Allie's eldest and names him her husband (ruling, conflict 3).
            ('robert-maurer', 'Robert Maurer', None, 124),
            ('james-wuerth', 'James W. Wuerth', 59, None),
            ('harrell-aldrich', 'C. Harrell Aldrich', 137, 65), ('walter-aldrich', 'Walter Aldrich', None, 136), ('walter-d-aldrich', 'Walter D. Aldrich', None, 144),
            ('maurice-desseyn', 'Maurice H. Desseyn', 67, None), ('donald-desseyn', 'Donald Desseyn', None, 130),
            ('richard-herrold', 'Richard E. Herrold', 182, None), ('wilma-hillman', 'Wilma G. Hillman', 160, None), ('rita-truax', 'Rita J. Truax', 163, None),
            ('irene-robbins', 'C. Irene Robbins', 221, None), ('james-robbins', 'L. James Robbins', 206, None), ('timothy-robbins', 'Timothy Robbins', None, 179),
            ('dale-baker', 'C. Dale Baker', 195, None), ('luella-baker', 'A. Luella Baker', 209, None),
            ('franklin-jones', 'Franklin D. Jones', 203, 169), ('john-d-jones', 'John D. Jones', None, 127),
            ('evelyn-dodds', 'Evelyn Dodds', 101, None), ('rollin-dodds', 'Rollin Dodds', 147, None),
            ('gregory-williams', 'Gregory C. Williams', None, 153), ('robert-thomas', 'Robert Thomas', None, 126), ('lawson-allen', 'Lawson Allen', None, 120)]
for pid, nm, b, dd in UNPLACED:
    ix = tuple(i for i in (b, dd) if i is not None); living = dd is None
    extra = ''
    if pid == 'evelyn-dodds': extra = ' The calendar spells it “Eveiyn,” taken as OCR for Evelyn.'
    if pid == 'wilma-hillman': extra = ' Hillman is the book author’s surname, so she may be his relative.'
    if pid == 'marlin-newkirk' or pid == 'luanna-newkirk': extra = ' Benjamin D. Newkirk (d. 1990) may be a parent; not stated.'
    person(pid, nm, nm.split()[-1], yr(b) if b is not None else '', yr(dd) if dd is not None else '', ix, '', conf='uncertain',
           note='In the book’s calendar, so a descendant of John I and Margaret or a spouse of one, but the repo’s copy of the book data gives no parents or spouse.' + extra + (' ' + POSS if living else ''), living=living, topic='Unplaced')
# Couples with no dates beyond the event
for pid, nm, ix, ln in [('william-jones', 'William Jones', 134, 'Jones'), ('larry-gray', 'Larry Gray', 125, 'Gray'), ('carol-gray', 'Carol Gray', 125, 'Gray'),
                        ('ruth-herrold', 'Ruth Herrold', 69, 'Herrold')]:
    person(pid, nm, ln, '', '', (ix,), '', conf='uncertain', note='Known only from a couple entry in the calendar' + (' (“Larry & Carol Gray,” 1966, marked as a death but probably a marriage).' if 'gray' in pid else ' (“n. Richard & Ruth Herrold,” an infant who died in 1984).' if pid == 'ruth-herrold' else ' (marriage, 1932).') + ' ' + POSS, living=True, topic='Unplaced')
# RULING (conflict 12): 'inf-herrold-1984' deleted — calendar index 69 is Richard and Ruth's marriage.

# ---------------- relationships (spouses, and parent links the sources suggest but do not state) ----------------
C = cal
for a, b, ix, conf in [('john2', 'sophia-link', 3, 'likely'), ('jerry', 'rosa-spangler', 217, 'likely'), ('ray-tellas', 'elizabeth-ray', 198, 'likely'),
                       ('william-t-tellas', 'anna-pieper', 71, 'likely'), ('john-louis-tellas', 'anna-herbert', 92, 'uncertain'), ('john-louis-tellas', 'mabel-black', 181, 'uncertain'),
                       ('thomas-f-tellas', 'clara-koebbe', 121, 'likely'), ('frank-garrett-tellas', 'elizabeth-frank', 148, 'likely'), ('walter-thackery', 'anna-tellas-thackery', 80, 'likely'),
                       ('george-f-tellas', 'clara-wolsiffer', 84, 'uncertain'), ('henry-swango-1', 'alice-tellas', 207, 'likely'), ('frank-g-falderman', 'annie-tellas', 132, 'uncertain'),
                       ('charles-bailey', 'annie-tellas', 1, 'uncertain'), ('samuel-bailey-1', 'anne-ward', 158, 'likely'), ('samuel-bailey-1', 'alma-bailey', 168, 'likely'),
                       ('henry-tholke', 'anna-godert', 51, 'likely'), ('william-p-johnson', 'mary-godert', 118, 'likely'), ('william-h-godert-1888', 'mary-wife-godert', 152, 'likely'),
                       ('barnet-falderman', 'nancy-falderman', 85, 'likely'), ('roy-t-swango', 'ethel-thackery', 159, 'uncertain'), ('elmer-mcdermott', 'margaret-swango', 166, 'likely'),
                       ('allen-chitwood', 'faye-chitwood', 82, 'likely'), ('william-e-teke', 'wilhelmina-teke', 75, 'likely'), ('louis-veit', 'margaret-transier', 89, 'likely'),
                       ('dale-baker', 'luella-baker', 224, 'likely'), ('larry-gray', 'carol-gray', 125, 'uncertain'), ('richard-herrold', 'ruth-herrold', 69, 'likely'),
                       ('edward-f-tellas', 'florence-tellas', 165, 'likely')]:
    nfix = E[ix]['who'].strip().startswith(('n.', 'in.'))
    note = 'Couple named together in one calendar entry.' + (' The bride’s identification with this person is an inference.' if conf == 'uncertain' else '')
    # An "n."/"in." entry is a marriage (conflict 12), so it dates the link even though the extraction typed it b or d.
    rel('spouse', a, b, 'confirmed' if nfix else conf, (note + ' ' + NPREFIX) if nfix else note, [C(ix)],
        date=str(E[ix]['year']) if (E[ix]['type'] == 'm' or nfix) else '', verdict='confirmed' if nfix else 'book')
# ---------------- RULING (conflict 12, resolved): "n." and "in." are a garbled "m.", not "inf." ----------------
# The first pass read the 16 calendar entries whose name begins "n." or "in." as a garbled "inf." (infant)
# and created five infant people from them. That reading is wrong. The evidence:
#  1. All 16 name a COUPLE ("n. William & Wilhelmina Teke"), yet the extraction typed 14 of them as a BIRTH
#     and 2 as a DEATH. Two people cannot share one birth date; a couple sharing one date is an anniversary.
#  2. Four check against the book's genealogy, and every one is that couple's marriage, one day early:
#       index  75  William & Wilhelmina Teke      cal 21 Apr 1879  ->  book 22 April 1879
#       index 107  William & Allie Tellas         cal 21 Jun 1921  ->  book 22 June 1921
#       index  82  Allen & Faye (Swango) Chitwood cal 28 Apr 1938  ->  a 1938 marriage, not a death
#       (and in the fuller calendar, Desmond & Eileen Thackery  cal 29 Sep 1951 -> book 30 September 1951)
#     A one-day-early offset is exactly the skew measured for every other entry (see DAYNOTE, conflict 11).
#  3. The first pass itself already used indices 75, 82, 69 and 165 as SPOUSE links while also reading them
#     as infant births/deaths - the same entry used two contradictory ways.
#  4. Where the book does record infants it writes them out ("infant", entries 112, 122, 132, 134), and the
#     calendar renders those as a legible "inf of John & Sophia Tellas II" - which is why the two
#     inf-john2 records are kept. Nothing in the book gives William McKinley and Allie a 1921 infant:
#     entry 124 gives them six children, the eldest born March 1922.
# Deleted by this ruling: inf-wmck-1921, inf-edward-florence, inf-chitwood-1938, inf-teke-1879,
# inf-herrold-1984. Each is replaced by a marriage below or by a spouse link already present.
rel('spouse', 'wmck', 'allie', 'confirmed', NPREFIX + ' The book\u2019s entry 124 gives the marriage as Greensburg, 22 June 1921.',
    [C(107), gen('124', 'WILLIAM McKINLEY TELLAS ... m. Greensburg, Indiana, 22 June 1921, ALLIE MAE THACKERY')], date='1921-06-22', verdict='confirmed')
# Book-stated marriages for Allie's children and for Clyde's daughter (conflict 3).
for a, b, date, entry, quote in [
    ('francis-maurer', 'margie-maurer', '1941-10-25', '1241', 'm. Marshall, Michigan, 25 October 1941, FRANCIS "BUG" WILLIAM MAURER'),
    ('vernon-boyles', 'mildred-boyles', '', '1242', 'MILDRED LAMOYNE TELLAS ... m., div., VERNON D. BOYLES'),
    ('clare-ash', 'shirley-ash', '1946-01-01', '1243', 'm. near Letts, Indiana, 1 January 1946, CLARE AUSTIN ASH II'),
    ('richard-buell', 'betty-buell', '', '1244', 'm. Decatur co., Indiana, CHARLES "DICK" RICHARD BUELL'),
    ('earl-williams', 'marjorie-williams', '1947-05-25', '1271', 'm. Thompsonville, Michigan, 25 May 1947, CLARENCE "EARL" EARL WILLIAMS')]:
    rel('spouse', a, b, 'confirmed', 'RULING (conflict 3): the marriage is stated outright in the book, not inferred from a shared surname.',
        [gen(entry, quote)], date=date, verdict='confirmed')
rel('spouse', 'garrett-falderman', 'weurigh', 'likely', 'Margaret Weurigh’s first marriage, per the book.', [claim('weurigh-origin')], date='')
rel('spouse', 'lewis-teke', 'helena', 'likely', 'Married 1842, per the book.', [claim('lena')], date='1842')
rel('spouse', 'louis-veit', 'helena', 'likely', 'Lena’s second marriage, in the 1850s, per the book.', [claim('lena')], date='')
rel('spouse', 'george-anglin', 'mae', 'likely', 'Mae’s second marriage, after 1982, from her obituary as retold in the repo.', [story('mae', 'Widowed in 1982, she remarried George Anglin')], date='')
# Dropped from this list by the conflict 4 ruling: john1 -> dora-tellas, alice-tellas, margaret-may-tellas
# and william-t-tellas are now stated parent links on the person records, confirmed by the book's entries
# 14, 16, 17 and 18. Likewise w26999715 -> mary-godert, confirmed as the sixth Godert child by the narrative.
SUGGEST = [
           ('henry-swango-1', 'henry-swango-2'), ('henry-swango-1', 'margaret-swango'), ('samuel-bailey-1', 'samuel-bailey-2'), ('charles-bailey', 'samuel-bailey-1'),
           ('charles-bailey', 'john-w-bailey'), ('elmer-mcdermott', 'betty-mcdermott'), ('lewis-teke', 'louis-h-teke'), ('louis-veit', 'george-veit'),
           ('w26999715', 'anna-godert'), ('w26999715', 'william-h-godert-1840'), ('w26999715', 'william-h-godert-1888'), ('jfrank', 'ethel-thackery')]
for a, b in SUGGEST:
    rel('parent-suggested', a, b, 'uncertain', 'Suggested by surname, a “II” suffix or dates only. No passage in the repo states it, so it is NOT set in father/mother. Check against the book’s genealogy section before linking.', [], stated=False, verdict='open')

# ---------------- dedupe log: calendar entries matched to people already in the tree ----------------
MERGED = [('charles', (19, 180, 94), 'Calendar has birth 23 Jan 1868 and death 27 Sep 1942; the tree has 24 Jan and 28 Sep. Marriage 1 Jun 1891 against 3 Jun 1891 in the book claim.'),
          ('wmck', (0, 86), 'Birth and death agree with the tree.'),
          ('john1', (31, 214), 'Death agrees. Marriage 2 Dec 1864 against 1 Dec in the book and 30 Nov in the Bible note.'),
          ('margodert', (194, 70), 'Death 30 Mar 1905 against 31 Mar in the tree. Birth agrees.'),
          ('weurigh', (32, 49, 97), 'Birth and death agree. Marriage dated 5 June 1835, “or June 7th”.'),
          ('helena', (171, 199), 'Birth 13 Sep 1818 against 12 Sep in the tree. Death agrees.'),
          ('sarah', (178, 202), 'Birth 24 Sep and death 8 Nov 1955, against 25 Sep and 10 Nov in the tree.'),
          ('w26999715', (185, 105, 97), '“John E Godert” is Johann Godert. Birth 9 Oct and death 13 Jun 1879, against 10 Oct and 14 Jun.')]
dedupe = [{'existing': pid, 'name': TREE[pid]['name'], 'calendarEntries': [ev(i) for i in ix], 'note': n} for pid, ix, n in MERGED]

# integrity checks
ids = [p['id'] for p in people]; assert len(ids) == len(set(ids))
allids = set(ids) | set(TREE)
for p in people:
    for k in ('father', 'mother'): assert p[k] is None or p[k] in allids, (p['id'], p[k])
for r in rels: assert r['a'] in allids and r['b'] in allids, r
ABOUT = ('Collateral relatives staged for review, not yet loaded by the site. Built only from book and obituary material already in this repo '
         '(app.js EVENTS calendar, CLAIMS, STORIES, CLIPPINGS, CENSUS). The full book scan and obituary text captures are not in the repo. '
         'Person records follow the EXTRA schema in app.js. father/mother are set only where a source passage names the parent. '
         'Calendar dates are reduced to the year (see notes.json). Living or possibly-living people: name and year only, no contact details.')
json.dump({'_about': ABOUT, 'people': people}, open(os.path.join(OUT, 'people.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'_about': 'Spouse links (the person schema has no spouse field) and parent links that are suggested but not stated. Only links with statedInSource=true should be loaded as-is.', 'relationships': rels}, open(os.path.join(OUT, 'relationships.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'_about': 'Fact-check notes in the CLAIMS style: one per added person, with source passage, verdict (CLAIMS vocabulary), confidence (confirmed / likely / uncertain) and any conflict. dedupe lists calendar entries matched to people already in the tree.',
           'notes': notes, 'dedupe': dedupe}, open(os.path.join(OUT, 'notes.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(people), 'people;', len(rels), 'relationships;', len(dedupe), 'dedupe')
print(Counter(n['confidence'] for n in notes), Counter(r['type'] for r in rels))
print('possibly living:', sum(1 for n in notes if n.get('possiblyLiving')), 'conflicts:', sum(1 for n in notes if n.get('conflict')))
print('linked parents:', sum(1 for p in people if p['father'] or p['mother']))
# calendar coverage
covered = set()
for n in notes:
    for s in n['sources']:
        for m in re.finditer(r'\(“(.*?)”\)', s['t']): covered.add(m.group(1))
for x in dedupe:
    for c in x['calendarEntries']: covered.add(re.search(r'\(“(.*?)”\)', c).group(1))
for r in rels:
    for s in r['sources']:
        for m in re.finditer(r'\(“(.*?)”\)', s['t']): covered.add(m.group(1))
miss = sorted(set(e['who'] for e in E) - covered)
LEFT_OUT = {'C Matthew & Deborah Collins'}  # a 1987 couple entry: almost certainly living, name only, no tie to any branch
assert set(miss) == LEFT_OUT, miss
print('calendar names deliberately left out:', miss)
