Status: read in part, open avenues. 20 of 24 cipher words sure (83.3%), 3 probable, 1 open. Key and first seven words: Brice Dudout (PR #1591, 9 Dec 2026). Thirteen more words, 4 = i and the hook = a: Joshua Farrow (warrofua) with Claude, issue #4240, 26 Dec 2026, CC BY 4.0. No person has checked the reading.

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
| 2, and a hook ɲ | 3 | 4 | 5 | 6 (66 = w) |

The signs are the numerals of the same scribe, as in the red item numbers 28-37 of the urine list on f. 50r:
2 is z-shaped, 3 is a z with a descender, 4 a looped v, 5 h-like, 6 sigma- or G-like. The first pass (28 Oct) took
these for odd letters ("y 6 z", "G"), which is why it did not see digits. On f. 163r a display form of 2 looks like
a hooked n (ɲ). The cipher is used for single words, mostly in the bold display script of recipe headings, and for
"shameful" or magical subjects: a trick to look leprous, a blood charm, a childbirth charm, a charm "for wicked
wights", a loss of "kynde" (sexual potency). Vowel-only substitution of this kind is a known device in late medieval
recipe books; no exact parallel with the same numbering (a=2 ... u=6) was checked.

## Cipher words

[words.tsv](words.tsv) (signs, reading, grade), [key.json](key.json), [decryption.txt](decryption.txt) (made by `decode.py`), [reading.md](reading.md) (sentences with modern English).

| | words | share |
|---|---|---|
| sure | 20 | 83.3% |
| probable (swewenge, maris, swiv[i]ng) | 3 | |
| open (f. 143r) | 1 | |

The short-text floor allows 2 holes; there are 4. So the class is "read in part".

The first list (9 Dec 2026, `transcription.txt` and `dudout/`) is kept as it was. It is corrected in four places:

- f. 163r b: `TRɲ63LETH` is `T R ɲ 6 3 L 4 T h 3`, and the cipher goes on for eight words: for childe, binde this to hur righte thie.
- f. 163r a: "wycked wightes" is cipher too.
- f. 111r b: `SC6e6NT` is `S 6 6 4 6 N g`.
- f. 50r: the odd words are cipher in the same numerals (swewenge, woman, cownte), and a fourth stands at the top of column b (maris).

## Evidence for the key

- 4 = i: the loop with a tail is the scribe's own 4. It stands in the item numbers 24 (f. 49v) and 34 (f. 50r), and as "The 4the Experimente" on f. 143r (seen at review).
- The hook = a gives a word in all three places: woman, maris, travelithe.
- F. 111v has in clear, in the same hand, "ffor a woman that travelithe for childe" (contributor; not looked at in review).
- F. 158r: the charm under the cipher heading is the one that f. 102v has under the clear heading "To staunche blode".
- Control by the contributor: of the 120 ways to give a, e, i, o, u to the five numerals, this one gives all ten cipher words that also stand in clear in the book; the next best gives five. The script was not sent, so it was not run at review.

## Checked at review (26 Dec 2026, AI agent for the maintainers)

Pages 50r, 111r, 143r and 163r were compared with the Huntington images. The signs of the new sure words are as given. On f. 111r the first 6 is joined to the S and the i of "-ing" is not written. The 4 of "maris" is not clear.

## The four open words read again (29 Dec 2026)

Brice Dudout, with Claude, looked at the four open words on the full-size images, about 5,800 x 7,200 px (issue #4881). No word changes: 20 of 24 sure, 4 holes. With *swewenge* accepted it would be 21 of 24 and 3 holes, still over the short-text floor.

- f. 50r b: the sign in *maris* is a spiral without a tail or foot. It does not look like the scribe's 4, so the word rests on its sense.
- f. 111r b: the 4 of *swiv[i]ng* is the same as a plain 4 two lines below, and both 6 are clear. There is no sign for the second i.
- f. 143r a: t or l; a stroke from the line above touches the sign.

One model reader, who knew the proposed words. The volume was not searched again for other words.

## Prior art

The Huntington's Verso commentary says that f. 163r swaps vowels for numbers; it has no table and no reading. The catalogue lists folios only. Not seen: Hanna's handlist, eTK/eVK, the printed Dutschke catalogue.

## Remaining gaps

- f. 143r a, `B 2 ? d r y` - blocker: illegible; one crossed stroke, t or l
- f. 111r b, swiv[i]ng - blocker: too-short; one i is not written
- f. 50r a, swewenge - blocker: too-short; every sign has a value, but the spelling with e is not found elsewhere
- f. 50r b, maris - blocker: illegible; on the full-size image the sign is a spiral without a tail or foot and does not look like the scribe's 4 (Brice Dudout, 29 Dec 2026)
- words with only a 4 may have been missed in the page sweep, because the 4 looks like an e - blocker: workable

## Open avenues

- A second sweep of the volume for words with the looped 4.
- *swewenge* or *sweving* in other Middle English texts, and a clear parallel of the urine list for *maris*.

## Escalation

- [x] siblings: whole volume swept once (392 images), eight pages looked at again
- [x] clear-pages: f. 111v and f. 49v have the same words in clear; f. 102v has the charm of f. 158r under a clear heading
- [x] known-keys: the scribe's own numerals
- [x] print: catalogue, DS9605, Verso commentary (system named, no table, no reading)
- [x] key-rebuild: 4 and the hook added
- [ ] retry: second sweep for the looped 4

## Transcription doubts

- f. 50r b, `M ɲ R 4 S` - read: maris {probable}; checked: image, decode; a spiral without a tail or foot on the full-size image (29 Dec 2026)
- f. 111r b, `S 6 6 4 6 N g` - read: swiv[i]ng {probable}; checked: image, decode; both 6 clear on the full-size image (29 Dec 2026), no sign for the second i
- f. 143r a, `B 2 ? d r y` - read: open; checked: image, decode; crossed stroke, t or l

## Credit

Key and first seven words: Brice Dudout, with AI agents. Further words, 4 = i and the hook: Joshua Farrow, with Claude. First pass (28 Oct 2026) located ff. 163r and 111r.
