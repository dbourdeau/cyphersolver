# Three enciphered personal notices in Bristol Times, and Felix Farley's Bristol Journal, March-June 1864 (`bristoltimes1864`)

Status: read in part (29 Dec 2026). Three connected notices (5 March, 9 April, and 11 June 1864), 115 cipher words, 469 cipher tokens. After settling one severely worn glyph (`s` of `sn` on 11 June from image-allowed `s`/`r`/`t`), 102 of 115 cipher words (88.7%) — and 455 of 469 cipher units (97.0%) — match the recovered key exactly (101 of 115 = 87.8% words and 454 of 469 = 96.8% letters from the native scans alone without settling worn `s`); the remaining 13 words carry clear hot-metal typesetting or cursive-reading slips recorded in `slips.tsv`. Key state: recovered from the ciphertext alone. No earlier reading was found.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The notices

| Issue | Place | Type | Cipher words | Exact words | Holes | Read before us |
|---|---|---|---:|---:|---:|---|
| Saturday 5 March 1864 | p. 5, col. 2 (above *Money.*) | Roman, 4 lines (`S. N. B. C.`) | 32 | 27 (84.4%) | 5 | no |
| Saturday 9 April 1864 | p. 5, col. 1 (above *GOOD SERVANTS*) | Roman, 5 lines (`KDSSDR`) | 39 | 36 (92.3%) | 3 | no |
| Saturday 11 June 1864 | p. 8, col. 2 (above *TRUST MONEY*) | Roman, 5 lines (`BNLLTMHB1SD`) | 44 | 39 (88.6%) | 5 | no |
| **Total** | | | **115** | **102 (88.7%)** | **13** | |

*Note on the 11 June 1864 notice:* on line 2, the initial `s` of `sn` ("to") is severely under-inked (image limits the worn glyph to `{s, r, t}`; the key established across the rest of the series selects `s`). Without counting that doubtful word, the 11 June image-only exact count is 38 of 44 words (86.4%), and the three-notice total is 101 of 115 (87.8%).

## How the cipher works

All three notices use the same **backward Caesar shift by 1** (`plain -> cipher` shifts each letter one step backward in the 26-letter English alphabet: `b -> a`, `c -> b`, ..., `z -> y`; decoding shifts each cipher letter one step forward, `+1`), with one distinctive typographic twist for plain `a` (cipher `z`):

- In the 5 March and 9 April notices, plain `a` (which shifts to cipher `z`) is printed throughout as the digit **`2`** (`lnmc2x` = *monday*, `2` = *a*, `2s` = *at*, `Qdck2mc` = *Redland*, `rg2kk` = *shall*, `2l` = *am*, `b2m` = *can*, `cdk2x` = *delay*, `bnlltmhb2sd` = *communicate*, `C2hkx` = *Daily*).
- In the 11 June notice, plain `a` is printed throughout as the digit **`1`** (`BNLLTMHB1SD` = *COMMUNICATE*, `1l` = *am*, `sq1bd` = *trace*, `1mc` = *and*, `mdbdrr1x` = *necessa[r]y*, `b1kk` = *call*, `1r` = *as*, `hmudrshf1shnm` = *investigation*, `g1oohmdrr` = *happiness*, `chrs1mbd` = *distance*).
- Both digits occur strictly in the slot of cipher `z` (plain `a`), never overlapping with lowercase `l` (which always decodes to plain `m`). In 19th-century handwriting, a cursive `z` closely resembles a digit `2` (or, when drawn narrow/vertical, a digit `1`), or the sender deliberately wrote `2`/`1` for `a`. Word division, punctuation, sentence/proper-noun capitalization, and the clear ordinal date `24th` (9 April) are preserved.

A worked line (opening of 9 April 1864, sign by sign, omitting the clear date `24th`):

    K D S S D R   r d m s   s n   U h f n   R s g d d s   s g d
    L E T T E[R]  s e n t   t o   V i g o   S t[r]e e t   t h e

"LETTE[R] sent to Vigo St[r]eet the 24th," (with two single-letter slips: `R` for `Q` and `g` for `q`).

## What was happening

- **The paper.** *Bristol Times, and Felix Farley's Bristol Journal* was a prominent weekly Saturday newspaper in Bristol, England (formed in April 1853 by the merger of *The Bristol Times* and *Felix Farley's Bristol Journal*). The three notices appear in its classified columns on 5 March, 9 April, and 11 June 1864.
- **The sequence of messages:**
  1. **5 March 1864** (`reading_1864-03-05.md`, headed `S. N. B. C.`): promises to be "there on monday next", tells the recipient that "a very *very* long letter is at Redland Post Office, giving you full instructions how to act", and ends "I shall not rest untill it is answered." (Redland was a northern suburb of Bristol.)
  2. **9 April 1864** (`reading_1864-04-09.md`): refers to a "LETTER sent to Vigo Street the 24th" (Vigo Street lies in Mayfair, central London, off Regent Street), pleads "Trust you why I am willing to die for you. Write often until you can give me an interview to prevent delay communicate with me in the Bristol Daily Post. God bless you."
  3. **11 June 1864** (`reading_1864-06-11.md`): escalates urgently after two further months without contact: "COMMUNICATE, or I am determined God helping me to trace you, and if necessary call as I court the fullest investigation. your happiness is the sole object of my life, money distance no object to me. do not be unkind." (The phrase *object of my life* was accidentally set twice by the compositor, the first time with the typo `kked` for `khed`.)
- **Who.** Only the heading initials `S. N. B. C.` (5 March) appear; the correspondents' full identities are not known.

## The key

One 26-letter forward-shift rule (`cipher + 1 mod 26`) with `1 -> a` and `2 -> a` (`key.tsv`). `derive_key.py` recovers the base shift (`shift_+1`: `-2.6486` vs runner-up `revslide_21` `-6.9020`) and both extra digit symbols (`1 -> a`: `-2.4022` vs `o` `-2.5076`; `2 -> a`: `-2.4784` vs `i` `-2.5897`) directly from the ciphertext alone using the repository's general `en-modern` order-4 character language model. Across the 469 tokens, 25 distinct cipher symbols occur (23 letters plus `1` and `2`; cipher `i`, `j`, `y`, and `z` do not appear as letters, following directly from the shift rule).

## Slips of the print

Thirteen words depart from the key by one or two letters (`slips.tsv`) and are marked with `[ ]` in the readings:

- **5 March 1864 (5 slips):** `sgdgd` -> `the[r]e` (`g` for `q`), `kdssdg` -> `lette[r]` (`g` for `q`), `h` -> `i[s]` (omitted `r`), `hmrsqtbshmnr` -> `instruct[ion]s` (transposed `mn`), `2ct` -> `a[ct]` (`ct` left unshifted for `bs`). The archaic spelling `untill` (`tmshkk`) is attested in the English lexicon and kept verbatim.
- **9 April 1864 (3 slips):** `KDSSDR` -> `LETTE[R]` (`R` for `Q`), `Rsgdds` -> `St[r]eet` (`g` for `q`), `cnd` -> `d[i]e` (battered/wrong middle sort for `h`).
- **11 June 1864 (5 slips):** `mdbdrr1x` -> `necessa[r]y` (omitted `q`), `etkkdqs` -> `fulle[s]t` (`q` for `r`), `kked` -> `l[i]fe` (`k` for `h` inside the repeated phrase `naidbs ne lx kked naidbs ne lx khed`), `naidls` -> `obje[c]t` (`l` for `b`), `lmyhmc` -> `[u]n[k]ind` (handwritten `t` misread as `l` and `j` as `y` for `tmjhmc`).

## Transcription doubts

- `cnd` (9 April 1864, line 2) - read: `cnd` (emended to `d[i]e`); checked: image (4x zoom), blind second transcription, decode. Between `c` and `d` sit two x-height vertical stems touching at the base with a dark smudge/double dot above (visually suggesting `n`, `ü`, or `ii`, with no `h` ascender); it is recorded as a battered/wrong sort in `slips.tsv` and counted as a hole.
- `sn` (11 June 1864, line 2, between `ld` and `sq1bd`) - read: `sn` (*to*); checked: image (3x zoom), blind second transcription, decode. The initial letter is severely under-inked, leaving a central diagonal trace compatible with `{s, r, t}`; only `s` gives English (*to*) under the shift key established from the rest of the series.
- `1` vs `l` (11 June 1864) - read: `1` (plain `a`) vs `l` (plain `m`); checked: image (3x zoom), blind second transcription, decode. Digit `1` (plain `a`) shows a slightly angled/beaked top-left serif in `BNLLTMHB1SD`, `1l`, `sq1bd`, `1mc`, `hmudrshf1shnm`, distinct from the flatter top serif of lowercase `l` (plain `m`) in `cdsdqlhmdc`, `ld`, `lx`, `lnmdx`.

## Remaining gaps

- 13 single- or two-letter typesetting/cursive-reading slips listed in `slips.tsv` - blocker: needs-physical-access. All 13 are printed as transcribed on the high-resolution scans; only the original handwritten advertisement slips submitted to the *Bristol Times* office (not known to survive) could confirm the sender's manuscript letters.

## Escalation

- [x] siblings: searched *Bristol Times* and other English newspapers on Newspapers.com (1863-1865) for `sgd xnt`, `xnt`, and `vhkk`; located all three notices (5 March, 9 April, 11 June 1864) and checked for further 1864 issues.
- [x] clear-pages: checked for a clear reply mentioning `S. N. B. C.` in the searched issues; none found.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription from 3x crops and 4x zooms of every doubtful glyph.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, and web searches for *Bristol Times* 1864 cipher, `KDSSDR`, and `BNLLTMHB1SD` returned no prior reading.

## Sources and licence

`sources.tsv` records the exact Newspapers.com image URLs, native full-page pixel dimensions (`2646x3869`, `2706x3783`, `2687x3810`), and SHA-256 checksums of the locally archived scans (obtained via Andrew Beling's Newspapers.com subscription; original 1864 newspaper text is out of copyright; no licensed scan images are committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: recovers `shift_+1`, `1 -> a`, and `2 -> a` uniquely from the ciphertext alone using `en-modern` order-4 LM and reproduces `key.tsv`.
- `decode.py --check`: reproduces all three `decryption_*.txt` files and `validation.tsv`, and confirms 102 of 115 words (88.7%) and 454 of 469 positional letters (96.8%; 455 of 469 units under optimal alignment in `_replay.py` on `mdbdrr1x`/`necessa[r]y`) exact, with all 13 slips matched in `slips.tsv`.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -2.24251` vs null mean `-7.54366`, sd `0.56003`, `z = 9.47`, `p = 0.0002`).
- `docs/_replay.py bristoltimes1864 --check`: reproduces with 0 unmarked differences (102/115 words, 455/469 units exact).
- `docs/_validate.py bristoltimes1864`: verdict `pass` on `en-modern` (469 tokens, 25 types, random keys `z = 9.1`, shuffled refit `z = 36.4`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, readings, and verification. No person has compared the letters with the scans yet.
