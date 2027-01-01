# Lutovinov to Chicherin, no. 406, 20 May 1921 (SWET, catalogue 6535)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Read in part: 32 of 48 cipher words come out exactly
as the figures stand (66.7%), measured on `reading.md`.

## The document

Yuri Lutovinov in Berlin to Georgy Chicherin in Moscow, copied by the Polish radio station at Toruń: Central Military Archive,
Warsaw (CAW-WBH), I.301.8.660, part 5, [PDF pp. 4-5](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=4), Toruń file 3501, relay 275. 86 groups of five figures.
Heading: `nr. 275 berlin w 97 21- / tschitscherin moskau funkspruch numer 406 mo 20 mai 1921 swet-`. End: `lutowinow ar.`

Stomonyakov, the trade representative in Berlin, asks whether he may hire the engineer Lev Petrovich Ginis, who says he ran the trade department of the Baku economic council. Lutovinov signs the telegram.

Vincent Johansson, with Google Gemini, copied the groups (issue #5205). The review did not see the scan: on 30 December 2026
the archive's site did not resolve and the Internet Archive refused requests.

## Key

The Russian SWET table of `targets/swet1921/key.tsv` (Craig Vander Galien, PR #2420), copied here without a change, and a
transposition by columns. Order 073a (20 columns) is the one in `targets/kametsky1921no506/key.json` (agp1p7, PR #3146; David Oranchak, issue #3005, had it on 21 December 2026).
82 body groups, 386 figures, 193 pairs. The late indicator gives 386 and order 073a exactly; the early one has two wrong figures (072, 387). `key.json` has the framing; `python decode.py` writes `decryption.txt`.

## Control

The review (30 December 2026) wrote the decoding again and compared all pairs with the list in the issue: no difference. It
also ran 1,000 random column orders and 1,000 random tables, scored with a letter model from other Russian texts of the repository: the real key scores -2.62, the best random order -2.95 (z 7.8), the best random table -2.89 (z 4.7). The contributor reports three controls of 5,000 trials each with the same result; their scripts
are not in the issue.

The issue counts 32 of 47 words; the review divides some words otherwise and counts 32 of 48.

## Transcription doubts

- Opening - read: 80626 94104 (the catalogue has 90626 04104); checked: image (by the contributor only), decode, transcription.
- Short groups 275.0, 2.280, 475, 7549, 1899 - read: as they stand, with the missing figure left open; checked: image (by the contributor only), decode, transcription.

## Remaining gaps

- 16 words with a wrong or missing figure - blocker: illegible; the figures stand so on the only copy known.

## Escalation

- [x] siblings - no second copy in `targets/swet1921`, its texts or the open pull requests.
- [x] clear-pages - no decipherment on the sheets (contributor).
- [x] known-keys - the known table and a known order are the key.
- [ ] print - the Soviet document edition of 1921 (volume IV) was not searched for this message.
- [x] key-rebuild - nothing to rebuild; no value was changed.
- [x] retry - the contributor looked at the damaged groups again at six times the size.

## Credit

Vincent Johansson, with Google Gemini (issue #5205, MIT licence): transcription, framing, reading and translation. Craig Vander
Galien: the table. agp1p7 and David Oranchak: order 073a. Daniel Bourdeau: the catalogue entry. No person has checked the reading.

## Credit order (31 December 2026)

David Oranchak and George Lasry read this radiogram first (https://www.ww1ciphers.com/m/15615; 29 December 2026, 13:31 UTC). Vincent Johansson's issue #5205 followed at 21:33 UTC the same day. George Lasry counts 86 of 86 groups read; our measure counts words that come out exactly as sent, 32 of 48, so the state here stays read in part. (request R006 in `research/ww1ciphers_lasry_2026-12-31/`)
