# SWET radiogram no. 459, Yuri Lutovinov (Berlin) to Georgy Chicherin (Moscow), 30 May 1921

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Read in part: 86 of 93 cipher words stand whole (92.5%).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Neil (GitHub collierneil) with Claude (Anthropic), [issue #4444](https://github.com/dbourdeau/cyphersolver/issues/4444), CC BY 4.0. These notes, `decode.py` and `profile.json` were written by the review.

[Transcription](transcription.txt) · [table](key.tsv) · [order](key.json) · [output of the key](decryption.txt) · [Russian reading](reading.md) · [English translation](translation_en.md) · [decoder](decode.py)

## The document

NARA, RG 59, M316, roll 42, [frame 1267](https://catalog.archives.gov/id/604703234?objectPage=1267), upper message: a typed copy of a radiogram taken at the US High Commission in Constantinople. No. 459 of 30 May 1921, marked SWET, signed LUTOWINOFF, typed 2 June 1921. Catalogue 12689. The lower message on the sheet is another one (`targets/krassin1921`).

The transcription is that of the [WWI Cipher Repository](https://www.ww1ciphers.com/message/nara-rg59-m316-r42-1267-1-unidentified) (George Lasry). The review compared all 186 groups with a reduced image of the sheet; they agree.

## Key

Letter table of `targets/swet1921` and order 011 (26 columns, from no. 360), both by Craig Vander Galien and both unchanged. The indicators give order 011 and length 866 twice. Four figures of filling are taken off at the end. All 433 pairs have a value. `python decode.py --check` repeats it.

## Text

The message goes on from no. 458 of the same day (`targets/swet1921/texts/458`): Briand and the Poincaré group, a plan for three zones in Upper Silesia, an English division, the German government against the Orgesch. *Михальский* at the end is the source: the name stands in many telegrams between April and August 1921 for a correspondent whose reports Lutovinov passes on (`targets/swet1921no557/translation.md`). The sender is the clear signature. The statements are reports, not checked facts.

## Tests

By the contributor, not repeated in the review: with a Russian trigram model the text scores -2.49 per letter; the best of 3,000 random orders of 26 columns scores -3.39, and every other held order -3.52 or less. No. 458 scores -2.23.

## Transcription doubts

- `2407[3]` (group 140) - read: 3; the figure is struck over on the sheet. Checked: image, decode.
- `995[9]0` (group 184) - read: 9; corrected on the sheet. Checked: image, decode.

## Remaining gaps

- 7 of 93 words with a wrong or missing letter (*группой, определенно, три, рукою, предоставляя, силезском, условиях*) - blocker: illegible; the figures stand so on the only copy known, and the sense is clear.

## Escalation

- [x] siblings: no second copy of this message is known here.
- [x] known keys: table and order are both held in this repository.
- [x] prior art: the WWI Cipher Repository lists the message as undeciphered. This project had already read it in part with the same order on 22 December 2026 (`research/hunt_2026-12-22/nara_other/held.json`, frame 042-1267a: the opening, to *отразится*). The contributor did not know that note. The contributor searched *Документы внешней политики СССР*, vol. IV, without a result.
