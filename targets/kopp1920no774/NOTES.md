# Berlin to Moscow, SALAMBO radiogram 774, 17 December 1920: money for Upper Silesia and a new cipher; and radiograms 797 and 484 in the same key

Status: in progress. Read in part: no. 774, 71 of 109 words as received (65.1%). Decoded, not read (under 60%): no. 797, 54 of 146, and no. 484, 13 of 43. All three together: 138 of 298 (46.3%). For no. 774 the corrected letters have not been looked for on the scan.

## The document

Central Military Archive, Warsaw (CAW-WBH), Polish High Command Division II, I.301.8.660, part 6, PDF p. 90; part 6, PDF p. 91; part 6, PDF p. 92. Catalogue 12131,
17 December 1920, Berlin (signed Cherniak) → Moscow (Comintern, Registrupr, cipher department). [part 6 p. 90](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=90) · [part 6 p. 91](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=91) · [part 6 p. 92](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=92)

`transcription.tsv` has the project’s two independent transcriptions of 22 December 2026
(`research/hunt_2026-12-22/wbh_a/transcripts/`) side by side and the letters used here. Transcription A is the base. At
14 places where the two differ, the letter of transcription B is used because the reading needs it; with
transcription A alone 63 words stand. The groups were not compared with the scan in the review.

To the Comintern: a printing press and one and a half million German marks are needed for the work in Upper Silesia (Paul Levi, Strunsky). To the Registrupr and the cipher department: telegrams for Vasiliev cannot be deciphered, and a new common cipher is wanted. Signed Cherniak.

## Key

One columnar transposition, 27 columns, 732 letters; the last three figures of the indicator give the length and the first
two the key number. The order is in `key.json`. `python decode.py` applies it, checks `decryption.txt` and
`reading.tsv`, and prints the count.

Places where the received groups do not have five letters (note column of `transcription.tsv`): group 51: pass A has 6 letters.

## How it was found, and controls

Found by Jacob Houtrouw’s solver (Claude) from the ciphertext alone: simulated annealing over column orders, widths 10
to 36, scored with a four-letter model of Russian. The contributor reports a plan sealed before the run; the review has not
seen the plan or the solver.

The review (25 December 2026) ran its own annealer, with a four-letter model built from other texts and with no column
order in its input, on the stream with the losses placed as in the issue: 5 of 8 restarts gave the issue order exactly (0.582 a letter; letters shuffled -0.358). The issue order scores 0.582; best random -0.687 (5,000 random orders).

## Reading

`reading.tsv` lists every word; `reading.md` and `translation.md` give the sentences. 37 words are corrected
(47 letters) and 1 unread. A corrected word is a hole in the count.

## Two more telegrams in key 28 (Bryce Adams, 28 December 2026)

They show key 28 in use from 13 November to 20 December 1920.

### Catalogue 6719: radiogram 797, 20 December 1920 (indicator 28944)

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 6, PDF pp. 22-24 (upper); Toruń 5369, Berlin relay 288 W206. [Scan](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=22). Viktor Kopp, Berlin → Georgy Chicherin, Moscow. Read in part: 54 of 146 words as received (37.0%), 70 corrected, 22 unread.

Continuation of no. 796 (another key, `kopp1920no796`). Poland tries to unite Romania, Hungary, Finland, Estonia and Latvia; a compromise with Lithuania and Czechia is needed, but Czechia holds the Teschen question to be settled; Sapieha on Upper Silesia. *Litvoi*, *Chehiei* and *emigrantov* are restorations by the review; the issue had left them open. The contributor reports 0 of 10,000 random orders and 0 of 10,000 shuffled texts as high, on the copy made before the key was applied; the scoring table is not public, so this was not repeated. The review's own script gives the posted output letter for letter.

[Transcription](6719/transcription.md) · [ciphertext](6719/ciphertext.txt) · [output of the key](6719/decryption.txt) · [words](6719/reading.tsv) · [reading](6719/reading.md) · [English](6719/translation.md) · `python 6719/decode.py --check`

### Catalogue 6904: radiogram 484, 13 November 1920 (indicator 28342)

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 7, f. 879, PDF p. 39; Toruń 2753, Berlin relay 116 W90. [Scan](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=39). Berlin (signed Belenky, sent by Viktor Kopp) → Moscow (Comintern, for Tomsky). Read in part: 13 of 43 words as received (30.2%), 29 corrected, 1 unread.

Belenky to Tomsky at the Comintern: a general meeting of a union with 2,500 members on 7 November condemned Amsterdam and asks to take part in the congress of the Red trade unions. The whole sheet was read again in the review and 25 letters changed; the reading then has one unread word. (The issue read a meeting of 30 October.) The heading seems to have no. 489; the catalogue has 484. The contributor reports 0 of 10,000 random orders and 0 of 10,000 shuffled texts as high, on the copy made before the key was applied; the scoring table is not public, so this was not repeated. The review's own script gives the posted output letter for letter.

[Transcription](6904/transcription.md) · [ciphertext](6904/ciphertext.txt) · [output of the key](6904/decryption.txt) · [words](6904/reading.tsv) · [reading](6904/reading.md) · [English](6904/translation.md) · `python 6904/decode.py --check`

## Remaining gaps

- 6719: 70 corrected words - blocker: workable. Compare pp. 23 and 24 with the scan; g/q, u/n and e/l first.
- 6719: 22 unread pieces - blocker: workable. The longest follows "in Romania" (51 letters).
- 6719: 13 lost letters - blocker: illegible. No second copy known.
- 6904: 29 corrected words - blocker: workable. Mostly one or two letters; a second look at h, k and e on the scan.
- 6904: shociprvma, the name of the union - blocker: workable. Unread.
- 6904: 13 lost letters - blocker: illegible. No second copy known.

- 37 corrected words, 47 letters - blocker: workable. Each letter has to be looked at on the scan: what the
  sheet really shows can change the transcription; what it does not show stays a reception error.
- 1 unread word - blocker: workable, same check.
- A second reception of this wire - blocker: workable; not searched for.

## Escalation

- [x] siblings - column orders in the repository’s `key*.json` files compared; none is this one.
- [x] clear-pages - preamble and close read; no decipherment on the sheets.
- [x] known-keys - see siblings.
- [ ] print - Dokumenty vneshnei politiki SSSR and the Soviet-German document editions not searched for this text.
- [x] key-rebuild - order found again by the review.
- [ ] retry - corrected letters not yet compared with the scan.

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6 and 5.5: key, reading and translation (issue #3674, 24
December 2026, CC BY 4.0). The project’s second reader: the two transcriptions. Daniel Bourdeau and Cyphersolver:
catalogue entries. Bryce Adams with Antigravity (Gemini): catalogue 6719 and 6904 (issues #4815 and #4816, CC BY 4.0). The radio operators of Division II made the intercept. The scans belong
to the archive and are not licensed with this folder.
