# Berlin to Moscow, SALAMBO radiogram 764, 16 December 1920: Łapiński on Polish policy; and radiograms 752 and 11116 in the same key

Status: in progress. Decoded, not read: all three texts are under 60% (no. 764 was shown as read in part until 29 December 2026). 52 of 111 words as received in no. 764, 35 of 78 in no. 11116, 20 of 98 in no. 752; the corrected letters have not been looked for on the scan.

## The document

Central Military Archive, Warsaw (CAW-WBH), Polish High Command Division II, I.301.8.660, part 6, PDF p. 67; part 6, PDF p. 68; part 6, PDF p. 69. Catalogue 12128,
16 December 1920, Viktor Kopp, Berlin → Georgy Chicherin, Moscow. [part 6 p. 67](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=67) · [part 6 p. 68](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=68) · [part 6 p. 69](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=69)

`transcription.tsv` has the project’s two independent transcriptions of 22 December 2026
(`research/hunt_2026-12-22/wbh_a/transcripts/`) side by side and the letters used here. Transcription A is the base. At
11 places where the two differ, the letter of transcription B is used because the reading needs it; with
transcription A alone 49 words stand. The groups were not compared with the scan in the review.

Continuation of no. 763 from Łapiński: the Poles want to delay the final peace until after the Silesian plebiscite; elections to a new Sejm are expected in March; Paderewski is to press for the recognition of Latvia.

## Key

One columnar transposition, 26 columns, 770 letters; the last three figures of the indicator give the length and the first
two the key number. The order is in `key.json`. `python decode.py` applies it, checks `decryption.txt` and
`reading.tsv`, and prints the count.

The same order is the one published for `chicherin1920no7950` (indicator 35526, the same key number 35). The contributor says that
the solver had no published order in its input and that the match was seen afterwards. The published order alone also
reads this wire. Two messages with separate losses giving one order of 26 columns confirms the order for both.

Places where the received groups do not have five letters (note column of `transcription.tsv`): group 1: pass A has 6 letters; group 20: pass A has 4 letters; group 42: pass A has 4 letters; group 54: pass A has 6 letters; group 60: pass A has 4 letters; group 71: pass A has 6 letters; group 74: pass A has 4 letters; group 99: pass A has 6 letters; group 112: pass A has 6 letters.

## How it was found, and controls

Found by Jacob Houtrouw’s solver (Claude) from the ciphertext alone: simulated annealing over column orders, widths 10
to 36, scored with a four-letter model of Russian. The contributor reports a plan sealed before the run; the review has not
seen the plan or the solver.

The review (25 December 2026) ran its own annealer, with a four-letter model built from other texts and with no column
order in its input, on the stream with the losses placed as in the issue: best run equals the issue order in 2 of the first 10 further restarts (0.833 a letter, next best 0.408; letters shuffled -0.26); the first 8 restarts missed it. The issue order scores 0.833; best random -0.501 (5,000 random orders).

## Reading

`reading.tsv` lists every word; `reading.md` and `translation.md` give the sentences. 54 words are corrected
(90 letters) and 5 unread. A corrected word is a hole in the count.

## Two more telegrams in key 35 (Bryce Adams, 28 December 2026)

The same order also stands in `chicherin1920no7950` and `kopp1920no707`. These two telegrams are kept here because this folder has the word lists in the same form.

### Catalogue 6717: radiogram 11116, 18 December 1920 (indicator 35512)

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 6, ff. 718-719, PDF pp. 18-19 (upper); Toruń 5319, relay 260 W122. [Scan](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=18). Georgy Chicherin, Moscow → Viktor Kopp, Berlin (for Ansky). Read in part: 35 of 78 words as received (44.9%), 41 corrected, 2 unread.

Ansky is to buy books and journals for the library of the Commissariat. The message has no loss: 512 letters, as the indicator says. The contributor found the whole order of 26 columns again from this ciphertext alone, which confirms key 35 a third time. The contributor reports 0 of 10,000 random orders and 0 of 10,000 shuffled texts as high, on the copy made before the key was applied; the scoring table is not public, so this was not repeated. The review's own script gives the posted output letter for letter.

[Transcription](6717/transcription.md) · [ciphertext](6717/ciphertext.txt) · [output of the key](6717/decryption.txt) · [words](6717/reading.tsv) · [reading](6717/reading.md) · [English](6717/translation.md) · `python 6717/decode.py --check`

### Catalogue 6890: radiogram 752, 15 December 1920 (indicator 35649)

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 6, ff. 756-758, PDF pp. 56 (lower) to 58 (upper); Toruń 5232, Berlin relay 215. [Scan](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=56). Viktor Kopp, Berlin → Georgy Chicherin, Moscow. Decoded, not read: 20 of 98 words as received (20.4%), 73 corrected, 5 unread. The sentences rest on corrected words and are provisional.

Continuation of no. 751 (key 34, `kopp1920no751`), which ends with the sentence on Kamieniecki. No. 752 repeats that sentence in another key, so the two copies check each other: *polqpra na osnove dokladov latyshskogo posla v Moskve o polojenii* stands in both, and 751 *russkii posol* is *rijskii posol* here. The second part is an addition to no. 750: Ionescu, the German emigrants in the plebiscite, and English proposals to give Poland the districts of Pless and Rybnik if the plebiscite is given up. These names are restorations by the review; the issue had left the passage open. The contributor reports 0 of 10,000 random orders and 0 of 10,000 shuffled texts as high, on the copy made before the key was applied; the scoring table is not public, so this was not repeated. The review's own script gives the posted output letter for letter.

[Transcription](6890/transcription.md) · [ciphertext](6890/ciphertext.txt) · [output of the key](6890/decryption.txt) · [words](6890/reading.tsv) · [reading](6890/reading.md) · [English](6890/translation.md) · `python 6890/decode.py --check`

## Remaining gaps

- 6717: 43 words with a corrected letter or unread - blocker: workable. Most are one letter (e/l, s/r, k/ch); look again at e and l on the scan.
- 6717: rlrjenoevu, before "for the library" - blocker: workable. Perhaps the name of the person to whom the books go.
- 6890: 73 corrected and 5 unread words - blocker: workable. Reception is poor: 54 letters lost, e/c, o/a, n/u and g/q not distinct in this hand.
- 6890: Words before Ionescu (s?oj?keii) - blocker: workable. The noun that Ionescu depends on: visit, proposal or plan.
- 6890: 54 lost letters - blocker: illegible. No second copy known.

- 54 corrected words, 90 letters - blocker: workable. Each letter has to be looked at on the scan: what the
  sheet really shows can change the transcription; what it does not show stays a reception error.
- 5 unread words - blocker: workable, same check.
- A second reception of this wire - blocker: workable; not searched for.

## Escalation

- [x] siblings - column orders in the repository’s `key*.json` files compared; the same order as `chicherin1920no7950`.
- [x] clear-pages - preamble and close read; no decipherment on the sheets.
- [x] known-keys - see siblings.
- [ ] print - Dokumenty vneshnei politiki SSSR and the Soviet-German document editions not searched for this text.
- [x] key-rebuild - order found again by the review.
- [ ] retry - corrected letters not yet compared with the scan.

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6 and 5.5: key, reading and translation (issue #3670, 24
December 2026, CC BY 4.0). The project’s second reader: the two transcriptions. Daniel Bourdeau and Cyphersolver:
catalogue entries. Bryce Adams with Antigravity (Gemini): catalogue 6717 and 6890 (issues #4814 and #4812, CC BY 4.0). Andrew Beling, with AI agents, published the same order first, for `chicherin1920no7950` (20 December 2026). The radio operators of Division II made the intercept. The scans belong
to the archive and are not licensed with this folder.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Viktor Kopp, Berlin, to Georgy Chicherin, Moscow, 15 December 1920](https://www.ww1ciphers.com/m/15631). 94% of the words of his text stand without brackets. Our own key on our own transcription gives 22% letter for letter. State kept.
