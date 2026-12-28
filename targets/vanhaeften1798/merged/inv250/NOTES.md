# Three more letters of Van Hogendorp, 1809 (inv. 250, N° 10, 17 and 19)

Status: **decoded, not read**. Each letter has the clerk’s decipherment of the time in the same volume, so no text here is new. Made by a Claude Opus 5.6 agent for Brice Dudout, 26-27 December 2026; no person has checked it.

Team CIARA located these letters and their decipherments (issue #3908). Nobody had transcribed them.

| letter | groups | cipher, scans | clear copy, scans | language |
|---|---:|---|---|---|
| N° 10, 18 February 1809 | 1,017 | 48R-49L, 51R-52L | 49R-50R | Dutch |
| N° 17, 4 March 1809 | 453 | 62R-63L | 63R-64R | Dutch |
| N° 19, 11 March 1809 | 829 | 77R-78L, 80R-81L | 78R-79R | French |

National Archives, The Hague, 2.01.08, inv. 250. Images 2,400 pixels wide; none is included.

## The test of the frozen table (`result_test.txt`)

`../merged_key.tsv` was made and hashed before these pages were transcribed. The rules, the script and the copies were hashed before the one run (`FREEZE.txt`, on our machine). Bar: 0.60 of the values added to v5 in place, and above the 99th percentile of 200 permutations. **Passed: 594 of 649 (0.915); 99th percentile 0.112, best permutation 0.140.**

| letter | groups with a sure value, v5 | merged table | in place | added values in place | words of the clear copy covered in full |
|---|---:|---:|---:|---:|---:|
| N° 10 | 678 (0.667) | **842 (0.828)** | 0.919 | 162 of 181 | 372 → 468 of 709 |
| N° 17 | 289 (0.638) | **369 (0.815)** | 0.905 | 71 of 81 | 161 → 196 of 304 |
| N° 19 | 200 (0.241) | **581 (0.701)** | 0.916 | 361 of 387 | 38 → 271 of 561 |
| all, 2,299 groups | 1,167 (0.508) | **1,792 (0.779)** | 0.915 | 594 of 649 | 571 → 935 of 1,574 |

The words are counted on the clear copy as corrected on 27 December (see “The copies”); the first run had 569 → 933 of 1,570. Nothing else in this table changed.

No letter reaches the 80 % of words asked for a partial reading.

## New values: `../merged_key_v2.tsv`

The three letters and the four former test letters were then added to the 23 training letters, and all were aligned together by the same rule. `../merged_key.tsv` is unchanged.

- **1,968 sure values, against 1,728**: 258 new, 6 changed, 18 lowered to probable. The last column of the table marks each one (`new`, `changed`, `lowered`; `probable` is a new or altered probable value); the 24 are listed in `result_extend.txt`.
- The changes repair wrong cuts or one-place readings: `479°` is *a*, not *me*; `376` *serai*, not *seroi*; `864"` *rec*, not *rrec*.
- Of the 56 codes left open, 25 are met here and the rule settles 8: `3+` *zal*, `23` *reg*, `57°` *ambassadeur*, `189` *t*, `394` *stil*, `754` *van deze*, `887-` *kan*, `968"` *u* (`open.tsv`). 48 stay open.

**Measured on a letter left out.** Each new letter was left out in turn, and the table extended on all the others (`result_leaveout_strict.txt`):

| letter left out | frozen table | extended | added values in place | words |
|---|---:|---:|---:|---:|
| N° 10 | 842 | 875 (0.860) | 35 of 37 | 468 → 492 |
| N° 17 | 369 | 388 (0.857) | 18 of 20 | 196 → 210 |
| N° 19 | 581 | 612 (0.738) | 34 of 42 | 271 → 290 |
| all | 1,792 (0.779) | **1,875 (0.816)** | 87 of 99 | 935 → 992 of 1,574 |

No permutation passes 0.200. This measures the rule. The table itself, made with all the letters, has not been tested on a page it has not seen.

## Departures

`PROTOCOL.md` says that the copies are not corrected after the run. We corrected six places in the clear copies after it (see “The copies”) and made every measure again with the same scripts. The copies and the test output of the frozen run are kept in `second-copy/first-*`; those are the files that `FREEZE.txt` names.

The leave-out planned in `PROTOCOL.md` (`result_leaveout.txt`) used the 8 codes settled in `open.tsv`, and these had been judged on all three letters, the one left out included. We saw this after the run, and made it again without them (`leaveout_strict.py`, written after the first result). The planned run gives 1,894 groups and 105 of 118; the strict one is the one to quote.

## The copies

- Cipher: N° 17 was read twice at two sizes, by the same model, with no difference; N° 10 and N° 19 once.
- **Second copy, blind** (27 December 2026, `second-copy/`): another agent of the same model copied the three clear texts in full, and 14 lines of the cipher of N° 10 and N° 19 drawn with a seed written beforehand. It hashed its copy before it opened the first one. Agreement: **208 of 209 cipher groups; 1,516 of 1,536 words and 7,463 of 7,476 letters of the clear copies**, before any correction (`compare.py`).
- The differences were settled on the scans by the same agent. For the first copy: `688+` (N° 10, L50) and *voor de Armée*. For the second: *grensen*, not *grenzen*; *Armée* with its accent (N° 17); *waar toe*, *daar door*, *na dat*, *waar onder* in two words, though the clerk’s spacing is loose. The rest is notation. The clerk struck out two words, one heavily (perhaps *meeste*) and *en*; neither is in our copies.
- With these corrections the measures do not move, except the count of words of N° 10 and one place fewer for tables v4 and v5 (1,025 in place, not 1,026, for v5); `../merged_key_v2.tsv` comes out byte for byte the same. Two copies by the same model can share an error, and no person has checked either.
- **Second reading of the whole cipher of N° 10** (28 December 2026, issue #4609, Team CIARA with Claude Opus 5.5, before opening our copy): 1,002 of 1,017 groups agree, number and mark; 12 more at the fold agree as far as they could be seen; 3 differ. At L15.13 (`512o`) and L58.16 (`900v`) the second reader withdrew its own reading. At **L28.12 the scan has `601+`, not `607+`**: the maintainers' review (an AI agent) looked at 49L again on 28 December, and the "hook" of the 7 is a loose dark spot above a 1. `no10-cipher.txt` keeps `607+`, because every `result_*.txt` was made with it. With `601+` the merged table has 775 places of N° 10 in place instead of 774 (1,641 of 1,792 for all three), and v4 and v5 one more each; the numbers of sure values and of whole words do not change. `extend` and `leaveout` were not run again. Both readers are models of one family, and no person has checked either.
- The first page of each clear copy faces a cipher page and was seen before the copy of the cipher was finished. The key was not used while copying, and nothing was changed from what the test showed.
- Two doubtful digits agree with the clear copy as first read: `587-` (N° 17) is *kant* in two letters, `515+` is *Oostenrijk*.
- `v`, `+`, `o`, `#` and `:` are the signs of Team CIARA’s files.

## Files

`no10-`, `no17-`, `no19-cipher.txt` and `-decipher.txt`, `PROTOCOL.md`, `FREEZE.txt`, `inv250.py`, `leaveout_strict.py`, `open.tsv`, `result_*.txt`, `second-copy/`. To run again (needs numpy): `python3 inv250.py test`, `open`, `extend`, `leaveout`, then `python3 leaveout_strict.py`; about one hour. `open` and `extend` do not overwrite their files.
