Status: in progress (maintainer review, 9 Dec 2026): key found (PR #1591, Brice Dudout); 7 read of 10 cipher words by the
sure-words rule (the contributor counted 8: 'traveleth' rests on a display sign read from context). f. 143r and the
image check of the 163r sign are still workable, so this is not yet a finished partial.

# HM 64 (catalogue 835): astrological and medical compilation with cipher words

Huntington Library mssHM 64, English, c. 1485-1499, 196 paper leaves, Latin and English, secretary script. The catalogue
(Dutschke; repeated on the [HDL record](https://hdl.huntington.org/digital/collection/p16003coll14/id/1503)) says
"occasional words written in cipher (e.g. ff. 50, 102v, 111, 143, 163)". The Huntington's own commentary
(Verso, "forbidden texts") says vowels were swapped for numbers in a childbirth charm on f. 163r; it gives no table
and no reading. No reading was found in the catalogue, DS record DS9605 or a web search.

## System

Vowels are replaced by the scribe's own Hindu-Arabic numerals, counted from 2; consonants stay in clear:

| a | e | i | o | u/v |
|---|---|---|---|---|
| 2 | 3 | 4 (inferred) | 5 | 6 |

The signs are the numerals of the same scribe, as in the red item numbers 28-37 of the urine list on f. 50r:
2 is z-shaped, 3 is a z with a descender, 4 a looped v, 5 h-like, 6 sigma- or G-like. The first pass (28 Oct) took
these for odd letters ("y 6 z", "G"), which is why it did not see digits. On f. 163r a display form of 2 looks like
a hooked n (ɲ). The cipher is used for single words, mostly in the bold display script of recipe headings, and for
"shameful" or magical subjects: a trick to look leprous, a blood charm, a childbirth charm, a charm "for wicked
wights", a loss of "kynde" (sexual potency). Vowel-only substitution of this kind is a known device in late medieval
recipe books; no exact parallel with the same numbering (a=2 ... u=6) was checked.

## Cipher words in the volume

All 392 page images (1r-196v) were swept at 1100 px, then candidates checked at full resolution (ff. 50r, 102v,
105v, 111r, 143r, 158r, 163r). Full transcription in `transcription.txt`, reading in `dudout/hm64_reading.md`, key in
`dudout/hm64_key.json`.

| folio | context | cipher | reading |
|---|---|---|---|
| 102v a | "For to make won to seme a ___" | M3SELL | mesell (a leper) |
| 102v b | "Take ___ & do hit in thy potages ..." | C3R6SE | ceruse (white lead) |
| 102v b | "... & he shall seme ___" | M3SEL | mesel |
| 158r b | "A good ___ to ___ ___" | CH2RM3 ST2NCH3 BL5D3 | charme to stanche blode |
| 163r b | "For a woman that ___ [of] childe" | TRɲ63LETH | traveleth (is in labour) |
| 163r a | "Here is a ___ for wicked wights" | ch3rm3 | cherme (= charme) |
| 111r b | "... lost here kynde by sykenys or by ___" | SC6e6NT | unresolved (key gives "scueunt") |
| 143r a | "... kepe the from lecherye. ___" | 2B2?d2? | unresolved (cursive; may be a note) |

f. 158r is new (not in the catalogue's list); the f. 158r charm text that follows the cipher heading is the same
"Jhesu that was in Bethleem born" blood charm that f. 102v gives under the clear heading "To staunche blode", which
confirms "charme to stanche blode". f. 143r line 2 is a cipher-like word the first pass missed. On f. 50r (urine list,
items 35-36) three words look disguised ("late ___ ___", "of a ___", "sikenes of the ___") but use dots and loops,
not the numerals; they are left unresolved and may not be cipher. ff. 50v, 102v (rest), 111v, 143v, 163v: no cipher word.

## Reading status

Contributor's count (see the review count below: 7 of 10): sure 8 of the 10 certain cipher words (0.80); with the three doubtful f. 50r words, 8 of 13 (0.62). The key was fixed
on ff. 102v and 163r; the f. 158r heading, found later, checks e=3 three times and adds a=2 and o=5. With five vowel
values and single words in a known context, no statistical test against shuffled keys was run: the evidence is that one
key gives English words that fit every recipe heading. Not "read" in the 95 % sense because of 111r and 143r.

## Review count (9 Dec 2026, maintainer)

Under the sure-words rule (README Conventions, 19 Nov 2026) a word whose value rests only on the text's own context is a
hole. In TRɲ63LETH the first vowel sign ɲ is a display form found only here and is read 2 = a from context (the reading
file itself marks it {probable}), so 'traveleth' is a hole: **7 read of 10 cipher words (0.70)**. The short-text floor
(at most 2 holes under 40 words) does not hold. The three f. 50r words are not counted either way. The key was fixed on
102v and 163r and checked on one later-found heading (158r): a small out-of-sample check, no statistical test.
Prior art: the Huntington's Verso commentary already said that vowels are swapped for numbers on f. 163r (no table, no
reading), so the system was known before the key was found here.

## Gaps

- f. 111r `SC6e6NT`: the key gives "scueunt". A guess "sweven(ing)" (dreams, i.e. nocturnal emission, a classic way to
  "lose kynde") fits the sense but not the signs.
- f. 143r `2B2?d2?`: small cursive; first sign may be a p with a stroke (pro/per). Needs a better reading of the hand.
- f. 50r: decide whether the three odd words are a second device or just an unusual hand.

## Remaining gaps
- f. 163r 'traveleth', the sign ɲ - blocker: too-short; display form found only here; an enlarged image check against the scribe's display 2 may settle it (HDL images not reachable from the review session)
- f. 111r SC6e6NT - blocker: too-short; single occurrence, the key gives 'scueunt'; no repeat or parallel text
- f. 143r 2B2?d2? - blocker: illegible; small cursive, two signs unread; a closer reading of the hand is still possible
- f. 50r items 35-36, three odd words - blocker: illegible; dots and loops, not the numerals; not shown to be cipher

## Escalation
- [x] siblings: whole volume swept (392 images), every cipher word listed above
- [n/a] clear-pages: no clear copy of the cipher words exists; the 158r charm text matches the clear 102v charm, used as a check
- [n/a] known-keys: no other key of this scribe or manuscript is known
- [x] print: Dutschke catalogue, DS9605, the Huntington's Verso commentary (system named, no table, no reading)
- [x] key-rebuild: one vowel key from the scribe's numerals (f. 50r); i=4 inferred, unattested
- [ ] retry: image check of ɲ (163r) and of f. 143r line 2 at full resolution, not done at review

## Transcription doubts
- ɲ (163r b, heading) - read: 2 (a); checked: decode; display form found only here, context 'traveleth'; image not re-checked at review, stays probable
- 2B2?d2? (143r a, line 2) - read: unresolved; checked: image (contributor), decode; first sign may be p with a stroke; two signs unread
- e (111r b, SC6e6NT, the lowercase e) - read: e; checked: image (contributor), decode; the word gives no sense with the key
- f. 50r items 35-36 - read: not counted; checked: image (contributor); dots and loops unlike the numerals

## Outcome

Key recovered from the ciphertext and context (vowel numerals of the scribe); 7 read of 10 cipher words at review
(contributor: 8 of 10). In progress until 143r and the 163r sign are checked on the image.
First pass (28 Oct 2026, Claude Sonnet 5.5) located 163r and 111r; this pass (9 Dec 2026, Brice Dudout with Claude Opus
5.5 in Claude Code, page sweep by Claude Sonnet) found the rest, the key and the reading.
