# Niagara and Viktor (M. V. 17.): five shifted 25-letter numeric personal notices in Kölnische Zeitung, 1868 to 1871

**Status:** read (38 of 39 cipher words, 97.4%, and 183 of 183 printed cipher numbers match `key.tsv` straight from the native ULB Bonn scans; 1 unresolved 5-letter word `[?skion]` on 20 February 1868; all five individual notices meet the read bar).

## What this is

Five personal notices (plus two verbatim next-day standing-type repeats) using the same linear shifted 25-letter (`i = j`) numeric cipher (`a = 3` through `z = 27`) published on page 8 of *Kölnische Zeitung* (Cologne) between February 1868 and May 1871:
1. **20 February 1868, p. 8 (`ALTO9547098`):** Mixed Fraktur-and-cipher notice signed `*Niagara!*` (5 enciphered words / 24 cipher numbers).
2. **28 February 1868, p. 8 (`ALTO9547154`):** Mixed Fraktur-and-cipher notice signed `*Niagara!*` announcing a change of motto (`14³`) and key shift (`a = fuenf`) (8 enciphered words/abbreviations / 32 cipher numbers).
3. **27 February 1869, p. 8 (`ALTO9590117`):** Pure-ciphertext notice under display motto `M. V. 17.` signed *Viktor* (16 enciphered words / 78 cipher numbers; reprinted verbatim from standing type on **28 February 1869, p. 8**, `ALTO9590127`, verified token-for-token on the native scan).
4. **25 February 1871, p. 8 (`ALTO11165124`):** Mixed Fraktur-and-cipher return notice under display motto `M. V. 17.`, again signed *Viktor* (6 enciphered words / 33 cipher numbers).
5. **10 May 1871, p. 8 (`ALTO9667007`):** Mixed Fraktur-and-cipher plea under display motto `M. V. 17.` (4 enciphered words / 16 cipher numbers; reprinted verbatim from standing type on **11 May 1871, p. 8**, `ALTO9667017`, verified token-for-token on the native scan).

All five notices share the identical key table (`a = 3 .. z = 27`) in *Kölnische Zeitung* and are packaged together in one folder (`koelnische1868`).

## How the cipher works

A fixed linear shifted monoalphabetic numeric substitution over the 25-letter German alphabet with `i = j`, starting at `a = 3` and running through `z = 27` (non-cyclic: `z = 27` in `27. 7. 11. 5. 10. 7. 15` = *Zeichen* on 28 February 1868 and 10 May 1871, and `27. 7. 11. 21. 22. 15. 9` = *Zeitung* on 27 February 1869):

| Plain | a | b | c | d | e | f | g | h | i/j | k | l | m | n | o | p | q | r | s | t | u | v | w | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |

Worked example from 27 February 1869 (`M. V. 17.`): `12. 16. 7. 13. 15. 7. 19 — 27. 7. 11. 21. 22. 15. 9` decodes code-by-code (`12=k, 16=o, 7=e, 13=l, 15=n, 7=e, 19=r` and `27=z, 7=e, 11=i, 21=t, 22=u, 15=n, 9=g`) to *Koelner Zeitung*. Of the 25 codes, 20 occur across the five notices (`14 = m`, `18 = q`, `24 = w`, `25 = x`, and `26 = y` do not occur). German umlauts are written as digraphs (`fuenf`, `Koelner`).

## How the key was recovered

Exhaustive ciphertext-only search (`derive_key.py --check`) over forward and reversed 25-letter (`i = j`) and 26-letter arithmetic number-to-letter alphabets across all valid offsets (`-5..29`), scored with the repository's `de-modern` order-4 character language model without any key sheet or crib, recovers `de25_noj_fwd_lin_a3` (`a = 3 .. z = 27`, `i = j`) uniquely first (see `control.py` and `docs/_validate.py`).

## What was happening

Two distinct Cologne personal-column correspondences in *Kölnische Zeitung* used this standard `+2` numeric shift:
1. **February 1868 (*Niagara!*):** Following cleartext *Niagara!* notices on 14 and 18 February 1868, the sender switched to `a = 3 .. z = 27` on **20 February 1868** for sensitive nouns (*danger*, *hundred*, `[?skion]`, *letter*, *post*), then on **28 February 1868** warned that *Niag[ara]* was no longer safe (*sich[er]*), designated `14³` as the new sign (*Zeichen*), reported no reply by Thursday evening (*Donner[stag] Ab[ends]*), and explicitly instructed a key shift from `a = 3` to `a = 5` (*"von jetzt a = fuenf"*).
2. **February 1869 – May 1871 (*M. V. 17.*, Viktor):** On **27–28 February 1869**, Viktor published a pure-ciphertext promise (*"I remain faithful to you — hold out — send news directly or via the Koelner Zeitung — your faithful Viktor"*). Two years later, on **25 February 1871**—during the armistice ending the Franco-Prussian War (28 January – 26 February 1871)—he announced his return under the same motto (*"I am returning with the same love to you — write or give some other sign — I doubt — your faithful Viktor"*), followed on **10–11 May 1871** (the days of the Treaty of Frankfurt) by a final appeal (*"Hope that your faithful, proud heart is steeled against every slander; you know me and my faithful love. Give just one sign of your unchanged love."*).

## Transcription doubts

- none: two readers transcribed all five notices (plus both next-day standing-type repeats, 28 February 1869 and 11 May 1871) from the native-resolution ULB Bonn (`zeitpunkt.nrw`) IIIF crops (`sources.tsv`), the second reader completely blind (no key, no plaintext, no first copy; `work/readers.tsv`), and agreed on **183 of 183** cipher numbers (100.0%, plus 78 of 78 on 28 February 1869 and 16 of 16 on 11 May 1871) with zero ambiguous cipher digits.

## Verification

- `derive_key.py --check`: recovers `key.tsv` (`de25_noj_fwd_lin_a3`) directly from the five transcriptions alone.
- `decode.py --check`: reproduces all five `decryption_<date>.txt` files and `validation.tsv` and confirms **38 of 39 cipher words (97.44%)** and **183 of 183 printed cipher numbers (100.0%)** match `key.tsv`, with 1 unresolved 5-letter word (`[?skion]` on 20 February 1868).
- `docs/_replay.py koelnische1868 --check`: reproduces all five `reading_<date>.md` files with **0 unmarked differences** (`replay.json`, `replay.tsv`).
- `control.py` (5,000 random permutations of the 25-letter key, `de-modern` order-4 LM) and `docs/_validate.py koelnische1868 --no-write`: see `profile.json` (`verdict: pass`).
- Sibling and prior-reading check (30 December 2026): searched *Kölnische Zeitung* (ZDB `2719361-5`) across 1865–1880 for `a = 3 .. z = 27` words, `M. V. 17.`, *Viktor*, and *Niagara*, and checked this repository's targets, issues, pull requests, external cipher repositories, and the web. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Remaining gaps

- `[?skion]` (20 February 1868, line 4, cipher word 3; printed `20. 12. 11. 16. 15` -> `skion`): **blocker `needs-physical-access`** — printed clearly as `20. 12. 11. 16. 15` on the native `zeitpunkt.nrw` scan; possibly a single-digit slip for *Spion* (`17 = p` for `12 = k`) or *Aktion*, or an unidentified proper name or codeword. Only the original handwritten advertisement slip submitted to *Kölnische Zeitung* (not known to survive) or further *Niagara* correspondence could settle it.
