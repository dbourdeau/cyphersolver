# Berlin to Moscow, SALAMBO radiogram 536, 22 November 1920: articles of an agreement between Petliura and Savinkov

Status: in progress. Read in part: 71 of 123 words as received (57.7%); the corrected letters have not been looked for on the scan.

## The document

Central Military Archive, Warsaw (CAW-WBH), Polish High Command Division II, I.301.8.660, part 1, PDF p. 25; part 5, PDF p. 127. Catalogue 12101,
22 November 1920, Berlin (text signed Brodovsky) → Georgy Chicherin, Moscow. [part 1 p. 25](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=25) · [part 5 p. 127](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=127)

`transcription.tsv` has the project’s two independent transcriptions of 22 December 2026
(`research/hunt_2026-12-22/wbh_a/transcripts/`) side by side and the letters used here. Transcription A is the base. At
9 places where the two differ, the letter of transcription B is used because the reading needs it; with
transcription A alone 65 words stand. The groups were not compared with the scan in the review.

Summary, article by article, of a secret agreement that puts Savinkov’s troops under Petliura’s command against the Bolsheviks. Signed Brodovsky.

## Key

One columnar transposition, 32 columns, 889 letters; the last three figures of the indicator give the length and the first
two the key number. The order is in `key.json`. `python decode.py` applies it, checks `decryption.txt` and
`reading.tsv`, and prints the count.

Places where the received groups do not have five letters (note column of `transcription.tsv`): group 59: pass A has 6 letters; group 114: pass A has 5 letters; group 129: letters cannot be placed; five cells left open; group 155: pass A has 4 letters; lost group before group 80.

## How it was found, and controls

Found by Jacob Houtrouw’s solver (Claude) from the ciphertext alone: simulated annealing over column orders, widths 10
to 36, scored with a four-letter model of Russian. The contributor reports a plan sealed before the run; the review has not
seen the plan or the solver.

The review (25 December 2026) ran its own annealer, with a four-letter model built from other texts and with no column
order in its input, on the stream with the losses placed as in the issue: 2 of 8 restarts gave the issue order exactly (0.996 a letter; letters shuffled -0.248). The issue order scores 0.996; best random -0.598 (5,000 random orders).

## Reading

`reading.tsv` lists every word; `reading.md` and `translation.md` give the sentences. 49 words are corrected
(65 letters) and 3 unread. A corrected word is a hole in the count.

## Remaining gaps

- 49 corrected words, 65 letters - blocker: workable. Each letter has to be looked at on the scan: what the
  sheet really shows can change the transcription; what it does not show stays a reception error.
- 3 unread words - blocker: workable, same check.
- A second reception of this wire - blocker: workable; not searched for.

## Escalation

- [x] siblings - column orders in the repository’s `key*.json` files compared; none is this one.
- [x] clear-pages - preamble and close read; no decipherment on the sheets.
- [x] known-keys - see siblings.
- [ ] print - Dokumenty vneshnei politiki SSSR and the Soviet-German document editions not searched for this text.
- [x] key-rebuild - order found again by the review.
- [ ] retry - corrected letters not yet compared with the scan.

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6 and 5.5: key, reading and translation (issue #3690, 24
December 2026, CC BY 4.0). The project’s second reader: the two transcriptions. Daniel Bourdeau and Cyphersolver:
catalogue entry. The radio operators of Division II made the intercept. The scans belong
to the archive and are not licensed with this folder.
