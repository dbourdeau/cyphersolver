# Two personal notices headed EINNA in The Evening Standard (London), March–April 1902 (`eveningstandard1902einna`)

Status: read (30 Dec 2026). Two connected notices (26 March and 5 April 1902), 37 cipher words (137 cipher letters) in forward Caesar `+1`, interspersed with clear heading `EINNA.—` (reversed `ANNIE`), two clear English words (`on`, `but`), and clear single-letter abbreviations (`u`, `w`, `V`). Under the recovered key, 34 of 37 cipher words (91.9%) and 134 of 137 cipher units (97.8%) match verbatim across both notices, with 1 verified print slip on 26 March (16 of 17 words = 94.1%) and 2 verified print slips on 5 April (18 of 20 words = 90.0%); both notices individually meet the short-text floor (under 40 cipher words with at most 2 holes). Excluding 9 words with soft or heavy newsprint inking flagged by the blind second pass (`tbgf`, `ifsf`, `ifmq`, `Tif`, `lopxt`, `ep`, `usvtu`, `fwfs`, `Bt`; all logged in `work/readers.tsv`), 25 of 37 cipher words (67.6%) are crisp with zero visual doubt on the scans alone, and Pass 1 and blind Pass 2 agreed verbatim on 133 of 137 cipher letters (97.1%). Key state: recovered from the ciphertext alone. No earlier reading was found, and we welcome corrections if an earlier reading is known.

## The notices

| Issue | Place | Type | Cipher words | Exact under key | Crisp image-only | Holes | Read before us |
|---|---|---|---:|---:|---:|---:|---|
| Wednesday 26 March 1902 (*The Evening Standard*) | p. 3, col. 6 (`PERSONAL, &c.`) | Roman, 2 lines (`EINNA.—Xsjuf bu...Zpvs BT.`) | 17 | 16 (94.1%) | 14 (82.4%) | 1 | no |
| Saturday 5 April 1902 (*The Evening Standard*) | p. 2, col. 4 (`PERSONAL, &c.`) | Roman, 3 lines (`EINNA.—Xsjuf nf...Bt.`) | 20 | 18 (90.0%) | 11 (55.0%) | 2 | no |
| **Total** | | | **37** | **34 (91.9%)** | **25 (67.6%)** | **3** | |

## How the cipher works

Both notices use a uniform **forward Caesar shift by 1** (`key.tsv`): every plain letter is shifted 1 place forward in the 26-letter alphabet (`a -> b`, `b -> c`, ..., `y -> z`, `z -> a`), so decoding shifts backward by 1 (`+25 mod 26`). The recipient heading `EINNA.—` (spelling `ANNIE` backwards), the clear words `on` and `but` on 26 March, and the telegraph-style single-letter abbreviations `u` (*you*), `w` (*will*), and `V` stand unenciphered, while the sender's closing initials `BT.` / `Bt.` (`AS.` / `As.`) and the addressee initial `P.` (`O.`) are enciphered. Word division, capitalization, and punctuation are preserved.

A worked opening from 26 March 1902:

    X s j u f   b u   p o d f   u p   P .   R v j u f   t b g f .   B x g v m   s p x
    W r i t e   a t   o n c e   t o   O .   Q u i t e   s a f e .   A w f u l   r o w

## What was happening

- **The paper.** *The Evening Standard* (London), Wednesday 26 March 1902, page 3, column 6, and Saturday 5 April 1902, page 2, column 4, both under `PERSONAL, &c.` (issue numbers are not printed on inner pages 2–3). Native scans are archived locally; URLs, pixel dimensions, and SHA-256 hashes are in `sources.tsv`.
- **The messages across the two notices:**
  1. **26 March 1902** (`reading_1902-03-26.md`): *"EINNA.—Write at once to O. Quite safe. Awful row on here but can be[a]r it if u w write. Your AS."*
  2. **5 April 1902** (`reading_1902-04-05.md`): *"EINNA.—Write me throu[gh] Cordelia who w help u[s]. She knows all—do trust her if u still V me. Your ever faithful As."*
- **Prior-art search.** Searches of the repository, open pull requests, subsequent issues of *The Evening Standard* (March–May 1902), and web/code indices for distinctive cipher tokens (`Dpsefmjb`, `Bxgvm`, `gbjuigvm`, `uispvlhi`, `Xsjuf bu podf`) found no earlier reading; we welcome corrections if an earlier reading is known. Not seen: Jean Palmer, *The Agony Column Codes & Ciphers* (2005), which prints solutions of more than a thousand Victorian newspaper notices.

## Key recovery and verification

- **Ciphertext-only recovery (`derive_key.py --check`).** Exhaustive search over all 25 non-trivial forward Caesar shifts and all 26 reversed-alphabet slides (Atbash family), scored on the 137 cipher letters alone with the repository's general `en-modern` order-4 character LM (`lang/lm.py`), places `shift_+25` (`-1 mod 26`) first at `-2.4493` per character against runner-up `revslide_9` at `-6.1293` (margin `3.68` bits/letter).
- **Random-key control (`control.py`).** Across 5,000 random permutations of the 23 attested cipher-letter values on the 137 cipher tokens, the observed score `-2.44930` beats the null mean `-7.72134` (SD `0.67365`, max `-5.47939`, `z = 7.83`, `p = 0.0002`).
- **Repository validation (`docs/_validate.py`).** 137 tokens, 23 types (`5.96` tokens/type), `en-modern` order 4: reading `-2.449`; random keys `-7.744` (`z = 8.1`, `p = 0.005`); shuffled refit `-3.937` (max `-3.675`, `z = 7.7`); annealer on real text `-3.459`. Verdict: **`pass`**.
- **Replay (`docs/_replay.py --check` and `decode.py --check`).** 34 of 37 cipher words (91.9%) and 134 of 137 cipher units (97.8%) exact, 3 marked print slips (`cfhs`, `uispvlhi`, `vs`), 0 unmarked differences.

## Transcription doubts

- `cfhs` (26 March 1902, line 2, *be[a]r*) - read: `cfhs` (mechanical `begr`, intended `be[a]r`); checked: image (5x zoom), decode, transcription (blind second pass). Blind Pass 2 read `cfhs` where Pass 1 read `cfbs`; 5x pixel zoom confirms an open baseline right leg with a serif foot matching `h` rather than the closed lower bowl of `b` in `dbo` beside it, recorded as 1 verified print slip in `slips.tsv`.
- `ifsf` (26 March 1902, line 2, *here*) and `tbgf` (line 1, *safe*) - read: `ifsf`, `tbgf`; checked: image (5x zoom), decode, transcription (blind second pass). Blind Pass 2 read `ilsf` (noting `{l, f}` on the faintly inked top hook and crossbar of `f`) and flagged `tbgf` char 4 `{f, l}`; the shift `+1` key settles both uniquely to `f` (`here` vs `hkre`, `safe` vs `safk`).
- `uispvlhi` (5 April 1902, line 1, *throu[gh]*) - read: `uispvlhi` (mechanical `throukgh`, intended `throu[gh]`); checked: image (4x zoom), decode, transcription (blind second pass). Both passes and 4x zoom confirm an extraneous `l` printed between `v` and `h`, recorded as 1 verified print slip in `slips.tsv`.
- `ifmq` (5 April 1902, line 1, *help*) - read: `ifmq`; checked: image (5x zoom), decode, transcription (blind second pass). Blind Pass 2 read `ifinq` (noting three x-height stems admitting broken `m`, `in`, or `rn`); 5x zoom matches the width of `m` in `tujmm` below with a hairline break on arch 1, and the shift `+1` key settles it uniquely to `m` (`help`).
- `vs.` (5 April 1902, line 2, *u[s].*) - read: `vs.` (mechanical `ur.`, intended `u[s].`); checked: image (5x zoom), decode, transcription (blind second pass). Blind Pass 2 read `vs.`; 5x zoom confirms a blotted x-height character with no ascender (unlike `t` in `lopxt` and `usvtu` beside it), matching `s` in `Zpvs` and recorded as 1 verified print slip in `slips.tsv`.
- `Tif`, `lopxt`, `ep`, `usvtu`, `fwfs`, `Bt.` (5 April 1902) - read: verbatim as in `transcription_1902-04-05.txt`; checked: image (5x zoom), decode, transcription (blind second pass). Both passes agreed verbatim on all six words; blind Pass 2 noted heavy inking or light stems on one character each (`work/readers.tsv`).

## Remaining gaps

- **3 verified print slips (`cfhs` -> `be[a]r` on 26 March; `uispvlhi` -> `throu[gh]` and `vs` -> `u[s]` on 5 April)** (`needs-physical-access`): All three are clearly printed on the scans at 4x–5x pixel zoom; only an original manuscript copy could distinguish author slips from compositor slips.
- **Clear-text single-letter abbreviation `V` in `if u still V me`** (`no-key-material`): Appears once alongside clear-text abbreviations `u` (*you*) and `w` (*will*); its intended expansion (such as *value* or a personal shorthand verb) cannot be confirmed from the two notices alone.
- **Three unattested cipher letters (`a` = plain `z`, `k` = plain `j`, `y` = plain `x`)** (`no-key-material`): None of these three plaintext letters occurs in the 137 cipher letters; their values follow directly from the uniform `+1` shift rule.

## Files

- `transcription_1902-03-26.txt`, `transcription_1902-04-05.txt` — verbatim transcriptions with clear spans wrapped in `{...}`
- `key.tsv` — 26-letter substitution table derived by `derive_key.py`
- `decryption_1902-03-26.txt`, `decryption_1902-04-05.txt` — mechanical output of `decode.py`
- `reading_1902-03-26.md`, `reading_1902-04-05.md` — final readings with all 3 print slips bracketed
- `slips.tsv` — print-slip register (3 slips)
- `validation.tsv`, `replay.py`, `replay.json`, `replay.tsv`, `control.py`, `derive_key.py`, `decode.py` — reproducible derivation and verification scripts
- `sources.tsv`, `work/readers.tsv`, `profile.json`, `SHA256SUMS.txt` — provenance, blind transcription comparison, metadata, and file hashes
