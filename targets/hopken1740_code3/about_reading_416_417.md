# Höpken & Carlson, Secret Riksdag Relation, Constantinople 20/31 October 1740: Code 3, pages 416R-417R

Source: Riksarkivet R0003582 (catalogue 1771). Files: `blind_pass_416_417.txt` (frozen blind pass), `transcription_416_417.txt` (blind pass plus `?`-flagged post-decode digit revisions and the clear-text fixes logged below), `marked_416_417.txt` (marked reading), `decryption_416_417.txt` (written by `verify_code3.py`). Key: `key.tsv` (665 entries, strictly gloss-attested, built from 10,852 glossed groups).

Checker result (`verify_code3.py --chunk 416_417 --write-decryptions`): `PASS (EXACT PER-LINE MATCH: 0 unmarked departures, 2 ?-edits) [416_417]`. 374 of 391 groups are attested (95.65 %), 10 are `?`-flagged. Of 174 cipher words (rejoined across line breaks; 183 raw tokens), 155 are verbatim (148 without `?`-digits), 2 repaired, 7 guessed and 10 holes.

Words that run over a manuscript line break are split there with `-` (or the scribe's `=`), so each line matches its own cipher groups. Marking: `[?xx]` is an unattested group whose value is forced by context (a guess); `[NNNN]` is an unattested group left as an honest hole; `{key/read}` is a repair where the key value does not fit the context; `{+x}` is an inserted letter. In the English, a guess keeps its `[?xx]` brackets and a hole keeps its `[NNNN]`; nothing is supplied for a hole.

## Summary of pages 416R-417R

- **The mandate (416R-417L_10).** The King, through the Chancery College on 14 August 1740, ordered the envoys to send the coming Riksdag a report on the state of the Ottoman court: its internal strength (guess) and constitution, its relations with the powers, its disposition towards Sweden, the state of its princi[1425]erne and its trade (where it touches Sweden), and the character of the ministers and their leaning towards one court or another. Several words of the closing clause (what the report is to be laid before) are holes.
- **The lost 1739 report (417L_11-417R_15).** On 1/12 April 1739, on orders dated 24 July 1738 (received 13/24 October 1738), the envoys sent such a report with the late Major Sinclair. Since they do not know whether it arrived, or was returned with Sinclair's other seized dispatches, they write it again before describing the present state.
- **Strength of the empire (417R_16-19).** The empire has boundless resources in money and men; the account of the standing annual revenues begins and runs on into 418L.

## Post-decode changes & doubts

**key_v4 upgrade (from `key_v3.tsv`).**

| Line | Group | key_v3 | key_v4 | Effect on the reading |
|---|---|---|---|---|
| 417L_16 | 1738 | (none) | `ste` (1/1, single) | None: 1738 on this line is the clear-text year "1738" (listed in the checker's `CLEAR_YEARS`), not a cipher group. |
| 417R_05 | 1727 | (none) | `dechiffrera` (1/1, single) | The guess `afle[?dne]` becomes the repair `afle{dechiffrera/dne}`: the key value cannot stand in "bemelte afle–dne Sinclair" (compare `afledne Major Sinclair`, 417L_17). |

`marked_416_417.txt` now passes the strict per-line check: the nine words that run over a line break (sinne-lag, till-ståndet, egenskap-er, tilgifwenhe-t, underdåni-ga, rätt-a, återstä-ld, äg-er, inkomste-rne) are split at the exact manuscript break.

**key_v3 upgrade (from `key_v2.tsv`).**

| Line | Group | key_v2 | key_v3 | Effect on the reading |
|---|---|---|---|---|
| 417L_03 | 1505 | (none) | `pri` (3/3, confirmed) | `[1505]nci[1425]erne` becomes `princi[1425]erne`. |
| 417L_03 | 2376 | (none) | `hand` (1/1, single) | `[?hand]el` becomes verbatim `handel`. |
| 417R_18 | 2045 | `penninge` | `penninga` (4/2, mixed) | `penninge{+r}` becomes verbatim `penninga` ("til penninga som folk", old genitive plural after *til*); the `{+r}` repair is gone. |

**Digit revisions in `transcription_416_417.txt`** (both carry `?`; both were already offered as the alternative reading in the blind pass's own DOUBTS list).

| Line | Blind | Revised | Key value, and why |
|---|---|---|---|
| 416R_07 | 1338? | 1388? | `tt`: "författning", as in 417R_01 and 417R_12 (1143 1388 1485 1552). |
| 417R_18 | 1735? | 1733? | `ste`: "inkomste-rne" (1733 + 1522 1182 on 417R_19). 1735 is not in `key.tsv`. |

**Clear-text fixes in `transcription_416_417.txt`** (same in `marked_416_417.txt` and `reading_416_417.md`).

- **`af` → `och`**, 7 times: 417L_02 (twice), 417L_05, 417L_10, 417R_01, 417R_12, 417R_13. This hand writes *och* and *af* with the same short glyph (compare 417L_15, where the scribe writes "des och Riksens" and "af dato" with the same form). The blind pass read every case as `af`; in these 7 places the decrypt makes only *och* possible ("sinnelag och upsåt", "Maj:t och des rike", "beskaffenhet och egenskaper", "Maj:t och Riksens Ständer", "styrka och författning", "tilstånd och författning", "tilstånd och belägenhet").
- **417L_03 `befijnneß` → `besynnerl:`** (abbreviation of *besynnerligen*, "particularly"), read on `p417_L_top.jpg`; the decrypt continues "såwida den kan hafwa någon gemenskap med Swerige".
- **417L_18 `underdånigst` → `underdånighet`**: `p417_L_bot.jpg` shows the *-ghet* ending, and the phrase "i underdånighet insände" recurs on 417R_10.

**Other changes in this pass.** `marked_416_417.txt` 417R_06: dropped the comma in "afhände, depecher" (punctuation only; the dispatches are those taken from Sinclair). Fixes from an earlier draft reading: the English no longer supplies "[other]" (417L_01 has only "med machter"), "[and]" or "[finances or provinces?]" for 417L_03, or "[recapitulation?]" for the hole in re[1608]ation.

**Doubts still open.**

- **417L_03 `af` before `princi[1425]erne`** is the same ambiguous glyph. It is kept as `af`, as in the blind pass, but *och* ("tillståndet och princi[1425]erne af des handel") would read more naturally.
- **1425** is not in `key.tsv` and stays a hole. It also occurs as `[1425]a[1681]r` (418L_02, 421L_08) and `[1425]ngarne` (444R_15), which suggests a short syllable such as *pe* or *pi* (*principierne*, *pengarne*), but that is not gloss-attested.
- **Guesses** (unattested, forced by context): 2654 `styr` ("styrka", 3 times; the same phrase "inwärtes styrka och författning" stands twice), 2801 `stå` ("det samma står uti med machter"), 1384 `tt` ("inrätta"), 1361 `fly` ("flyta in"), 2266 `skatt` (word runs on to 418L).
- **Repairs:** 417R_16 group 1221 is `correspond` in the key (single attestation); context requires *det* ("detta rikets styrka"). 417R_05 group 1727 is `dechiffrera` in `key.tsv` (single attestation); context requires *dne* ("afledne", as on 417L_17).
- **Holes:** 1425, 2814 (twice), 2822, 1039, 1097, 1255, 1963, 1608, 2126.
- **Blind-pass doubts kept as read**, all with key values that fit: 416R_07 1485? (`ni`, "författning"), 417L_07 1855? (`eller`), 417L_10 2278? (`rik`, "Riksens"), 417L_19 2513? (`val`, "såwäl"), 417R_17 1927? (`o`, "oändeliga"), 1620? (`ce`, "resourcer"). 417L_01 2801? and 417L_09 1039? are unattested either way.
