# Berlin to Moscow, SALAMBO radiogram with indicator 50437, 20 November 1920: no money for the Azerbaijani students

Status: in progress. Read in part: 46 of 73 words as received (63.0%); the corrected letters have not been looked for on the scan.

## The document

Central Military Archive, Warsaw (CAW-WBH), Polish High Command Division II, I.301.8.660, part 7, PDF p. 27. Catalogue 12137,
20 November 1920 (received), Viktor Kopp, Berlin → Moscow. [part 7 p. 27](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=27)

`transcription.tsv` has the project’s two independent transcriptions of 22 December 2026
(`research/hunt_2026-12-22/wbh_a/transcripts/`) side by side and the letters used here. Transcription A is the base. At
6 places where the two differ, the letter of transcription B is used because the reading needs it; with
transcription A alone 43 words stand. The review compared the first 50 or so groups with the scan (part 7, p. 27): each stands as at least one of the two transcriptions has it, with o/v, n/u and e/c often alike in this hand.

Ali writes to Ziya Bey that the Azerbaijani students are in extreme need; Kopp adds that he has no allocation for them, and Shipek that he has no money for Milius, who arrived today.

## Key

One columnar transposition, 26 columns, 437 letters; the last three figures of the indicator give the length and the first
two the key number. The order is in `key.json`. `python decode.py` applies it, checks `decryption.txt` and
`reading.tsv`, and prints the count.

The same order is the one published for `kopp1920no627` (indicator 50999, the same key number 50). The contributor says that
the solver had no published order in its input and that the match was seen afterwards. The published order alone also
reads this wire. Two messages with separate losses giving one order of 26 columns confirms the order for both.

Places where the received groups do not have five letters (note column of `transcription.tsv`): group 54: pass A has 6 letters; group 58: pass A has 4 letters; group 67: pass A has 6 letters.

## How it was found, and controls

Found by Jacob Houtrouw’s solver (Claude) from the ciphertext alone: simulated annealing over column orders, widths 10
to 36, scored with a four-letter model of Russian. The contributor reports a plan sealed before the run; the review has not
seen the plan or the solver.

The review (25 December 2026) ran its own annealer, with a four-letter model built from other texts and with no column
order in its input, on the stream with the losses placed as in the issue: best run equals the issue order in 2 of 8 restarts (0.734 a letter; letters shuffled -0.159). The issue order scores 0.734; best random -0.535 (5,000 random orders).

## Reading

`reading.tsv` lists every word; `reading.md` and `translation.md` give the sentences. 26 words are corrected
(29 letters) and 1 unread. A corrected word is a hole in the count.

## Remaining gaps

- 26 corrected words, 29 letters - blocker: workable. Each letter has to be looked at on the scan: what the
  sheet really shows can change the transcription; what it does not show stays a reception error.
- 1 unread word - blocker: workable, same check.
- A second reception of this wire - blocker: workable; not searched for.

## Escalation

- [x] siblings - column orders in the repository’s `key*.json` files compared; the same order as `kopp1920no627`.
- [x] clear-pages - preamble and close read; no decipherment on the sheets.
- [x] known-keys - see siblings.
- [ ] print - Dokumenty vneshnei politiki SSSR and the Soviet-German document editions not searched for this text.
- [x] key-rebuild - order found again by the review.
- [ ] retry - corrected letters not yet compared with the scan.

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6 and 5.5: key, reading and translation (issue #3668, 24
December 2026, CC BY 4.0). The project’s second reader: the two transcriptions. Daniel Bourdeau and Cyphersolver:
catalogue entry. Andrew Beling, with AI agents, published the same order first, for `kopp1920no627` (20 December 2026). The radio operators of Division II made the intercept. The scans belong
to the archive and are not licensed with this folder.
