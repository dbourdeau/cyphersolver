# R3-019 DESIGN v1.0 (frozen before the census data are downloaded), 12 Dec 2026 UTC

AI work (Claude Opus sub-agent). No person checked each record by hand.

## Question
How many numeric cipher passages does the Edizione Nazionale of Mazzini's Epistolario (archive.org OCR) print, how many are resolved by the editors (inline [reading] or a note), and how many are bare? If a bare passage of 40+ groups exists, can it be read?

## Premise check (done on vol. 65 only, the positive-control volume) [measured]
The print format is a verse book cipher: Roman numeral = line of a key poem, Arabic numbers = letter positions in that line (Mazzini explains it himself, vol. 65 leaf 328: "S'ode a destra uno squillo di tromba" -> martedì = 1. 27. 5. 10. 9. 4. 3. 18). The row's "6+ numeric groups" pattern was replaced by a dotted-group pattern (scripts/census.py).
Disclosure: the dry run on vol. 65 showed one bare L-band passage there (leaf 248, 74 groups, "Indirizzi, se non li aveste."). Vol. 65 is therefore NOT unseen test data. The other 56 Epistolario volumes are unseen at freeze.

## Data
57 Epistolario volumes on archive.org (identifiers in s1_freeze/epist_ids.txt), _hocr_searchtext.txt.gz plus _hocr_pageindex.json.gz. Byte budget: 16.8 MB measured by HEAD (sizes.txt) + page indexes (~0.4 MB) against the 25 MB cap. Not on archive.org: Epistolario volumes in Scritti vols 4?, 22, 36, 81 (Epist. L) and every volume after 94 (Epist. LIX onward): out of scope, listed as a gap.

## Census method (frozen scripts: scripts/census.py, scripts/summarise.py)
- group = Roman numeral (OCR variants 1/l/i accepted) or 1-2 digit number followed by '.'; run = 4+ groups with 3+ Arabic numbers in 1..45; passage = runs on one page within 200 characters.
- status: INLINE (a [ follows within 40 chars), NOTE (cue word in a footnote-like line on that page or the next), else BARE.
- dedup: S band exact match; M/L bands difflib ratio >= 0.6 and length within x1.5.
- bands: S 4-9 groups, M 10-39, L 40+.
- First automated pass is the figure of record. A manual (AI) review then reads every L-band and M-band passage in context and lists each change of status as an emendation with the reason (false positive, OCR duplicate, note missed, etc.). Both figures are reported.

## Controls (census)
- POSITIVE (3 items, pass = 3/3 found, because with 3 items one miss would be 33%): (1) vol. 65 leaf ~224 passage with Valleggia's note (expected NOTE); (2) vol. 65 leaf ~225 [moto] [popolo] (expected INLINE); (3) the vol. 79 passage whose note says "nell'autografo è svelato il cifrario" (expected found, status non-BARE). If any is not found: census VOID.
- NEGATIVE (false-positive rate): the manual review reports precision = true cipher passages / all L+M passages flagged. If precision < 0.8 the automated counts are reported only as upper bounds.
- KILL (row): text route over 25 MB (our cap), or no numeric cipher run in the first five volumes downloaded other than 65.

## Decoding (only if a bare L-band passage exists)
- Key = letters at (line, position) of the key poem. Built ONLY from editor-resolved passages of the same correspondent/period (constraint table), or from identification of the poem itself if the constraints single out a printed poem text that can be fetched; the poem text and the transcription of the bare passage are frozen and stamped before one decode.
- Held-out: one editor-resolved passage of 10+ letters left out of the key build; decoded and scored against the editors' reading letter by letter (unknown key cells count as wrong). Pass: >= 65% (project line).
- Bare passage: decoded once (figure of record); report coverage (letters with a key cell) and the reading.
- Shuffles: 5,000 permutations of the key-table letters at seeds 20261112 and 7; statistic for the held-out = letters correct; statistic for the bare passage = mean letter-bigram log-probability from a bigram model trained on the Epistolario OCR (excluding the letter itself). Also 5,000 shuffles of the bare ciphertext group order decoded with the real key (shuffled-ciphertext control); report the rank of the real decode in each. Pass for a claimed reading: held-out >= 65% AND real decode beats >= 99% of both shuffle sets at both seeds.
- Passages under 40 groups are not decoded as test items (may serve as key evidence only).

## Outcomes
- No bare passage at all after review: stamped NULL census.
- Bare L passage but key not recoverable: census result + "bare, unread" list.
- Reading passes all controls: a LEAD reading (never a find) pending Malcolm's checks (DECODE, Cyphersolver live, image check of the printed page).
