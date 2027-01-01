# Chicherin to Litvinov in Copenhagen, MARTA radiogram 765, 29 May 1920: the consuls at Archangel and the Swedes

Status: in progress. Read in part: 123 of 146 words as received (84.2%); the corrected letters have not been looked for on the scan.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The document

Central Military Archive, Warsaw (CAW-WBH), Polish High Command Division II, I.301.8.660, part 2, PDF p. 34; part 2, PDF p. 35. Catalogue 12105,
29 May 1920, Georgy Chicherin, Moscow → Maxim Litvinov, Copenhagen. [part 2 p. 34](https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=34) · [part 2 p. 35](https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=35)

`transcription.tsv` has the project’s two independent transcriptions of 22 December 2026
(`research/hunt_2026-12-22/wbh_a/transcripts/`) side by side and the letters used here. Transcription A is the base. At
3 places where the two differ, the letter of transcription B is used because the reading needs it; with
transcription A alone 120 words stand. The groups were not compared with the scan in the review.

Chicherin tells Litvinov and Klyshko that no consul was arrested at Archangel, reports on the Norwegian, Dutch and Swedish consuls and on the return of the Swedes, and says that the talks with Latvia are slow.

## Key

One columnar transposition, 28 columns, 868 letters; the last three figures of the indicator give the length and the first
two the key number. The order is in `key.json`. `python decode.py` applies it, checks `decryption.txt` and
`reading.tsv`, and prints the count.

Places where the received groups do not have five letters (note column of `transcription.tsv`): group 147: pass A has 6 letters.

## How it was found, and controls

Found by Jacob Houtrouw’s solver (Claude) from the ciphertext alone: simulated annealing over column orders, widths 10
to 36, scored with a four-letter model of Russian. The contributor reports a plan sealed before the run; the review has not
seen the plan or the solver.

The review (25 December 2026) ran its own annealer, with a four-letter model built from other texts and with no column
order in its input, on the stream as received: on the received stream, 6 restarts stopped at 0.76 to 0.86 a letter, the best with 26 of the 28 columns in place, against -0.15 at best for widths 25, 27, 29 and 32. The issue order scores 1.230; best random -0.491 (5,000 random orders).

## Reading

`reading.tsv` lists every word; `reading.md` and `translation.md` give the sentences. 23 words are corrected
(25 letters) and 0 unread. A corrected word is a hole in the count.

## Remaining gaps

- 23 corrected words, 25 letters - blocker: workable. Each letter has to be looked at on the scan: what the
  sheet really shows can change the transcription; what it does not show stays a reception error.
- No word is unread.
- A second reception of this wire - blocker: workable; not searched for.

## Escalation

- [x] siblings - column orders in the repository’s `key*.json` files compared; none is this one.
- [x] clear-pages - preamble and close read; no decipherment on the sheets.
- [x] known-keys - see siblings.
- [ ] print - Dokumenty vneshnei politiki SSSR and the Soviet-German document editions not searched for this text.
- [x] key-rebuild - order found again by the review.
- [ ] retry - corrected letters not yet compared with the scan.

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6 and 5.5: key, reading and translation (issue #3672, 24
December 2026, CC BY 4.0). The project’s second reader: the two transcriptions. Daniel Bourdeau and Cyphersolver:
catalogue entry. The radio operators of Division II made the intercept. The scans belong
to the archive and are not licensed with this folder.
