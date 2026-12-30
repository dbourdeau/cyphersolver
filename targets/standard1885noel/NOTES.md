# Two personal notices naming Noel in The Standard (London), February-March 1885 (`standard1885noel`)

Status: read (30 Dec 2026). Two connected notices (24 February and 2 March 1885), 17 cipher words (100 cipher letters). From the native scans alone, 15 of 17 cipher words (88.2%, meeting the short-text read floor of fewer than 40 words with 1 print slip per notice and 2 total) and 98 of 100 cipher units (98.0%) match the recovered key verbatim; because blind double-transcription agreed on 100 of 100 cipher letters, the key-settled and crisp image-only counts are identical. Key state: recovered from the ciphertext alone. No earlier reading was found, and we welcome corrections if an earlier reading is known.

## The notices

| Issue | Place | Type | Cipher words | Exact from scan alone | Holes | Read before us |
|---|---|---|---:|---:|---:|---|
| Tuesday 24 February 1885 (no. 18,912) | p. 1, col. 2 (no section heading printed) | Roman, 4 lines (`TAX, ... Noel. Max, ... wxlmkhrxw.`) | 5 | 4 (80.0%; short-text floor) | 1 | no |
| Monday 2 March 1885 (no. 18,917) | p. 1, col. 2 (no section heading printed) | Roman, 4 lines (`E M D.—... Noel. Year. kxvxboxw, ... uxehoxw.`) | 12 | 11 (91.7%; short-text floor) | 1 | no |
| **Total** | | | **17** | **15 (88.2%; 98/100 units = 98.0%)** | **2** | |

## How the cipher works

Both notices use a uniform **backward Caesar shift by 7** (forward `+19 mod 26`, `key.tsv`): each plain letter is shifted 7 places backward in the 26-letter alphabet (`a -> t`, `b -> u`, ..., `g -> z`, `h -> a`, ..., `z -> s`), so decoding shifts forward by 7 (`+7 mod 26`). Each notice opens with a clear-text preamble naming `Noel` and `Year` (together with dates and code cues such as `TAX, pattern, packet Boat...` and `Sunday, Tuesday 9. Wednesday 24. February. July 13, second.`), followed by the enciphered message with every cipher word separated by a comma or semicolon.

A worked excerpt from 2 March 1885:

    k x v x b o x w   y e h p x k l   i x g p b i x k   t g w   w b t k r   h g
    r e c e i v e d   f l o w e r s   p e n w i p e r   a n d   d i a r y   o n

## What was happening

- **The paper.** *The Standard* (London), nos. 18,912 (Tuesday 24 February 1885) and 18,917 (Monday 2 March 1885), page 1, column 2 (native scans archived locally; URLs and SHA-256 hashes in `sources.tsv`).
- **The messages:**
  1. **24 February 1885** (`reading_1885-02-24.md`): *"TAX, pattern, packet Boat will leave for Liberty on twenty-four. July second to 24. Sunday. Mill. remains at 17. till fifteenth Year.—Noel. The, letter, is, proba[b]ly, destroyed."*
  2. **2 March 1885** (`reading_1885-03-02.md`): *"E M D.—Sunday, Tuesday 9. Wednesday 24. February. July 13, second. Noel. Year. received, flowers, penwiper, and, diary, on, saturda[y], morning; many, thanks, darling, beloved."*
- **Historical detail.** The Saturday morning acknowledged on Monday 2 March 1885 was 28 February 1885, four days after the 24 February warning about a lost letter; a cloth or leather penwiper, flowers, and a diary were classic Victorian personal gifts.
- **Prior-art search.** Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made. Searches of the repository, *The Standard* (1883-1888) for both cipher words (`exmmxk`, `kxvxboxw`, `uxehoxw`, `fhkgbgz`, `matgdl`, `wtkebgz`) and decoded text (`penwiper`), and web/code indices found no other notices in this key and no earlier reading; we welcome corrections if an earlier reading is known.

## Key recovery and verification

- **Ciphertext-only recovery (`derive_key.py --check`).** Exhaustive search over all 25 forward Caesar shifts and 26 reversed-alphabet slides using the repository's general `en-modern` order-4 character LM (`lang/lm.py`) places `shift_+7` first at `-2.3847` per character against runner-up `revslide_14` at `-6.3646` (margin `3.98` bits/letter).
- **Random-key control (`control.py`).** Across 5,000 random permutations of the 22 attested cipher-letter values on the 100 cipher tokens, the observed score `-2.38473` beats the null mean `-7.25456` (SD `0.60476`, max `-5.13881`, `z = 8.05`, `p = 0.0002`).
- **Repository validation (`docs/_validate.py`).** 100 tokens, 22 types (`4.55` tokens/type), `en-modern` order 4: reading `-2.385`; random keys `-7.233` (`z = 7.9`, `p = 0.005`); shuffled refit `-3.685` (max `-3.350`, `z = 4.5`); annealer on real text `-3.499`. Verdict: **`pass`**.
- **Replay (`docs/_replay.py --check` and `decode.py --check`).** 15 of 17 cipher words (88.2%) and 98 of 100 cipher units (98.0%) exact, 2 marked print slips (`slips.tsv`), 0 unmarked differences.

## Transcription doubts

- `ikhutner` (24 February 1885, line 3, letter 6, *proba[b]ly*) - read: `ikhutner`; checked: image (4x pixel zoom), decode, transcription (blind second pass). Both passes agreed verbatim; 4x pixel zoom confirms crisp printed lowercase `n` (turned sort or handwritten `u` misread as `n` by the compositor for expected `u` = plain `b`), preserved as a print slip (`slips.tsv`). Clear-text `pattern` on line 1 shows worn ligatured `rn` visually resembling `pattem`.
- `ltmnkwtv` (2 March 1885, line 3, letter 8, *saturda[y]*) - read: `ltmnkwtv`; checked: image (4x pixel zoom), decode, transcription (blind second pass). Both passes agreed verbatim; 4x pixel zoom confirms crisp printed lowercase `v` set by the compositor for `r` (plain `y`), preserved as a print slip (`slips.tsv`).
- All other 98 cipher letters (15 of 17 cipher words) - read: verbatim as in `transcription_1885-02-24.txt` and `transcription_1885-03-02.txt`; checked: image (2x crops), decode, transcription (blind second pass). Both passes agreed 100.0% across all 100 cipher letters of both notices.

## Remaining gaps

- **Two compositor letter slips (`ikhutner` -> `proba[b]ly` on 24 February; `ltmnkwtv` -> `saturda[y]` on 2 March; `slips.tsv`)** (`needs-physical-access`): Both printed sorts are clear at 4x zoom on the native scans; the original handwritten advertisement copies submitted to *The Standard* do not survive.
- **Four unattested cipher letters (`c`, `j`, `q`, `s` = plain `j`, `q`, `x`, `z`)** (`no-key-material`): None of these four plaintext letters occurs in the 100 cipher letters; their values follow directly from the uniform `+7` shift rule.

## Files

- `transcription_1885-02-24.txt`, `transcription_1885-03-02.txt` — verbatim transcriptions with clear preambles wrapped in `{...}`
- `key.tsv` — 26-letter substitution table derived by `derive_key.py`
- `decryption_1885-02-24.txt`, `decryption_1885-03-02.txt` — mechanical output of `decode.py`
- `reading_1885-02-24.md`, `reading_1885-03-02.md` — final readings with both print slips bracketed
- `slips.tsv` — print-slip register (2 slips)
- `validation.tsv`, `replay.py`, `replay.json`, `replay.tsv`, `control.py`, `derive_key.py`, `decode.py` — reproducible derivation and verification scripts
- `sources.tsv`, `work/readers.tsv`, `profile.json`, `SHA256SUMS.txt` — provenance, blind transcription comparison, metadata, and file hashes
