# Four personal notices headed BARA in The Standard and The Morning Post (London), 1891 and 1892 (`standard1891bara`)

Status: read (30 Dec 2026; fourth notice added 1 Jan 2027). Four connected notices (16 May, 22 September and 26 September 1891, and 10 September 1892), 82 cipher words (346 cipher letters) in a word-length-shifted polyalphabetic cipher. The rule gives 79 of 82 cipher words (96.3%) and 343 of 346 letters (99.1%) exactly; the three others, all in the notice of 1892, have one wrong letter each in the print. Counting only words in which the image alone fixes every letter: 51 of 58 in the three notices of 1891, and 12 of 24 in that of 1892. Key state: recovered from the ciphertext alone. No earlier reading was found, and we welcome corrections if an earlier reading is known.

## The notices

| Issue | Place | Type | Cipher words | Exact under key | Crisp image-only | Holes | Read before us |
|---|---|---|---:|---:|---:|---:|---|
| Saturday 16 May 1891 (*The Standard*, no. 20,860) | p. 1, col. 2 (no `PERSONAL, &c.` heading; below `CONSCIENCE MONEY.—`) | Roman, 4 lines (`BARA.—H izqzm...`) | 32 | 32 (100.0%) | 26 (81.2%) | 0 | no |
| Tuesday 22 September 1891 (*The Morning Post*, no. 37,214) | p. 1, col. 2 (no section heading) | Roman, 2 lines (`BARA.—Xii mdbco...`) | 13 | 13 (100.0%) | 12 (92.3%) | 0 | no |
| Saturday 26 September 1891 (*The Morning Post*, no. 37,218) | p. 1, col. 2 (no section heading) | Roman, 2 lines (`BARA.—Xii mdbco...`) | 13 | 13 (100.0%) | 13 (100.0%) | 0 | no |
| Saturday 10 September 1892 (*The Standard*, no. 21,274) | p. 1, col. 2 (`PERSONAL, &c.`) | Roman, 4 lines, a dash between the words (`BARA.—Fynnvl—nayz...`) | 24 | 21 (87.5%) | 12 (50.0%) | 3 | no |
| **Total** | | | **82** | **79 (96.3%)** | **63 (76.8%)** | **3** | |

## How the cipher works

All four notices use a **word-length-shifted polyalphabetic cipher** (`key.tsv`): every plain letter of a word of length $L$ is shifted backward by $L$ places in the 26-letter alphabet ($c \equiv p - L \pmod{26}$), so decoding shifts each letter of an $L$-letter cipher word forward by $L$ ($p \equiv c + L \pmod{26}$). The notices span word lengths $L = 1$ through $L = 8$, producing 8 active shift alphabets (`1/a`..`8/z` in `key.tsv`). Only the clear-text heading `BARA.—` stands unenciphered. Word division, capitalization, and punctuation are preserved.

A worked opening from 22 September 1891:

    Xii (+3)  mdbco (+5)  vbvdi (+5)  klt (+3).  Rmdoz (+5)  pnpvg (+5)  twwkxll (+7).
    All       right       again       now.       Write       usual       address.

## What was happening

- **The papers.** *The Standard* (London), Saturday 16 May 1891, no. 20,860, page 1, column 2 (directly below `CONSCIENCE MONEY.—`, no `PERSONAL, &c.` heading printed), and *The Morning Post* (London), Tuesday 22 September 1891 (no. 37,214) and Saturday 26 September 1891 (no. 37,218), page 1, column 2 (no section heading printed). The fourth notice is in *The Standard*, Saturday 10 September 1892, no. 21,274, page 1, column 2, under `PERSONAL, &c.`. Native scans are archived locally; URLs, pixel dimensions, and SHA-256 hashes are in `sources.tsv`.
- **The messages across the four notices:**
  1. **16 May 1891** (`reading_1891-05-16.md`): *"BARA.—I never doubt you for a moment or think you anything but loving and sweet will it assist your plans if we write and ask you now although cant fix date exactly."*
  2. **22 September 1891** (`reading_1891-09-22.md`): *"BARA.—All right again now. Write usual address. When do you go home darling."*
  3. **26 September 1891** (`reading_1891-09-26.md`): *"BARA.—All right again now darling, write usual address. Have you returned home yet."*
  4. **10 September 1892** (`reading_1892-09-10.md`), almost a year later: *"BARA.—Letter received all right, darling, but too late to write. Shall be back about twenty-sixth. You can write then unless you hear again."*
- **Prior-art search.** Searches of the repository, open pull requests, subsequent issues of *The Standard* and *The Morning Post* (1891), and web/code indices for distinctive cipher tokens (`rmdoz`, `twwkxll`, `wtkebgz`, `jwlmjfwv`, `sdlzgmyz`) found no earlier reading; we welcome corrections if an earlier reading is known. Not seen: Jean Palmer, *The Agony Column Codes & Ciphers* (2005), which prints solutions of more than a thousand Victorian newspaper notices.

## Key recovery and verification

- **Ciphertext-only recovery (`derive_key.py --check`).** Exhaustive search over all 1,351 non-trivial linear and reversed word-length shift rules $\mathrm{dec\_shift}(L) = (aL + b) \bmod 26$ (and $(aL + b - c) \bmod 26$), scored on the 346 cipher letters alone with the repository's general `en-modern` order-4 character LM (`lang/lm.py`), places `linear_a1_b0` ($p \equiv c + L \pmod{26}$) first at `-2.1172` per character against runner-up `linear_a14_b13` at `-4.0114` (margin `1.89` bits/letter).
- **Random-key control (`control.py`).** Across 5,000 random permutations of the 109 attested `(length, letter)` key values on the 346 cipher tokens, the observed score `-2.11715` beats the null mean `-6.75500` (SD `0.34880`, max `-5.45854`, `z = 13.3`, `p = 0.0002`).
- **Repository validation (`docs/_validate.py`).** 346 tokens, 109 types (`3.17` tokens/type), `en-modern` order 4: reading `-2.117`; random keys `-6.778` (`z = 13.1`, `p = 0.005`); shuffled refit `-3.009` (max `-2.910`, `z = 10.8`); annealer on real text `-2.907`. Verdict: **`pass`**.
- **Replay (`docs/_replay.py --check` and `decode.py --check`).** 79 of 82 cipher words (96.3%) and 343 of 346 cipher units (99.1%) exact, 3 marked differences, 0 unmarked differences. Independent AI check of the notice of 1892; no person has compared it with the scan.

## Transcription doubts

- `cfu` (16 May 1891, line 3, *fix*) and `jwlmjfwv` (26 September 1891, line 2, *returned*) - read: `cfu`, `jwlmjfwv`; checked: image (4x zoom), decode, transcription (blind second pass). Blind Pass 2 caught both Pass 1 slips (`efu`, `jwlmjfwr`), and 4x pixel zooms confirm open `c` in `cfu` and angled `v` in `jwlmjfwv`.
- `uc`, `ummcmn`, `nrzzo`, `sdlzgmyz`, `xqtvmer` (16 May 1891) and `mdbco` (22 September 1891) - read: verbatim as in `transcription_*.txt`; checked: image (4x zoom), decode, transcription (blind second pass). Both passes agreed verbatim on every one of these six words; blind Pass 2 noted minor ink wear (`c`/`e`, `n`/`ii`, `d`/`l`, `b`/`h`) on one letter per word, all recorded in `work/readers.tsv` and settled uniquely by the `+L` rule established from the 51 crisp words.
- `Fynnvl`, `ncygg`, `ylr` (10 September 1892) - read: as printed; checked: image (3x crop), blind second copy, decode. The print has `v` for `y` in the first and `y` for `v` in the other two, where the rule asks for *letter*, *shall* and *you*. They are kept as printed, marked in the reading and counted as holes (`slips.tsv`).
- `xii`, `qll`, `hwpa`, `zc`, `nqyhns`, `ndsoc`, `pdaj`, `ohfymm`, `vbvdi` (10 September 1892) - read: as printed; checked: image (3x crop), blind second copy, decode. Worn type leaves more than one shape for one or two letters of each (`work/readers.tsv`); both copies have the same letter, and the rule gives a word with it.
- All other 236 cipher letters of 1891 - read: verbatim as in `transcription_*.txt`; checked: image (2x crops), decode, transcription (blind second pass). 100.0% agreement between both passes across all 55 letters of 22 September and 242 of 244 raw blind letters overall (99.2%).

## Remaining gaps

- **Three words with one wrong letter in the print, 10 September 1892** (`too-short`): `Fynnvl`, `ncygg`, `ylr`. What was meant is plain from the sense; only a second printing of the notice would correct them.
- **Unattested `(length, letter)` pairs across lengths 1 to 8** (`no-key-material`): 109 of the 208 table cells (`1/a`..`8/z`) appear in the 346 cipher letters; the remaining 99 cells follow directly from the uniform rule $p \equiv c + L \pmod{26}$ (and word lengths $L \ge 9$ do not occur in these notices).

## Files

- `transcription_1891-05-16.txt`, `transcription_1891-09-22.txt`, `transcription_1891-09-26.txt`, `transcription_1892-09-10.txt` — verbatim transcriptions with clear `BARA.—` wrapped in `{...}`
- `key.tsv` — word-length-indexed substitution table (`1/a`..`8/z`) derived by `derive_key.py`
- `decryption_1891-05-16.txt`, `decryption_1891-09-22.txt`, `decryption_1891-09-26.txt`, `decryption_1892-09-10.txt` — mechanical output of `decode.py`
- `reading_1891-05-16.md`, `reading_1891-09-22.md`, `reading_1891-09-26.md`, `reading_1892-09-10.md` — final readings
- `slips.tsv` — print-slip register (3 print slips, all in the notice of 1892)
- `validation.tsv`, `replay.py`, `replay.json`, `replay.tsv`, `control.py`, `derive_key.py`, `decode.py` — reproducible derivation and verification scripts
- `sources.tsv`, `work/readers.tsv`, `profile.json`, `SHA256SUMS.txt` — provenance, blind transcription comparison, metadata, and file hashes
