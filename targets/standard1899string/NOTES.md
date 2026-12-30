# Three personal notices signed STRING in The Standard (London), January 1899 (`standard1899string`)

Status: read (30 Dec 2026). Three connected notices (7, 24, and 26 January 1899), 36 cipher words (177 cipher letters) interspersed with clear English. Under the recovered key, 36 of 36 cipher words (100.0%) and 177 of 177 cipher units (100.0%) match verbatim with zero print slips; excluding the two words crossed by a vertical paper fold on 24 January 1899 (`XLERO` and `omwwiw`, where every letter remains visible on the scan), 34 of 36 cipher words (94.4%) and all 177 visible cipher letters are crisp from the scan alone. Key state: recovered from the ciphertext alone. No earlier reading was found, and we welcome corrections if an earlier reading is known.

## The notices

| Issue | Place | Type | Cipher words | Exact under key | Crisp image-only | Holes | Read before us |
|---|---|---|---:|---:|---:|---:|---|
| Saturday 7 January 1899 (no. 23,254) | p. 1, col. 2 (`PERSONAL, &c.`) | Roman, 4 lines (`HAS ...—STRING.`) | 15 | 15 (100.0%) | 15 (100.0%) | 0 | no |
| Tuesday 24 January 1899 (no. 23,268) | p. 1, col. 2 (`PERSONAL, &c.`) | Roman, 4 lines (`XLERO KSH. ...—STRING.`) | 16 | 16 (100.0%) | 14 (87.5%) | 0 | no |
| Thursday 26 January 1899 (no. 23,270) | p. 1, col. 2 (`PERSONAL, &c.`) | Roman, 3 lines (`GLAD better. ...—STRING.`) | 5 | 5 (100.0%) | 5 (100.0%) | 0 | no |
| **Total** | | | **36** | **36 (100.0%)** | **34 (94.4%)** | **0** | |

## How the cipher works

All three notices use a uniform **forward Caesar shift by 4** (`key.tsv`): every plain letter is shifted 4 places forward in the 26-letter alphabet (`a -> e`, `b -> f`, ..., `v -> z`, `w -> a`, `x -> b`, `y -> c`, `z -> d`), so decoding shifts backward by 4 (`+22 mod 26`).

The correspondent enciphers only sensitive nouns, verbs, adjectives, and pronouns while leaving framing words, dates, and the signature `STRING.` in clear English. Word division and capitalization are preserved.

A worked opening from 24 January 1899 (cipher words only):

    X L E R O   K S H   c s y v   l i e p x l   q c   e v v m z e p   x m p p   a l i r
    T H A N K   G O D   y o u r   h e a l t h   m y   a r r i v a l   t i l l   w h e n

## What was happening

- **The paper.** *The Standard* (London), nos. 23,254 (7 January 1899), 23,268 (24 January 1899), and 23,270 (26 January 1899), page 1, column 2, under `PERSONAL, &c.` (native scans archived locally; URLs and SHA-256 hashes in `sources.tsv`).
- **The narrative across the three notices:**
  1. **7 January 1899** (`reading_1899-01-07.md`): *"HAS anything happened? Did you not receive my official letter twenty nine? Am ill and wretched. For Gods sake write and assure me still love me or shall go mad—STRING."*
  2. **24 January 1899** (`reading_1899-01-24.md`): *"THANK GOD.—Anxious your health. Will remain to 2nd, none know my arrival till 3rd, when go A. Meet you 12 oclock. Say where. Loug [Long] country drive till 6. Love kisses. Ever yours.—STRING."*
  3. **26 January 1899** (`reading_1899-01-26.md`): *"GLAD better. 31st W's birthday. Arr. P 3rd. Blow holiday. Do meet me cab. Await you nightly place indicated 6. Make note questions.—STRING."*
- **Prior-art search.** Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made. Searches of the repository, subsequent issues of *The Standard* (1898-1900), and web/code indices for distinctive cipher tokens (`XLERO`, `sjjmgmep`, `avixglih`, `fmvxlhec`, `rmklxpc`) found no earlier reading; we welcome corrections if an earlier reading is known.

## Key recovery and verification

- **Ciphertext-only recovery (`derive_key.py --check`).** Exhaustive search over all 25 non-trivial forward Caesar shifts and all 26 reversed-alphabet slides (Atbash family), scored on the 177 cipher letters alone with the repository's general `en-modern` order-4 character LM (`lang/lm.py`), places `shift_+22` (`-4 mod 26`) first at `-2.3332` per character against runner-up `revslide_0` at `-6.6846` (margin `4.35` bits/letter).
- **Random-key control (`control.py`).** Across 5,000 random permutations of the 21 attested cipher-letter values on the 177 cipher tokens, the observed score `-2.33323` beats the null mean `-7.21102` (SD `0.50846`, max `-5.39180`, `z = 9.59`, `p = 0.0002`).
- **Repository validation (`docs/_validate.py`).** 177 tokens, 21 types (`8.43` tokens/type), `en-modern` order 4: reading `-2.333`; random keys `-7.264` (`z = 9.1`, `p = 0.005`); shuffled refit `-4.324` (max `-4.164`, `z = 11.6`); annealer on real text `-2.333`. Verdict: **`pass`**.
- **Replay (`docs/_replay.py --check` and `decode.py --check`).** 36 of 36 cipher words (100.0%) and 177 of 177 cipher units (100.0%) exact, 0 marked differences, 0 unmarked differences.

## Transcription doubts

- 7 January 1899 (all 72 cipher letters) - read: verbatim as in `transcription_1899-01-07.txt`; checked: image (2x crop), decode, transcription (blind second pass). Both passes agreed 100.0% across all 72 cipher letters; minor ink wear on `xairxc` (letter 6 `c`/`e`) and `weoi` (letter 2 `e`/`c`) was read identically by both readers.
- `XLERO` and `omwwiw` (24 January 1899, lines 1 and 4, *THANK*, *kisses*) - read: `XLERO`, `omwwiw`; checked: image (2x crop), decode, transcription (blind second pass). A vertical white paper fold runs down the left side of column 2 through adjacent advertisements (`HA/RVEY'S`, `Diabete/s`, `Britis/h`), passing cleanly between `XL` and `ERO` and between `om` and `wwiw` while grazing clear-text `to` and `you`. All 76 cipher letters are visible and match verbatim between both readers; the blind reader flagged the two fold gaps (`XL[?]ERO`, `om[?]wwiw`) as potentially hiding a narrow character, and the shift `+4` key established from the uncreased text settles both uniquely with zero missing letters (`THANK`, `kisses`). Clear-text `Long` on line 3 is printed `Loug` (turned sort `u` for `n`).
- 26 January 1899 (all 29 cipher letters) - read: verbatim as in `transcription_1899-01-26.txt`; checked: image (2x crop), decode, transcription (blind second pass). Both passes agreed 100.0% across all 29 cipher letters (`fmvxlhec`, `lspmhec`, `qiix`, `gef`, `rmklxpc`).

## Remaining gaps

- **Vertical paper fold on 24 January 1899** (`needs-physical-access`): A vertical fold crease in the filmed newspaper sheet separates `XL`/`ERO` and `om`/`wwiw` and grazes clear-text `to` and `you`. No cipher letters are lost, but only an uncreased physical issue of *The Standard* for 24 January 1899 could confirm the two grazed clear words directly.
- **Five unattested cipher letters (`b`, `d`, `n`, `t`, `u` = plain `x`, `z`, `j`, `p`, `q`)** (`no-key-material`): None of these five plaintext letters occurs in the 177 cipher letters; their values follow directly from the uniform `+4` shift rule.

## Files

- `transcription_1899-01-07.txt`, `transcription_1899-01-24.txt`, `transcription_1899-01-26.txt` — verbatim transcriptions with clear spans wrapped in `{...}`
- `key.tsv` — 26-letter substitution table derived by `derive_key.py`
- `decryption_1899-01-07.txt`, `decryption_1899-01-24.txt`, `decryption_1899-01-26.txt` — mechanical output of `decode.py`
- `reading_1899-01-07.md`, `reading_1899-01-24.md`, `reading_1899-01-26.md` — final readings
- `slips.tsv` — print-slip register (empty; 0 print slips)
- `validation.tsv`, `replay.py`, `replay.json`, `replay.tsv`, `control.py`, `derive_key.py`, `decode.py` — reproducible derivation and verification scripts
- `sources.tsv`, `work/readers.tsv`, `profile.json`, `SHA256SUMS.txt` — provenance, blind transcription comparison, metadata, and file hashes
