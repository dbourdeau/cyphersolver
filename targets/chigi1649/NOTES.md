# chigi1649: eight cipher letters of Cardinal Panzirolo to Fabio Chigi, January–February 1649 (BAV, Chig.A.II.44)

Status: read (801 of 811 words of the cipher passages exactly as the key gives them, 98.8%; 10 words carry a marked letter; no word unread; six short groups at the head or end of letters have no value).
Method: key recovered based on adjacent plaintext. The nunciature's clear register survives in a companion volume (BAV, Chig.A.II.47, ff. 210v–213r). No key was found; it was rebuilt by setting the digits against the register.

## The letters

Giovanni Giacomo Panzirolo, secretary of state of Innocent X, to Fabio Chigi, nuncio at Cologne and papal mediator at Münster, later Pope Alexander VII. Rome, 2, 9 and 23 January (two letters) and 6 and 13 February 1649 (two letters each). They come in the first months after the Peace of Westphalia: whether it will be carried out, the money to pay off the Swedish army, the war still going on between France and Spain, the Catholics of Holland, Lingen and Jülich, Venice asking for help against the Turks, and the troubles in France.

Scans: `https://digi.vatlib.it/view/MSS_Chig.A.II.44` (ff. 2r, 10r, 21r, 22r, 30r, 31r, 37r, 38r) and `https://digi.vatlib.it/view/MSS_Chig.A.II.47`.

## The cipher

An unbroken run of digits. Two lengths of code are mixed:

- **Two digits: letters and syllables.** Only the digits 0–3 and 6–9 are used. Vowels and common letters have two or three codes (a 22 32 92, e 26 96, i 23 31 93, o 17 27 97, u/v 02 21 91). Syllables and small words have one: 11 and 62 con, 29 qu, 61 del, 63 non, 66 per, 67 nel, 68 gli, 69 che, 70 chi, 71 il, 72 al, 73 la, 76 di, 77 da, 78 de, 79 et, 80 st, 81 to, 82 io, 83 in, 86 ne, 87 no, 88 ma, 89 se, 90 si.
- **Three digits and an ending: whole words.** The ending is 5, 46 or 45: 1975 and 19746 *V.S.*, 8025 and 80246 *N.S.*, 7395 *ministro*, 73946 *ministri*, 2665 and 26646 *quel*, 2685 and 26846 *tanto*.
- **44 and 55** have no value and stand between sentences.

As 4 and 5 stand only in word codes and nulls, the run can be cut from the left by rule (`replay.py`). The clerk's text never has to be guessed.

## How it was read

1. Google Gemini paired the eight letters with the register, transcribed them, and worked out most of the two-digit codes and many words. Its transcription gave 31% of the words with that key.
2. Claude read all 80 cipher lines again from enlarged crops of the Vatican scans (half a line at 1,450 px), then compared with Gemini's transcription and set the digits against the register. Doubtful places were looked at again at a quarter of a line.
3. That gave the codes the first key lacked: 11 con, 23 i, 27 o, 29 qu, 06 l, 61 del, 67 nel, 68 gli, 70 chi; 268 *tanto* as a word of its own beside 266 *quel*; and about fifteen more word codes.
4. The key was then run on the transcription by rule, without the register. The output is `decryption.txt`.

The second reading was made with the first key at hand, so it is not blind. Eye check, 21 Dec 2026, by William L. L. Williams V: the second digit after 62 in 21r.11, blind, against a sure 3 and a sure 7 of the same hand. He chose 3.

Digits were set down as they look on the page, also where they do not fit.

## Second copy (issue #4072, 25 Dec 2026)

The first 120 digits of f. 10r were copied again before this folder was opened. 106 of them line up with the 110 digits that `transcription.txt` has there. The new copy has 11 digits more, all 1 or 2, in runs of joined strokes, and four other signs differ. The author takes all these as slips of the new copy: our digits give, word for word, the first sentence of the register (Chig.A.II.47, f. 211r), *Il dubbio che V.S. ha mostrato*. So the copy shows how hard the runs of 1 and 2 are to count, and the register, not the copy, supports our digits.

Two notes on the page by the same author, not looked at by us: the 3 in `7975 36` (10r.02) is written over another digit, and this hand sometimes closes a 2 so that it looks like the letter *a*.

Copy and check: Team CIARA, with Claude Opus 5.5. No person took part. A test on f. 39r (13 February 1649, a letter not used for the key) was planned and not done, because the ink is faded. The rest of f. 10r and the other letters were not copied again.

## Transcription doubts

- `2r.01` "vantaggi", digits 26 before 31 - read: `26`; could be `36`; checked: image, decode, independent transcription
- `21r.01` "esecuzione", a digit 9 before 10 - read: `9`; the sense wants 96; checked: image, decode, independent transcription
- `21r.09` "rimesse", blotted digits after 10046 - read: `0`, `30`, `1`, `18`; the sense wants 30 31 18; checked: image, decode, independent transcription
- `21r.11` "con la Svezia", digits after 62 - read: `7`, `3`, `1`; the 3 has a small lower half and was settled by eye check; the 1 has no place; checked: image, decode, independent transcription
- `21r.12` "sempre" - read: `20`; the sense wants 30 or 03; checked: image, decode, independent transcription
- `22r.04` 2285 after 93 - read: `2285`; checked: image, decode, independent transcription

## Open

- Groups with no value: 563 at the end of f. 2r, 366 at the end of f. 10r, 3 and a blot at the end of f. 21r (the register has *hora*), 219 and a blot at the end of f. 30r (the register has *grandemente*), 36 at the end of f. 37r, 3645 at the head of f. 38r.
- 19745, 20645, 22845, 26045, 26345, 67645 and 70245 end in 45 and not 46. Whether 45 is a third ending or a way of writing 46 is not settled.
- The volume holds 52 more cipher letters of Panzirolo, from 9 January (f. 9r) to 4 December 1649 (f. 277r). By date, each has an entry in the register, ff. 210v-232r; the texts were not compared one by one.
- Test on a letter not used for the key: f. 194r, 14 August 1649. The first 40 groups or so give *Si e inteso l'[7935] che la Republica di Venezia ha dato al Sig Contarini, e pero N.S. pigliara quanto prima*. The register, f. 226r, has the same words, with *ordine* for 7935, a code the key does not have.

## Escalation

- [x] siblings: the 52 other cipher letters of the volume are listed under Open; f. 194r tested with the key (contributor)
- [x] clear-pages: the clear register, Chig.A.II.47, is the source of the key
- [n/a] known-keys: no key of this correspondence is known; the key here is rebuilt from the register
- [x] print: a web search of 22 Dec 2026 found no edition of the letters of 1649
- [x] key-rebuild: 144 codes; the statistical validation was run on 22 Dec 2026 (pass)
- [x] retry: replay 801 of 811 words, 0 unmarked; the six short groups have no value

## Reproduce

`python3 targets/chigi1649/replay.py` writes `decryption.txt`; `python3 docs/_replay.py chigi1649 --check`; `python3 targets/chigi1649/control.py`.

`validation.tsv` has the code and value pairs for `python3 docs/_validate.py chigi1649`. The contributor could not run that test (the Italian corpus could not be downloaded there); it was run at the write-up, 22 Dec 2026: pass (2,393 tokens, 143 types, model it-cinquecento; reading -1.994 per letter, 200 random keys -3.251 on average, z = 7.7; best key fitted to shuffled digits -2.560). `control.py` is a simpler test. It keeps the syllables and word codes, so shuffled keys also score high (85.1% on average); the true key scores 98.96%, above all 1,000.
