# Ludwig: four shifted 25-letter numeric personal notices in Kölnische Zeitung, November to December 1865

**Status:** read (28 of 29 cipher words, 96.6%, and 160 of 160 printed cipher numbers match `key.tsv` straight from the native scans; 1 single-letter omission `So[nn]tag` on 7 December 1865).

## What this is

Four pure-ciphertext personal notices signed *Ludwig* (or *L.*) published in the classified-advertisement pages of *Kölnische Zeitung* (Cologne) between 12 November and 12 December 1865 (12 Nov p. 8, 13 Nov p. 6, 7 Dec p. 6, 12 Dec p. 8). Each notice carries a leading asterisk (`*`) and zero cleartext words: every word is written as dot-separated numbers from `5` to `29`, with em-dashes (`—`) marking word boundaries.

## How the cipher works

A fixed linear shifted monoalphabetic numeric substitution over the 25-letter German alphabet with `i = j`, starting at `a = 5` and running through `z = 29` (non-cyclic: `w = 26`, `z = 29`, distinguishing it from the cyclic `w = 1, z = 4` cipher in `koelnische1859`):

| Plain | a | b | c | d | e | f | g | h | i/j | k | l | m | n | o | p | q | r | s | t | u | v | w | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 |

Of the 25 codes, 21 occur across the four notices (`19 = p`, `20 = q`, `27 = x`, and `28 = y` do not occur). German umlauts are written as digraphs (`Fraeulein`).

## How the key was recovered

Exhaustive ciphertext-only search (`derive_key.py --check`) over forward and reversed 25-letter (`i = j`) and 26-letter arithmetic number-to-letter alphabets across all valid starting offsets (`0..25`), scored with the repository's `de-modern` order-4 character language model without any key sheet or crib, recovers `de25_noj_fwd_a5` (`a = 5 .. z = 29`, `i = j`) uniquely first (see `control.py` and `docs/_validate.py`).

## What was happening

A four-part Cologne courtship correspondence signed by *Ludwig* across one month in late 1865:
1. **12 November 1865:** Formal opening greeting — *"Warm greetings from your Ludwig."* (*von Ihrem Ludwig*).
2. **13 November 1865:** Anxious follow-up the next evening — *"Am I receiving no letter? L."*
3. **7 December 1865:** Three weeks later, now on familiar *Dein* terms — *"Everything arranged at Fräulein Schulz's. Sunday to the theater? Nod yes or shake no at the window. Your Ludwig."*
4. **12 December 1865:** Five days later, following up again — *"Letter received? Your Ludwig."*

## Transcription doubts

- none: two readers transcribed all four notices from the native-resolution ULB Bonn (`zeitpunkt.nrw`) IIIF crops (`sources.tsv`), the second completely blind (no key, no plaintext, no first copy; `work/readers.tsv`), and agreed on **160 of 160** cipher numbers (100.0%) across all 16 printed lines with zero ambiguous digits.

## Verification

- `derive_key.py --check`: recovers `key.tsv` (`de25_noj_fwd_a5`) directly from the four transcriptions alone.
- `decode.py --check`: reproduces all four `decryption_<date>.txt` files and `validation.tsv` and confirms **28 of 29 cipher words (96.55%)** and **160 of 160 printed cipher numbers (100.0%)** match `key.tsv`, with 1 single-letter omission (`So[nn]tag`).
- `docs/_replay.py koelnische1865 --check`: reproduces all four `reading_<date>.md` files with **0 unmarked differences** (`replay.json`, `replay.tsv`).
- `control.py` (5,000 random permutations of the 25-letter key, `de-modern` order-4 LM) and `docs/_validate.py koelnische1865 --no-write`: see `profile.json` (`verdict: pass`).
- Sibling and prior-reading check (30 December 2026): searched *Kölnische Zeitung* (ZDB `2719361-5`) across 1850–1875 for `A = 5 .. Z = 29` words and checked this repository's targets, issues, pull requests, external cipher repositories, and the web. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Remaining gaps

- `So[nn]tag` (7 December 1865, word 6; printed `22. 18. 17. 23. 5. 11` -> `Sontag`): **blocker `needs-physical-access`** — printed cleanly with a single `17` (`n`) on the native `zeitpunkt.nrw` scan; only the original handwritten advertisement slip submitted to *Kölnische Zeitung* (not known to survive) could distinguish writer spelling from compositor omission.
