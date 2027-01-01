# Lutovinov to Chicherin, no. 370, 13 May 1921 (SWET, catalogue 6539)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Read in part: 65 of 106 cipher words come out exactly
as the figures stand (61.3%), measured on `reading.md`.

## The document

Yuri Lutovinov in Berlin to Georgy Chicherin in Moscow, copied by the Polish radio station at Toruń: Central Military Archive,
Warsaw (CAW-WBH), I.301.8.660, part 5, [PDF pp. 12-13](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=12), Toruń file 3444, relay 195. 190 groups of five figures.
Heading: `nr 195 berlin w 214/213 - Tschitscherin moskau - / funkspruch nummer 1370 vom 13 mai 1921 swet, (1370 for 370)`. End: `lutowinow ar.`

Lutovinov reports that the British envoy in Warsaw, Max Muller, spoke sharply to the Polish deputy foreign minister Piltz about the rising in Upper Silesia, and that London presses France to stop supporting the Polish claims.

Vincent Johansson, with Google Gemini, copied the groups (issue #5206). The review did not see the scan: on 30 December 2026
the archive's site did not resolve and the Internet Archive refused requests.

## Key

The Russian SWET table of `targets/swet1921/key.tsv` (Craig Vander Galien, PR #2420), copied here without a change, and a
transposition by columns. Order 015 (23 columns) is the one in `targets/swet1921_latin/orders.tsv` (Craig Vander Galien, commit 6334f93f98). The same order works here with the Russian table.
182 body groups received, three more missing between the counters 00075 and 00100; 901 figures. Both indicators give 901 and order 015. One figure too many stands at place 802 of the grid (in the group 71449); without it the last 49 pairs come out right. `key.json` has the framing; `python decode.py` writes `decryption.txt`.

## Control

The review (30 December 2026) wrote the decoding again and compared all pairs with the list in the issue: no difference. It
also ran 1,000 random column orders and 1,000 random tables, scored with a letter model from other Russian texts of the repository: the real key scores -2.53, the best random order -3.05 (z 13.6), the best random table -2.97 (z 7.4). The contributor reports three controls of 5,000 trials each with the same result; their scripts
are not in the issue.

The issue counts 65 of 103 words; the review divides some words otherwise and counts 65 of 106.

## Transcription doubts

- Groups 3, 14, 41, 50 and 173 - read: 12773, 87996, 42090, 29072, 35146; checked: image (by the contributor only), decode, transcription. The catalogue has 12273 for the first.
- 1992. (a figure missing) and 14322 14328 (1432 written twice) - read: as they stand; checked: image (by the contributor only), decode, transcription.
- The place of the three missing groups - read: two before 44930 and one after it; checked: decode, transcription. The contributor tried all 2,300 placings.

## Remaining gaps

- 41 words with a wrong or missing figure - blocker: illegible; the figures stand so on the only copy known.

## Escalation

- [x] siblings - no second copy in `targets/swet1921`, its texts or the open pull requests.
- [x] clear-pages - no decipherment on the sheets (contributor).
- [x] known-keys - the known table and a known order are the key.
- [ ] print - the Soviet document edition of 1921 (volume IV) was not searched for this message.
- [x] key-rebuild - nothing to rebuild; no value was changed.
- [x] retry - the contributor looked at the damaged groups again at six times the size.

## Credit

Vincent Johansson, with Google Gemini (issue #5206, MIT licence): transcription, framing, reading and translation. Craig Vander
Galien: the table and order 015. Daniel Bourdeau: the catalogue entry. No person has checked the reading.

## Credit order (31 December 2026)

David Oranchak read part of this radiogram in December 2026 and George Lasry extended it on 29 December 2026, 17:25 UTC (https://www.ww1ciphers.com/m/15616). Vincent Johansson's issue #5206 followed at 21:33 UTC the same day. (request R005 in `research/ww1ciphers_lasry_2026-12-31/`)
