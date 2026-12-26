# Three more letters of Van Hogendorp, 1809 (inv. 250, N° 10, 17 and 19)

Status: **decoded, not read**. Each letter has the clerk’s decipherment of the time in the same volume, so no text here is new. Made by a Claude Opus 5.6 agent for Brice Dudout, 26-27 December 2026; no person has checked it.

Team CIARA (JeetuSK0808) located these letters and their decipherments (issue #3908). Nobody had transcribed them.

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
| N° 10 | 678 (0.667) | **842 (0.828)** | 0.919 | 162 of 181 | 370 → 466 of 705 |
| N° 17 | 289 (0.638) | **369 (0.815)** | 0.905 | 71 of 81 | 161 → 196 of 304 |
| N° 19 | 200 (0.241) | **581 (0.701)** | 0.916 | 361 of 387 | 38 → 271 of 561 |
| all, 2,299 groups | 1,167 (0.508) | **1,792 (0.779)** | 0.915 | 594 of 649 | 569 → 933 of 1,570 |

No letter reaches the 80 % of words asked for a partial reading.

## New values: `../merged_key_v2.tsv`

The three letters and the four former test letters were then added to the 23 training letters, and all were aligned together by the same rule. `../merged_key.tsv` is unchanged.

- **1,968 sure values, against 1,728**: 258 new, 6 changed, 18 lowered to probable. The last column of the table marks each one (`new`, `changed`, `lowered`; `probable` is a new or altered probable value); the 24 are listed in `result_extend.txt`.
- The changes repair wrong cuts or one-place readings: `479°` is *a*, not *me*; `376` *serai*, not *seroi*; `864"` *rec*, not *rrec*.
- Of the 56 codes left open, 25 are met here and the rule settles 8: `3+` *zal*, `23` *reg*, `57°` *ambassadeur*, `189` *t*, `394` *stil*, `754` *van deze*, `887-` *kan*, `968"` *u* (`open.tsv`). 48 stay open.

**Measured on a letter left out.** Each new letter was left out in turn, and the table extended on all the others (`result_leaveout_strict.txt`):

| letter left out | frozen table | extended | added values in place | words |
|---|---:|---:|---:|---:|
| N° 10 | 842 | 875 (0.860) | 35 of 37 | 466 → 490 |
| N° 17 | 369 | 388 (0.857) | 18 of 20 | 196 → 210 |
| N° 19 | 581 | 612 (0.738) | 34 of 42 | 271 → 290 |
| all | 1,792 (0.779) | **1,875 (0.816)** | 87 of 99 | 933 → 990 of 1,570 |

No permutation passes 0.200. This measures the rule. The table itself, made with all the letters, has not been tested on a page it has not seen.

## Departure

The leave-out planned in `PROTOCOL.md` (`result_leaveout.txt`) used the 8 codes settled in `open.tsv`, and these had been judged on all three letters, the one left out included. We saw this after the run, and made it again without them (`leaveout_strict.py`, written after the first result). The planned run gives 1,894 groups and 105 of 118; the strict one is the one to quote.

## The copies

- Cipher: N° 17 was read twice at two sizes, by the same model, with no difference; N° 10 and N° 19 once. The clear copies were read once.
- The first page of each clear copy faces a cipher page and was seen before the copy of the cipher was finished. The key was not used while copying, and the copies were not changed after the test.
- Two doubtful digits agree with the clear copy as first read: `587-` (N° 17) is *kant* in two letters, `515+` is *Oostenrijk*.
- `v`, `+`, `o`, `#` and `:` are the signs of Team CIARA’s files.

## Files

`no10-`, `no17-`, `no19-cipher.txt` and `-decipher.txt`, `PROTOCOL.md`, `FREEZE.txt`, `inv250.py`, `leaveout_strict.py`, `open.tsv`, `result_*.txt`. To run again (needs numpy): `python3 inv250.py test`, `open`, `extend`, `leaveout`, then `python3 leaveout_strict.py`; about one hour. `open` and `extend` do not overwrite their files.
