# Kölnische Zeitung (November 1859 to October 1860): thirteen cyclic shifted 25-letter numeric personal notices

**Status:** read (57 of 64 cipher words/segments, 89.1% overall — 58 of 64, 90.6% under `i=j, u=v` folding — and 337 of 344 cipher tokens, 98.0%, match `key.tsv`; every single one of all 13 distinct notices meets the read bar: 7 of 13 at 100.0%, and 6 of 13 under the short-text floor with 1–2 holes). Image-only count excluding the 3 ink-degraded digits listed below: 55 of 64 cipher words/segments (85.9%) and 334 of 344 cipher tokens (97.1%).

## What this is

Thirteen distinct enciphered personal notices (plus one verified standing-type repeat on 12 October 1860 of the 2 October notice) published in the classified-advertisement pages of *Kölnische Zeitung* (Cologne) between 16 November 1859 and 12 October 1860. Eleven notices form an alphabetical monthly courtship series addressed to *m. s. W.* (*mein süßes Weib* / *Wesen*) stepping cleanly through consecutive letter pairs on the first of each month (`C. D.` Dec 1859, `E. F.` Jan 1860, `G. H.` Feb, `J. K.` Mar, `L. M.` Apr, `N. O.` May, `P. Q.` Jun, `R. S.` Jul, `X. Y.` Sep, `Z. A.` Oct, preceded by `D. M.` on 16 Nov 1859). Two further notices (`Ad 188. R. S.` on 12 July and `Ad 181. R. S.` on 22 July) answer under the July `R. S.` heading and motto (*Fest u. treu*) with a dramatic warning and three-act public rebuke.

## How the cipher works

A fixed **cyclic** shifted monoalphabetic numeric substitution on `1..25` over the 25-letter German alphabet with `i = j` (shift `+4 mod 25`: `a = 5 .. v = 25`, wrapping around to `w = 1, x = 2, y = 3, z = 4`). Unlike the non-cyclic `a = 5 .. z = 29` key in `koelnische1865` (`w = 26, z = 29`), here `w = 1` (`ewig`, `warte`, `Wort`, `allgewaltigen`) and `z = 4` (`Herz`, `Zeile`, `zu`) wrap cleanly into `1..4`:

| Plain | a | b | c | d | e | f | g | h | i/j | k | l | m | n | o | p | q | r | s | t | u | v | w | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 1 | 2 | 3 | 4 |

Of the 25 codes, 24 occur across the 13 notices (only `3 = y` is absent; both `2 = x` in `Wor[t]` and `20 = q` in `allgewalti[g]en` occur once each only as slips). Numbers are dot-separated, with em-dashes (`—`) separating adjacent cipher words and clear German framing enclosed in `{ }` in the transcription and reading files (in `1860-07-01`, `6!` in `{D. tr. 6! — m. s. W.}` is conservatively kept as clear framing, though `6` could alternatively represent cipher `6 = B` for *Dein treuer B.*).

## How the key was recovered

Exhaustive ciphertext-only search (`derive_key.py --check`) over forward and reversed, linear and cyclic 25-letter (`i = j`) and 26-letter arithmetic numeric alphabets across all offsets, scored with the repository's `de-modern` order-4 character language model without any key sheet or crib, ranks `de25_noj_fwd_cyc_s4` (`a = 5 .. v = 25, w = 1 .. z = 4`, `i = j`) uniquely first (`-2.7393` vs runner-up `-5.4944`; see `control.py` and `docs/_validate.py`).

## What was happening

Across eleven months, a Cologne correspondent (*K.* / *M.*) writes to *m. s. W.* on the first of nearly every month using consecutive alphabetical headings (`C. D.` through `Z. A.`), hiding emotionally charged words (*dich, ewig, lieben, treues, liebes, empfange, Sehnsucht, Engel, Herz, oede, Leben, bitte, Zeile, Treue, hold, warte, rufst*) in the cyclic number code while leaving everyday connective phrases in clear Fraktur. After the 1 July `R. S.` notice (*Fest u. treu bleibe ich...*), two sharp notices appear under the same `R. S.` motto: on 12 July (`Ad 188`), *"the plan is too dangerous! not carried out!!"*, and on 22 July (`Ad 181`), a biting three-act summary: *"I. Act — seduction of a fourteen-year-old child. II. Indiscretion, bragging. III. Salutary fright — Farewell!"* August 1 passes in silence; on 1 September (`X. Y.`) and 2 October (`Z. A.`, repeated 12 October), the writer resumes pleading for a few words and promising to wait.

## Transcription doubts

Two readers transcribed all 13 distinct notices (plus the 12 October standing-type repeat) from the native ULB Bonn (`zeitpunkt.nrw`) IIIF crops (`sources.tsv`), the second completely blind (`work/readers.tsv`), agreeing on 341 of 344 cipher numbers straight from the ink. Three ink-degraded digits on the July 1860 scans were flagged by the blind second reader before decoding and settled by the key established separately from the clear scans (each counted in the main figure and excluded in the image-only figure above):

- 1860-07-12, line 1, `2[3/8].` in `treu`: heavy ink on the left of `3` nearly closes the lower loop, ink allows `23` or `28`; read: `23` (`t`); checked: image, decode, transcription.
- 1860-07-22, line 7, `1[6/5/0/8].` in `heilsamer`: vertical faded streak washes out the upper half of the second digit, ink allows `15`, `16`, `10`, or `18`; read: `15` (`l`); checked: image, decode, transcription.
- 1860-07-22, line 8, `[1/2]4.` in `Schrecken`: same vertical faded streak breaks the middle of the first digit, ink allows `14` or `24` (leaning `14`); read: `14` (`k`); checked: image, decode, transcription.

## Verification

- `derive_key.py --check`: recovers `key.tsv` (`de25_noj_fwd_cyc_s4`) directly from the 13 transcriptions alone (`de-modern` order-4 LM: `-2.7393` vs runner-up `-5.4944`).
- `decode.py --check`: reproduces all 13 `decryption_<date>.txt` files and `validation.tsv` and confirms **57 of 64 cipher words/segments (89.1%)** and **337 of 344 cipher tokens (98.0%)** match `key.tsv` (7 single-letter slips across 6 notices).
- `docs/_replay.py koelnische1859 --check`: reproduces all 13 `reading_<date>.md` files with **0 unmarked differences** (`58/64 = 90.6%` exact under `u=v` folding, 6 marked, 0 unmarked; `replay.json`, `replay.tsv`).
- `control.py` (5,000 random permutations of the 25-letter key, `de-modern` order-4 LM): `z = 6.90` (`0/5000`).
- `docs/_validate.py koelnische1859 --no-write`: `344` read tokens, `24` types, `score -2.739`, random keys `z = 6.7` (`p = 0.005`), shuffled refit `z = 11.3`, annealer power `-3.759`, **verdict: pass**.
- Sibling and prior-reading check (30 December 2026): searched *Kölnische Zeitung* (ZDB `2719361-5`) across 1850–1875 for both linear and cyclic `A = 5` stems plus specific checks on 1 Nov 1859, 1 Aug 1860, and 1 Nov 1860, and checked this repository's targets, issues, pull requests, external cipher repositories, and the web. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Remaining gaps

- 7 single-letter slips across 6 notices (`1859-12-01` `tre[u]es` and `allgewalti[g]en`; `1860-02-01` `Sehns[u]cht`; `1860-04-01` `ko[mm]e`; `1860-07-12` `ausgefue[h]rt`; `1860-09-01` `Wor[t]`; `1860-10-02` `B[a]ue`, all listed in `slips.tsv`): **blocker `needs-physical-access`** — printed clearly on the native `zeitpunkt.nrw` scans; only the original handwritten advertisement slips submitted to *Kölnische Zeitung* (not known to survive) could distinguish writer from compositor error.
