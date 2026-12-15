# Pre-registration: book test for the B.178 p.442 (BL Add MS 21838 fo.379) book code

Written 12 Nov 2026 BEFORE opening the text of any page of any candidate edition.
Seen so far: only bibliographic data (Sabin 19066-ish entry "8vo, pp. xii, 141, xxxii, 24 [36]";
Deane Papers note: 209-page pocket octavo, advertised 2 Mar 1782; TCP N13851 = Evans 17509 has 209
<pb> tags, of which I looked only at the tag list, not the text).

## The test items (from the key, transcription B178_p442_fo379_bookcode_key.txt)

| # | P | L | W | key word | book word expected |
|---|---|---|---|---|---|
| 1 | 1 | 16 | 6 | Gentlemen | Gentlemen |
| 2 | 5 | 1 | 3 | I | I |
| 3 | 59 | 16 | 6 | sent | sent |
| 4 | 71 | 4 | 2 | the | the |
| 5 | 58 | 6 | 9 | last | last |
| 6 | 37 | 3 | 9 | letter | letter |
| 7 | 115 | 26 | 1 | by | by |
| 8 | 106 | 2 | 3 | a | a |
| 9 | 108 | 20 | 2 | returned (+ed) | return |
| 10 | 108 | 3 | 2 | final (-ly) | finally |

Informative items (uncommon words): 1, 3, 5, 6, 9, 10. Items 2, 4, 7, 8 are very common words and
prove little on their own.

## Page rule
P = the printed arabic page number. "Reject the Introduction" = the roman-numbered front matter is
not counted; page 1 = first page of the main text. The Declaration and everything after it are
outside the book. Case is ignored.

## Line rule (for image tests)
Primary rule A: line 1 = first line of type below the running head / page-number line. The headline
(running title + page number) is NOT counted. Every other line of type counts: letter headings,
datelines, addresses, salutations, subscriptions, signatures, footnote lines. The catchword /
signature-mark line at the foot is NOT counted.
Secondary rule B (reported, not used for the verdict unless A fails and B passes): as A but the
headline counts as line 1.

## Word rule
Word = a space-separated token on the printed line; punctuation ignored; "&" and "&c." count as
words; a word hyphenated across a line end belongs to the line on which it starts (it is word 1 of
nothing on the next line, i.e. the continuation fragment is not counted).

## Tests and pass bars

Tier A (text only, TCP N13851 keyed text, page breaks only, no line breaks):
the book word must occur on printed page P. PASS = at least 9 of 10 items, including at least 5 of the
6 informative items.

Tier A2 (supporting, not a verdict): for each hit, the token position t on the page (1-based,
whitespace tokens of the TCP page text) compared with the expected position ((L-1)*k + W) with a single
words-per-line k fitted over all items; reported as a plausibility check only.

Tier C (exact, page images): line and word counted by eye under rule A. PASS = at least 7 of 10 exact
(same page, line and word). This is the real test of the edition and of the counting rule.

Each candidate edition is tested once per tier. Anything after that is labelled exploratory.
