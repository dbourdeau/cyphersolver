# Berlin to Moscow, SALAMBO radiogram 764, 16 December 1920: Łapiński on Polish policy

Status: in progress. Read in part: 52 of 111 words as received (46.8%); the corrected letters have not been looked for on the scan.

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

## Remaining gaps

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
catalogue entry. Andrew Beling, with AI agents, published the same order first, for `chicherin1920no7950` (20 December 2026). The radio operators of Division II made the intercept. The scans belong
to the archive and are not licensed with this folder.
