# Two personal notices headed CLOISTERS in The North Star (Darlington), 1892 (`northstar1892cloisters`)

Status: read (30 Dec 2026). Two connected notices (1 January and 1 December 1892), 32 cipher words (135 printed cipher letters). Under the recovered key, 28 of 32 cipher words (87.5%, with both 16-word notices meeting the short-text read floor of fewer than 40 words with 2 compositor slips each) and 132 of 135 printed cipher units (97.8%; 132 of 136 intended letter positions including the exclamation mark in `Smk!jsdas` = 97.1%) match verbatim. From the crisp image alone (excluding four heavy-ink words in the 1 January notice where the blind second pass listed visually plausible letter alternatives: `xwtjmsjq`, `eq`, `fgl`, and `ew`), 24 of 32 cipher words (75.0%) and 127 of 135 printed cipher letters (94.1%; 58/64 exact crisp letters on 1 January plus 69/71 on 1 December) carry zero visual doubt; the 1 December notice had 100.0% blind agreement with zero visually ambiguous glyphs. Key state: recovered from the ciphertext alone. No prior reading was found; we welcome corrections if an earlier reading is known.

## The notices

| Issue | Place | Type | Cipher words | Exact under key | Crisp image-only | Holes | Read before us |
|---|---|---|---:|---:|---:|---:|---|
| Friday 1 January 1892 (no. 3,420) | p. 1, col. 2 (`Special Notices:`) | Roman, 3 lines (`CLOISTERS.—A Rlsjl ... lg ew.`) | 16 | 14 (87.5%; short-text floor) | 10 (62.5%; 58/64 letters) | 2 | no |
| Thursday 1 December 1892 (no. 3,706) | p. 1, col. 2 (`Special Notices.`) | Roman, 3 lines (`CLOISTERS.—Twlmjfwv ... vsjdafy.`) | 16 | 14 (87.5%; short-text floor) | 14 (87.5%; 69/71 letters) | 2 | no |
| **Total** | | | **32** | **28 (87.5%; 132/135 units = 97.8%)** | **24 (75.0%; 127/135 letters = 94.1%)** | **4** | |

## How the cipher works

Both notices use a uniform **backward Caesar shift by 8** (forward `+18 mod 26`, `key.tsv`): each plain letter is shifted 8 places backward in the 26-letter alphabet (`a -> s`, `b -> t`, ..., `h -> z`, `i -> a`, ..., `z -> r`), so decoding shifts forward by 8 (`+8 mod 26`). Only the clear-text heading `CLOISTERS.—` stands unenciphered; word division, capitalization, and closing periods are preserved.

A worked excerpt from 1 December 1892:

    q w k l w j v s q   d g f y a f y   l g   z w s j   f w o k   g x   q g m
    y e s t e r d a y   l o n g i n g   t o   h e a r   n e w s   o f   y o u

## What was happening

- **The paper.** *The North Star* (Darlington, County Durham, England), nos. 3,420 (Friday 1 January 1892) and 3,706 (Thursday 1 December 1892), page 1, column 2, both placed first under the `Special Notices` heading ("Advertisements under this heading are charged Sixpence per line."; native scans archived locally; URLs and SHA-256 hashes in `sources.tsv`).
- **The messages:**
  1. **1 January 1892** (`reading_1892-01-01.md`): *"CLOISTERS.—I [S]tart for Aus[t]ralia on first february goodbye my love will you not write to me."*
  2. **1 December 1892** (`reading_1892-12-01.md`): *"CLOISTERS.—[R]eturned Englan[d] only yesterday longing to hear news of you write to me my own darling."*
- **Historical detail.** Together the two notices bracket an eleven-month voyage to Australia and back in 1892: on New Year's Day the writer announces sailing for Australia on 1 February and pleads for a letter before departure; eleven months to the day later, on 1 December, the same correspondent announces having returned to England the day before (30 November 1892) and asks again for news.
- **Prior-art search.** Searches of this repository's targets, open pull requests, and issues, local lead registers, and web searches on both distinctive cipher tokens (`CLOISTERS`, `Smkljsdas`, `Twlmjfwv`, `vsjdafy`) and decoded phrases (`"start for Australia on first february"`, `"Returned England only yesterday longing to hear news"`) found no prior reading. Jean Palmer's *The Agony Column Codes & Ciphers* (2005) was not consulted (we did not have direct access to it yet and plan to request it via interlibrary loan to check and follow up); we welcome corrections if an earlier reading is known.

## Key recovery and verification

- **Ciphertext-only recovery (`derive_key.py --check`).** Exhaustive search over all 25 forward Caesar shifts and 26 reversed-alphabet slides using the repository's general `en-modern` order-4 character LM (`lang/lm.py`) places `shift_+8` (`-8` encode / `+8` decode) first at `-2.2622` per character against runner-up `shift_+21` at `-7.0516` (margin `4.79` bits/letter).
- **Random-key control (`control.py`).** Across 5,000 random permutations of the 20 attested cipher-letter values on the 135 printed cipher tokens, the observed score `-2.26223` beats the null mean `-7.14285` (SD `0.56061`, max `-5.09529`, `z = 8.71`, `p = 0.0002`).
- **Repository validation (`docs/_validate.py`).** 135 tokens, 20 types (`6.75` tokens/type), `en-modern` order 4: reading `-2.262`; random keys `-7.166` (`z = 8.2`, `p = 0.005`); shuffled refit `-4.109` (max `-3.948`, `z = 13.9`); annealer on real text `-3.673`. Verdict: **`pass`**.
- **Replay (`docs/_replay.py --check` and `decode.py --check`).** 28 of 32 cipher words exact (`87.5%`, 4 marked slips in `slips.tsv`) and 132 of 135 printed cipher units exact (`97.8%`, 3 marked letter slips plus the `!` symbol in `Smk!jsdas`), 0 unmarked differences.

## Transcription doubts

- `Rlsjl` (1 January 1892, line 1, letter 1, *[S]tart*) - read: `Rlsjl`; checked: image, decode, transcription. Both passes read `Rlsjl`; 4x zoom confirms a crisp printed capital `R` (compositor slip for `K` = plain `S`), preserved as a print slip (`slips.tsv`).
- `Smk!jsdas` (1 January 1892, line 1, char 4 and char 9, *Aus[t]ralia*) - read: `Smk!jsdas`; checked: image, decode, transcription. Pass 1 read `Smkljsdas`; the blind second pass caught a clear tapering stem with a white gap and round baseline dot (`!` vs broken `l`/`i`), confirmed crisp at 4x zoom as a compositor exclamation mark set for lowercase `l` (= plain `t`, `slips.tsv`). Heavy ink on final `s` (`s`/`e`/`8`/`a` visually) was read `s` by both passes and confirmed by the key.
- `xwtjmsjq` (1 January 1892, line 2, letter 5, *february*) - read: `xwtjmsjq`; checked: image, decode, transcription. Both passes read `m`; the blind second pass noted heavy, cramped three-legged ink (`m`/`in`/`rn`/`ni` visually), and the key admits only `m` (*february*).
- `eq`, `fgl`, `ew.` (1 January 1892, lines 2–3, *my*, *not*, *me*) - read: `eq`, `fgl`, `ew.`; checked: image, decode, transcription. Both passes agreed verbatim; the blind second pass noted heavy ink narrowing the right opening of `e` in `eq` (`e`/`o`/`c`) and `ew.` (`e`/`o`) with visible horizontal crossbars, and a thin upper stem with visible top-right hook on `f` in `fgl` (`f`/`t`), all settled uniquely by the key.
- `Twlmjfwv` and `Wfydsfy` (1 December 1892, line 1, *[R]eturned* and *Englan[d]*) - read: `Twlmjfwv`, `Wfydsfy`; checked: image, decode, transcription. Both passes agreed 100.0% across all 71 letters of the 1 December notice with zero visually ambiguous glyphs; capital `T` (for `J` = plain `R`) and final `y` (for `v` = plain `d`) are crisp compositor slips (`slips.tsv`).

## Remaining gaps

- **Four compositor slips (`Rlsjl` -> `[S]tart` and `Smk!jsdas` -> `Aus[t]ralia` on 1 January; `Twlmjfwv` -> `[R]eturned` and `Wfydsfy` -> `Englan[d]` on 1 December; `slips.tsv`)** (`needs-physical-access`): All four printed sorts are clear on the native scans; the original handwritten advertisement copies submitted to *The North Star* do not survive.
- **Six unattested cipher letters (`b`, `c`, `h`, `i`, `p`, `u` = plain `j`, `k`, `p`, `q`, `x`, `c`)** (`no-key-material`): None of these six plaintext letters occurs in the 135 printed cipher letters; their values follow directly from the uniform `+8` shift rule.

## Files

- `transcription_1892-01-01.txt`, `transcription_1892-12-01.txt` — verbatim transcriptions from the native scans with clear-text headings wrapped in `{...}`
- `key.tsv` — 26-letter substitution table derived by `derive_key.py`
- `decryption_1892-01-01.txt`, `decryption_1892-12-01.txt` — mechanical output of `decode.py`
- `reading_1892-01-01.md`, `reading_1892-12-01.md` — final readings with all four print slips bracketed
- `slips.tsv` — print-slip register (4 slips)
- `validation.tsv`, `replay.py`, `replay.json`, `replay.tsv`, `control.py`, `derive_key.py`, `decode.py` — reproducible derivation and verification scripts
- `sources.tsv`, `work/readers.tsv`, `profile.json`, `SHA256SUMS.txt` — provenance, blind transcription comparison, metadata, and file hashes
