# Cornelis Moeringh, Copenhagen, to Gaspar Fagel: cipher passages in three letters, 1681-1684 (catalogue 13080)

Status: read in part. 16 of 21 cipher words (76.2%) rest on words written at the time over other letters (two letters on the order of the alphabet) or, for *selven*, *tot* and *Hollant*, beside the numbers on scan 355_0101. Three more fit the sense and the order of the table; two are unread.

## Documents

Nationaal Archief, The Hague, 3.01.18 (Gaspar Fagel). Three Dutch letters, mostly in clear. The review compared every cipher number with the archive’s scans: all agree.

| letter | scan | cipher numbers | words |
|---|---|---|---|
| 25 December 1680 / 4 January 1681 | inv. 355, scan 0002 | 11 | 3 of 3 |
| 12/22 November 1681 | inv. 355, scans 0101-0102 | 18 | 10 of 12 |
| 13/23 September 1684 | inv. 358, scan 0064 | 15 | 3 of 6 |

On scan 355_0101 Fagel’s office wrote the words beside the numbers. The other passages have none.

## Key

- 39 and up: words in alphabetical order (39 *aen* to 165 *wel*), then titles, places and rulers.
- 9 to 19 and 26 to 38: letters, in four blocks of six (a-f, g-m, n-s, t-z).
- 20 to 25: change the order of the blocks. 20 is the plain order, 21 the reverse, 25 the blocks from last to first, 23 the two halves exchanged.

The key is rebuilt; no key sheet survives. This project built it on 23 December 2026 from letters of 1681-82 with words written over the numbers and drafted these passages, with 82, 91 and 23 as here (`research/hunt_2026-12-23/nordic/moeringh_key.py`). Vincent Johansson rebuilt it separately from 22 such runs, with the same result (issue #4770). `key.tsv` gives the origin of each value.

## Reading

- [geen], [geweten] and [heeft] rest on the sense and stay in brackets.
- *Alefelt* is Count Frederik Ahlefeldt (contributor).
- **Clear text.** The clear Dutch is the contributor’s copy. Three places were read again on 2026-12-29 by the contributor (issue #4770) and by the review on the scans, with the same result: *beter slaecks te raecken* on scan 355_0002 (was *beter faveur te wacken*), *den 18 deser* on scan 355_0102 (was *11*), and *vertgaende* on scan 358_0064 (was *vergaende*), which has one letter more than *vergaende* between *r* and *g*, probably a *t*; the sense is “far-going”. The letters of *slaecks* are clear. Its sense here, “to get on a better footing”, is the contributor’s proposal and was not checked in a dictionary. The cipher words and their count do not change.

`python decode.py` writes `decryption.txt` and counts the words.

## Remaining gaps

- 139 and 108 (letter of 22 November 1681) - blocker: no-key-material; neither occurs with its word in the 22 runs that have words written over them; perhaps “sijne Majesteit”
- 82 [geen], 91 [heeft] and the alphabet after 23 in [geweten] (letter of 1684) - blocker: open-codes; the values fit the alphabetical order of the table and the sense; no written-over word confirms them

## Escalation

- [x] siblings - inv. 355 (125 scans) and 356 looked through for written-over words by the contributor
- [x] clear-pages - words beside the numbers on scan 355_0101
- [x] known-keys - the rebuilt table
- [x] print - no print found by the contributor
- [x] key-rebuild - done twice, separately
- [x] retry - 82 and 91 checked on the scan against other figures of the page

## Credit

Vincent Johansson, with Google Gemini (issue #4770, MIT licence): transcription, second rebuilding of the key, translation. This project: find, key and draft. No person has checked the reading. The scans are not part of this folder.
