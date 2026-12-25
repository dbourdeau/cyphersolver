# Despatch 001 (4 Jan 1791) against ZbPop 421 k. 113-114 (Brice Dudout, 24 Dec 2026)

PR #3555 (KubaFracek) found that ZbPop 421 item 039 (undated) carries the decipherment of the second part of despatch 001, and drew 13 values from it.
It left the group-by-group alignment open. This folder does that part, from the images of ZbPop 421 img 0142-0144 (k. 113r, 113v, 114r, 114v, signed Deboli).

## Clear text
- `clear_k113-114_copy1.txt` and `clear_k113-114_copy2.txt`: two copies made from the images, line by line. The cipher and keys were not opened. Copy 2 was made by a second agent who did not see copy 1.
  Both are by Claude agents, not independent humans. Both copies were frozen before any alignment (`hash_log.txt`).
- Normalised and compared letter by letter (no diacritics, y/j = i), they differ at 9 places: 6 are the abbreviation for Wasza Królewska Mość in the accusative, read
  `WKrMć` (1) and `WKrMę` (2, as written: ę with a curl over m). The others are `dayscia`/`doyscia` (113r L10; `doyscia` on the image), `etc`/`&c` (114r L10) and `Cudzołoztwo`/`Cudzołostwo`
  (114v L01; s or z, left open). The measurement used copy 1 with `doyscia`; the other 8 places touch at most 8 letters of 4,185.
- k. 113r begins in mid-sentence ("z Portą."): the clear of groups 0-625 is elsewhere, not checked here (#3555 points to item 088).

## Measurements (PROTOCOL.md, hashed before; run once; `python3 verification_dudout_001/run.py` from the target folder)
- **M1 attachment:** using key A alone (five other 1791 despatches; 001 not among them), the clear aligns with groups 626-2201, which run to the end of 001. 868 of 1,156 valued groups are exact (0.751).
  200 shuffles of the values reach at most 0.056, and the five other clears of the folder, cut to the same length, reach at most 0.089. **Passes.**
- **M2 the 1788 key in 1791:** 223 groups have a value only in K4 (deboli1788). 120 of them are exact (0.538); the best of 200 shuffles is 0.040. **Below the 0.60 threshold set in advance.** K4 helps, but it does not carry over whole.
- **M3 held out:** a key learned only on groups 626-1571 (220 types, with exact neighbours on both sides) is used alone on the last 630 groups.
  275 of 334 valued groups are exact (0.823); the best of 200 shuffles is 0.186. **Passes.**

## Products (automatic, not measurements)
- `align_001_k113-114.tsv`: the 1,576 groups 626-2201, each with its clear letters. Of these, 971 are the A/K4 value, 196 are framed by exact neighbours, 312 are loose (their place is uncertain) and 97 are punctuation.
  It was made with A+K4 corrected from the zone itself, so it is not independent of the clear. The loose groups have not been checked by hand.
- `values_001_k113-114.tsv`: 3 new values (1305 = st, 1388oc = sto, ?60 = ie; the last has an unread digit) and 17 that differ from A/K4, each framed at 2 or more places.
  Most of the differences are where a syllable is cut between groups (109 e/ne, 110 e/nie, 117 ego/go). The ones of substance are 680 ma (not tud), 870 nas (not nawet), 1488 bo (not tilko), 483 kra in Rozenkrantz (not iednak),
  282 hi in historya (not ntu), 1307 stro in Igelstrom (not rossii), 6 de, 1367 wi, 1683 zi, 2040 czi.
- Of #3555's 13 paired values, 7 are framed by this alignment (110 e, 130 enie, 1260 ri, 1288e rezo, 1568 wsza, 975b obe, and 1404o szcze from its context class). 1385 st, 1186 posła(n), 874 nasz, 153 ey and 2162a czn sit on loose places with compatible letters.
  645 Litewsk gives only "li" at 2050, and 1922 al(ians) was aligned under K4's "al". None is contradicted.

## Limits
The freeze was local, so it was not public before the run. Before the protocol was written we had seen #3555's evidence column (about 25 places of 001) and the coverage of the keys. The digits of groups_001.txt are unchanged and were not re-read.
No human palaeographer has checked any of this. The tools are Claude agents (Anthropic) through Claude Code, a C aligner (`align_dp.c`) and Python.
